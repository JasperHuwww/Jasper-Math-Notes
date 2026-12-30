import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar checks in step-polynomials and parity-rigidity §9. -/
namespace Ramsey.StepPolynomials

theorem repairBudget (ε : ℝ) (h : ε ≤ 1/80000) :
    3*(672*ε) < 1/8 ∧ 168*ε+7*(672*ε) < 1/4 ∧ 8*(672*ε) ≤ 1/4 := by
  constructor
  · linarith
  constructor <;> linarith

theorem repairDistance (ε δ : ℝ) (h : ε ≤ 1/80000)
    (hd : 0 ≤ δ) (hu : δ ≤ 672*ε) (hm : 4*δ-12*δ^2 ≤ 168*ε) :
    δ ≤ 44*ε := by
  have ht : δ ≤ 0.0084 := by linarith
  nlinarith [mul_nonneg hd (sub_nonneg.mpr ht)]

theorem colourFloor (p ε δ : ℝ) (h : ε ≤ 1/80000)
    (hu : δ ≤ 44*ε) (hm : 1/128 ≤ 3*(2*p+ε+δ)) :
    1/768-45*ε/2 ≤ p ∧ 1/1000 < p := by
  constructor <;> linarith

theorem formBudget (ε : ℝ) (h : ε ≤ 1/80000) :
    465*45*ε < (15/16)*(7/8)*(3/4)*(1/2) ∧ 31*45*ε < 1/4 := by
  constructor <;> linarith

theorem spectralLoss (e : ℝ) :
    7/4*(7/8-(1-2*e)^2-(1-2*e)/8) ≤ 105/16*(e-1/16) := by
  linarith [sq_nonneg (e-1/16)]

theorem smallRadius (e r : ℝ) (h : e ≤ 1/16+1/10^17)
    (hr : r^2 = 105/16*(e-1/16)) : r ≤ 1/10^8 := by
  by_contra! h'
  nlinarith [sq_nonneg (r-1/10^8)]

theorem majority (r v : ℝ) (h : 0 ≤ r) (hu : r ≤ 1/10^8)
    (hv : (7/8)*v ≤ 84*r^2+(9/2)*(3/10)*r) : 2*v ≤ 4*r := by
  nlinarith [mul_nonneg h (sub_nonneg.mpr hu)]

theorem quotient (r e : ℝ) (h : r ≤ 1/10^8) (he : e ≤ 1/16+1/10^17) :
    4*r ≤ 1/80000 ∧ e+180*r < 3/32 ∧ 180*r ≤ 2/10^6 := by
  constructor
  · linarith
  constructor <;> linarith

theorem independentImages (η : ℝ) (h : η ≤ 2/10^6) :
    0.49 ≤ 1/2-806*η ∧ (465+3*806)*η < 0.006 ∧
    (0.018 : ℝ) < 1/2*(0.49-1/16)*(0.49-2/16)*(0.49-4/16) := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms repairBudget
#print axioms repairDistance
#print axioms colourFloor
#print axioms formBudget
#print axioms spectralLoss
#print axioms smallRadius
#print axioms majority
#print axioms quotient
#print axioms independentImages
end Ramsey.StepPolynomials
