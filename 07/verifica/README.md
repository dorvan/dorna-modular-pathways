# Reproduction • 07

This deposit accompanies the paper "NumPath V005: Golden-Vector
Specification and Three-Language Parity".

## Contents

- `arithmetic.tsv`, shared fixture, 574 rows in `label ⇥ input ⇥
  expected` form over the `dr9` / `dr9_canon` / `fib_mod9` /
  `pisano24` families.
- `golden_vectors.json` + `golden_vectors.README.md`, frozen
  deterministic outputs of the public arithmetic core (4 sections,
  574 comparisons).
- `strict.rs`, strict checker: unique keys, exact domains, 3 fields;
  iterates Fibonacci residues.
- `alternative.rs`, `check.py`, `alternative_check.py`, second
  implementations via binomial sum (independent within the review,
  not external validation).
- `independent.rs`, re-derivation written from the definitions alone.
- `negative.py`, rejection tests for unknown, malformed, duplicate,
  altered and missing rows.
- `Core.lean`, arithmetic-core extraction (`DornaPath`,
  `PathFibonacci`); related statements only, does not read the file.
- `parity/`, `zig/parity_check.zig` (embedded fixture) and
  `rust/parity_check.rs` cross-language parity checkers.

## Toolchain

- Python 3.12+, Rust (rustc, edition 2021), Lean **4.24.0**, Zig **0.17.1**

## Run

```sh
sh run.sh        # check.py + negative.py + alternative/strict + lean Core.lean

# Parity checkers (from parity/):
cd parity/zig  && zig run parity_check.zig
cd parity/rust && rustc --edition=2021 -O parity_check.rs -o /tmp/pc \
                 && /tmp/pc ../../arithmetic.tsv
```

Expect `OK 574 vectors` / `seen=574 mismatches=0` everywhere.

Re-verified locally on 2026-12-25: all checkers pass; `negative.py`
rejects all five altered-input classes.
