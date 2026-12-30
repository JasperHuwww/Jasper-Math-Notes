import Mathlib.Data.Fintype.BigOperators

/-! A finite independent check of the short finish after extraction in joint-rank §2. -/

namespace P1085Review
variable {X ι : Type*} [Fintype X] [Fintype ι] [DecidableEq ι]

/-- If every pair in the extracted family is separated by some free first label,
the product of those alphabet sizes bounds the family cardinality. -/
theorem freeLabelBound (p : ι → ℕ) (l : X → ∀ i, Fin (p i))
    (h : ∀ x y, x ≠ y → ∃ i, l x i ≠ l y i) :
    Fintype.card X ≤ ∏ i, p i := by
  have hinj : Function.Injective l := by
    intro x y heq
    by_contra hne
    obtain ⟨i, hi⟩ := h x y hne
    exact hi (congrFun heq i)
  simpa only [Fintype.card_pi, Fintype.card_fin] using
    Fintype.card_le_of_injective l hinj

#print axioms freeLabelBound
end P1085Review
