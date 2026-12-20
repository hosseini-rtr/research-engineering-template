# template-generation Specification

## Purpose

Defines the observable contract of the Research Engineering Template:
given Copier answers (profile, language, integrations, extensions),
generation produces a complete, clean project tree with the right
files for that combination and no files from other languages or
disabled options.

## Requirements

### Requirement: Generation from answers

The system SHALL generate a complete project from Copier answers,
including metadata files (README, AGENTS, CONTRIBUTING, LICENSE),
core docs, tests scaffolding, and a `.copier-answers.yml` recording
the answers, with no unresolved `{{` or `{%` sequences in any file.

#### Scenario: Python research project generation

- **WHEN** answers select profile `research` and language `python`
- **THEN** the project contains `pyproject.toml`, `research/`, `experiments/`, `benchmarks/`, and `tests/test_smoke.py`, and no file contains literal `{{` or `{%`

### Requirement: Language isolation

The system SHALL NOT emit files belonging to a different language
adapter than the selected one (for example no `pyproject.toml` in a
Rust project, no `DESCRIPTION` in a Python project, no `.m` files
outside MATLAB projects).

#### Scenario: Rust software project has no Python files

- **WHEN** answers select profile `software` and language `rust`
- **THEN** the project contains `Cargo.toml` and `src/main.rs`, and contains no `pyproject.toml`, `DESCRIPTION`, or `.m` files

### Requirement: Profile directory layouts

The system SHALL emit profile directories per selection: research and
AI/ML profiles include `research/`, `experiments/`, and `benchmarks/`;
AI/ML additionally includes `datasets/`, `models/`, and `evaluation/`;
the software profile includes `docs/architecture/`, `docs/api/`,
`docs/development/`, and `docs/deployment/` instead.

#### Scenario: AI/ML profile layout

- **WHEN** answers select profile `ai-ml` and language `r`
- **THEN** the project contains `datasets/`, `models/`, `evaluation/`, `DESCRIPTION`, and `tests/testthat/`, and does not contain `docs/architecture/`

### Requirement: Independent optional integrations and extensions

The system SHALL generate OpenCode files (`.opencode/agents/`,
`.opencode/skills/`, `opencode.jsonc`) only when OpenCode is enabled,
OpenSpec skeleton (`openspec/config.yaml` with `schema: spec-driven`,
`specs/`, `changes/`) only when OpenSpec is enabled, and each
extension's files only when that extension is enabled, independently
of the other toggles.

#### Scenario: OpenCode disabled

- **WHEN** answers disable OpenCode for a generic software project
- **THEN** the project contains no `.opencode/` directory and no `opencode.jsonc`, while `AGENTS.md` still exists

#### Scenario: DVC enabled only with its toggle

- **WHEN** answers enable DVC for a Python research project
- **THEN** the project contains `.dvc/config` and `.dvcignore`, and a project generated without the toggle contains neither

### Requirement: Valid generated configuration

When enabled, generated `opencode.jsonc` SHALL parse as JSON with the
OpenCode V2 `$schema` and file-based agents under `.opencode/agents/`,
and generated `openspec/config.yaml` SHALL parse as YAML with
`schema`, `context`, and `rules` keys acceptable to the OpenSpec CLI.

#### Scenario: Integration configs parse

- **WHEN** OpenCode and OpenSpec are enabled
- **THEN** `opencode.jsonc` parses as JSON containing `$schema`, and `openspec/config.yaml` parses with `schema: spec-driven` plus non-empty `context` and `rules`
