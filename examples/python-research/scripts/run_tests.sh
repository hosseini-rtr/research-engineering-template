#!/bin/sh
# Run the Video Research Platform test suite (primary language: python).
# See docs/testing-strategy.md. Fails clearly if required tooling is missing.
set -eu

if ! command -v uv >/dev/null 2>&1; then
  echo "error: uv not found on PATH (install: https://docs.astral.sh/uv/)" >&2
  exit 1
fi
exec uv run pytest "$@"
