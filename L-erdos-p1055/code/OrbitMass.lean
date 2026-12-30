import OrbitWeights
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.FieldSimp

/- Finite Euler-factor bounds by removing a single prime at a time. -/
namespace OrbitChain.Aggregate

noncomputable section

def words (B : ℕ) (P A : Finset ℕ) : Finset ℕ :=
  (Finset.range (B+1)).filter fun a => 0 < a ∧ ∀ p ∈ P, p ∣ a ↔ p ∈ A

variable {B p : ℕ} {P A : Finset ℕ}

theorem mem_words {a : ℕ} :
    a ∈ words B P A ↔ a ≤ B ∧ 0 < a ∧ ∀ p ∈ P, p ∣ a ↔ p ∈ A := by
  simp [words]

def mass (s : Finset ℕ) (f : ℕ → ℝ) : ℝ := ∑ a ∈ s, f a / tilt a

theorem mass_nonneg {f : ℕ → ℝ} (hf : ∀ a, 0 ≤ f a) :
    0 ≤ mass (words B P A) f := by
  exact Finset.sum_nonneg fun a ha =>
    div_nonneg (hf a) (tilt_pos (mem_words.mp ha).2.1).le

theorem peel_prime (hP : ∀ q ∈ P, Nat.Prime q) (hp : p ∈ P) (ha : p ∈ A)
    (f : ℕ → ℝ) (hf : ∀ a, 0 ≤ f a) :
    tilt p * mass (words B P A) f ≤
      mass (words B P A) (fun a => f (p*a)) +
      mass (words B P (A.erase p)) (fun a => f (p*a)) := by
  have hd {a : ℕ} (h : a ∈ words B P A) : p ∣ a :=
    ((mem_words.mp h).2.2 p hp).mpr ha
  have hinj : Set.InjOn (fun a => a/p) (↑(words B P A) : Set ℕ) := by
    intro a h b k he
    exact (Nat.mul_div_cancel' (hd h)).symm.trans
      ((congrArg (p * ·) he).trans (Nat.mul_div_cancel' (hd k)))
  have sub : (words B P A).image (fun a => a/p) ⊆
      words B P A ∪ words B P (A.erase p) := by
    intro b hb
    obtain ⟨a,h,rfl⟩ := Finset.mem_image.mp hb
    obtain ⟨hB,hpos,hcond⟩ := mem_words.mp h
    have hu := (Nat.div_le_self a p).trans hB
    have hl := Nat.div_pos (Nat.le_of_dvd hpos (hd h)) (hP _ hp).pos
    have hq : ∀ q ∈ P, q ≠ p → (q ∣ a/p ↔ q ∈ A) := by
      intro q hq hne
      have hh := hcond q hq
      conv at hh => lhs; rhs; rw [← Nat.mul_div_cancel' (hd h)]
      rwa [(hP _ hq).dvd_mul, Nat.prime_dvd_prime_iff_eq (hP _ hq) (hP _ hp),
        or_iff_right hne] at hh
    by_cases hpp : p ∣ a/p
    · refine Finset.mem_union.mpr (Or.inl (mem_words.mpr ⟨hu,hl,?_⟩))
      intro q hq'
      by_cases he : q = p
      · subst q; exact iff_of_true hpp ha
      · exact hq _ hq' he
    · refine Finset.mem_union.mpr (Or.inr (mem_words.mpr ⟨hu,hl,?_⟩))
      intro q hq'
      rw [Finset.mem_erase]
      by_cases he : q = p
      · subst q; simp [hpp]
      · simp [he, hq _ hq' he]
  have dis : Disjoint (words B P A) (words B P (A.erase p)) := by
    refine Finset.disjoint_left.mpr ?_
    intro a h k
    exact Finset.notMem_erase p A (((mem_words.mp k).2.2 p hp).mp (hd h))
  unfold mass
  rw [← Finset.sum_union dis, Finset.mul_sum]
  refine Finset.sum_le_sum_of_injOn _ hinj sub ?_ ?_
  · intro a h
    dsimp only
    rw [Nat.mul_div_cancel' (hd h)]
    have hp' := tilt_pos (hP _ hp).pos
    have hv := tilt_pos (Nat.div_pos (Nat.le_of_dvd (mem_words.mp h).2.1 (hd h)) (hP _ hp).pos)
    have ht : tilt a = tilt p * tilt (a/p) := by rw [← tilt_mul, Nat.mul_div_cancel' (hd h)]
    rw [ht]
    exact le_of_eq (by field_simp)
  · intro a h _
    apply div_nonneg (hf _)
    rcases Finset.mem_union.mp h with k | k <;> exact (tilt_pos (mem_words.mp k).2.1).le

def plain (B : ℕ) (P A : Finset ℕ) : ℝ := mass (words B P A) fun _ => 1

theorem plain_nonneg : 0 ≤ plain B P A := mass_nonneg (fun _ => le_rfl.trans zero_le_one)

theorem tilt_lower (hp : Nat.Prime p) : (p:ℝ) ≤ tilt p :=
  Real.self_le_rpow_of_one_le (by exact_mod_cast hp.one_lt.le) (by norm_num)

theorem tilt_gap (hp : Nat.Prime p) : 0 < tilt p - 1 :=
  sub_pos.mpr (lt_of_lt_of_le (by exact_mod_cast hp.one_lt) (tilt_lower hp))

theorem factor_range (hp : Nat.Prime p) : 0 ≤ F p ∧ F p ≤ 1 := by
  have hh : (1:ℝ) < p := by exact_mod_cast hp.one_lt
  exact ⟨div_nonneg (by linarith) (tilt_gap hp).le,
    (div_le_iff₀ (tilt_gap hp)).mpr (by linarith [tilt_lower hp])⟩

theorem peel_plain (hP : ∀ q ∈ P, Nat.Prime q) (hp : p ∈ P) (ha : p ∈ A) :
    ((p:ℝ)-1) * plain B P A ≤ F p * plain B P (A.erase p) := by
  have h := peel_prime (B := B) hP hp ha (fun _ => 1) (fun _ => zero_le_one)
  change tilt p * plain B P A ≤ plain B P A + plain B P (A.erase p) at h
  have h1 : (1:ℝ) ≤ p := by exact_mod_cast (hP _ hp).one_lt.le
  unfold F
  rw [div_mul_eq_mul_div, le_div_iff₀ (tilt_gap (hP _ hp)), mul_assoc]
  exact mul_le_mul_of_nonneg_left (by linarith) (by linarith)

def choices (A : Finset ℕ) : ℝ := ∏ p ∈ A, ((p:ℝ)-1)

theorem choices_nonneg (hA : ∀ q ∈ A, Nat.Prime q) : 0 ≤ choices A :=
  Finset.prod_nonneg fun q hq => sub_nonneg.mpr (by exact_mod_cast (hA q hq).one_lt.le)

theorem euler (hP : ∀ q ∈ P, Nat.Prime q) (ha : A ⊆ P) :
    choices A * plain B P A ≤ (∏ p ∈ A, F p) * plain B P ∅ := by
  induction A using Finset.induction_on with
  | empty => simp [choices]
  | @insert p A hnot ih =>
    obtain ⟨hp,hA⟩ := Finset.insert_subset_iff.mp ha
    have hc := choices_nonneg (fun q hq => hP _ (hA (show q ∈ A from hq)))
    have hh := peel_plain (B := B) hP hp (Finset.mem_insert_self p A)
    rw [Finset.erase_insert hnot] at hh
    rw [show choices (insert p A) = ((p:ℝ)-1) * choices A from Finset.prod_insert hnot,
        Finset.prod_insert hnot]
    calc
      _ = choices A * (((p:ℝ)-1) * plain B P (insert p A)) := by ring
      _ ≤ choices A * (F p * plain B P A) := mul_le_mul_of_nonneg_left hh hc
      _ = F p * (choices A * plain B P A) := by ring
      _ ≤ F p * ((∏ q ∈ A, F q) * plain B P ∅) :=
        mul_le_mul_of_nonneg_left (ih hA) (factor_range (hP _ hp)).1
      _ = _ := by ring

#print axioms euler
end
end OrbitChain.Aggregate
