import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Basic

/-!
The finite mixture step of aggregate-divisors.md §§2 and 6.
Use the finite poset of partial assignments ordered by extension.
The rank is the number of unassigned positions up to the cutoff.
The strict extension sum is an explicit hypothesis.
-/

namespace P1109.Aggregate
open Finset
variable {α : Type*} [Fintype α] [PartialOrder α] [DecidableLE α] [DecidableLT α]

theorem extension_masses
    (rank : α → ℕ) (bound : ℕ) (hb : ∀ i, rank i < bound)
    (hr : ∀ i j, i < j → rank j < rank i)
    (b : α → ℝ) (hn : ∀ i, 0 ≤ b i)
    (he : ∀ i, (∑ j with i < j, b j) ≤ b i) :
    ∃ p : α → ℝ, (∀ i, 0 ≤ p i ∧ p i ≤ b i) ∧
       ∀ i, (∑ j with i ≤ j, p j) = b i := by
  classical
  have aux (n : ℕ) : ∃ p : α → ℝ, (∀ i, 0 ≤ p i ∧ p i ≤ b i) ∧
      ∀ i, rank i < n → (∑ j with i ≤ j, p j) = b i := by
    induction n with
    | zero =>
      exact ⟨fun _ => 0, fun i => ⟨le_rfl, hn i⟩,
        fun i hi => (Nat.not_lt_zero (rank i) hi).elim⟩
    | succ n ih =>
      obtain ⟨p,hp,hprev⟩ := ih
      let q := fun i => if rank i < n then p i else b i - ∑ j with i < j, p j
      refine ⟨q, ?_, ?_⟩
      · intro i
        dsimp [q]
        split
        · exact hp i
        · exact ⟨sub_nonneg.mpr ((sum_le_sum (fun j _ => (hp j).2)).trans (he i)),
            sub_le_self _ (sum_nonneg (fun j _ => (hp j).1))⟩
      · intro i hi
        have hhi := Nat.lt_succ_iff.mp hi
        by_cases h : rank i < n
        · rw [← hprev i h]
          apply sum_congr rfl
          intro j hj
          have hij := (mem_filter.mp hj).2
          have hjn : rank j < n := by
            rcases hij.eq_or_lt with e|e
            · exact e ▸ h
            · exact lt_trans (hr i j e) h
          exact ite_eq_left hjn
        · have hs : (univ.filter fun j => i ≤ j) =
              insert i (univ.filter fun j => i < j) := by
            ext j
            simp only [mem_filter, mem_univ, true_and, mem_insert]
            rw [eq_comm, le_iff_eq_or_lt]
          have heq : (∑ j with i < j, q j) = ∑ j with i < j, p j := by
            apply sum_congr rfl
            intro j hj
            exact ite_eq_left (lt_of_lt_of_le (hr i j (mem_filter.mp hj).2) hhi)
          rw [hs, sum_insert (by simp), heq]
          change (if rank i < n then p i else b i - ∑ j with i < j, p j) +
            (∑ j with i < j, p j) = b i
          rw [ite_eq_right h, sub_add_cancel]
  obtain ⟨p, hp, hsum⟩ := aux bound
  exact ⟨p, hp, fun i => hsum i (hb i)⟩

theorem probability_masses [OrderBot α]
    (rank : α → ℕ) (bound : ℕ) (hb : ∀ i, rank i < bound)
    (hr : ∀ i j, i < j → rank j < rank i)
    (b : α → ℝ) (hn : ∀ i, 0 ≤ b i) (hbot : b ⊥ = 1)
    (he : ∀ i, (∑ j with i < j, b j) ≤ b i) :
    ∃ p : α → ℝ, (∀ i, 0 ≤ p i) ∧ (∑ i, p i) = 1 ∧
      ∀ i, (∑ j with i ≤ j, p j) = b i := by
  obtain ⟨p, hp, hs⟩ := extension_masses rank bound hb hr b hn he
  refine ⟨p, fun i => (hp i).1, ?_, hs⟩
  simpa only [bot_le, filter_true, hbot] using hs ⊥

#print axioms extension_masses
#print axioms probability_masses
end P1109.Aggregate
