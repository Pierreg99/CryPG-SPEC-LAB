# Progress / Fortschritt

Evidence snapshot: `8196fb0acedf1ffa1390bb081fe975dba332f561` (main), [CI 49747594512](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512), all four jobs successful. This is a historical exact-revision receipt, not a claim about a future documentation commit.

| State / Status | Count / Anzahl |
|---|---:|
| V — verified named scope | 79 |
| I — implemented / partially accepted | 21 |
| O — open | 0 |
| Total | 100 |

The [roadmap](ROADMAP.md) remains the phase ledger; no blanket promotion based on a green workflow. Remaining I: 10, 14, 18, 20, 29, 35, 36, 37, 38, 42, 43, 44, 89, 90, 91, 92, 93, 94, 95, 96, 97.

| Gate / Prüfung | Result / Ergebnis | Job |
|---|---|---|
| Node / Python | 84 / 50 passed | [checks](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887190) |
| Official schema suite | 990 passed, 216 excluded, 4 policy-blocked | [checks](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887190) |
| TypeScript, local package, isolated rollback, Chromium/dashboard | Passed | [checks](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887190) |
| Linux Tauri | Locked build, Xvfb visible window and local page load passed | [checks](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887190) |
| Rust, WASM, C/C++/Python ABI | 6 Rust; 5 each WASM/C/C++/Python ABI; 7 Python SDK checks | [rust-wasm](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887604) |
| Formal models | TLC and Alloy, expected negative control | [rust-wasm](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887604) |
| npm audit | 0 findings in recorded run | [checks](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887190) |
| RustSec | 0 vulnerabilities/warnings, pinned snapshot e6a4960f44887d97ef7978baf51dbfcb12c89ef2; yanked check NOT_RUN | [rust-wasm](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153250887604) |
| Windows | Process alive/local page-load and 7 SDK checks | [windows](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153252814508) |
| macOS | Process alive/local page-load and 7 SDK checks | [macOS](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512/job/153254508308) |

DE: Diese Abnahmen gelten nur für die genannten Prüfumfänge. Native Accessibility, physische Geräte, vollständige Normkonformität, Produktionsbetrieb und Paketveröffentlichung sind nicht abgenommen. EN: Full compliance, native accessibility, physical hardware, production operation and publication remain unverified. See [Evidence](EVIDENCE.md) and [Plan](PLAN.md).
