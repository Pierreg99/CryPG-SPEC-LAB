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

## Wave 03 / Normenlabor
| Module | EN exercise | DE Übung |
|---|---|---|
| 21 JSON Schema | Run Draft 2020-12 composition and local-ref tests | Komposition, unevaluatedProperties und Referenzen prüfen |
| 22 OpenAPI/GraphQL | Remove response description; query unknown field | Antwortbeschreibung und unbekanntes Feld testen |
| 23 YAML/XML | Reject duplicate keys, aliases, DTD and external schema | Doppelte Schlüssel, Aliase, DTD und externe Schemas sperren |
| 24 Protobuf | Build descriptor, serialize and decode a message | Descriptor erstellen und Binär-Roundtrip prüfen |
| 25 Compatibility | Widen numeric range; reject removed enum member | Wertebereich erweitern, Enum-Änderung bewerten |
| 26 Semver | Try major and minor increments for a breaking change | Major-/Minor-Regel prüfen |
| 27 React/Monaco | Build Studio Next; run browser smoke | Studio bauen, Browser-Tests ausführen |
| 28 TLA+ | Run TLC and check expected negative invariant | Positivprüfung und Gegenbeispiel nachvollziehen |
| 29 Alloy | Check bounded assertion, witness and counterexample | Begrenzte SAT-Prüfung mit Zeugen |
| 30 WASM SDK | Call versioned capability SDK, test uint32 boundary | Versionierte WASM-Schnittstelle und Grenzwert prüfen |

## Wave 04 / Protokoll- und Lieferkettenlabor
| Module | EN exercise | DE Übung |
|---|---|---|
| 31 AsyncAPI | Validate both published schema versions, remove required info | Beide Versionen prüfen, Pflichtfeld entfernen |
| 32 MCP | Validate tools/call request and arguments; change version | Request und Argumente prüfen, Version ändern |
| 33 Supply chain | Compare TLC publisher SHA-1 and pinned SHA-256 | Prüfsummen vergleichen; Vertrauensgrenzen dokumentieren |
| 34 Native ABI | Compile C consumer against Rust shared library | C-Programm gegen native Rust-Bibliothek linken |
| 35 Frontend maintenance | Replace private Monaco imports; audit and browser smoke | Öffentliche Schnittstelle, Audit und Browsertests prüfen |

## Wave 05 / Lokale Protokollintegration
| Module | EN exercise | DE Übung |
|---|---|---|
| 36 MCP stdio | Run subprocess discovery/list/echo test; send unsupported version | Discovery, Liste, Echo und falsche Version prüfen |
| 37 AsyncAPI links | Break operation channel/message reference; inspect rejection | Kanal-/Nachrichtenreferenz absichtlich ungültig machen |
| 38 Bounded transport | Send malformed, duplicate or oversized frame | Fehlerhafte, doppelte und zu große Nachrichten prüfen |

## Wave 06 / Engineering contracts
| Module | EN exercise | DE Übung |
|---|---|---|
| 39 Import | Normalize equivalent JSON and YAML, reopen SQLite | JSON/YAML normalisieren und Registry erneut öffnen |
| 40 Architecture | Introduce a dependency cycle and layer violation | Zyklus und Schichtverletzung erkennen |
| 41 Draft evaluation | Change draft text and falsely mark accepted | Veränderten Entwurf und falsche Abnahme erkennen |
| 42 Workflow policy | Reject elevated permissions and unbounded runner | Überhöhte Rechte und fehlende Limits erkennen |
| 43 Property tests | Replay deterministic seeds | Reproduzierbare Zufallsfälle prüfen |

## Wave 07 / Local runtime security
| Module | EN exercise | DE Übung |
|---|---|---|
| 44 HTTP | Test authenticated loopback requests and wrong Host | Loopback-Anfrage und falschen Host prüfen |
| 45 Registry roles | Reader denied write, writer creates version | Leser-/Schreiberrechte prüfen |
| 46 Agent roles | Run approved local mission with step budget | Lokale Rollen mit Schrittbudget ausführen |
| 47 Schema dialect | Test prefixItems, contains, dynamicRef | Dialektmerkmale und lokale Referenzen prüfen |

## Wave 07 continuation
| Module | EN exercise | DE Übung |
|---|---|---|
| 48 Official schema suite | Verify Git blobs and run dialect-filtered cases | Upstream-Hashes und Dialekt-Testfälle prüfen |
| 49 Native DTOs | Compile and execute generated Rust/Python | Generierten Rust-/Python-Code ausführen |
| 50 Formal liveness | Compare fair and unfair approval model | Faires Modell und Gegenbeispiel vergleichen |

## Wave 08 / Delivery lab
| Module | EN exercise | DE Übung |
|---|---|---|
| 51 Hardware | Compare CPU/GPU features and memory | CPU-/GPU-Merkmale und Speicher vergleichen |
| 52 Embedded | Reject insufficient RAM and interfaces | Fehlenden RAM und Schnittstellen erkennen |
| 53 Host observation | Distinguish measured host values from declarations | Messwerte und deklarierte Werte trennen |
| 54 Migration | Review removed requirements and semver | Entfernte Anforderungen und Semver prüfen |
| 55 Acceptance | Reject stale evidence and blocked dependencies | Veraltete Nachweise und Blocker erkennen |
| 56 Release rehearsal | Require checksum and approval, never auto-deploy | Prüfsumme und Freigabe vor Rollback prüfen |
| 57 TypeScript | Compile generated type with expected negative cases | Generierten Typ mit Negativfällen kompilieren |
| 58 Package | Install private tarball offline and import SDK | Privates Paket lokal installieren |
| 59 Desktop | Build relative assets; check platform prerequisites | Desktop-Assets und Plattformvoraussetzungen prüfen |

## Wave 09 / Acceptance engineering
| Module | EN exercise | DE Übung |
|---|---|---|
| 60 Native desktop | Resolve Cargo lock, launch real WebKit window under Xvfb | Cargo-Lock auflösen und WebKit-Fenster starten |
| 61 Evidence dashboard | Compare current and stale synthetic receipts | Aktuelle und veraltete Beispielbelege vergleichen |
| 62 Rollback | Rehearse restore in isolated temporary directory | Isolierte Wiederherstellung mit Prüfsumme |
| 63 HTTP security | Reject ambiguous singleton headers | Mehrdeutige HTTP-Header ablehnen |
| 64 Official schema suite | Run expanded dialect-filtered pinned fixtures | Erweiterte offizielle Testfälle ausführen |

## Wave 10 / Reproducible delivery
| Module | EN exercise | DE Übung |
|---|---|---|
| 65 Lockfile integrity | Compare artifact SHA-256 and Git blob | Original-Lockfile und Git-Blob prüfen |
| 66 Native consumers | Compile C++ and load the shared library from Python | C++ und Python gegen native Bibliothek testen |
| 67 Accessibility | Test landmarks, keyboard activation and text contrast | Semantik, Tastatur und Kontrast prüfen |

## Wave 11
| Module | EN exercise | DE Übung |
|---|---|---|
| 68 Regex profile | Compare Unicode letters, digits and unsupported escapes | Unicode-Buchstaben und Profilgrenzen prüfen |
| 69 Lock inventory | Check registry source and hash metadata | Quellen und Prüfsummenmetadaten prüfen |
| 70 Native SDK | Reject invalid masks and verify ABI version | Ungültige Masken und ABI-Version prüfen |

## Wave 12 / Security and platform gates
| Module | EN exercise | DE Übung |
|---|---|---|
| 71 Portable SDK | Build on Windows/macOS and load native library | Native Bibliothek unter Windows/macOS laden |
| 72 Advisory audit | Verify tool hash and database revision; inspect findings | Tool-Prüfsumme, Datenbankrevision und Befunde prüfen |
| 73 Finite input | Reject overflowing and deeply nested JSON | Überlauf und tiefe JSON-Strukturen ablehnen |
