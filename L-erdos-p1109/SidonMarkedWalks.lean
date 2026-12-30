import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Selected finite steps of sidon-marked-walks.md and sidon-walk-rank.md.
The inputs of the walk step are parity bits. Path estimates, spectral
averaging and analytic prime estimates are outside this file.
-/
namespace P1109.SidonMarkedWalks
open Finset

/-- Twice the signed contribution of a nonzero opposite pair of classes
is at most twice the size of a matching. -/
theorem matching_surplus (a b : ℤ) :
    a + b - (a-b)^2 ≤ 2 * min a b := by
  rcases le_total a b with h | h
  · rw [min_eq_left h]
    by_cases hab : a = b
    · subst b
      linarith
    have h' : a - b ≤ -1 := by omega
    nlinarith
  · rw [min_eq_right h]
    by_cases hab : b = a
    · subst a
      linarith
    have h' : a - b ≥ 1 := by omega
    nlinarith

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Every mark is odd at its own position and has even total parity.
It must occur at some other position. -/
theorem witness_arrows (bit : ι → ι → ℕ)
    (diag : ∀ i, bit i i = 1)
    (parity : ∀ i, (∑ j, bit i j) % 2 = 0) :
    ∃ f : ι → ι, ∀ i, f i ≠ i ∧ 0 < bit i (f i) := by
  have hw (i : ι) : ∃ j, j ≠ i ∧ 0 < bit i j := by
    by_contra! h
    have hz : (∑ j, bit i j) = 1 := by
      rw [sum_eq_single i, diag]
      · intro j _ hj
        exact Nat.eq_zero_of_le_zero (h j hj)
      · simp
    have hp := parity i
    omega
  exact Classical.axiomOfChoice hw

/-- Reserve a position of indegree at most one. -/
theorem cut_position [Nonempty ι] (f : ι → ι) :
    ∃ c : ι, (univ.filter (fun i => f i = c)).card ≤ 1 := by
  by_cases h : Function.Surjective f
  · have hin := Finite.injective_iff_surjective.mpr h
    obtain ⟨c⟩ := ‹Nonempty ι›
    refine ⟨c, card_le_one.mpr ?_⟩
    intro i hi j hj
    exact hin ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm)
  · unfold Function.Surjective at h
    push Not at h
    obtain ⟨c,hc⟩ := h
    refine ⟨c, ?_⟩
    simp [hc]

/-- The order may be selected after choosing the cut. In one of the
two directions, at least s-1 positions point to a previously exposed
position. -/
theorem expose_path (s : ℕ) (size : Fintype.card ι = 2*s)
    (f : ι → ι) (h : ∀ i, f i ≠ i) (c : ι)
    (hc : (univ.filter (fun i => f i = c)).card ≤ 1)
    (ord : ι → ℕ) (ho : Function.Injective ord) :
    s - 1 ≤ (univ.filter (fun i => i ≠ c ∧ f i ≠ c ∧ ord (f i) < ord i)).card ∨
    s - 1 ≤ (univ.filter (fun i => i ≠ c ∧ f i ≠ c ∧ ord i < ord (f i))).card := by
  let A := univ.filter (fun i => f i = c)
  let B := univ.filter (fun i => i ≠ c ∧ f i ≠ c ∧ ord (f i) < ord i)
  let C := univ.filter (fun i => i ≠ c ∧ f i ≠ c ∧ ord i < ord (f i))
  have sub : (univ : Finset ι) ⊆ (({c} ∪ A) ∪ B) ∪ C := by
    intro i _
    by_cases h1 : i = c
    · simp [h1]
    by_cases h2 : f i = c
    · simp [A,h2]
    have hn : ord (f i) ≠ ord i := fun e => h i (ho e)
    have ht := lt_or_gt_of_ne hn
    simp [A,B,C,h1,h2,ht]
  have hcard := card_le_card sub
  rw [card_univ, size] at hcard
  have ha := card_union_le ({c} : Finset ι) A
  rw [card_singleton] at ha
  have hb := card_union_le ({c} ∪ A) B
  have hd := card_union_le (({c} ∪ A) ∪ B) C
  change A.card ≤ 1 at hc
  change s - 1 ≤ B.card ∨ s - 1 ≤ C.card
  omega

#print axioms matching_surplus
#print axioms witness_arrows
#print axioms cut_position
#print axioms expose_path
end P1109.SidonMarkedWalks
