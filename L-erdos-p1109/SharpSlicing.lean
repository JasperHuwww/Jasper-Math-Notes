import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Group.Action.Pointwise.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
The truncated convolution estimate (4) of sharp-slicing.md, including
the dependence on the largest fibre. The analytic rearrangement and
the recursive energy theorem are outside this file.
-/
namespace P1109.SharpSlicing
open Finset
open scoped Pointwise

variable {G H : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G]
  [AddCommGroup H] [DecidableEq H]

def rep (A B : Finset G) (x : G) : ℕ :=
  ∑ y : G, if y ∈ B ∧ x - y ∈ A then 1 else 0

def trunc (A B : Finset G) (t : ℕ) : ℕ :=
  ∑ x : G, min t (rep A B x)

lemma rep_le (A B : Finset G) (x : G) : rep A B x ≤ B.card := by
  calc
    _ ≤ ∑ y : G, if y ∈ B then 1 else 0 := by
      apply sum_le_sum
      intro y _
      by_cases hy : y ∈ B <;> by_cases hz : x-y ∈ A <;> simp [hy,hz]
    _ = _ := by simp

lemma rep_sum (A B : Finset G) : (∑ x : G, rep A B x) = A.card * B.card := by
  unfold rep
  rw [sum_comm]
  have hi (y : G) : (∑ x : G, if y ∈ B ∧ x - y ∈ A then 1 else 0) =
      if y ∈ B then A.card else 0 := by
    by_cases h : y ∈ B
    · simp only [h, true_and, ite_true]
      have he := Fintype.sum_equiv (Equiv.subRight y)
        (fun x : G => if x - y ∈ A then 1 else 0) (fun u => if u ∈ A then 1 else 0)
        (fun x => rfl)
      simpa using he
    · simp [h]
  simp_rw [hi]
  simp [mul_comm]

lemma rep_comm (A B : Finset G) (x : G) : rep A B x = rep B A x := by
  apply Fintype.sum_equiv (Equiv.subLeft x)
  intro y
  simp [and_comm]

lemma trunc_translate (A B : Finset G) (t : ℕ) (e : G) :
    trunc A (e +ᵥ B) t = trunc A B t := by
  apply Fintype.sum_equiv (Equiv.subRight e)
  intro x
  apply congrArg (min t)
  apply Fintype.sum_equiv (Equiv.subRight e)
  intro y
  have hm : y ∈ e +ᵥ B ↔ y - e ∈ B := by
    rw [mem_vadd_finset]
    change (∃ z ∈ B, e + z = y) ↔ _
    constructor
    · rintro ⟨z,hz,rfl⟩
      simpa using hz
    · exact fun hz => ⟨y - e,hz,by simp⟩
  simp [hm]

lemma dyson (A B : Finset G) (x : G) :
    rep A B x = rep (A ∪ B) (A ∩ B) x + rep (A \ B) (B \ A) x := by
  have h : rep A B x = rep A (A ∩ B) x + rep (A ∩ B) (B \ A) x +
      rep (A \ B) (B \ A) x := by
    unfold rep
    rw [← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro y _
    by_cases h1 : y ∈ A <;> by_cases h2 : y ∈ B <;>
      by_cases h3 : x-y ∈ A <;> by_cases h4 : x-y ∈ B <;> simp [h1,h2,h3,h4]
  rw [h, rep_comm (A ∩ B) (B \ A)]
  apply congrArg (· + rep (A \ B) (B \ A) x)
  unfold rep
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro y _
  by_cases h1 : x-y ∈ A <;> by_cases h2 : x-y ∈ B <;> simp [h1,h2]

def Cap (π : G →+ H) (h : ℕ) (B : Finset G) : Prop :=
  ∀ c : H, (B.filter fun x => π x = c).card ≤ h

omit [Fintype G] [DecidableEq G] in
lemma Cap.sub {π : G →+ H} {h : ℕ} {B C : Finset G} (hc : Cap π h B)
    (hs : C ⊆ B) : Cap π h C := by
  intro c
  exact le_trans (card_le_card (filter_subset_filter _ hs)) (hc c)

omit [Fintype G] in
lemma Cap.shift {π : G →+ H} {h : ℕ} {B : Finset G} (hc : Cap π h B)
    (e : G) : Cap π h (e +ᵥ B) := by
  intro c
  have sub : ((e +ᵥ B).filter fun x => π x = c) ⊆
      e +ᵥ (B.filter fun y => π y = c - π e) := by
    intro x hx
    obtain ⟨hx,hp⟩ := mem_filter.mp hx
    obtain ⟨y,hy,rfl⟩ := mem_vadd_finset.mp hx
    refine mem_vadd_finset.mpr ⟨y,mem_filter.mpr ⟨hy,?_⟩,rfl⟩
    change π (e + y) = c at hp
    rw [map_add] at hp
    rw [← hp, add_sub_cancel_left]
  exact (card_le_card sub).trans ((card_vadd_finset e _).le.trans (hc _))

/-- Partial overlap from a generating difference. -/
lemma partial_overlap {π : G →+ H} {h : ℕ} {A B : Finset G}
    (gen : ∀ d : G, π d ≠ 0 → ∀ y : G, ∃ n : ℕ, n • d = y)
    (hc : Cap π h B) (big : h < B.card)
    (ha : A.Nonempty) (small : A.card < Fintype.card G) :
    ∃ e : G, 0 < (A ∩ (e +ᵥ B)).card ∧ (A ∩ (e +ᵥ B)).card < B.card := by
  obtain ⟨b,hb⟩ := card_pos.mp (Nat.zero_lt_of_lt big)
  obtain ⟨c,hcB,hne⟩ : ∃ c ∈ B, π c ≠ π b := by
    by_contra! hsame
    have eq : B.filter (fun x => π x = π b) = B := filter_true_of_mem hsame
    have ht := hc (π b)
    rw [eq] at ht
    omega
  by_contra! hn
  have move (x : G) (hx : x ∈ A) : x + (c - b) ∈ A := by
    let e := x - b
    have hxB : x ∈ e +ᵥ B := mem_vadd_finset.mpr ⟨b,hb,sub_add_cancel x b⟩
    have hp := card_pos.mpr (show (A ∩ (e +ᵥ B)).Nonempty from
      ⟨x,mem_inter.mpr ⟨hx,hxB⟩⟩)
    have he : A ∩ (e +ᵥ B) = e +ᵥ B :=
      eq_of_subset_of_card_le inter_subset_right (by rw [card_vadd_finset]; exact hn e hp)
    have hm : x + (c - b) ∈ e +ᵥ B :=
      mem_vadd_finset.mpr ⟨c,hcB,by change x - b + c = _; rw [sub_eq_add_neg,sub_eq_add_neg,add_assoc,add_comm (-b)]⟩
    rw [← he] at hm
    exact (mem_inter.mp hm).1
  obtain ⟨a,ha⟩ := ha
  have hit (n : ℕ) : a + n • (c - b) ∈ A := by
    induction n with
    | zero => simpa
    | succ n ih => rw [succ_nsmul, ← add_assoc]; exact move _ ih
  have full : A = univ := by
    apply eq_univ_of_forall
    intro x
    obtain ⟨n,hg⟩ := gen (c - b) (by rw [map_sub]; exact sub_ne_zero.mpr hne) (x - a)
    simpa [hg] using hit n
  rw [full,card_univ] at small
  omega

lemma easy_trunc {A B : Finset G} {t : ℕ} (ht : t ≤ B.card) :
    t*A.card ≤ trunc A B t := by
  by_cases hb : B.card = 0
  · have : t = 0 := by omega
    simp [this]
  apply le_of_mul_le_mul_right _ (Nat.pos_of_ne_zero hb)
  rw [mul_assoc, ← rep_sum, trunc, sum_mul, mul_sum]
  apply sum_le_sum
  intro x _
  rcases le_total t (rep A B x) with hx|hx
  · rw [min_eq_left hx]
    exact Nat.mul_le_mul_left _ (rep_le _ _ _)
  · rw [min_eq_right hx, mul_comm t]
    exact Nat.mul_le_mul_left _ ht

lemma low_split {A B : Finset G} {t : ℕ} (hu : (A ∩ B).card < t) :
    (A ∪ B).card * (A ∩ B).card +
      trunc (A \ B) (B \ A) (t - (A ∩ B).card) ≤ trunc A B t := by
  rw [← rep_sum, trunc, trunc, ← sum_add_distrib]
  apply sum_le_sum
  intro x _
  rw [dyson A B x]
  have hb := rep_le (A ∪ B) (A ∩ B) x
  omega

/-- Arithmetic in the branch with overlap smaller than the truncation level. -/
lemma low_arithmetic {a b d f s u t h q : ℕ} (h1 : d + u = a)
    (h2 : f + u = b) (h3 : s + u = a+b)
    (ht : u < t) (hs : s ≤ q) :
    t * min q (a+b-t-h) ≤ s*u + (t-u)*min q (d+f-(t-u)-h) := by
  let v := min q (a+b-t-h)
  let w := min q (d+f-(t-u)-h)
  have h4 : v ≤ w+u := by unfold v w; omega
  have h5 : v+(t-u) ≤ s ∨ v = 0 := by unfold v; omega
  change t*v ≤ s*u + (t-u)*w
  rcases h5 with h5|h5
  · have hh := Nat.mul_le_mul_right u h5
    have hg := Nat.mul_le_mul_right (t-u) h4
    have tt : t = t-u+u := by omega
    calc
      _ = ((t-u)+u)*v := congrArg (· * v) tt
      _ ≤ _ := by nlinarith only [hh,hg]
  · simp [h5]

theorem truncated_bound {π : G →+ H} {h : ℕ}
    (gen : ∀ d : G, π d ≠ 0 → ∀ y : G, ∃ n : ℕ, n • d = y)
    (A B : Finset G) (t : ℕ) (ha : t ≤ A.card) (hb : t ≤ B.card)
    (hc : Cap π h B) :
    t * min (Fintype.card G) (A.card + B.card - t - h) ≤ trunc A B t := by
  induction hn : B.card using Nat.strong_induction_on generalizing A B t with
  | ind m ih =>
    rw [← hn]
    by_cases h0 : t = 0
    · simp [h0]
    by_cases easy : min (Fintype.card G) (A.card + B.card - t - h) ≤ A.card
    · exact le_trans (Nat.mul_le_mul_left _ easy) (easy_trunc hb)
    obtain ⟨e,he,hu⟩ := partial_overlap (A := A) gen hc (by omega)
      (card_pos.mp (by omega)) (by omega)
    let T := e +ᵥ B
    have hT : T.card = B.card := card_vadd_finset _ _
    have hcap : Cap π h T := hc.shift _
    have hU := card_union_add_card_inter A T
    have hD := card_sdiff_add_card_inter A T
    have hF := card_sdiff_add_card_inter T A
    rw [inter_comm T A] at hF
    change 0 < (A ∩ T).card at he
    change (A ∩ T).card < B.card at hu
    rw [← trunc_translate A B t e]
    change _ ≤ trunc A T t
    rcases le_or_gt t (A ∩ T).card with hi|hi
    · have hp := ih (A ∩ T).card (by omega) (A ∪ T) (A ∩ T) t
        (by omega) hi (hcap.sub inter_subset_right) rfl
      rw [hU,hT] at hp
      refine hp.trans ?_
      apply sum_le_sum
      intro x _
      rw [dyson A T x]
      omega
    · have hp := ih (T \ A).card (by omega) (A \ T) (T \ A) (t - (A ∩ T).card)
        (by omega) (by omega) (hcap.sub sdiff_subset) rfl
      rw [← hT]
      exact (low_arithmetic hD hF hU hi (card_le_univ _)).trans
        ((Nat.add_le_add_left hp _).trans (low_split hi))

variable (p : ℕ) [Fact p.Prime]

def red : ZMod (p^2) →+ ZMod p :=
  (ZMod.castHom (dvd_pow_self p (by decide : 2 ≠ 0)) (ZMod p)).toAddMonoidHom

lemma unit_generates (d : ZMod (p^2)) (hd : red p d ≠ 0)
    (y : ZMod (p^2)) : ∃ n : ℕ, n • d = y := by
  have hn : ¬ p ∣ d.val := by
    intro hp
    have hz : (d.val : ZMod p) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr hp
    apply hd
    change ZMod.castHom (dvd_pow_self p (by decide : 2 ≠ 0)) (ZMod p) d = 0
    rw [← ZMod.natCast_zmod_val d, map_natCast, hz]
  have hu : IsUnit d := by
    have hpr : p.Prime := Fact.out
    have hc := (hpr.coprime_iff_not_dvd.mpr hn).symm.pow_right 2
    simpa using (ZMod.isUnit_iff_coprime d.val (p^2)).mpr hc
  obtain ⟨a,ha⟩ := hu.exists_left_inv
  refine ⟨(y*a).val,?_⟩
  rw [nsmul_eq_mul, ZMod.natCast_zmod_val, mul_assoc, ha, mul_one]

/-- Equation (4) with a cap on each fibre modulo p. -/
theorem prime_square_trunc (A B : Finset (ZMod (p^2))) (t h : ℕ)
    (ha : t ≤ A.card) (hb : t ≤ B.card) (hc : Cap (red p) h B) :
    t * min (p^2) (A.card + B.card - t - h) ≤ trunc A B t := by
  simpa only [ZMod.card] using truncated_bound (unit_generates p) A B t ha hb hc

#print axioms prime_square_trunc
end P1109.SharpSlicing
