# Architecture Decision Records (ADRs)

An ADR captures one significant decision: context, decision,
alternatives considered, and consequences. ADRs are immutable once
accepted — to change a decision, write a new ADR that supersedes it.

## Naming

`ADR-NNN-<slug>.md` (zero-padded, sequential; never renumber).

## Template

```markdown
# ADR-NNN: <decision title>

- Status: proposed | accepted | superseded by ADR-MMM
- Date: YYYY-MM-DD
- Links: REQ-..., PAPER-... (origin), EXP-... if validated

## Context

Forces, constraints, and the problem (short).

## Decision

What we decided, in one paragraph.

## Alternatives considered

- Option B — why rejected.
- Option C — why rejected.

## Consequences

Positive, negative, and follow-up work (tests/experiments needed).
```

## Index

- [0001-record-architecture-decisions.md](0001-record-architecture-decisions.md) — adopted ADR practice for this project.
