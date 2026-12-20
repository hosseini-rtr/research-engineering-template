# ADR-001: Record architecture decisions as ADRs

- Status: accepted
- Date: 2026-01-01

## Context

This project mixes scientific requirements (paper-derived) with
engineering choices. Without a written record, future contributors
cannot tell which behavior came from a source (`PAPER`) and which was
our choice (`ENGINEERING`) — the traceability chain breaks.

## Decision

Record every significant architecture/engineering decision as an ADR in
`docs/decisions/`, using the template in
[README.md](README.md). Link ADRs to `REQ`/`PAPER` ids. Supersede —
never edit — accepted ADRs.

## Alternatives considered

- Decisions in commit messages only — rejected: not discoverable,
  no alternatives/consequences captured.
- Chat/issue history only — rejected: fragile and unsearchable.

## Consequences

Slightly more upfront writing per significant decision; in exchange,
reviews can verify the PAPER → REQ → ADR → code chain and adapt
engineering choices without touching scientific claims.
