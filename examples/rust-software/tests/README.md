# Tests — Rust Service

Strategy: [../docs/testing-strategy.md](../docs/testing-strategy.md).
Language mapping for this project (rust):

- Run: `cargo test`
- Smoke test: `tests/smoke.rs` integration test over the generated crate.

Scientific validation (reference values, experiments) is recorded under
`experiments/` / `benchmarks/`, not only as asserts here.
