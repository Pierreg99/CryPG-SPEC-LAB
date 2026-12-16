"""Run a pinned subset of the official multi-dialect validation suite."""
import hashlib
import json
from pathlib import Path
import re
from urllib.request import urlopen
from validate import schema2020

ROOT=Path(__file__).resolve().parents[1]
PIN=json.loads((ROOT/"standards/upstream-suite.json").read_text())

def compatible(rule, version=2020):
    if rule is None:
        return True
    for part in rule.split(","):
        match=re.fullmatch(r"(<=|=)?(\d+)",part)
        if not match:
            raise ValueError("Unknown compatibility syntax")
        op,raw=match.groups()
        bound=int(raw)
        valid=version<=bound if op=="<=" else version==bound if op=="=" else version>=bound
        if version<=bound:
            return valid
    return valid

def main():
    total=0
    excluded=0
    for name,expected in PIN["files"].items():
        url=f'https://raw.githubusercontent.com/{PIN["repository"]}/{PIN["commit"]}/validation/tests/{name}.json'
        with urlopen(url,timeout=30) as response:
            data=response.read(1048577)
        if len(data)>1048576:
            raise ValueError("Suite fixture size limit")
        blob=hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
        if blob!=expected:
            raise ValueError("Upstream fixture blob mismatch")
        groups=json.loads(data)["tests"]
        count=0
        for group in groups:
            if not compatible(group.get("compatibility")):
                excluded+=len(group["tests"])
                continue
            if group.get("externalSchemas") or set(group.get("tags",[]))-{"format-annotation"}:
                excluded+=len(group["tests"])
                continue
            for case in group["tests"]:
                if not compatible(case.get("compatibility")):
                    excluded+=1
                    continue
                actual=schema2020(group["schema"],case["data"])["valid"]
                if actual is not case["valid"]:
                    raise AssertionError(f'{name}: {group["description"]}: {case["description"]}')
                count+=1
        print(f"UPSTREAM {name}: {count} passed; blob {blob}",flush=True)
        total+=count
    if total<100:
        raise AssertionError("Unexpectedly low upstream test coverage")
    print(f"UPSTREAM TOTAL: {total} passed, {excluded} excluded by dialect/profile",flush=True)

if __name__=="__main__":
    main()
