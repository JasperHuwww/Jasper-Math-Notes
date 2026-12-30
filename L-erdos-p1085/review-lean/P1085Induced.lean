import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite checks for the induced extension argument. -/
namespace P1085Review
open Finset

/-- Two consecutive choices of total clipped mass at most W each.
The last support test may depend on both actual choices. -/
theorem conditional_support_cost {ι κ : Type*}
    (s : Finset ι) (t : ι → Finset κ)
    (x : ι → ℝ) (y z : ι → κ → ℝ) {W L : ℝ}
    (hW : 0 ≤ W) (hL : 0 ≤ L)
    (hx : ∀ i ∈ s, 0 ≤ x i) (hs : ∑ i ∈ s, x i ≤ W)
    (hy : ∀ i ∈ s, ∀ b ∈ t i, 0 ≤ y i b)
    (ht : ∀ i ∈ s, ∑ b ∈ t i, y i b ≤ W)
    (hz : ∀ i ∈ s, ∀ b ∈ t i, z i b ≤ L) :
    (∑ i ∈ s, x i * ∑ b ∈ t i, y i b * z i b) ≤ L * W^2 := by
  calc
    _ ≤ ∑ i ∈ s, x i * (W * L) := by
      refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hx i hi)
      refine le_trans ?_ (mul_le_mul_of_nonneg_right (ht i hi) hL)
      rw [sum_mul]
      exact sum_le_sum fun b hb => mul_le_mul_of_nonneg_left (hz i hi b hb) (hy i hi b hb)
    _ = (∑ i ∈ s, x i) * (W * L) := (sum_mul _ _ _).symm
    _ ≤ W * (W * L) := mul_le_mul_of_nonneg_right hs (mul_nonneg hW hL)
    _ = _ := by ring

/-- Frozen diagonal masses W may include arbitrary discarded paths.
A is the resulting weighted pair mass, with a global error allowance. -/
theorem frozen_diagonal_recovery {ι : Type*} (s : Finset ι)
    (Z W : ι → ℝ) {M U A : ℝ} (hM : 0 < M) (hU : 0 ≤ U)
    (hw : ∀ i ∈ s, 0 < W i)
    (htot : ∑ i ∈ s, W i ≤ 2*M)
    (hz : M/100 ≤ ∑ i ∈ s, Z i)
    (hbad : U * (∑ i ∈ s, (Z i)^2 / W i) - A ≤ M*U/100000) :
    M*U/25000 ≤ A := by
  have hn (i) (hi : i ∈ s) : 0 ≤ (Z i)^2 / W i :=
    div_nonneg (sq_nonneg _) (hw i hi).le
  have hcs : (∑ i ∈ s, Z i)^2 ≤
      (∑ i ∈ s, W i) * ∑ i ∈ s, (Z i)^2 / W i := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul s (fun i hi => (hw i hi).le) hn ?_
    intro i hi
    rw [mul_div_cancel₀ _ (hw i hi).ne']
  have hb := mul_le_mul_of_nonneg_right htot (sum_nonneg hn)
  have hc : M / 20000 ≤ ∑ i ∈ s, (Z i)^2 / W i := by
    apply le_of_mul_le_mul_left _ hM
    have hsq := pow_le_pow_left₀ (show 0 ≤ M/100 by linarith) hz 2
    linarith only [hsq,hcs,hb]
  linarith only [mul_le_mul_of_nonneg_left hc hU,hbad]

#print axioms conditional_support_cost
#print axioms frozen_diagonal_recovery
end P1085Review
