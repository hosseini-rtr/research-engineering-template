# Agent instructions — Video Research Platform

A reproducible research engineering project.

- **Profile:** research · **Language:** python · **OpenCode:** enabled · **OpenSpec:** enabled
- Read [README.md](README.md) and [CONTRIBUTING.md](CONTRIBUTING.md) first.
- This file is read by OpenCode and other AI coding tools. It is advisory;
  human instructions in the current task override it.

## Traceability (core rule)

Every scientific or behavioral claim must be traceable:

```
Research Source → Research Requirement → Specification → Decision → Implementation → Test → Result
```

- IDs: `PAPER-NNN` (source), `REQ-NNN` (requirement), `ADR-NNN` (decision),
  `TEST-NNN` (test), `EXP-NNN` (experiment). See
  [docs/traceability.md](docs/traceability.md) for the matrix template.
- Tag each requirement's origin: `PAPER` (from a source), `ENGINEERING`
  (our decision), `EXPERIMENTAL` (hypothesis to validate), or `PRODUCT`
  (user/product requirement).
- **Never present an engineering assumption as a statement from a paper.**
  Mark uncertain interpretations explicitly as uncertain.

## Workflow

1. Start from `openspec/` — specs in `openspec/specs/`, changes in
   `openspec/changes/` (see `openspec/config.yaml` rules). Do not silently
   change approved requirements; propose a spec change instead.
2. Implement incrementally in the language layout under `src/`
   (Python src layout, pytest, Ruff).
3. Verify before claiming completion: run the tests listed in
   [docs/testing-strategy.md](docs/testing-strategy.md) and report the result.
4. For experiments, use `experiments/templates/experiment.md` (EXP id,
   dataset + checksum, configuration, seed, software version, metrics).
   Keep raw data out of Git (see `.gitignore`).
## Hard rules

- **Never fabricate** paper content, equations, data, or results. Cite
  sources (paper, section/page, dataset version) or say "unknown".
- Do not commit secrets. `.env`, keys, and credentials are git-ignored;
  use `.env.example` for names only.
- Do not install MCP servers, plugins, or external services without
  explicit user configuration.
- Keep generated agent/skill files language-independent unless the task
  is language-specific.
- Prefer small, verifiable changes with tests over large unverified ones.

## OpenCode agents and skills

Project agents in `.opencode/agents/`:

- **researcher** (subagent) — paper analysis, algorithm extraction,
  assumptions; never fabricates sources.
- **engineer** (primary-capable) — implements approved specs incrementally.
- **reviewer** (subagent, read-only) — checks spec compliance, tests,
  architecture, and traceability; does not edit unless asked.

Reusable skills in `.opencode/skills/`: `research-paper-analysis`,
`scientific-implementation`, `experimental-validation`,
`performance-engineering`, `architecture-design`, `test-strategy`,
`technical-documentation`. Load the relevant skill for the task.

## OpenSpec

`openspec/config.yaml` (schema `spec-driven`) holds project context and
rules for specs, design, and tasks. Research specs must reference PAPER
sources. A change without spec-level behavior change sets
`skip_specs: true` in its `.openspec.yaml` instead of inventing a spec.
Run `openspec validate` before archiving a change.
