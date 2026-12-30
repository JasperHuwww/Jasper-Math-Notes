import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic reductions for missing-incidences.md. The incidence maps,
the Cauchy and triangle counts, and removal are hand arguments. -/
namespace Ramsey.MissingIncidences

theorem twoLosses (p r M L e z0 z1 z2 z3 : ℝ)
    (vertices : M = 12*p+z0+z1+z2+z3)
    (corners : 12*p-4*r = z1+2*z2+3*z3)
    (leaf : z1+z2 ≤ 3*z0+z1-(L-4*r))
    (arc : 2*z2 ≤ 3*z0+2*z1-(L-4*r)-e) :
    312*p+5*L+2*e ≤ 15*M+18*z3+64*r := by
  linarith

theorem small (D k : ℝ) (hk : k ≤ 1/3) (hk0 : 0 ≤ k) :
    ((2*k+1)*D-1)*(2*k)*D ≤ 27/8*k*(D-1/3)^2 := by
  have t := mul_nonneg (show 0 ≤ 1/3-k by linarith) (sq_nonneg D)
  have w : ((2*k+1)*D-1)*D ≤ 27/16*(D-1/3)^2 := by
    nlinarith [sq_nonneg (D-3)]
  nlinarith [mul_le_mul_of_nonneg_left w hk0]

theorem large (D k : ℝ) (hlo : 1/3 ≤ k) :
    ((2*k+1)*D-1)*(1-k)*D ≤ 27/8*k*(D-1/3)^2 := by
  let a := 2*k^2+19/8*k-1
  let b := 1-k-9/4*k
  let c := 3/8*k
  have ha : 0 < a := by
    unfold a
    nlinarith [sq_nonneg (k-1/3)]
  have hd : b^2-4*a*c ≤ 0 := by
    have e : b^2-4*a*c = (1-k)^2*(1-3*k) := by unfold a b c; ring
    rw [e]
    exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (by linarith)
  have pos : 0 ≤ a*D^2+b*D+c := by
    by_contra! h
    have bad := mul_neg_of_pos_of_neg ha h
    nlinarith [sq_nonneg (2*a*D+b)]
  unfold a b c at pos
  nlinarith

theorem graph (x u A t e z : ℝ)
    (count : x = u-2*A+t-e)
    (cover : t-e ≤ 27/16*(A-2*(1/9)*u+(1/9)^2)+2*z) :
    5*(1-u)+16*x-5*(u-A) ≤ 16/3+32*z := by
  linarith

theorem marked (p w r M L z q bc bu c x : ℝ)
    (test : 312*p+5*L+2*z ≤ 15*M+18*q+64*r)
    (triples : 3*q ≤ 3*c+bc)
    (weights : w = 26*p-(bc+bu)/2)
    (graphMass : x = 8*r-2/3*bu) :
    24*w+4*z+4/3*bu ≤ 30*M-10*L+16*x+36*c := by
  linarith

theorem finiteError (u A s : ℝ) (hs : 0 ≤ s) (hu : u ≤ 1-s) :
    5*(1-u-s)*(1-3*s)-5*((1-s)*u-A) ≤ 5*(1-u)-5*(u-A) := by
  nlinarith [mul_nonneg hs (show 0 ≤ 1-s-u by linarith), sq_nonneg s]

#print axioms twoLosses
#print axioms small
#print axioms large
#print axioms graph
#print axioms marked
#print axioms finiteError
end Ramsey.MissingIncidences

