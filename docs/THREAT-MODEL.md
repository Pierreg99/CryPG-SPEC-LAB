# Threat model / Bedrohungsmodell
Assets: versioned contracts, local SQLite file, trusted provider context, generated code and test evidence.
Trust boundaries: local JSON input → validators; caller-provided identity → role check; provider adapter → generated drafts; trusted local tool JAR → subprocess.
Threats and controls:
| Threat | Control | Residual risk |
|---|---|---|
| Remote ref / SSRF | Local-only acyclic pointer resolution | Full dialect/ref behavior unimplemented |
| SQL injection | Parameter binding and restricted DDL identifiers | Local database file access remains OS responsibility |
| Paid API calls | Default-deny external adapters and pre-reserved declared ceiling | Adapter can misreport spend; real billing integration absent |
| Agent injection | Treat generated content as draft | Human review required |
| Tool execution | No shell; bounded timeout and output | JAR/model must be trusted; not a sandbox |
| Resource exhaustion | Input and graph limits | Fuzz and browser stress testing pending |
DE: Keine öffentliche Bereitstellung. Identität, Dateirechte, Anbieterabrechnung und Tool-Isolation sind vor Produktivbetrieb separat abzusichern.