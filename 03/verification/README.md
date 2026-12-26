# Reproduction • 03

The Rust check uses supplied model values and counts. Expect totals 7.367423 and 34.560396 within rounding. The reference JSON is included. For the original replay, separately obtain dataset 10.5281/zenodo.23839724. From a disposable copy of its root run (cd mod5 && sha256sum -c PREDICTION_DIGESTS.txt) then python3 errors_v2.py under NumPy 2.3.5 and SciPy 1.17.0. Compare results/errors_v2.json against errors_v2_deposited.json. Matching digests do not date the predictions.

`verify.rs` is the shared arithmetic-fixture checker, byte-identical
across deposits 01, 03 and 06 by design so each Zenodo record stays
self-contained.

From this directory run sh run.sh with the listed tools installed, or run the relevant steps below in one shell after setting tmp=$(mktemp -d). The supplied Rust and Lean sources compile and pass under rustc (edition 2021) and Lean 4.24.0 as of 2026-12-26. Keep version logs and inspect axiom dependencies.

    rustc --edition=2021 -C overflow-checks=yes -O verify.rs -o "$tmp/verify"
    "$tmp/verify"
