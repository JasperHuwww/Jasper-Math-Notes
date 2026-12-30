import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite checks for the three-edge charge and box selection. -/
namespace P1085Review
open Finset

/-- After dropping the missing edge, the sums on its endpoints
factor. Use the caps on the two internal vertices of the path. -/
theorem three_edge_charge {ι : Type*} (s : Finset ι)
    (m : ι → ι → ℝ) (g : ι → ℝ) (w : ℝ)
    (hm : ∀ i ∈ s, ∀ j ∈ s, 0 ≤ m i j)
    (hg : ∀ i ∈ s, 0 ≤ g i)
    (hg1 : ∀ i ∈ s, g i ≤ 1)
    (hc : ∀ i ∈ s, g i * (∑ j ∈ s, m i j) ≤ w) :
    (∑ b ∈ s, ∑ q ∈ s, g b * g q *
        (∑ p ∈ s, g p * m b p) * m b q * (∑ a ∈ s, g a * m q a))
        ≤ w^2 * (∑ b ∈ s, ∑ q ∈ s, m b q) := by
  have cap (i : ι) (hi : i ∈ s) :
      g i * (∑ j ∈ s, g j * m i j) ≤ w := by
    refine le_trans (mul_le_mul_of_nonneg_left (sum_le_sum ?_) (hg i hi)) (hc i hi)
    intro j hj
    exact mul_le_of_le_one_left (hm i hi j hj) (hg1 j hj)
  have nn (i : ι) (hi : i ∈ s) :
      0 ≤ g i * (∑ j ∈ s, g j * m i j) :=
    mul_nonneg (hg i hi)
      (sum_nonneg fun j hj => mul_nonneg (hg j hj) (hm i hi j hj))
  rw [mul_sum]
  refine sum_le_sum fun b hb => ?_
  rw [mul_sum]
  refine sum_le_sum fun q hq => ?_
  have h := mul_le_mul_of_nonneg_right
    (mul_le_mul (cap b hb) (cap q hq) (nn q hq) ((nn b hb).trans (cap b hb)))
    (hm b hb q hq)
  linarith only [h]

/-- A direction with strictly positive derivative on the box cannot
contain two different pieces meeting one prescribed level. -/
theorem pencil_interval_unique {ι : Type*} (lo hi : ι → ℝ)
    (apart : ∀ i j, i ≠ j → hi i < lo j ∨ hi j < lo i)
    (f : ℝ → ℝ) (mono : StrictMono f)
    (i j : ι) (x y : ℝ)
    (il : lo i ≤ x) (iu : x ≤ hi i) (jl : lo j ≤ y) (ju : y ≤ hi j)
    (he : f x = f y) : i = j := by
  have hx := mono.injective he
  subst y
  by_contra h
  rcases apart i j h with h₁ | h₂
  · exact (not_lt_of_ge (jl.trans iu)) h₁
  · exact (not_lt_of_ge (il.trans ju)) h₂

/-- Each impossible root pays at least half the cost in root
directions after averaging out the other variables. -/
theorem charged_root_sum {ι : Type*} (s : Finset ι)
    (w A B : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hf : ∀ i ∈ s, 1 ≤ A i + B i)
    (hb : ∀ i ∈ s, B i ≤ 1/2) :
    (∑ i ∈ s, w i) ≤ 2 * ∑ i ∈ s, w i * A i := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  have ha : 1 ≤ 2*A i := by linarith only [hf i hi, hb i hi]
  linarith only [mul_le_mul_of_nonneg_left ha (hw i hi)]

#print axioms three_edge_charge
#print axioms pencil_interval_unique
#print axioms charged_root_sum
end P1085Review
