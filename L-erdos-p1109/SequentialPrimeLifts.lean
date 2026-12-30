import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
Selected finite steps of proximal-small-ball.md and sequential-prime-lifts.md.
The entropy comparisons, spectral and geometric estimates are hypotheses.
-/
namespace P1109.SequentialPrimeLifts
open Finset

/-- Absorb the bin entropy and bound the pair information at a good level. -/
theorem bin_budget (α β H D Dsum pair err slack : ℝ)
    (ha : 2/3 ≤ α) (hab : 4*α=3-β)
    (hmin : 3*D-slack ≤ H+Dsum)
    (hd : α*(D+Dsum+H) ≤ D+2/3*H-pair/3+err) :
    2/3*Dsum+pair/3 ≤ β*D+err+(α-2/3)*slack := by
  have hb := mul_le_mul_of_nonneg_left hmin (sub_nonneg.mpr ha)
  linear_combination hd + hb + (-D)*hab

/-- The two inequalities for the single-label tilt. -/
theorem label_iteration (α D D' L L' H H' : ℝ)
    (hα : 5/8 ≤ α) (hd : 0 ≤ D') (hd0 : 0 ≤ D)
    (h1 : α*(D+3*D') ≤ D) (h2 : α*(L+3*L') ≤ D+H+2*H')
    (h3 : H+D=L) (h4 : H'+D'=L') :
    5*D' ≤ D ∧ (3*α-2)*L' ≤ (1-α)*L := by
  constructor
  · linarith [mul_le_mul_of_nonneg_right hα
      (show 0 ≤ D+3*D' by linarith)]
  · linarith

/-- A symmetric survival event changes the reference marginal one step late. -/
theorem proximal_step (F G J u β δ E D S : ℝ)
    (he : 0 ≤ E) (hd : 0 ≤ δ) (hp : β+2*δ ≤ 3) (hs : S ≤ D)
    (hc : J=F-u+(3-β-δ)*E+δ*D) (hg : J-δ*E ≤ G) :
    F-u+δ*S ≤ G := by
  linarith [mul_le_mul_of_nonneg_right hp he, mul_le_mul_of_nonneg_left hs hd]

/-- At each step combine a possible last new representative with past losses.
This handles a final rank drop that cannot yet be charged to support savings. -/
theorem delayed_cost (F G d r u v ε c : ℝ)
    (he : 0 ≤ ε) (hc : ε ≤ c) (hr : 0 ≤ r)
    (h : u ≤ d+r) (hcost : F-v-ε*u+c*r ≤ G) :
    F-v-ε*d ≤ G := by
  linarith [mul_le_mul_of_nonneg_left h he, mul_le_mul_of_nonneg_right hc hr]

/-- The exact identity behind the previous lemma for an arbitrary finite run. -/
theorem telescoping (d i r : ℕ → ℝ) (t : ℕ) (h0 : d 0 = 1)
    (h : ∀ j, r j = d j + i j - d (j+1)) :
    (∑ j ∈ range t, i j) = d t - 1 + ∑ j ∈ range t, r j := by
  induction t with
  | zero => simp [h0]
  | succ t ih =>
    rw [sum_range_succ, sum_range_succ, ih, h t]
    ring

theorem last_step (d i r : ℕ → ℝ) (t : ℕ) (h0 : d 0 = 1)
    (h : ∀ j, r j = d j + i j - d (j+1)) (hi : i t ≤ 1) :
    (∑ j ∈ range (t+1), i j) ≤ d t + ∑ j ∈ range t, r j := by
  rw [sum_range_succ, telescoping d i r t h0 h]
  linarith

/-- A lost dimension may be old or the newly appended one. -/
theorem lost_rank (u v S r : ℝ) (hu : v ≤ u) (hr : 0 ≤ r)
    (h1 : u*r ≤ S) (h2 : v ≤ S) : (v/2)*(r+1) ≤ S := by
  linarith [mul_le_mul_of_nonneg_right hu hr]

/-- The final entropy bound applies to the penalized optimizing law. -/
theorem final_entropy (δ F J M H : ℝ) (hd : 0 < δ)
    (h1 : δ*M/2 ≤ F) (h2 : F/2 ≤ J) (h3 : J ≤ δ*H) :
    M/4 ≤ H := by
  apply le_of_mul_le_mul_left _ hd
  linarith

theorem block_margins :
    (3:ℝ)*0.99^2 > 5/2 ∧
    (22:ℝ)+2/0.13 < 55 ∧ (4:ℝ)/0.13 < 64 ∧
    (100:ℝ)*(0.99-0.02)-2 > 90 ∧
    (13:ℝ)+2*100+300 < 550 ∧
    (13:ℝ)/2+100 < (300-1)/2 ∧
    (2:ℝ)*300 > 213+300 ∧ (10:ℝ)-5 > 0 := by norm_num

/-- First coefficient from an exact linear energy-versus-size comparison. -/
theorem first_coefficient (a ζ : ℝ) :
    (8/11)*(a+ζ)/11 = 4*(2*a)/121+8*ζ/121 := by ring

#print axioms bin_budget
#print axioms label_iteration
#print axioms proximal_step
#print axioms delayed_cost
#print axioms telescoping
#print axioms last_step
#print axioms lost_rank
#print axioms final_entropy
#print axioms block_margins
#print axioms first_coefficient
end P1109.SequentialPrimeLifts
