#!/bin/sh
# Run the Rust Service test suite (primary language: rust).
# See docs/testing-strategy.md. Fails clearly if required tooling is missing.
set -eu

if ! command -v cargo >/dev/null 2>&1; then
  echo "error: cargo not found on PATH (install: https://rustup.rs/)" >&2
  exit 1
fi
exec cargo test "$@"
