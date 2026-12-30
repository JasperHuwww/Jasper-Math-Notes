import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two sign comparisons in the strip and the signed sum of squares.
The sum-of-squares lemma is stated on real arrays after aggregating
parallel arcs. The two diagonal arrays are zero by definition. -/

namespace P1085Review
open Set Finset

noncomputable def stripSign (x : ℝ) : ℝ := if x < 0 then -1 else 1

private theorem eq_sign {u v : ℝ} (huv : u ≤ v) {f : ℝ → ℝ}
    (hc : ContinuousOn f (Icc u v)) (hn : ∀ x ∈ Icc u v, f x ≠ 0) :
    stripSign (f u) = stripSign (f v) := by
  by_cases hu : f u < 0
  · by_cases hv : f v < 0
    · simp [stripSign, hu, hv]
    obtain ⟨x, hx, ex⟩ := intermediate_value_Icc huv hc
      (show (0 : ℝ) ∈ Icc (f u) (f v) from ⟨hu.le, le_of_not_gt hv⟩)
    exact (hn x hx ex).elim
  · by_cases hv : f v < 0
    · obtain ⟨x, hx, ex⟩ := intermediate_value_Icc' huv hc
        (show (0 : ℝ) ∈ Icc (f v) (f u) from ⟨hv.le, le_of_not_gt hu⟩)
      exact (hn x hx ex).elim
    simp [stripSign, hu, hv]

private theorem sign_neg_of_ne {x : ℝ} (hx : x ≠ 0) :
    stripSign (-x) = -stripSign x := by
  rcases lt_or_gt_of_ne hx with h|h
  · simp [stripSign, h, not_lt_of_ge (neg_nonneg.mpr h.le)]
  simp [stripSign, not_lt_of_ge h.le, neg_lt_zero.mpr h]

/-- Opposite tags. Here f is the height of aq minus the height of bp. -/
theorem strip_mixed {u v : ℝ} (huv : u ≤ v) {f : ℝ → ℝ}
    (hc : ContinuousOn f (Icc u v)) (hn : ∀ x ∈ Icc u v, f x ≠ 0) :
    1 + stripSign (f u) * stripSign (-(f v)) = 0 := by
  rw [eq_sign huv hc hn, sign_neg_of_ne (hn v (right_mem_Icc.mpr huv))]
  unfold stripSign
  split <;> ring

/-- Equal tags. Here f is the height of ap minus bq, g that of aq minus bp. -/
theorem strip_equal {u v : ℝ} (huv : u ≤ v) {f g : ℝ → ℝ}
    (hf : ContinuousOn f (Icc u v)) (hg : ContinuousOn g (Icc u v))
    (nf : ∀ x ∈ Icc u v, f x ≠ 0) (ng : ∀ x ∈ Icc u v, g x ≠ 0) :
    stripSign (f u) * stripSign (g u) +
      stripSign (g v) * stripSign (-(f v)) = 0 := by
  rw [eq_sign huv hf nf, eq_sign huv hg ng,
      sign_neg_of_ne (nf v (right_mem_Icc.mpr huv))]
  ring

variable {A P : Type*} [Fintype A] [Fintype P]

private theorem transpose_four (f : A → A → P → P → ℝ) :
    (∑ a, ∑ b, ∑ p, ∑ q, f a b p q) = ∑ p, ∑ q, ∑ a, ∑ b, f a b p q := by
  calc
    _ = ∑ a, ∑ p, ∑ b, ∑ q, f a b p q := by
      exact sum_congr rfl fun _ _ => sum_comm
    _ = ∑ p, ∑ a, ∑ b, ∑ q, f a b p q := sum_comm
    _ = ∑ p, ∑ a, ∑ q, ∑ b, f a b p q := by
      exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => sum_comm
    _ = _ := by exact sum_congr rfl fun _ _ => sum_comm

/-- Signed-square estimate (3) after summing arc choices in each cell.
X is twice the weight of contacting rectangles and vanishes on repeats. -/
theorem strip_squares (m : A → P → ℝ) (s : A → A → P → ℝ) (t : P → P → A → ℝ)
    (X : A → A → P → P → ℝ)
    (hs : ∀ a p, s a a p = 0) (ht : ∀ p a, t p p a = 0)
    (bs : ∀ a b p, s a b p ^ 2 ≤ m a p ^ 2 * m b p ^ 2)
    (bt : ∀ p q a, t p q a ^ 2 ≤ m a p ^ 2 * m a q ^ 2)
    (nn : ∀ a b p q, 0 ≤ X a b p q)
    (crossing : ∀ a b p q, a ≠ b → p ≠ q →
      s a b p * s a b q + t p q a * t p q b ≤ X a b p q) :
    (∑ a, ∑ b, (∑ p, s a b p)^2) + (∑ p, ∑ q, (∑ a, t p q a)^2) ≤
    (∑ a, ∑ b, ∑ p, ∑ q, X a b p q) +
    (∑ p, (∑ a, m a p ^ 2)^2) + (∑ a, (∑ p, m a p ^ 2)^2) := by
  classical
  let c (a b : A) (p q : P) := if p = q then m a p^2 * m b p^2 else 0
  let r (a b : A) (p q : P) := if a = b then m a p^2 * m a q^2 else 0
  have hc : (∑ a, ∑ b, ∑ p, ∑ q, c a b p q) = ∑ p, (∑ a, m a p ^ 2)^2 := by
    simp only [c, sum_ite_eq, Finset.mem_univ, ite_true]
    rw [show (∑ a, ∑ b, ∑ p, m a p ^ 2 * m b p ^ 2) =
        ∑ a, ∑ p, ∑ b, m a p ^ 2 * m b p ^ 2 from sum_congr rfl fun _ _ => sum_comm,
        sum_comm]
    simp only [← mul_sum, ← sum_mul, sq]
  have hr : (∑ a, ∑ b, ∑ p, ∑ q, r a b p q) = ∑ a, (∑ p, m a p ^ 2)^2 := by
    rw [transpose_four r]
    simp only [r, sum_ite_eq, Finset.mem_univ, ite_true]
    rw [show (∑ p, ∑ q, ∑ a, m a p ^ 2 * m a q ^ 2) =
        ∑ p, ∑ a, ∑ q, m a p ^ 2 * m a q ^ 2 from sum_congr rfl fun _ _ => sum_comm,
        sum_comm]
    simp only [← mul_sum, ← sum_mul, sq]
  have H (a b : A) (p q : P) :
      s a b p * s a b q + t p q a * t p q b ≤ X a b p q + c a b p q + r a b p q := by
    by_cases hab : a = b
    · subst b
      have cp : 0 ≤ c a a p q := by
        unfold c
        split
        · exact mul_nonneg (sq_nonneg _) (sq_nonneg _)
        · exact le_rfl
      simp only [r, ite_true, hs, zero_mul, zero_add]
      exact le_add_of_nonneg_of_le (add_nonneg (nn _ _ _ _) cp) (by simpa only [sq] using bt p q a)
    by_cases hpq : p = q
    · subst q
      simp only [c, r, hab, ite_false, ite_true, ht, zero_mul, add_zero]
      exact le_add_of_nonneg_of_le (nn _ _ _ _) (by simpa only [sq] using bs a b p)
    simpa [c, r, hab, hpq] using crossing a b p q hab hpq
  have total := sum_le_sum (s := univ) (fun a _ => sum_le_sum (s := univ) (fun b _ =>
      sum_le_sum (s := univ) (fun p _ => sum_le_sum (s := univ) (fun q _ => H a b p q))))
  simp only [sum_add_distrib] at total
  rw [hc, hr, transpose_four (fun a b p q => t p q a * t p q b)] at total
  simpa only [← mul_sum, ← sum_mul, sq] using total

#print axioms strip_mixed
#print axioms strip_equal
#print axioms strip_squares
end P1085Review
