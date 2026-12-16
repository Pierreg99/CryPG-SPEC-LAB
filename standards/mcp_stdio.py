"""Bounded local MCP 2026-07-28 stdio reference server.

Only discovery, tool listing and a fixed echo tool. No file access, shell,
network requests, external providers or arbitrary tool registration.
"""
import json
import sys
from protocols import mcp_definition, mcp_tool_arguments
from bounded_json import check_json, finite_float

VERSION = "2026-07-28"
MAX_LINE = 65536
MAX_MESSAGES = 100
TOOL = {
    "name": "echo",
    "description": "Return the supplied short text unchanged.",
    "inputSchema": {"type": "object", "properties": {
        "value": {"type": "string", "maxLength": 4096}},
        "required": ["value"], "additionalProperties": False},
}
REQUESTS = {
    "server/discover": ("DiscoverRequest", "DiscoverResultResponse"),
    "tools/list": ("ListToolsRequest", "ListToolsResultResponse"),
    "tools/call": ("CallToolRequest", "CallToolResultResponse"),
}

def unique_pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("Duplicate JSON member")
        result[key] = value
    return result

def reject_constant(_):
    raise ValueError("Nonfinite JSON number")

def valid_id(value):
    return type(value) in (str, int)

def error(code, message, request_id=None, data=None):
    out = {"jsonrpc": "2.0", "error": {"code": code, "message": message}}
    if valid_id(request_id):
        out["id"] = request_id
    if data is not None:
        out["error"]["data"] = data
    return out

def checked_error(code, message, request_id=None, data=None):
    out = error(code, message, request_id, data)
    definition = "UnsupportedProtocolVersionError" if code == -32022 else "JSONRPCErrorResponse"
    if not mcp_definition(definition, out)["valid"]:
        raise RuntimeError("Internal error response contract failure")
    return out

def dispatch(doc):
    if not isinstance(doc, dict):
        return checked_error(-32600, "Invalid request")
    rid = doc.get("id")
    method = doc.get("method")
    if doc.get("jsonrpc") != "2.0" or not isinstance(method, str):
        return checked_error(-32600, "Invalid request", rid)
    if "id" not in doc:
        # Valid notifications do not receive responses. This server has no
        # asynchronous tools or outstanding requests to cancel.
        return None if mcp_definition("JSONRPCNotification", doc)["valid"] else checked_error(-32600, "Invalid notification")
    if not valid_id(rid):
        return checked_error(-32600, "Invalid request identifier")
    if method not in REQUESTS:
        return checked_error(-32601, "Method not supported", rid)
    params = doc.get("params")
    meta = params.get("_meta") if isinstance(params, dict) else None
    requested = meta.get("io.modelcontextprotocol/protocolVersion") if isinstance(meta, dict) else None
    if isinstance(requested, str) and requested != VERSION:
        return checked_error(-32022, "Unsupported protocol version", rid,
                             {"requested": requested, "supported": [VERSION]})
    request_def, response_def = REQUESTS[method]
    try:
        if not mcp_definition(request_def, doc)["valid"]:
            return checked_error(-32602, "Invalid request parameters", rid)
    except (ValueError, RecursionError):
        return checked_error(-32602, "Invalid request parameters", rid)
    if method == "server/discover":
        payload = {"resultType": "complete", "cacheScope": "private",
                   "ttlMs": 0, "supportedVersions": [VERSION],
                   "capabilities": {"tools": {"listChanged": False}}}
    elif method == "tools/list":
        if params.get("cursor") is not None:
            return checked_error(-32602, "Unexpected pagination cursor", rid)
        payload = {"resultType": "complete", "cacheScope": "private",
                   "ttlMs": 0, "tools": [TOOL]}
    else:
        if params["name"] != TOOL["name"]:
            return checked_error(-32602, "Unknown tool", rid)
        arguments = params.get("arguments", {})
        try:
            accepted = mcp_tool_arguments(TOOL, arguments)["valid"]
        except (ValueError, RecursionError):
            accepted = False
        payload = {"resultType": "complete", "content": [
            {"type": "text", "text": arguments["value"] if accepted else "Invalid tool arguments"}]}
        if not accepted:
            payload["isError"] = True
    out = {"jsonrpc": "2.0", "id": rid, "result": payload}
    if not mcp_definition(response_def, out)["valid"]:
        return checked_error(-32603, "Internal response contract failure", rid)
    return out

def serve(source, sink):
    for _ in range(MAX_MESSAGES):
        line = source.readline(MAX_LINE + 1)
        if not line:
            return 0
        if len(line) > MAX_LINE or not line.endswith(b"\n"):
            # Close rather than reading or buffering an unbounded line.
            out = checked_error(-32600, "Message size or framing limit")
            sink.write((json.dumps(out, ensure_ascii=True) + "\n").encode())
            sink.flush()
            return 2
        try:
            doc = check_json(json.loads(line.decode("utf-8"), object_pairs_hook=unique_pairs,
                             parse_constant=reject_constant, parse_float=finite_float))
        except (UnicodeError, ValueError, RecursionError):
            out = checked_error(-32700, "Invalid JSON")
        else:
            out = dispatch(doc)
        if out is not None:
            sink.write((json.dumps(out, ensure_ascii=True, allow_nan=False) + "\n").encode())
            sink.flush()
    return 0

if __name__ == "__main__":
    sys.exit(serve(sys.stdin.buffer, sys.stdout.buffer))
