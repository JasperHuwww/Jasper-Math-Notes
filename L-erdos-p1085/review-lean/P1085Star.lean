import Mathlib.LinearAlgebra.Multilinear.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Conditional sampling in the star selection note, §3.
The samples may come from different spaces with different finite alphabets.
The geometric assertion about linear forms on each space is a hypothesis. -/

namespace P1085Review
open Finset Function

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
    {A : ι → Type*} [∀ i, Fintype (A i)]

private theorem sum_resample (i : ι) (g : (∀ j, A j) → ℝ) :
    (∑ x : ∀ j, A j, ∑ a : A i, g (update x i a)) =
      (∑ x : ∀ j, A j, g x) * Fintype.card (A i) := by
  let swap : ((∀ j, A j) × A i) → ((∀ j, A j) × A i) :=
    fun p => (update p.1 i p.2, p.1 i)
  have inv : Involutive swap := by
    rintro ⟨x, a⟩
    simp [swap]
  have h := Equiv.sum_comp inv.toPerm (fun p => g p.1)
  change (∑ p : (∀ j, A j) × A i, g (update p.1 i p.2)) =
    (∑ p : (∀ j, A j) × A i, g p.1) at h
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at h
  simp only [sum_const, card_univ, nsmul_eq_mul, ← mul_sum] at h
  exact h.trans (mul_comm _ _)

variable {V : ι → Type*} [∀ i, AddCommGroup (V i)] [∀ i, Module ℝ (V i)]

/-- Every nonzero multilinear form vanishes on at most |ι| δ of the draws
if each nonzero linear form vanishes with probability at most δ. -/
theorem star_zero_bound [∀ i, Nonempty (A i)]
    (draw : ∀ i, A i → V i) (δ : ℝ) (hd : 0 ≤ δ)
    (spread : ∀ i (l : V i →ₗ[ℝ] ℝ), l ≠ 0 →
      (∑ a : A i, if l (draw i a) = 0 then (1 : ℝ) else 0) ≤ δ * Fintype.card (A i))
    (f : MultilinearMap (RingHom.id ℝ) V ℝ) (base : ∀ i, V i) (hb : f base ≠ 0) :
    (∑ x : ∀ j, A j, if f (fun i => draw i (x i)) = 0 then (1 : ℝ) else 0) ≤
      Fintype.card ι * δ * Fintype.card (∀ j, A j) := by
  classical
  let bad (y : ∀ i, V i) : ℝ := if f y = 0 then 1 else 0
  let mix (s : Finset ι) (x : ∀ j, A j) : ∀ i, V i :=
    fun j => if j ∈ s then draw j (x j) else base j
  have step (i : ι) (y : ∀ j, V j) :
      (∑ a : A i, bad (update y i (draw i a))) ≤
        (bad y + δ) * Fintype.card (A i) := by
    by_cases h : f y = 0
    · calc
        _ ≤ ∑ _a : A i, (1 : ℝ) := by
          refine sum_le_sum fun a _ => ?_
          simp only [bad]
          split <;> simp
        _ ≤ _ := by
          simp only [sum_const, card_univ, nsmul_eq_mul, mul_one, bad, h, ite_true]
          exact le_mul_of_one_le_left (by positivity) (by linarith)
    · have hlin : f.toLinearMap y i ≠ 0 := by
        intro he
        have he' := DFunLike.congr_fun he (y i)
        change f (update y i (y i)) = 0 at he'
        exact h (by simpa using he')
      have hcap := spread i (f.toLinearMap y i) hlin
      simp only [bad, h, ite_false, zero_add]
      exact hcap
  have bound (s : Finset ι) :
      (∑ x : ∀ j, A j, bad (mix s x)) ≤
        s.card * δ * Fintype.card (∀ j, A j) := by
    induction s using Finset.induction_on with
    | empty => simp [mix, bad, hb]
    | @insert i s hi ih =>
      have hm (x : ∀ j, A j) (a : A i) :
          mix (insert i s) (update x i a) = update (mix s x) i (draw i a) := by
        funext j
        by_cases hj : j = i
        · subst j
          simp [mix]
        · simp [mix, hj]
      apply le_of_mul_le_mul_right _ (show (0 : ℝ) < Fintype.card (A i) by positivity)
      rw [← sum_resample i (fun x => bad (mix (insert i s) x))]
      simp only [hm]
      refine le_trans (sum_le_sum (fun x _ => step i (mix s x))) ?_
      rw [← sum_mul, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul,
        card_insert_of_notMem hi, Nat.cast_add, Nat.cast_one]
      apply mul_le_mul_of_nonneg_right _ (by positivity)
      linarith
  simpa [mix, bad] using bound univ

#print axioms star_zero_bound
end P1085Review
