# Extensions — catalog and how to extend RET

## Built-in optional extensions

| Extension | Question | Generates | Needs at runtime |
| --- | --- | --- | --- |
| GitHub Actions | `enable_github_actions` | `.github/workflows/ci.yml` (per-language job; MATLAB job fails instructively without a licensed runner) | GitHub |
| Docker | `enable_docker` | `Dockerfile` (per-language; MATLAB starter exits 1 by design) + `.dockerignore` | Docker |
| DVC | `enable_dvc` | `.dvc/config`, `.dvc/.gitignore`, `.dvcignore` (starter — run `dvc init` to complete) | DVC (optional) |
| Jupyter | `enable_jupyter` | `notebooks/example.ipynb` (markdown-only, kernel-independent) + README | Jupyter |
| MLflow | `enable_mlflow` | `mlflow/README.md` + `tracking_config.example.yaml` | MLflow client (optional) |
| MkDocs | `enable_mkdocs` | `mkdocs.yml` + `docs/index.md` (builtin `readthedocs` theme, no extra deps) | `pip install mkdocs` |

Each is independent: enable any subset, in any language/profile.
Enabling later in an existing project: re-run
`copier update --trust` and flip the answer, or copy the files from
`template/` manually following the conditionals.

Do not add an extension by default-on: optional means opt-in.

## Recipe: add a language adapter

1. Add a choice to `language` in `copier.yml` (label + value).
2. Under `template/`, add files whose names start with
   `{% if language == '<value>' %}...{% endif %}` (or conditionals
   inside shared files such as `README.md.jinja`, `scripts/run_tests.sh.jinja`,
   `.gitignore.jinja`, `docs/testing-strategy.md.jinja`).
3. Derived names: reuse `python_package`/`package_name`/`r_package`
   or add a `when: false` computed question.
4. Add/extend a case in `tests/test_generation.py`: assert adapter
   files exist **and** other languages' files are absent.
5. Update README/docs tables (matrix, validation status).

Adding a language must not touch the generic core.

## Recipe: add a profile

1. Add a choice to `profile` in `copier.yml`.
2. Gate new dirs with `{% if profile == '<value>' %}dir{% endif %}`
   (combine with `in [...]` when shared, e.g. research+ai-ml).
3. Conditional doc links in `template/README.md.jinja` /
   `docs/README.md.jinja`; matrix case in tests.

## Recipe: add an extension

1. Boolean question `enable_<name>` in `copier.yml` (default false).
2. Files under `template/{% if enable_<name> %}...{% endif %}` names;
   conditional mentions in generated README (section per extension).
3. One matrix case with the extension on + assertions that files
   appear only then (spot-check one off-case too).

## Recipe: add an OpenCode agent / skill

Agents: `template/{% if enable_opencode %}.opencode{% endif %}/agents/<id>.md`
with V2 frontmatter (`description`, `mode`, ordered `permissions`).
Skills: same pattern under `skills/<id>/SKILL.md` with `name` +
`description` frontmatter and Purpose/Activation/Inputs/Workflow/
Outputs/Constraints/Quality sections. Keep them language-independent
unless the capability is inherently language-specific (then gate on
`language` too and say so in `description`).

## Recipe: add a license

Add a choice in `copier.yml` and an `{% elif license == ... %}` branch
with the **full** license text in `template/LICENSE.jinja` (GPL-3.0 is
the known missing one-by-design: ~35k chars; append its full text).
