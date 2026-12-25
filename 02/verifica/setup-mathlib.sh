#!/bin/sh
# setup-mathlib.sh, one-time fetch of Mathlib for paper 02.
#
# Clones mathlib4 at the pinned revision and downloads the precompiled
# cache (~5 GB total). Afterwards:
#   export MATHLIB=$HOME/mathlib4   # or the path printed below
#   sh run.sh
set -eu

REV="d13f23b723b8a846827a245b89c10fc7d3f11612"
DIR="${MATHLIB_DIR:-$HOME/mathlib4}"

if [ ! -d "$DIR/.git" ]; then
  git clone --filter=blob:none https://github.com/leanprover-community/mathlib4 "$DIR"
fi
cd "$DIR"
git fetch --depth 1 origin "$REV" 2>/dev/null || git fetch origin
git checkout --detach "$REV"
lake exe cache get

echo ""
echo "Mathlib ready at: $DIR"
echo "Run:  export MATHLIB=$DIR && cd - && sh run.sh"
