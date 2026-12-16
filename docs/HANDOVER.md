# Handover / Betriebsübergabe

Maintainer: repository owner; role contacts via [AGENTS.md](../AGENTS.md). Baseline `8196fb0acedf1ffa1390bb081fe975dba332f561`, [CI receipt](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512). No production deployment or published package is authorized.

## Runbook / Betrieb
1. Check branch HEAD, [Progress](PROGRESS.md), [workflow](../.github/workflows/ci.yml) and [evidence](EVIDENCE.md).
2. From repository root run `python3 scripts/check-docs.py`, `npm run check` and `npm test`. For standards follow [standards setup](../standards/README.md).
3. For the editor use the [Studio Next instructions](../studio-next/README.md); for desktop use [Tauri setup](../studio-next/src-tauri/README.md). Preserve original Cargo.lock and run locked builds only.
4. Review the four staged CI jobs and exact-head logs. Windows/macOS process/page-load checks are not full native interaction or accessibility certification.
5. If a change fails, stop release, retain logs and artifacts, restore the reviewed baseline using a new revert commit if authorized. [Isolated rollback rehearsal](../scripts/rollback-smoke.mjs) does not deploy anything.

## Known gaps / Bekannte Grenzen
Full standards and accessibility certification, physical GPU/embedded validation, yanked/OS advisory scope and production release remain incomplete. See [security policy](../SECURITY.md), [threat model](THREAT-MODEL.md), [Plan](PLAN.md). No credentials in docs. Package publication, paid APIs and merges require separate approval.
