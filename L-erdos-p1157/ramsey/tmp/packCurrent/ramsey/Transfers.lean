import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-! Local finite inequalities for the discharging argument.
These do not verify the component enumeration in rooted.cpp. -/

namespace RamseyTriples

/-- Each of eight possible overlap sizes pays the stated amount
from the average deficit of a component with at most one exterior block. -/
theorem oneExterior (t u a : ℕ) (ht : 1 ≤ t) (hx : t ≤ 8) (hu : 2 ≤ u)
    (hu' : u ≤ t+2) (ha : a ≤ t+u-1) (hc : 2*a ≤ u*(u-1)) :
    (if t = 1 then 5 else 6)*a + 5*t*a ≤ 15*t*(u-1) := by
  have h : u ≤ 10 := by omega
  interval_cases u <;> interval_cases t <;> norm_num at * <;> omega

/-- A donor having at most eleven angles and at least six blocks
has an integral deficit of at least four. -/
theorem smallDonor (u a L : ℕ) (hu : 6 ≤ u) (ha : a ≤ 11)
    (htri : L + u ≤ a+1) : 3*L + 4 ≤ 2*a := by
  omega

end RamseyTriples
#print axioms RamseyTriples.oneExterior
#print axioms RamseyTriples.smallDonor
