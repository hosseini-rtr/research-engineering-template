# Architecture — Research Engineering Template

## Layers (strict separation)

| Layer | Content | Rule |
| --- | --- | --- |
| **1. Generic core** | README/AGENTS/CONTRIBUTING/LICENSE templates, `docs/` (testing strategy, traceability, reproducibility), `.github/` templates, `scripts/` (structure validator), `tests/README`, profile dirs | rendered file names carry no language condition; content must not assume package manager, test framework, or layout |
| **2. Language adapters** | `pyproject.toml`+src layout (Python/uv/pytest/Ruff), `Cargo.toml`+src (Rust/cargo/clippy/fmt), `run_all_tests.m`+unittest (MATLAB), `DESCRIPTION`+testthat/lintr (R), `src/README` (generic) | only inside `{% if language == ... %}` conditionals (names or content) |
| **3. Extensions** | Docker, DVC, Jupyter, MLflow, MkDocs, GitHub Actions | each behind one boolean question; independently removable |

Profiles (Research / Software / AI-ML) are orthogonal to languages:
they conditionally add `research/ experiments/ benchmarks/` (research,
AI/ML), `datasets/ models/ evaluation/` (AI/ML), or
`docs/{architecture,api,development,deployment}/` (software).
`docs/decisions/` (ADRs) and the traceability/testing/reproducibility
docs exist in **all** profiles — traceability is a core feature, not a
research-only extra.

## Generation mechanics (Copier 9)

- `_subdirectory: template` — only `template/` renders; repo `docs/`,
  `tests/`, `examples/`, `scripts/` never leak into output.
- Answers: metadata (`project_name/slug/description`, author/org,
  year, license), `profile`, `language`, `enable_opencode`,
  `enable_openspec`, six extension booleans, `init_git`. Derived
  (never asked): `python_package`/`package_name` (slug, dashes→`_`),
  `r_package` (dashes→`.`; R names forbid `_`/`-`).
- Conditional file/dir names (`{% if language == 'rust' %}src{% endif %}/…`)
  select adapter/profile/extension files; conditionals inside
  `.jinja` content select setup/test/CI instructions. Empty rendered
  name ⇒ Copier skips the entry.
- `_envops.undefined: jinja2.StrictUndefined` — any missing answer is a
  hard error at generation time (verified: no `{{`/`{%` leftovers).
- `template/.copier-answers.yml.jinja` (`{{ _copier_answers|to_nice_yaml }}`)
  is the official Copier 9 pattern for update support; Copier does not
  synthesize the answers file itself.
- `_tasks`: `git init` only when `init_git=true` (requires `--trust`).
- User text embedded in TOML goes through `to_nice_json` quoting.

## OpenCode integration

Verified against V2 docs (config/agents/skills guides):

- `opencode.jsonc` at project root (`$schema` included, plain JSON so
  it parses without a JSONC parser): `default_agent: engineer`,
  watcher ignores for raw result dirs, ask-before-push/rm/.env rules.
- `.opencode/agents/{researcher,engineer,reviewer}.md` — Markdown
  agents with V2 frontmatter (`description`, `mode`, ordered
  `permissions` list of `{action, resource, effect}`). Researcher is a
  write-restricted subagent (cannot edit code); reviewer denies `edit`.
- `.opencode/skills/<id>/SKILL.md` ×7 with `name`+`description`
  frontmatter and Purpose/Activation/Inputs/Workflow/Outputs/
  Constraints/Quality sections. Language-independent.

## OpenSpec integration

Verified against the real CLI (OpenSpec 2.4.1): `openspec init`
creates `openspec/config.yaml` (`schema: spec-driven` + optional
`context:`/`rules:`/`operations:`), `openspec/specs/.gitkeep`,
`openspec/changes/archive/.gitkeep`, and installs assistant skills
globally (default) or per-project (`--scope project`). The template
generates that same skeleton with the context block filled in
(traceability rules per profile) plus README guides in `specs/` and
`changes/`. `openspec validate --specs/--all` accepts the skeleton
(empty ⇒ "No items found", no error). Users may run `openspec init`
to (re)install tool-managed files; the skeleton is not a replacement
for the CLI, and projects work without OpenSpec.

## Traceability (core feature)

Chain: Research Source (PAPER) → Requirement (REQ) → Spec → Decision
(ADR) → Implementation → Test (TEST) → Result (EXP). Origins tagged
`PAPER` / `ENGINEERING` / `EXPERIMENTAL` / `PRODUCT`. Implemented via
`docs/traceability.md` (matrix template), `research/references.md`,
assumption register, OpenSpec `config.yaml` rules, agent prompts, and
the `research-paper-analysis`/`scientific-implementation` skills.

## Key decisions

1. **Conditional paths over profile directories.** Copier merges
   nothing; conditional names in one tree give exact, testable output
   (rejected: post-copy shell assembly — fragile, untestable).
2. **`opencode.jsonc`, not `.opencode/opencode.json`.** V2 docs name
   `opencode.jsonc` as the project config; `.opencode/` holds only
   `agents/`+`skills/`.
3. **Licenses shipped:** MIT, Apache-2.0 (full text), BSD-3, Unlicense,
   Proprietary stub. GPL omitted initially (35k-char text; add via
   EXTENSIONS.md recipe).
4. **CI/Docker fail clearly when tooling is impossible** (MATLAB Docker
   starter exits 1 by design; MATLAB CI job errors instructively)
   instead of pretending to work.
5. **DVC/MLflow are starter configs**, not auto-initialized
   (`dvc init` needs the tool); documented in generated READMEs.

## Validation status (this environment)

| Check | Result |
| --- | --- |
| 7-case generation matrix | see `tests/test_generation.py` (run in CI/dev) |
| Python+Research: `uv sync` + pytest + ruff | ✅ 2 smoke tests pass, ruff clean (uv-managed CPython 3.13; 3.12 download timed out once, retried OK) |
| Rust: `cargo test` | ⚠ toolchain unavailable (rustup download HTTP 403; apt needs sudo) — structural validation only |
| R / MATLAB execution | ⚠ no Rscript/MATLAB on host — structural validation only |
| OpenCode CLI load | ⚠ CLI not installed; config validated against V2 docs/schema shape + JSON parse |
| OpenSpec 2.4.1 init/validate | ✅ skeleton matched to real `openspec init`; `validate` accepts generated skeleton |
| Copier 9.19.1 | ✅ all generations + answers file |
