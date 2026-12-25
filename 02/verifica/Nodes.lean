import Mathlib

/-!
# Lean 4 + Mathlib formalization of "Correlation Nodes of the Prime Numbers"
# (Cristoni–Cristoni, Zenodo 23421625, v4 of 2026-10-16)

Independent formalization of the **elementary** statements of the paper:

* **Definition 1** (digital root): `T_i(n) = 1 + (n−1) mod 9` for `n ≥ 1`;
  here `Ti n` with `0 ↦ 9` (the `n ≥ 1` domain is all the construction uses,
  since `S_n ≥ C ≥ 2`).
* **Lemma 3**: (a) `T_i(n) ≡ n [MOD 9]`, (b) `T_i(n) ≡ n [MOD 3]`,
  (c) `T_i(n) ∈ {3,6,9} ↔ 3 ∣ n`.
* **Theorem 2** (correlation nodes), in the generality of **Remark 4**:
  for ANY sequence `a` with `a i ≡ r [MOD 3]` (`r ∈ {1,2}`) and `C ≡ 2 [MOD 3]`,
  `V_n = T_i(C + Σ_{i≤n} T_i(a_i))` satisfies `V_n ∈ {3,6,9} ↔ 2 + r·n ≡ 0 [MOD 3]`,
  i.e. nodes at `n ≡ 1` (r = 1) and `n ≡ 2` (r = 2). The prime sequences of the
  paper are instances: `T_i(p) ≡ p [MOD 3]` (Lemma 3(b)) and
  `T_i(p) ∈ {1,4,7}` resp. `{2,5,8}` forces `p ≡ 1` resp. `2 [MOD 3]`.
* **Remark 5**: the digital root of the sum of three consecutive correlation values is a member of {3,6,9}.
* **Corollary 6** (block structure): at a node `m`, the endpoint `V_{m+3}` is a
  node and `T_i(V_{m+1} + V_{m+2}) ∈ {3,6,9}`.
* **Proposition 7(a)**: `V_n ≡ V_{n−1} + T_i(a_n) [MOD 9]` for `n ≥ 1`
  (additive form of the paper's `V_n − V_{n−1} ≡ T_i(a_n) (mod 9)`).
* **Proposition 7(b)**: on a complete class `a_i = a_1 + 3(i−1)` the
  correlation sequence has period 9, `V_{n+9} = V_n` for all `n`
  (`Function.Periodic`). Proof: the 9-term increment of `S` is
  `Σ a_i = 9a₁ + 3(9n+36) ≡ 0 [MOD 9]`, the same arithmetic behind the
  paper's "three digital roots `{b, b+3, b+6}` per period" argument.

NOT formalized (declared): **Theorem 8** and **Remark 9** depend on Shiu's
theorem (strings of consecutive primes in arithmetic progressions), an external analytic result. No formal certification of these statements is claimed.

Toolchain: Lean 4.34.1 + Mathlib (build reported in V6).
`#print axioms` at the end.
-/

namespace CristoniCorrelationNodes

/-- Digital root `T_i(n)`: value in `{1,…,9}` from repeated digit summation;
    closed form `1 + (n−1) mod 9` for positive inputs (paper Definition 1). The code alone adds `0 ↦ 9`. -/
def Ti (n : ℕ) : ℕ := if n = 0 then 9 else 1 + ((n - 1) % 9)

/-- `T_i` lands in `{1,…,9}` (paper: "the value in {1,…,9}"). -/
theorem Ti_mem_Icc (n : ℕ) : Ti n ∈ Finset.Icc 1 9 := by
  unfold Ti
  split_ifs with h
  · simp
  · exact Finset.mem_Icc.mpr ⟨by omega, by omega⟩

theorem Ti_ge_one (n : ℕ) : 1 ≤ Ti n := (Finset.mem_Icc.mp (Ti_mem_Icc n)).1
theorem Ti_le_nine (n : ℕ) : Ti n ≤ 9 := (Finset.mem_Icc.mp (Ti_mem_Icc n)).2

/-- **Lemma 3(a)**: `T_i(n) ≡ n [MOD 9]`. -/
theorem Ti_modEq (n : ℕ) : Ti n ≡ n [MOD 9] := by
  show Ti n % 9 = n % 9
  unfold Ti
  split_ifs with hn
  · rw [hn]
  · by_cases hr : n % 9 = 0
    · obtain ⟨k, rfl⟩ := Nat.dvd_of_mod_eq_zero hr
      have hk1 : 1 ≤ k := by
        rcases Nat.eq_zero_or_pos k with rfl | hpos
        · simp at hn
        · exact hpos
      have hnm1 : 9 * k - 1 = 8 + (k - 1) * 9 := by omega
      have hsub : (9 * k - 1) % 9 = 8 := by
        rw [hnm1, Nat.add_mul_mod_self_right]
      rw [hsub, show 1 + 8 = 9 from rfl, mul_comm 9 k, Nat.mul_mod_left]
    · have hrpos : 0 < n % 9 := Nat.pos_of_ne_zero hr
      have hrlt : n % 9 < 9 := Nat.mod_lt _ (by decide)
      have hnm1 : n - 1 = (n % 9 - 1) + 9 * (n / 9) := by omega
      have hsub : (n - 1) % 9 = n % 9 - 1 := by
        rw [hnm1, Nat.add_mul_mod_self_left]
        exact Nat.mod_eq_of_lt (by omega)
      rw [hsub]
      have hsum : 1 + (n % 9 - 1) = n % 9 := by omega
      rw [hsum, Nat.mod_mod]

/-- **Lemma 3(b)**: `T_i(n) ≡ n [MOD 3]` (since `3 ∣ 9`). -/
theorem Ti_modEq_three (n : ℕ) : Ti n ≡ n [MOD 3] := by
  exact (Ti_modEq n).of_dvd (by decide : 3 ∣ 9)

/-- Finite check: for `m ∈ {1,…,9}`, `m ∈ {3,6,9} ↔ 3 ∣ m`. -/
theorem mem_369_iff_dvd_of_le (m : ℕ) (hm1 : 1 ≤ m) (hm9 : m ≤ 9) :
    m ∈ ({3, 6, 9} : Finset ℕ) ↔ 3 ∣ m := by
  simp only [Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro (rfl | rfl | rfl) <;> omega
  · intro h
    rw [Nat.dvd_iff_mod_eq_zero] at h
    omega

/-- **Lemma 3(c)**: `T_i(n) ∈ {3,6,9} ↔ 3 ∣ n`. -/
theorem Ti_mem_369_iff (n : ℕ) : Ti n ∈ ({3, 6, 9} : Finset ℕ) ↔ 3 ∣ n := by
  have hb := Ti_mem_Icc n
  have h3 := Ti_modEq_three n
  have hdvd : (3 ∣ Ti n) ↔ (3 ∣ n) := by
    rw [Nat.dvd_iff_mod_eq_zero, Nat.dvd_iff_mod_eq_zero]
    exact ⟨fun h => h3 ▸ h, fun h => h3.symm ▸ h⟩
  have hI := mem_369_iff_dvd_of_le (Ti n) (Finset.mem_Icc.mp hb).1 (Finset.mem_Icc.mp hb).2
  exact hI.trans hdvd

/-- Cumulative sum `S_n = C + Σ_{i=1}^n T_i(a_i)` (1-based sequence `a`). -/
def corrS (C : ℕ) (a : ℕ → ℕ) : ℕ → ℕ
  | 0 => C
  | n + 1 => corrS C a n + Ti (a (n + 1))

/-- Correlation value `V_n = T_i(S_n)`. -/
def corrV (C : ℕ) (a : ℕ → ℕ) (n : ℕ) : ℕ := Ti (corrS C a n)

/-- Complete class `a_i = a_1 + 3(i−1)` (Proposition 7(b)): one full set of
    residues mod 3, hence the `T_i`-values cycle through `{b, b+3, b+6}`. -/
def aComplete (a1 : ℕ) (i : ℕ) : ℕ := a1 + 3 * (i - 1)

theorem corrS_succ (C : ℕ) (a : ℕ → ℕ) (n : ℕ) :
    corrS C a (n + 1) = corrS C a n + Ti (a (n + 1)) := rfl

/-- `S_n ≡ C + r·n [MOD 3]` when every `a i ≡ r [MOD 3]`
    (each `T_i(a i) ≡ a i ≡ r [MOD 3]` by Lemma 3(b)). -/
theorem corrS_modEq_three (C : ℕ) (a : ℕ → ℕ) (r : ℕ) (n : ℕ)
    (har : ∀ i, a i ≡ r [MOD 3]) (hC : C ≡ 2 [MOD 3]) :
    corrS C a n ≡ 2 + r * n [MOD 3] := by
  induction n with
  | zero => simpa [corrS] using hC
  | succ n ih =>
    rw [corrS_succ]
    have h1 : Ti (a (n + 1)) ≡ r [MOD 3] :=
      (Ti_modEq_three (a (n + 1))).trans (har (n + 1))
    have h2 := ih.add h1
    have harith : (2 + r * n) + r ≡ 2 + r * (n + 1) [MOD 3] := by
      show ((2 + r * n) + r) % 3 = (2 + r * (n + 1)) % 3
      rw [Nat.mul_succ]
      omega
    exact h2.trans harith

/-- `V_n ≡ 2 + r·n [MOD 3]` (paper proof of Theorem 2, first display). -/
theorem corrV_modEq_three (C : ℕ) (a : ℕ → ℕ) (r : ℕ) (n : ℕ)
    (har : ∀ i, a i ≡ r [MOD 3]) (hC : C ≡ 2 [MOD 3]) :
    corrV C a n ≡ 2 + r * n [MOD 3] := by
  exact (Ti_modEq_three (corrS C a n)).trans (corrS_modEq_three C a r n har hC)

/-- **Theorem 2 (node criterion)**, Remark-4 generality:
    `V_n ∈ {3,6,9} ↔ S_n ≡ 0 [MOD 3] ↔ 2 + r·n ≡ 0 [MOD 3]`. -/
theorem corrV_mem_369_iff (C : ℕ) (a : ℕ → ℕ) (r : ℕ) (n : ℕ)
    (har : ∀ i, a i ≡ r [MOD 3]) (hC : C ≡ 2 [MOD 3]) :
    corrV C a n ∈ ({3, 6, 9} : Finset ℕ) ↔ 2 + r * n ≡ 0 [MOD 3] := by
  show Ti (corrS C a n) ∈ ({3, 6, 9} : Finset ℕ) ↔ 2 + r * n ≡ 0 [MOD 3]
  rw [Ti_mem_369_iff (corrS C a n)]
  have hmod : corrS C a n % 3 = (2 + r * n) % 3 :=
    corrS_modEq_three C a r n har hC
  rw [Nat.dvd_iff_mod_eq_zero, hmod]
  exact Iff.rfl

/-- Arithmetic: `2 + n ≡ 0 [MOD 3] ↔ n ≡ 1 [MOD 3]` (group r = 1). -/
theorem node_arith_one (n : ℕ) : 2 + 1 * n ≡ 0 [MOD 3] ↔ n ≡ 1 [MOD 3] := by
  show (2 + 1 * n) % 3 = 0 ↔ n % 3 = 1 % 3
  omega

/-- Arithmetic: `2 + 2n ≡ 0 [MOD 3] ↔ n ≡ 2 [MOD 3]` (group r = 2;
    `2` is its own inverse mod 3). -/
theorem node_arith_two (n : ℕ) : 2 + 2 * n ≡ 0 [MOD 3] ↔ n ≡ 2 [MOD 3] := by
  show (2 + 2 * n) % 3 = 0 ↔ n % 3 = 2 % 3
  omega

/-- **Theorem 2, group r = 1**: nodes exactly at `n ≡ 1 [MOD 3]`. -/
theorem corrV_node_r1 (C : ℕ) (a : ℕ → ℕ) (n : ℕ)
    (har : ∀ i, a i ≡ 1 [MOD 3]) (hC : C ≡ 2 [MOD 3]) :
    corrV C a n ∈ ({3, 6, 9} : Finset ℕ) ↔ n ≡ 1 [MOD 3] := by
  rw [corrV_mem_369_iff C a 1 n har hC]
  exact node_arith_one n

/-- **Theorem 2, group r = 2**: nodes exactly at `n ≡ 2 [MOD 3]`. -/
theorem corrV_node_r2 (C : ℕ) (a : ℕ → ℕ) (n : ℕ)
    (har : ∀ i, a i ≡ 2 [MOD 3]) (hC : C ≡ 2 [MOD 3]) :
    corrV C a n ∈ ({3, 6, 9} : Finset ℕ) ↔ n ≡ 2 [MOD 3] := by
  rw [corrV_mem_369_iff C a 2 n har hC]
  exact node_arith_two n

/-- **Remark 5**: the digital root of the sum of three consecutive correlation values is a member
    of `{3,6,9}` (their sum is `≡ 0 [MOD 3]`, and `≥ 3`). -/
theorem corrV_three_sum_mem_369 (C : ℕ) (a : ℕ → ℕ) (r m : ℕ)
    (har : ∀ i, a i ≡ r [MOD 3]) (hC : C ≡ 2 [MOD 3]) :
    Ti (corrV C a m + corrV C a (m + 1) + corrV C a (m + 2)) ∈ ({3, 6, 9} : Finset ℕ) := by
  have h0 := corrV_modEq_three C a r m har hC
  have h1 := corrV_modEq_three C a r (m + 1) har hC
  have h2 := corrV_modEq_three C a r (m + 2) har hC
  have h01 := h0.add h1
  have h012 := h01.add h2
  have hsum : corrV C a m + corrV C a (m + 1) + corrV C a (m + 2) ≡ 0 [MOD 3] := by
    apply h012.trans
    have ea : r * (m + 1) = r * m + r := by ring
    have eb : r * (m + 2) = r * m + 2 * r := by ring
    rw [ea, eb]
    show (((2 + r * m) + (2 + (r * m + r))) + (2 + (r * m + 2 * r))) % 3 = 0 % 3
    omega
  have hge : 3 ≤ corrV C a m + corrV C a (m + 1) + corrV C a (m + 2) := by
    have g0 := Ti_ge_one (corrS C a m)
    have g1 := Ti_ge_one (corrS C a (m + 1))
    have g2 := Ti_ge_one (corrS C a (m + 2))
    unfold corrV at g0 g1 g2 ⊢
    omega
  have hdvd : 3 ∣ corrV C a m + corrV C a (m + 1) + corrV C a (m + 2) := by
    exact Nat.dvd_iff_mod_eq_zero.mpr hsum
  exact (Ti_mem_369_iff _).mpr hdvd

/-- **Corollary 6** (block structure): at a node index `m`, the endpoint
    `V_{m+3}` is a node and `T_i(V_{m+1} + V_{m+2}) ∈ {3,6,9}`. -/
theorem corrV_block_central (C : ℕ) (a : ℕ → ℕ) (r m : ℕ)
    (har : ∀ i, a i ≡ r [MOD 3]) (hC : C ≡ 2 [MOD 3])
    (hm : corrV C a m ∈ ({3, 6, 9} : Finset ℕ)) :
    corrV C a (m + 3) ∈ ({3, 6, 9} : Finset ℕ) ∧
    Ti (corrV C a (m + 1) + corrV C a (m + 2)) ∈ ({3, 6, 9} : Finset ℕ) := by
  have hm0 : 2 + r * m ≡ 0 [MOD 3] := (corrV_mem_369_iff C a r m har hC).mp hm
  have hm0' : (2 + r * m) % 3 = 0 := hm0
  -- endpoint m+3 is a node: 2 + r*(m+3) ≡ 0 follows from 2 + r*m ≡ 0
  have hm3 : 2 + r * (m + 3) ≡ 0 [MOD 3] := by
    have e : r * (m + 3) = r * m + 3 * r := by ring
    rw [e]
    show (2 + (r * m + 3 * r)) % 3 = 0 % 3
    omega
  have hend : corrV C a (m + 3) ∈ ({3, 6, 9} : Finset ℕ) :=
    (corrV_mem_369_iff C a r (m + 3) har hC).mpr hm3
  -- central pair: V_{m+1} + V_{m+2} ≡ (2+r(m+1)) + (2+r(m+2)) ≡ 0 [MOD 3]
  have hmid1 := corrV_modEq_three C a r (m + 1) har hC
  have hmid2 := corrV_modEq_three C a r (m + 2) har hC
  have hadd := hmid1.add hmid2
  have hcentral_mod : corrV C a (m + 1) + corrV C a (m + 2) ≡ 0 [MOD 3] := by
    apply hadd.trans
    have ea : r * (m + 1) = r * m + r := by ring
    have eb : r * (m + 2) = r * m + 2 * r := by ring
    rw [ea, eb]
    show ((2 + (r * m + r)) + (2 + (r * m + 2 * r))) % 3 = 0 % 3
    omega
  have hdvd : 3 ∣ corrV C a (m + 1) + corrV C a (m + 2) :=
    Nat.dvd_iff_mod_eq_zero.mpr hcentral_mod
  exact ⟨hend, (Ti_mem_369_iff _).mpr hdvd⟩

/-- **Proposition 7(a)**: `V_n ≡ V_{n−1} + T_i(a_n) [MOD 9]` for `n ≥ 1`
    (additive form of the paper's `V_n − V_{n−1} ≡ T_i(a_n) (mod 9)`). -/
theorem corrV_sub_modEq (C : ℕ) (a : ℕ → ℕ) (n : ℕ) (hn : 1 ≤ n) :
    corrV C a n ≡ corrV C a (n - 1) + Ti (a n) [MOD 9] := by
  have hVn : corrV C a n ≡ corrS C a n [MOD 9] := Ti_modEq _
  have hVm : corrV C a (n - 1) ≡ corrS C a (n - 1) [MOD 9] := Ti_modEq _
  have hS : corrS C a n = corrS C a (n - 1) + Ti (a n) := by
    conv_lhs => rw [← Nat.sub_add_cancel hn]
    rw [corrS_succ, Nat.sub_add_cancel hn]
  calc corrV C a n ≡ corrS C a n [MOD 9] := hVn
    _ ≡ corrS C a (n - 1) + Ti (a n) [MOD 9] := by rw [hS]
    _ ≡ corrV C a (n - 1) + Ti (a n) [MOD 9] :=
        (hVm.symm).add (Nat.ModEq.refl _)

/-- Helper: on `{1,…,9}`, the residue `v % 9` determines `v`. -/
theorem eq_of_modEq_Icc {v w : ℕ} (hv1 : 1 ≤ v) (hv9 : v ≤ 9)
    (hw1 : 1 ≤ w) (hw9 : w ≤ 9) (h : v % 9 = w % 9) : v = w := by omega

/-- `T_i x = T_i y` whenever `x ≡ y [MOD 9]` (both values land in `{1,…,9}`,
    where `v ↦ v % 9` is injective). -/
theorem Ti_eq_of_modEq {x y : ℕ} (h : x ≡ y [MOD 9]) : Ti x = Ti y := by
  have hb1 := Ti_mem_Icc x
  have hb2 := Ti_mem_Icc y
  have hmod : Ti x % 9 = Ti y % 9 := (Ti_modEq x).trans (h.trans (Ti_modEq y).symm)
  exact eq_of_modEq_Icc (Finset.mem_Icc.mp hb1).1 (Finset.mem_Icc.mp hb1).2
    (Finset.mem_Icc.mp hb2).1 (Finset.mem_Icc.mp hb2).2 hmod

/-- Increment `S_{n+k} − S_n = Σ_{i=1}^{k} T_i(a_{n+i})`, as a recursion. -/
def corrIncr (a : ℕ → ℕ) (n : ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => corrIncr a n k + Ti (a (n + k + 1))

/-- Same increment but with `a` in place of `T_i ∘ a` (used mod 9, since
    `T_i(x) ≡ x [MOD 9]`). -/
def corrIncrA (a : ℕ → ℕ) (n : ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => corrIncrA a n k + a (n + k + 1)

theorem corrIncr_modEq (a : ℕ → ℕ) (n k : ℕ) :
    corrIncr a n k ≡ corrIncrA a n k [MOD 9] := by
  induction k with
  | zero => rfl
  | succ k ih =>
    show corrIncr a n k + Ti (a (n + k + 1)) ≡
         corrIncrA a n k + a (n + k + 1) [MOD 9]
    exact ih.add (Ti_modEq _)

theorem corrS_add (C : ℕ) (a : ℕ → ℕ) (n k : ℕ) :
    corrS C a (n + k) = corrS C a n + corrIncr a n k := by
  induction k with
  | zero => simp [corrIncr]
  | succ k ih =>
    have e : n + (k + 1) = (n + k) + 1 := by omega
    rw [e, corrS_succ, ih]
    show corrS C a n + corrIncr a n k + Ti (a (n + k + 1)) =
         corrS C a n + (corrIncr a n k + Ti (a (n + k + 1)))
    omega

/-- **Proposition 7(b)**, complete class `a_i = a_1 + 3(i−1)`:
    `S_{n+9} ≡ S_n [MOD 9]`. The increment is
    `Σ_{i=1}^{9} a_{n+i} = 9·a₁ + 3·(9n + 36) ≡ 0 [MOD 9]`
    (the paper's argument: the three digital roots in one period are
    `{b, b+3, b+6}`, three periods advance `S` by `9b ≡ 0`). -/
theorem corrIncrA_period9 (a1 n : ℕ) :
    corrIncrA (aComplete a1) n 9 ≡ 0 [MOD 9] := by
  show corrIncrA (aComplete a1) n 9 % 9 = 0 % 9
  simp only [corrIncrA, aComplete]
  omega

theorem corrS_period9 (C : ℕ) (a1 n : ℕ) :
    corrS C (aComplete a1) (n + 9) ≡ corrS C (aComplete a1) n [MOD 9] := by
  rw [corrS_add]
  have hi : corrIncr (aComplete a1) n 9 ≡ 0 [MOD 9] := by
    exact (corrIncr_modEq _ _ _).trans (corrIncrA_period9 a1 n)
  have h := (Nat.ModEq.refl (corrS C (aComplete a1) n)).add hi
  rwa [Nat.add_zero] at h

/-- **Proposition 7(b)**: on a complete class the correlation sequence has
    period 9, `V_{n+9} = V_n` for all `n` (the paper's `n ≥ 1` domain is
    contained; the statement here holds already from `n = 0`). -/
theorem corrV_period9 (C : ℕ) (a1 : ℕ) :
    Function.Periodic (corrV C (aComplete a1)) 9 := by
  intro n
  exact Ti_eq_of_modEq (corrS_period9 C a1 n)

end CristoniCorrelationNodes

#print axioms CristoniCorrelationNodes.Ti_modEq
#print axioms CristoniCorrelationNodes.Ti_mem_369_iff
#print axioms CristoniCorrelationNodes.corrV_node_r1
#print axioms CristoniCorrelationNodes.corrV_node_r2
#print axioms CristoniCorrelationNodes.corrV_block_central
#print axioms CristoniCorrelationNodes.corrV_three_sum_mem_369
#print axioms CristoniCorrelationNodes.corrV_sub_modEq
#print axioms CristoniCorrelationNodes.corrV_period9
