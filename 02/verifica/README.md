# Reproduction • 02

This deposit accompanies the paper "A Lean 4 Formalization and
Statement-Level Audit of the Elementary Results of Cristoni–Cristoni
v4 (Zenodo 23421625)".

## Contents

- `Nodes.lean`, `correlation_nodes_mathlib.lean`, Lean 4 + Mathlib
  formalizations of the elementary statements (digital root `Ti`,
  Lemma 3, Theorem 2 in the Remark-4 generality, Remarks 5–6,
  Proposition 7). Kernel-checked: 0 errors, 0 `sorry`, axioms
  `[propext, Classical.choice, Quot.sound]` only.
- `VERIFICATION-REPORT.md`, statement-level audit: which claims are
  formalized verbatim, which required domain corrections, which remain
  outside the formalized boundary.
- `errors_v2_deposited.json`, reproduction output for deposit
  Zenodo 23839724 (1066 values).
- `arithmetic.tsv`, shared arithmetic fixture (574 rows).

## Toolchain

- Lean **4.34.1** + Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612`
- A Mathlib project checkout is required; point `MATHLIB` at it.

## Setup (one time, ~5 GB)

```sh
sh setup-mathlib.sh   # clones mathlib4 @ pinned rev + fetches cache
export MATHLIB=$HOME/mathlib4   # or the path the script prints
```

## Run

```sh
export MATHLIB=/path/to/mathlib-project   # with the pinned revision
sh run.sh                                  # compiles Nodes.lean
(cd "$MATHLIB" && lake env lean "$PWD/correlation_nodes_mathlib.lean")
```

Re-verified locally on 2026-12-25: both files compile with 0 errors.
