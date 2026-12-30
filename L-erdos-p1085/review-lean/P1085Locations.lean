import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite costs in location fans and ordered occurrences.
No geometric or extremal-matrix result is assumed here. -/
namespace P1085Review
open Finset

/-- Rich crossing locations counted at a fixed endpoint. -/
theorem joint_site_sum {ι : Type*} (s : Finset ι)
    (g d h : ι → ℝ) (W c : ℝ)
    (hn : ∀ i ∈ s, 0 ≤ d i)
    (hg : ∀ i ∈ s, 0 ≤ g i)
    (hu : ∀ i ∈ s, g i ≤ 1)
    (hw : ∀ i ∈ s, g i * d i ≤ W)
    (hc : 0 ≤ c)
    (hh : ∀ i ∈ s, h i ≤ d i + c * (d i)^2) :
    (∑ i ∈ s, g i * h i) ≤ (1+c*W) * ∑ i ∈ s, d i := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  have h₀ := mul_le_mul_of_nonneg_left (hh i hi) (hg i hi)
  have h₁ := mul_le_of_le_one_left (hn i hi) (hu i hi)
  have h₂ := mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_right (hw i hi) (hn i hi)) hc
  linarith only [h₀,h₁,h₂]

/-- At each oriented anchor the large-site cost uses the local
number of exclusions A i instead of the maximum across anchors. -/
theorem anchored_fiber_sum {ι κ : Type*}
    (s : Finset ι) (rows : ι → Finset κ)
    (A g : ι → ℝ) (f m v : ι → κ → ℝ) (W : ℝ)
    (hA : ∀ i ∈ s, 0 ≤ A i)
    (hg : ∀ i ∈ s, 0 ≤ g i)
    (hm : ∀ i ∈ s, ∀ j ∈ rows i, 0 ≤ m i j)
    (hv : ∀ i ∈ s, ∀ j ∈ rows i, f i j * v i j ≤ W)
    (hw : ∀ i ∈ s, g i * (∑ j ∈ rows i, m i j) ≤ W)
    (hw0 : 0 ≤ W) :
    (∑ i ∈ s, A i * g i * ∑ j ∈ rows i, f i j * m i j * v i j) ≤
      (∑ i ∈ s, A i) * W^2 := by
  rw [sum_mul]
  refine sum_le_sum fun i hi => ?_
  have h : (∑ j ∈ rows i, f i j * m i j * v i j) ≤
            (∑ j ∈ rows i, m i j) * W := by
    rw [sum_mul]
    refine sum_le_sum fun j hj => ?_
    linarith only [mul_le_mul_of_nonneg_left (hv i hi j hj) (hm i hi j hj)]
  have h₁ := mul_le_mul_of_nonneg_left h (mul_nonneg (hA i hi) (hg i hi))
  have h₂ := mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_right (hw i hi) hw0) (hA i hi)
  linarith only [h₁,h₂]

/-- The order of peeling does not enter the last absorption step.
Here e*K is the initial lower-bound scale and e*B bounds
the removed mass after local restriction. -/
theorem occurrence_error_absorb (e K B Y c τ : ℝ)
    (he : 0 < e) (hlo : c*e*K ≤ Y + e*B)
    (hsmall : 2*B ≤ c*K) (hhi : Y ≤ 2*e*τ) :
    c*K ≤ 4*τ := by
  apply le_of_mul_le_mul_left _ he
  linarith only [hlo,hhi,mul_le_mul_of_nonneg_left hsmall he.le]

#print axioms joint_site_sum
#print axioms anchored_fiber_sum
#print axioms occurrence_error_absorb
end P1085Review
