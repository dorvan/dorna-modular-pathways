import Std
namespace PathChecks

def dr (n : Int) : Nat := if n.natAbs % 9 = 0 then 9 else n.natAbs % 9

theorem range_dr (n : Int) : 1 ≤ dr n ∧ dr n ≤ 9 := by
  unfold dr
  split <;> omega

theorem canonical (n : Int) : dr n % 9 = n.natAbs % 9 := by
  unfold dr
  split <;> omega

example : dr 0 = 9 ∧ dr (-1) = 1 ∧ (-1 : Int) % 9 = 8 := by decide
example : (3 + 4 + 8 : Nat) > 9 ∧ dr (3 + 4 + 8) = 6 := by decide

theorem node_one (k : Nat) : (17 + k) % 3 = 0 ↔ k % 3 = 1 := by omega
theorem node_two (k : Nat) : (17 + 2*k) % 3 = 0 ↔ k % 3 = 2 := by omega
theorem lift_three (k l : Nat) :
    (6*k) % 9 = (6*l) % 9 ↔ k % 3 = l % 3 := by omega

def fibPair : Nat → Nat × Nat
  | 0 => (0, 1)
  | n+1 => let p := fibPair n
           (p.2, (p.1+p.2)%9)

set_option maxRecDepth 4096 in
example : fibPair 24 = (0,1) ∧
    ((List.range 23).map (fun i => fibPair (i+1))).contains (0,1) = false := by
  decide
end PathChecks
