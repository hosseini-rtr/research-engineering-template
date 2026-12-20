# Scripts — Vision ML Basics

| Script | Purpose |
| --- | --- |
| `run_tests.sh` | Run the generic test suite (entry point used by docs/CI). |
| `validate_structure.sh` | Check core files/directories exist (language-independent). |

`run_tests.sh` is a placeholder until a language toolchain is chosen.

Scripts must be safe by default: no network, no secrets, no destructive
operations. Experiments run via their recorded configurations, not here.
