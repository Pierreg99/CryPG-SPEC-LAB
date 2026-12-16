"""Pinned RustSec executable and advisory snapshot; no lockfile mutations."""
import hashlib
import json
from pathlib import Path
import subprocess
import tarfile
import tempfile
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[1]
ASSET="https://github.com/rustsec/rustsec/releases/download/cargo-audit/v0.23.0/cargo-audit-x86_64-unknown-linux-gnu-v0.23.0.tgz"
DIGEST="b77993532b253fcbf550996d7716465ec3d734d4e74e7f87bfb65a19add0fb59"
DB="e6a4960f44887d97ef7978baf51dbfcb12c89ef2"

def run(args,cwd,timeout=90):
    return subprocess.run(args,cwd=cwd,check=True,timeout=timeout)

def main():
    report=ROOT/"rustsec-desktop.json"
    lock=ROOT/"studio-next/src-tauri/Cargo.lock"
    original=hashlib.sha256(lock.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix="rustsec-") as work:
        tmp=Path(work)
        archive=tmp/"audit.tgz"
        with urlopen(ASSET,timeout=60) as response:
            data=response.read(12*1024*1024+1)
        if len(data)>12*1024*1024 or hashlib.sha256(data).hexdigest()!=DIGEST:
            raise ValueError("Cargo audit archive integrity mismatch")
        archive.write_bytes(data)
        binary=tmp/"cargo-audit"
        with tarfile.open(archive,"r:gz") as tar:
            members=[m for m in tar.getmembers() if m.isfile() and Path(m.name).name=="cargo-audit"]
            if len(members)!=1 or members[0].size>64*1024*1024:
                raise ValueError("Unexpected cargo-audit archive layout")
            with tar.extractfile(members[0]) as src:
                binary.write_bytes(src.read())
        binary.chmod(0o700)
        db=tmp/"db"
        db.mkdir()
        run(["git","init","-q"],db)
        run(["git","fetch","--depth=1","https://github.com/RustSec/advisory-db.git",DB],db)
        run(["git","checkout","--detach","FETCH_HEAD"],db)
        actual=subprocess.check_output(["git","rev-parse","HEAD"],cwd=db,text=True).strip()
        if actual!=DB:
            raise ValueError("Advisory database revision mismatch")
        run([str(binary),"audit","--version"],tmp)
        result=subprocess.run([str(binary),"audit","--db",str(db),"--no-fetch","--no-yanked","--file",str(lock),"--json"],cwd=tmp,capture_output=True,text=True,timeout=120)
        report.write_text(result.stdout,encoding="utf-8")
        (ROOT/"rustsec-desktop.stderr.log").write_text(result.stderr,encoding="utf-8")
        if hashlib.sha256(lock.read_bytes()).hexdigest()!=original:
            raise ValueError("Lockfile changed during audit")
        if result.returncode not in (0,1):
            raise RuntimeError(f"RustSec audit execution failed: {result.returncode}")
        parsed=json.loads(result.stdout)
        vulnerabilities=parsed["vulnerabilities"]
        warnings=parsed.get("warnings",{})
        print(f"RustSec advisory snapshot {DB}; vulnerabilities={vulnerabilities['count']}; warnings={json.dumps({k:len(v) for k,v in warnings.items()})}; yanked registry check NOT_RUN",flush=True)
        for finding in vulnerabilities.get("list",[]):
            print("RUSTSEC",finding["advisory"]["id"],finding["package"]["name"],finding["package"]["version"],flush=True)
        if vulnerabilities["count"] or result.returncode:
            raise SystemExit(1)

if __name__=="__main__":
    main()
