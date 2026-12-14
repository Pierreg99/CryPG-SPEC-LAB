<div align="center">

![CryPG SPEC-LAB](assets/spec-lab.svg)

**Specification-driven engineering · DE / EN**

[![Quickstart](assets/start.svg)](#quickstart) [![Roadmap](assets/roadmap.svg)](docs/ROADMAP.md) [![Studio](assets/studio.svg)](studio/) [![Masterclass](assets/masterclass.svg)](docs/MASTERCLASS.md)

[CI workflow](.github/workflows/ci.yml) · [Architecture](docs/ARCHITECTURE.md) · [Security](SECURITY.md) · [Evidence](docs/EVIDENCE.md)

</div>

## Mission / Mission
EN: Turn explicit requirements into versioned, testable contracts and verified artifacts.
DE: Explizite Anforderungen in versionierte, testbare Verträge und überprüfbare Artefakte überführen.

## Quickstart
Requires Node.js 22+. No npm dependencies or paid AI API calls.

```sh
npm test
npm run check
node src/cli.mjs spec examples/spec.json
node src/cli.mjs validate examples/spec.json examples/input.json
node src/cli.mjs inspect openapi examples/openapi.json
node src/cli.mjs inspect asyncapi examples/asyncapi.json
node src/cli.mjs inspect mcp examples/mcp.json
node src/cli.mjs generate examples/spec.json
node src/cli.mjs model examples/model.json
```

Studio (local only): from repository root run `python3 -m http.server 8000 --bind 127.0.0.1`, then open http://127.0.0.1:8000/studio/.

## Architecture
```mermaid
flowchart LR
  R[Requirements] --> C[Specification core]
  C --> V[Bounded validator]
  C --> G[Type generator]
  C --> M[Finite model checker]
  V --> T[Contract tests]
  G --> T
  M --> T
  T --> E[Evidence and review]
```

## Delivery status / Lieferstatus
Foundation only. JSON Schema is a strict, explicit subset, OpenAPI/AsyncAPI/MCP are structural inspections, not full compliance. The registry is in-memory, the requirements assistant is deterministic/offline, and formal verification covers only explicit finite graphs. No production service, authentication provider, paid AI integration, desktop binary or automatic merge is included. See the [100-phase roadmap](docs/ROADMAP.md) for all 20 workstreams and [evidence](docs/EVIDENCE.md) for test scope.
