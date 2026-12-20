---
name: Scientific Implementation
description: Implement approved research/spec requirements as modular, tested code that stays faithful to sources, with traceability from PAPER/REQ ids to code and tests
---

# Scientific Implementation

## Purpose

Implement an approved specification (OpenSpec change or `docs/`
requirements) that describes scientific behavior, keeping the code
faithful to its sources and fully traceable.

## Activation conditions

Load this skill when implementing paper-derived algorithms, mathematical
models, or spec'd scientific behavior — especially when equations,
invariants, or numerical behavior are involved.

## Required inputs

- Approved spec (OpenSpec proposal/specs/design/tasks, or docs requirements).
- Linked research notes (`research/notes/PAPER-NNN-*.md`) and references.
- Project language conventions (see profile/language files) and test setup.

## Workflow

1. Read the spec, linked notes, and ADRs. List any underspecified points;
   resolve them via the researcher agent or an `ENGINEERING` ADR — never
   by silent guessing.
2. Skeleton first: module boundaries mirroring spec capabilities, types/
   signatures, TODOs per REQ id. Keep steps small and compilable.
3. Implement one requirement at a time:
   - Translate formulations literally; keep source notation in comments
     with PAPER/section references.
   - Tag deviations as `ENGINEERING` decisions with an ADR note.
4. Tests alongside (see `test-strategy` skill): unit tests for math,
   invariant/property checks, boundary cases, reference examples from
   the paper where available (`TEST-NNN` ids). Run them per step.
5. Update traceability (`docs/traceability.md`): REQ → code module →
   TEST ids. Update README/docs if behavior/setup changed.
6. Hand off to experiments/benchmarks for validation; implementation
   tests do not by themselves validate the science.

## Expected outputs

- Modular code under `src/` implementing the spec, REQ-referenced.
- Tests covering requirements, invariants, and boundaries.
- Updated traceability matrix and ADRs for engineering choices.

## Constraints

- **Never invent scientific behavior.** Missing paper details are
  blockers or explicit `ENGINEERING`/`EXPERIMENTAL` items, not defaults
  disguised as facts.
- Never silently change approved requirements; propose spec changes.
- Separate *implementation correctness* (tests vs spec) from *scientific
  validity* (experiments vs paper). Report both distinctly.
- No unrelated refactors/features in the same change.

## Quality criteria

- Every REQ traces to code + at least one TEST; every equation traces
  to its PAPER source or an ADR.
- Tests fail when the implementation is perturbed (mutation sanity).
- Numerical tolerances are justified in comments (not magic constants).
- Build is clean (lint/format) and tests pass before handoff.
