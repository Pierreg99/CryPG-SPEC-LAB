# Handoff / Entwicklungsübergabe

Source baseline: `8196fb0acedf1ffa1390bb081fe975dba332f561`; target: documentation feature branch `astra/docs-cockpit-wave13` (resolve its actual HEAD before use). [Exact baseline CI](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512).

Goal: review the documentation cockpit and then execute the next bounded batch from [Plan](PLAN.md). Roles: SPEC-DOCS for this patch, SPEC-TEST for evidence and SPEC-ASTRA for prioritization. These are responsibilities, not running agents.

Allowed paths for this documentation patch: README.md, docs/ROADMAP.md, docs/PROGRESS.md, docs/PLAN.md, docs/HANDOFF.md, docs/HANDOVER.md, docs/EVIDENCE.md, assets/cockpit/*.svg, scripts/check-docs.py and the single CI documentation-gate insertion. No runtime, lockfile, release or visibility change.

Acceptance: 100 unique roadmap rows, counts match Progress; every local navigation path and README anchor exists; SVGs parse with title/desc and no active/remote content; current-head CI and actual GitHub rendering are independent gates. Do not mark the accessibility phase complete from static checks alone. Record source and target SHA, exact failed step, test output and remaining gaps. See [Handover](HANDOVER.md) for recovery. No force-push or merge without review.
