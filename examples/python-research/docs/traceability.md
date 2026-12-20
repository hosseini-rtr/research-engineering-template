# Traceability — Video Research Platform

Scientific traceability is the chain that lets a reviewer go from a
published result back to the source it came from:

```
Research Source → Research Requirement → Specification → Architecture Decision → Implementation → Test → Experimental Result
  (PAPER)          (REQ)                  (openspec)       (ADR)                 (code)           (TEST)     (EXP)
```

## Identifiers

| Prefix | Meaning | Lives in |
| --- | --- | --- |
| `PAPER-NNN` | Research source (paper/report/dataset) | `research/references.md` |
| `REQ-NNN` | Requirement derived from a source or decision | specs / `docs/` |
| `ADR-NNN` | Architecture/engineering decision | `docs/decisions/` |
| `TEST-NNN` | Test or test group verifying a requirement | tests |
| `EXP-NNN` | Experiment validating a hypothesis | `experiments/definitions/` |

IDs are strongly encouraged in research/AI projects; they are optional
where they would only add overhead (small software changes) — but a
PAPER-derived equation or parameter must always cite its source.

## Requirement origins (mandatory tag)

Every requirement is tagged by origin — never blur these:

- `PAPER` — directly derived from a research source (cite section/page/eq.).
- `ENGINEERING` — our engineering decision (link its `ADR`).
- `EXPERIMENTAL` — hypothesis requiring validation (link its `EXP`).
- `PRODUCT` — product/user requirement (link issue/spec).

**An engineering assumption is never presented as a statement from a
paper.** Uncertain interpretations are labeled uncertain, with
alternatives recorded (see `research/notes/`).

## Matrix template

Copy this table into an experiment report or review note and fill it in:

| PAPER | REQ | Origin | Spec / ADR | Implementation | TEST | EXP / Result |
| --- | --- | --- | --- | --- | --- | --- |
| PAPER-001 §2.1 Eq. (3) | REQ-001 | PAPER | ADR-002 | src/module.py | TEST-001 | EXP-001 (mean err 1.2e-6) |
| — | REQ-002 | ENGINEERING | ADR-003 | src/io.py | TEST-002 | — |

## Rules

- Renumbering is forbidden: ids are stable; superseded items are marked
  superseded, not deleted.
- A `PAPER` requirement without a source anchor (section/page/eq.) is
  a defect — fix it before implementation.
- Reviews and PRs check this chain (see `CONTRIBUTING.md`).
