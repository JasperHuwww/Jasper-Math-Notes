import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite checks for the connector codegree estimate. -/
namespace P1085Review
open Finset

/-- g gives the degrees on the right. The sum g(g-1) is the
total ordered common-neighbor count on distinct left pairs. -/
theorem connector_codegree {ι : Type*} (s : Finset ι) (g : ι → ℝ)
    {t : ℝ} (ht : 0 ≤ t)
    (hc : (s.card : ℝ) * (∑ i ∈ s, g i * (g i - 1)) ≤ t^2) :
    (∑ i ∈ s, g i) ≤ s.card + t := by
  have hcs : (∑ i ∈ s, g i)^2 ≤ (∑ _i ∈ s, (1 : ℝ)) * ∑ i ∈ s, (g i)^2 := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul s (fun _ _ => zero_le_one)
      (fun i _ => sq_nonneg (g i)) ?_
    intro i hi
    rw [one_mul]
  have hid : (∑ i ∈ s, g i * (g i - 1)) = (∑ i ∈ s, (g i)^2) - ∑ i ∈ s, g i := by
    rw [← sum_sub_distrib]
    exact sum_congr rfl fun _ _ => by ring
  rw [hid] at hc
  simp only [sum_const, nsmul_eq_mul, mul_one] at hcs
  by_contra! h
  have hcard : (0 : ℝ) ≤ s.card := Nat.cast_nonneg _
  have aux := mul_pos (sub_pos.mpr h) (show 0 < (∑ i ∈ s, g i) + t by linarith)
  linarith only [aux,hcs,hc,mul_nonneg hcard ht]

/-- Retaining the intermediate weight controls either orientation
of the root term, with x and y standing for square roots. -/
theorem connector_cap {x y g w : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hg : g ≤ 1) (hw : 0 ≤ w) (hc : g*x^2 ≤ w^2) :
    g*(x^2*y + y^2*x) ≤ w^2*y + w*y^2 := by
  have hxg : g*x ≤ w := by
    rcases le_total x w with h|h
    · exact (mul_le_of_le_one_left hx hg).trans h
    · by_contra! hu
      have hp := mul_pos (sub_pos.mpr hu) (show 0 < x by
        by_contra! hz
        have h0 := le_antisymm hz hx
        rw [h0,mul_zero] at hu
        exact hu.not_ge hw)
      linarith only [hp,hc,mul_le_mul_of_nonneg_left h hw]
  linarith only [mul_le_mul_of_nonneg_right hc hy,
    mul_le_mul_of_nonneg_right hxg (sq_nonneg y)]

/-- The diagonal may include an entire group of copies with the
same second endpoint. B is the projected edge count. -/
theorem connector_group_root {B e R t : ℝ} (he : 0 ≤ e)
    (hR : 0 ≤ R) (ht : 0 ≤ t) (h : B^2 ≤ e * R * B + t^2) :
    B ≤ e*R+t := by
  by_contra! hfail
  have hr := mul_nonneg he hR
  have aux := mul_pos (sub_pos.mpr hfail) (show 0 < B + t by linarith)
  linarith only [aux,h,mul_nonneg hr ht]

#print axioms connector_group_root
#print axioms connector_codegree
#print axioms connector_cap
end P1085Review
