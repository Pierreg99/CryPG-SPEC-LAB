"""Normalize bounded local JSON/YAML specs and use the existing Node registry.
No second specification validator or divergent database format.
"""
import json
import subprocess
import tempfile
from pathlib import Path
from validate import read, pairs, reject_constant, yaml_json

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 1048576

def normalize(data, kind):
    if not isinstance(data, bytes) or len(data)>LIMIT:
        raise ValueError("Input must be bounded bytes")
    if kind=="json":
        obj=json.loads(data,object_pairs_hook=pairs,parse_constant=reject_constant)
    elif kind=="yaml":
        obj=yaml_json(data)
    else:
        raise ValueError("Expected json or yaml")
    if not isinstance(obj,dict):
        raise ValueError("Specification must be an object")
    stack=[(obj,0)]
    count=0
    while stack:
        node,depth=stack.pop()
        count+=1
        if count>100000 or depth>64:
            raise ValueError("Specification complexity limit")
        if isinstance(node,dict):
            stack.extend((v,depth+1) for v in node.values())
        elif isinstance(node,list):
            stack.extend((v,depth+1) for v in node)
        elif isinstance(node,int) and not isinstance(node,bool) and abs(node)>9007199254740991:
            raise ValueError("Integer outside safe JS range")
    encoded=json.dumps(obj,sort_keys=True,ensure_ascii=True,allow_nan=False,separators=(",",":")).encode()
    if len(encoded)>LIMIT:
        raise ValueError("Normalized specification exceeds limit")
    return encoded

def import_spec(data,kind,db=None):
    canonical=normalize(data,kind)
    with tempfile.TemporaryDirectory(prefix="spec-import-") as tmp:
        path=Path(tmp)/"spec.json"
        path.write_bytes(canonical)
        args=["spec",str(path)] if db is None else ["registry-add",str(Path(db).resolve()),str(path)]
        proc=subprocess.run(["node",str(ROOT/"src/cli.mjs"),*args],
                            cwd=ROOT,capture_output=True,timeout=10)
        if proc.returncode:
            raise ValueError(proc.stderr.decode(errors="replace")[:500] or "Specification rejected")
        return {"spec":json.loads(canonical),"result":json.loads(proc.stdout)}

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind",choices=["json","yaml"])
    parser.add_argument("file")
    parser.add_argument("--db")
    args=parser.parse_args()
    try:
        print(json.dumps(import_spec(read(args.file),args.kind,args.db)))
    except (ValueError,OSError,subprocess.TimeoutExpired) as error:
        parser.exit(2,str(error)+"\n")
