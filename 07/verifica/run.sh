#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 check.py arithmetic.tsv
python3 negative.py
rustc --edition=2021 -C overflow-checks=yes -O alternative.rs -o "$tmp/alternative"
"$tmp/alternative" arithmetic.tsv
rustc --edition=2021 -C overflow-checks=yes -O strict.rs -o "$tmp/strict"
"$tmp/strict" arithmetic.tsv
python3 negative.py "$tmp/strict" "$tmp/alternative"
if command -v lean >/dev/null 2>&1; then
  lean Core.lean
else
  echo "SKIP: lean not installed - Core.lean certificate not re-checked (see paper for verified toolchain)"
fi
