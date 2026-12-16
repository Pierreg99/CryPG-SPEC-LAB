"""Deterministic local RGBA PNG for the Tauri debug build, no external assets."""
import struct
import zlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def chunk(kind,data):
    return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
width=height=32
rows=[]
for y in range(height):
    row=bytearray([0])
    for x in range(width):
        accent=abs(x-y)<3 or abs(x+y-31)<3
        row.extend((126,232,255,255) if accent else (9,19,34,255))
    rows.append(bytes(row))
path=root/"studio-next/src-tauri/icons/icon.png"
path.parent.mkdir(parents=True,exist_ok=True)
path.write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",width,height,8,6,0,0,0))+chunk(b"IDAT",zlib.compress(b"".join(rows)))+chunk(b"IEND",b""))

# Windows resource compiler needs a valid ICO. Embed the deterministic PNG.
png=path.read_bytes()
ico=struct.pack("<HHH",0,1,1)+struct.pack("<BBBBHHII",width,height,0,0,1,32,len(png),22)+png
path.with_suffix(".ico").write_bytes(ico)
