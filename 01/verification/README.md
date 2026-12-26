# Reproduction • 01

The included 1,500 rows yield 17 windows and 34 maxima. Compare window_ranges.tsv and windows.tsv with errors_v3_covbound.json. The extracted-data check does not regenerate the upstream models or partition covariances. For a full rerun, place errors_v3_covbound.py next to errors_v2.py in a disposable copy of Zenodo 23839724 with its original mod3, mod5 and results directories. Run python3 errors_v3_covbound.py there using NumPy 2.3.5 and SciPy 1.17.0.

`verify.rs` is the shared arithmetic-fixture checker, byte-identical
across deposits 01, 03 and 06 by design so each Zenodo record stays
self-contained.

`cov.py` + `cov.json` are the audit-kit cross-check cited in the paper
(§4): run `cov.py` from the root of a disposable copy of Zenodo
23839724 (it imports that deposit's `errors_v2` and needs NumPy); the
emitted correlation matrices must match `cov.json`.

From this directory run sh run.sh with the listed tools installed, or run the relevant steps below in one shell after setting tmp=$(mktemp -d). The supplied Rust and Lean sources compile and pass under rustc (edition 2021) and Lean 4.24.0 as of 2026-12-26. Keep version logs and inspect axiom dependencies.

    rustc --edition=2021 -C overflow-checks=yes -O verify.rs -o "$tmp/verify"
    "$tmp/verify"
