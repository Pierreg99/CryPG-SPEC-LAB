"""Explicit bootstrap, network only to pinned official raw GitHub sources."""
import hashlib
import json
from pathlib import Path
import tempfile
from urllib.request import urlopen
from urllib.parse import quote

root = Path(__file__).resolve().parents[1]
sources = json.loads((root / "standards/schema-sources.json").read_text())
cache = root / ".cache/standards"
cache.mkdir(parents=True, exist_ok=True)
for name, entry in sources.items():
    path = quote(entry["path"], safe="/")
    url = f'https://raw.githubusercontent.com/{entry["repository"]}/{entry["commit"]}/{path}'
    with urlopen(url, timeout=30) as response:
        data = response.read(2_097_153)
    if len(data) > 2_097_152:
        raise ValueError("Schema exceeds limit")
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != entry["blob"]:
        raise ValueError("Pinned Git blob mismatch: " + name)
    json.loads(data)
    with tempfile.NamedTemporaryFile(dir=cache, delete=False) as out:
        out.write(data)
        temp = Path(out.name)
    temp.replace(cache / (name + ".json"))
    print(name, "blob verified", blob, "sha256", hashlib.sha256(data).hexdigest())
