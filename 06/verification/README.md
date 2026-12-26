# Reproduction • 06

This deposit accompanies the paper "Certified Deterministic Core:
Lean 4 Formalization of Modular Digital Paths" (NumPath V005).

## Contents

- `Core.lean`, `Conversion.lean`, `Fibonacci.lean`, the
  arithmetic-core extraction: digital root, DR9 conversion convention,
  node congruences mod 3, Pisano period and Fibonacci-mod-9 laws.
  Compiles standalone (core Lean, no Mathlib), 0 `sorry`, axioms
  `[propext, Quot.sound]` only. The fuller certificate
  `numpath_v005.lean` / `numpath_v005_mathlib.lean` covering the
  application-layer specifications is retained in the authors' archive.
- `edge.py`, enumerates 81 states, 401 signed inputs and 4,000
  finite encoding cases for the edge conventions.
- `arithmetic.tsv`, shared arithmetic fixture (574 rows).
- `chunks.tsv`, `windows.tsv`, `names.tsv`, `moments.tsv`, evidence
  tables for the companion deposits.
- `verify.rs`, Rust checker for the arithmetic fixture; byte-identical
  across deposits 01, 03 and 06 by design (per-record self-containment).

## Toolchain

- Python 3.12+, Rust (rustc, edition 2021), Lean **4.24.0** or
  **4.34.1**, no Mathlib required.

## Run

```sh
sh run.sh        # edge.py + lean Conversion/Core/Fibonacci
rustc --edition=2021 -C overflow-checks=yes -O verify.rs -o verify && ./verify arithmetic.tsv
```

Re-verified locally on 2026-12-25 under both Lean versions: 0 errors.
