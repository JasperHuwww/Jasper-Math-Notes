import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
Numerical inequalities in §§3–4 of polynomial-sharp-cost.md.
These lemmas do not formalize Galois groups or limiting prime averages.
-/
namespace P1109.PolynomialSharpCost

noncomputable def remainder (w z : ℝ) : ℝ :=
  25 * (w / (2-w)) - 19*w*z + w + z

theorem remainder_identity (w z : ℝ) (hw : w ≤ 1) :
    remainder w z =
      (1-z) * (25*(w/(2-w))+w) + z * (2*(3*w-1)^2/(2-w)) := by
  have ht : 2-w ≠ 0 := by linarith
  unfold remainder
  field_simp
  ring

theorem two_bounds (w z : ℝ) (hw : 0 ≤ w) (hwz : w ≤ z) (hz : z ≤ 1) :
    13*w*z*(1-w)*(1-z) ≤ remainder w z ∧
    z*(3*w-1)^2 ≤ remainder w z := by
  have hw1 := hwz.trans hz
  have hz0 := hw.trans hwz
  have ht : 0 < 2-w := by linarith
  have he : w/2 ≤ w/(2-w) := by
    apply (le_div_iff₀ ht).2
    nlinarith
  have hg : (3*w-1)^2 ≤ 2*(3*w-1)^2/(2-w) := by
    apply (le_div_iff₀ ht).2
    nlinarith only [mul_nonneg hw (sq_nonneg (3*w-1))]
  have hl : 13*w*z*(1-w) ≤ 25*(w/(2-w))+w := by
    have hc : w*z ≤ w := by nlinarith
    have hd := mul_le_mul_of_nonneg_right hc (sub_nonneg.mpr hw1)
    nlinarith
  rw [remainder_identity w z hw1]
  constructor
  · have hh := mul_le_mul_of_nonneg_left hl (sub_nonneg.mpr hz)
    have hq := mul_nonneg hz0 ((sq_nonneg (3*w-1)).trans hg)
    linarith only [hh,hq]
  · have hh := mul_le_mul_of_nonneg_left hg hz0
    have hq : 0 ≤ (1-z)*(25*(w/(2-w))+w) :=
      mul_nonneg (sub_nonneg.mpr hz) (by linarith)
    linarith only [hh,hq]

theorem half_case (mu avgR payoff g D : ℝ)
    (hmu : 1/2 ≤ mu)
    (hR : 0 ≤ avgR)
    (hbase : 19*mu^2 - 2*mu + avgR ≤ 25*payoff)
    (horbits : 1-g ≤ 6*(mu-1/2))
    (hmismatch : 13*D^2/16 ≤ avgR)
    (hheavy : (7/10)*g < g^2-D →
      (7/10)*(3*(7/10)-1)^2/4 ≤ avgR) :
    19/125 ≤ payoff := by
  have hlin : 15/4 + 17*(mu-1/2) ≤ 19*mu^2-2*mu := by
    nlinarith only [sq_nonneg (mu-1/2)]
  by_cases ha : 1/2 + 1/300 ≤ mu
  · linarith
  by_cases hb : 1/20 ≤ avgR
  · linarith
  have hg : 98/100 ≤ g := by linarith
  have hd : D < 1/4 := by
    by_contra! h
    nlinarith
  have hg' : (7/10)*g < g^2-D := by nlinarith
  linarith [hheavy hg']

theorem small_rectangle (s u v : ℝ) (hs : 2/3 ≤ s) (hs' : s < 1)
    (hu : 0 ≤ u) (huv : u ≤ v) (hv : v ≤ 1) :
    1 + 2/3*u*v ≤ 1/(1-s*u) := by
  have hsu : 0 ≤ s*u := mul_nonneg (by linarith) hu
  have hp : 0 < 1-s*u := by nlinarith
  have hu' : 2/3*u*v ≤ s*u := by nlinarith
  have hc : 0 ≤ 2/3*u*v := mul_nonneg (by linarith) (hu.trans huv)
  apply (le_div_iff₀ hp).2
  nlinarith only [hu',mul_nonneg hc hsu]

#print axioms remainder_identity
#print axioms two_bounds
#print axioms half_case
#print axioms small_rectangle
end P1109.PolynomialSharpCost
