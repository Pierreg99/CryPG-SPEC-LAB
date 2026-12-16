# Plan / Umsetzungsplan

Baseline: `8196fb0acedf1ffa1390bb081fe975dba332f561`; [Progress](PROGRESS.md). Owner roles from [AGENTS.md](../AGENTS.md), not active autonomous agents. Max two development tasks; preserve current verified baseline, use draft PRs, no paid services or publication.

| Batch | Phase IDs | Owner | Dependency | Acceptance / Abnahme |
|---|---|---|---|---|
| A — security & contracts | 14,18,20,29,42,43,44 | SPEC-CONTRACT / SPEC-SECURITY | verified baseline | Expand upstream fixtures with explicit policy exclusions; reproduce negative cases; document advisory and threat-model limits |
| B — architecture & native SDK | 35,36,37,38,89 | SPEC-ARCHITECT / SPEC-TEST | A contract stability | Review ADRs, verify interfaces, platform SDK regression; physical devices require actual authorized hardware |
| C — documentation & accessibility | 91,92,93,94,95 | SPEC-DOCS / SPEC-STUDIO | A/B evidence | Runnable DE/EN exercises, path/anchor/XML audit, manual keyboard/screen-reader review in actual renderer; distinguish browser from native |
| D — agent & release governance | 10,96,97,90 | SPEC-ASTRA / SPEC-RELEASE | A–C acceptance | Evidence-backed offline evaluation, bounded role handoff, reproducible private packages; publication only with explicit separate approval |

The four batches cover all 21 partial phases; they are planned, not complete. Stop on CI failure, unknown cost or changed HEAD. Rollback: revert only the scoped feature commit after review; never rewrite history or regenerate the recovered desktop Cargo.lock. See [Handoff](HANDOFF.md) and [Handover](HANDOVER.md).
