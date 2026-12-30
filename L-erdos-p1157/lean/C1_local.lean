import Mathlib
set_option linter.deprecated false
set_option linter.unusedVariables false

open Finset

/-! Layer 1 of the converse (node at s = 4 ⇒ BES(7,4)): consequences of (7,4)-freeness. -/

/-- A family is (7,4)-free: no 4 pairwise distinct members whose union has ≤ 7 points. -/
def p1157c_Free74 {n : ℕ} (K : Finset (Finset (Fin n))) : Prop :=
  ∀ e1 ∈ K, ∀ e2 ∈ K, ∀ e3 ∈ K, ∀ e4 ∈ K, e1 ≠ e2 → e1 ≠ e3 → e1 ≠ e4 → e2 ≠ e3 → e2 ≠ e4 →
    e3 ≠ e4 → 7 < (e1 ∪ e2 ∪ e3 ∪ e4).card

/-- If a set W with |W| ≤ 7 contains 4 members of a family, the family is not (7,4)-free. -/
theorem p1157c_not_free_of_four {n : ℕ} (K : Finset (Finset (Fin n))) (W : Finset (Fin n))
    (hW : W.card ≤ 7) (h4 : 4 ≤ (K.filter (· ⊆ W)).card) : ¬ p1157c_Free74 K := by
  intro hF
  obtain ⟨T, hT, hTc⟩ := Finset.exists_subset_card_eq h4
  obtain ⟨e1, e2, e3, e4, h12, h13, h14, h23, h24, h34, rfl⟩ : ∃ a b c d, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧
      b ≠ c ∧ b ≠ d ∧ c ≠ d ∧ T = {a, b, c, d} := by
    rw [Finset.card_eq_succ] at hTc
    obtain ⟨a, T', haT', rfl, hT'⟩ := hTc
    obtain ⟨b, c, d, hbc, hbd, hcd, rfl⟩ := Finset.card_eq_three.mp hT'
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at haT'
    exact ⟨a, b, c, d, haT'.1, haT'.2.1, haT'.2.2, hbc, hbd, hcd, rfl⟩
  have m : ∀ x ∈ ({e1, e2, e3, e4} : Finset (Finset (Fin n))), x ∈ K ∧ x ⊆ W := fun x hx => by
    have := hT hx; rw [Finset.mem_filter] at this; exact this
  have m1 := m e1 (by simp); have m2 := m e2 (by simp)
  have m3 := m e3 (by simp); have m4 := m e4 (by simp)
  have hsub : e1 ∪ e2 ∪ e3 ∪ e4 ⊆ W :=
    Finset.union_subset (Finset.union_subset (Finset.union_subset m1.2 m2.2) m3.2) m4.2
  have := hF e1 m1.1 e2 m2.1 e3 m3.1 e4 m4.1 h12 h13 h14 h23 h24 h34
  have := Finset.card_le_card hsub
  omega

/-- The node's conclusion (C) at s = 4 contradicts (7,4)-freeness of E. -/
theorem p1157c_conclusion_absurd {n : ℕ} (E F : Finset (Finset (Fin n))) (hE : p1157c_Free74 E)
    (W : Finset (Fin n)) (hW : W.card ≤ 4 + 3)
    (hk : 2 * W.card + 4 ≤ 3 * (E.filter (· ⊆ W)).card + 6)
    (J : Finset (Finset (Fin n))) (hJ : J ⊆ E.filter (· ⊆ W)) (hJu : (J.biUnion id).card = 6) :
    False := by
  have hJW : J.biUnion id ⊆ W := by
    intro x hx
    obtain ⟨e, he, hxe⟩ := Finset.mem_biUnion.mp hx
    exact (Finset.mem_filter.mp (hJ he)).2 hxe
  have h6 := Finset.card_le_card hJW
  exact p1157c_not_free_of_four E W (by omega) (by omega) hE

/-- (H10) from (7,4)-freeness: every triangle J of F ⊆ E is closed in E with W = ∪J. -/
theorem p1157c_closed_of_free {n : ℕ} (E F : Finset (Finset (Fin n))) (hFE : F ⊆ E)
    (hE3 : ∀ e ∈ E, e.card = 3) (hE : p1157c_Free74 E) (J : Finset (Finset (Fin n)))
    (hJ : J ∈ (F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)) :
    ∃ W : Finset (Fin n), J.biUnion id ⊆ W ∧ W.card ≤ 4 + 2 ∧
      W.card ≤ (E.filter (· ⊆ W)).card + 3 ∧ (E.filter (· ⊆ W)).card < 4 ∧
      ∀ e ∈ E, 2 ≤ (e ∩ W).card → e ⊆ W := by
  rw [Finset.mem_filter, Finset.mem_powersetCard] at hJ
  obtain ⟨⟨hJF, hJc⟩, hJu⟩ := hJ
  set W := J.biUnion id with hWdef
  have hJsub : J ⊆ E.filter (· ⊆ W) := by
    intro f hf
    rw [Finset.mem_filter]
    exact ⟨hFE (hJF hf), fun y hy => Finset.mem_biUnion.mpr ⟨f, hf, hy⟩⟩
  have hJc' := Finset.card_le_card hJsub
  have hlt : (E.filter (· ⊆ W)).card < 4 := by
    by_contra h
    exact p1157c_not_free_of_four E W (by omega) (by omega) hE
  refine ⟨W, subset_refl _, by omega, by omega, hlt, ?_⟩
  intro e he h2
  by_contra hne
  have heJ : e ∉ J := fun h => hne (fun y hy => Finset.mem_biUnion.mpr ⟨e, h, hy⟩)
  have hU := Finset.card_union_add_card_inter W e
  have hI : (W ∩ e).card = (e ∩ W).card := by rw [Finset.inter_comm]
  have he3 := hE3 e he
  have hsub : insert e J ⊆ E.filter (· ⊆ W ∪ e) := by
    intro f hf
    rw [Finset.mem_insert] at hf
    rw [Finset.mem_filter]
    rcases hf with rfl | hf
    · exact ⟨he, Finset.subset_union_right⟩
    · exact ⟨hFE (hJF hf), fun y hy =>
        Finset.mem_union_left _ (Finset.mem_biUnion.mpr ⟨f, hf, hy⟩)⟩
  have hc := Finset.card_le_card hsub
  rw [Finset.card_insert_of_notMem heJ, hJc] at hc
  exact p1157c_not_free_of_four E (W ∪ e) (by omega) hc hE
