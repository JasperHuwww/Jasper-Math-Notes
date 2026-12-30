import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Finite algebra in the supersaturation argument.
The scalar rounding inequality is proved by interpolating between adjacent
integers. This proof uses neither probability measures nor a limiting argument.
-/

namespace RamseyFour

/-- Rounding with a constant already added to the expression. -/
lemma roundStepOffset (s a t : ℝ) (ha : 0 ≤ a)
    (h : ∀ k : ℤ, 0 ≤ (s+k-2)*(s+k-3)+t) :
    0 ≤ (s+a-2)*(s+a-3) + a * |1-a| + t := by
  let k : ℤ := ⌊a⌋
  have hk : (k : ℝ) ≤ a := Int.floor_le a
  have hk1 : a < (k : ℝ) + 1 := Int.lt_floor_add_one a
  have hr := h (k+1)
  rw [Int.cast_add, Int.cast_one] at hr
  have hL := mul_nonneg (sub_nonneg.mpr hk1.le) (h k)
  have hR := mul_nonneg (sub_nonneg.mpr hk) hr
  have hquad : 0 ≤ (s+a-2)*(s+a-3) + (a-k)*(k+1-a) + t := by
    linarith only [hL,hR]
  rcases le_or_gt 1 a with ha1 | ha1
  · have hb : (1 : ℝ) ≤ k := by
      have : (1 : ℤ) ≤ k := Int.le_floor.mpr (by simpa using ha1)
      exact_mod_cast this
    have hu : (a-k)*(k+1-a) ≤ a-k := by
      nlinarith [sq_nonneg (a-(k:ℝ))]
    rw [abs_of_nonpos (by linarith : 1-a ≤ 0)]
    nlinarith [sq_nonneg (a-1)]
  · have hz : k = 0 := le_antisymm (by
      have : k < 1 := Int.floor_lt.mpr (by simpa using ha1)
      omega) (Int.floor_nonneg.mpr ha)
    rw [hz, Int.cast_zero] at hquad
    rw [abs_of_nonneg (by linarith : 0 ≤ 1-a)]
    linarith

theorem finiteRounding {ι : Type*} (I : Finset ι) (u : ι → ℝ)
    (hu : ∀ i, 0 ≤ u i) (j : ℤ) :
    0 ≤ ((∑ i ∈ I, u i)+j-2)*((∑ i ∈ I, u i)+j-3)
      + ∑ i ∈ I, u i * |1-u i| := by
  classical
  induction I using Finset.induction_on generalizing j with
  | empty =>
    simp only [Finset.sum_empty, zero_add, add_zero]
    by_cases hj : j ≤ 2
    · have h : (j:ℝ) ≤ 2 := by exact_mod_cast hj
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · have hz : 3 ≤ j := by omega
      have h : (3:ℝ) ≤ j := by exact_mod_cast hz
      exact mul_nonneg (by linarith) (by linarith)
  | @insert a S ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    have h := roundStepOffset ((∑ i ∈ S, u i) + j) (u a)
      (∑ i ∈ S, u i * |1-u i|) (hu a) (by
        intro k
        simpa [add_assoc] using ih (j+k))
    linarith only [h]

end RamseyFour
#print axioms RamseyFour.finiteRounding


namespace RamseyFour

/-- Finite row inequality. The sum constraint on the row appears via
the deviations max (h i - G) 0. No sign hypothesis on the h i is needed. -/
theorem rowDefect {ι : Type*} (I : Finset ι) (h : ι → ℝ)
    (hq : 2 ≤ I.card) (G : ℝ) (hG : ∑ i ∈ I, h i = G)
    (E : ℝ) (hE : ∑ i ∈ I, max (h i - G) 0 = E) :
    -(E) ≤ (I.card - 1 : ℝ)*G ∧
    ∑ i ∈ I, |h i| ≤ (2*(I.card:ℝ)-3)*G + 4*E := by
  classical
  have hn : (2:ℝ) ≤ I.card := by exact_mod_cast hq
  have he : 0 ≤ E := by
    rw [← hE]
    exact Finset.sum_nonneg fun _ _ => le_max_right _ _
  have hnG : G ≤ I.card*G + E := by
    have H := Finset.sum_le_sum (s:=I)
      (fun i _ => (show h i ≤ G + max (h i-G) 0 by linarith [le_max_left (h i-G) (0:ℝ)]))
    rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, hG,hE] at H
    exact H
  refine ⟨by linarith, ?_⟩
  rcases le_or_gt 0 G with hp | hp
  · by_cases hall : ∀ i ∈ I, 0 ≤ h i
    · have hsum : ∑ i ∈ I, |h i| = G := by
        rw [← hG]
        exact Finset.sum_congr rfl fun i hi => abs_of_nonneg (hall i hi)
      nlinarith
    · obtain ⟨j,hj,hneg⟩ : ∃ j ∈ I, h j < 0 := by
        by_contra! hno
        exact hall hno
      have hub : ∀ i, |h i| + h i ≤ 2*G + 2*max (h i-G) 0 := by
        intro i
        rcases le_or_gt 0 (h i) with hpos | hpos
        · rw [abs_of_nonneg hpos]
          linarith [le_max_left (h i-G) (0:ℝ)]
        · rw [abs_of_neg hpos]
          linarith [le_max_right (h i-G) (0:ℝ)]
      have ht := Finset.sum_le_sum (s:=I.erase j) (fun i _ => hub i)
      rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_const,
          nsmul_eq_mul, ← Finset.mul_sum, Finset.card_erase_of_mem hj,
          Nat.cast_sub (by omega : 1 ≤ I.card), Nat.cast_one] at ht
      have eh := Finset.sum_erase_add _ (fun i => max (h i-G) 0) hj
      have gh := Finset.sum_erase_add _ h hj
      have ah := Finset.sum_erase_add _ (fun i => |h i|) hj
      rw [hE] at eh
      rw [hG] at gh
      rw [abs_of_neg hneg] at ah
      linarith [le_max_right (h j-G) (0:ℝ)]
  · have hub : ∀ i, |h i| + h i ≤ 2*max (h i-G) 0 := by
      intro i
      rcases le_or_gt 0 (h i) with hpos | hpos
      · rw [abs_of_nonneg hpos]
        linarith [le_max_left (h i-G) (0:ℝ)]
      · rw [abs_of_neg hpos]
        linarith [le_max_right (h i-G) (0:ℝ)]
    have ht := Finset.sum_le_sum (s:=I) (fun i _ => hub i)
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, hG, hE] at ht
    linarith

end RamseyFour
#print axioms RamseyFour.rowDefect
