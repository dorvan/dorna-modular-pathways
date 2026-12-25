import Std
-- Ivan Dorna (Ivan Primo Dorna). Arithmetic extract for note 06.
namespace PathFibonacci
def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n+2 => fib n + fib (n+1)


def fibM9 : Nat → Nat × Nat → Nat × Nat
  | 0, p => p
  | n+1, (a, b) => fibM9 n (b, (a + b) % 9)


def fibMod9 (n : Nat) : Nat := (fibM9 n (0, 1)).1
theorem fibM9_add : ∀ n m s, fibM9 (n + m) s = fibM9 m (fibM9 n s) := by
  intro n
  induction n with
  | zero =>
    intro m s
    simp only [Nat.zero_add, fibM9]
  | succ n ih =>
    intro m s
    obtain ⟨a, b⟩ := s
    have h : n + 1 + m = n + m + 1 := by omega
    rw [h]
    show fibM9 (Nat.succ (n + m)) (a, b) = fibM9 m (fibM9 (Nat.succ n) (a, b))
    show fibM9 (n + m) (b, (a + b) % 9) = fibM9 m (fibM9 n (b, (a + b) % 9))
    exact ih m (b, (a + b) % 9)


theorem fibM9_bounds : ∀ n a b, a < 9 → b < 9 →
    (fibM9 n (a, b)).1 < 9 ∧ (fibM9 n (a, b)).2 < 9 := by
  intro n
  induction n with
  | zero =>
    intro a b ha hb
    exact ⟨ha, hb⟩
  | succ n ih =>
    intro a b ha hb
    show (fibM9 n (b, (a + b) % 9)).1 < 9 ∧ (fibM9 n (b, (a + b) % 9)).2 < 9
    apply ih
    · exact hb
    · exact Nat.mod_lt _ (by decide)


theorem fibM9_24_id : ∀ a b, a < 9 → b < 9 → fibM9 24 (a, b) = (a, b) := by
  have h : (List.range 9).all (fun a =>
      (List.range 9).all (fun b => fibM9 24 (a, b) == (a, b))) = true := by
    decide
  intro a b ha hb
  have ha' : a ∈ List.range 9 := List.mem_range.mpr ha
  have hb' : b ∈ List.range 9 := List.mem_range.mpr hb
  have hall := List.all_eq_true.mp h a ha'
  have hbb := List.all_eq_true.mp hall b hb'
  have : fibM9 24 (a, b) = (a, b) := by
    have := hbb
    simp only [beq_iff_eq] at this
    exact this
  exact this


theorem pisano24_all : ∀ n, fibMod9 (n + 24) = fibMod9 n := by
  intro n
  show (fibM9 (n + 24) (0, 1)).1 = (fibM9 n (0, 1)).1
  rw [fibM9_add]
  obtain ⟨h1, h2⟩ := fibM9_bounds n 0 1 (by decide) (by decide)
  have hb1 : (fibM9 n (0, 1)).1 < 9 := h1
  have hb2 : (fibM9 n (0, 1)).2 < 9 := h2
  have hid := fibM9_24_id _ _ hb1 hb2
  rw [hid]


theorem fibM9_spec : ∀ n, fibM9 n (0, 1) = (fib n % 9, fib (n + 1) % 9) := by
  intro n
  induction n with
  | zero => decide
  | succ n ih =>
    have h1 : fibM9 (n + 1) (0, 1) = fibM9 1 (fibM9 n (0, 1)) :=
      fibM9_add n 1 (0, 1)
    rw [h1, ih]
    show (fib (n + 1) % 9, (fib n % 9 + fib (n + 1) % 9) % 9) =
         (fib (n + 1) % 9, fib (n + 1 + 1) % 9)
    congr 1
    have hrec : fib (n + 1 + 1) = fib n + fib (n + 1) := by
      simp [fib]
    rw [hrec, Nat.add_mod (fib n) (fib (n + 1)) 9]


theorem fibMod9_eq : ∀ n, fibMod9 n = fib n % 9 := by
  intro n
  cases n with
  | zero => decide
  | succ n =>
    show (fibM9 (n + 1) (0, 1)).1 = fib (n + 1) % 9
    rw [fibM9_spec]
#print axioms fibM9_add
#print axioms fibM9_bounds
#print axioms fibM9_24_id
#print axioms pisano24_all
#print axioms fibM9_spec
#print axioms fibMod9_eq
end PathFibonacci
