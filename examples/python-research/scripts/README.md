# Scripts — Video Research Platform

| Script | Purpose |
| --- | --- |
| `run_tests.sh` | Run the python test suite (entry point used by docs/CI). |
| `validate_structure.sh` | Check core files/directories exist (language-independent). |

`run_tests.sh` runs `uv run pytest`.

Scripts must be safe by default: no network, no secrets, no destructive
operations. Experiments run via their recorded configurations, not here.
