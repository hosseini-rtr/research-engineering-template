# Contributing to the Research Engineering Template

## Development setup

```bash
uv sync   # Python >=3.11; installs copier + pytest for template tests
```

## Run the template tests

```bash
uv run pytest
```

`tests/test_generation.py` generates the seven-profile matrix from the
task specification (generic/research, python/research, rust/software,
matlab/research, R/ai-ml, python/research+DVC,
generic/software+OpenCode-disabled) into temp dirs and asserts:
expected trees, cross-language absence, no unresolved Jinja, valid
`opencode.jsonc`/`openspec/config.yaml`, and resolvable doc links.
Copier must be on PATH (`uv tool install copier`).

## Change workflow

1. Branch from `main`; Conventional Commits.
2. Template changes live in `template/` (rendered tree) and `copier.yml`
   (questions). Keep the generic core language-independent: language
   specifics only in conditionals (`{% if language == ... %}`).
3. Every new conditional file/dir needs a matrix case or an assertion
   update in `tests/test_generation.py`.
4. Run tests; regenerate examples when the skeleton changes:
   `./scripts/generate_examples.sh`
5. Behavior changes to generation should update `openspec/specs/` +
   a change under `openspec/changes/` (see `openspec/config.yaml`).

## Verifying integrations (manual, versioned)

- OpenCode: schema is V2 (`https://opencode.ai/config.json`); agents use
  `mode`/`permissions` frontmatter; skills are `.opencode/skills/<id>/SKILL.md`.
  Generated `opencode.jsonc` must stay plain-JSON parseable.
- OpenSpec: skeleton mirrors `openspec init` output (verified against
  OpenSpec 2.4.1). `openspec validate --specs/--all` on a generated
  project must not error on the skeleton.
- Copier: `_min_copier_version` is 9.0.0; verified with 9.19.1.

## Releasing (for `copier update` users)

Tag `vMAJOR.MINOR.PATCH` on `main` (SemVer). Generated projects update
with `copier update --trust` from their `.copier-answers.yml`.

## Known environment limits

MATLAB and R toolchains are usually absent in CI/dev containers:
validation for those adapters is structural (files, names) plus
`validate_structure.sh`; run their smoke tests where licensed tooling
exists. See docs/ARCHITECTURE.md → Validation status.
