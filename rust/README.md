# Rust / WASM SDK prototype
Run cargo test --manifest-path rust/Cargo.toml. With wasm32-unknown-unknown installed, run cargo build --manifest-path rust/Cargo.toml --release --target wasm32-unknown-unknown. Exports: missing_requirements(required,available), is_compatible(required,available). 32-bit requirement flags only; not a full Rust specification engine.

## Native C SDK / C ABI
Versioned C header: include/spec_lab.h. Linux CI builds the native shared library, links and executes examples/capability_smoke.c. The capability bitset API is intentionally small; not a full native specification engine. Windows/macOS binary distribution remains open.
