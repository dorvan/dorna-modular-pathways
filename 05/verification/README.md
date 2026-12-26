# Reproduction • 05

Use Python 3.12.16 and NumPy 2.3.5. experiment.py checks Table 1 and Table 4. The Rust programs address 15 ordered bins and 990 exhaustive comparisons. moments.tsv columns are q, step class, observed count, mean and standard deviation. scale.py regenerates Table 3 using an analytical pair sum. mc_check.py is an additional exploratory Monte Carlo check for the first interval with seed 20261224 and 5,000 samples in each of three models. Its last digits can vary across platforms. Substrate.lean covers the arithmetic of positive digital roots with an explicit convention at zero.

From this directory run sh run.sh with the listed tools installed, or run the relevant steps below in one shell after setting tmp=$(mktemp -d). The supplied Rust and Lean sources compile and pass under rustc (edition 2021) and Lean 4.24.0 as of 2026-12-26. Keep version logs and inspect axiom dependencies.

    python3 experiment.py > "$tmp/results.json"
    cmp results.json "$tmp/results.json"
    python3 scale.py > "$tmp/scale.csv"
    diff -u scale.csv "$tmp/scale.csv"
    python3 mc_check.py > "$tmp/mc_check.txt"
    diff -u mc_check.txt "$tmp/mc_check.txt"
    rustc --edition=2021 -C overflow-checks=yes -O small.rs -o "$tmp/small"
    "$tmp/small"
    rustc --edition=2021 -C overflow-checks=yes -O verify.rs -o "$tmp/verify"
    "$tmp/verify"
    lean Substrate.lean
