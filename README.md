# Research Engineering Template (RET)

A **language-agnostic** Copier template for scientific research,
algorithm implementation, experimental software, AI/ML, and general
software engineering projects.

One clean core (documentation, specifications, traceability, testing
strategy, experiments, reproducibility) + optional language adapters
(Python, Rust, MATLAB, R) + three project profiles (Research, Software
Engineering, AI/ML) + independently toggleable extensions (Docker, DVC,
Jupyter, MLflow, MkDocs, GitHub Actions). OpenCode and OpenSpec
integrations are generated only when enabled — generated projects work
without either.

## Quickstart

Requires [Copier](https://copier.readthedocs.io/) (`uv tool install copier`
or `pipx install copier`). See [docs/GETTING-STARTED.md](docs/GETTING-STARTED.md)
for full instructions, non-interactive mode, and updates.

```bash
# Interactive
copier copy --trust gh:<you>/research-engineering-template my-project

# Non-interactive (all defaults except the flags given)
copier copy --trust --defaults \
  -d project_name="Video Research Platform" \
  -d profile=research -d language=rust \
  -d enable_dvc=true \
  <template-source> my-project
```

Example output:

- `examples/python-research/` — Python + Research Project
- `examples/rust-software/` — Rust + Software Engineering Project
- `examples/generic-ai-ml/` — Generic + AI/ML Project

## Architecture in one paragraph

`copier.yml` asks questions (metadata, profile, language, toggles);
the rendered tree under `template/` uses Jinja-conditional file and
directory names so a Rust project never receives Python files, a
software project gets no `research/`, and extensions appear only when
enabled. `_subdirectory: template` keeps this repository's own files
out of generated projects. Details: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Profiles × languages

|  | Generic | Python | Rust | MATLAB | R |
| --- | :-: | :-: | :-: | :-: | :-: |
| Research | ✓ | ✓ | ✓ | ✓ | ✓ |
| Software Engineering | ✓ | ✓ | ✓ | ✓ | ✓ |
| AI/ML | ✓ | ✓ | ✓ | ✓ | ✓ |

Profiles control directory layout; languages control tooling files
(`pyproject.toml`+uv/pytest, `Cargo.toml`+cargo, MATLAB unittest,
`DESCRIPTION`+testthat) — never mixed.

## Validate the template itself

```bash
uv sync            # dev environment: copier + pytest
uv run pytest      # 7-case generation matrix + config/DDL checks
```

Generated projects include `scripts/validate_structure.sh`;
Python examples run their smoke tests end-to-end (see
[CONTRIBUTING.md](CONTRIBUTING.md)).

## Documentation

- [docs/GETTING-STARTED.md](docs/GETTING-STARTED.md) — install, generate, update
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — layers, decisions, traceability
- [docs/EXTENSIONS.md](docs/EXTENSIONS.md) — extension catalog + how to add one
- [CONTRIBUTING.md](CONTRIBUTING.md) — develop/test/regenerate examples

## License

MIT (generated projects let you choose: MIT, Apache-2.0, BSD-3-Clause,
Unlicense, or Proprietary).
