# Contributing — Vision ML Basics

A reproducible research engineering project.

## Branching

- `main` — always releasable; merge via pull request.
- `feature/<short-name>` — new capability or fix.
- `experiment/<EXP-id>-<short-name>` — experiment branches (research/AI profiles).

Keep branches short-lived and changes reviewable.

## Commits

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add spectral filtering step (REQ-012)
fix: correct boundary handling in solver
docs: record ADR-004 (choice of integrator)
test: add invariant checks for conservation law
exp: EXP-003 baseline run configuration
```

## Pull requests

Use the PR template in `.github/PULL_REQUEST_TEMPLATE.md`. Before opening:

1. Specs updated in `openspec/` (or `skip_specs: true` justified).
2. Tests added/updated and passing:
   `./scripts/run_tests.sh`
3. Documentation updated (arch/runbooks/experiment reports as applicable).
4. No secrets, credentials, or raw datasets committed (see `.gitignore`).
5. Traceability links added (PAPER → REQ → spec/ADR → code → TEST → EXP).

## Issues

Use `.github/ISSUE_TEMPLATE/` (bug report, feature request). For research
gaps, state the missing source explicitly — do not guess paper content.

## Testing expectations

See [docs/testing-strategy.md](docs/testing-strategy.md). Minimum bar:

- Unit tests for new behavior; integration/regression for touched paths.
- Scientific code: test mathematical operations independently, invariants,
  boundary conditions, and reference examples. Unit tests passing does
  **not** prove scientific validity — record validation separately
  (experiments/benchmarks).

## Versioning

Semantic Versioning (`vMAJOR.MINOR.PATCH`). Tag releases from `main`;
record dataset/model versions alongside experiment reports.

## Reproducibility

Pin dependencies, record seeds and dataset checksums, and keep raw
artifacts out of Git (optional DVC: `dvc add`). See
[docs/reproducibility.md](docs/reproducibility.md).

DVC is enabled for this project: run `dvc init` if the starter config has
not been initialized, then `dvc add <path>` for datasets/artifacts.
