import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic in missing-incidences §§6–7 and pasch-inheritance §§1–3. -/
namespace Ramsey.PaschInheritance

theorem upperD (D : ℝ) (h : 3/2 ≤ D) :
    D^2 ≤ 81/49*(D-1/3)^2 := by
  nlinarith [sq_nonneg (D-3/2)]

theorem base (D : ℝ) (h0 : 0 ≤ D) (h : D ≤ 3/2) :
    ((5/3)*D-1)*D ≤ 81/49*(D-1/3)^2 := by
  nlinarith [mul_nonneg (show 0 ≤ 3-2*D by linarith) (show 0 ≤ 9+D by linarith)]

theorem lowSlope (D k : ℝ) (h0 : 0 ≤ D) (h : D ≤ 5/6)
    (lo : 1/3 ≤ k) (hi : k ≤ 1/2) :
    ((2*k+1)*D-1)*(1-k) ≤ 2*k*(16/15*D-1/2) := by
  have a := mul_nonneg (show 0 ≤ 3*k-1 by linarith) (show 0 ≤ 10*k-3 by linarith)
  have b := mul_nonneg h0 a
  have c := mul_nonneg (show 0 ≤ 5/6-D by linarith) (show 0 ≤ 1-2*k by linarith)
  nlinarith

theorem highSlope (D k : ℝ) (h : 5/6 ≤ D) (lo : 1/3 ≤ k) :
    ((2*k+1)*D-1)*(1-k) ≤ 2*k*(5/3*D-1) := by
  have a := mul_nonneg (show 0 ≤ 3*k-1 by linarith) (show 0 ≤ 10*k-3 by linarith)
  have b := mul_nonneg (show 0 ≤ D-5/6 by linarith)
    (mul_nonneg (show 0 ≤ 3*k-1 by linarith) (show 0 ≤ 2*k+3 by linarith))
  nlinarith

theorem lowQuadratic (D : ℝ) :
    (16/15*D-1/2)*D ≤ 81/49*(D-1/3)^2 := by
  nlinarith [sq_nonneg (1724*D-885)]

theorem variance (x u A t e z : ℝ)
    (count : x = u-2*A+t-e)
    (cover : t-e ≤ 81/49*(A-2*(1/9)*u+(1/9)^2)+2*z) :
    5*(1-u)+16*x-5*(u-A) ≤ 16/3+32*z-27/49*(A-2*(1/9)*u+(1/9)^2) := by
  linarith

theorem limits (m L r p a b : ℝ)
    (hm : m = 4/27) (hl : L = 4/81) (hr : r = 7/648) (hp : p = 1/117)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (test : 3*a+2*b=15*m-312*p+64*r-5*L) :
    a = 0 ∧ b = 0 := by
  constructor <;> linarith

theorem restriction (p m : ℝ) (hm : m = 1/6) (test : 15*m = 312*p) :
    24*p = 5/26 := by linarith

#print axioms upperD
#print axioms base
#print axioms lowSlope
#print axioms highSlope
#print axioms lowQuadratic
#print axioms variance
#print axioms limits
#print axioms restriction
end Ramsey.PaschInheritance

