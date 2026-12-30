import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset

/- An elementary real-variable estimate for the negative part of
   the even elementary symmetric sieve polynomial. -/
namespace OrbitChain.SignedSieve
variable {ι : Type} [DecidableEq ι] {s : Finset ι} {a : ι} {k j : ℕ}

def E (s : Finset ι) (g : ι → ℝ) (j : ℕ) : ℝ :=
  ∑ A ∈ powersetCard j s, ∏ i ∈ A, g i

variable (g : ι → ℝ)

omit [DecidableEq ι] in
@[simp] theorem E_zero (s : Finset ι) : E s g 0 = 1 := by simp [E]

theorem E_insert (ha : a ∉ s) (j : ℕ) :
    E (insert a s) g (j+1) = E s g (j+1) + g a * E s g j := by
  have hn {n : ℕ} (u : Finset ι) (hu : u ∈ powersetCard n s) : a ∉ u :=
    fun h => ha ((mem_powersetCard.mp hu).1 h)
  have hd : Disjoint (powersetCard (j+1) s) ((powersetCard j s).image (insert a)) := by
    refine disjoint_left.mpr ?_
    intro u hu hi
    obtain ⟨v,hv,rfl⟩ := mem_image.mp hi
    exact hn _ hu (mem_insert_self _ _)
  have hinj : Set.InjOn (insert a) (↑(powersetCard j s) : Set (Finset ι)) := by
    intro u hu v hv he
    simpa only [erase_insert (hn _ hu),erase_insert (hn _ hv)] using
      congrArg (fun z : Finset ι => z.erase a) he
  unfold E
  rw [powersetCard_succ_insert ha, sum_union hd, sum_image hinj,mul_sum]
  exact congrArg (_ + ·) (sum_congr rfl fun u hu => prod_insert (hn _ hu))

theorem derivative (s : Finset ι) (j : ℕ) :
    ((j:ℝ)+1) * E s g (j+1) = ∑ a ∈ s, g a * E (s.erase a) g j := by
  induction s using Finset.induction_on generalizing j with
  | empty => simp [E, powersetCard_eq_empty.mpr (show (∅ : Finset ι).card < j+1 by simp)]
  | @insert a s ha ih =>
    rw [E_insert g ha, sum_insert ha,erase_insert ha]
    cases j with
    | zero =>
      have := ih 0
      simp at this ⊢
      linarith
    | succ j =>
      have hsum : (∑ i ∈ s, g i * E ((insert a s).erase i) g (j+1)) =
          (∑ i ∈ s, g i * E (s.erase i) g (j+1)) +
          g a * ∑ i ∈ s, g i * E (s.erase i) g j := by
        rw [mul_sum,← sum_add_distrib]
        apply sum_congr rfl
        intro i hi
        have hne : a ≠ i := fun e => ha (e ▸ hi)
        rw [erase_insert_of_ne hne,E_insert g (show a ∉ s.erase i by simp [ha])]
        ring
      rw [hsum,← ih,← ih,Nat.cast_succ]
      ring

def mass (s : Finset ι) (g : ι → ℝ) (j : ℕ) : ℝ := ∑ i ∈ range j, |E s g i|

omit [DecidableEq ι] in
theorem mass_succ (s : Finset ι) (j : ℕ) :
    mass s g (j+1) = mass s g j + |E s g j| := sum_range_succ _ _

omit [DecidableEq ι] in
theorem mass_nonneg (s : Finset ι) (j : ℕ) : 0 ≤ mass s g j :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem erase_bound (ha : a ∈ s) (hg : |g a| ≤ 1) (j : ℕ) :
    |E (s.erase a) g j| ≤ mass s g (j+1) := by
  induction j with
  | zero => simp [mass]
  | succ j ih =>
    have e := E_insert g (notMem_erase a s) j
    rw [insert_erase ha] at e
    rw [mass_succ g s (j+1),show E (s.erase a) g (j+1) =
        E s g (j+1) - g a * E (s.erase a) g j by linarith]
    refine (abs_sub _ _).trans ?_
    rw [abs_mul]
    have := mul_le_mul hg ih (abs_nonneg _) zero_le_one
    linarith

theorem error (hg : ∀ i ∈ s, |g i| ≤ 1) (j : ℕ) :
    |((j:ℝ)+1)*E s g (j+1) - (∑ i ∈ s, g i)*E s g j| ≤
      (∑ i ∈ s, g i ^ 2) * mass s g j := by
  rw [derivative,sum_mul,← sum_sub_distrib,sum_mul]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i hi
  cases j with
  | zero => simp [mass]
  | succ j =>
    have h := E_insert g (notMem_erase i s) j
    rw [insert_erase hi] at h
    rw [h,show g i * E (s.erase i) g (j+1) -
        g i * (E (s.erase i) g (j+1) + g i * E (s.erase i) g j)
        = -(g i ^ 2 * E (s.erase i) g j) by ring, abs_neg,abs_mul,abs_of_nonneg (sq_nonneg _)]
    exact mul_le_mul_of_nonneg_left (erase_bound g hi (hg _ hi) _) (sq_nonneg _)

theorem small_step (hg : ∀ i ∈ s, |g i| ≤ 1) (hj : j+1 ≤ k)
    (hs : |∑ i ∈ s, g i| ≤ 16*(k:ℝ)) (hq : ∑ i ∈ s, g i ^ 2 ≤ 18*(k:ℝ)) :
    ((j:ℝ)+1)*mass s g (j+2) ≤ 19*k*mass s g (j+1) := by
  have ha := error g hg j
  have hh := abs_add_le (((j:ℝ)+1)*E s g (j+1)-(∑ i ∈ s, g i)*E s g j)
    ((∑ i ∈ s, g i)*E s g j)
  rw [sub_add_cancel,abs_mul,abs_of_nonneg (by positivity : 0 ≤ (j:ℝ)+1),
      abs_mul (∑ i ∈ s, g i)] at hh
  have h1 := mul_le_mul_of_nonneg_right hs (abs_nonneg (E s g j))
  have h2 := mul_le_mul_of_nonneg_right hq (mass_nonneg g s j)
  have hj' : (j:ℝ)+1 ≤ k := by exact_mod_cast hj
  have h3 := mul_le_mul_of_nonneg_right hj' (mass_nonneg g s (j+1))
  have h4 : 0 ≤ (k:ℝ)*|E s g j| := by positivity
  rw [mass_succ g s j] at h3
  rw [mass_succ g s (j+1), mass_succ g s j]
  linarith

theorem small_bound (hg : ∀ i ∈ s, |g i| ≤ 1)
    (hs : |∑ i ∈ s, g i| ≤ 16*(k:ℝ)) (hq : ∑ i ∈ s, g i ^ 2 ≤ 18*(k:ℝ))
    (hj : j ≤ k) :
    (j.factorial:ℝ)*mass s g (j+1) ≤ (19*(k:ℝ))^j := by
  induction j with
  | zero => simp [mass]
  | succ j ih =>
    have hh := small_step g hg hj hs hq
    have e := mul_le_mul_of_nonneg_left hh (show 0 ≤ (j.factorial:ℝ) by positivity)
    have f := mul_le_mul_of_nonneg_right (ih (by omega)) (show 0 ≤ 19*(k:ℝ) by positivity)
    rw [Nat.factorial_succ,Nat.cast_mul,Nat.cast_succ,pow_succ]
    linarith

theorem large_pos (hg : ∀ i ∈ s, |g i| ≤ 1)
    (hs : 16*(k:ℝ) < ∑ i ∈ s, g i)
    (hq : ∑ i ∈ s, g i ^ 2 ≤ 2*(k:ℝ)+(∑ i ∈ s, g i))
    (hj : j ≤ k) :
    0 ≤ E s g j ∧ (∑ i ∈ s, g i)*mass s g j ≤ 4*k*E s g j := by
  induction j with
  | zero => simp [mass]
  | succ j ih =>
    obtain ⟨he,hm⟩ := ih (by omega)
    have hp : 0 < ∑ i ∈ s, g i := lt_of_le_of_lt (by positivity) hs
    have hq' : ∑ i ∈ s, g i ^ 2 ≤ 2*(∑ i ∈ s, g i) := by linarith
    have err := (abs_le.mp (error g hg j)).1
    have h1 := mul_le_mul_of_nonneg_right hq' (mass_nonneg g s j)
    have h2 := mul_le_mul_of_nonneg_right hs.le he
    have h3 : (∑ i ∈ s, g i)*E s g j ≤ 2*((j:ℝ)+1)*E s g (j+1) := by
      linarith
    have h0 : 0 ≤ E s g (j+1) := by
      apply nonneg_of_mul_nonneg_right _ (by positivity : 0 < 2*((j:ℝ)+1))
      exact (mul_nonneg hp.le he).trans h3
    have hj' : (j:ℝ)+1 ≤ k := by exact_mod_cast hj
    have h4 := mul_le_mul_of_nonneg_right hj' h0
    have h5 := mul_nonneg hp.le he
    rw [mass_succ,abs_of_nonneg he]
    exact ⟨h0, by linarith⟩

omit [DecidableEq ι] in
theorem even_flip (s : Finset ι) (hk : Even k) :
    E s (fun i => -g i) k = E s g k := by
  apply sum_congr rfl
  intro A hA
  rw [prod_neg,(mem_powersetCard.mp hA).2,hk.neg_one_pow,one_mul]

theorem negative_part (hk : Even k) (hg : ∀ i ∈ s, |g i| ≤ 1)
    (hq : ∑ i ∈ s, g i ^ 2 ≤ 2*(k:ℝ)+|∑ i ∈ s, g i|) :
    -(19*(k:ℝ))^k ≤ (k.factorial:ℝ) * E s g k := by
  by_cases hs : |∑ i ∈ s, g i| ≤ 16*(k:ℝ)
  · have hb := small_bound g hg hs (by linarith) (le_refl k)
    have h : -(E s g k) ≤ mass s g (k+1) := by
      rw [mass_succ]
      exact (neg_le_abs _).trans (le_add_of_nonneg_left (mass_nonneg g s k))
    have := mul_le_mul_of_nonneg_left h (show 0 ≤ (k.factorial:ℝ) by positivity)
    linarith
  suffices hh : 0 ≤ E s g k from
    (neg_nonpos.mpr (by positivity)).trans (mul_nonneg (by positivity) hh)
  rcases le_total 0 (∑ i ∈ s, g i) with h|h
  · rw [abs_of_nonneg h] at hs hq
    exact (large_pos g hg (lt_of_not_ge hs) hq (le_refl k)).1
  · rw [abs_of_nonpos h] at hs hq
    rw [← even_flip g s hk]
    apply (large_pos (fun i => -g i) (s := s) (k := k) ?_ ?_ ?_ (le_refl k)).1
    · simpa only [abs_neg] using hg
    · rw [sum_neg_distrib]
      exact lt_of_not_ge hs
    · simpa only [neg_sq,sum_neg_distrib] using hq

#print axioms derivative
#print axioms negative_part

theorem avoid_value {B : ℝ} (hb : 0 ≤ B)
    (hg : ∀ i ∈ s, 0 ≤ g i ∧ g i ≤ 1) (hs : B + k ≤ ∑ i ∈ s, g i) :
    B^k ≤ (k.factorial:ℝ)*E s g k := by
  induction k generalizing s with
  | zero => simp
  | succ k ih =>
    have h1 : B ≤ ∑ i ∈ s, g i := by
      rw [Nat.cast_succ] at hs
      linarith
    have hc (i : ι) (hi : i ∈ s) :
        B^k ≤ (k.factorial:ℝ)*E (s.erase i) g k := by
      apply ih (fun j hj => hg _ (mem_of_mem_erase hj))
      have ht := add_sum_erase s g hi
      have hh := (hg _ hi).2
      rw [Nat.cast_succ] at hs
      linarith
    calc
      _ = B*B^k := pow_succ' _ _
      _ ≤ (∑ i ∈ s, g i)*B^k := mul_le_mul_of_nonneg_right h1 (by positivity)
      _ ≤ ∑ i ∈ s, g i*((k.factorial:ℝ)*E (s.erase i) g k) := by
        rw [sum_mul]
        exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hc _ hi) (hg _ hi).1
      _ = (k.factorial:ℝ) * ∑ i ∈ s, g i*E (s.erase i) g k := by
        rw [mul_sum]
        exact sum_congr rfl fun _ _ => by ring
      _ = _ := by rw [← derivative,Nat.factorial_succ,Nat.cast_mul,Nat.cast_succ];ring

omit [DecidableEq ι] in
theorem scale (s : Finset ι) (k : ℕ) (R : ℝ) :
    E s (fun i => g i / R) k = E s g k / R^k := by
  unfold E
  rw [sum_div]
  refine sum_congr rfl ?_
  intro A hA
  rw [prod_div_distrib,prod_const,(mem_powersetCard.mp hA).2]

theorem scaled_negative {R : ℝ} (hk : Even k) (hr : 1 ≤ R)
    (hg : ∀ i ∈ s, |g i| ≤ 1)
    (hq : ∑ i ∈ s, g i ^ 2 ≤ 2*(k:ℝ)*R^2+|∑ i ∈ s, g i|) :
    -(19*(k:ℝ)*R)^k ≤ (k.factorial:ℝ) * E s g k := by
  have hp : 0 < R := by linarith
  have h1 (i : ι) (hi : i ∈ s) : |g i/R| ≤ 1 := by
    rw [abs_div,abs_of_pos hp,div_le_iff₀ hp,one_mul]
    exact (hg i hi).trans hr
  have h2 : ∑ i ∈ s, (g i/R)^2 ≤ 2*(k:ℝ) + |∑ i ∈ s, g i/R| := by
    simp only [div_pow, ← sum_div,abs_div,abs_of_pos hp]
    have := mul_le_mul_of_nonneg_left hr (abs_nonneg (∑ i ∈ s, g i))
    field_simp
    linarith
  have hh := negative_part (fun i => g i/R) hk h1 h2
  rw [scale,← mul_div_assoc,le_div_iff₀ (by positivity : 0 < R^k),neg_mul,← mul_pow] at hh
  exact hh

#print axioms avoid_value
#print axioms scaled_negative
end OrbitChain.SignedSieve
