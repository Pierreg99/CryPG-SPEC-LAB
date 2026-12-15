# Architecture / Architektur
The portable ECMAScript core exposes verifySpec, validate, inspectContract, registry, compareRequirements, authorizeCall, generateType, checkModel and draftRequirements. The CLI accepts local JSON files, and the static Studio imports the same module. No code execution from input, remote refs, external calls or database service.

## Boundaries / Grenzen
- JSON Schema: explicit primitive/object/array types, properties, required, boolean additionalProperties, items, scalar enum, numeric and string bounds. Other keywords fail closed. No general dialect compliance.
- OpenAPI 3.0/3.1, AsyncAPI 3.0 and MCP tool manifests: limited structural checks, no protocol runtime or normative certification.
- Authorization: pure role-policy check for a trusted caller context; identity verification must happen upstream.
- Registry: process-local immutable snapshots; no persistence or concurrency guarantees across processes.
- Formal model: exhaustive reachability over the provided finite graph only, not TLA+ or Alloy.
- TypeScript output: structural approximation, runtime constraints remain necessary.
- Offline requirements drafts: human review required; no LLM is invoked.

DE: Der portable Kern ist gemeinsam für CLI und Studio nutzbar. Externe Referenzen, Netzwerkzugriffe, persistente Registry, echte KI-Provider und vollständige Normkonformität sind nicht Bestandteil dieser Etappe.

## Next architecture decision
Keep core portable; evaluate full standards validators, persistent registry and formal tool adapters separately. Rust/WASM and React/Tauri remain candidates, not implemented architecture.

## Wave 2 / Etappe 2
[ADR-001](ADR-001.md) supersedes the earlier in-memory-only scope. SQLite is local; standards.mjs extends the subset with local pointer resolution and structural checks. domain.mjs checks declared data models and hardware profiles; provider.mjs gates trusted adapters; trace.mjs computes dependency order. Native/WASM bitmask prototype and external formal adapters are isolated. Full standards conformance, network services, browser acceptance and external checker proofs remain separate gates.
