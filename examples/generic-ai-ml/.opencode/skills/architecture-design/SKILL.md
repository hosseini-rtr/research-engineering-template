---
name: Architecture Design
description: Design modular, spec-aligned architecture and record decisions as ADRs with alternatives, consequences, and traceability to requirements
---

# Architecture Design

## Purpose

Turn requirements into a modular architecture whose decisions are
explicit, reviewable, and revisitable — without over-engineering the
current problem.

## Activation conditions

Load this skill when structuring a new module/system, choosing libraries
or patterns with lasting impact, refactoring boundaries, or writing
OpenSpec `design.md` artifacts.

## Required inputs

- Requirements and constraints (specs, PAPER sources, performance needs).
- Existing codebase conventions and ADRs (`docs/decisions/`).
- Project language profile and its idioms (core stays language-agnostic).

## Workflow

1. State the problem, forces, and constraints (scale, reproducibility,
   team size, numerical/platform needs) in one short section.
2. Sketch candidate decompositions (2–3 if the choice is non-obvious):
   module boundaries, data flow, dependency direction. Prefer boundaries
   that change for different reasons (scientific core vs I/O vs CLI).
3. For each significant choice, write/update an ADR (`ADR-NNN`):
   context, decision, alternatives considered, consequences (incl.
   negative), and linked REQ/PAPER ids. Use `docs/decisions/` template.
4. Reflect the decision in specs/design docs (OpenSpec `design.md` when
   enabled) *before* mass implementation; keep tasks traceable to REQs.
5. Keep the scientific core independent of presentation/storage where
   feasible, so validation can target it directly.
6. Revisit: if implementation evidence contradicts the design, amend
   the ADR (new ADR superseding) rather than silently diverging.

## Expected outputs

- ADR(s) with alternatives and consequences.
- Module map (text diagram) matching the codebase layout.
- Spec/design updates referencing the ADRs.

## Constraints

- No speculative generality: design for today's requirements plus known
  extension points; abstractions need a second concrete use case.
- Language-specific mechanisms belong in language files/adapters, not
  in core docs.
- Decisions affecting scientific behavior are `ENGINEERING` (ADR),
  never retro-attributed to papers.

## Quality criteria

- A new contributor can explain *why* each module exists from the ADRs.
- Dependency direction is acyclic at module level; cycles are ADR-flagged.
- Every structural decision links to ≥1 REQ/PAPER or states its force
  (e.g. measured performance requirement).
