---
name: Test Strategy
description: Plan and write tests across unit, integration, regression, property, acceptance, scientific-validation, and performance levels, mapped to the project's language framework
---

# Test Strategy

## Purpose

Prove implementation behavior matches the specification — and keep
scientific validation separate from that proof, so green tests are
never mistaken for scientific truth.

## Activation conditions

Load this skill when planning tests for new code, fixing bugs (regression
tests), validating numerical code, or reviewing test adequacy.

## Required inputs

- Requirements/specs with acceptance criteria (`REQ-NNN`), ADRs.
- Project language framework mapping (see `docs/testing-strategy.md`):
  Python pytest, Rust cargo test, MATLAB matlab.unittest, R testthat,
  or the generic equivalent.
- Reference examples/values from papers or datasets, if validating.

## Workflow

1. Map each requirement to test levels before writing code:
   - **Unit** — functions/modules vs spec (incl. math ops independently).
   - **Integration** — module composition, file/IO round-trips.
   - **Property/invariant** — conservation laws, monotonicity, idempotence,
     symmetries, dimensional sanity (property-based tests where the
     language supports them).
   - **Regression** — every fixed bug gets a failing-first test.
   - **Acceptance** — spec scenarios end-to-end (Gherkin-style WHEN/THEN).
   - **Scientific validation** — reference examples, published tables,
     cross-checks; recorded as experiments, not only asserts.
   - **Performance** — benchmark cases for claimed-critical paths.
2. Write tests with requirement ids in names/comments (`TEST-NNN` →
   `REQ-NNN`). Test boundary/edge inputs deliberately: empty, singular,
   extreme magnitudes, invalid shapes.
3. For numerics: assert with justified tolerances (comment why), test
   convergence/order where relevant, and compare against independent
   reference implementations/values when available.
4. Run the full suite via `scripts/run_tests.sh`; keep it fast and
   deterministic (seeded); slow validation lives in experiments/.
5. Update `docs/traceability.md` (TEST-NNN ↔ REQ/PAPER/EXP links).

## Expected outputs

- Test suite covering REQs at the mapped levels, runnable in one command.
- Traceability rows for TEST ids.
- Separate validation evidence (experiments) for scientific claims.

## Constraints

- Passing unit tests do **not** prove scientific correctness; say so in
  reports. Validation against sources/data is its own activity.
- No trivially-true assertions, snapshot-only tests for logic, or tests
  that merely mirror the implementation.
- Flaky tests are bugs: fix or quarantine with an issue — never retry-loop.
- Tests must not require secrets, network, or undeclared large data.

## Quality criteria

- Each REQ has ≥1 test; each bugfix has a regression test.
- A deliberate mutation (wrong constant/sign) makes tests fail.
- Suite runtime is CI-friendly; heavy checks are marked/separated.
