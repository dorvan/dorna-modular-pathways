#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 experiment.py > "$tmp/results.json"
cmp results.json "$tmp/results.json"
python3 scale.py > "$tmp/scale.csv"
diff -u scale.csv "$tmp/scale.csv"
python3 controllo.py > "$tmp/controllo.txt"
diff -u controllo.txt "$tmp/controllo.txt"
rustc --edition=2021 -C overflow-checks=yes -O small.rs -o "$tmp/small"
"$tmp/small"
rustc --edition=2021 -C overflow-checks=yes -O verify.rs -o "$tmp/verify"
"$tmp/verify"
if command -v lean >/dev/null 2>&1; then
  lean Substrate.lean
else
  echo "SKIP: lean not installed - Substrate.lean certificate not re-checked (see paper for verified toolchain)"
fi
