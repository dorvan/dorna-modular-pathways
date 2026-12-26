#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
here=$PWD
if [ -z "${MATHLIB:-}" ]; then
  echo "MATHLIB not set. One-time setup: sh setup-mathlib.sh, then export MATHLIB=<printed path>" >&2
  exit 1
fi
(cd "$MATHLIB" && lake env lean "$here/Nodes.lean")
