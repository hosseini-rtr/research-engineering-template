# Reproducibility — Vision ML Basics

Goal: another researcher, given this repository, can rebuild the
environment, re-run an experiment, and land within the stated tolerance.

## Checklist

- **Code version** — commit hash/tag recorded per experiment (`EXP-NNN`).
- **Dependencies pinned** — lockfile committed
 (record versions in experiment files).
- **Configuration versioned** — inputs live in
  `experiments/configurations/` (or `benchmarks/configurations/`), not
  only in shell history. Model/dataset configs included.
- **Data identified** — dataset name + version/checksum in every
  experiment file; raw data kept out of Git.
- **DVC** (enabled): datasets/artifacts tracked with `dvc add`; pushes
  go to your configured remote. Run `dvc init` if not yet initialized.

- **Seeds recorded** — every randomized step lists its seed(s)
  (`null` only when the method is provably deterministic).
- **Environment captured** — OS, language/toolchain versions, CPU/RAM
  class (for benchmarks), and relevant env vars in the experiment file.
- **Commands recorded** — exact invocation that produced the results.

## Artifact policy

| Track in Git | Keep out of Git (local / DVC / release) |
| --- | --- |
| Definitions, configs, reports, summaries | Raw result dumps, large binaries, checkpoints |
| References, notes, traceability | Downloaded datasets, intermediate caches |

`.gitignore` enforces this by default (see root `.gitignore`).

## Secrets

Never commit credentials. Use `.env.example` (names only) + local
`.env` (ignored). Template update does not touch ignored files.
