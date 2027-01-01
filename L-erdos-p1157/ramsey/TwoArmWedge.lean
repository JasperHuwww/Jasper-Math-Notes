import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Scalar endgame for the two opposite cells of a group table.
All spectral statements used for the inputs are separate hand proofs.
-/

namespace Ramsey.TwoArm

noncomputable def cost (d : ℝ) : ℝ := 21/5 - 22*d/5 + 13/27

noncomputable def line (d : ℝ) : ℝ := 465/1000 * (d-3253/10000) + 1/100000

theorem pointCost (d z w v p : ℝ) (hp : p = 0 ∨ p = 1)
    (hv : -11/5+2*d/5 ≤ v) :
    2*(1-2*d)*z^2 + (1-2*p)*z*w - v*z^2 ≤
      (21/5 - 22*d/5 + (13/27)/2)*z^2 + 27*w^2/26 := by
  have hh := mul_le_mul_of_nonneg_right hv (sq_nonneg z)
  rcases hp with rfl | rfl
  · linarith only [hh, sq_nonneg (13*z-27*w)]
  · linarith only [hh, sq_nonneg (13*z+27*w)]

theorem spectralCost (d x u : ℝ) (hd : d ≤ 1/2)
    (hx : (x = -1/3 ∧ u = 13/27) ∨ (-1/4 ≤ x ∧ u^2 ≤ 1)) :
    21/5 - 22*d/5 + (13/27)/2 + 27*u^2/26 ≤
      6 * cost d * (x+1/2) := by
  unfold cost
  rcases hx with ⟨rfl,rfl⟩ | ⟨hx,hu⟩
  · linarith
  · have h := mul_nonneg (show 0 ≤ 21/5 - 22*d/5 + 13/27 by linarith)
        (show 0 ≤ x + 1/4 by linarith)
    linarith

theorem polynomial (d : ℝ) (hd : d ≤ 1/2) :
    0 ≤ 6 * cost d * (d*(3*d-1)/2 - line d) + d*(1-d)*(1-2*d) := by
  let t : ℝ := d-3253/10000
  have hp := mul_nonneg
    (show 0 ≤ 1046831/37500-188/5*t-21 by dsimp [t]; linarith)
    (sq_nonneg t)
  have hc : 0 ≤ 187895443/3750000000000 - 641771/1125000000*t + 21*t^2 := by
    linarith only [sq_nonneg (t-641771/47250000000)]
  unfold cost line
  dsimp [t] at hp hc
  linarith only [hp,hc]

theorem affine (d q : ℝ)
    (hs : d*(3*d-1)/2 ≤ q)
    (h : d ≤ 1/2 → d*(1-d)*(1-2*d) ≤ 6 * cost d * (q-d*(3*d-1)/2)) :
    line d ≤ q := by
  by_cases hd : d ≤ 1/2
  · have hc : 0 < 6 * cost d := by unfold cost; linarith
    have hh : 0 ≤ 6 * cost d * (q-line d) := by
      linarith only [h hd, polynomial d hd]
    exact sub_nonneg.mp (nonneg_of_mul_nonneg_right hh hc)
  · unfold line
    linarith [sq_nonneg (d-1/2)]

theorem third (q : ℝ) (h : line (1/3) ≤ q) :
    7491/2000000 ≤ q := by
  unfold line at h
  linarith

#print axioms pointCost
#print axioms spectralCost
#print axioms polynomial
#print axioms affine
#print axioms third
end Ramsey.TwoArm
