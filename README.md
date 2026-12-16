<div align="center">

![Spec-OM specification engineering banner](assets/spec-lab.svg)

# SPEC-OM · Specification Engineering
**CRYO ULTRA FUSION · Specification Engineering · DE / EN**

From explicit requirements to reproducible evidence. / Von Anforderungen zu überprüfbaren Nachweisen.

[![Quickstart](assets/start.svg)](#quickstart) [![Roadmap](assets/roadmap.svg)](docs/ROADMAP.md) [![Studio](assets/studio.svg)](studio/) [![Masterclass](assets/masterclass.svg)](docs/MASTERCLASS.md)

[![Core](assets/core.svg)](src/core.mjs) [![Registry](assets/registry.svg)](src/persistent.mjs) [![Formal](assets/formal.svg)](formal/) [![Native](assets/native.svg)](rust/) [![Security](assets/security.svg)](docs/THREAT-MODEL.md) [![Evidence](assets/evidence.svg)](docs/EVIDENCE.md)

[![Standards](assets/standards.svg)](standards/) [![Studio Next](assets/studio-next.svg)](studio-next/) · [Wave 03 evidence](docs/WAVE-03.md)

</div>

## Delivery cockpit / Projektsteuerung

[![Roadmap — 100 phases](assets/cockpit/roadmap.svg)](docs/ROADMAP.md) [![Progress — evidence](assets/cockpit/progress.svg)](docs/PROGRESS.md) [![Plan — next gates](assets/cockpit/plan.svg)](docs/PLAN.md)

[![Handoff — engineering](assets/cockpit/handoff.svg)](docs/HANDOFF.md) [![Handover — operations](assets/cockpit/handover.svg)](docs/HANDOVER.md) [![Evidence — CI logs](assets/cockpit/evidence.svg)](docs/EVIDENCE.md)

[Roadmap](docs/ROADMAP.md) · [Progress](docs/PROGRESS.md) · [Plan](docs/PLAN.md) · [Handoff](docs/HANDOFF.md) · [Handover](docs/HANDOVER.md) · [Evidence](docs/EVIDENCE.md)

## Status / Lieferstatus

| Verified scoped / Geprüft | Partial / Teilabnahme | Open / Offen |
|---:|---:|---:|
| 79/100 | 21/100 | 0/100 |

[![Specification CI](https://github.com/Pierreg99/Spec-OM/actions/workflows/ci.yml/badge.svg)](https://github.com/Pierreg99/Spec-OM/actions/workflows/ci.yml)

Exact baseline: [8196fb0 · CI 49747594512](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512) — all four jobs passed. Linux Xvfb window/local page-load, Windows/macOS process/local page-load and native SDK gates verified within their documented scope. 84 Node, 50 Python, 990 official schema cases passed (216 excluded, 4 policy-blocked). See [Progress](docs/PROGRESS.md) for detailed receipts and scope. No production release.

## Engineering areas / Entwicklungsbereiche

| Area | Capability in this branch |
|---|---|
| Core, schema | Versioned requirements, strict JSON subset, bounded local references |
| API, MCP | OpenAPI/AsyncAPI structural checks; MCP tools/resources/prompts manifests |
| Registry, database | Local SQLite storage, constrained DDL, conservative migration report |
| Hardware | Declared device profile and requirement comparison |
| AI, agents | Offline drafts, default-deny adapter policy, agent role contracts |
| Formal | Finite reachability; local TLC/Alloy adapter and models |
| Codegen, compatibility | Structural TS output, requirement diff, golden fixture |
| Architecture, security | ADR, threat model, role checks and policy gates |
| Requirements, testing | Dependency graph, trace coverage, positive/negative tests |
| SDK, CLI, Studio | ESM subpaths, local commands, static editor, Rust/WASM primitive |
| Workflow, masterclass | CI jobs, roadmap, bilingual learning modules |

## Quickstart

Node.js 22.13+; no npm dependencies. Node SQLite may emit an experimental warning.

```sh
npm run check
npm test
node src/cli.mjs spec examples/spec.json
node src/cli.mjs validate examples/spec.json examples/input.json
node src/cli.mjs schema-local examples/local-schema.json examples/local-input.json
node src/cli.mjs inspect-extended openapi examples/openapi.json
node src/cli.mjs inspect-extended asyncapi examples/asyncapi.json
node src/cli.mjs inspect-extended mcp examples/mcp.json
node src/cli.mjs registry-add local.db examples/spec.json
node src/cli.mjs registry-get local.db example 1.0.0
node src/cli.mjs database-ddl examples/database.json
node src/cli.mjs device examples/device.json examples/device-requirements.json
node src/cli.mjs trace examples/trace-spec.json examples/trace-links.json
node src/cli.mjs generate examples/spec.json
node src/cli.mjs model examples/model.json
```

Local studio: `python3 -m http.server 8000 --bind 127.0.0.1` from repository root; open http://127.0.0.1:8000/studio/. No public deployment.

## Architecture / Architektur

```mermaid
flowchart TD
  CLI[CLI] --> Core[Portable core]
  UI[Local SPEC Studio] --> Core
  Core --> Standards[Bounded validators]
  Core --> Domain[Database and device models]
  Core --> Trace[Traceability]
  CLI --> Registry[(SQLite registry)]
  Core --> AI[Offline provider gate]
  Core --> Formal[Finite model checker]
  CLI -. optional local integration .-> Tools[TLC and Alloy adapters]
  Native[Rust / WASM prototype] --> Evidence[CI and review]
  Standards --> Evidence
  Trace --> Evidence
  Registry --> Evidence
  Formal --> Evidence
```

## Learning & contribution / Lernen und Mitwirken

[Masterclass DE/EN](docs/MASTERCLASS.md) · [Roadmap](docs/ROADMAP.md) · [Agent profiles](AGENTS.md) · [ADR](docs/ADR-001.md) · [Security](SECURITY.md) · [Threat model](docs/THREAT-MODEL.md)

## Boundaries / Grenzen

JSON Schema, OpenAPI, AsyncAPI and MCP remain limited subset/structural checks, not normative certification. No physical GPU/embedded attestation, real paid AI provider, multi-user authentication or full Rust engine. Locked Tauri builds and scoped runtime smoke passed on Linux, Windows and macOS at the baseline above. Full native interaction and assistive-technology acceptance remain open. React/Monaco browser smoke is verified. TLC/Alloy models and adapters require actual trusted external tool execution. Native/WASM is a small compatibility primitive. Browser acceptance and release gates are separate. No automatic merge.

## Wave 03 — Standards and Studio Next
- [Standards engine](standards/): Draft 2020-12, OpenAPI document validation, GraphQL SDL/query, restricted YAML, XSD 1.0, Protobuf descriptor roundtrip.
- [Studio Next](studio-next/): React/Monaco local editor. Install `npm --prefix studio-next ci --ignore-scripts`, build `npm --prefix studio-next run build`, serve repository root on loopback and open `/studio-next/dist/`.
- [Formal verification](formal/): TLC and Alloy actual checker script with expected counterexamples. Review [security boundaries](docs/WAVE-03.md) before running.
- `node src/cli.mjs schema-diff OLD NEW`: conservative subset comparison, unknown means review. Rust/WASM capability ABI v1, not a full native spec engine.
- CI acceptance and resolved dependency artifacts are linked in [PR #1](https://github.com/Pierreg99/Spec-OM/pull/1). No claims of complete standard certification or production deployment.

## Wave 04 — Protocol and supply-chain lab
[Wave 04 evidence](docs/WAVE-04.md) · [Official schema pins](standards/schema-sources.json) · [C ABI](rust/include/spec_lab.h) · [Python version lock](standards/requirements.lock.txt). Full normative conformance and release remain evidence-gated.
Wave 04 npm replay: [committed lock](studio-next/package-lock.json) · [CI evidence](docs/WAVE-04.md).
## Wave 05
[Verified Wave 04 closure and new local protocol runtime](docs/WAVE-05.md) · [MCP stdio](standards/mcp_stdio.py) · [AsyncAPI semantic links](standards/asyncapi_semantics.py).
## Wave 06
[Engineering evidence](docs/WAVE-06.md) · [Cross-format import](standards/spec_import.py) · [Workflow policy](standards/workflow_policy.py) · [Architecture graph](src/architecture.mjs) · [Offline evaluation](src/evaluation.mjs).
## Wave 07
[Evidence](docs/WAVE-07.md) · [Local HTTP](standards/mcp_http.py) · [Registry roles](src/registry-access.mjs) · [Local role runtime](src/agent-runtime.mjs). No public deployment.

## Wave 07 continuation
[Evidence](docs/WAVE-07-CONTINUATION.md) · [Official test-suite pins](standards/upstream-suite.json) · [Native codegen](src/native-codegen.mjs) · [Liveness model](formal/ApprovalLiveness.cfg). New gates pending CI.
## Wave 08 — Delivery contracts
[Evidence](docs/WAVE-08.md) · [Hardware](src/hardware.mjs) · [Migration](src/migration-guide.mjs) · [Acceptance dashboard](src/acceptance.mjs) · [Rollback plan](src/release-plan.mjs) · [Desktop source](studio-next/src-tauri/) · [Local package smoke](scripts/package-smoke.mjs). No release or publication authorization implied.
## Wave 09 — Acceptance engineering
[Evidence](docs/WAVE-09.md) · [Native desktop smoke](scripts/desktop-smoke.sh) · [Isolated rollback](scripts/rollback-smoke.mjs) · [Official schema fixture pins](standards/upstream-suite.json). Native build and lock replay require actual CI evidence; no publication.
## Wave 10 — Exact locked desktop
[Evidence](docs/WAVE-10.md) · [Original Cargo.lock](studio-next/src-tauri/Cargo.lock) · [C++ ABI](rust/examples/capability_smoke.cpp) · [Python ABI](rust/examples/capability_smoke.py). Linux native execution verified at Wave 09; locked replay pending.
## Wave 11 — corrective validation and native SDK
[Evidence](docs/WAVE-11.md) · [Unicode regex profile](standards/regex_profile.py) · [Native Python SDK](rust/python/spec_lab.py). Locked desktop replay remains evidence-gated.

## Wave 12 — staged platform and security acceptance
[Evidence](docs/WAVE-12.md) · [RustSec gate](scripts/rustsec-audit.py) · [Portable native smoke](scripts/portable-native-smoke.py). Historical Wave 12 gates now have a successful exact-main replay; see Progress for current baseline and limitations.
