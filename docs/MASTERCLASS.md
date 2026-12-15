# Engineering Masterclass / Masterclass
| Module | EN exercise | DE Übung |
|---|---|---|
| 1 Requirements | Read examples/spec.json; add a unique requirement | Anforderung mit eindeutiger ID ergänzen |
| 2 Schema | Validate valid input; remove mode and retry | Gültige Eingabe prüfen, Pflichtfeld entfernen |
| 3 API contracts | Inspect OpenAPI example; remove responses | OpenAPI-Beispiel prüfen, responses entfernen |
| 4 Events | Inspect AsyncAPI fixture; remove channels | AsyncAPI-Beispiel prüfen, channels entfernen |
| 5 MCP | Duplicate a tool name and inspect | Tool-Namen doppeln und prüfen |
| 6 Security | Run negative role and input tests | Negative Rollen- und Eingabetests ausführen |
| 7 Formal models | Mark approved as forbidden, run model command | approved als verboten markieren, Gegenbeispiel prüfen |
| 8 Generation | Generate TypeScript; compare output with schema | TypeScript erzeugen und mit Schema vergleichen |
| 9 Studio | Start local server; enter invalid JSON and fix it | Lokalen Editor starten, JSON-Fehler beheben |
| 10 Delivery | Run checks; inspect CI and evidence | Tests und CI-Nachweise prüfen |

Use the Quickstart in README. Full standards courses, formal languages, hardware, native SDKs and deployment are future modules. / Vollständige Normenkurse und native Integrationen stehen aus.

## Advanced labs / Vertiefung
| Module | EN exercise | DE Übung |
|---|---|---|
| 11 Local refs | Validate local-schema.json with local-input.json; try a remote ref | Lokale Referenz prüfen; externe URL muss scheitern |
| 12 Persistence | registry-add then registry-get using a temporary SQLite file | Speichern und in neuem Prozess lesen |
| 13 SQL models | database-ddl examples/database.json; review primary key | DDL erzeugen; Primärschlüssel prüfen |
| 14 Hardware | device examples/device.json examples/device-requirements.json; raise memory requirement | Geräteprofil gegen erhöhten RAM-Bedarf prüfen |
| 15 Traceability | trace examples/trace-spec.json examples/trace-links.json; add a cycle | Abhängigkeiten und Zyklus prüfen |
| 16 AI policy | Run offline and fake-provider denial tests | Offline-Entwurf und Kostenfreigabe testen |
| 17 Formal tools | Review formal/Approval.tla and approval.als; run locally installed trusted engines separately | Modelle mit lokal installierten Prüfern separat verifizieren |
| 18 Rust/WASM | cargo test --manifest-path rust/Cargo.toml; build WASM and call exports | Native Tests und WASM-Exports prüfen |
| 19 Extended contracts | inspect-extended openapi examples/openapi.json; remove description | Antwortbeschreibung entfernen und Fehler prüfen |
| 20 Security review | Read THREAT-MODEL.md and reproduce negative tests | Bedrohungsmodell lesen und Negativtests wiederholen |
