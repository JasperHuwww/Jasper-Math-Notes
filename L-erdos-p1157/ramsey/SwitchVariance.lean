import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar checks in switch-variance and pasch-paths. -/
namespace Ramsey.SwitchVariance

theorem losses (H s δ e t : ℝ)
    (ch : H ≥ 0.39984+1.1*s) (hs : 0 ≤ s)
    (hd : 0 ≤ δ) (he : 0 ≤ e)
    (bound : δ+e ≤ 1/2+s-5*H/4) (ht : t=1/4-H/4-δ) :
    δ+e+0.375*s ≤ 0.0002 ∧ s < 0.00054 ∧ 0.1497 ≤ t := by
  constructor
  · linarith
  constructor <;> linarith

theorem column (u v : ℝ) (hu : 0 ≤ u) (hv : v ≤ 1) (h : u ≤ v) :
    (v-u)^2*(u*(1-u)+v*(1-v)) ≤ (v-u)*(1-(v-u)) := by
  have hn : 0 ≤ v-u := by linarith
  have hp : 0 ≤ 1-(v-u) := by linarith
  have hs : u*(1-u)+v*(1-v) ≤ 1-(v-u) := by
    nlinarith [sq_nonneg u, sq_nonneg (1-v)]
  have a := mul_le_mul_of_nonneg_left hs (sq_nonneg (v-u))
  have b := mul_nonneg hn (sq_nonneg (1-(v-u)))
  linarith

theorem transposeLoss (x y : ℝ) :
    x^2+(x+y)^2 ≤ 2.3*(x^2+2*y^2) := by
  nlinarith [sq_nonneg (3*x-10*y), sq_nonneg y]

theorem phiMargin : (0.183 : ℝ)*(1-0.183) < 0.1497 := by
  linarith

theorem productLoss (Q d : ℝ) (lo : d*0.1497*0.183^2 ≤ Q)
    (hi : 4*Q ≤ 2.3*0.0002) : d < 0.023 := by
  linarith

theorem interval (H δ e d s R : ℝ)
    (ch : H ≥ 0.39984+1.1*s) (hs : 0 ≤ s) (hs' : s < 0.00054)
    (hd : 0 ≤ δ) (he : 0 ≤ e)
    (dn : 0 ≤ d) (ds : d < 0.023)
    (bound : δ+e ≤ 1/2+s-5*H/4) (hr : R=H/4+δ-d-s^2/4) :
    0.075 ≤ R ∧ R ≤ 0.101 := by
  constructor
  · nlinarith [mul_nonneg hs (show 0 ≤ 1-s by linarith)]
  · nlinarith [sq_nonneg s]

theorem fourth (R : ℝ) (lo : 0.075 ≤ R) (hi : R ≤ 0.101) :
    (2*R+0.066)^2*(0.251+3*R) < 4*R^2 := by
  have a : 0 ≤ R-0.075 := by linarith
  have b : 0 ≤ 3.353-3*(R+0.075) := by linarith
  have c := mul_nonneg a (mul_nonneg b (show 0 ≤ R by linarith))
  have d := sq_nonneg (R-0.075)
  nlinarith

theorem excessAtCap (u : ℝ) :
    let k := 1/2+u
    k^2-(0.3827646*k+0.697*(k-0.21)^2) =
      0.2129754*u+0.303*u^2 := by
  dsimp
  ring

theorem excessAtOne (u : ℝ) :
    0.3827646*(1/2+u)+1-0.3827646-(0.3827646+0.697*(1-0.21)^2) =
      0.3827646*u-0.0091446 := by ring

theorem firstBranch (u : ℝ) (hu : 0 ≤ u) :
    (1/2-u)*(0.2129754*u+0.303*u^2)-1.0164492*u^2 < 0.002629969 := by
  have p := mul_nonneg hu (sq_nonneg u)
  nlinarith [sq_nonneg (2*1.0779246*u-0.1064877)]

theorem secondBranch (u : ℝ) :
    (1/2-u)*(0.3827646*u-0.0091446)-1.0164492*u^2 < 0.002612278 := by
  nlinarith [sq_nonneg (2*1.3992138*u-0.2005269)]

theorem twoPivot (s m h : ℝ) (a : m=(1-s)/2) (b : h ≤ 7/20-3*s/10) :
    0.3827646*m+0.697*(h-2*0.21*m+0.21^2) ≤ 0.3197-0.2541123*s := by
  linarith

theorem shortPaths (u p k o b v : ℝ) (hk : 0 ≤ k)
    (h : 2*p=u+2*k) (g : 8*(p-o)-6*b ≤ v) (f : v=3*u) :
    u/6-4*o/3 ≤ b := by linarith

theorem pathCharge (d a A C x y p : ℝ)
    (h : x=d+A-C) (g : y=a+A+C) (f : p ≤ d+a) :
    4*p+8*A+2*x ≤ 6*x+4*y := by linarith

#print axioms losses
#print axioms column
#print axioms transposeLoss
#print axioms phiMargin
#print axioms productLoss
#print axioms interval
#print axioms fourth
#print axioms excessAtCap
#print axioms excessAtOne
#print axioms firstBranch
#print axioms secondBranch
#print axioms twoPivot
#print axioms shortPaths
#print axioms pathCharge
end Ramsey.SwitchVariance
