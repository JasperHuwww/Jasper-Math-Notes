import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local scalar certificates for pasch-holes.
The triangle packing, weighted Cauchy step, and removal are hand arguments. -/
namespace Ramsey.PaschHoles

theorem small (D k : ℝ) (hk : k ≤ 1/3) (hk0 : 0 ≤ k) :
    ((2*k+1)*D-1)*(2*k)*D ≤ 4*k*(D-9/22)^2 := by
  have t := mul_nonneg (show 0 ≤ 1/3-k by linarith) (sq_nonneg D)
  have w : ((2*k+1)*D-1)*D ≤ 2*(D-9/22)^2 := by
    nlinarith [sq_nonneg (D-21/22)]
  nlinarith [mul_le_mul_of_nonneg_left w hk0]

theorem large (D k : ℝ) (hlo : 1/3 ≤ k) (hhi : k ≤ 1/2) :
    ((2*k+1)*D-1)*(1-k)*D ≤ 4*k*(D-9/22)^2 := by
  let a := 3*k+2*k^2-1
  let b := 1-k-8*k*(9/22)
  let c := 4*k*(9/22)^2
  let q := (1-k)-16*k*(9/22)+16*k*(9/22)^2*(2*k+1)
  have hq : q < 0 := by
    unfold q
    nlinarith [mul_nonneg (show 0 ≤ k-1/3 by linarith) (show 0 ≤ 1/2-k by linarith)]
  have ha : 0 < a := by
    unfold a
    nlinarith [sq_nonneg (k-1/3)]
  have hd : b^2-4*a*c < 0 := by
    have e : b^2-4*a*c = (1-k)*q := by unfold a b c q; ring
    rw [e]
    exact mul_neg_of_pos_of_neg (by linarith) hq
  have pos : 0 ≤ a*D^2+b*D+c := by
    by_contra! h
    have bad := mul_neg_of_pos_of_neg ha h
    nlinarith [sq_nonneg (2*a*D+b)]
  unfold a b c at pos
  nlinarith

theorem degreeSum (x y z m u v : ℝ) (hx : m ≤ x) (hy : m ≤ y)
    (hz : 0 ≤ z) (hu : u ≤ z) (hv : v ≤ z) (hm : 0 ≤ m)
    (hbig : x+y+z ≤ 3*m) :
    m*(x+y)+u*(x+z)+v*(y+z) ≤ (x+y+z)*(x+y+z-m) := by
  have h1 := mul_le_mul_of_nonneg_right hu (show 0 ≤ x+z by linarith)
  have h2 := mul_le_mul_of_nonneg_right hv (show 0 ≤ y+z by linarith)
  have h3 := mul_nonneg (show 0 ≤ x+y-2*m by linarith) (show 0 ≤ x+y by linarith)
  have h4 := mul_nonneg hz (show 0 ≤ 3*m-(x+y+z) by linarith)
  nlinarith [mul_nonneg hz (show 0 ≤ x+y-2*m by linarith)]

theorem aggregate (x u A t e : ℝ)
    (count : x = u-2*A+t-e)
    (cover : t-e ≤ 2*(A-2*(3/22)*u+(3/22)^2)) :
    5*(1-u)+11*x ≤ 119/22 := by
  linarith

theorem finalBound (p x u w : ℝ)
    (incidence : 26*p ≤ 5*(1-u)+11*x+w)
    (graph : 5*(1-u)+11*x ≤ 119/22) :
    p ≤ 119/572+w/26 := by
  linarith

theorem markedCut (p m z r x u b c errors : ℝ)
    (hu : 0 ≤ u) (cost : 26*p ≤ 5/4*m + 3/2*z + 11/3*r)
    (triples : z ≤ c + b/3)
    (cut : 8*r ≤ x + u + errors) :
    24*(26*p-(b+u)/2) ≤ 30*m + 11*x + 36*c + 11*errors := by
  linarith

#print axioms markedCut
#print axioms small
#print axioms large
#print axioms degreeSum
#print axioms aggregate
#print axioms finalBound
end Ramsey.PaschHoles

