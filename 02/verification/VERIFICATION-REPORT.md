# Independent verification: CONFLUENCE Z/9 PROJECT, Cristoni–Cristoni, "Prime Number Correlation Conjecture"
# (Zenodo 23421625, v4 of 2026-10-16) + deposited code (Zenodo 23839724)

Verification date: 2026-12-22. Verifier: Devin.
Method: independent Lean 4 + Mathlib formalization + re-execution of the deposited code.

## 1. Lean 4 formalization, `correlation_nodes_mathlib.lean` (335 lines)

Toolchain: Lean 4.34.1 + Mathlib rev `d13f23b` (same build as
`numpath_v005_mathlib.lean`). Compilation: **0 errors, 0 `sorry`**.
`#print axioms`: all theorems on the standard Mathlib
`[propext, Classical.choice, Quot.sound]`, **no `sorryAx`**.

### Covered (proven in the Lean kernel)

| Paper statement | Lean theorem | Notes |
|---|---|---|
| Def. 1 `T_i(n) = 1+(n−1) mod 9` | `Ti` | `0 ↦ 9`; the domain `n ≥ 1` is the one used by the construction (`S_n ≥ C = 17`) |
| Lemma 3(a) `T_i(n) ≡ n (mod 9)` | `Ti_modEq` | axioms `[propext, Quot.sound]` |
| Lemma 3(b) `T_i(n) ≡ n (mod 3)` | `Ti_modEq_three` | via `3 ∣ 9` |
| Lemma 3(c) `T_i(n) ∈ {3,6,9} ↔ 3∣n` | `Ti_mem_369_iff` | range `{1,…,9}` + finite |
| Thm 2 + Remark 4 (nodes) | `corrV_node_r1`, `corrV_node_r2`, `corrV_mem_369_iff` | stated in the generality of Remark 4: any sequence `a i ≡ r [MOD 3]`, `C ≡ 2 [MOD 3]`; the prime cases are instances (`T_i(p) ≡ p [MOD 3]`) |
| Remark 5 (sum of 3 consecutive values) | `corrV_three_sum_mem_369` | |
| Corollary 6 (block structure) | `corrV_block_central` | endpoint `V_{m+3}` node + `T_i(V_{m+1}+V_{m+2}) ∈ {3,6,9}` |
| Prop. 7(a) `V_n − V_{n−1} ≡ T_i(a_n)` | `corrV_sub_modEq` | equivalent additive form mod 9 |
| Prop. 7(b) period 9 (complete class) | `corrV_period9` (`Function.Periodic`) | proven for **every** `n ≥ 0` (the paper's `n ≥ 1` domain is contained). Proof: increment `S_{n+9}−S_n = Σ a_i = 9a₁+3(9n+36) ≡ 0 [MOD 9]`, the same arithmetic behind the paper's "three roots `{b,b+3,b+6}`" argument |

### NOT formalized (honestly declared)

- **Theorem 8** and **Remark 9**: they depend on **Shiu's theorem**
  (strings of consecutive primes in arithmetic progression), a
  complex-analytic result not present in Mathlib. They remain
  **PROBABLE-by-citation**: the logical dependency is explicit in the
  paper and the chain is correct.
- **The construction on true primes** (`xᵢ` primes > 10 with
  `T_i ∈ {1,4,7}`/`{2,5,8}`): the theorem is stated for arbitrary
  sequences in a fixed class mod 3 (Remark 4), which is exactly the
  scope of the paper's proof. The "primes" instance requires only
  `T_i(p) ≡ p [MOD 3]` (Lemma 3b); no missing deep input.

### Independent verification

This is a **second** independent formalization: the paper's Zenodo
deposit declares that "the elementary statements were formalised in
Lean 4, by an independent reviewer"; ours does not depend on that one.

## 2. Verification of the deposited code (Zenodo 23839724)

| Check | Result |
|---|---|
| `PREDICTION_DIGESTS.txt` vs `prediction_mod5.json`, `prediction_1e16.json` | **SHA-256 identical**; the blind-test predictions are indeed the frozen ones |
| `errors_v2.py` re-executed | reproduces `results/errors_v2.json` with **max relative deviation 5.6×10⁻¹²** over 1066 values (numpy/scipy float noise), chi² = 34.6 on 32 dof, p = 0.346, as per the abstract |
| Deposit structure | consistent with the README: mod3 (9 windows 10⁶–10¹⁵), mod5 (8 windows 10⁸–10¹⁶), blind-test protocol in 6 steps |

## 3. Recovered documentary lineage (Cristoni–Cristoni line, without Dorna)

| Date | Version | Content | File |
|---|---|---|---|
| Dec 2022 | Base conjectures (IT 7453951 / EN 7457617) | operator `T_i`, `Cu = 9`, cycle seed {1,4,7}/{2,5,8} | already in archive |
| 2024-05-28 | **V2** (11372249) | conjecture + Table 1 | `V2_2024-05-28.pdf/.txt` |
| 2024-06-01 | **V3 IT** (11408729) / **V3 EN** (11410597) | conjecture + Tables 1-2, observation on sums between nodes, **same Table 1 as V4** | `V3_it_2024-06-01.pdf/.txt`, `V3_en_2024-06-01.pdf/.txt` |
| 2026-10-16 | **V4** (23421625) | complete elementary proofs + gap mod 18 | `23421625.pdf/.txt` (already in archive) |

Note: V3 (2024) is **conjecture without proofs**; V4 (2026) provides the
proofs. The 2024 table nodes (`i ≡ 1` and `i ≡ 2 mod 3`) are exactly the
pattern that Theorem 2 proves: empirical coherence predating the proof.

Honest observation: the tables use a **subset** of the group's primes
(e.g. they skip 101, 107, 113, 127, 167 in group 2), probably for the
additional condition `j` of the conjecture statement or for
illustration. It does not affect the theorems (stated for arbitrary
sequences in a mod-3 class).

## 4. Final classification

- **CERTAIN** (kernel-verified): Lemma 3, Theorem 2, Remark 5,
  Corollary 6, Prop 7(a)+(b), all elementary statements of the paper.
- **PROBABLE-by-citation**: Theorem 8, Remark 9 (dependence on Shiu).
- **CERTAIN** (reproducibility): prediction digests + errors_v2.
- **Observation**: sample tables = subset of the group's primes.
