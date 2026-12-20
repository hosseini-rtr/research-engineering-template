#!/bin/sh
# Regenerate the committed example projects under examples/ from the
# current template. Run from anywhere; destinations are wiped first
# (only the three named example directories are removed).
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT"

gen() {
  name=$1
  shift
  rm -rf "examples/$name"
  copier copy --trust --defaults -d init_git=false "$@" . "examples/$name" >/dev/null
  echo "generated examples/$name"
}

gen python-research \
  -d project_name="Video Research Platform" \
  -d author_name="RET Examples" \
  -d profile=research -d language=python

gen rust-software \
  -d project_name="Rust Service" \
  -d author_name="RET Examples" \
  -d profile=software -d language=rust

gen generic-ai-ml \
  -d project_name="Vision ML Basics" \
  -d author_name="RET Examples" \
  -d profile=ai-ml -d language=generic -d enable_dvc=true

echo "examples regenerated (snapshots; re-run this script after template changes)"
