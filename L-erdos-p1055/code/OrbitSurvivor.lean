import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Deterministic survivor sets for local multiplier words. For an unused
   prime the map u ↦ (u+1)/a is injective on the set after erasing −1.
   At a hit, the set is completely refreshed. -/
namespace OrbitChain.Survivor
open Finset

variable {α β : Type} [DecidableEq α] [DecidableEq β]

def survive (S : Finset α) (x : α) (f : α → β) :=
  (S.erase x).image f

theorem sizes (S : Finset α) (x : α) {f : α → β} (hf : Function.Injective f) :
    (survive S x f).card + (if x ∈ S then 1 else 0) = S.card := by
  rw [survive,card_image_of_injective _ hf]
  by_cases hx : x ∈ S
  · rw [ite_eq_left hx,card_erase_add_one hx]
  · rw [ite_eq_right hx,erase_eq_of_notMem hx,add_zero]

omit [DecidableEq α] [DecidableEq β] in
theorem sqrt_row {r b : ℝ} (hr : 0 ≤ r) (ht : r+b = 1) :
    Real.sqrt r + b/2 ≤ 1 := by
  nlinarith [Real.sq_sqrt hr,sq_nonneg (Real.sqrt r - 1)]

theorem survival_row {S : Finset α} (hs : S.Nonempty) (x : α)
    {f : α → β} (hf : Function.Injective f) :
    Real.sqrt (((survive S x f).card : ℝ) / S.card) +
      (if x ∈ S then (1:ℝ) else 0) / S.card / 2 ≤ 1 := by
  apply sqrt_row (by positivity)
  have hc : (0:ℝ) < S.card := by exact_mod_cast card_pos.mpr hs
  rw [← add_div,div_eq_iff hc.ne',one_mul]
  have h := sizes S x hf
  by_cases he : x ∈ S <;> simp only [he, ↓reduceIte] at h ⊢ <;> exact_mod_cast h

section Local
variable {K : Type} [Field K] [DecidableEq K] {a : K}

omit [DecidableEq K] in
theorem update_injective (ha : a ≠ 0) : Function.Injective (fun x : K => (x+1)/a) := by
  intro x y he
  exact add_right_cancel ((div_left_inj₀ ha).mp he)

theorem survive_iff (S : Finset K) (ha : a ≠ 0) (y : K) :
    y ∈ survive S (-1) (fun x => (x+1)/a) ↔
      y ≠ 0 ∧ ∃ x ∈ S, x+1 = a*y := by
  simp only [survive,mem_image,mem_erase]
  constructor
  · rintro ⟨x, ⟨hn,hs⟩, he⟩
    have H := (div_eq_iff ha).mp he
    rw [mul_comm] at H
    refine ⟨?_,x,hs,H⟩
    intro hy
    rw [hy,mul_zero] at H
    exact hn (eq_neg_of_add_eq_zero_left H)
  · rintro ⟨hy,x,hs,he⟩
    refine ⟨x,⟨?_,hs⟩,(div_eq_iff ha).mpr (he.trans (mul_comm a y))⟩
    intro heq
    rw [heq,neg_add_cancel] at he
    exact mul_ne_zero ha hy he.symm

omit [DecidableEq K] in
theorem hit_iff (S : Finset K) (ha : a = 0) (y : K) :
    (y ≠ 0 ∧ ∃ x ∈ S, x+1 = a*y) ↔ y ≠ 0 ∧ (-1:K) ∈ S := by
  rw [ha,zero_mul]
  simp [add_eq_zero_iff_eq_neg]

end Local

section Cubic
variable {ι : Type} {I : Finset ι}

theorem young {x a b : ℝ} (_hx : 0 ≤ x) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : x^3 ≤ a^2*b) : 3*x ≤ 2*a+b := by
  by_contra! hlt
  have hc : (2*a+b)^3 < (3*x)^3 := by gcongr
  have ht := mul_nonneg (sq_nonneg (a-b)) (show 0 ≤ 8*a+b by positivity)
  linarith

theorem cubic_sum (x a b : ι → ℝ)
    (hx : ∀ i ∈ I, 0 ≤ x i) (ha : ∀ i ∈ I, 0 ≤ a i)
    (hb : ∀ i ∈ I, 0 ≤ b i) (h : ∀ i ∈ I, x i ^ 3 ≤ a i ^ 2 * b i) :
    (∑ i ∈ I, x i)^3 ≤ (∑ i ∈ I, a i)^2 * (∑ i ∈ I, b i) := by
  let X := ∑ i ∈ I, x i
  let A := ∑ i ∈ I, a i
  let B := ∑ i ∈ I, b i
  have hX : 0 ≤ X := sum_nonneg hx
  have hA : 0 ≤ A := sum_nonneg ha
  have hB : 0 ≤ B := sum_nonneg hb
  change X^3 ≤ A^2 * B
  by_cases he : A = 0
  · have hz := (sum_eq_zero_iff_of_nonneg ha).mp he
    have hr : X = 0 := by
      refine sum_eq_zero fun i hi => ?_
      have hc := h i hi
      rw [hz i hi] at hc
      by_contra hn
      have hp := lt_of_le_of_ne (hx i hi) (Ne.symm hn)
      linarith [show 0 < (x i)^3 by positivity]
    rw [hr,he]
    simp
  have hp := lt_of_le_of_ne hA (Ne.symm he)
  have ht : ∀ i ∈ I, 3 * (X^2*A*x i) ≤ 2 * (X^3*a i) + A^3*b i := by
    intro i hi
    have := hx i hi
    have := ha i hi
    have := hb i hi
    apply young (by positivity) (by positivity) (by positivity)
    calc
      _ = (X^6*A^3) * x i^3 := by ring
      _ ≤ (X^6*A^3) * (a i^2*b i) :=
        mul_le_mul_of_nonneg_left (h i hi) (by positivity)
      _ = _ := by ring
  have hu := sum_le_sum ht
  simp only [sum_add_distrib,← mul_sum] at hu
  change 3 * (X^2*A*X) ≤ 2 * (X^3*A) + A^3*B at hu
  apply le_of_mul_le_mul_left _ hp
  linarith

theorem compensate (w h r : ι → ℝ) {c : ℝ} (hc : 0 ≤ c)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hh : ∀ i ∈ I, c ≤ h i) (hr : ∀ i ∈ I, 0 < r i) :
    (∑ i ∈ I, w i)^3 * c^2 ≤
      (∑ i ∈ I, w i * h i / Real.sqrt (r i))^2 * (∑ i ∈ I, w i * r i) := by
  have H := cubic_sum (I := I) (fun i => w i*c)
      (fun i => w i*h i/Real.sqrt (r i)) (fun i => w i*c*r i)
      (fun i hi => mul_nonneg (hw i hi) hc)
      (fun i hi => div_nonneg (mul_nonneg (hw i hi) (hc.trans (hh i hi))) (Real.sqrt_nonneg _))
      (fun i hi => mul_nonneg (mul_nonneg (hw i hi) hc) (hr i hi).le)
  have he : ∀ i ∈ I, w i*c*r i = w i*r i*c := fun i hi => by ring
  have hf : 0 ≤ (∑ i ∈ I, w i * r i) :=
    sum_nonneg fun i hi => mul_nonneg (hw i hi) (hr i hi).le
  rcases hc.eq_or_lt with heq|hp
  · rw [← heq]
    simp
    positivity
  specialize H (by
    intro i hi
    have hp' := hr i hi
    have h0 := hw i hi
    have h1 := hh i hi
    rw [div_pow,Real.sq_sqrt hp'.le]
    calc
      _ = (w i*c)^2 / r i * (w i*c*r i) := by field_simp
      _ ≤ _ := by gcongr)
  rw [sum_congr rfl he,← sum_mul,← sum_mul] at H
  apply le_of_mul_le_mul_right _ hp
  linarith
end Cubic
end OrbitChain.Survivor
#print axioms OrbitChain.Survivor.survival_row
#print axioms OrbitChain.Survivor.cubic_sum
#print axioms OrbitChain.Survivor.compensate
#print axioms OrbitChain.Survivor.survive_iff
#print axioms OrbitChain.Survivor.hit_iff
#print axioms OrbitChain.Survivor.update_injective
