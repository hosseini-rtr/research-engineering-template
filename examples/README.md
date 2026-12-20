# Examples

Committed snapshots generated from the current template — browse these
to see exactly what `copier copy` produces:

| Directory | Answers |
| --- | --- |
| `python-research/` | Python + Research Project (OpenCode+OpenSpec on) |
| `rust-software/` | Rust + Software Engineering Project |
| `generic-ai-ml/` | Generic + AI/ML Project + DVC starter |

Regenerate after template changes:

```bash
./scripts/generate_examples.sh   # or: make examples
```

Notes:

- `.copier-answers.yml` in each snapshot records `_src_path: .`
  (the template repo root at generation time). Treat examples as
  read-only snapshots: to update them, re-run the script — do not run
  `copier update` inside an example.
- Snapshots contain no virtualenvs or build artifacts.
- Full generation matrix (7 required cases + extras) is tested by
  `tests/test_generation.py`.
