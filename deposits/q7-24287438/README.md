# Code and data companion — q = 7 gap classes modulo 98

Companion deposit for the paper **"How the zeros of the L-functions enter the
gap classes of the primes: a local = global test at q = 3, 5, 7"**
(DOI: 10.5281/zenodo.24287438, reference [3] of that paper).

This deposit contains the prime data, the sieve-model step counts, the frozen
elasticity predictions, and the code that reproduces every q = 7 number of the
paper: the measured elasticities of Table 5, the pooled elasticities of
Table 6, the gap-class frequencies, the variance ratios, and the blind-test
comparison against the S23 / S29 predictions.

## Contents

```
prediction_q7_eps_S23.json     frozen S23 elasticity predictions (4 blind windows)
prediction_q7_eps_S29.json     frozen S29 elasticity predictions (4 blind windows)
PREDICTION_DIGESTS.txt         SHA-256 digests + provenance note

code/
  sieve_q7.c                   segmented Eratosthenes sieve -> per-sub-window counts
  Nz_q7.py                     admissible-integer step counts N_s^(z)(k), z = 23, 29
  predict_q7.py                elasticity predictions, eqs. (5) and (7)
  analyze_q7.py                OLS elasticities + variance ratios (paper section 6)
  stats_q7.py                  pooled/global statistics -> q7_stats.json

data/
  q7_w<lo>.bin.gz              per-sub-window counts, 5 windows (see format below)
  N_q7_z23_a1.json             N_s^(23)(k), |A_z|, boost   (z = 23)
  N_q7_z29_a1.json             N_s^(29)(k), |A_z|, boost   (z = 29)
  q7_eps_all_heights.json      predicted + Table-5 values at all 5 heights
  q7_analysis.json             measured elasticities a = 1, variances
  q7_stats.json                pooled elasticities (all a), global slopes, variances
```

## Windows

Primes were enumerated in the five windows of the paper's protocol:

| label | interval              | width   |
|-------|-----------------------|---------|
| 1e11  | [10^11, 10^11 + 10^9) | 10^9    |
| 1e12  | [10^12, 10^12 + 10^9) | 10^9    |
| 1e13  | [10^13, 10^13 + 10^9) | 10^9    |
| 1e14  | [10^14, 10^14 + 10^9) | 10^9    |
| 1e15  | [10^15, 10^15 + 2·10^9)| 2·10^9  |

For every residue class a = 1..6 mod 7, consecutive primes p < p' of the class
give a step of gap p' − p (divisible by 14) whose gap class is
s = (p' − p)/14 mod 7, i.e. the gap modulo 98 lies in {0, 14, ..., 84}.
Steps are assigned to the sub-window containing their first prime, for
sub-window lengths h ∈ {10^3, 10^4, 10^5, 10^6, 10^7}.

## Binary format of q7_w<lo>.bin(.gz)

Header: `u64 lo, u64 hi, u32 nh, u64 h[nh], u32 na` (little-endian).
Payload: for each class index a_idx = 0..5 (class a = a_idx + 1) and each
h_idx = 0..nh−1, an int32 array `[nsub][9]` with
`nsub = ceil((hi−lo)/h)`, row = {nprimes, nsteps, cls0, ..., cls6}:

- `nprimes`: class-a primes whose value lies in the sub-window
- `nsteps`: steps of the class-a sequence starting in the sub-window
- `cls_s`: those steps whose gap class is s

Decompress with `gunzip` (or read via `gzip.open` in Python).

## Reproduction

Requires: `gcc`, `python3` with `numpy`.

```sh
# 1. sieve the five windows (~1 min on one core)
gcc -O3 -march=native -o sieve_q7 code/sieve_q7.c -lm
./sieve_q7 data_raw/          # writes data_raw/q7_w*.bin

# 2. admissible-integer step counts for the sieve models (seconds)
cd data_raw
python3 ../code/Nz_q7.py 23 60 1    # -> N_q7_z23_a1.json  (~15 s)
python3 ../code/Nz_q7.py 29 60 1    # -> N_q7_z29_a1.json  (~3 min)
cd ..

# 3. frozen predictions (needs the two N_*.json in cwd)
python3 code/predict_q7.py          # -> prediction_q7_eps_S23/S29.json

# 4. measured statistics
python3 code/analyze_q7.py          # -> q7_analysis.json
python3 code/stats_q7.py            # -> q7_stats.json
```

`analyze_q7.py` and `stats_q7.py` read `data/q7_w*.bin`; symlink or copy the
sieved files into `data/` first (or gunzip the shipped `.bin.gz` into `data/`).

## Verification anchors (all reproduced by this deposit)

| quantity | value | check |
|---|---|---|
| primes in [10^13, 10^13+10^9) | 33 405 006 | exact, paper section 5 |
| \|A_z\| for S29, q = 7, a = 1 | 170 311 680 | exact, paper section 2.2 |
| measured ε̂_s, Table 5 (a = 1) | 35 values | max \|diff\| = 0.001 (print precision) |
| pooled ε̂_s, Table 6 (all a) | 35 values | max \|diff\| = 0.001 |
| frozen S29 predictions, Table 5 | 35 values | max \|diff\| = 0.0005 |
| max \|S23 − S29\| | 0.0020 | paper: "less than 0.002" |

## Provenance of the predictions

The original `prediction_q7_eps_S23.json` / `prediction_q7_eps_S29.json`
files were written on 2026-11-01 (digests recorded in the paper, see
PREDICTION_DIGESTS.txt) but the file bytes did not survive.  The files shipped
here are **regenerated on 2026-12-26** from the closed formulas (5) and (7) of
the paper, with N_s^(z)(k) recomputed by `code/Nz_q7.py`.  Every published
number that depends on them is reproduced to print precision (table above),
so the frozen content is verified even though the original byte stream is
not recoverable.  This is stated here rather than implied.

The prime data were sieved on 2026-12-26 with `code/sieve_q7.c`; the sieve is
deterministic and reproduces the paper's prime count exactly.
