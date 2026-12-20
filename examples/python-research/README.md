# Video Research Platform

A reproducible research engineering project.

Maintainer: RET Examples · License: MIT

**Profile:** Research Project — paper-based, experiment-driven development with
scientific traceability (see [docs/traceability.md](docs/traceability.md)).


## Repository structure

```
video-research-platform/
├── research/            # papers, notes, algorithms, assumptions, references
├── experiments/         # definitions, configurations, datasets, results, reports
├── benchmarks/          # scenarios, configurations, reports
├── src/                 # source code (python layout)
├── tests/               # automated tests (smoke tests generated)
├── scripts/             # helper scripts (run_tests.sh, validate_structure.sh)
├── docs/                # architecture, testing, traceability, reproducibility
├── openspec/            # specifications (specs/) and changes (changes/)
├── .opencode/           # agents and skills for OpenCode
├── opencode.jsonc       # OpenCode project configuration
├── AGENTS.md            # instructions for AI coding assistants and humans
├── CONTRIBUTING.md      # branching, commits, PR and testing conventions
├── LICENSE
└── .copier-answers.yml  # template answers (enables `copier update`)
```

## Setup

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest          # smoke test
```

Layout: `src/video_research_platform/` (src layout), tests in `tests/`.
Lint/format with Ruff (`uv run ruff check .`, configuration in `pyproject.toml`).


## Development workflow

- Branch from `main`, use Conventional Commits, keep changes reviewable
  (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- **Specification-driven:** describe behavior in `openspec/` before (or with)
  implementation; see [openspec/changes/README.md](openspec/changes/README.md).
- **Traceability:** keep the chain Research Source → Requirement → Spec →
  Decision → Implementation → Test → Experiment Result
  (see [docs/traceability.md](docs/traceability.md) and
  [docs/experiments.md](docs/experiments.md)).
- **Testing:** passing unit tests prove implementation behavior, not
  scientific validity; see [docs/testing-strategy.md](docs/testing-strategy.md).
- **Reproducibility:** pin versions, seeds, and datasets; see
  [docs/reproducibility.md](docs/reproducibility.md).

## Testing

```bash
uv run pytest
```

See [docs/testing-strategy.md](docs/testing-strategy.md) for the language-independent
strategy and its mapping to this project's framework.

## Experiments and benchmarks

- Define experiments with `experiments/templates/experiment.md` (unique EXP id,
  hypothesis, dataset + checksum, configuration, seed, software version).
- Record benchmark scenarios under `benchmarks/scenarios/` and reports under
  `benchmarks/reports/` using `experiments/templates/benchmark-report.md`.
- Raw results are git-ignored by default; track summaries and metadata.
  See [docs/experiments.md](docs/experiments.md).

## OpenCode usage

This project is OpenCode-ready. Agents (`.opencode/agents/`) and skills
(`.opencode/skills/`) are generated when OpenCode integration is enabled;
see [AGENTS.md](AGENTS.md) for roles and rules. Configuration lives in
`opencode.jsonc`. OpenCode is optional: the project works without it.
## OpenSpec usage

Specifications live in `openspec/specs/`; proposed changes live in
`openspec/changes/`. A starter `openspec/config.yaml` (schema `spec-driven`)
is generated; run `openspec validate` to check it and `openspec init` /
`openspec update` to refresh tool-managed integrations. OpenSpec is optional:
the project works without it.






## Updating from the template

This project was generated with [Copier](https://copier.readthedocs.io/).
To pull template improvements later:

```bash
copier update --trust
```

Your answers are stored in `.copier-answers.yml`. See the template
documentation for `copier update` conflict handling. Not using Copier?
The project is a plain, self-contained repository.

## License

MIT — see [LICENSE](LICENSE).
