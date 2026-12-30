import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Abel

/-!
The local implication in diagonal-removal.md §3.
At fixed c, variables a,b,d take the old (false) and fresh (true) values.
No probability or hypergraph removal result is formalized here.
-/
namespace Ramsey.DiagonalRemoval

variable {X G : Type} [AddCommGroup G] [DecidableEq X]

def defect (ι : X → G) (x y : X) : G := if x = y then ι x else 0

theorem seven (ι : X → G) (nz : ∀ t, ι t ≠ 0) (two : ∀ g : G, g + g = 0)
    (B : X → X → X)
    (binary : ∀ x y, ι (B x y) = ι x + ι y + defect ι x y)
    (x u y v : Bool → X) (matchB : ∀ a d, B (u d) (y a) = B (x a) (v d))
    (root : u false = y false) :
    x false = v false ∨ u false = y true ∨ u true = y false ∨
    u true = y true ∨ x true = v false ∨ x false = v true ∨ x true = v true := by
  by_contra h
  simp only [not_or] at h
  obtain ⟨h0,h1,h2,h3,h4,h5,h6⟩ := h
  have E (a d : Bool) := congrArg ι (matchB a d)
  simp only [binary] at E
  have S := congrArg₂ (· + ·) (congrArg₂ (· + ·) (E false false) (E true false))
                              (congrArg₂ (· + ·) (E false true) (E true true))
  have collapse (r s t w z : G) :
      (r + s + z + (r + t)) + (w + s + (w + t)) = z := by
    calc
      _ = r + r + (s + s) + (t + t) + (w + w) + z := by abel
      _ = z := by simp only [two, zero_add]
  have collapse' (r s t w : G) :
      (r + s + (t + s)) + (r + w + (t + w)) = 0 := by
    calc
      _ = r + r + (s + s) + (t + t) + (w + w) := by abel
      _ = 0 := by simp only [two]
  have de : defect ι (u false) (y false) = ι (u false) := ite_eq_left root
  rw [de] at S
  simp only [defect, ite_eq_right h0, ite_eq_right h1, ite_eq_right h2, ite_eq_right h3,
    ite_eq_right h4, ite_eq_right h5, ite_eq_right h6, add_zero, collapse, collapse'] at S
  exact nz _ S

def common (x v : Bool → Bool → X) (u y : Bool → X) (a b d : Bool) : Prop :=
  x a b = y a ∧ u d = y a ∧ v b d = y a

theorem reappear (ι : X → G) (nz : ∀ t, ι t ≠ 0) (two : ∀ g : G, g + g = 0)
    (B : X → X → X)
    (binary : ∀ x y, ι (B x y) = ι x + ι y + defect ι x y)
    (idem : ∀ t, B t t = t) (latin : ∀ v, Function.Injective (fun x => B x v))
    (latin' : ∀ x, Function.Injective (B x))
    (x v : Bool → Bool → X) (u y : Bool → X)
    (matchB : ∀ a b d, B (u d) (y a) = B (x a b) (v b d))
    (root : common x v u y false false false) :
    common x v u y false true false ∨ common x v u y true false false ∨
    common x v u y false false true ∨ u true = y true ∨
    x true true = v true false ∨ x false true = v true true ∨ x true true = v true true := by
  obtain ⟨hx,hu,hv⟩ := root
  rcases seven ι nz two B binary (fun a => x a true) u y (v true)
    (fun a d => matchB a true d) hu with h | h | h | h
  · have m := matchB false true false
    rw [hu, idem, h, idem] at m
    exact .inl ⟨h.trans m.symm, hu, m.symm⟩
  · have m := matchB true false false
    rw [hv, ← hu, ← h] at m
    have r := latin _ m
    exact .inr (.inl ⟨r.symm.trans h, h, hv.trans (hu.symm.trans h)⟩)
  · have m := matchB false false true
    rw [h, hx, idem] at m
    have k : B (y false) (y false) = B (y false) (v false true) :=
      (idem _).trans m
    exact .inr (.inr (.inl ⟨hx, h, (latin' _ k).symm⟩))
  · exact .inr (.inr (.inr h))

#print axioms seven
#print axioms reappear
end Ramsey.DiagonalRemoval

namespace Ramsey.DiagonalRemoval

variable {X G : Type} [AddCommGroup G] [DecidableEq X]

/-- At fixed opposite indices the sum of the four diagonal corrections
does not depend on which middle face is used. -/
theorem equalSum (ι : X → G) (two : ∀ g : G, g + g = 0)
    (B : X → X → X)
    (binary : ∀ x y, ι (B x y) = ι x + ι y + defect ι x y)
    (x v y u : Bool → X)
    (h : ∀ a d, B (x a) (v d) = B (y a) (u d)) :
    defect ι (x false) (v false) + defect ι (x true) (v false) +
      (defect ι (x false) (v true) + defect ι (x true) (v true)) =
    defect ι (y false) (u false) + defect ι (y true) (u false) +
      (defect ι (y false) (u true) + defect ι (y true) (u true)) := by
  have E (a d : Bool) := congrArg ι (h a d)
  simp only [binary] at E
  have s := congrArg₂ (· + ·) (congrArg₂ (· + ·) (E false false) (E true false))
                              (congrArg₂ (· + ·) (E false true) (E true true))
  have combine (a b c d p q r w : G) :
      a + b + p + (c + b + q) + (a + d + r + (c + d + w)) =
       p + q + (r + w) := by
    calc
      _ = a + a + (b + b) + (c + c) + (d + d) + (p + q + (r + w)) := by abel
      _ = _ := by simp only [two, zero_add]
  rw [combine,combine] at s
  exact s

theorem isolatedRoot (ι : X → G) (inj : Function.Injective ι)
    (nz : ∀ t, ι t ≠ 0) (two : ∀ g : G, g + g = 0)
    (B : X → X → X) (idem : ∀ x, B x x = x)
    (latin : ∀ v, Function.Injective (fun x => B x v))
    (latin' : ∀ x, Function.Injective (B x))
    (binary : ∀ x y, ι (B x y) = ι x + ι y + defect ι x y)
    (x v y u : Bool → Bool → X)
    (aligned : ∀ a b c d, B (x a b) (v b d) = B (y a c) (u c d))
    (t : X) (x0 : x false false = t) (v0 : v false false = t)
    (y0 : y false false = t) (u0 : u false false = t)
    (isolated : ∀ a b c d, x a b = v b d → y a c = u c d →
      a = false ∧ b = false ∧ c = false ∧ d = false) :
    x true true = v true true ∨ y true true = u true true := by
  have hxy (a) : x a false = y a false := by
    have r := aligned a false false false
    rw [v0,u0] at r
    exact latin _ r
  have hvu (d) : v false d = u false d := by
    have r := aligned false false false d
    rw [x0,y0] at r
    exact latin' _ r
  have notBase (a d : Bool) (bad : a = true ∨ d = true) :
      x a false ≠ v false d := by
    intro w
    have r := isolated a false false d w ((hxy _).symm.trans (w.trans (hvu _)))
    rcases bad with h | h
    · exact Bool.noConfusion (h.symm.trans r.1)
    · exact Bool.noConfusion (h.symm.trans r.2.2.2)
  have tail (X1 V1 : Bool → X) (ne : X1 false ≠ V1 false)
      (hm : ∀ a d, B (x a false) (v false d) = B (X1 a) (V1 d))
      (nd : X1 true ≠ V1 true) : X1 true = V1 false := by
    have s := equalSum ι two B binary (fun a => x a false) (v false) X1 V1 hm
    have e00 : defect ι (x false false) (v false false) = ι t := by
      rw [x0,v0]
      exact ite_eq_left rfl
    rw [e00] at s
    have A := notBase true false (.inl rfl)
    have D := notBase false true (.inr rfl)
    have AD := notBase true true (.inl rfl)
    by_contra off
    simp only [defect, ite_eq_right A, ite_eq_right D, ite_eq_right AD,
      ite_eq_right ne, ite_eq_right nd, ite_eq_right off, add_zero, zero_add] at s
    split at s
    · rename_i eq
      have l := inj s
      have r := hm false false
      rw [x0,v0,idem,← l] at r
      have h : B t t = B t (V1 false) := (idem t).trans r
      exact ne (l.symm.trans (latin' t h))
    · exact nz _ s
  by_contra fail
  simp only [not_or] at fail
  have n1 : x false true ≠ v true false := by
    intro e
    exact Bool.noConfusion (isolated false true false false e (y0.trans u0.symm)).2.1
  have n2 : y false true ≠ u true false := by
    intro e
    exact Bool.noConfusion (isolated false false true false (x0.trans v0.symm) e).2.2.1
  have c1 := tail (fun a => x a true) (v true) n1 (fun a d =>
    (aligned a false false d).trans (aligned a true false d).symm) fail.1
  have c2 := tail (fun a => y a true) (u true) n2 (fun a d =>
    aligned a false true d) fail.2
  exact Bool.noConfusion (isolated true true true false c1 c2).1

#print axioms equalSum
#print axioms isolatedRoot
end Ramsey.DiagonalRemoval
