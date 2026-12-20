# Tests — Video Research Platform

Strategy: [../docs/testing-strategy.md](../docs/testing-strategy.md).
Language mapping for this project (python):

- Run: `uv run pytest`
- Smoke test: `tests/test_smoke.py` checks the generated package imports
  and its placeholder function works. Replace/extend as features land.

Scientific validation (reference values, experiments) is recorded under
`experiments/` / `benchmarks/`, not only as asserts here.
