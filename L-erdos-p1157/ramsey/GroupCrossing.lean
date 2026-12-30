import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar inequalities in group-crossing. -/
namespace Ramsey.GroupCrossing

theorem squareBound (k a b : ℝ)
    (h : a ≤ (1+k)/2+(1-k)*b/2) :
    a - 2*((1-k)/4)*b + ((1-k)/4)^2 ≤ (1-(1-k)/4)^2 := by
  nlinarith

theorem parity (k e : ℝ) (hk : k ≥ 0)
    (h : (1-2*e)^2 + (1-k)/4*(1-2*e) ≤ 1 - (1-k)/4) :
    (1-k)/8 ≤ e := by
  by_contra! h'
  have a : 0 < 1-e := by linarith
  nlinarith [mul_pos (sub_pos.mpr h') a]

theorem tangent (x a : ℝ) :
    (1-2*a)^4 - 8*(1-2*a)^3*(x-a) ≤ (1-2*x)^4 := by
  have u := sq_nonneg (((1-2*x)-(1-2*a))*((1-2*x)+(1-2*a)))
  have v := sq_nonneg (((1-2*x)-(1-2*a))*(1-2*a))
  linarith

theorem massSeven (e u : ℝ)
    (lo : (1-2*e)^4 ≤ 1/2+(3*e-6*e^2)/2)
    (hi : 2*e ≤ 1/8+3/8*u) :
    17/4980 ≤ u := by
  linarith [tangent e (1/16), sq_nonneg (e-1/16)]

theorem joint (e u v : ℝ)
    (lo : (1-2*e)^4 ≤ 1/5+4/5*(3*e-6*e^2)+3/10*v)
    (hi : 2*e ≤ 1/5+3/10*u) :
    0.0176 ≤ 0.8304*u+0.3*v := by
  linarith [tangent e (1/10), sq_nonneg (e-1/10)]

#print axioms squareBound
#print axioms parity
#print axioms tangent
#print axioms massSeven
#print axioms joint
theorem finiteJoint (e u v p : ℝ)
    (lo : (1-2*e)^4 ≤ 1/5+4/5*(3*e-6*e^2+24*p)+3/10*v)
    (hi : 2*e ≤ 1/5+3/10*u+8*p) :
    0.0176 ≤ 0.8304*u+0.3*v+41.344*p := by
  linarith [tangent e (1/10), sq_nonneg (e-1/10)]

theorem finiteFive (p : ℝ) (h : 0.0176 ≤ 41.344*p) :
    11/25840 ≤ p := by linarith

#print axioms finiteJoint
#print axioms finiteFive
end Ramsey.GroupCrossing
