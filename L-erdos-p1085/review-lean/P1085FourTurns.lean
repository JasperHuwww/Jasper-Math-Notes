import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local statements from the independent collaborator's four-turn argument. -/
namespace P1085Review
open Finset

/-- Two local exclusions at adjacent vertices. Remaining tests and
the opposite multiplicity are included in c. -/
theorem failed_turn_charge {ι κ : Type*} (B : Finset ι) (D : Finset κ)
    (u : ι → ℝ) (v : κ → ℝ) (c : ι → κ → ℝ)
    (A F R : ℝ) (hr : 0 ≤ R)
    (hu : ∀ b ∈ B, 0 ≤ u b) (hv : ∀ q ∈ D, 0 ≤ v q)
    (ha : (∑ b ∈ B, u b) ≤ A) (hf : (∑ q ∈ D, v q) ≤ F)
    (hc : ∀ b ∈ B, ∀ q ∈ D, c b q ≤ R) :
    (∑ b ∈ B, ∑ q ∈ D, u b * v q * c b q) ≤ A * F * R := by
  calc
    _ ≤ ∑ b ∈ B, ∑ q ∈ D, u b * v q * R := by
      exact sum_le_sum fun b hb => sum_le_sum fun q hq =>
        mul_le_mul_of_nonneg_left (hc b hb q hq) (mul_nonneg (hu b hb) (hv q hq))
    _ = (∑ b ∈ B, u b) * (∑ q ∈ D, v q) * R := by
      simp_rw [sum_mul, mul_sum, sum_mul]
    _ ≤ _ := mul_le_mul_of_nonneg_right
      (mul_le_mul ha hf (sum_nonneg hv) ((sum_nonneg hu).trans ha)) hr

theorem good_both_reserve (I β e m p : ℝ)
    (hb : β ≤ 61/100 * I) (he : 995/1000 * I ≤ e)
    (hm : 4*m ≤ 2*I - β) (hp : p ≤ 2/100 * I) :
    7/400 * I ≤ e - β - m - p := by
  linarith

/-- Local weighted Markov bound on discarded directed ends. -/
theorem failed_end_prune {ι : Type*} (S : Finset ι) (m bad : ι → ℝ)
    (T budget : ℝ) (hm : ∀ i ∈ S, 0 ≤ m i) (hb : ∀ i ∈ S, 0 ≤ bad i)
    (h : (∑ i ∈ S, m i * bad i) ≤ budget) :
    (∑ i ∈ S, if T < bad i then m i else 0) * T ≤ budget := by
  rw [sum_mul]
  refine le_trans (sum_le_sum ?_) h
  intro i hi
  split
  · exact mul_le_mul_of_nonneg_left (le_of_lt ‹T < bad i›) (hm i hi)
  · rw [zero_mul]
    exact mul_nonneg (hm i hi) (hb i hi)

#print axioms failed_end_prune
#print axioms failed_turn_charge
#print axioms good_both_reserve
end P1085Review
