import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Scalar endgame for the joint volume projection on three axes.
-/
namespace Ramsey.ThreeVolumes

theorem markovCost :
    (27 : ℝ) * (3*2/4) * (3*3/5) * (3*4/6) * (3*5/7) * (3*6/8) *
       (3*7/9) * (3*8/10) * (3*9/11) * (3*10/12) = 531441/22 := by
  norm_num

theorem energy (d q e : ℝ) (hd : 0 ≤ d) (he : 0 ≤ e)
    (hs : e/12 ≤ q - d*(4*d-1)/3)
    (hu : d*(1-d)*(1-2*d) ≤ (2*(1-2*d)+2+531441/44)*e) :
    d*(4*d-1)/3 + d*(1-d)*(1-2*d)/145200 ≤ q := by
  linarith only [mul_nonneg hd he, he, hs, hu]

noncomputable def lower (d : ℝ) : ℝ :=
    d*(4*d-1)/3 + d*(1-d)*(1-2*d)/145200

theorem increasing (d r : ℝ) (hd : r ≤ d) (hr : 1/5 ≤ r) :
    lower r ≤ lower d := by
  have h : 0 ≤ (4/3-3/145200)*(d+r) - 1/3 + 1/145200 +
                 (2/145200)*(d^2 + d*r + r^2) := by
    linarith only [hr,hd,sq_nonneg (d+r),sq_nonneg d,sq_nonneg r]
  unfold lower
  linarith only [mul_nonneg (sub_nonneg.mpr hd) h]

theorem quarter (d q : ℝ) (hd : 1/4 ≤ d) (hq : lower d ≤ q) :
    1/1548800 ≤ q ∧ 1/24780800 ≤ d^2*q := by
  have hq' : 1/1548800 ≤ q := by
    have h := increasing d (1/4) hd (by norm_num)
    unfold lower at h hq
    linarith
  have hs : (1:ℝ)/16 ≤ d^2 := by linarith [sq_nonneg (d-1/4)]
  have hu := mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ q by linarith)
  exact ⟨hq', by linarith only [hq',hu]⟩

theorem strict (d q : ℝ) (hd : 249999/1000000 ≤ d) (hq : lower d ≤ q) :
    3/10000000 ≤ q := by
  have h := increasing d (249999/1000000) hd (by norm_num)
  unfold lower at h hq
  linarith

#print axioms markovCost
#print axioms energy
#print axioms increasing
#print axioms quarter
#print axioms strict
namespace Refined

theorem budget :
    (4:ℝ) + 47 + 12/100*48*(1+216/1000) +
              12/100*656*(216/1000+48/1000) +
              12126*(48/1000)^2 ≤ 108 := by
  norm_num

noncomputable def lower (d : ℝ) : ℝ :=
    d*(4*d-1)/3 + d*(1-d)*(1-2*d)/1296

theorem energy (d q e : ℝ)
    (hs : e/12 ≤ q - d*(4*d-1)/3)
    (hu : d*(1-d)*(1-2*d) ≤ 108*e) : lower d ≤ q := by
  unfold lower
  linarith

theorem increasing (d r : ℝ) (hd : r ≤ d) (hr : 1/5 ≤ r) :
    lower r ≤ lower d := by
  have h : 0 ≤ (4/3-3/1296)*(d+r) - 1/3 + 1/1296 +
                 (2/1296)*(d^2 + d*r + r^2) := by
    linarith only [hr,hd,sq_nonneg (d+r),sq_nonneg d,sq_nonneg r]
  unfold lower
  linarith only [mul_nonneg (sub_nonneg.mpr hd) h]

theorem quarter (d q : ℝ) (hd : 1/4 ≤ d) (hq : lower d ≤ q) :
    1/13824 ≤ q ∧ 1/221184 ≤ d^2*q := by
  have hq' : 1/13824 ≤ q := by
    have h := increasing d (1/4) hd (by norm_num)
    unfold lower at h hq
    linarith
  have hs : (1:ℝ)/16 ≤ d^2 := by linarith [sq_nonneg (d-1/4)]
  have hu := mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ q by linarith)
  exact ⟨hq', by linarith only [hq',hu]⟩

theorem strict (d q : ℝ) (hd : 24979/100000 ≤ d) (hq : lower d ≤ q) :
    2/1000000 ≤ q := by
  have h := increasing d (24979/100000) hd (by norm_num)
  unfold lower at h hq
  linarith

#print axioms budget
#print axioms energy
#print axioms increasing
#print axioms quarter
#print axioms strict
end Refined
end Ramsey.ThreeVolumes
