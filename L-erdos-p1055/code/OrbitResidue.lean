import OrbitBlock
import Mathlib.Data.Nat.Totient
import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Nat.ChineseRemainder

/- A direct injection suffices for the CRT upper bound. Only the free
   components at 3 and 5 have to be tracked individually. -/
namespace OrbitChain.Aggregate

noncomputable section

def modulus (P : Finset ℕ) : ℕ := ∏ p ∈ P, p
def units (P : Finset ℕ) : Finset ℕ :=
  (Finset.range (modulus P)).filter fun y => (modulus P).Coprime y
def active (P : Finset ℕ) (x : ℕ) : Finset ℕ :=
  (P.erase 2).filter fun p => p ∣ x+1
def other (P : Finset ℕ) (x : ℕ) : Finset ℕ :=
  ((active P x).erase 3).erase 5

def fiber (P : Finset ℕ) (x a : ℕ) : Finset ℕ :=
  (units P).filter fun y => a*y ≡ x+1 [MOD modulus P]

def weight (x : ℕ) : ℝ := value (flag 3 x) (flag 5 x)
def tag (p x y : ℕ) : ℕ := if p ∣ x+1 then y % p - 1 else 0
def tags (p x : ℕ) : Finset ℕ := Finset.range (if p ∣ x+1 then p-1 else 1)
def marked (p x a t : ℕ) : Bool :=
  if p ∣ x+1 then decide (t+2 = p) else decide (p ∣ x+1+a)

variable {P A : Finset ℕ} {x a y z p : ℕ}

theorem mem_units :
    y ∈ units P ↔ y < modulus P ∧ ∀ p ∈ P, Nat.Coprime p y := by
  rw [units, Finset.mem_filter, Finset.mem_range, modulus, Nat.coprime_prod_left_iff]

theorem active_sub : active P x ⊆ P := by
  intro q hq
  exact (Finset.mem_erase.mp (Finset.mem_filter.mp hq).1).2

theorem other_sub : other P x ⊆ P :=
  (Finset.erase_subset _ _).trans ((Finset.erase_subset _ _).trans active_sub)

theorem modulus_pos (hP : ∀ q ∈ P, Nat.Prime q) : 0 < modulus P :=
  Finset.prod_pos fun q hq => (hP q hq).pos

theorem unit_card (hP : ∀ q ∈ P, Nat.Prime q) :
    ((units P).card : ℝ) = choices P := by
  change ((Nat.totient (modulus P)):ℝ) = choices P
  induction P using Finset.induction_on with
  | empty => simp [modulus, choices]
  | @insert p P hnot ih =>
    have hp := hP p (Finset.mem_insert_self _ _)
    have hQ (q) (h : q ∈ P) := hP q (Finset.mem_insert_of_mem h)
    have hc : p.Coprime (modulus P) := by
      apply Nat.coprime_prod_right_iff.mpr
      intro q hq
      exact (Nat.coprime_primes hp (hQ q hq)).mpr (by rintro rfl; contradiction)
    rw [show modulus (insert p P) = p * modulus P from Finset.prod_insert hnot,
        Nat.totient_mul hc, Nat.totient_prime hp, Nat.cast_mul, ih hQ,
        Nat.cast_sub hp.one_lt.le, Nat.cast_one, show choices (insert p P) = ((p:ℝ)-1) * choices P from Finset.prod_insert hnot]

theorem mod_all (hP : ∀ q ∈ P, Nat.Prime q) (h : ∀ q ∈ P, y ≡ z [MOD q]) :
    y ≡ z [MOD modulus P] := by
  induction P using Finset.induction_on with
  | empty => simp [modulus, Nat.ModEq, Nat.mod_one]
  | @insert p P hnot ih =>
    have hp := hP p (Finset.mem_insert_self _ _)
    have hQ (q) (hq : q ∈ P) := hP q (Finset.mem_insert_of_mem hq)
    have hc : p.Coprime (modulus P) := by
      apply Nat.coprime_prod_right_iff.mpr
      intro q hq
      exact (Nat.coprime_primes hp (hQ q hq)).mpr (by rintro rfl; contradiction)
    rw [show modulus (insert p P) = p * modulus P from Finset.prod_insert hnot]
    exact (Nat.modEq_and_modEq_iff_modEq_mul hc).mp
      ⟨h p (Finset.mem_insert_self _ _), ih hQ (fun q hq => h q (Finset.mem_insert_of_mem hq))⟩

theorem local_eq (hp : p ∈ P) (hy : y ∈ fiber P x a) : a*y ≡ x+1 [MOD p] :=
  Nat.ModEq.of_dvd (Finset.dvd_prod_of_mem (fun q => q) hp) (Finset.mem_filter.mp hy).2

theorem unit_ndvd (hp : p ∈ P) (hq : p.Prime) (hy : y ∈ fiber P x a) : ¬ p ∣ y :=
  hq.coprime_iff_not_dvd.mp ((mem_units.mp (Finset.mem_filter.mp hy).1).2 _ hp)

theorem tag_mem (hp : p ∈ P) (hq : p.Prime) (hy : y ∈ fiber P x a) :
    tag p x y ∈ tags p x := by
  have hn := unit_ndvd hp hq hy
  rw [Nat.dvd_iff_mod_eq_zero] at hn
  have := Nat.mod_lt y hq.pos
  simp only [tags, tag, Finset.mem_range]
  split <;> omega

theorem tag_marked (hp : p ∈ P) (hq : p.Prime) (hy : y ∈ fiber P x a) :
    marked p x a (tag p x y) = flag p y := by
  unfold marked tag flag
  split
  next h =>
    simp only [decide_eq_decide]
    have hn := unit_ndvd hp hq hy
    rw [Nat.dvd_iff_mod_eq_zero] at hn
    have hu := Nat.mod_lt y hq.pos
    have hm := ((Nat.mod_modEq y p).add_right 1).dvd_iff (dvd_refl p)
    rw [← hm]
    constructor
    · intro he
      rw [show y%p + 1 = p by omega]
    · intro hd
      have := Nat.le_of_dvd (by omega : 0 < y%p+1) hd
      omega
  next h =>
    have he := local_eq hp hy
    have hn : ¬ p ∣ a := fun hd => h ((he.dvd_iff (dvd_refl p)).mp (dvd_mul_of_dvd_left hd _))
    have hu : p ∣ a*(y+1) ↔ p ∣ x+1+a := by
      rw [Nat.mul_add, Nat.mul_one]
      exact (he.add_right a).dvd_iff (dvd_refl p)
    rw [hq.dvd_mul, or_iff_right hn] at hu
    exact decide_eq_decide.mpr hu.symm

abbrev Code := ℕ × ℕ × ℕ

def encode (P : Finset ℕ) (x y : ℕ) : Code :=
  (y % modulus (other P x), tag 3 x y, tag 5 x y)

def codes (P : Finset ℕ) (x : ℕ) : Finset Code :=
  (units (other P x)) ×ˢ ((tags 3 x) ×ˢ (tags 5 x))

theorem encode_mem (hP : ∀ q ∈ P, Nat.Prime q) (h3 : 3 ∈ P) (h5 : 5 ∈ P)
    (hy : y ∈ fiber P x a) : encode P x y ∈ codes P x := by
  have hQ : ∀ q ∈ other P x, Nat.Prime q := fun q hq => hP _ (other_sub hq)
  refine Finset.mem_product.mpr ⟨mem_units.mpr ⟨Nat.mod_lt _ (modulus_pos hQ),?_⟩,
    Finset.mem_product.mpr ⟨tag_mem h3 (hP _ h3) hy, tag_mem h5 (hP _ h5) hy⟩⟩
  intro q hq
  have hd : q ∣ modulus (other P x) := Finset.dvd_prod_of_mem (fun p => p) hq
  exact (hQ q hq).coprime_iff_not_dvd.mpr fun h =>
    unit_ndvd (other_sub hq) (hQ _ hq) hy (((Nat.mod_modEq y _).dvd_iff hd).mp h)

theorem tag_inj (hp : p ∈ P) (hq : p.Prime) (ha : p ∣ x+1)
    (hy : y ∈ fiber P x a) (hz : z ∈ fiber P x a)
    (ht : tag p x y = tag p x z) : y ≡ z [MOD p] := by
  have h1 := unit_ndvd hp hq hy
  have h2 := unit_ndvd hp hq hz
  simp only [tag, ha, ↓reduceIte] at ht
  rw [Nat.dvd_iff_mod_eq_zero] at h1 h2
  unfold Nat.ModEq
  omega

theorem encode_inj (hP : ∀ q ∈ P, Nat.Prime q) :
    Set.InjOn (encode P x) (↑(fiber P x a) : Set ℕ) := by
  intro y hy z hz h
  have hu := (mem_units.mp (Finset.mem_filter.mp hy).1).1
  have hv := (mem_units.mp (Finset.mem_filter.mp hz).1).1
  simp only [encode, Prod.mk.injEq] at h
  refine Nat.ModEq.eq_of_lt_of_lt (mod_all hP ?_) hu hv
  intro q hq
  have hp := hP _ hq
  by_cases hact : q ∣ x+1
  · by_cases h2 : q = 2
    · subst q
      have h1 := unit_ndvd hq hp hy
      have h2 := unit_ndvd hq hp hz
      unfold Nat.ModEq
      omega
    by_cases h3 : q = 3
    · subst q; exact tag_inj hq hp hact hy hz h.2.1
    by_cases h5 : q = 5
    · subst q; exact tag_inj hq hp hact hy hz h.2.2
    have hm : q ∈ other P x := by simp [other, active, h2, h3, h5, hq, hact]
    exact Nat.ModEq.of_dvd (Finset.dvd_prod_of_mem (fun q => q) hm)
      (show y ≡ z [MOD modulus (other P x)] from h.1)
  · have he := local_eq hq hy
    have hn : ¬ q ∣ a := fun hd => hact ((he.dvd_iff (dvd_refl q)).mp (dvd_mul_of_dvd_left hd _))
    exact Nat.ModEq.cancel_left_of_coprime (hp.coprime_iff_not_dvd.mpr hn)
      (he.trans (local_eq hq hz).symm)

def payoff (x a : ℕ) (c : Code) : ℝ :=
  value (marked 3 x a c.2.1) (marked 5 x a c.2.2)

theorem weight_range (x : ℕ) : 0.87 ≤ weight x ∧ weight x ≤ 1 := value_range _ _

theorem fiber_codes (hP : ∀ q ∈ P, Nat.Prime q) (h3 : 3 ∈ P) (h5 : 5 ∈ P) :
    ∑ y ∈ fiber P x a, weight y ≤ ∑ c ∈ codes P x, payoff x a c := by
  refine Finset.sum_le_sum_of_injOn _ (encode_inj hP) ?_ ?_ ?_
  · intro c hc
    obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp hc
    exact encode_mem hP h3 h5 hy
  · intro y hy
    simp only [payoff, encode, tag_marked h3 (hP _ h3) hy, tag_marked h5 (hP _ h5) hy,
      weight, le_refl]
  · intro c _ _
    exact le_trans (by norm_num : (0:ℝ) ≤ 0.87) (value_range _ _).1

theorem active_three (h3 : 3 ∈ P) : 3 ∈ active P x ↔ 3 ∣ x+1 := by
  simp [active, h3]
theorem active_five (h5 : 5 ∈ P) : 5 ∈ active P x ↔ 5 ∣ x+1 := by
  simp [active, h5]

theorem split_prod {M : Type} [CommMonoid M] (f : ℕ → M) (h3 : 3 ∈ P) (h5 : 5 ∈ P) :
    (∏ p ∈ active P x, f p) =
      (∏ p ∈ other P x, f p) * (if flag 5 x then f 5 else 1) * (if flag 3 x then f 3 else 1) := by
  have split_one (A : Finset ℕ) (p : ℕ) (hp : p ∈ A ↔ p ∣ x+1) :
      (∏ q ∈ A, f q) = (∏ q ∈ A.erase p, f q) * (if flag p x then f p else 1) := by
    by_cases h : p ∈ A
    · simp [flag, hp.mp h, Finset.prod_erase_mul _ _ h]
    · simp [flag, mt hp.mpr h, Finset.erase_eq_of_notMem h]
  rw [split_one _ _ (active_three h3), split_one ((active P x).erase 3) 5
    (by simp [active_five h5])]
  rfl

theorem tag_sum (x a : ℕ) :
    (∑ t ∈ (tags 3 x) ×ˢ (tags 5 x), value (marked 3 x a t.1) (marked 5 x a t.2)) =
      (if flag 5 x then (4:ℝ) else 1) * (if flag 3 x then 2 else 1) * cost x a := by
  rw [Finset.sum_product]
  by_cases h3 : 3 ∣ x+1 <;> by_cases h5 : 5 ∣ x+1 <;>
    norm_num [tags, flag, cost, marked, hit, h3, h5, Finset.sum_range_succ, value]
    <;> split_ifs <;> norm_num

theorem fiber_bound (hP : ∀ q ∈ P, Nat.Prime q) (h3 : 3 ∈ P) (h5 : 5 ∈ P) :
    ∑ y ∈ fiber P x a, weight y ≤ choices (active P x) * cost x a := by
  apply (fiber_codes hP h3 h5).trans
  have hQ : ∀ q ∈ other P x, Nat.Prime q := fun q hq => hP _ (other_sub hq)
  rw [codes, Finset.sum_product]
  simp only [payoff, tag_sum, Finset.sum_const, nsmul_eq_mul, unit_card hQ]
  unfold choices
  rw [split_prod (fun p => (p:ℝ)-1) h3 h5]
  apply le_of_eq
  split_ifs <;> norm_num <;> ring

#print axioms fiber_bound
end
end OrbitChain.Aggregate
