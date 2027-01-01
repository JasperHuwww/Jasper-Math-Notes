import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Scalar part of the improvement by averaging over the diagonal derived group.
The group action and the operator argument are separate hand proofs.
-/

namespace Ramsey.DiagonalCost

noncomputable def cost (d : ℝ) : ℝ := 4 * (81/20 - 22*d/5)
noncomputable def line (d : ℝ) : ℝ := (4372/10000*(d-31771/100000) + 1/500000)/5

theorem fiber (b d x c : ℝ) (hb : 0 ≤ b) (hb1 : b ≤ 1) :
    let w := b*(1-b)
    (1-2*b)*c*x-w*(2*c+x)+(1-3*d+b)*w ≤
      13*c^2/40+10*x^2/13+(3/2-3*d+13/160+10/13)*w := by
  dsimp only
  linarith only [
    mul_nonneg (sub_nonneg.mpr hb1) (sq_nonneg (13*(c-b/2)-20*(x-b))),
    mul_nonneg hb (sq_nonneg (13*(c+(1-b)/2)+20*(x+1-b)))]

theorem noise (d : ℝ) (hd : 0 ≤ d) :
    3/2 - 3*d + 13/160 + 10/13 ≤ cost d / 6 := by
  unfold cost
  linarith

theorem error (h b u : ℝ) (hh : 0 ≤ h) (hh' : h ≤ 1) (hb : b^2 ≤ 16) :
    4/5 * h * (b+u)^2 ≤ 128/5 * h + 8/5 * u^2 := by
  linarith only [mul_nonneg hh (sq_nonneg (b-u)), mul_le_mul_of_nonneg_left hb hh,
    mul_le_mul_of_nonneg_right hh' (sq_nonneg u)]

theorem spectralCost (d t v l : ℝ) (hd : d ≤ 1/2)
    (ht : (t = -1/4 ∧ v = 13/20 ∧ l = 0) ∨
          (t = -1/5 ∧ v = 457/625 ∧ l = -7/50) ∨
          (-1/6 ≤ t ∧ v^2 ≤ 1 ∧ l^2 ≤ (5/16)^2) ∨
          (-1/9 ≤ t ∧ v^2 ≤ 1 ∧ l^2 ≤ (9/16)^2)) :
    17/5 - 22*d/5 + 13/40 + 10*v^2/13 + 8*l^2/5 ≤ cost d * (t+1/2) := by
  unfold cost
  rcases ht with ⟨rfl,rfl,rfl⟩|⟨rfl,rfl,rfl⟩|⟨h,hv,hl⟩|⟨h,hv,hl⟩
  · linarith
  · linarith
  · linarith only [hd,h,hv,hl,mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr h)]
  · linarith only [hd,h,hv,hl,mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr h)]

theorem polynomial (d : ℝ) (hd : d ≤ 1/2) :
    0 ≤ cost d * (d*(3*d-1)/2 - 5 * line d) + d*(1-d)*(1-2*d) := by
  let t : ℝ := d-31771/100000
  have hp := mul_nonneg
    (show 0 ≤ 3634587/250000-122/5*t-10 by dsimp [t]; linarith)
    (sq_nonneg t)
  have hc : 0 ≤ 61083057329/2500000000000000 - 13881423/25000000000*t + 10*t^2 := by
    linarith only [sq_nonneg (t-13881423/500000000000)]
  unfold cost line
  dsimp [t] at hp hc
  linarith only [hp,hc]

theorem affine (d q : ℝ) (hq : 0 ≤ q)
    (hs : d*(3*d-1)/2 ≤ q)
    (h : d ≤ 1/2 → d*(1-d)*(1-2*d) ≤ cost d * (q-d*(3*d-1)/2) + 128/5 * q) :
    line d ≤ q := by
  by_cases hd : d ≤ 1/2
  · have hc : 0 < cost d := by unfold cost; linarith
    have hu := mul_nonneg (show 0 ≤ 4*cost d - 128/5 by unfold cost; linarith) hq
    have hh : 0 ≤ 5 * cost d * (q-line d) := by
      linarith only [h hd, polynomial d hd,hu]
    exact sub_nonneg.mp (nonneg_of_mul_nonneg_right hh (by linarith))
  · unfold line
    linarith [sq_nonneg (d-1/2)]

#print axioms fiber
#print axioms noise
#print axioms error
#print axioms spectralCost
#print axioms polynomial
#print axioms affine
end Ramsey.DiagonalCost
