import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite scalar and parity checks in symmetric-prisms. -/
namespace Ramsey.SymmetricPrisms

theorem crossing (x y q : ℝ) (h : x+y+q ≤ 1) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hq : 0 ≤ q) (cap : q ≤ 1/2) :
    (2*x*y+q^2)/2+(1-(x^2+y^2+q^2))/4 ≤ 3/8-q/16 := by
  nlinarith [sq_nonneg (x-y), mul_nonneg hq (sub_nonneg.mpr cap),
    mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 1-q+x+y by linarith)]

theorem residual (ρ M Q U : ℝ) (a : M ≤ ρ/3+U) (b : M ≤ 3/8-Q/16)
    (c : U ≤ Q/2) : M ≤ 1/3+ρ/27 := by linarith

theorem weighted (x y z w P : ℝ) (hz : 0 ≤ z)
    (hw : 0 ≤ w) (h : x+y+z+w ≤ 1)
    (hp : P ≤ (x/3+y*(2/(4*3)+1/(2*4))+z*(1/(4*3)+2/16)+w*3/16)/3) :
    (1-x)/72 ≤ 1/9-P := by linarith

theorem productConflict (a b c u v w i j k : ℝ)
    (ha : a^2=1) (hb : b^2=1) (hc : c^2=1)
    (hu : u^2=1) (hv : v^2=1) (hw : w^2=1)
    (h1 : i=a*b) (h2 : j=(-a)*c) (h3 : k=(-b)*(-c))
    (h4 : i=u*v) (h5 : j=u*w) (h6 : k=v*w) : False := by
  have neg : i*j*k= -1 := by
    rw [h1,h2,h3]
    calc
      _ = -(a^2*b^2*c^2) := by ring
      _ = -1 := by rw [ha,hb,hc]; ring
  have pos : i*j*k=1 := by
    rw [h4,h5,h6]
    calc
      _ = u^2*v^2*w^2 := by ring
      _ = 1 := by rw [hu,hv,hw]; ring
  linarith

theorem tangent (p h : ℝ) (hp : p ≤ 1) (hl : 0 ≤ h) (hh : h ≤ p) :
    4/5*h-4/25*(1-p+h) ≤ h*p := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hh), mul_nonneg hl (sq_nonneg (p-2/5)),
    sq_nonneg (p-2/5)]

theorem barrier (m H d : ℝ) (lo : 16/25*m-2/25 ≤ H)
    (hi : 3*H ≤ m+12*d) :
    1/45 ≤ 23/75*(1/3-m)+4*d := by linarith

theorem marked (P ρ σ m d : ℝ) (hr : ρ ≤ 1)
    (h : (1-σ)/72 ≤ 1/9-P) (l : 3*P-(ρ-σ) ≤ m)
    (hd : d ≤ 2*(ρ/3+1-ρ-m)) (hb : 1/45 ≤ 23/75*(1/3-m)+4*d) :
    P ≤ 1/9-1/28035 := by linarith

theorem whole (P ρ m d : ℝ) (h : P ≤ ρ/9) (l : 3*P ≤ m)
    (hd : d ≤ 2*(ρ/3+1-ρ-m)) (hb : 1/45 ≤ 23/75*(1/3-m)+4*d) :
    P ≤ 1/9-5/16407 := by linarith

theorem completeDesign (P m d : ℝ) (l : 3*P ≤ m)
    (hd : d ≤ 2*(1/3-m)) (hb : 1/45 ≤ 23/75*(1/3-m)+4*d) :
    P ≤ 1/9-5/5607 := by linarith

#print axioms crossing
#print axioms residual
#print axioms weighted
#print axioms productConflict
#print axioms tangent
#print axioms barrier
#print axioms marked
#print axioms whole
#print axioms completeDesign
end Ramsey.SymmetricPrisms
