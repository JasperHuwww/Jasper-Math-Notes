import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local scalar checks for triangle-cuts and triangle-moves.
Counting, graph choices, and partite removal are separate inputs. -/
namespace Ramsey.TriangleCuts

theorem relativeMass (γ t r p : ℝ) (ht : 0 ≤ t)
    (test : γ^2/4*t^2 ≤ t*r*p) :
    γ^2*t ≤ 4*r*p ∨ t = 0 := by
  by_cases h : t = 0
  · exact Or.inr h
  left
  by_contra! hbad
  nlinarith [mul_pos (show 0 < t by exact lt_of_le_of_ne ht (Ne.symm h))
                    (sub_pos.mpr hbad)]

theorem positiveOne (z : ℝ) (hz : -(2/25) ≤ z) :
    0 < (71/400+3*z/4+11*z^2/4)*(71/400-5*z/4+11*z^2/4) -
        6*(1/2+z)*(1/100-2*z^2) := by
  have q : 0 < 241/160000-119*z/800+5*z^2 := by
    nlinarith [sq_nonneg (8000*z-119)]
  have c := mul_nonneg (show 0 ≤ z+2/25 by linarith) (sq_nonneg z)
  nlinarith [sq_nonneg (z^2), sq_nonneg z]

theorem positiveTwo (z : ℝ) (hz : -(1/10) ≤ z) :
    0 < (3/8-z)*(339/2000+3*z/4+11*z^2/4) -
        7*(1/2+z)*(9/500-2*z^2) := by
  have q : 0 < 9/16000-57*z/4000+6*z^2 := by
    nlinarith [sq_nonneg (48000*z-57)]
  have c := mul_nonneg (show 0 ≤ z+1/10 by linarith) (sq_nonneg z)
  nlinarith [sq_nonneg z]

theorem oneOrientation (a h g D w : ℝ)
    (ha : 0 ≤ a) (hd : 0 ≤ D)
    (cross : D ≤ 2*a*(1-a)-h)
    (mass : 3*a^2/4-D ≤ g)
    (cost : g*(1-2*a+g) ≤ 6*a*D)
    (whole : w ≤ 1/4+3*h/4) :
    w < 247/400 := by
  by_contra! hbad
  let z := a-1/2
  have d0 : D ≤ 1/100-2*z^2 := by unfold z; nlinarith
  have lo : -(2/25) ≤ z := by nlinarith [sq_nonneg (z+2/25)]
  have hi : z ≤ 2/25 := by nlinarith [sq_nonneg (z-2/25)]
  let v := 71/400+3*z/4+11*z^2/4
  have v0 : 0 ≤ v := by unfold v; nlinarith [sq_nonneg z]
  have v1 : 0 ≤ v-2*z := by unfold v; nlinarith [sq_nonneg z]
  have gv : v ≤ g := by unfold v z at *; nlinarith
  have low := mul_le_mul gv (show v-2*z ≤ g-2*z by linarith) v1 (le_trans v0 gv)
  have high := mul_le_mul_of_nonneg_left d0 ha
  have pos := positiveOne z lo
  unfold v z at *
  nlinarith

theorem twoOrientations (a h g D w : ℝ)
    (ha : 0 ≤ a) (hd : 0 ≤ D)
    (cross : D ≤ 2*a*(1-a)-h)
    (mass : 3*a^2/4-D ≤ g)
    (cost : (7/8-a)*g ≤ 7*a*D)
    (whole : w ≤ 1/4+3*h/4) :
    w < 1223/2000 := by
  by_contra! hbad
  let z := a-1/2
  have d0 : D ≤ 9/500-2*z^2 := by unfold z; nlinarith
  have lo : -(1/10) ≤ z := by nlinarith [sq_nonneg (z+1/10)]
  have hi : z ≤ 1/10 := by nlinarith [sq_nonneg (z-1/10)]
  have gv : 339/2000+3*z/4+11*z^2/4 ≤ g := by unfold z at *; nlinarith
  have low := mul_le_mul_of_nonneg_left gv (show 0 ≤ 3/8-z by linarith)
  have high := mul_le_mul_of_nonneg_left d0 ha
  have pos := positiveTwo z lo
  unfold z at *
  nlinarith

#print axioms relativeMass
#print axioms positiveOne
#print axioms positiveTwo
#print axioms oneOrientation
#print axioms twoOrientations
end Ramsey.TriangleCuts
