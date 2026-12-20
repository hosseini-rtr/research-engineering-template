# Reproducibility — Video Research Platform

Goal: another researcher, given this repository, can rebuild the
environment, re-run an experiment, and land within the stated tolerance.

## Checklist

- **Code version** — commit hash/tag recorded per experiment (`EXP-NNN`).
- **Dependencies pinned** — lockfile committed
 (`uv.lock`; regenerate with `uv lock` after changes).
- **Configuration versioned** — inputs live in
  `experiments/configurations/` (or `benchmarks/configurations/`), not
  only in shell history.
- **Data identified** — dataset name + version/checksum in every
  experiment file; raw data kept out of Git.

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
