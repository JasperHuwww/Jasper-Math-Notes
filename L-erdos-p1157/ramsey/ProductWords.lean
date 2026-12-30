import Mathlib.GroupTheory.FreeGroup.Basic
import Mathlib.GroupTheory.Perm.Finite
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Group.TypeTags.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Fintype.BigOperators

/-!
Product terms with inserted constants. The induction is on the size of the
permutation domain, with a second induction on unequal pairs of input values.
-/

namespace Ramsey.Products

open Equiv
open scoped Classical

variable {B I J : Type} [Group B]

/-- At least one variable is used. Only fixed constants may contain inverses. -/
inductive Positive (I B : Type) [Group B] : ((I → B) → B) → Prop
  | var (i : I) : Positive I B (fun z => z i)
  | left (c : B) {U} : Positive I B U → Positive I B (fun z => c * U z)
  | right {U} : Positive I B U → (c : B) → Positive I B (fun z => U z * c)
  | mul {U V} : Positive I B U → Positive I B V → Positive I B (fun z => U z * V z)

def Weak (I B : Type) [Group B] (U : (I → B) → B) : Prop :=
  Positive I B U ∨ ∃ c, U = fun _ => c

lemma Positive.joinWeak {U V : (I → B) → B} (h : Positive I B U) (t : Weak I B V) :
    Positive I B (fun z => U z * V z) := by
  rcases t with ht | ⟨c, rfl⟩
  · exact h.mul ht
  · exact h.right c

lemma Positive.joinBefore {U V : (I → B) → B} (h : Positive I B V) (t : Weak I B U) :
    Positive I B (fun z => U z * V z) := by
  rcases t with ht | ⟨c, rfl⟩
  · exact ht.mul h
  · exact h.left c

lemma Weak.mul {U V : (I → B) → B} (h : Weak I B U) (t : Weak I B V) :
    Weak I B (fun z => U z * V z) := by
  rcases h with hu | ⟨c, rfl⟩
  · exact Or.inl (hu.joinWeak t)
  rcases t with hv | ⟨d, rfl⟩
  · exact Or.inl (hv.left c)
  exact Or.inr ⟨c * d, rfl⟩

lemma Positive.comp {U : (I → B) → B} (h : Positive I B U)
    (F : (J → B) → I → B) (hf : ∀ i, Positive J B (fun z => F z i)) :
    Positive J B (fun z => U (F z)) := by
  induction h with
  | var i => exact hf i
  | left c _ ih => exact ih.left c
  | right _ c ih => exact ih.right c
  | mul _ _ ih ik => exact ih.mul ik

lemma Positive.weakComp {U : (I → B) → B} (h : Positive I B U)
    (F : (J → B) → I → B) (hf : ∀ i, Weak J B (fun z => F z i)) :
    Weak J B (fun z => U (F z)) := by
  induction h with
  | var i => exact hf i
  | left c _ ih => exact Weak.mul (Or.inr ⟨c, rfl⟩) ih
  | right _ c ih => exact Weak.mul ih (Or.inr ⟨c, rfl⟩)
  | mul _ _ ih ik => exact ih.mul ik

/-- The right regular action, expressed on lists of evaluations. -/
def Regular (I B : Type) [Group B] : Prop :=
  ∀ f : Perm I → B, ∃ U, Positive (Perm I) B U ∧
    ∀ p : Perm I, U (fun q => f (p * q)) = U f

lemma simultaneously (h : Regular I B) (s : Finset (Perm I → B)) :
    ∃ U, Positive (Perm I) B U ∧
      ∀ f ∈ s, ∀ p : Perm I, U (fun q => f (p * q)) = U f := by
  induction s using Finset.induction_on with
  | empty => exact ⟨_, .var 1, by simp⟩
  | @insert a s _ ih =>
    obtain ⟨U, hu, he⟩ := ih
    obtain ⟨V, hv, ha⟩ := h (fun p => U (fun q => a (p * q)))
    let T := fun (z : Perm I → B) (p : Perm I) => U (fun q => z (p * q))
    refine ⟨_, hv.comp T (fun p => hu.comp (fun z q => z (p * q)) (fun q => .var _)), ?_⟩
    intro f hf p
    rcases Finset.mem_insert.mp hf with rfl | hf
    · simpa only [T, mul_assoc] using ha p
    · apply congrArg V
      funext r
      change U (fun q => f (p * (r * q))) = U (fun q => f (r * q))
      simp only [← mul_assoc, he f hf]

/-- Equalize all value functions of the small group needed in a larger table. -/
lemma onSubgroup [Fintype I] (h : Regular J B) (g : Perm J →* Perm I)
    (f : Perm I → B) :
    ∃ U, Positive (Perm J) B U ∧
    ∀ (p : Perm I) (r : Perm J),
      U (fun q => f (p * g r * g q)) = U (fun q => f (p * g q)) := by
  let L := fun (p : Perm I) (q : Perm J) => f (p * g q)
  obtain ⟨U, hu, hh⟩ := simultaneously h (Finset.univ.image L)
  refine ⟨U, hu, ?_⟩
  intro p r
  simpa only [L, map_mul, mul_assoc] using
    hh (L p) (Finset.mem_image_of_mem L (Finset.mem_univ p)) r

lemma throughPoint (a : I) (p q : Perm I) (hp : p a = q a) :
    ∃ r : Perm {i : I // i ≠ a}, p * Perm.ofSubtype r = q := by
  let t := p⁻¹ * q
  have ht : t a = a := by simp [t, ← hp]
  have h₁ : ∀ x, t x ≠ a ↔ x ≠ a := by
    intro x
    exact not_congr ((congrArg (fun y => t x = y) ht.symm).to_iff.trans t.injective.eq_iff)
  have h₂ : ∀ x, t x ≠ x → x ≠ a := by
    rintro x hx rfl
    exact hx ht
  exact ⟨t.subtypePerm h₁, by rw [Perm.ofSubtype_subtypePerm h₁ h₂]; simp [t]⟩

end Ramsey.Products

namespace Ramsey.Products

open Equiv
open scoped Classical

variable {B I : Type} [Group B] [Fintype I]

omit [Group B] [Fintype I] in
lemma sameAtPoint (w : I → B) (a : I) (G : Perm I → B)
    (step : ∀ (p : Perm I) (r : Perm {i : I // i ≠ a}), G (p * Perm.ofSubtype r) = G p)
    (consistent : ∀ p q : Perm I, (∀ i, w (p i) = w (q i)) → G p = G q)
    (p q : Perm I) (h : w (p a) = w (q a)) : G p = G q := by
  let t : Perm I := swap (p a) (q a)
  have he : ∀ x, w (t x) = w x := by
    intro x
    by_cases h₁ : x = p a
    · rw [h₁]; simp [t, h]
    by_cases h₂ : x = q a
    · rw [h₂]; simp [t, h]
    simp [t, swap_apply_of_ne_of_ne h₁ h₂]
  obtain ⟨r, hr⟩ := throughPoint a p (t * q) (by simp [t])
  calc
    _ = G (p * Perm.ofSubtype r) := (step p r).symm
    _ = G (t * q) := congrArg G hr
    _ = _ := consistent _ _ (fun i => he (q i))

/-- The selected coordinate b is never sent to the omitted position a. -/
lemma merge (w : I → B) (a b : I) (hab : w a ≠ w b)
    (h : Regular {i : I // i ≠ a} B) :
    ∃ (R : (I → B) → I → B), (∀ j, Positive I B (fun z => R z j)) ∧
      (∀ (p : Perm I) j, R (fun i => w (p i)) j = R w (p j)) ∧
      (∀ i j, w i = w j → R w i = R w j) ∧ R w a = R w b := by
  let J := {i : I // i ≠ a}
  let g : Perm J →* Perm I := Perm.ofSubtype
  have hba : b ≠ a := by rintro rfl; exact hab rfl
  have hg (q : Perm J) : g q b ≠ a := by
    have hh : g q a = a := Perm.ofSubtype_apply_of_not_mem q (not_not.mpr rfl)
    exact fun he => hba ((g q).injective (he.trans hh.symm))
  obtain ⟨U, hu, hs⟩ := onSubgroup h g (fun p => w (p b))
  let G := fun (z : I → B) => U (fun q => z (g q b))
  have hgpos : Positive I B G := hu.comp (fun z q => z (g q b)) (fun _ => .var _)
  have hc : ∀ p q : Perm I, w (p a) = w (q a) →
         G (fun i => w (p i)) = G (fun i => w (q i)) := by
    apply sameAtPoint w a (fun p => G (fun i => w (p i))) hs
    exact fun p q he => congrArg G (funext he)
  let L := fun (z : I → B) (j : I) => G (fun i => z (swap a j i))
  let D := fun (x : B) => G (fun i => if i = b then x else w i)
  have hda : D (w a) = L w b := by
    apply congrArg U
    funext q
    by_cases hb : g q b = b
    · simp [hb]
    simp [hb, swap_apply_of_ne_of_ne (hg q) hb]
  have hdb : D (w b) = L w a := by
    simp only [D, L, swap_self, Equiv.refl_apply]
    have hfun : (fun i => if i = b then w b else w i) = w := by
      funext i
      by_cases he : i = b <;> simp [he]
    rw [hfun]
  let R := fun (z : I → B) (j : I) => L z j * (L w a)⁻¹ * D (z j)
  refine ⟨R, ?_, ?_, ?_, ?_⟩
  · intro j
    have hl := hgpos.comp (fun z i => z (swap a j i)) (fun _ => .var _)
    apply (hl.right (L w a)⁻¹).joinWeak
    apply hgpos.weakComp (fun z i => if i = b then z j else w i)
    intro i
    by_cases hi : i = b
    · simp only [hi, ↓reduceIte]
      exact Or.inl (.var _)
    simp only [hi, ↓reduceIte]
    exact Or.inr ⟨_, rfl⟩
  · intro p j
    have hh : L (fun i => w (p i)) j = L w (p j) :=
      hc (p * swap a j) (swap a (p j)) (by simp)
    exact congrArg (fun y => y * (L w a)⁻¹ * D (w (p j))) hh
  · intro i j he
    have hh : L w i = L w j := hc (swap a i) (swap a j) (by simpa using he)
    simp only [R, hh, he]
  · simp [R, hda, hdb, mul_assoc]

end Ramsey.Products

namespace Ramsey.Products

open Equiv
open scoped Classical

variable {B I : Type} [Group B] [Fintype I]

noncomputable def defects (w : I → B) : Finset (I × I) :=
  Finset.univ.filter (fun ij => w ij.1 ≠ w ij.2)

lemma template [Nonempty I] (hs : ∀ a : I, Regular {i : I // i ≠ a} B)
    (w : I → B) : ∃ T, Positive I B T ∧ ∀ p : Perm I, T (fun j => w (p j)) = T w := by
  by_cases hh : ∃ a b, w a ≠ w b
  · obtain ⟨a, b, hab⟩ := hh
    obtain ⟨R, hp, he, hc, hm⟩ := merge w a b hab (hs a)
    have hlt : (defects (R w)).card < (defects w).card := by
      apply Finset.card_lt_card
      constructor
      · intro ij hij
        simp only [defects, Finset.mem_filter, Finset.mem_univ, true_and] at *
        exact fun h => hij (hc _ _ h)
      · intro h
        have h₁ : (a,b) ∈ defects w := by simp [defects, hab]
        have h₂ := h h₁
        simp [defects, hm] at h₂
    obtain ⟨T, ht, ht'⟩ := template hs (R w)
    refine ⟨_, ht.comp R hp, ?_⟩
    intro p
    rw [funext (he p)]
    exact ht' p
  · push Not at hh
    let a := Classical.arbitrary I
    exact ⟨_, .var a, fun p => hh (p a) a⟩
termination_by (defects w).card

lemma regularStep [Nonempty I] (hs : ∀ a : I, Regular {i : I // i ≠ a} B) :
    Regular I B := by
  intro f
  let a := Classical.arbitrary I
  let J := {i : I // i ≠ a}
  let g : Perm J →* Perm I := Perm.ofSubtype
  obtain ⟨U, hu, he⟩ := onSubgroup (hs a) g f
  let V := fun (z : Perm I → B) (j : I) => U (fun q => z (swap a j * g q))
  have hv : ∀ j, Positive (Perm I) B (fun z => V z j) :=
    fun j => hu.comp (fun z q => z (swap a j * g q)) (fun _ => .var _)
  obtain ⟨T, ht, ht'⟩ := template hs (V f)
  refine ⟨_, ht.comp V hv, ?_⟩
  intro p
  have hh : V (fun q => f (p * q)) = fun j => V f (p j) := by
    funext j
    obtain ⟨r, hr⟩ := throughPoint a (swap a (p j)) (p * swap a j) (by simp)
    have h := he (swap a (p j)) r
    change U (fun q => f (swap a (p j) * g r * g q)) = _ at h
    change swap a (p j) * g r = _ at hr
    rw [hr] at h
    simpa only [V, mul_assoc] using h
  rw [hh]
  exact ht' p

lemma regularAll (I B : Type) [Fintype I] [Group B] : Regular I B := by
  by_cases h : Nonempty I
  · apply regularStep
    intro a
    have hlt : Fintype.card {i : I // i ≠ a} < Fintype.card I :=
      Fintype.card_subtype_lt (x := a) (not_not.mpr rfl)
    exact regularAll {i : I // i ≠ a} B
  · intro f
    refine ⟨_, .var 1, ?_⟩
    intro p
    have he : p * (1 : Perm I) = 1 := by
      ext i
      exact False.elim (h ⟨i⟩)
    exact congrArg f he
termination_by Fintype.card I

theorem equalize [Nonempty I] (w : I → B) :
    ∃ T, Positive I B T ∧ ∀ p : Perm I, T (fun j => w (p j)) = T w :=
  template (fun _ => regularAll _ _) w

#print axioms equalize

end Ramsey.Products

namespace Ramsey.Products

open Equiv
open scoped Classical

variable {B I J : Type} [Group B] [Fintype I]

omit [Fintype I] in
lemma Positive.post {T : (I → B) → B} (ht : Positive I B T)
    {C : Type} [Group C] (f : B →* C) (x y : I → B) (h : ∀ i, f (x i) = f (y i)) :
    f (T x) = f (T y) := by
  induction ht with
  | var i => exact h i
  | left c _ ih => simp only [map_mul, ih]
  | right _ c ih => simp only [map_mul, ih]
  | mul _ _ ih ik => simp only [map_mul, ih, ik]

lemma Positive.linear {T : (I → B) → B} (ht : Positive I B T) :
    ∃ k : I → ℕ, (∃ i, 0 < k i) ∧
      ∀ a : B → ℤ, (∀ x y, a (x*y) = a x + a y) →
        ∀ x y : I → B, a (T x) - a (T y) = ∑ i, (k i : ℤ) * (a (x i) - a (y i)) := by
  induction ht with
  | var i =>
    refine ⟨fun j => if i = j then 1 else 0, ⟨i, by simp⟩, ?_⟩
    intro a _ x y
    simp [ite_mul]
  | left c _ ih =>
    obtain ⟨k, hk, he⟩ := ih
    refine ⟨k, hk, ?_⟩
    intro a ha x y
    rw [ha, ha, add_sub_add_left_eq_sub, he a ha]
  | right _ c ih =>
    obtain ⟨k, hk, he⟩ := ih
    refine ⟨k, hk, ?_⟩
    intro a ha x y
    rw [ha, ha, add_sub_add_right_eq_sub, he a ha]
  | mul _ _ ih ik =>
    obtain ⟨k, ⟨i, hi⟩, he⟩ := ih
    obtain ⟨l, _, hl⟩ := ik
    refine ⟨fun j => k j + l j, ⟨i, lt_of_lt_of_le hi (Nat.le_add_right _ _)⟩, ?_⟩
    intro a ha x y
    simp only [ha, Nat.cast_add, add_mul, Finset.sum_add_distrib, ← he a ha, ← hl a ha]
    omega

def weight {E : Type} (f : E → ℤ) (w : FreeGroup E) : ℤ :=
  (FreeGroup.lift (fun e => Multiplicative.ofAdd (f e)) w).toAdd

variable {E : Type}

@[simp] lemma weightOf (f : E → ℤ) (e : E) : weight f (.of e) = f e := by
  simp [weight]

@[simp] lemma weightMul (f : E → ℤ) (x y : FreeGroup E) :
    weight f (x*y) = weight f x + weight f y := by
  simp [weight]

@[simp] lemma weightInv (f : E → ℤ) (x : FreeGroup E) :
    weight f x⁻¹ = -weight f x := by
  simp [weight]

/-- Lift paired positive and negative lists. Tag the negative list by distinct
indices so that the action of swaps forces uniform variable multiplicities. -/
theorem liftMatched [Nonempty I] {S : Type} {X : S → Type}
    (p : ∀ s, E → X s) (u v : I → E)
    (matchings : ∀ s, ∃ σ : Perm I, ∀ i, p s (u i) = p s (v (σ i))) :
    ∃ (d : ℕ) (w : FreeGroup E), 0 < d ∧
      (∀ s, FreeGroup.lift (fun e => FreeGroup.of (p s e)) w = 1) ∧
      ∀ f : E → ℤ, weight f w = (d : ℤ) * ∑ i, (f (u i) - f (v i)) := by
  let V : I → FreeGroup (E ⊕ I) := fun i => .of (.inr i)
  let U : I → FreeGroup (E ⊕ I) := fun i => .of (.inl (u i))
  let erase : FreeGroup (E ⊕ I) →* FreeGroup E :=
    FreeGroup.lift (Sum.elim FreeGroup.of (fun i => FreeGroup.of (v i)))
  obtain ⟨T, ht, he⟩ := equalize V
  obtain ⟨k, ⟨a, ha⟩, hk⟩ := ht.linear
  have hc (j : I) : k j = k a := by
    let f : E ⊕ I → ℤ := Sum.elim (fun _ => 0) (fun i => if i = a then 1 else 0)
    have h := hk (weight f) (weightMul f) (fun i => V (swap a j i)) V
    rw [he (swap a j)] at h
    have hswap (i : I) : swap a j i = a ↔ i = j := by
      rw [← (swap a j).injective.eq_iff, swap_apply_self, swap_apply_left]
    simp only [V, weightOf, f, Sum.elim_inr, hswap, mul_sub, mul_ite, mul_one, mul_zero,
      Finset.sum_sub_distrib, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte] at h
    omega
  refine ⟨k a, erase (T U * (T V)⁻¹), ha, ?_, ?_⟩
  · intro s
    obtain ⟨σ, hσ⟩ := matchings s
    let L := (FreeGroup.lift (fun e => FreeGroup.of (p s e))).comp erase
    have h₁ : L (T U) = L (T (fun i => V (σ i))) := by
      apply ht.post
      intro i
      simp [L, U, V, erase, hσ]
    rw [he σ] at h₁
    change L (T U * (T V)⁻¹) = 1
    rw [map_mul, map_inv, h₁, mul_inv_cancel]
  · intro f
    have h := hk (fun z => weight f (erase z)) (by simp) U V
    rw [map_mul, map_inv, weightMul, weightInv, ← sub_eq_add_neg, h]
    simp only [U, V, erase, FreeGroup.lift_apply_of, Sum.elim_inl, Sum.elim_inr, weightOf,
      hc, Finset.mul_sum]

#print axioms liftMatched

end Ramsey.Products

namespace Ramsey.Products

open Equiv
open scoped Classical

variable {E : Type} [Fintype E]

/-- Positions of positive copies, retaining the original clause label. -/
abbrev Copies (v : E → ℤ) := (e : E) × Fin (v e).toNat

lemma signedSum (v f : E → ℤ) :
    (∑ i : Copies v, f i.1) - (∑ j : Copies (-v), f j.1) = ∑ e, v e * f e := by
  rw [Fintype.sum_sigma, Fintype.sum_sigma, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro e _
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Pi.neg_apply,
    ← sub_mul, Int.toNat_sub_toNat_neg]

lemma matchSlot {A : Type} (p : E → A) (v : E → ℤ)
    (balance : ∀ a, (∑ e, if p e = a then v e else 0) = 0) :
    ∃ r : Copies v ≃ Copies (-v), ∀ i, p i.1 = p (r i).1 := by
  let f : Copies v → A := fun i => p i.1
  let g : Copies (-v) → A := fun j => p j.1
  have hc : ∀ a, Fintype.card {i // f i = a} = Fintype.card {j // g j = a} := by
    intro a
    have h := signedSum v (fun e => if p e = a then 1 else 0)
    simp only [mul_ite, mul_one, mul_zero, balance a, Finset.sum_boole] at h
    simp only [Fintype.card_subtype, f, g]
    exact Int.ofNat_inj.mp (sub_eq_zero.mp h)
  let r := fun a => Fintype.equivOfCardEq (hc a)
  exact ⟨Equiv.ofFiberEquiv r, fun i => (Equiv.ofFiberEquiv_map r i).symm⟩

/-- Rational free lifting, with integer weights on the output word.
All slot projections vanish in free groups. Testing f on individual letters
recovers every exponent, and the same d works for every test. -/
theorem liftBalanced {S : Type} [Nonempty S] {X : S → Type}
    (p : ∀ s, E → X s) (v : E → ℤ)
    (balance : ∀ s a, (∑ e, if p s e = a then v e else 0) = 0) :
    ∃ (d : ℕ) (w : FreeGroup E), 0 < d ∧
      (∀ s, FreeGroup.lift (fun e => FreeGroup.of (p s e)) w = 1) ∧
      ∀ f : E → ℤ, weight f w = (d : ℤ) * ∑ e, v e * f e := by
  choose r hr using fun s => matchSlot (p s) v (balance s)
  let t := r (Classical.arbitrary S)
  let u : Copies v → E := fun i => i.1
  let z : Copies v → E := fun i => (t i).1
  have he (f : E → ℤ) : (∑ i, (f (u i) - f (z i))) = ∑ e, v e * f e := by
    rw [Finset.sum_sub_distrib, ← signedSum v f, ← t.sum_comp (fun j => f j.1)]
  by_cases hn : Nonempty (Copies v)
  · have hm (s : S) : ∃ σ : Equiv.Perm (Copies v), ∀ i, p s (u i) = p s (z (σ i)) := by
      refine ⟨(r s).trans t.symm, ?_⟩
      intro i
      simpa only [u, z, Equiv.trans_apply, Equiv.apply_symm_apply] using hr s i
    obtain ⟨d, w, hd, hw, hf⟩ := liftMatched p u z hm
    exact ⟨d, w, hd, hw, fun f => (hf f).trans (congrArg (fun y => (d : ℤ)*y) (he f))⟩
  · have : IsEmpty (Copies v) := ⟨fun i => hn ⟨i⟩⟩
    refine ⟨1, 1, Nat.one_pos, by simp, ?_⟩
    intro f
    rw [← he f]
    simp [weight]

#print axioms liftBalanced
end Ramsey.Products

namespace Ramsey.Products

open scoped Classical
variable {E : Type}

lemma weightList (L : List (E × Bool)) (f : E → ℤ) :
    weight f (FreeGroup.mk L) =
    (L.map fun x => cond x.2 (f x.1) (-f x.1)).sum := by
  induction L with
  | nil => rfl
  | cons x L ih =>
    rcases x with ⟨e, b⟩
    change weight f (FreeGroup.mk [(e,b)] * FreeGroup.mk L) = _
    cases b <;> simp [FreeGroup.mk_eq_of, FreeGroup.mk_eq_inv_of, ih]

/-- A signed list in the exact form used by the perturbation argument.
A true bit means exponent +1 and a false bit means exponent -1. -/
theorem signedList [Fintype E] {S : Type} [Nonempty S] {X : S → Type}
    (p : ∀ s, E → X s) (v : E → ℤ)
    (balance : ∀ s a, (∑ e, if p s e = a then v e else 0) = 0) :
    ∃ (d : ℕ) (L : List (E × Bool)), 0 < d ∧
      (∀ s, (L.map fun x => cond x.2 (FreeGroup.of (p s x.1))
        (FreeGroup.of (p s x.1))⁻¹).prod = 1) ∧
      (L.map fun x => cond x.2 (1:ℤ) (-1)).sum = 0 ∧
      ∀ e : E, (L.map fun x => if x.1 = e then cond x.2 (1:ℤ) (-1) else 0).sum =
        (d : ℤ) * v e := by
  obtain ⟨d, w, hd, hw, hf⟩ := liftBalanced p v balance
  obtain ⟨L, rfl⟩ : ∃ L, FreeGroup.mk L = w := by
    obtain ⟨L⟩ := w
    exact ⟨L, rfl⟩
  refine ⟨d, L, hd, hw, ?_, ?_⟩
  · let s := Classical.arbitrary S
    let P := FreeGroup.lift (fun e => FreeGroup.of (p s e))
    let c := FreeGroup.lift (fun _ : X s => Multiplicative.ofAdd (1:ℤ))
    rw [← weightList L (fun _ => 1)]
    have he : c.comp P = FreeGroup.lift (fun _ : E => Multiplicative.ofAdd (1:ℤ)) := by
      ext e
      simp [P, c]
    unfold weight
    rw [← he, MonoidHom.comp_apply]
    have h₁ : P (FreeGroup.mk L) = 1 := hw s
    rw [h₁, map_one]
    rfl
  · intro e
    have h := hf (fun a => if a = e then 1 else 0)
    rw [weightList] at h
    simp only [mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte] at h
    rw [← h]
    apply congrArg List.sum
    apply List.map_congr_left
    intro x _
    by_cases h₁ : x.1 = e <;> cases h₂ : x.2 <;> simp [h₁]

#print axioms signedList
end Ramsey.Products
