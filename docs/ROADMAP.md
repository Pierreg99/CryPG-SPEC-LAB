# 100 phases / 100 Phasen
Priority: core and contract safety before integration; verification before release. I = implemented source or document (not necessarily accepted), O = open. V = previously verified for the named scope; the status ledger is reconciled conservatively against [Progress](PROGRESS.md). I may mean a partial implementation (e.g. normative validation only for JSON Schema/OpenAPI, not all standards). Adapter source is not proof of external-tool execution. See EVIDENCE for executed checks.

| Phase | Area | Deliverable | Status |
|---:|---|---|---|
| 1 | Specification Core | Spec identity and stable version | V |
| 2 | Specification Core | Unique requirements and acceptance | V |
| 3 | Specification Core | Strict schema subset | V |
| 4 | Specification Core | Persistent spec parser | V |
| 5 | Specification Core | Cross-format normalization | V |
| 6 | AI Specification Engine | Offline requirement drafts | V |
| 7 | AI Specification Engine | Provider interface | V |
| 8 | AI Specification Engine | Structured generation | V |
| 9 | AI Specification Engine | Cost controls | V |
| 10 | AI Specification Engine | AI evaluation | I |
| 11 | API Engineering | OpenAPI structural inspector | V |
| 12 | API Engineering | AsyncAPI structural inspector | V |
| 13 | API Engineering | GraphQL contracts | V |
| 14 | API Engineering | Full normative validation | I |
| 15 | API Engineering | API runtime integration | V |
| 16 | MCP Specifications | Tool manifest structural inspector | V |
| 17 | MCP Specifications | Duplicate tool rejection | V |
| 18 | MCP Specifications | Resources and prompts | I |
| 19 | MCP Specifications | Protocol runtime | V |
| 20 | MCP Specifications | Conformance tests | I |
| 21 | Database Specifications | Data model spec | V |
| 22 | Database Specifications | Migration contracts | V |
| 23 | Database Specifications | SQL adapters | V |
| 24 | Database Specifications | Database registry | V |
| 25 | Database Specifications | Database integration tests | V |
| 26 | Schema Engineering | Scalar and object validation | V |
| 27 | Schema Engineering | Array and enum validation | V |
| 28 | Schema Engineering | XML/YAML/Protobuf | V |
| 29 | Schema Engineering | Full JSON Schema dialect | I |
| 30 | Schema Engineering | Reference resolution policy | V |
| 31 | Hardware Specifications | Device schema | V |
| 32 | Hardware Specifications | Hardware requirements | V |
| 33 | Hardware Specifications | GPU/CPU profiles | V |
| 34 | Hardware Specifications | Embedded contracts | V |
| 35 | Hardware Specifications | Device validation | I |
| 36 | Architecture Engineering | Core boundary architecture | I |
| 37 | Architecture Engineering | Architecture diagram | I |
| 38 | Architecture Engineering | ADRs | I |
| 39 | Architecture Engineering | Dependency graph | V |
| 40 | Architecture Engineering | Architecture lint | V |
| 41 | Security Specifications | Role allowlist and negative test | V |
| 42 | Security Specifications | Local security policy | I |
| 43 | Security Specifications | Threat model | I |
| 44 | Security Specifications | Fuzz testing | I |
| 45 | Security Specifications | Authentication integration | V |
| 46 | Formal Verification | Finite graph reachability | V |
| 47 | Formal Verification | Counterexample traces | V |
| 48 | Formal Verification | TLA+ adapter | V |
| 49 | Formal Verification | Alloy adapter | V |
| 50 | Formal Verification | Liveness verification | V |
| 51 | Workflow Specifications | CI workflow source | V |
| 52 | Workflow Specifications | CI execution acceptance | V |
| 53 | Workflow Specifications | Workflow schema | V |
| 54 | Workflow Specifications | Workflow policy lint | V |
| 55 | Workflow Specifications | Release rollback | V |
| 56 | Code Generator | TypeScript structural output | V |
| 57 | Code Generator | Generator injection guard | V |
| 58 | Code Generator | TypeScript compile test | V |
| 59 | Code Generator | Rust/Python generation | V |
| 60 | Code Generator | Golden fixtures | V |
| 61 | Contract Testing | Positive cases | V |
| 62 | Contract Testing | Negative malformed inputs | V |
| 63 | Contract Testing | CLI end-to-end acceptance | V |
| 64 | Contract Testing | Protocol integration | V |
| 65 | Contract Testing | Fuzz and property tests | V |
| 66 | Compatibility Engine | Requirement diff | V |
| 67 | Compatibility Engine | Removed and changed review gate | V |
| 68 | Compatibility Engine | Schema compatibility | V |
| 69 | Compatibility Engine | Semver policy | V |
| 70 | Compatibility Engine | Migration guidance | V |
| 71 | Requirements Engineering | Requirement identity | V |
| 72 | Requirements Engineering | Acceptance text | V |
| 73 | Requirements Engineering | Traceability matrix | V |
| 74 | Requirements Engineering | Requirement dependencies | V |
| 75 | Requirements Engineering | Acceptance dashboard | V |
| 76 | Specification Registry | In-memory immutable versions | V |
| 77 | Specification Registry | Snapshot isolation | V |
| 78 | Specification Registry | Persistent database | V |
| 79 | Specification Registry | Search and metadata | V |
| 80 | Specification Registry | Access controls | V |
| 81 | SPEC Studio | Static JSON editor source | V |
| 82 | SPEC Studio | Local validate/generate UI source | V |
| 83 | SPEC Studio | Browser acceptance | V |
| 84 | SPEC Studio | React/Monaco studio | V |
| 85 | SPEC Studio | Tauri desktop | V |
| 86 | SDK & CLI | ECMAScript module SDK | V |
| 87 | SDK & CLI | Local CLI source | V |
| 88 | SDK & CLI | CLI runtime acceptance | V |
| 89 | SDK & CLI | Rust/WASM SDK | I |
| 90 | SDK & CLI | Published packages | I |
| 91 | Engineering Masterclass | Bilingual starter exercises | I |
| 92 | Engineering Masterclass | Hypervisual README and CTAs | I |
| 93 | Engineering Masterclass | Full standards curriculum | I |
| 94 | Engineering Masterclass | Advanced hands-on labs | I |
| 95 | Engineering Masterclass | Accessibility/link acceptance | I |
| 96 | Agent Engineering | Bounded role definitions | I |
| 97 | Agent Engineering | Evidence policy | I |
| 98 | Agent Engineering | Agent runtime | V |
| 99 | Agent Engineering | Multi-agent orchestration | V |
| 100 | Agent Engineering | Budget and approval enforcement | V |

## Delivery navigation / Liefernavigation
[Progress](PROGRESS.md) · [Plan](PLAN.md) · [Handoff](HANDOFF.md) · [Handover](HANDOVER.md). 79 V / 21 I / 0 O; verified scopes are not production readiness. See the latest exact-revision receipts before promoting a phase.
