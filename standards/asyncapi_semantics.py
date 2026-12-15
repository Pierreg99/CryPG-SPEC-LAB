"""Explicit local-reference consistency checks beyond the upstream schema.

Only root operation/channel and channel-message links are checked here.
Unsupported reference shapes fail closed; binding semantics remain separate.
"""
from urllib.parse import unquote
import re
from protocols import asyncapi_document

def pointer_tokens(ref):
    if not isinstance(ref, str) or not ref.startswith("#/"):
        raise ValueError("Expected local JSON pointer")
    if re.search(r"%(?![0-9a-fA-F]{2})", ref):
        raise ValueError("Malformed percent escape")
    tokens = unquote(ref[2:], errors="strict").split("/")
    if any(re.search(r"~(?![01])", token) for token in tokens):
        raise ValueError("Malformed JSON pointer escape")
    return [t.replace("~1", "/").replace("~0", "~") for t in tokens]

def resolve(document, tokens):
    value = document
    for token in tokens:
        if not isinstance(value, dict) or token not in value:
            raise ValueError("Unresolved object reference")
        value = value[token]
    return value

def dereference(document, value):
    visited = set()
    for _ in range(32):
        if not isinstance(value, dict):
            raise ValueError("Reference must identify an object")
        if "$ref" not in value:
            return value
        tokens = tuple(pointer_tokens(value["$ref"]))
        if tokens in visited:
            raise ValueError("Cyclic reference")
        visited.add(tokens)
        value = resolve(document, tokens)
    raise ValueError("Reference depth limit")

def check_semantics(document):
    checked = asyncapi_document(document)
    if not checked["valid"]:
        return checked
    issues = []
    for name, raw in document.get("operations", {}).items():
        try:
            op = dereference(document, raw)
            tokens = pointer_tokens(op.get("channel", {}).get("$ref"))
            if len(tokens) != 2 or tokens[0] != "channels":
                raise ValueError("Root operation must reference a root channel")
            channel = dereference(document, resolve(document, tokens))
            messages = channel.get("messages", {})
            for msg in op.get("messages", []):
                mt = pointer_tokens(msg.get("$ref"))
                if mt[:3] != tokens + ["messages"] or len(mt) != 4:
                    raise ValueError("Operation message must belong to its channel")
                if mt[3] not in messages:
                    raise ValueError("Unresolved channel message")
                dereference(document, messages[mt[3]])
        except (ValueError, TypeError, AttributeError) as e:
            issues.append(f"{name}: {e}")
        if len(issues) >= 50:
            break
    return {"valid": not issues, "issues": issues,
            "scope": "Official AsyncAPI schema plus bounded root operation/channel/message links; not full semantic conformance"}
