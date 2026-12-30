import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite bounds for weighted fans. The geometric inputs are separate. -/
namespace P1085Review
open Finset

/-- On each fixed diagonal i the surviving events j have
four-factor mass F, original mass Q, and unused-path charge E.
The user of the lemma bounds the total E using the frozen W. -/
theorem frozen_weight_charge {ι κ : Type*}
    (s : Finset ι) (t : ι → Finset κ)
    (Q F E : ι → κ → ℝ) (b : ι → ℝ)
    (hF : ∀ i ∈ s, ∀ j ∈ t i, 0 ≤ F i j)
    (hE : ∀ i ∈ s, ∀ j ∈ t i, 0 ≤ E i j)
    (he : ∀ i ∈ s, ∀ j ∈ t i, (Q i j)^2 ≤ F i j * E i j)
    (hcap : ∀ i ∈ s, ∑ j ∈ t i, E i j ≤ b i) :
    (∑ i ∈ s, ∑ j ∈ t i, Q i j)^2 ≤
        (∑ i ∈ s, ∑ j ∈ t i, F i j) * (∑ i ∈ s, b i) := by
  refine sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (fun i hi => sum_nonneg (hF i hi))
    (fun i hi => (sum_nonneg (hE i hi)).trans (hcap i hi)) ?_
  intro i hi
  exact le_trans
    (sum_sq_le_sum_mul_sum_of_sq_le_mul (t i) (hF i hi) (hE i hi) (he i hi))
    (mul_le_mul_of_nonneg_left (hcap i hi) (sum_nonneg (hF i hi)))

/-- The diagonal identity is independent of the subfamily selected. -/
theorem frozen_weight_identity (a b p q U W : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) :
    (U * p * q / W)^2 =
       (a*b*p*q) * (U^2*p*q / (a*b*W^2)) := by
  have aux : a*b*p*q*(U^2*p*q) = a*b*((U*p*q)^2) := by ring
  rw [div_pow, ← mul_div_assoc, aux, mul_div_mul_left _ _ (mul_ne_zero ha hb)]

/-- When choosing a new column the forbidden neighbors of a
light chosen column have bounded mass. This is the heavy-column
estimate used to prepare the greedy independent set. -/
theorem fan_heavy_columns {ι : Type*} (s : Finset ι)
    (w D : ι → ℝ) (t J : ℝ) (ht : 0 < t)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hdeg : ∀ i ∈ s, t ≤ 16*J*D i)
    (hQ : 128*J*(∑ i ∈ s, w i * D i) ≤ t^2) :
    8 * (∑ i ∈ s, w i) ≤ t := by
  have h : (∑ i ∈ s, w i)*t ≤ 16*J*(∑ i ∈ s, w i * D i) := by
    rw [sum_mul,mul_sum]
    refine sum_le_sum fun i hi => ?_
    linarith only [mul_le_mul_of_nonneg_left (hdeg i hi) (hw i hi)]
  apply le_of_mul_le_mul_right _ ht
  linarith only [h,hQ]

/-- At fixed c the truncated overlap leaves at most a linear sum.
This version does not divide by the dyadic parameter. -/
theorem fan_small_overlap {ι : Type*} (s : Finset ι)
    (z : ι → ℝ) (K cap : ℝ)
    (hz : ∀ i ∈ s, 0 ≤ z i)
    (hc : ∀ i ∈ s, K * z i ≤ cap) :
    K * ∑ i ∈ s, (z i)^2 ≤ cap * ∑ i ∈ s, z i := by
  rw [mul_sum,mul_sum]
  refine sum_le_sum fun i hi => ?_
  linarith only [mul_le_mul_of_nonneg_right (hc i hi) (hz i hi)]

#print axioms frozen_weight_charge
#print axioms frozen_weight_identity
#print axioms fan_heavy_columns
#print axioms fan_small_overlap
end P1085Review
