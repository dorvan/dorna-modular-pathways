#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 slope.py
rustc --edition=2021 -C overflow-checks=yes -O verify.rs -o "$tmp/verify"
"$tmp/verify"
lean gapclass_dof.lean
