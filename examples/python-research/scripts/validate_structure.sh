#!/bin/sh
# Validate that the expected core layout exists (language-independent).
# Exits non-zero and lists missing paths. Safe: read-only checks only.
set -u

missing=0
check() {
  if [ ! -e "$1" ]; then
    echo "missing: $1" >&2
    missing=1
  fi
}

check_file() { [ -f "$1" ] || { echo "missing file: $1" >&2; missing=1; }; }
check_dir()  { [ -d "$1" ] || { echo "missing dir:  $1" >&2; missing=1; }; }

for f in README.md AGENTS.md CONTRIBUTING.md LICENSE .gitignore; do
  check_file "$f"
done
for d in docs tests scripts src; do
  check_dir "$d"
done
check_file docs/testing-strategy.md
check_file docs/traceability.md
check_file docs/reproducibility.md
check_file docs/decisions/README.md
check_file scripts/run_tests.sh
check_file scripts/validate_structure.sh

if [ "$missing" -ne 0 ]; then
  echo "structure validation FAILED" >&2
  exit 1
fi
echo "structure validation passed"
