import Mathlib.Tactic.Group
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The measure-preserving word transformations for two adjacent three-step
endpoints, and the scalar estimates after the separate operator argument.
-/

namespace Ramsey.SevenCoupling

section Words
variable {G : Type*} [Group G]

def coords : (G × G × G) ≃ (G × G × G) where
  toFun
    | (a,b,c) => (a*b*c, a*b, c*b)
  invFun
    | (x,u,v) => (u*v⁻¹*u⁻¹*x, x⁻¹*u*v, u⁻¹*x)
  left_inv := by
    rintro ⟨a,b,c⟩
    simp only [Prod.mk.injEq]
    exact ⟨by group,by group,by group⟩
  right_inv := by
    rintro ⟨x,u,v⟩
    simp only [Prod.mk.injEq]
    exact ⟨by group,by group,by group⟩

def turn : (G × G × G) ≃ (G × G × G) where
  toFun
    | (x,u,v) => (x*u, x*u*x⁻¹, u*v*x⁻¹)
  invFun
    | (y,r,s) =>
      let u := y⁻¹*r*y
      let x := y*u⁻¹
      (x,u,u⁻¹*s*x)
  left_inv := by
    rintro ⟨x,u,v⟩
    simp only [Prod.mk.injEq]
    exact ⟨by group,by group,by group⟩
  right_inv := by
    rintro ⟨y,r,s⟩
    simp only [Prod.mk.injEq]
    exact ⟨by group,by group,by group⟩

def endPos (t : G × G × G) : G × G :=
  (t.1 * t.2.1 * t.2.2, t.1⁻¹ * t.2.1⁻¹ * t.2.2⁻¹)

def newSteps : (G × G × G) ≃ (G × G × G) :=
  (coords.trans turn).trans coords.symm

theorem adjacent (t : G × G × G) :
    endPos (newSteps t) =
       ((endPos t).1 * (t.1*t.2.1), (endPos t).2 * (t.1*t.2.1)⁻¹) := by
  rcases t with ⟨a,b,c⟩
  simp only [newSteps, Equiv.trans_apply, coords, turn, Equiv.coe_fn_mk,
    Equiv.coe_fn_symm_mk, endPos, Prod.mk.injEq]
  exact ⟨by group,by group⟩

end Words

noncomputable def cost (d : ℝ) : ℝ := 17/5 - 22*d/5 + 13/27
noncomputable def line (d : ℝ) : ℝ := 65/1000 * (d-129/400) + 1/1000000

theorem badEdge (h b u : ℝ) (hh : 0 ≤ h) (hh' : h ≤ 1) (hb : b^2 ≤ 36) :
    4/5 * h * (b+u)^2 ≤ 288/5 * h + 8/5 * u^2 := by
  linarith only [mul_nonneg hh (sq_nonneg (b-u)), mul_le_mul_of_nonneg_left hb hh,
    mul_le_mul_of_nonneg_right hh' (sq_nonneg u)]

theorem spectralCost (d t v l : ℝ) (hd : d ≤ 1/2)
    (ht : (t = -1/3 ∧ v = 13/27 ∧ l = 0) ∨
          (t = -1/4 ∧ v = 13/20 ∧ l = -3/8) ∨
          (t = -1/5 ∧ v = 457/625 ∧ l = -14/25) ∨
          (-1/6 ≤ t ∧ t ≤ 0 ∧ v^2 ≤ (14/15 + 3*t/5)^2 ∧ l^2 ≤ (1+t)^2) ∨
          (0 ≤ t ∧ v^2 ≤ 1 ∧ l^2 ≤ (25/24)^2)) :
    17/5 - 22*d/5 + (13/27)/2 + 27*v^2/26 + 8*l^2/5 ≤
          6 * cost d * (t+1/2) := by
  unfold cost
  rcases ht with ⟨rfl,rfl,rfl⟩|⟨rfl,rfl,rfl⟩|⟨rfl,rfl,rfl⟩|⟨h,h',hv,hl⟩|⟨h,hv,hl⟩
  · linarith
  · linarith
  · linarith
  · linarith only [hd,h,hv,hl,mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr h),
      mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr h) h']
  · linarith only [hd,h,hv,hl,mul_nonneg (sub_nonneg.mpr hd) h]

theorem polynomial (d : ℝ) (hd : d ≤ 1/2) :
    0 ≤ 6 * cost d * (d*(3*d-1)/2 - 7 * line d) + d*(1-d)*(1-2*d) := by
  let t : ℝ := d-129/400
  have hp := mul_nonneg
    (show 0 ≤ 31151/1500-188/5*t-14 by dsimp [t]; linarith)
    (sq_nonneg t)
  have hc : 0 ≤ 579689/18000000000 + 551741/45000000*t + 14*t^2 := by
    linarith only [sq_nonneg (t+551741/1260000000)]
  unfold cost line
  dsimp [t] at hp hc
  linarith only [hp,hc]

theorem affine (d q : ℝ) (hq : 0 ≤ q)
    (hs : d*(3*d-1)/2 ≤ q)
    (h : d ≤ 1/2 → d*(1-d)*(1-2*d) ≤
                  6 * cost d * (q-d*(3*d-1)/2) + 288/5 * q) :
    line d ≤ q := by
  by_cases hd : d ≤ 1/2
  · have hc : 0 < 6 * cost d := by unfold cost; linarith
    have hu := mul_nonneg (show 0 ≤ 36*cost d - 288/5 by unfold cost; linarith) hq
    have hh : 0 ≤ 42 * cost d * (q-line d) := by
      linarith only [h hd, polynomial d hd,hu]
    exact sub_nonneg.mp (nonneg_of_mul_nonneg_right hh (by linarith))
  · unfold line
    linarith [sq_nonneg (d-1/2)]

#print axioms coords
#print axioms turn
#print axioms adjacent
#print axioms badEdge
#print axioms spectralCost
#print axioms polynomial
#print axioms affine
end Ramsey.SevenCoupling
