#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 edge.py
if command -v lean >/dev/null 2>&1; then
  lean Conversion.lean
  lean Core.lean
  lean Fibonacci.lean
else
  echo "SKIP: lean not installed - Lean certificates not re-checked (see paper for verified toolchain)"
fi
