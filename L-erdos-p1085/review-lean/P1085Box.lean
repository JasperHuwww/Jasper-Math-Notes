import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic

/-! A local kernel check of the weighted box inequality in P1 §2.
The type ι indexes a chosen set of primes. Each coordinate has a possibly different
finite alphabet. The fiber-capacity assumption concerns simultaneous class data. -/

namespace P1085Review
open Finset
variable {X ι : Type*} [Fintype X] [Fintype ι] [DecidableEq ι]
  {C : ι → Type*} [∀ i, Fintype (C i)] [∀ i, DecidableEq (C i)]

theorem weighted_box (c : X → ∀ i, C i) (w : ∀ i, C i → ℝ)
    (hw : ∀ i a, 0 ≤ w i a)
    (hnorm : ∀ i, ∑ a, w i a = 1)
    (M : ℝ) (hcap : ∀ a, ((univ.filter fun x => c x = a).card : ℝ) ≤ M) :
    ∑ x, ∏ i, w i (c x i) ≤ M := by
  calc
    _ = ∑ a, ∑ _x ∈ univ.filter (fun x => c x = a), ∏ i, w i (a i) :=
      (Finset.sum_fiberwise' univ c (fun a => ∏ i, w i (a i))).symm
    _ ≤ ∑ a : ∀ i, C i, M * ∏ i, w i (a i) := by
      refine Finset.sum_le_sum fun a _ => ?_
      rw [Finset.sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (hcap a) (Finset.prod_nonneg fun i _ => hw i _)
    _ = M := by rw [← Finset.mul_sum, ← Fintype.prod_sum w]; simp [hnorm]


/-- The box inequality for the empirical class marginals (equation (2)). -/
theorem marginal_box [Nonempty X] (c : X → ∀ i, C i)
    (M : ℝ) (hcap : ∀ a, ((univ.filter fun x => c x = a).card : ℝ) ≤ M) :
    ∑ x, ∏ i, ((univ.filter fun y => c y i = c x i).card : ℝ) /
      (Fintype.card X : ℝ) ≤ M := by
  let w : ∀ i, C i → ℝ := fun i a =>
    ((univ.filter fun y => c y i = a).card : ℝ) / (Fintype.card X : ℝ)
  have hc : (0 : ℝ) < (Fintype.card X : ℝ) := Nat.cast_pos.mpr Fintype.card_pos
  refine weighted_box c w (fun _ _ => div_nonneg (Nat.cast_nonneg _) hc.le) ?_ M hcap
  intro i
  have hf := Finset.sum_fiberwise univ (fun x : X => c x i) (fun _ => (1 : ℝ))
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one, card_univ] at hf
  simp only [w, div_eq_mul_inv, ← Finset.sum_mul, hf, mul_inv_cancel₀ hc.ne']

#print axioms weighted_box
#print axioms marginal_box
end P1085Review
