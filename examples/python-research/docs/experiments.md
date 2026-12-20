# Experiments & benchmarks — Video Research Platform

## Experiment lifecycle

1. **Define** — copy `experiments/templates/experiment.md` to
   `experiments/definitions/EXP-NNN-<slug>/experiment.md`. Freeze the
   hypothesis, metrics, and success criteria *before* running.
2. **Configure** — versioned config in `experiments/configurations/`;
   record dataset + version/checksum, seed(s), code commit, environment.
3. **Run** — record exact commands; raw outputs to
   `experiments/results/EXP-NNN/` (git-ignored by default).
4. **Analyze & conclude** — metrics vs pre-registered criteria; report in
   `experiments/reports/` using the template. Supports/refutes the
   hypothesis explicitly; record threats to validity, follow-up EXP ids.
5. **Trace** — link EXP → REQ/PAPER in `docs/traceability.md`.

## Benchmarks

Scenarios in `benchmarks/scenarios/`, configurations in
`benchmarks/configurations/`, reports in `benchmarks/reports/`
(template: `experiments/templates/benchmark-report.md`). Comparison
reports across variants: `experiments/templates/comparison-report.md`.

## Rules

- No cherry-picking: all runs of a frozen configuration are reported,
  including failures (with reasons).
- Changing hypothesis/metrics after seeing results requires a new EXP id.
- Dataset checksums are mandatory provenance; "the data I had" is not.
- Raw/large artifacts stay out of Git (see `.gitignore`;
 enable the DVC extension in a future project if you need artifact versioning.)
