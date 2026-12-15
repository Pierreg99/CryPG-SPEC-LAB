# 100 phases / 100 Phasen
Priority: core and contract safety before integration; verification before release. I = implemented source or document (not necessarily accepted), O = open. V = previously verified for the named scope in Wave 1 or Wave 2; Wave 3 acceptance is recorded separately. I may mean a partial implementation (e.g. normative validation only for JSON Schema/OpenAPI, not all standards). Adapter source is not proof of external-tool execution. See EVIDENCE for executed checks.

| Phase | Area | Deliverable | Status |
|---:|---|---|---|
| 1 | Specification Core | Spec identity and stable version | V |
| 2 | Specification Core | Unique requirements and acceptance | V |
| 3 | Specification Core | Strict schema subset | V |
| 4 | Specification Core | Persistent spec parser | O |
| 5 | Specification Core | Cross-format normalization | O |
| 6 | AI Specification Engine | Offline requirement drafts | V |
| 7 | AI Specification Engine | Provider interface | V |
| 8 | AI Specification Engine | Structured generation | V |
| 9 | AI Specification Engine | Cost controls | V |
| 10 | AI Specification Engine | AI evaluation | O |
| 11 | API Engineering | OpenAPI structural inspector | V |
| 12 | API Engineering | AsyncAPI structural inspector | V |
| 13 | API Engineering | GraphQL contracts | I |
| 14 | API Engineering | Full normative validation | I |
| 15 | API Engineering | API runtime integration | O |
| 16 | MCP Specifications | Tool manifest structural inspector | V |
| 17 | MCP Specifications | Duplicate tool rejection | V |
| 18 | MCP Specifications | Resources and prompts | I |
| 19 | MCP Specifications | Protocol runtime | O |
| 20 | MCP Specifications | Conformance tests | O |
| 21 | Database Specifications | Data model spec | V |
| 22 | Database Specifications | Migration contracts | V |
| 23 | Database Specifications | SQL adapters | V |
| 24 | Database Specifications | Database registry | V |
| 25 | Database Specifications | Database integration tests | V |
| 26 | Schema Engineering | Scalar and object validation | V |
| 27 | Schema Engineering | Array and enum validation | V |
| 28 | Schema Engineering | XML/YAML/Protobuf | I |
| 29 | Schema Engineering | Full JSON Schema dialect | O |
| 30 | Schema Engineering | Reference resolution policy | V |
| 31 | Hardware Specifications | Device schema | V |
| 32 | Hardware Specifications | Hardware requirements | V |
| 33 | Hardware Specifications | GPU/CPU profiles | O |
| 34 | Hardware Specifications | Embedded contracts | O |
| 35 | Hardware Specifications | Device validation | O |
| 36 | Architecture Engineering | Core boundary architecture | I |
| 37 | Architecture Engineering | Architecture diagram | I |
| 38 | Architecture Engineering | ADRs | I |
| 39 | Architecture Engineering | Dependency graph | O |
| 40 | Architecture Engineering | Architecture lint | O |
| 41 | Security Specifications | Role allowlist and negative test | V |
| 42 | Security Specifications | Local security policy | I |
| 43 | Security Specifications | Threat model | I |
| 44 | Security Specifications | Fuzz testing | O |
| 45 | Security Specifications | Authentication integration | O |
| 46 | Formal Verification | Finite graph reachability | V |
| 47 | Formal Verification | Counterexample traces | V |
| 48 | Formal Verification | TLA+ adapter | I |
| 49 | Formal Verification | Alloy adapter | I |
| 50 | Formal Verification | Liveness verification | O |
| 51 | Workflow Specifications | CI workflow source | V |
| 52 | Workflow Specifications | CI execution acceptance | V |
| 53 | Workflow Specifications | Workflow schema | O |
| 54 | Workflow Specifications | Workflow policy lint | O |
| 55 | Workflow Specifications | Release rollback | O |
| 56 | Code Generator | TypeScript structural output | V |
| 57 | Code Generator | Generator injection guard | V |
| 58 | Code Generator | TypeScript compile test | O |
| 59 | Code Generator | Rust/Python generation | O |
| 60 | Code Generator | Golden fixtures | V |
| 61 | Contract Testing | Positive cases | V |
| 62 | Contract Testing | Negative malformed inputs | V |
| 63 | Contract Testing | CLI end-to-end acceptance | V |
| 64 | Contract Testing | Protocol integration | O |
| 65 | Contract Testing | Fuzz and property tests | O |
| 66 | Compatibility Engine | Requirement diff | V |
| 67 | Compatibility Engine | Removed and changed review gate | V |
| 68 | Compatibility Engine | Schema compatibility | I |
| 69 | Compatibility Engine | Semver policy | I |
| 70 | Compatibility Engine | Migration guidance | O |
| 71 | Requirements Engineering | Requirement identity | V |
| 72 | Requirements Engineering | Acceptance text | V |
| 73 | Requirements Engineering | Traceability matrix | V |
| 74 | Requirements Engineering | Requirement dependencies | V |
| 75 | Requirements Engineering | Acceptance dashboard | O |
| 76 | Specification Registry | In-memory immutable versions | V |
| 77 | Specification Registry | Snapshot isolation | V |
| 78 | Specification Registry | Persistent database | V |
| 79 | Specification Registry | Search and metadata | V |
| 80 | Specification Registry | Access controls | O |
| 81 | SPEC Studio | Static JSON editor source | I |
| 82 | SPEC Studio | Local validate/generate UI source | I |
| 83 | SPEC Studio | Browser acceptance | I |
| 84 | SPEC Studio | React/Monaco studio | I |
| 85 | SPEC Studio | Tauri desktop | O |
| 86 | SDK & CLI | ECMAScript module SDK | V |
| 87 | SDK & CLI | Local CLI source | V |
| 88 | SDK & CLI | CLI runtime acceptance | V |
| 89 | SDK & CLI | Rust/WASM SDK | I |
| 90 | SDK & CLI | Published packages | O |
| 91 | Engineering Masterclass | Bilingual starter exercises | I |
| 92 | Engineering Masterclass | Hypervisual README and CTAs | I |
| 93 | Engineering Masterclass | Full standards curriculum | O |
| 94 | Engineering Masterclass | Advanced hands-on labs | I |
| 95 | Engineering Masterclass | Accessibility/link acceptance | I |
| 96 | Agent Engineering | Bounded role definitions | I |
| 97 | Agent Engineering | Evidence policy | I |
| 98 | Agent Engineering | Agent runtime | O |
| 99 | Agent Engineering | Multi-agent orchestration | O |
| 100 | Agent Engineering | Budget and approval enforcement | O |
