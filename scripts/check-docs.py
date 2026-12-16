"""Offline cockpit audit: exact local paths, SVG XML and ledger consistency."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
docs=["README.md","docs/ROADMAP.md","docs/PROGRESS.md","docs/PLAN.md","docs/HANDOFF.md","docs/HANDOVER.md"]
links=0
for name in docs:
    p=root/name
    source=p.read_text(encoding="utf-8")
    # Markdown inline links/images; external URLs are not fetched.
    for target in re.findall(r"\]\(([^)\s]+)\)",source):
        if re.match(r"[a-z]+:",target): continue
        path,_,anchor=target.partition("#")
        dest=(p.parent/path).resolve() if path else p
        assert dest.is_relative_to(root) and dest.exists(), (name,target)
        if anchor and dest.suffix==".md":
            headings=re.findall(r"^#{1,6}\s+(.+)$",dest.read_text(encoding="utf-8"),re.M)
            slugs={re.sub(r"[^\w -]","",x.lower()).replace(" ","-") for x in headings}
            assert anchor in slugs,(name,target)
        links+=1
svg_ns="{http://www.w3.org/2000/svg}"
assets=list((root/"assets/cockpit").glob("*.svg"))
assert len(assets)==6
for p in assets:
    raw=p.read_text(encoding="utf-8")
    assert "<!DOCTYPE" not in raw and "<!ENTITY" not in raw
    tree=ET.fromstring(raw)
    assert tree.tag==svg_ns+"svg"
    assert tree.findtext(svg_ns+"title") and tree.findtext(svg_ns+"desc")
    for e in tree.iter():
        assert e.tag.split("}")[-1] in {"svg","title","desc","rect","path","text"}
        for k,v in e.attrib.items():
            assert not k.lower().startswith("on") and "href" not in k.lower() and "url(" not in v.lower()
    assert re.search(r"\[!\[[^\]]+\]\(assets/cockpit/"+re.escape(p.name)+r"\)\]",(root/"README.md").read_text())
rows=re.findall(r"^\|\s*(\d+)\s*\|.*\|\s*([VIO])\s*\|$", (root/"docs/ROADMAP.md").read_text(),re.M)
assert sorted(int(n) for n,_ in rows)==list(range(1,101))
counts={s:sum(x==s for _,x in rows) for s in "VIO"}
progress=(root/"docs/PROGRESS.md").read_text()
for s,n in counts.items():
    assert re.search(r"^\| "+s+r" — [^|]+\|\s*"+str(n)+r"\s*\|$",progress,re.M)
assert "| "+ " | ".join(str(counts[s])+"/100" for s in "VIO")+" |" in (root/"README.md").read_text()
print(f"Docs cockpit: {links} local links, {len(assets)} safe SVGs, 100 unique roadmap phases; {counts}")
