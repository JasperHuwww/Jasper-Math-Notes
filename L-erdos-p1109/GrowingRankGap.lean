import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
Scalar checks for power-freiman-information, local-rank-amplification
and growing-rank-gap. These are not proofs of the analytic inputs.
-/
namespace P1109.GrowingRankGap
open Finset

/-- Decomposition of the divergence after changing the reference channel.
K is the output divergence and m1,m2,m3 are marginal divergences. -/
theorem reference_channel (D L L' TC K m1 m2 m3 : ℝ)
    (dpi : TC ≤ D+L'-L)
    (ident : TC-L'=K-(m1+m2+m3))
    (p1 : m1 ≤ K) (p2 : m2 ≤ K) (p3 : m3 ≤ K) :
    L-2*K ≤ D := by linarith

/-- A common scalar eigenline of the two commuting covariances. -/
theorem channel_variance (r v r' B2 noise : ℝ)
    (hr : 0 < r) (hp : r = (1-v)*r'+v)
    (hb : B2*r^2=(1-v)*r'^2) (hn : noise*r=v*r') :
    B2*r + noise = r' := by
  apply mul_right_cancel₀ (ne_of_gt hr)
  calc
    _ = (1-v)*r'^2 + v*r' := by linear_combination hb + hn
    _ = r'*r := by rw [hp]; ring

/-- The linear gain from the estimator uses a fixed number of scales. -/
theorem absorb (C c e J TC err : ℝ)
    (he : 0 ≤ e) (hC : C ≤ c/2)
    (hj : J ≤ C*e + err)
    (ht : TC ≤ J+err) (hl : c*e-err ≤ TC) :
    c*e ≤ 6*err := by
  linarith [mul_le_mul_of_nonneg_right hC he]

/-- At the log determinant minimizer the sum of the leverage scores
is the rank. Equal diagonal entries force the local count to grow. -/
theorem balanced_count {ι : Type*} (s : Finset ι) (q : ι → ℝ)
    (α size : ℝ) (equal : ∀ i ∈ s, q i = α)
    (h : size/2 ≤ ∑ i ∈ s, q i) :
    size ≤ 2*α*s.card := by
  have he : ∑ i ∈ s, q i = s.card * α := by
    calc
      _ = ∑ _i ∈ s, α := sum_congr rfl equal
      _ = _ := by simp
  linarith

/-- Pigeonholing many small blocks costs only the sum of the local ranks. -/
theorem dimension_cost (base cols free n : ℝ)
    (h : base ≤ 0.001*n) (hc : cols ≤ 0.101*n)
    (hf : free ≤ 0.6*cols) (hn : 0 < n) :
    base+free < 0.062*n := by linarith

/-- All four appended bits can pay for their passing fibres at once. -/
theorem four_bits (p₁ p₂ p₃ p₄ p D β J logTwo : ℝ)
    (hp1 : p ≤ p₁) (hp2 : p ≤ p₂) (hp3 : p ≤ p₃) (hp4 : p ≤ p₄)
    (hd : 0 ≤ D)
    (h : ((p₁+p₂+p₃+p₄)*D)/4 ≤ β*J+4*logTwo) :
    p*D ≤ β*J+4*logTwo := by
  have hs : 4*p ≤ p₁+p₂+p₃+p₄ := by linarith
  linarith [mul_le_mul_of_nonneg_right hs hd]

/-- The slopes in the upper and lower bounds for the common vertex fibre. -/
theorem margin :
    (0.72:ℝ) < 8/11 ∧
    (0.72:ℝ)-0.062*2.03/0.999 > 0.59 ∧
    (8/11:ℝ)*(1-2*0.098) < 0.59 ∧
    (1-0.01:ℝ)*0.1 > 0.098 ∧
    (1.5:ℝ)*0.99^2 > 3/4+1/2 ∧
    (3/4:ℝ)^2 > 1/2 := by norm_num

/-- Quadratic lower bound on the four lower endpoints at a wrap. -/
theorem wrap (x y z w : ℝ) (h : 4*0.99 ≤ x+y+z+w) :
    4*0.99^2 ≤ x^2+y^2+z^2+w^2 := by
  nlinarith [sq_nonneg (x-0.99), sq_nonneg (y-0.99),
    sq_nonneg (z-0.99), sq_nonneg (w-0.99)]

/-- The extension needs only two distinct vertices after reoptimization. -/
theorem singleton_test (x : ℝ) (hx : 0 < x) :
    0 < x-2*(x/100)*2.03/0.999 ∧ (1:ℝ) < 2*0.99*0.52 := by
  constructor
  · have h : (0.999:ℝ) > 0 := by norm_num
    apply sub_pos.mpr
    apply (div_lt_iff₀ h).mpr
    linarith
  · norm_num

#print axioms singleton_test
#print axioms reference_channel
#print axioms channel_variance
#print axioms absorb
#print axioms balanced_count
#print axioms dimension_cost
#print axioms four_bits
#print axioms margin
#print axioms wrap

end P1109.GrowingRankGap
