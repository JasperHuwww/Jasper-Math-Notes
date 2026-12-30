import Mathlib
set_option linter.deprecated false
set_option linter.unusedVariables false

open Finset

section prune
variable {n : ℕ}

/-- Triangle family T(K) = 3-subsets of K with union of size 6 (as in the node). -/
def p1157c_T (K : Finset (Finset (Fin n))) : Finset (Finset (Finset (Fin n))) :=
  (K.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)

/-- Number of triangles of K through e. -/
def p1157c_tdeg (K : Finset (Finset (Fin n))) (e : Finset (Fin n)) : ℕ :=
  ((p1157c_T K).filter (fun J => e ∈ J)).card

theorem p1157c_T_mono {K L : Finset (Finset (Fin n))} (h : K ⊆ L) : p1157c_T K ⊆ p1157c_T L := by
  intro J hJ
  simp only [p1157c_T, Finset.mem_filter, Finset.mem_powersetCard] at hJ ⊢
  exact ⟨⟨hJ.1.1.trans h, hJ.1.2⟩, hJ.2⟩

theorem p1157c_T_sub (G F : Finset (Finset (Fin n))) (h : G ⊆ F) :
    p1157c_T G = (p1157c_T F).filter (fun J => J ⊆ G) := by
  ext J
  simp only [p1157c_T, Finset.mem_filter, Finset.mem_powersetCard]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨⟨⟨h1.trans h, h2⟩, h3⟩, h1⟩
  · rintro ⟨⟨⟨h1, h2⟩, h3⟩, h4⟩; exact ⟨⟨h4, h2⟩, h3⟩

theorem p1157c_T_erase (K : Finset (Finset (Fin n))) (e : Finset (Fin n)) :
    (p1157c_T K).card = (p1157c_T (K.erase e)).card + p1157c_tdeg K e := by
  have h := Finset.card_filter_add_card_filter_not (s := p1157c_T K) (fun J => e ∈ J)
  have hEq : (p1157c_T K).filter (fun J => ¬ e ∈ J) = p1157c_T (K.erase e) := by
    rw [p1157c_T_sub (K.erase e) K (Finset.erase_subset e K)]
    ext J
    simp only [Finset.mem_filter, p1157c_T, Finset.mem_powersetCard]
    constructor
    · rintro ⟨h, hne⟩
      exact ⟨h, fun x hx => Finset.mem_erase.mpr ⟨fun hxe => hne (hxe ▸ hx), h.1.1 hx⟩⟩
    · rintro ⟨h, hsub⟩
      exact ⟨h, fun he => (Finset.mem_erase.mp (hsub he)).1 rfl⟩
  rw [hEq] at h
  rw [p1157c_tdeg]
  omega

/-- Pruning: there is F ⊆ K whose edges all lie in ≥ k triangles of F, losing ≤ k|K| triangles. -/
theorem p1157c_prune (k : ℕ) : ∀ K : Finset (Finset (Fin n)), ∃ F ⊆ K,
    (∀ e ∈ F, k ≤ p1157c_tdeg F e) ∧ (p1157c_T K).card ≤ (p1157c_T F).card + k * K.card := by
  intro K
  induction' hK : K.card with m ih generalizing K
  · refine ⟨K, subset_refl _, ?_, by omega⟩
    intro e he
    rw [Finset.card_eq_zero] at hK
    simp [hK] at he
  · by_cases hall : ∀ e ∈ K, k ≤ p1157c_tdeg K e
    · exact ⟨K, subset_refl _, hall, by omega⟩
    · push_neg at hall
      obtain ⟨e, he, hlt⟩ := hall
      have hc : (K.erase e).card = m := by rw [Finset.card_erase_of_mem he, hK]; rfl
      obtain ⟨F, hF, hmin, htri⟩ := ih (K.erase e) hc
      refine ⟨F, hF.trans (Finset.erase_subset e K), hmin, ?_⟩
      rw [p1157c_T_erase K e]
      have : k * (m + 1) = k * m + k := by ring
      omega

/-- Robustness from minimum triangle degree: k(|F|-|G|) ≤ 3(tri F - tri G). -/
theorem p1157c_robust (F : Finset (Finset (Fin n))) (k : ℕ) (hmin : ∀ e ∈ F, k ≤ p1157c_tdeg F e)
    (G : Finset (Finset (Fin n))) (hG : G ⊆ F) :
    k * (F.card - G.card) + 3 * (p1157c_T G).card ≤ 3 * (p1157c_T F).card := by
  set D := F \ G
  have hD : D.card = F.card - G.card := Finset.card_sdiff_of_subset hG
  have hsplit := Finset.card_filter_add_card_filter_not (s := p1157c_T F) (fun J => J ⊆ G)
  rw [← p1157c_T_sub G F hG] at hsplit
  -- Σ_{e∈D} tdeg F e ≤ 3·#{J ∈ T F : ¬ J ⊆ G}
  have hsum : ∑ e ∈ D, p1157c_tdeg F e ≤ 3 * ((p1157c_T F).filter (fun J => ¬ J ⊆ G)).card := by
    have h1 : ∑ e ∈ D, p1157c_tdeg F e = ∑ J ∈ p1157c_T F, (D.filter (fun e => e ∈ J)).card := by
      simp only [p1157c_tdeg, Finset.card_filter]
      exact Finset.sum_comm
    rw [h1, ← Finset.sum_filter_add_sum_filter_not (p1157c_T F) (fun J => J ⊆ G)]
    have h2 : ∑ J ∈ (p1157c_T F).filter (fun J => J ⊆ G), (D.filter (fun e => e ∈ J)).card = 0 := by
      apply Finset.sum_eq_zero
      intro J hJ
      rw [Finset.mem_filter] at hJ
      rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro e he heJ
      exact (Finset.mem_sdiff.mp he).2 (hJ.2 heJ)
    rw [h2, zero_add, mul_comm, ← smul_eq_mul, ← Finset.sum_const]
    apply Finset.sum_le_sum
    intro J hJ
    rw [Finset.mem_filter, p1157c_T, Finset.mem_filter, Finset.mem_powersetCard] at hJ
    calc (D.filter (fun e => e ∈ J)).card ≤ J.card :=
          Finset.card_le_card (fun e he => (Finset.mem_filter.mp he).2)
      _ = 3 := hJ.1.1.2
  have hlow : k * D.card ≤ ∑ e ∈ D, p1157c_tdeg F e := by
    rw [mul_comm, ← smul_eq_mul, ← Finset.sum_const]
    exact Finset.sum_le_sum (fun e he => hmin e (Finset.mem_sdiff.mp he).1)
  rw [← hD]
  omega

end prune

section peel
variable {n : ℕ}

/-- Edges of E inside V. -/
def p1157c_ind (E : Finset (Finset (Fin n))) (V : Finset (Fin n)) : Finset (Finset (Fin n)) :=
  E.filter (fun e => e ⊆ V)

/-- Degree of x in E[V]. -/
def p1157c_degIn (E : Finset (Finset (Fin n))) (V : Finset (Fin n)) (x : Fin n) : ℕ :=
  ((p1157c_ind E V).filter (fun e => x ∈ e)).card

theorem p1157c_ind_erase (E : Finset (Finset (Fin n))) (V : Finset (Fin n)) (x : Fin n) :
    (p1157c_ind E V).card ≤ (p1157c_ind E (V.erase x)).card + p1157c_degIn E V x := by
  have h := Finset.card_filter_add_card_filter_not (s := p1157c_ind E V) (fun e => x ∈ e)
  have hsub : (p1157c_ind E V).filter (fun e => ¬ x ∈ e) ⊆ p1157c_ind E (V.erase x) := by
    intro e he
    simp only [p1157c_ind, Finset.mem_filter] at he ⊢
    exact ⟨he.1.1, fun y hy => Finset.mem_erase.mpr ⟨fun hyx => he.2 (hyx ▸ hy), he.1.2 hy⟩⟩
  have := Finset.card_le_card hsub
  rw [p1157c_degIn]
  omega

/-- Peeling: some V ⊆ V₀ has minimum degree ≥ k in E[V] and loses ≤ k|V₀| edges. -/
theorem p1157c_peel (E : Finset (Finset (Fin n))) (k : ℕ) : ∀ V₀ : Finset (Fin n), ∃ V ⊆ V₀,
    (∀ x ∈ V, k ≤ p1157c_degIn E V x) ∧
      (p1157c_ind E V₀).card ≤ (p1157c_ind E V).card + k * V₀.card := by
  intro V₀
  induction' hV : V₀.card with m ih generalizing V₀
  · refine ⟨V₀, subset_refl _, ?_, by omega⟩
    intro x hx; rw [Finset.card_eq_zero] at hV; simp [hV] at hx
  · by_cases hall : ∀ x ∈ V₀, k ≤ p1157c_degIn E V₀ x
    · exact ⟨V₀, subset_refl _, hall, by omega⟩
    · push_neg at hall
      obtain ⟨x, hx, hlt⟩ := hall
      have hc : (V₀.erase x).card = m := by rw [Finset.card_erase_of_mem hx, hV]; rfl
      obtain ⟨V, hVs, hmin, hcnt⟩ := ih (V₀.erase x) hc
      refine ⟨V, hVs.trans (Finset.erase_subset x V₀), hmin, ?_⟩
      have := p1157c_ind_erase E V₀ x
      have : k * (m + 1) = k * m + k := by ring
      omega

/-- (H6) from minimum degree in a 3-uniform family: k|D| ≤ 3·#{e ⊆ V : e ∩ D ≠ ∅}. -/
theorem p1157c_H6 (E : Finset (Finset (Fin n))) (hE3 : ∀ e ∈ E, e.card = 3) (V : Finset (Fin n))
    (k : ℕ) (hmin : ∀ x ∈ V, k ≤ p1157c_degIn E V x) (D : Finset (Fin n)) (hD : D ⊆ V) :
    k * D.card ≤ 3 * (E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D)).card := by
  have hlow : k * D.card ≤ ∑ x ∈ D, p1157c_degIn E V x := by
    rw [mul_comm, ← smul_eq_mul, ← Finset.sum_const]
    exact Finset.sum_le_sum (fun x hx => hmin x (hD hx))
  have h1 : ∑ x ∈ D, p1157c_degIn E V x = ∑ e ∈ p1157c_ind E V, (D.filter (fun x => x ∈ e)).card := by
    simp only [p1157c_degIn, Finset.card_filter]
    exact Finset.sum_comm
  have hfil : E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D) =
      (p1157c_ind E V).filter (fun e => ¬ Disjoint e D) := by
    ext e; simp [p1157c_ind, and_assoc]
  rw [hfil]
  have h2 : ∑ e ∈ p1157c_ind E V, (D.filter (fun x => x ∈ e)).card ≤
      ∑ e ∈ (p1157c_ind E V).filter (fun e => ¬ Disjoint e D), 3 := by
    rw [← Finset.sum_filter_add_sum_filter_not (p1157c_ind E V) (fun e => ¬ Disjoint e D)]
    have h0 : ∑ e ∈ (p1157c_ind E V).filter (fun e => ¬ ¬ Disjoint e D),
        (D.filter (fun x => x ∈ e)).card = 0 := by
      apply Finset.sum_eq_zero
      intro e he
      rw [Finset.mem_filter, not_not] at he
      rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro x hx hxe
      exact Finset.disjoint_left.mp he.2 hxe hx
    rw [h0, add_zero]
    apply Finset.sum_le_sum
    intro e he
    rw [Finset.mem_filter, p1157c_ind, Finset.mem_filter] at he
    calc (D.filter (fun x => x ∈ e)).card ≤ e.card :=
          Finset.card_le_card (fun x hx => (Finset.mem_filter.mp hx).2)
      _ = 3 := hE3 e he.1.1
  rw [Finset.sum_const, smul_eq_mul] at h2
  omega

end peel
