import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite parts of sumset-defects.md and prime-support-arcs.md.
In the first lemma A is the weighted pair-sum function. A finite integer
configuration and a prescribed shift can be embedded in a sufficiently
large finite box modulo a common period.
-/
namespace P1109.SumsetDefects

open Finset

theorem translated_collision {G : Type*} [Fintype G] [AddCommGroup G]
    (A : G → ℝ) (z : G) :
    ∑ x, A x * A (x + z) ≤ ∑ x, A x ^ 2 := by
  have ht : ∑ x, A (x + z) ^ 2 = ∑ x, A x ^ 2 := by
    exact Equiv.sum_comp (Equiv.addRight z) (fun x => A x ^ 2)
  have he : ∑ x, 2 * (A x * A (x+z)) ≤ ∑ x, (A x ^ 2 + A (x+z) ^ 2) := by
    apply sum_le_sum
    intro x _
    nlinarith [sq_nonneg (A x - A (x+z))]
  rw [← mul_sum, sum_add_distrib, ht] at he
  linarith

theorem opposite_errors (a b c d e f g h z : ℤ)
    (hs : (a+e)+(b+f)=(c+g)+(d+h)) (hz : a+b-c-d=z) :
    e+f-g-h = -z := by linarith

/-- Log gcd budget and the three-prime size bound, in units of log N. -/
theorem sum_gap (t y c d x z err : ℝ)
    (hcd : 2*t+2*y-err ≤ c+d)
    (hx : x ≤ 8/11*(1-c)+err) (hz : z ≤ 8/11*(1-d)+err)
    (hsize : 8/11*(1-2*t)-err ≤ x+z) :
    16/11*(y-1/2) ≤ 41/11*err := by
  linarith

theorem wrap_mass (a b c d : ℝ) (h : 4-4/16 ≤ a+b+c+d) :
    2 < 3/4*(a^2+b^2+c^2+d^2) := by
  have h1 : (4-4/16:ℝ)^2 ≤ (a+b+c+d)^2 := by nlinarith
  nlinarith [sq_nonneg (a-b), sq_nonneg (a-c), sq_nonneg (a-d),
    sq_nonneg (b-c), sq_nonneg (b-d), sq_nonneg (c-d)]

theorem radius_step (r : ℝ) : 3*(r/3+2-3)^2 = (r-3)^2/3 := by ring

#print axioms translated_collision
#print axioms opposite_errors
#print axioms sum_gap
#print axioms wrap_mass
#print axioms radius_step

end P1109.SumsetDefects
