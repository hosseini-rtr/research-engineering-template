# Scripts — Rust Service

| Script | Purpose |
| --- | --- |
| `run_tests.sh` | Run the rust test suite (entry point used by docs/CI). |
| `validate_structure.sh` | Check core files/directories exist (language-independent). |

`run_tests.sh` runs `cargo test`.

Scripts must be safe by default: no network, no secrets, no destructive
operations. Experiments run via their recorded configurations, not here.
