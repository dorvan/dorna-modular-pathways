import Std
namespace DornaPath
def canon (n : Int) : Nat := n.natAbs % 9
def sigma (r : Nat) : Nat := if r = 0 then 9 else r
def display (n : Int) : Nat := sigma (canon n)

theorem inverse (n : Int) : display n % 9 = canon n := by
  unfold display sigma canon
  split <;> omega

theorem same_class (x y : Int) :
    display x = display y ↔ canon x = canon y := by
  constructor
  · intro h
    rw [← inverse x, ← inverse y, h]
  · intro h
    exact congrArg sigma h

-- +8 avoids truncated subtraction over Nat.
theorem closed (n : Int) : display n = (canon n + 8) % 9 + 1 := by
  unfold display sigma canon
  split <;> omega

example : display (-1) = 1 ∧ display 0 = 9 ∧ canon 0 = 0 := by decide
#print axioms inverse
#print axioms same_class
#print axioms closed
end DornaPath
