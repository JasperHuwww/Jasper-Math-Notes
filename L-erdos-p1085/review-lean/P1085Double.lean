import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local finite statements for two simultaneous strict orders.
Geometry and the asymptotic incidence estimates are separate. -/
namespace P1085Review
open Finset

/-- Count a four-cycle with repetitions from either shore. -/
theorem double_square {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (F : ι → κ → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, (∑ k ∈ t, F i k * F j k)^2) =
      ∑ k ∈ t, ∑ l ∈ t, (∑ i ∈ s, F i k * F i l)^2 := by
  simp_rw [sq, sum_mul, mul_sum]
  calc
    _ = ∑ i ∈ s, ∑ k ∈ t, ∑ j ∈ s, ∑ l ∈ t,
          F i k * F j k * (F i l * F j l) := by
      exact sum_congr rfl fun _ _ => sum_comm
    _ = ∑ k ∈ t, ∑ i ∈ s, ∑ l ∈ t, ∑ j ∈ s,
          F i k * F j k * (F i l * F j l) := by
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => sum_comm
    _ = _ := by
      refine sum_congr rfl fun k _ => ?_
      rw [sum_comm]
      refine sum_congr rfl fun l _ => sum_congr rfl fun i _ =>
        sum_congr rfl fun j _ => ?_
      ring

/-- Control the contamination of one indicated side of the square.
The index type may be a product of blocks or of whole circles. -/
theorem double_contamination {ι : Type*} (s : Finset ι) (B C : ι → ℝ)
    (G L : ℝ) (hg : 0 ≤ G)
    (hn : ∀ i ∈ s, 0 ≤ B i) (hmax : ∀ i ∈ s, B i ≤ G)
    (htotal : (∑ i ∈ s, B i) ≤ L) :
    (∑ i ∈ s, B i * C i)^2 ≤ G * L * ∑ i ∈ s, (C i)^2 := by
  have hb : (∑ i ∈ s, (B i)^2) ≤ G * L := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left htotal hg)
    rw [mul_sum]
    exact sum_le_sum fun i hi => by
      rw [sq]
      exact mul_le_mul_of_nonneg_right (hmax i hi) (hn i hi)
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hb
    (sum_nonneg fun i _ => sq_nonneg (C i)))
  refine sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (fun i _ => sq_nonneg _) (fun i _ => sq_nonneg _) ?_
  intro i hi
  rw [mul_pow]

/-- At one physical pole collapse all its left blocks. The unit cap
is imposed on the collapsed mass at each opposite support. -/
theorem double_repeated_left {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (F : ι → κ → ℝ) (D : ℝ) (hd : 0 ≤ D)
    (hn : ∀ i ∈ s, ∀ k ∈ t, 0 ≤ F i k)
    (hr : ∀ i ∈ s, (∑ k ∈ t, F i k) ≤ D)
    (hc : ∀ k ∈ t, (∑ i ∈ s, F i k) ≤ 1) :
    (∑ i ∈ s, ∑ j ∈ s, (∑ k ∈ t, F i k * F j k)^2) ≤
      D * ∑ i ∈ s, ∑ k ∈ t, F i k := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  let a := fun j => ∑ k ∈ t, F i k * F j k
  have hsum : (∑ j ∈ s, a j) ≤ ∑ k ∈ t, F i k := by
    unfold a
    rw [sum_comm]
    refine sum_le_sum fun k hk => ?_
    rw [← mul_sum]
    exact mul_le_of_le_one_right (hn i hi k hk) (hc k hk)
  have ha : ∀ j ∈ s, 0 ≤ a j :=
    fun j hj => sum_nonneg fun k hk => mul_nonneg (hn i hi k hk) (hn j hj k hk)
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hsum hd)
  rw [mul_sum]
  refine sum_le_sum fun j hj => ?_
  rw [sq]
  exact mul_le_mul_of_nonneg_right
    ((single_le_sum ha hj).trans (hsum.trans (hr i hi))) (ha j hj)

/-- If bad mass is strictly below a chosen fraction, at least one
positive-mass pair of blocks has a conditional error below it. -/
theorem double_select_pair {ι : Type*} (s : Finset ι) (C fail : ι → ℝ)
    (ε : ℝ) (hn : ∀ i ∈ s, 0 ≤ C i) (hf : ∀ i ∈ s, 0 ≤ fail i)
    (h : (∑ i ∈ s, fail i) < ε * ∑ i ∈ s, (C i)^2) :
    ∃ i ∈ s, 0 < C i ∧ fail i < ε * (C i)^2 := by
  by_contra he
  apply not_le_of_gt h
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  rcases (hn i hi).eq_or_lt with hz | hp
  · rw [← hz, zero_pow (by decide : 2 ≠ 0), mul_zero]
    exact hf i hi
  · exact le_of_not_gt fun hh => he ⟨i, hi, hp, hh⟩

/-- A fixed circle has at most two contacts with the pole. Each
contact has at most two adjacent marks on the fixed circle. -/
theorem double_connector_atom {ι κ : Type*}
    (indices : Finset ι) (contacts : Finset κ)
    (hit : ι → κ → Prop) [∀ i v, Decidable (hit i v)]
    (a : ι → ℝ) (p : ℝ) (hp : 0 ≤ p)
    (ha : ∀ i ∈ indices, 0 ≤ a i ∧ a i ≤ p)
    (hw : ∀ i ∈ indices, 0 < a i → ∃ v ∈ contacts, hit i v)
    (hc : contacts.card ≤ 2)
    (hd : ∀ v ∈ contacts, (indices.filter fun i => hit i v).card ≤ 2) :
    (∑ i ∈ indices, a i) ≤ 4 * p := by
  calc
    _ ≤ ∑ i ∈ indices, ∑ v ∈ contacts, if hit i v then p else 0 := by
      refine sum_le_sum fun i hi => ?_
      have hx : ∀ v ∈ contacts, 0 ≤ (if hit i v then p else 0) :=
        fun v _ => by split <;> first | exact hp | exact le_rfl
      rcases (ha i hi).1.eq_or_lt with he | hpos
      · rw [← he]
        exact sum_nonneg hx
      obtain ⟨v,hv,hh⟩ := hw i hi hpos
      apply le_trans _ (single_le_sum hx hv)
      rw [ite_eq_left hh]
      exact (ha i hi).2
    _ ≤ ∑ _v ∈ contacts, 2 * p := by
      rw [sum_comm]
      refine sum_le_sum fun v hv => ?_
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast hd v hv) hp
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul, ← mul_assoc]
      have h : (contacts.card : ℝ) ≤ 2 := by exact_mod_cast hc
      exact mul_le_mul_of_nonneg_right (by linarith) hp

#print axioms double_square
#print axioms double_contamination
#print axioms double_repeated_left
#print axioms double_select_pair
#print axioms double_connector_atom
end P1085Review
