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
    policy_blocked=0
    expected_policy_blocks={('unevaluatedItems','unevaluatedItems with $dynamicRef (2020-12)'),
                            ('unevaluatedProperties','unevaluatedProperties with $dynamicRef (2020)')}
    seen_policy_blocks=set()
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
            key=(name,group["description"])
            if key in expected_policy_blocks:
                # The exact pinned cases use non-fragment references.
                # Prove the existing no-external-reference policy rejects them.
                for case in group["tests"]:
                    try:
                        schema2020(group["schema"],case["data"])
                    except ValueError as exc:
                        if str(exc)!="Only same-document references are allowed":
                            raise
                    else:
                        raise AssertionError("Expected reference-policy rejection")
                    policy_blocked+=1
                seen_policy_blocks.add(key)
                print(f"UPSTREAM POLICY_BLOCKED {name}: {group['description']} ({len(group['tests'])} cases)",flush=True)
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
    if seen_policy_blocks!=expected_policy_blocks:
        raise AssertionError("Expected policy block fixtures missing")
    if total<695:
        raise AssertionError("Unexpectedly low upstream test coverage")
    print(f"UPSTREAM TOTAL: {total} passed, {excluded} excluded by dialect/profile, {policy_blocked} explicitly policy-blocked",flush=True)

if __name__=="__main__":
    main()
