"""Offline provenance and registry checksum inventory, not vulnerability audit."""
import hashlib
from pathlib import Path
import re
import tomllib

path=Path(__file__).resolve().parents[1]/"studio-next/src-tauri/Cargo.lock"
data=path.read_bytes()
expected="d6ae6eb0eff358e24e5584af75297013a33afecb19e76068038c9d23871834a2"
actual=hashlib.sha256(data).hexdigest()
if actual!=expected:
    raise SystemExit(f"Desktop lock byte mismatch: actual={actual}; bytes={len(data)}; CRLF={data.count(bytes([13,10]))}; expected={expected}. Check Git attributes; never normalize or regenerate the lock.")
lock=tomllib.loads(data.decode("utf-8"))
assert lock["version"]==4
packages=lock["package"]
assert len(packages)==378
local=[]
seen=set()
for package in packages:
    key=(package["name"],package["version"],package.get("source"))
    assert key not in seen
    seen.add(key)
    if "source" not in package:
        local.append(package["name"])
    else:
        assert package["source"]=="registry+https://github.com/rust-lang/crates.io-index"
        assert re.fullmatch(r"[a-f0-9]{64}",package["checksum"])
assert local==["spec-labom-desktop"]
print("Desktop lock inventory: 377 registry packages with SHA-256 metadata, 1 local, no git sources; advisory audit NOT_RUN")
