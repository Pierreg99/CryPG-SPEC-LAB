# Standards engine / Standardvalidatoren
Install `python -m pip install --only-binary=:all: -r standards/requirements.txt`.
Run `python -m unittest discover -s standards -p 'test_*.py'`.
Use `python standards/validate.py jsonschema SCHEMA INPUT` or see CLI usage for OpenAPI, GraphQL, YAML, XSD and Protobuf descriptor sets.
Draft 2020-12 is delegated to jsonschema; format is annotation, same-document refs only, no full conformance-suite claim. OpenAPI document checking uses openapi-spec-validator. GraphQL validates SDL and query without execution. YAML is deliberately JSON-compatible and rejects aliases/tags/duplicates. XML is XSD 1.0 with DTD and external composition disabled. Protobuf uses the descriptor pool and performs a binary roundtrip; .proto compilation is separate. AsyncAPI and MCP remain existing structural validators.
DE: Externe Referenzen sind gesperrt. Keine vollständige normative Zertifizierung; keine Netzwerkdienste. Komplexe reguläre Ausdrücke und untrusted schemas require isolated, time-limited execution.
