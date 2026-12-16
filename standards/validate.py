"""Offline-oriented standard validators. Trusted local inputs only.
The JSON Schema validator supports Draft 2020-12; remote refs are disabled.
OpenAPI is document validation, not live API or semantic certification.
"""
import json
from pathlib import Path
import sys
from itertools import islice
import yaml
from lxml import etree
from jsonschema import Draft202012Validator
from referencing import Registry
from openapi_spec_validator import validate as validate_openapi
from graphql import build_schema, parse, validate as gql_validate, validate_schema
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory, json_format
from protocols import asyncapi_document, mcp_definition, mcp_tool_arguments
from regex_profile import normalize_patterns
from bounded_json import check_json, finite_float

LIMIT = 1_048_576

def read(path):
    p = Path(path)
    if not p.is_file() or p.stat().st_size > LIMIT:
        raise ValueError("Expected local file <= 1 MiB")
    data = p.read_bytes()
    if len(data) > LIMIT:
        raise ValueError("Input too large")
    return data

def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("Duplicate JSON member: " + key)
        result[key] = value
    return result

def reject_constant(value):
    raise ValueError("Nonfinite JSON number: " + value)

def load_json(path):
    return check_json(json.loads(read(path), object_pairs_hook=pairs, parse_constant=reject_constant, parse_float=finite_float))

def local_refs(node, depth=0, count=None, forbid_ids=False):
    if count is None:
        count = [0]
    count[0] += 1
    if depth > 64 or count[0] > 100000:
        raise ValueError("Document complexity limit")
    if isinstance(node, dict):
        for key, value in node.items():
            if forbid_ids and key == "$id":
                raise ValueError("OpenAPI schema base URI overrides are disabled")
            if key in ("$ref", "$dynamicRef", "$recursiveRef"):
                if not isinstance(value, str) or not value.startswith("#"):
                    raise ValueError("Only same-document references are allowed")
            if key == "$schema" and value not in (
                "https://json-schema.org/draft/2020-12/schema",
                "https://json-schema.org/draft/2020-12/schema#",
                "https://spec.openapis.org/oas/3.1/dialect/base",
            ):
                raise ValueError("Unsupported schema dialect")
            if key == "jsonSchemaDialect" and value not in (
                "https://spec.openapis.org/oas/3.1/dialect/base",
                "https://json-schema.org/draft/2020-12/schema",
            ):
                raise ValueError("Unsupported OpenAPI schema dialect")
            local_refs(value, depth + 1, count, forbid_ids)
    elif isinstance(node, list):
        for value in node:
            local_refs(value, depth + 1, count, forbid_ids)

def schema2020(schema, instance):
    check_json(schema)
    check_json(instance)
    local_refs(schema)
    # The default Registry has no external retrieval callback.
    schema = normalize_patterns(schema)
    Draft202012Validator.check_schema(schema)
    errors = list(islice(Draft202012Validator(schema, registry=Registry()).iter_errors(instance), 51))
    return {"valid": not errors, "issues": [e.message[:500] for e in errors[:50]],
            "truncated": len(errors) > 50,
            "scope": "Draft 2020-12; format annotations; local references only; Python regex + exact Unicode Letter bridge"}

def openapi(doc):
    local_refs(doc, forbid_ids=True)
    validate_openapi(doc)
    return {"valid": True, "scope": "OpenAPI document validation; local references only"}

def graphql_contract(sdl, query):
    schema = build_schema(sdl)
    errors = validate_schema(schema) + gql_validate(schema, parse(query), max_errors=30)
    return {"valid": not errors, "issues": [e.message[:500] for e in errors[:50]],
            "scope": "GraphQL SDL and operation validation; no execution"}

class StrictLoader(yaml.SafeLoader):
    pass

def mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if not isinstance(key, str) or key in result:
            raise ValueError("YAML keys must be unique strings")
        result[key] = loader.construct_object(value_node)
    return result

StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)

def yaml_json(data):
    for token in yaml.scan(data):
        if isinstance(token, (yaml.tokens.AnchorToken, yaml.tokens.AliasToken, yaml.tokens.TagToken)):
            raise ValueError("YAML anchors, aliases and explicit tags are disabled")
    value = yaml.load(data, Loader=StrictLoader)
    local_refs(value)
    # Reject dates, sets, nonfinite floats and other non-JSON values.
    return json.loads(json.dumps(value, allow_nan=False))

class DenyResolver(etree.Resolver):
    def resolve(self, url, pubid, context):
        raise ValueError("External XML resources are disabled")

def xml_tree(data):
    parser = etree.XMLParser(resolve_entities=False, load_dtd=False, no_network=True,
                             huge_tree=False, recover=False)
    parser.resolvers.add(DenyResolver())
    root = etree.fromstring(data, parser)
    if root.getroottree().docinfo.doctype:
        raise ValueError("XML DTDs are disabled")
    return root

def xml_xsd(schema, document):
    root = xml_tree(schema)
    ns = "{http://www.w3.org/2001/XMLSchema}"
    if any(n.tag in (ns + "include", ns + "import", ns + "redefine", ns + "override")
           for n in root.iter()):
        raise ValueError("External XSD composition is disabled")
    validator = etree.XMLSchema(root)
    ok = validator.validate(xml_tree(document))
    return {"valid": ok, "issues": [str(e)[:500] for e in validator.error_log][:30],
            "scope": "XSD 1.0; external resources disabled"}

def protobuf_message(descriptor_bytes, full_name, data):
    files = descriptor_pb2.FileDescriptorSet.FromString(descriptor_bytes)
    if not 0 < len(files.file) <= 64:
        raise ValueError("Invalid descriptor set size")
    names = [x.name for x in files.file]
    if len(set(names)) != len(names):
        raise ValueError("Duplicate descriptor file")
    pool = descriptor_pool.DescriptorPool()
    pending = list(files.file)
    added = set()
    while pending:
        ready = [x for x in pending if set(x.dependency) <= added]
        if not ready:
            raise ValueError("Missing or cyclic descriptor dependency")
        for file in ready:
            pool.Add(file)
            added.add(file.name)
            pending.remove(file)
    cls = message_factory.GetMessageClass(pool.FindMessageTypeByName(full_name))
    message = json_format.ParseDict(data, cls(), ignore_unknown_fields=False, max_recursion_depth=32)
    binary = message.SerializeToString(deterministic=True)
    if len(binary) > LIMIT:
        raise ValueError("Encoded message too large")
    roundtrip = cls.FromString(binary)
    return {"valid": True, "bytes": len(binary),
            "roundtrip": json_format.MessageToDict(roundtrip),
            "scope": "Descriptor-set message validation and wire roundtrip; no .proto compiler"}

def main(args):
    kind, *paths = args
    if kind == "asyncapi" and len(paths) == 1:
        return asyncapi_document(load_json(paths[0]))
    if kind == "mcp" and len(paths) == 2:
        return mcp_definition(paths[0], load_json(paths[1]))
    if kind == "mcp-arguments" and len(paths) == 2:
        return mcp_tool_arguments(load_json(paths[0]), load_json(paths[1]))
    if kind == "jsonschema" and len(paths) == 2:
        return schema2020(load_json(paths[0]), load_json(paths[1]))
    if kind == "openapi" and len(paths) == 1:
        return openapi(load_json(paths[0]))
    if kind == "graphql" and len(paths) == 2:
        return graphql_contract(read(paths[0]).decode(), read(paths[1]).decode())
    if kind == "yaml" and len(paths) == 1:
        return {"valid": True, "value": yaml_json(read(paths[0]))}
    if kind == "xml" and len(paths) == 2:
        return xml_xsd(read(paths[0]), read(paths[1]))
    if kind == "protobuf" and len(paths) == 3:
        return protobuf_message(read(paths[0]), paths[1], load_json(paths[2]))
    raise ValueError("Usage: asyncapi DOC | mcp DEFINITION DOC | mcp-arguments TOOL INPUT | jsonschema SCHEMA INPUT | openapi DOC | graphql SDL QUERY | yaml DOC | xml XSD DOC | protobuf DESCRIPTOR NAME INPUT")

if __name__ == "__main__":
    try:
        result = main(sys.argv[1:])
        print(json.dumps(result, ensure_ascii=False))
        sys.exit(0 if result["valid"] else 1)
    except Exception as error:
        print(json.dumps({"valid": False, "error": str(error)[:1000]}, ensure_ascii=False))
        sys.exit(2)
