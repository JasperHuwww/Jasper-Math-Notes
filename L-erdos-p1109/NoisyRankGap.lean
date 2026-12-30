import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
Selected finite steps from critical-residue-code, sharp-freiman-information,
and explicit-rank-gap. The entropy, lattice and limit estimates are inputs.
Decimal constants are exact rationals in ℝ.
-/

namespace P1109.NoisyRankGap

open Finset

/-- Absorb the second-largest error term once its coefficient is small.
Here j is the four-slot conditional entropy. -/
theorem rare_prediction (h j u d penalty c β : ℝ)
    (hh : 0 ≤ h) (hb : β ≤ 1) (hp : 0 ≤ penalty)
    (hd : d = (3-β)*h + penalty - j) (hj : j ≤ c*u + h) :
    h ≤ d + c*u := by
  linarith [mul_nonneg (sub_nonneg.mpr hb) hh]

/-- At each noise scale one controls the same total correlation.
Summation over scales leaves only the first and last information costs. -/
theorem telescope (J e : ℕ → ℝ) (C : ℝ) (k : ℕ)
    (hs : ∀ i < k, C ≤ 3*(J (i+1)-J i)+e i) :
    (k:ℝ)*C ≤ 3*(J k-J 0)+∑ i ∈ range k, e i := by
  induction k with
  | zero => simp
  | succ k ih =>
    have prev := ih (fun i hi => hs i (Nat.lt_succ_of_lt hi))
    rw [sum_range_succ, Nat.cast_succ]
    linarith [hs k (Nat.lt_succ_self k)]

/-- The factor 3/32 in the entropy dissipation inequality. -/
theorem fisher (Y U Q d : ℝ)
    (he : d = (Y-3*U)/2)
    (hf : 4/3*Y-4*U ≥ Q/4) : d ≥ 3/32*Q := by
  linarith

/-- Conditional observation comparison with a one-slot event. -/
theorem observation (F J β I₄ I₁ α Hjoint Hsum loss bit : ℝ)
    (ha : 4*α=3-β) (hp : 0 ≤ α)
    (hJ : I₄ ≤ 3*J+bit) (hi : 4*J ≤ I₁)
    (hid : Hjoint-α*Hsum = F-I₄+α*I₁)
    (he : Hjoint-α*Hsum ≤ F-loss/4) :
    loss ≤ 4*(β*J+bit) := by
  have haJ := congrArg (fun z : ℝ => z*J) ha
  linarith [mul_le_mul_of_nonneg_left hi hp]

/-- Rational lower margin for the sum of the twenty secants,
using the two elementary transcendental bounds in the note. -/
theorem secant_margin (a logNoise : ℝ) (ha : 0.13 ≤ a)
    (hl : logNoise ≤ 14) :
    59*a*210/9980000000 + 40*a*logNoise/15000000000
      + 11*2/1000000000 + 8/10000000000 < 8/11*a*2/1000000 := by
  have ha' : 0 ≤ a := by linarith
  linarith [mul_le_mul_of_nonneg_left hl ha']

/-- A fixed cost per step does not depend on the chosen history. -/
theorem select_layer {ι : Type*} (s : Finset ι) (gain price : ι → ℝ)
    (h : ∑ i ∈ s, price i < ∑ i ∈ s, gain i) :
    ∃ i ∈ s, price i < gain i := by
  by_contra hn
  apply (not_le_of_gt h)
  apply sum_le_sum
  intro i hi
  exact le_of_not_gt (fun he => hn ⟨i, hi, he⟩)

/-- The three reindexings use one base, two bases, or paired values. -/
theorem crt_loss :
    (8/11:ℝ)*(1-0.19) < 0.59 ∧
    (8/11:ℝ)*(1-2*0.095) < 0.59 ∧
    2*0.152+(8/11:ℝ)*(1-4*0.152) < 0.59 := by norm_num

/-- Both localized tests clear their probability and multiplicity thresholds. -/
theorem prediction_tests :
    (0.96:ℝ)^2 + 0.000033 < (1-0.015)*0.936 ∧
    (1-0.936:ℝ)*1.53 > 0.095 ∧
    (0.90:ℝ)^2 + 2*0.001^2*32.02/0.89 < (1-0.015)*0.824 ∧
    (1-0.824:ℝ)*0.89 > 0.152 := by norm_num

/-- Cancellation of the cost of the basis lifts in the log volume bound. -/
theorem power_bound (r k ratio error : ℝ)
    (h : (2*k-1/2)*r ≤ k*ratio+2*k*r-2*r+error) :
    r ≤ 2/3*(k*ratio+error) := by linarith

/-- Final rank conflict allowing a slack of 0.1 in the upper bound. -/
theorem rank_conflict (U large small pairs band I R : ℝ)
    (hU : 0 < U) (hb : 25.8*U ≤ band)
    (hl : (1.45^2-1)*large ≤ (32.02-25.7)*U)
    (hs : small ≤ 1.53*U) (hp : pairs ≤ 0.89*U)
    (hi : band-large-small-2*pairs ≤ I)
    (hr : I ≤ 1.018*R) (hu : R ≤ 16.1*U) : False := by
  linarith

#print axioms rare_prediction
#print axioms telescope
#print axioms fisher
#print axioms observation
#print axioms secant_margin
#print axioms select_layer
#print axioms crt_loss
#print axioms prediction_tests
#print axioms power_bound
#print axioms rank_conflict

end P1109.NoisyRankGap
