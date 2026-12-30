import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Scalar certificate for the trace inequality in punctured-energy §4.
The hypotheses describe the eigenvalues after normalizing the Gram matrix.
-/

namespace Ramsey.PuncturedEnergy
open Finset

theorem scalar (x t : ℝ) (hx : 0 ≤ x) (ht : 0 ≤ t) :
    3 * t^2 * x^2 ≤ x^4 + 2*t^3*x := by
  have hp := mul_nonneg (mul_nonneg hx
    (add_nonneg hx (mul_nonneg (by norm_num : (0 : ℝ) ≤ 2) ht))) (sq_nonneg (x-t))
  linarith only [hp]

theorem traceFourth {ι : Type} (s : Finset ι) (w : ι → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i) (mass : ∑ i ∈ s, w i ≤ 1) :
    (∑ i ∈ s, w i ^ 2)^3 ≤ ∑ i ∈ s, w i ^ 4 := by
  let t := ∑ i ∈ s, w i ^ 2
  have ht : 0 ≤ t := sum_nonneg (fun i _ => sq_nonneg (w i))
  have hs : ∑ i ∈ s, 3 * t^2 * w i^2 ≤
      ∑ i ∈ s, (w i^4 + 2*t^3*w i) :=
    sum_le_sum (fun i hi => scalar (w i) t (pos i hi) ht)
  rw [← mul_sum, sum_add_distrib, ← mul_sum] at hs
  have hmass := mul_le_mul_of_nonneg_left mass
    (mul_nonneg (by norm_num : (0 : ℝ) ≤ 2) (pow_nonneg ht 3))
  change 3 * t^2 * t ≤ _ at hs
  change t^3 ≤ _
  linarith only [hs, hmass]

#print axioms scalar
#print axioms traceFourth

end Ramsey.PuncturedEnergy
