# Reproduction • 04

Joint review only. The Rust checker covers 37,760 finite cases. The Lean examples check rounded input arithmetic. Neither verifies the limit. The Python example gives slope zero and comparison −10/49. The accompanying windows refer to the October dataset only.

From this directory run sh run.sh with the listed tools installed, or run the relevant steps below in one shell after setting tmp=$(mktemp -d). The supplied Rust and Lean sources compile and pass under rustc (edition 2021) and Lean 4.24.0 as of 2026-12-26. Keep version logs and inspect axiom dependencies.

    python3 slope.py
    rustc --edition=2021 -C overflow-checks=yes -O verify.rs -o "$tmp/verify"
    "$tmp/verify"
    lean gapclass_dof.lean

The optional companion errors_v3_covbound.py uses the upstream dataset 23839724. Run in a disposable copy at its root with NumPy and SciPy installed.
