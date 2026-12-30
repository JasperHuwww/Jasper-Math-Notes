import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite costs in the original measure for ordered projections. -/
namespace P1085Review
open Finset

/-- Two anchored exclusions can use the same fixed copy. The index i
can also hold both anchors in the disjoint case. No independence of
events within the allowed choices is assumed. -/
theorem two_site_charge {ι α β : Type*}
    (s : Finset ι) (D : ι → Finset α) (E : ι → Finset β)
    (u : ι → ℝ) (z : ι → α → β → ℝ) (A : ℝ)
    (hu : ∀ i ∈ s, 0 ≤ u i)
    (hd : ∀ i ∈ s, ((D i).card : ℝ) ≤ A)
    (he : ∀ i ∈ s, ((E i).card : ℝ) ≤ A)
    (hz : ∀ i ∈ s, ∀ j ∈ D i, ∀ l ∈ E i, z i j l ≤ u i) :
    (∑ i ∈ s, ∑ j ∈ D i, ∑ l ∈ E i, z i j l) ≤ A^2 * ∑ i ∈ s, u i := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  have h : (0 : ℝ) ≤ (D i).card := Nat.cast_nonneg _
  have g : (0 : ℝ) ≤ (E i).card := Nat.cast_nonneg _
  have hprod := mul_le_mul (hd i hi) (he i hi) g (h.trans (hd i hi))
  calc
    _ ≤ ∑ _j ∈ D i, ∑ _l ∈ E i, u i :=
      sum_le_sum fun j hj => sum_le_sum (hz i hi j hj)
    _ = ((D i).card : ℝ) * ((E i).card : ℝ) * u i := by
      rw [sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul, mul_assoc]
    _ ≤ _ := by
      rw [sq]
      exact mul_le_mul_of_nonneg_right hprod (hu i hi)

/-- A projective family of points with at least s lines through
each of them has at most twice as many incidences as lines once
the square of the threshold exceeds twice the line count. -/
theorem large_site_cost (T m N s : ℝ)
    (hm : 0 ≤ m) (hN : 0 ≤ N) (hs : 0 ≤ s)
    (hw : 2*m ≤ s^2) (hl : s*N ≤ T)
    (hcs : T^2 ≤ m*(T+N^2)) : T ≤ 2*m := by
  have sqL := mul_self_le_mul_self (mul_nonneg hs hN) hl
  have sqM := mul_le_mul_of_nonneg_right hw (sq_nonneg N)
  by_contra ht
  have h : 0 < T - 2*m := sub_pos.mpr (lt_of_not_ge ht)
  have hT : 0 < T := by linarith only [hm, h]
  linarith only [sqL,sqM,hcs,mul_pos hT h]

/-- Passing from the expected ordered matrix size to the number
of physical choices for two unequal padding sizes. -/
theorem unpad_site_cost (P T U M d e : ℝ)
    (hT : 0 < T) (hU : 0 < U)
    (hb : P / (T*U) ≤ M * (d/T + e/U)) :
    P ≤ M * (U*d + T*e) := by
  have h := (div_le_iff₀ (mul_pos hT hU)).mp hb
  calc
    _ ≤ _ := h
    _ = _ := by
      rw [mul_assoc, add_mul, ← mul_assoc, div_mul_cancel₀ _ hT.ne',
          mul_comm T U, ← mul_assoc, div_mul_cancel₀ _ hU.ne']
      ring

#print axioms two_site_charge
#print axioms large_site_cost
#print axioms unpad_site_cost
end P1085Review
