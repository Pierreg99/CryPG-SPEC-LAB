# Evidence / Nachweise
## Foundation commit 6a488933e07e3be52a862087e5641a960e6dd888
- Push CI [49402410964](https://github.com/Pierreg99/CryPG-SPEC-LAB/actions/runs/49402410964): success; job logs confirm 29/29 Node tests, syntax checks and 7 CLI smoke commands.
- PR CI [49402412631](https://github.com/Pierreg99/CryPG-SPEC-LAB/actions/runs/49402412631): success.
- V in roadmap denotes previously verified foundation scope, not full standard compliance or current-commit acceptance.
## Wave 2
- 29 previously verified roadmap entries, 32 implemented source/doc entries pending specific acceptance, 39 open.
- Added regression, SQLite persistence, migration, local-reference, hardware profile, provider, traceability and negative CLI tests; Rust/WASM build/test job configured.
- Current-commit CI results: pending at authoring; see PR conversation for evidence tied to exact head. Browser, TLC/Alloy engine execution, physical device and production acceptance NOT_RUN.
- No paid AI calls or automatic merge. The external adapter's declared cost ceiling is not verified against a real provider.

## Wave 03
See [Wave 03](WAVE-03.md). Prior Wave 2 results are in [PR evidence](https://github.com/Pierreg99/CryPG-SPEC-LAB/pull/1#issuecomment-7715284746). New CI acceptance pending at authoring; only exact-commit job logs count.
## Wave 04
[Detailed audit and source pins](WAVE-04.md). Baseline run 49450228889 retained all 61 Node, 9 Python, 6 Rust, 5 WASM checks and actual TLC/Alloy execution. Studio build failed on private Monaco imports. New source changes require exact-head CI.
## Wave 05
[Wave 04 closure and Wave 05 scope](WAVE-05.md). Browser and native/formal jobs of a2b7163 passed. New protocol integration tests require new-head CI.
## Wave 06
[Baseline acceptance and bounded implementation](WAVE-06.md). Exact Wave 05 CI passed; new-head test execution pending.
## Wave 07
[Baseline and current scoped implementation](WAVE-07.md). Wave 06 CI passed; current-head acceptance pending.

## Wave 07 continuation
Baseline 49725897122 fully passed. [Evidence and scope](WAVE-07-CONTINUATION.md). New gates require exact-head CI.
## Wave 08
[Scope and baseline evidence](WAVE-08.md). New CI pending. No native Tauri execution or package publication claimed.
## Wave 09
[Wave 08 closure and Wave 09 gates](WAVE-09.md). Actual 49727664828 success. Current head evidence pending.
## Wave 10
[Exact baseline and Cargo.lock provenance](WAVE-10.md). New locked replay pending.
## Wave 11
[Failure fingerprint, fix and scope](WAVE-11.md). Exact-head replay required.

## Wave 12
[Wave 11 completed and staged acceptance gates](WAVE-12.md). New CI pending.

## Wave 12 continuation
See [verified Linux/macOS, RustSec and Windows checkout diagnosis](WAVE-12.md). Windows byte-preservation correction requires exact-head replay.

## Documentation cockpit baseline
[Exact main CI 49747594512](https://github.com/Pierreg99/Spec-OM/actions/runs/49747594512) at `8196fb0acedf1ffa1390bb081fe975dba332f561`: all four jobs passed. See [Progress](PROGRESS.md) for per-job receipts and [Plan](PLAN.md) for remaining phases. Current documentation commit requires its own CI and renderer review.
