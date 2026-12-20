---
name: Performance Engineering
description: Profile first, benchmark reproducibly, and optimize with before/after evidence instead of premature tuning or micro-benchmark noise
---

# Performance Engineering

## Purpose

Make performance claims with evidence: profile to find real bottlenecks,
benchmark under controlled conditions, optimize only where measurements
justify it, and record regressions.

## Activation conditions

Load this skill when asked to speed something up, fix a regression,
choose between implementations on performance grounds, or review
performance-sensitive code.

## Required inputs

- Target metric (latency, throughput, memory) and workload characterization.
- Baseline measurement setup (data sizes, hardware, warm-up policy).
- Correctness criteria that optimization must not break (tests/benchmarks).

## Workflow

1. Define the scenario in `benchmarks/scenarios/` (workload, sizes,
   repetitions, warm-up, metric). Freeze it before optimizing.
2. Baseline: run via `benchmarks/configurations/`; save report to
   `benchmarks/reports/` using `experiments/templates/benchmark-report.md`.
   Include environment (CPU, RAM, OS, versions) and dispersion.
3. Profile the hot path (language-appropriate profiler). Identify the
   top contributors by measured time/memory, not intuition.
4. Hypothesize *one* change; implement; re-run the frozen scenario plus
   correctness tests. Keep the change only if the metric improves
   beyond noise and correctness holds.
5. Record before/after in the benchmark report; note regressions in
   neighboring scenarios. Add a permanent benchmark/regression check
   where a claim is load-bearing.
6. Update docs/ADRs when the optimization changes architecture or
   documented complexity.

## Expected outputs

- Benchmark report(s) with environment, raw numbers, and dispersion.
- Profile evidence for every accepted optimization.
- Regression guard (benchmark case or CI check) for critical paths.

## Constraints

- No premature optimization: no speedup claim without before/after
  measurements on the same frozen scenario.
- Benchmarks compare like-for-like (same data, sizes, machine class).
- Never trade correctness/traceability for speed silently; if numerics
  change (precision, order of operations), document and re-validate.
- Report negative results (change tried, no improvement) — they prevent
  repeated wasted effort.

## Quality criteria

- Numbers include repetitions + spread; single-run timings are labeled
  as anecdotal.
- The bottleneck addressed is the measured top contributor.
- Speedup persists in a fresh run (not measurement artifacts:
  caching, warm-up, thermal throttling noted).
