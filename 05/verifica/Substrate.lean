import Std
-- Ivan Dorna (Ivan Primo Dorna). Positive-domain source: Cristoni and Cristoni, Zenodo 23421625, Lemma 3.
namespace SubstrateZ9

/-- Digital root in {1...,9} on Nat: `dr9n n = 9` if `n = 0`, else
    `1 + ((n-1) % 9)`. Cristoni's `T_i` on naturals; the modular spine
    of NumPath `dr9` (Int version wraps natAbs). -/
def dr9n (n : Nat) : Nat := if n = 0 then 9 else 1 + ((n - 1) % 9)

/-- MASTER CONGRUENCE: dr9n n ≡ n (mod 9), Cristoni Lemma 3(a)
    `T_i(n) ≡ n [MOD 9]`; the link both lineages compute through. -/
theorem dr9n_modEq9 (n : Nat) : dr9n n % 9 = n % 9 := by
  unfold dr9n
  by_cases h : n = 0
  · subst h; decide
  · simp only [h, ↓reduceIte]
    have hn : 1 ≤ n := Nat.one_le_iff_ne_zero.mpr h
    omega

/-- Range: dr9n lands in {1...,9}, the nine residue classes of Z/9
    with 0 represented as 9 (shared convention). -/
theorem dr9n_range (n : Nat) : 1 ≤ dr9n n ∧ dr9n n ≤ 9 := by
  unfold dr9n
  by_cases h : n = 0
  · subst h; decide
  · simp only [h, ↓reduceIte]
    have hn : 1 ≤ n := Nat.one_le_iff_ne_zero.mpr h
    have hlt : (n - 1) % 9 < 9 := Nat.mod_lt _ (by decide)
    omega

/-- Two values in {1...,9} with equal mod-9 residue are equal:
    9 is the unique representative of the 0-class in this range. -/
theorem eq_of_mem_range_modEq {x y : Nat} (hx1 : 1 ≤ x) (hx9 : x ≤ 9)
    (hy1 : 1 ≤ y) (hy9 : y ≤ 9) (h : x % 9 = y % 9) : x = y := by
  omega

/-- Idempotence: dr9n is a projection onto {1...,9}, iterative
    application stabilizes (both lineages apply it to chain values). -/
theorem dr9n_idem (n : Nat) : dr9n (dr9n n) = dr9n n := by
  obtain ⟨h1, h9⟩ := dr9n_range n
  have fix : ∀ m : Nat, 1 ≤ m → m ≤ 9 → dr9n m = m := by
    intro m hm1 hm9
    unfold dr9n
    have hne : m ≠ 0 := by omega
    simp only [hne, ↓reduceIte]
    have hmod : (m - 1) % 9 = m - 1 := by
      apply Nat.mod_eq_of_lt; omega
    omega
  exact fix _ h1 h9

/-- Mod-3 shadow: since 9 = 3·3, the mod-9 residue determines the
    mod-3 residue, the coarser partition both lineages exploit. -/
theorem dr9n_modEq3 (n : Nat) : dr9n n % 3 = n % 3 := by
  have h9 := dr9n_modEq9 n
  have key : ∀ a b : Nat, a % 9 = b % 9 → a % 3 = b % 3 := by
    intro a b hab
    have e1 : ∀ x : Nat, x % 9 % 3 = x % 3 := fun x => by omega
    have := congrArg (fun t => t % 3) h9
    have ea := e1 a; have eb := e1 b
    omega
  exact key _ _ h9

/-- Homomorphism on residues: dr9n(a+b) = dr9n(dr9n a + dr9n b), the digital root of a sum equals the digital root of the sum of
    digital roots; dr9n is a well-defined function on Z/9. -/
theorem dr9n_add (a b : Nat) : dr9n (a + b) = dr9n (dr9n a + dr9n b) := by
  obtain ⟨ha1, ha9⟩ := dr9n_range (a + b)
  obtain ⟨hb1, hb9⟩ := dr9n_range (dr9n a + dr9n b)
  apply eq_of_mem_range_modEq ha1 ha9 hb1 hb9
  have h1 := dr9n_modEq9 (a + b)
  have h2 := dr9n_modEq9 (dr9n a + dr9n b)
  have ha := dr9n_modEq9 a
  have hb := dr9n_modEq9 b
  omega

/-! ## Golden values (decide) -/

example : dr9n 0 = 9 := by decide
example : dr9n 1 = 1 := by decide
example : dr9n 8 = 8 := by decide
example : dr9n 9 = 9 := by decide
example : dr9n 10 = 1 := by decide
example : dr9n 11 = 2 := by decide
example : dr9n 18 = 9 := by decide
example : dr9n 19 = 1 := by decide
example : dr9n 99 = 9 := by decide
example : dr9n 100 = 1 := by decide
example : dr9n 108 = 9 := by decide
example : dr9n 12345 = 6 := by decide  -- cifra: 1+2+3+4+5=15 → 1+5=6

end SubstrateZ9
