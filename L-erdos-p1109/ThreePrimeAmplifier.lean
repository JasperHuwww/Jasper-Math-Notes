import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

/-!
Finite weighted step of upper-eight-eleven.md, §§4–5.
A label here is a pair of full prime/numerator coordinates.
An edge has three disjoint such pairs. The completion bound is a hypothesis.
This file does not formalize Fourier analysis or the asymptotic conclusion.
-/
namespace P1109.ThreePrime
open Finset

theorem cubic_amgm (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    3 * (a*b*c) ≤ a^3 + b^3 + c^3 := by
  have h := mul_nonneg (add_nonneg (add_nonneg ha hb) hc)
    (add_nonneg (add_nonneg (sq_nonneg (a-b)) (sq_nonneg (b-c))) (sq_nonneg (c-a)))
  linarith only [h]

variable {ι κ : Type*} [Fintype κ] [DecidableEq κ]

theorem cubic_fibre_bound (E : Finset ι) (V : κ → ℝ) (hV : ∀ i, 0 ≤ V i)
    (D : ℕ) (g : ι → κ) (h : ∀ i, (E.filter fun e => g e = i).card ≤ D) :
    (∑ e ∈ E, (V (g e))^3) ≤ (D : ℝ) * ∑ i, (V i)^3 := by
  rw [← sum_fiberwise E g (fun e => (V (g e))^3), mul_sum]
  refine sum_le_sum ?_
  intro i hi
  calc
    _ = ∑ _e ∈ E.filter (fun e => g e = i), (V i)^3 := by
      refine sum_congr rfl ?_
      intro e he
      rw [(mem_filter.mp he).2]
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (h i)) (pow_nonneg (hV i) 3)

theorem weighted_triples (E : Finset ι) (V : κ → ℝ) (hV : ∀ i, 0 ≤ V i)
    (D : ℕ) (g₁ g₂ g₃ : ι → κ)
    (h₁ : ∀ i, (E.filter fun e => g₁ e = i).card ≤ D)
    (h₂ : ∀ i, (E.filter fun e => g₂ e = i).card ≤ D)
    (h₃ : ∀ i, (E.filter fun e => g₃ e = i).card ≤ D) :
    (∑ e ∈ E, V (g₁ e) * V (g₂ e) * V (g₃ e)) ≤
      (D : ℝ) * ∑ i, (V i)^3 := by
  have h := sum_le_sum (s := E) fun e _ =>
    cubic_amgm _ _ _ (hV (g₁ e)) (hV (g₂ e)) (hV (g₃ e))
  rw [← mul_sum, sum_add_distrib, sum_add_distrib] at h
  linarith only [h, cubic_fibre_bound E V hV D g₁ h₁,
    cubic_fibre_bound E V hV D g₂ h₂, cubic_fibre_bound E V hV D g₃ h₃]

#print axioms cubic_amgm
#print axioms cubic_fibre_bound
#print axioms weighted_triples
end P1109.ThreePrime

