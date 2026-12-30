import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The finite averaging step after parity on K₃,₃.
Each index is a star, with repeated rows included as a bad pair.
The topological parity input is external. -/
namespace P1085Review
open Finset

theorem three_star_averaging {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (B : ι → ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hpos : 0 < ∑ i ∈ s, w i)
    (h : ∀ i ∈ s, ∀ j ∈ s, ∀ k ∈ s, 1 ≤ B i j + B i k + B j k) :
    (∑ i ∈ s, w i)^2 ≤ 3 * ∑ i ∈ s, ∑ j ∈ s, w i * w j * B i j := by
  let T := ∑ i ∈ s, w i
  let c (i : ι) := ∑ j ∈ s, w j * B i j
  have two (i : ι) (hi : i ∈ s) (j : ι) (hj : j ∈ s) :
      T ≤ B i j * T + c i + c j := by
    unfold c T
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    refine sum_le_sum fun k hk => ?_
    have aux := mul_le_mul_of_nonneg_left (h i hi j hj k hk) (hw k hk)
    linarith only [aux]
  let P := ∑ i ∈ s, w i * c i
  have one (i : ι) (hi : i ∈ s) : T*T ≤ c i*T + T*c i + P := by
    change (∑ j ∈ s, w j)*T ≤ (∑ j ∈ s, w j * B i j)*T +
      (∑ j ∈ s, w j)*c i + (∑ j ∈ s, w j*c j)
    rw [sum_mul, sum_mul, sum_mul, ← sum_add_distrib, ← sum_add_distrib]
    refine sum_le_sum fun j hj => ?_
    have aux := mul_le_mul_of_nonneg_left (two i hi j hj) (hw j hj)
    linarith only [aux]
  have three : T*(T*T) ≤ P*T + P*T + T*P := by
    change (∑ i ∈ s, w i)*(T*T) ≤ (∑ i ∈ s, w i*c i)*T +
      (∑ i ∈ s, w i*c i)*T + (∑ i ∈ s, w i)*P
    rw [sum_mul s w (T*T), sum_mul s (fun i => w i*c i) T,
      sum_mul s w P, ← sum_add_distrib, ← sum_add_distrib]
    refine sum_le_sum fun i hi => ?_
    have aux := mul_le_mul_of_nonneg_left (one i hi) (hw i hi)
    linarith only [aux]
  have concl : T^2 ≤ 3*P := by
    apply le_of_mul_le_mul_left _ (show 0 < T from hpos)
    linarith only [three]
  have expand : P = ∑ i ∈ s, ∑ j ∈ s, w i * w j * B i j := by
    unfold P c
    simp_rw [mul_sum, ← mul_assoc]
  rw [expand] at concl
  exact concl

#print axioms three_star_averaging
end P1085Review
