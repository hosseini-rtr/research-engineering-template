---
name: Experimental Validation
description: Design, run, and report reproducible experiments (EXP ids) with fixed configurations, dataset checksums, seeds, metrics, and honest conclusions
---

# Experimental Validation

## Purpose

Validate scientific/engineering hypotheses with reproducible experiments
that another researcher can re-run and check. Experiments produce
evidence, not marketing: negative results are reported as-is.

## Activation conditions

Load this skill when designing/running experiments, comparing variants,
validating a paper claim, or analyzing results — e.g. "run EXP-003",
"does method A beat B?", "validate against the paper's Table 2".

## Required inputs

- Hypothesis and success criteria (pre-registered in the experiment file).
- Dataset identifier + version/checksum; configuration; random seed(s).
- Code version (commit) and environment description.
- Reference expected values, if validating against a paper/benchmark.

## Workflow

1. Create `experiments/definitions/EXP-NNN-<slug>/experiment.md` from
   `experiments/templates/experiment.md`: objective, hypothesis,
   inputs (dataset + checksum), configuration pointer, seed, metrics,
   expected outcome. Freeze this *before* running.
2. Put the runnable configuration in `experiments/configurations/`
   (versioned file, not only in shell history). Record software version
   (commit/tag), dependency lock reference, hardware/OS notes.
3. Run; store raw outputs under `experiments/results/EXP-NNN/` (raw data
   is git-ignored by default — keep summaries/metadata tracked). Record
   exact commands in the experiment file.
4. Analyze: compute pre-declared metrics; compare against baseline and,
   where applicable, paper reference values (with tolerances stated).
5. Write conclusion in the experiment file and a short report in
   `experiments/reports/`: hypothesis supported/refuted/inconclusive,
   effect sizes, threats to validity, follow-ups (new EXP ids).
6. Update `docs/traceability.md` (EXP-NNN → REQ/PAPER). If results
   contradict the spec, file a spec change — do not edit history.

## Expected outputs

- `experiment.md` with frozen hypothesis + full provenance.
- Versioned configuration + raw results (local/DVC) + summary report.
- Explicit conclusion tied to the pre-registered criteria.

## Constraints

- No cherry-picking: report all runs of the frozen configuration;
  failed/crashed runs are recorded with reasons.
- Never change hypothesis/metrics after seeing results without a new
  EXP id documenting the change.
- Dataset version/checksum mandatory; "the data I had" is not provenance.
- Large artifacts stay out of Git (DVC/release/local storage).

## Quality criteria

- A third party can re-run from the experiment file alone and land
  within stated numeric tolerance (or exact bits, if claimed).
- Metrics include dispersion (variance/CI), not only point estimates.
- Conclusion distinguishes "implementation matches paper" from
  "paper's claim holds on this data".
