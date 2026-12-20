# Getting started — install, generate, update

## Prerequisites

- [Copier](https://copier.readthedocs.io/) ≥ 9: `uv tool install copier`
  or `pipx install copier` (template requires `_min_copier_version: 9.0.0`).
- Git (only for `init_git` / `copier update`).
- Your language toolchain when you want to *run* the generated project
  (uv/Python, cargo, MATLAB, Rscript) — generation itself needs none.

## Interactive generation

```bash
copier copy --trust <template-source> my-project
```

`<template-source>` can be a local checkout path or a git URL, e.g.
`gh:<owner>/research-engineering-template`. `--trust` is required for
the optional `git init` task; omit it (and answer `init_git=false`)
if you do not want tasks to run.

Example answers:

```
Project name: Video Research Platform
Profile: Research Project
Language: Rust
OpenCode: Enabled
OpenSpec: Enabled
Docker: Disabled
DVC: Enabled
```

## Non-interactive generation

```bash
copier copy --trust --defaults \
  -d project_name="Video Research Platform" \
  -d project_description="Reproducible video analytics research" \
  -d author_name="Ada Example" \
  -d license=MIT \
  -d profile=research -d language=rust \
  -d enable_opencode=true -d enable_openspec=true \
  -d enable_dvc=true -d init_git=false \
  <template-source> my-project
```

Or a data file (`--data-file answers.yml`, real YAML booleans):

```yaml
project_name: Video Research Platform
profile: research
language: python
enable_dvc: true
init_git: false
```

## What you get

- No language files from other languages (§ matrix tested in CI).
- `.copier-answers.yml` recording every answer (do not edit manually).
- `scripts/validate_structure.sh` — dependency-free layout check.
- With `init_git=true` + `--trust`: a fresh Git repo (make the first
  commit yourself; Copier will not commit for you).

## Updating a generated project

```bash
cd my-project
copier update --trust
```

Requires the project to be a Git repository, and the template source
recorded in `.copier-answers.yml` (`_src_path`) to be reachable. Tip:
generate from a **cloned template path or git URL**, not `.` — a local
`.` records `_src_path: .`, which only resolves inside the template
clone. Template improvements arrive as normal diffs/conflicts.

## After generation

- Python: `uv sync && uv run pytest`
- Rust: `cargo test`
- MATLAB: open in MATLAB, run `run_all_tests`
- R: `Rscript -e "renv::init()"` once, then run testthat suite
- OpenSpec (if enabled): `openspec validate --all`;
  `openspec init --tools opencode` to install assistant skills
- OpenCode (if enabled): open the folder in OpenCode;
  agents `researcher` / `engineer` / `reviewer`
