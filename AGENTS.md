# Agent instructions — Research Engineering Template (this repo)

This repository *is* the template. Layout: `copier.yml` (questions) +
`template/` (rendered tree, via `_subdirectory`) + `tests/` + `docs/` +
`examples/`. Read `docs/ARCHITECTURE.md` before changing structure.

## Rules

- Generic core (`template/`, minus language conditionals) must stay
  language-independent. Language specifics only inside
  `{% if language == ... %}` blocks or conditional file/dir names.
- Never copy repo-only dirs (`docs/`, `tests/`, `examples/`, `scripts/`)
  into `template/` — `_subdirectory` exists precisely to exclude them.
- OpenCode/OpenSpec generation is optional (`enable_opencode`,
  `enable_openspec`); generated projects must work without both.
- Verify generation after template edits: `uv run pytest` (matrix
  suite). For behavior changes also update `openspec/specs/`.
- Jinja in the template: files needing rendering end in `.jinja`;
  rendered-content files must not contain literal `{{`/`{%` unless
  intended (tests grep for leftovers). GitHub `${{ }}` expressions are
  avoided in `ci.yml.jinja` for this reason.
- `template/.copier-answers.yml.jinja` renders answers via
  `_copier_answers|to_nice_yaml` — do not edit its content casually;
  Copier owns that file in generated projects.
