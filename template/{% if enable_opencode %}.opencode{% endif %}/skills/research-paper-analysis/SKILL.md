---
name: Research Paper Analysis
description: Analyze a scientific paper or technical source into traceable notes, extracted algorithms, assumptions, and candidate requirements (PAPER/REQ ids) without fabrication
---

# Research Paper Analysis

## Purpose

Turn a scientific source (paper, report, specification) into structured,
traceable research notes and candidate implementation requirements.
The output feeds OpenSpec specs and implementation directly.

## Activation conditions

Load this skill when the task involves reading a paper/source to extract
algorithms, equations, assumptions, or requirements — e.g. "analyze this
paper", "extract the algorithm", "what does the paper assume?".

## Required inputs

- The source itself (PDF, text, or URL) and its bibliographic details.
- Any project context: existing `research/references.md`, related specs.
- The question(s) to answer, if any.

## Workflow

1. Read the source fully. Record citation metadata in
   `research/references.md` (authors, title, venue, year, DOI/URL).
2. Assign the next `PAPER-NNN` id; open `research/notes/PAPER-NNN-<slug>.md`.
3. Structure the note:
   - **Summary** (2–5 sentences, your words).
   - **Formulations** — definitions/equations as given, each with
     section/page/equation-number reference.
   - **Algorithm** — step-by-step pseudocode faithful to the source;
     note notation mapping to code identifiers.
   - **Assumptions & limitations** — explicit list, copied or paraphrased
     with references.
   - **Open questions** — ambiguities, missing parameters, underspecified
     parts, conflicting interpretations.
4. Draft candidate requirements (`REQ-NNN`, origin `PAPER`) in the note,
   each linked to its source location. Adaptations needed for
   implementation are tagged `ENGINEERING`, never `PAPER`.
5. Update `research/references.md` and, if the project uses it,
   `docs/traceability.md`; hand off REQ candidates to the spec author.

File the note in `research/notes/`; algorithm detail may also go to
`research/algorithms/` and math to `research/mathematical-models/`.

## Expected outputs

- A complete note file with citations for every formulation.
- Candidate REQ list with origin tags and source anchors.
- Explicit assumptions/limitations/open-questions lists.

## Constraints

- **Never fabricate** paper content, results, or references.
- **Never invent equations.** Adaptations must be labeled `ENGINEERING`.
- Mark uncertain interpretations as uncertain, with alternatives.
- If the source is unavailable or illegible, say so; do not reconstruct
  from memory as if citing it.

## Quality criteria

- Every equation/algorithm step has a source anchor (section/page/eq. no.).
- Assumptions and limitations are separate lists (not buried in prose).
- REQ candidates are testable statements, not summaries.
- A reader can re-derive the note's claims from the cited source.
