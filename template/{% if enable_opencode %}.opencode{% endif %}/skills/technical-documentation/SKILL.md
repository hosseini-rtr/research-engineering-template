---
name: Technical Documentation
description: Write accurate, concise README/docs/ADR/experiment documentation that matches behavior, keeps links valid, and preserves traceability
---

# Technical Documentation

## Purpose

Documentation that stays true: explains purpose, setup, decisions, and
results without duplicating code or drifting from behavior.

## Activation conditions

Load this skill when writing/updating README, `docs/`, ADRs, experiment
or benchmark reports, or release notes.

## Required inputs

- The behavior being documented (run it; read the spec/code).
- Audience (user, contributor, reviewer) and the doc's home
  (`README.md`, `docs/<topic>.md`, `docs/decisions/`, `experiments/`).
- Traceability ids involved (REQ/ADR/EXP/PAPER).

## Workflow

1. Pick the smallest home: README for orientation+setup; `docs/` for
   strategy/architecture; ADR for a decision; experiment report for results.
2. Structure: purpose first, then the minimum needed to act.
   - Setup/workflow docs: exact commands, prerequisites, expected output.
   - ADRs: context → decision → alternatives → consequences (template in
     `docs/decisions/`).
   - Reports: question → method/config → results → conclusion + limits.
3. Verify every command/output/link by actually running or opening it.
   Relative links must resolve; anchor claims to spec/source ids.
4. Keep identifiers consistent: REQ/ADR/TEST/EXP/PAPER spelling, types
   (`PAPER` vs `ENGINEERING` origin), units, and file paths.
5. Trim: delete stale sentences instead of appending caveats; link
   instead of duplicating content from specs/code.
6. Final pass: headings form a navigable outline; a cold reader finds
   the answer in under a minute.

## Expected outputs

- Doc that matches current behavior (commands verified).
- Valid links/anchors; traceability ids where relevant.
- No duplication of spec text — link to the source of truth.

## Constraints

- Never document unimplemented behavior as current; label roadmaps/future
  work explicitly.
- Never invent citations, results, or "known limitations" without evidence.
- Keep secrets/credentials/machine-local paths out of docs; use
  placeholders (`<your-path>`, env var names).
- Concise beats complete: short pages that link deeply.

## Quality criteria

- Every code block runs as written (or is clearly marked illustrative).
- A reviewer can verify claims from linked specs/tests/reports.
- No broken relative links; headings render correctly in Markdown.
- Docs updated in the same change as the behavior they describe.
