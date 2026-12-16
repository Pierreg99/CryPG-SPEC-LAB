"""Conservative local GitHub Actions policy; not the full Actions grammar."""
import re
from validate import read, StrictLoader
import yaml

class WorkflowLoader(StrictLoader):
    pass
# YAML 1.2 boolean behavior for the literal workflow key "on".
WorkflowLoader.yaml_implicit_resolvers={
    k:[(tag,rx) for tag,rx in values if tag!="tag:yaml.org,2002:bool"]
    for k,values in StrictLoader.yaml_implicit_resolvers.items()}
WorkflowLoader.add_implicit_resolver("tag:yaml.org,2002:bool",re.compile(r"^(?:true|false)$",re.I),list("tTfF"))

def parse_workflow(data):
    if not isinstance(data,bytes) or len(data)>1048576:
        raise ValueError("Workflow size limit")
    for token in yaml.scan(data):
        if isinstance(token,(yaml.tokens.AnchorToken,yaml.tokens.AliasToken,yaml.tokens.TagToken)):
            raise ValueError("Aliases, anchors and explicit tags forbidden")
    return yaml.load(data,Loader=WorkflowLoader)

def check_workflow(doc):
    issues=[]
    def need(condition,message):
        if not condition: issues.append(message)
    if not isinstance(doc,dict):
        return {"valid":False,"issues":["Workflow must be a mapping"]}
    triggers=doc.get("on",{})
    need(isinstance(triggers,dict) and bool(triggers) and set(triggers)<={"push","pull_request"},"Only push/pull_request trigger mappings allowed")
    need(doc.get("permissions")=={"contents":"read"},"Explicit read-only permissions required")
    concurrency=doc.get("concurrency")
    need(isinstance(concurrency,dict) and concurrency.get("cancel-in-progress") is True and isinstance(concurrency.get("group"),str) and "github.ref" in concurrency["group"],"Ref-scoped cancellation required")
    jobs=doc.get("jobs")
    if not isinstance(jobs,dict) or not 1<=len(jobs)<=4:
        return {"valid":False,"issues":issues+["Expected bounded jobs"]}
    portable={"desktop-windows":("windows-2025","checks"),
              "desktop-macos":("macos-15",["checks","desktop-windows"])}
    if len(jobs)>2 or set(jobs)&set(portable):
        need(set(jobs)=={"checks","rust-wasm","desktop-windows","desktop-macos"},"Only exact staged cross-platform topology allowed")
    for name,job in jobs.items():
        if not isinstance(job,dict):
            issues.append(f"{name}: invalid job")
            continue
        if name in portable:
            runner,dependencies=portable[name]
            need(job.get("runs-on")==runner and job.get("needs")==dependencies,f"{name}: platform or dependency gate mismatch")
        else:
            need(job.get("runs-on")=="ubuntu-24.04" and "needs" not in job,f"{name}: runner must be pinned")
        timeout=job.get("timeout-minutes")
        need(type(timeout) is int and 1<=timeout<=15,f"{name}: bounded timeout required")
        need(not any(k in job for k in ("permissions","strategy","uses","container","services","environment","continue-on-error")),f"{name}: unsupported job override")
        steps=job.get("steps")
        if not isinstance(steps,list) or not 1<=len(steps)<=40:
            issues.append(f"{name}: invalid steps")
            continue
        for step in steps:
            if not isinstance(step,dict):
                issues.append(f"{name}: invalid step")
                continue
            need(("uses" in step)!=("run" in step),f"{name}: exactly one run/uses required")
            need("continue-on-error" not in step,f"{name}: error bypass forbidden")
            if "uses" in step:
                use=step["uses"]
                need(isinstance(use,str) and bool(re.fullmatch(r"actions/(checkout|setup-node|setup-python|upload-artifact)@(?:v[0-9]+|[0-9a-f]{40})",use)),f"{name}: action outside allowlist")
                if isinstance(use,str) and use.startswith("actions/checkout@"):
                    need(isinstance(step.get("with"),dict) and step["with"].get("persist-credentials") is False,f"{name}: checkout credentials must not persist")
            if "run" in step:
                need(isinstance(step["run"],str) and "\x00" not in step["run"] and len(step["run"])<=20000,f"{name}: invalid script")
    return {"valid":not issues,"issues":issues,"scope":"Local bounded CI policy, not shell analysis or full GitHub grammar"}

if __name__=="__main__":
    import json,sys
    result=check_workflow(parse_workflow(read(sys.argv[1])))
    print(json.dumps(result))
    sys.exit(0 if result["valid"] else 1)
