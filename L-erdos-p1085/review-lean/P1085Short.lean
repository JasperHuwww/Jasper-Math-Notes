import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith

/-! Two finite steps of the short-matching argument. -/
namespace P1085Review
open Finset

/-- Assign the same label to the two positions of each forbidden pair
and a private label to each unmatched position. Hall's theorem selects
one position per block, even for blocks of size larger than two. -/
theorem short_transversal {I B L : Type*} [Fintype I] [Fintype B] [Nonempty B]
    [DecidableEq L] (label : I × B → L)
    (bound : ∀ l, #{x : I × B | label x = l} ≤ Fintype.card B) :
    ∃ choice : I → B, Function.Injective (fun i => label (i, choice i)) := by
  classical
  let t (i : I) := univ.image (fun b => label (i,b))
  have cond (s : Finset I) : #s ≤ #(s.biUnion t) := by
    have mem : ∀ x ∈ s ×ˢ (univ : Finset B), label x ∈ s.biUnion t := by
      rintro ⟨i,b⟩ h
      exact mem_biUnion.mpr ⟨i, (mem_product.mp h).1, mem_image.mpr ⟨b, mem_univ b, rfl⟩⟩
    have h := card_le_mul_card_image_of_maps_to mem (Fintype.card B) (by
      intro l _
      exact le_trans (card_le_card (filter_subset_filter _ (subset_univ _))) (bound l))
    rw [card_product, card_univ, mul_comm] at h
    exact Nat.le_of_mul_le_mul_left h Fintype.card_pos
  obtain ⟨f, inj, hf⟩ := (all_card_le_biUnion_card_iff_existsInjective' t).mp cond
  have aux (i : I) : ∃ b, label (i,b) = f i := by
    obtain ⟨b, _, h⟩ := mem_image.mp (hf i)
    exact ⟨b,h⟩
  choose choice eq using aux
  exact ⟨choice, fun i j h => inj ((eq i).symm.trans (h.trans (eq j)))⟩

/-- Every label incidence at x is distributed uniformly to the recipients
in B x. The application uses one radius at a time, with j zero at points
assigned to other radii. -/
theorem ball_distribution {V : Type*} [Fintype V] [DecidableEq V]
    (B : V → Finset V) (hne : ∀ x, (B x).Nonempty) (j limit : V → ℝ)
    (incoming : ∀ y, (∑ x, if y ∈ B x then j x / #(B x) else 0) ≤ limit y) :
    (∑ x, j x) ≤ ∑ y, limit y := by
  have eq (x : V) : (∑ y, if y ∈ B x then j x / #(B x) else 0) = j x := by
    have hp : (0 : ℝ) < #(B x) := Nat.cast_pos.mpr (card_pos.mpr (hne x))
    rw [← sum_filter]
    simp only [filter_mem_eq_inter, univ_inter, sum_const, nsmul_eq_mul]
    exact mul_div_cancel₀ _ (ne_of_gt hp)
  calc
    _ = ∑ x, ∑ y, if y ∈ B x then j x / #(B x) else 0 :=
      sum_congr rfl fun x _ => (eq x).symm
    _ = ∑ y, ∑ x, if y ∈ B x then j x / #(B x) else 0 := sum_comm
    _ ≤ _ := sum_le_sum fun y _ => incoming y

#print axioms short_transversal
#print axioms ball_distribution
end P1085Review
