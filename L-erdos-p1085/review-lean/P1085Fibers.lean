import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite inequalities used in the plane-class proof. The first
pays for all planes by ordered pairs of different lines. The second
bounds the matching labels among the two connector lists. -/
namespace P1085Review
open Finset

theorem fiber_remove_max {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (j : ι) (hj : j ∈ s) (hn : ∀ i ∈ s, 0 ≤ w i)
    (hm : ∀ i ∈ s, w i ≤ w j) :
    ((∑ i ∈ s, w i) - w j)^2 ≤
    ∑ i ∈ s, w i * ((∑ k ∈ s, w k) - w i) := by
  have h : w j ≤ ∑ i ∈ s, w i := single_le_sum hn hj
  calc
    _ ≤ (∑ i ∈ s, w i) * ((∑ k ∈ s, w k) - w j) := by
      rw [sq]
      exact mul_le_mul_of_nonneg_right (sub_le_self _ (hn j hj)) (sub_nonneg.mpr h)
    _ = ∑ i ∈ s, w i * ((∑ k ∈ s, w k) - w j) := sum_mul ..
    _ ≤ _ := sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (sub_le_sub_left (hm i hi) _) (hn i hi)

theorem fiber_matching_cost {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (t : ℝ) (ht : 0 ≤ t) (ha : ∀ i ∈ s, 0 ≤ a i) (hb : ∀ i ∈ s, 0 ≤ b i) :
    2 * ∑ i ∈ s, a i * b i ≤ (∑ i ∈ s, a i) * (∑ i ∈ s, b i) + t^2 +
      2 * ∑ i ∈ s, ((if t ≤ a i then a i ^ 2 else 0) +
        (if t ≤ b i then b i ^ 2 else 0)) := by
  let c (i : ι) := (if t ≤ a i then a i ^ 2 else 0) +
                    (if t ≤ b i then b i ^ 2 else 0)
  have aux {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
      x * y ≤ t * min x y +
        ((if t ≤ x then x^2 else 0) + (if t ≤ y then y^2 else 0)) := by
    rcases le_total x y with h | h
    · rw [min_eq_left h]
      have hxy' := mul_le_mul_of_nonneg_right h hy
      have htx := mul_nonneg ht hx
      by_cases hty : t ≤ y
      · rw [ite_eq_left hty]
        split <;> nlinarith
      · rw [ite_eq_right hty]
        have := mul_le_mul_of_nonneg_right (le_of_not_ge hty) hx
        split <;> nlinarith
    · rw [min_eq_right h]
      have hxy := mul_le_mul_of_nonneg_right h hx
      have hty := mul_nonneg ht hy
      by_cases htx : t ≤ x
      · rw [ite_eq_left htx]
        split <;> nlinarith
      · rw [ite_eq_right htx]
        have := mul_le_mul_of_nonneg_right (le_of_not_ge htx) hy
        split <;> nlinarith
  let u := ∑ i ∈ s, min (a i) (b i)
  have hsum : ∑ i ∈ s, a i * b i ≤ t * u + ∑ i ∈ s, c i := by
    unfold u
    rw [mul_sum, ← sum_add_distrib]
    exact sum_le_sum fun i hi => aux (ha i hi) (hb i hi)
  have ua : u ≤ ∑ i ∈ s, a i := sum_le_sum fun _ _ => min_le_left _ _
  have ub : u ≤ ∑ i ∈ s, b i := sum_le_sum fun _ _ => min_le_right _ _
  have hu : 0 ≤ u := sum_nonneg fun i hi => le_min (ha i hi) (hb i hi)
  have hs := mul_le_mul ua ub hu (sum_nonneg ha)
  change 2 * ∑ i ∈ s, a i * b i ≤ _ + 2 * ∑ i ∈ s, c i
  nlinarith [sq_nonneg (u - t)]

#print axioms fiber_remove_max
#print axioms fiber_matching_cost
end P1085Review
