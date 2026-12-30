import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite estimates of the four-weight proof. The first is used
once on the mark counts and again on the support of the mixed
square. The second covers rectangular exclusion matrices. -/

namespace P1085Review
open Finset

theorem reciprocal_square {ι : Type*} (s : Finset ι) (V g : ι → ℝ)
    (hg : ∀ i ∈ s, 0 < g i) :
    (∑ i ∈ s, V i)^2 ≤ (∑ i ∈ s, (g i)⁻¹) * ∑ i ∈ s, g i * V i ^ 2 := by
  apply sum_sq_le_sum_mul_sum_of_sq_le_mul
  · exact fun i hi => (inv_pos.mpr (hg i hi)).le
  · exact fun i hi => mul_nonneg (hg i hi).le (sq_nonneg _)
  · intro i hi
    rw [← mul_assoc, inv_mul_cancel₀ (hg i hi).ne', one_mul]

theorem rectangular_relation {ι κ : Type*}
    (s : Finset ι) (t : Finset κ)
    (a : ι → ℝ) (b : κ → ℝ) (M : ι → κ → ℝ)
    {r c : ℝ} (hn : ∀ i ∈ s, ∀ j ∈ t, 0 ≤ M i j)
    (hr : ∀ i ∈ s, ∑ j ∈ t, M i j ≤ r)
    (hc : ∀ j ∈ t, ∑ i ∈ s, M i j ≤ c) :
    (∑ i ∈ s, ∑ j ∈ t, M i j * a i * b j)^2 ≤
    (r * ∑ i ∈ s, a i ^ 2) * (c * ∑ j ∈ t, b j ^ 2) := by
  let f (i : ι) := ∑ j ∈ t, M i j * a i ^ 2
  let g (i : ι) := ∑ j ∈ t, M i j * b j ^ 2
  have hf : ∀ i ∈ s, 0 ≤ f i := fun i hi =>
    sum_nonneg fun j hj => mul_nonneg (hn i hi j hj) (sq_nonneg _)
  have hg : ∀ i ∈ s, 0 ≤ g i := fun i hi =>
    sum_nonneg fun j hj => mul_nonneg (hn i hi j hj) (sq_nonneg _)
  have h1 : ∑ i ∈ s, f i ≤ r * ∑ i ∈ s, a i ^ 2 := by
    rw [mul_sum]
    refine sum_le_sum fun i hi => ?_
    unfold f
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (hr i hi) (sq_nonneg _)
  have h2 : ∑ i ∈ s, g i ≤ c * ∑ j ∈ t, b j ^ 2 := by
    unfold g
    rw [sum_comm, mul_sum]
    refine sum_le_sum fun j hj => ?_
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (hc j hj) (sq_nonneg _)
  refine le_trans (sum_sq_le_sum_mul_sum_of_sq_le_mul s hf hg ?_)
    (mul_le_mul h1 h2 (sum_nonneg hg) ((sum_nonneg hf).trans h1))
  intro i hi
  unfold f g
  apply sum_sq_le_sum_mul_sum_of_sq_le_mul
  · exact fun j hj => mul_nonneg (hn i hi j hj) (sq_nonneg _)
  · exact fun j hj => mul_nonneg (hn i hi j hj) (sq_nonneg _)
  · intro j hj
    exact le_of_eq (by ring)

theorem cyclic_endpoint_charge {x y u v : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hx1 : x ≤ 1) (hy1 : y ≤ 1) :
    2 * (x * y * (u * v)) ≤ x * u^2 + y * v^2 := by
  have h1 := mul_nonneg (mul_nonneg hx hy) (sq_nonneg (u - v))
  have h2 := mul_nonneg (mul_nonneg hx (sub_nonneg.mpr hy1)) (sq_nonneg u)
  have h3 := mul_nonneg (mul_nonneg hy (sub_nonneg.mpr hx1)) (sq_nonneg v)
  linarith only [h1,h2,h3]

#print axioms reciprocal_square
#print axioms rectangular_relation
#print axioms cyclic_endpoint_charge
end P1085Review
