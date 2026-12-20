# Testing strategy — Rust Service

Language-independent levels; the mapping to this project's framework is
at the bottom. **Passing unit tests proves implementation behavior
matches the spec — it does not prove scientific validity.**

## Levels

| Level | Purpose | Applies to |
| --- | --- | --- |
| Unit | One module/function vs its spec; math ops tested independently | All code |
| Integration | Module composition, I/O round-trips, adapters | Cross-module paths |
| Regression | A fixed bug stays fixed (failing-first test) | Every bugfix |
| Property-based / invariants | Conservation laws, monotonicity, symmetry, idempotence hold for generated inputs | Scientific/numeric code |
| Acceptance | Spec scenarios end-to-end (observable criteria) | User-facing behavior |
| Scientific validation | Reference examples, published values, cross-implementation comparison | Paper-derived behavior |
| Performance | Benchmark scenarios regression-guarded | Claimed-critical paths |

## Scientific projects: extra rules

- Test mathematical operations independently of the full pipeline.
- Verify algorithmic invariants (e.g. conservation, bounds) directly.
- Exercise boundary conditions (empty, singular, extreme magnitudes).
- Compare against reference examples from the source — with tolerances
  justified in comments, not magic numbers.
- Keep *implementation correctness* (tests vs spec) separate from
  *scientific validity* (experiments vs source/data): report both.

## This project's mapping (rust)

| Level | Tooling |
| --- | --- |
| Unit | `#[cfg(test)]` modules in `src/` (`cargo test`) |
| Integration | `tests/*.rs` (`cargo test`) |
| Property-based | proptest crate when needed |
| Lint/format | clippy + rustfmt (`cargo clippy`, `cargo fmt --check`) |

Run everything with `./scripts/run_tests.sh` (see [../scripts/README.md](../scripts/README.md)).
