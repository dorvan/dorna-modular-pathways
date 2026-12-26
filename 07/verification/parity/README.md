# Parity verification kit, NumPath V005 deterministic spec

**Scope note:** this kit contains *checkers and the formal
certificate* for the frozen golden vectors, **not** the engine
implementations. The Python reference engine and the Go port remain
internal project artifacts; the parity claim in the paper refers to
the documented production runs, and this deposit provides the
independently re-runnable checks below.

## Layout

| Dir | Content | Covers |
|---|---|---|
| `zig/` | `parity_check.zig` + embedded `arithmetic_fixture.tsv` | arithmetic fixture (574 rows) |
| `rust/` | `parity_check.rs` (strict: unique keys, exact domains, 3 fields) | arithmetic fixture (574 rows) |
| `../Core.lean` | arithmetic-core extraction (`DornaPath`, `PathFibonacci`) | deterministic core, kernel-checked (see paper 06) |

Fixture files at `verification/` root: `golden_vectors.json` (public
arithmetic core, 4 sections, 574 comparisons), `arithmetic.tsv`
(574 rows: dr9, dr9_canon, fib_mod9, pisano24). The complete
application-layer specification is retained internally (private symbol
registry) and is not part of this deposit.
`parity/zig/arithmetic_fixture.tsv` is a byte-identical copy of
`../arithmetic.tsv` required by `@embedFile` package rules.

Parity runs of the public arithmetic core (Python reference vs Go
checkers) are documented in the paper and in project records; the
engine sources and the application-layer specification themselves are
not part of this deposit.

## Verified results (2026-12-24)

- **Rust** `rustc --edition=2021 -O parity_check.rs && ./parity_check
  ../../arithmetic.tsv` → `seen=574 mismatches=0` → `OK 574 vectors`
- **Zig** `zig run parity_check.zig` (zig 0.17.1) → `seen=574
  mismatches=0` → `OK 574 vectors`
- **Lean 4** `../Core.lean`, kernel-checked, axioms
  `[propext, Quot.sound]` only, 0 `sorry`; re-verified 2026-12-25
  under Lean 4.24.0 and 4.34.1. The fuller certificate
  `numpath_v005.lean` covering the application-layer specifications
  is retained in the authors' archive (see paper 06).

## Reproduce

```bash
# Arithmetic fixture (574 rows), per-language checkers
rustc --edition=2021 -O parity/rust/parity_check.rs -o pc && \
    ./pc arithmetic.tsv
zig run parity/zig/parity_check.zig
lean Core.lean   # arithmetic-core extraction (companion deposit 06)
```

*All mathematical statements and proofs are the authors' own. The
Anthilla Cognitive Environment (ACE/ACECore stack, Anthilla S.r.l.)
and AI assistants Devin (Cognition, model SWE-2 Flash Max), OpenAI
ChatGPT and OpenAI Codex were used as auxiliary services for
verification and correction of this work.*
