import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring
import Mathlib.Order.Interval.Finset.Nat

/- Recovering a word from its product and its affine offset. -/
namespace OrbitChain.Code

def offset : List ℕ → ℕ
  | [] => 0
  | a :: l => 1 + a * offset l

def Path (R : ℕ) : ℕ → List ℕ → ℕ → Prop
  | x, [], z => Nat.Coprime R x ∧ x = z
  | x, a :: l, z =>
      Nat.Coprime R x ∧ 2 ≤ a ∧ (∀ p : ℕ, p.Prime → p ∣ a → p ∣ R) ∧
        ∃ y, a*y ≡ x+1 [MOD R] ∧ Path R y l z

variable {R x z x' z' a D : ℕ} {l k : List ℕ}

theorem offset_append (l k : List ℕ) :
    offset (l ++ k) = offset l + l.prod * offset k := by
  induction l with
  | nil => simp [offset]
  | cons a l ih => simp only [List.cons_append, offset, ih, List.prod_cons]; ring

theorem Path.unit (h : Path R x l z) : Nat.Coprime R x := by
  cases l <;> rw [Path] at h <;> exact h.1

theorem Path.primes (h : Path R x l z) {p : ℕ} (hp : p.Prime) (hd : p ∣ l.prod) : p ∣ R := by
  induction l generalizing x with
  | nil => exact False.elim (hp.not_dvd_one (by simpa using hd))
  | cons a l ih =>
    rw [Path] at h
    obtain ⟨_,_,hh,y,_,hy⟩ := h
    rw [List.prod_cons, hp.dvd_mul] at hd
    exact hd.elim (hh p hp) (ih hy)

theorem Path.small (h : Path R x l z) : offset l < l.prod := by
  induction l generalizing x with
  | nil => simp [offset]
  | cons a l ih =>
    rw [Path] at h
    obtain ⟨_,ha,_,y,_,hy⟩ := h
    have hu := Nat.mul_le_mul_left a (show offset l + 1 ≤ l.prod from ih hy)
    rw [Nat.mul_add, Nat.mul_one] at hu
    rw [offset, List.prod_cons]
    omega

theorem Path.relation (h : Path R x l z) :
    l.prod * z ≡ x + offset l [MOD R] := by
  induction l generalizing x with
  | nil =>
    rw [Path] at h
    simp [offset, h.2, Nat.ModEq]
  | cons a l ih =>
    rw [Path] at h
    obtain ⟨_,_,_,y,he,hy⟩ := h
    rw [List.prod_cons, Nat.mul_assoc, offset, ← Nat.add_assoc]
    have hm := (ih hy).mul_left a
    rw [Nat.mul_add] at hm
    exact hm.trans (he.add_right _)

theorem Path.coprime (h : Path R x l z) : l.prod.Coprime (offset l) := by
  apply Nat.coprime_of_dvd
  intro p hp hd hc
  have hr := h.primes hp hd
  have hx := (h.relation.dvd_iff hr).mp (dvd_mul_of_dvd_left hd _)
  have he := Nat.Coprime.coprime_dvd_left hr h.unit
  exact hp.coprime_iff_not_dvd.mp he ((Nat.dvd_add_iff_left hc).mpr hx)

theorem Path.first (h : Path R x (a::l) z) :
    Nat.gcd (a::l).prod (offset (a::l)-1) = a := by
  rw [Path] at h
  obtain ⟨_,_,_,y,_,hy⟩ := h
  rw [List.prod_cons, offset, Nat.add_sub_cancel_left, Nat.gcd_mul_left,
    hy.coprime.gcd_eq_one, Nat.mul_one]

theorem decode (h : Path R x l z) (h' : Path R x' k z')
    (hd : l.prod = k.prod) (hc : offset l = offset k) : l = k := by
  induction l generalizing k x x' with
  | nil =>
    cases k with
    | nil => rfl
    | cons b k => simp [offset] at hc; omega
  | cons a l ih =>
    cases k with
    | nil => simp [offset] at hc
    | cons b k =>
      have he := h.first
      rw [hd, hc, h'.first] at he
      subst b
      rw [Path] at h h'
      obtain ⟨_,ha,_,y,_,hy⟩ := h
      obtain ⟨_,_,_,y',_,hy'⟩ := h'
      have hp : 0 < a := by omega
      rw [List.prod_cons, List.prod_cons] at hd
      rw [offset, offset] at hc
      exact congrArg (List.cons a) (ih hy hy' (Nat.mul_left_cancel hp hd)
        (Nat.mul_left_cancel hp (Nat.add_left_cancel hc)))

theorem word_bound (s : Finset (List ℕ))
    (h : ∀ l ∈ s, l.prod = D ∧ ∃ x z, Path R x l z) : s.card ≤ D := by
  have hinj : Set.InjOn offset (↑s : Set (List ℕ)) := by
    intro l hl k hk he
    obtain ⟨hd,x,z,hu⟩ := h l hl
    obtain ⟨hd',x',z',hv⟩ := h k hk
    exact decode hu hv (hd.trans hd'.symm) he
  have sub : s.image offset ⊆ Finset.range D := by
    intro c hc
    obtain ⟨l,hl,rfl⟩ := Finset.mem_image.mp hc
    obtain ⟨hd,x,z,hu⟩ := h _ hl
    exact Finset.mem_range.mpr (hu.small.trans_eq hd)
  simpa only [Finset.card_image_iff.mpr hinj, Finset.card_range] using Finset.card_le_card sub


theorem start_congruence (h : Path R x (l ++ k) z) :
    Nat.gcd R (l.prod * k.prod) ∣ x + offset l + l.prod * offset k := by
  have he := h.relation
  rw [List.prod_append, offset_append, ← Nat.add_assoc] at he
  exact (he.dvd_iff (Nat.gcd_dvd_left _ _)).mp (dvd_mul_of_dvd_left (Nat.gcd_dvd_right _ _) _)

theorem end_bound (hR : 0 < R) (s : Finset ℕ)
    (h : ∀ z ∈ s, z < R ∧ Path R x l z) : s.card ≤ Nat.gcd R l.prod := by
  let g := Nat.gcd R l.prod
  let m := R / g
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hR
  have hm : 0 < m := Nat.div_pos (Nat.le_of_dvd hR (Nat.gcd_dvd_left _ _)) hg
  have hinj : Set.InjOn (fun z => z / m) (↑s : Set ℕ) := by
    intro y hy z hz hq
    have hu := (h y hy).2.relation
    have hv := (h z hz).2.relation
    have he : y % m = z % m := Nat.ModEq.cancel_left_div_gcd hR (hu.trans hv.symm)
    change y/m = z/m at hq
    rw [← Nat.div_add_mod y m, ← Nat.div_add_mod z m, hq, he]
  have sub : s.image (fun z => z / m) ⊆ Finset.range g := by
    intro b hb
    obtain ⟨z,hz,rfl⟩ := Finset.mem_image.mp hb
    apply Finset.mem_range.mpr
    rw [Nat.div_lt_iff_lt_mul hm, show g*m = R from Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)]
    exact (h z hz).1
  simpa only [Finset.card_image_iff.mpr hinj, Finset.card_range] using Finset.card_le_card sub

#print axioms start_congruence
#print axioms end_bound
#print axioms word_bound
end OrbitChain.Code
