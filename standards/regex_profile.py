"""Narrow Unicode-letter bridge for the Python JSON Schema backend.

Translate only the exact anchored ECMA-262 Unicode Letter expression.
All other regular expressions retain Python re semantics. No claim of
general ECMAScript regex equivalence. Unicode version follows unicodedata.
"""
from functools import lru_cache
import unicodedata

LETTER_PATTERN = r"^\p{Letter}+$"

@lru_cache(maxsize=1)
def letter_pattern():
    ranges = []
    start = end = None
    for cp in range(0x110000):
        if unicodedata.category(chr(cp)).startswith("L"):
            if start is None:
                start = end = cp
            elif cp == end + 1:
                end = cp
            else:
                ranges.append((start, end))
                start = end = cp
    if start is not None:
        ranges.append((start, end))
    def escape(cp):
        return r"\U%08x" % cp
    return r"\A[" + "".join(escape(a) if a == b else escape(a)+"-"+escape(b)
                            for a,b in ranges) + r"]+\Z"

def normalize_patterns(schema):
    """Copy only known schema-bearing positions; never rewrite const/enum data."""
    changed_keys = False
    refs = []
    def visit(node):
        nonlocal changed_keys
        if not isinstance(node, dict):
            return node
        out = dict(node)
        for key in ("$ref", "$dynamicRef", "$recursiveRef"):
            if isinstance(node.get(key), str):
                refs.append(node[key])
        if node.get("pattern") == LETTER_PATTERN:
            out["pattern"] = letter_pattern()
        for key in ("properties", "$defs", "definitions", "dependentSchemas", "patternProperties"):
            children = node.get(key)
            if isinstance(children, dict):
                mapped = {}
                for name, child in children.items():
                    new = name
                    if key == "patternProperties" and name == LETTER_PATTERN:
                        new = letter_pattern()
                        changed_keys = True
                    if new in mapped:
                        raise ValueError("Translated regex key collision")
                    mapped[new] = visit(child)
                out[key] = mapped
        for key in ("items", "contains", "additionalProperties", "unevaluatedProperties",
                    "unevaluatedItems", "propertyNames", "not", "if", "then", "else", "contentSchema"):
            if key in node:
                out[key] = visit(node[key])
        for key in ("allOf", "anyOf", "oneOf", "prefixItems"):
            if isinstance(node.get(key), list):
                out[key] = [visit(x) for x in node[key]]
        return out
    result = visit(schema)
    # Renaming a map key must never change the meaning of a JSON pointer.
    # Conservatively reject any non-anchor pointer when a pattern key changed.
    if changed_keys and any(ref.startswith("#/") or ref.startswith("#%") for ref in refs):
        raise ValueError("Translated patternProperties with JSON pointer references is unsupported")
    return result
