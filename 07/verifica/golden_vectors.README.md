# golden_vectors.json, public arithmetic core

This file freezes the **deterministic outputs** of the NumPath V005
engine's arithmetic core for regression/parity testing across Python,
Go, Rust, Zig and Lean.

## Deposited sections (public)

- `dr9`, digital root, 1..9 display convention (0→9); 251 keys,
  inputs −50…+200.
- `dr9_canon`, canonical residue `|n| % 9` in 0..8; 251 keys.
- `fib_mod9`, Fibonacci sequence mod 9; 48 terms.
- `pisano24`, Pisano period mod 9; 24 values.

Total: **574 elementary comparisons**, the exact coverage certified
by `parity/arithmetic.tsv`, `parity/zig/arithmetic_fixture.tsv` and
the Rust/Zig/Go/Python checkers in `parity/`.

## Scope note

The complete frozen specification of the V005 engine comprises
additional application-layer sections whose identifiers and symbolic
mappings are part of the project's private symbol registry. Those
sections are **not deposited** in this package and are retained in
internal project documentation. Their existence and integrity are
committed by `../withheld_sections_manifest.sha256` (per-section
SHA-256 digests under neutral indices; see paper 07 §5). The public
artifact contains only the arithmetic core described above; no claim
on the superior mapping layer's content is made or implied by this
deposit.
