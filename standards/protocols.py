"""Official schema-based validation, offline after explicit bootstrap.
Structural document/message validation is not full normative protocol conformance.
"""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from jsonschema import Draft7Validator, Draft202012Validator
from referencing import Registry
from itertools import islice

ROOT = Path(__file__).resolve().parents[1]
SOURCES = json.loads((ROOT / "standards/schema-sources.json").read_text())
MAX = 2_097_152

@lru_cache(maxsize=3)
def schema(name):
    if name not in SOURCES:
        raise ValueError("Unsupported schema revision")
    path = ROOT / ".cache/standards" / (name + ".json")
    if not path.is_file() or path.stat().st_size > MAX:
        raise ValueError("Pinned schema missing or oversized; run bootstrap")
    data = path.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != SOURCES[name]["blob"]:
        raise ValueError("Pinned schema integrity mismatch")
    return json.loads(data)

def result(validator, doc, scope):
    errors = list(islice(validator.iter_errors(doc), 51))
    return {"valid": not errors,
            "issues": [f"{'/'.join(map(str,e.absolute_path))}: {e.message[:500]}" for e in errors[:50]],
            "truncated": len(errors) > 50, "scope": scope}

def local_references(document):
    count = 0
    stack = [(document, 0)]
    while stack:
        node, depth = stack.pop()
        count += 1
        if depth > 64 or count > 100000:
            raise ValueError("Document complexity limit")
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("$ref", "$dynamicRef", "$recursiveRef"):
                    if not isinstance(value, str) or not value.startswith("#"):
                        raise ValueError("External document references disabled")
                stack.append((value, depth+1))
        elif isinstance(node, list):
            stack.extend((v,depth+1) for v in node)

def asyncapi_document(document):
    if not isinstance(document, dict) or document.get("asyncapi") not in ("3.0.0","3.1.0"):
        raise ValueError("Supported AsyncAPI versions: 3.0.0 and 3.1.0")
    local_references(document)
    name = "asyncapi-" + document["asyncapi"]
    validator = Draft7Validator(schema(name), registry=Registry())
    return result(validator, document, "Official AsyncAPI document schema; local references only, semantic binding rules separate")

def mcp_definition(name, doc):
    s = schema("mcp-2026-07-28")
    if not isinstance(name, str) or name not in s["$defs"]:
        raise ValueError("Unknown MCP schema definition")
    local_references(doc)
    if name in ("ClientRequest","DiscoverRequest","ListToolsRequest","CallToolRequest") and isinstance(doc,dict):
        meta = doc.get("params",{}).get("_meta",{}) if isinstance(doc.get("params"),dict) else {}
        if not isinstance(meta,dict) or meta.get("io.modelcontextprotocol/protocolVersion") != "2026-07-28":
            return {"valid":False,"issues":["Wrong or missing per-request protocol version"],"scope":"MCP 2026-07-28"}
    wrapper = {**s, "$ref": "#/$defs/" + name}
    validator = Draft202012Validator(wrapper, registry=Registry())
    return result(validator, doc, "Official MCP 2026-07-28 definition " + name + "; transport and lifecycle separate")

def mcp_tool_arguments(tool, arguments):
    t = mcp_definition("Tool", tool)
    if not t["valid"]:
        return t
    local_references(tool["inputSchema"])
    Draft202012Validator.check_schema(tool["inputSchema"])
    return result(Draft202012Validator(tool["inputSchema"], registry=Registry()),
                  arguments, "MCP tool input contract; authorization and execution separate")
