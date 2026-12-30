import Mathlib.GroupTheory.FreeGroup.Basic
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Group.TypeTags.Basic
import Mathlib.Tactic.FinCases

/-!
The four projections of a matched rectangle in an idempotent totally symmetric
Latin table. The image of their simultaneous free kernel under active-coordinate
counting contains 1 as soon as the order exceeds three.
-/

namespace Ramsey.Distance

variable {X Y G : Type}

structure Box (X : Type) where
  x : X
  u : X
  y : X
  v : X
deriving DecidableEq

def Box.slot (q : Box X) : Fin 4 → X × X
  | 0 => (q.x, q.y)
  | 1 => (q.u, q.y)
  | 2 => (q.x, q.v)
  | _ => (q.u, q.v)

def Box.map (q : Box X) (f : X → Y) : Box Y :=
  ⟨f q.x, f q.u, f q.y, f q.v⟩

def Box.active [DecidableEq X] (q : Box X) : ℤ :=
  if q.x = q.u then 0 else 1

abbrev Bits (X : Type) := Bool → Bool → Bool → Bool → X

def Stable (q : Bits (Box X)) : Prop :=
  (∀ b c d, (q true b c d).slot 0 = (q false b c d).slot 0) ∧
  (∀ a c d, (q a true c d).slot 1 = (q a false c d).slot 1) ∧
  (∀ a b d, (q a b true d).slot 2 = (q a b false d).slot 2) ∧
  (∀ a b c, (q a b c true).slot 3 = (q a b c false).slot 3)

def edge [Group G] (f : Bool → G) := f false * (f true)⁻¹

def cube [Group G] (f : Bits G) : G :=
  edge fun a => edge fun b => edge fun c => edge fun d => f a b c d

def diff (f : Bool → ℤ) := f false - f true

def alt (f : Bits ℤ) : ℤ :=
  diff fun a => diff fun b => diff fun c => diff fun d => f a b c d

def Rect (B : X → X → X) := {q : Box X // B q.u q.y = B q.x q.v}

def proj (B : X → X → X) (s : Fin 4) : FreeGroup (Rect B) →* FreeGroup (X × X) :=
  FreeGroup.lift fun q => FreeGroup.of (q.val.slot s)

def score [DecidableEq X] (B : X → X → X) :
    FreeGroup (Rect B) →* Multiplicative ℤ :=
  FreeGroup.lift fun q => Multiplicative.ofAdd q.val.active

theorem certificate [DecidableEq X] [DecidableEq Y] (B : X → X → X)
    (q : Bits (Box Y)) (f : Y → X) (hf : Function.Injective f)
    (hs : Stable q)
    (legal : ∀ a b c d, B (f (q a b c d).u) (f (q a b c d).y) =
                         B (f (q a b c d).x) (f (q a b c d).v)) :
    ∃ w : FreeGroup (Rect B), (∀ s, proj B s w = 1) ∧
       (score B w).toAdd = alt (fun a b c d => (q a b c d).active) := by
  let e : Bits (Rect B) := fun a b c d => ⟨(q a b c d).map f, legal a b c d⟩
  let w := cube fun a b c d => FreeGroup.of (e a b c d)
  refine ⟨w, ?_, ?_⟩
  · intro s
    have hm (r : Box Y) (j : Fin 4) :
        (r.map f).slot j = Prod.map f f (r.slot j) := by fin_cases j <;> rfl
    rcases hs with ⟨h₀,h₁,h₂,h₃⟩
    have hp (j : Fin 4) (a b c d : Bool) :
        proj B j (FreeGroup.of (e a b c d)) =
        FreeGroup.of (Prod.map f f ((q a b c d).slot j)) := by
      unfold proj
      rw [FreeGroup.lift_apply_of, ← hm]
    simp only [w, cube, edge, map_mul, map_inv, hp]
    have hc : ∀ j : Fin 4, j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 := by decide
    rcases hc s with rfl | rfl | rfl | rfl <;>
      simp only [h₀, h₁, h₂, h₃, mul_inv_cancel]
  · have hw (a b c d : Bool) :
         (score B (FreeGroup.of (e a b c d))).toAdd = (q a b c d).active := by
      unfold score
      rw [FreeGroup.lift_apply_of]
      simp [e, Box.active, Box.map, hf.eq_iff]
    have tm (z y : Multiplicative ℤ) : (z*y).toAdd = z.toAdd + y.toAdd := rfl
    have ti (z : Multiplicative ℤ) : (z⁻¹).toAdd = -z.toAdd := rfl
    simp only [w, cube, edge, map_mul, map_inv, tm, ti, hw, alt, diff, sub_eq_add_neg]

def small (a b c d : Bool) : Box (Fin 3) :=
  let bit (t : Bool) : Fin 3 := if t then 1 else 0
  let g := bit a + bit b + bit c + bit d
  let x := -(bit b + bit d)
  let y := -(bit c + bit d)
  ⟨x, x+g, y, y+g⟩

abbrev Tag := Bool × Bool

def large (a b c d : Bool) : Box Tag :=
  let i := (b,d)
  let j := (!b,d)
  let k := (!b,!d)
  if (a ^^ b ^^ c ^^ d) then
    if b ^^ c then ⟨i,k,i,k⟩ else ⟨i,i,j,j⟩
  else
    if b ^^ c then ⟨i,j,i,j⟩ else ⟨i,(b,!d),j,k⟩

theorem small_stable : Stable small := by unfold Stable; decide
theorem large_stable : Stable large := by unfold Stable; decide
theorem small_count : alt (fun a b c d => (small a b c d).active) = 3 := by decide
theorem large_count : alt (fun a b c d => (large a b c d).active) = 4 := by decide

def tri (a b z : X) : Fin 3 → X
  | 0 => a
  | 1 => b
  | _ => z

def four (a b x v : X) : Tag → X
  | (false,false) => x
  | (false,true) => a
  | (true,false) => b
  | (true,true) => v

lemma away [Fintype X] (S : Finset X) (h : S.card < Fintype.card X) :
    ∃ x, x ∉ S := by
  by_contra! h'
  rw [Finset.eq_univ_of_forall h', Finset.card_univ] at h
  exact lt_irrefl _ h

/-- Only the three Steiner identities and the order bound are assumed.
The score counts unequal rows with the signs of the letters. -/
theorem incrementOne [Fintype X] [DecidableEq X] (B : X → X → X)
    (comm : ∀ i j, B i j = B j i)
    (idem : ∀ i, B i i = i)
    (inv : ∀ i j, B i (B i j) = j) (size : 3 < Fintype.card X) :
    ∃ w : FreeGroup (Rect B), (∀ s, proj B s w = 1) ∧ (score B w).toAdd = 1 := by
  obtain ⟨a, _⟩ := away (∅ : Finset X) (by simp; omega)
  obtain ⟨b, hb⟩ := away ({a} : Finset X) (by simp; omega)
  simp only [Finset.mem_singleton] at hb
  change b ≠ a at hb
  have third (i j : X) (h : i ≠ j) : B i j ≠ i := by
    intro he
    have hh := inv i j
    rw [he, idem] at hh
    exact h hh
  let z := B a b
  have za : z ≠ a := third a b hb.symm
  have zb : z ≠ b := by rw [show z = B b a from comm _ _]; exact third b a hb
  have az : B a z = b := inv a b
  have bz : B b z = a := by rw [show z = B b a from comm _ _]; exact inv b a
  have ta : Function.Injective (tri a b z) := by
    intro i j
    fin_cases i <;> fin_cases j <;> simp [tri, hb, hb.symm, za, za.symm, zb, zb.symm]
  have ba : B b a = z := comm _ _
  have rule (i j : Fin 3) : B (tri a b z i) (tri a b z j) = tri a b z (-(i+j)) := by
    fin_cases i <;> fin_cases j
    · exact idem _
    · rfl
    · exact az
    · exact ba
    · exact idem _
    · exact bz
    · exact (comm _ _).trans az
    · exact (comm _ _).trans bz
    · exact idem _
  have eq3 : ∀ i j k l, (small i j k l).u + (small i j k l).y =
                    (small i j k l).x + (small i j k l).v := by decide
  obtain ⟨w₃, hw₃, ht₃⟩ := certificate B small (tri a b z) ta small_stable
    (by intro i j k l; rw [rule, rule, eq3])
  obtain ⟨x, hx⟩ := away ({a,b,z} : Finset X) (lt_of_le_of_lt Finset.card_le_three size)
  simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hx
  obtain ⟨xa, xb, xz⟩ := hx
  change x ≠ a at xa
  change x ≠ b at xb
  change x ≠ z at xz
  let v := B x z
  have xv : B x v = z := inv x z
  have vx : v ≠ x := third x z xz
  have zv : B z v = x := by rw [show v = B z x from comm _ _]; exact inv z x
  have va : v ≠ a := by
    intro e
    rw [e, comm, az] at zv
    exact xb zv.symm
  have vb : v ≠ b := by
    intro e
    rw [e, comm, bz] at zv
    exact xa zv.symm
  have fa : Function.Injective (four a b x v) := by
    rintro ⟨i,j⟩ ⟨k,l⟩
    cases i <;> cases j <;> cases k <;> cases l <;>
      simp [four, hb, hb.symm, xa, xa.symm, xb, xb.symm, vx, vx.symm, va, va.symm, vb, vb.symm]
  have cross : B a b = B x v := xv.symm
  have cross' : B b a = B v x := (comm b a).trans (cross.trans (comm x v))
  obtain ⟨w₄, hw₄, ht₄⟩ := certificate B large (four a b x v) fa large_stable (by
    intro i j k l
    cases i <;> cases j <;> cases k <;> cases l <;>
      first | rfl | exact comm _ _ | exact cross | exact cross.symm |
        exact cross' | exact cross'.symm)
  refine ⟨w₄ * w₃⁻¹, fun s => ?_, ?_⟩
  · rw [map_mul, map_inv, hw₄, hw₃, inv_one, mul_one]
  · rw [map_mul, map_inv]
    change (score B w₄).toAdd + -(score B w₃).toAdd = 1
    rw [ht₄, ht₃, large_count, small_count]
    decide

#print axioms certificate
#print axioms incrementOne

end Ramsey.Distance
