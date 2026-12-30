import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite weighted estimates used in the visit argument.
The geometric crossing estimate, the existence of the partition
and the asymptotic incidence estimates are external inputs. -/
namespace P1085Review
open Finset

/-- After taking out the linear term in the local multigraph
crossing bound, put u = const * M * (s / r)^2. -/
theorem local_visit_bound {e u v : ℝ} (he : 0 ≤ e)
    (hu : 0 ≤ u) (hv : 0 ≤ v)
    (bound : e ≤ v ∨ e^3 ≤ u * e^2) : e ≤ v + u := by
  rcases bound with h | h
  · exact h.trans (le_add_of_nonneg_right hu)
  by_cases h0 : e = 0
  · simpa only [h0] using add_nonneg hv hu
  have hp : 0 < e^2 := pow_pos (lt_of_le_of_ne he (Ne.symm h0)) _
  have h1 : e * e^2 ≤ u * e^2 := by
    calc
      _ = e^3 := by ring
      _ ≤ _ := h
  exact (le_of_mul_le_mul_right h1 hp).trans (le_add_of_nonneg_left hv)

/-- A sparse population can be paid by the lost mass. -/
theorem heavy_survives_or_paid {total live threshold : ℝ}
    (hn : 0 ≤ threshold) (ht : threshold ≤ total) :
    total ≤ 2 * (total - live) +
      2 * (if threshold / 2 ≤ live then live else 0) := by
  split <;> linarith

/-- Sum all surviving second paths at one fixed first path.
The input bound is domination by the original denominator. -/
theorem fixed_path_cancel {ι : Type*} (s : Finset ι) (wt : ι → ℝ)
    {A W : ℝ} (ha : 0 ≤ A) (hw : 0 < W)
    (h : ∑ q ∈ s, wt q ≤ W) :
    ∑ q ∈ s, (A / W) * wt q ≤ A := by
  rw [← mul_sum]
  calc
    _ ≤ A / W * W := mul_le_mul_of_nonneg_left h (div_nonneg ha hw.le)
    _ = _ := div_mul_cancel₀ _ hw.ne'

/-- The budget for ordered pairs of supports counts every occurrence
in a common part, including parts far from the indicated crossing. -/
theorem common_part_budget {C P : Type*} [Fintype C] [Fintype P]
    (h : P → C → ℝ) :
    (∑ a, ∑ b, ∑ i, h i a * h i b) = ∑ i, (∑ a, h i a)^2 := by
  calc
    _ = ∑ a, ∑ i, ∑ b, h i a * h i b :=
      sum_congr rfl fun _ _ => sum_comm
    _ = ∑ i, ∑ a, ∑ b, h i a * h i b := sum_comm
    _ = _ := by
      apply sum_congr rfl
      intro i _
      simp only [sq, sum_mul, mul_sum]
      exact sum_comm

#print axioms common_part_budget
#print axioms local_visit_bound
#print axioms heavy_survives_or_paid
#print axioms fixed_path_cancel
end P1085Review
