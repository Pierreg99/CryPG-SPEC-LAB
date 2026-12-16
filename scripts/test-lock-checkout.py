"""Reproduce Windows-style checkout conversion in an isolated local Git repository."""
from pathlib import Path
import hashlib
import subprocess
import tempfile

root=Path(__file__).resolve().parents[1]
relative=Path("studio-next/src-tauri/Cargo.lock")
source=(root/relative).read_bytes()
expected="d6ae6eb0eff358e24e5584af75297013a33afecb19e76068038c9d23871834a2"
assert hashlib.sha256(source).hexdigest()==expected

with tempfile.TemporaryDirectory(prefix="spec-lock-eol-") as work:
    repo=Path(work)
    def git(*args):
        return subprocess.check_output(["git","-C",str(repo),*args],stderr=subprocess.STDOUT,timeout=20)
    git("init","-q")
    git("config","core.autocrlf","true")
    git("config","core.attributesFile",str(repo/"empty-attributes"))
    target=repo/relative
    target.parent.mkdir(parents=True)
    target.write_bytes(source)
    git("add",relative.as_posix())
    target.unlink()
    git("checkout","--",relative.as_posix())
    assert target.read_bytes()==source.replace(b"\n",b"\r\n")
    assert hashlib.sha256(target.read_bytes()).hexdigest()!=expected
    (repo/".gitattributes").write_bytes((root/".gitattributes").read_bytes())
    target.unlink()
    git("checkout","--",relative.as_posix())
    assert target.read_bytes()==source
    assert hashlib.sha256(target.read_bytes()).hexdigest()==expected
    print("Git checkout regression: CRLF conversion reproduced; original Cargo.lock preserved with -text")
