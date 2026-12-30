
section hyps
variable {n : ℕ}

open Classical in
/-- (H4c): in a linear rainbow family, |E[U]| ≤ |U_i|·|U_j| for i ≠ j. -/
theorem p1157c_H4c (E : Finset (Finset (Fin n))) (col : Fin n → Fin 3)
    (hE3 : ∀ e ∈ E, e.card = 3) (hRain : ∀ e ∈ E, (e.image col).card = 3)
    (hLin : ∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (U : Finset (Fin n)) (i j : Fin 3) (hij : i ≠ j) :
    (E.filter (· ⊆ U)).card ≤ (U.filter (fun x => col x = i)).card * (U.filter (fun x => col x = j)).card := by
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn
    have : E.filter (· ⊆ U) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro e he _
      have h3 := hE3 e he
      have h0 : e.card ≤ 0 := by
        have := Finset.card_le_univ e
        rwa [Fintype.card_fin] at this
      omega
    rw [this]; simp
  let d : Fin n := ⟨0, hn⟩
  let pt : Fin 3 → Finset (Fin n) → Fin n := fun k f =>
    if h : ∃ z ∈ f, col z = k then h.choose else d
  have hpt : ∀ f ∈ E, ∀ k, pt k f ∈ f ∧ col (pt k f) = k := by
    intro f hf k
    have h := p1157c_rainbow_surj col (hRain f hf) k
    simp only [pt, dif_pos h]
    exact h.choose_spec
  rw [← Finset.card_product]
  apply Finset.card_le_card_of_injOn (fun f => (pt i f, pt j f))
  · intro f hf
    rw [Finset.mem_coe, Finset.mem_filter] at hf
    obtain ⟨hi1, hi2⟩ := hpt f hf.1 i
    obtain ⟨hj1, hj2⟩ := hpt f hf.1 j
    simp only [Finset.mem_coe, Finset.mem_product, Finset.mem_filter]
    exact ⟨⟨hf.2 hi1, hi2⟩, hf.2 hj1, hj2⟩
  · intro f hf f' hf' heq
    rw [Finset.mem_coe, Finset.mem_filter] at hf hf'
    simp only [Prod.mk.injEq] at heq
    obtain ⟨hi1, hi2⟩ := hpt f hf.1 i
    obtain ⟨hj1, hj2⟩ := hpt f hf.1 j
    obtain ⟨hi1', -⟩ := hpt f' hf'.1 i
    obtain ⟨hj1', -⟩ := hpt f' hf'.1 j
    have hne : pt i f ≠ pt j f := fun h => hij (hi2 ▸ hj2 ▸ congrArg col h)
    exact p1157c_lin_two E hLin hf.1 hf'.1 hne hi1 hj1 (heq.1 ▸ hi1') (heq.2 ▸ hj1')

open Classical in
/-- (H4b): if every vertex of V has ≥ k ≥ 1 edges inside V, every colour class of V has ≥ k vertices. -/
theorem p1157c_H4b (E : Finset (Finset (Fin n))) (col : Fin n → Fin 3)
    (hE3 : ∀ e ∈ E, e.card = 3) (hRain : ∀ e ∈ E, (e.image col).card = 3)
    (hLin : ∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (V : Finset (Fin n)) (k : ℕ) (hk : 1 ≤ k) (hmin : ∀ x ∈ V, k ≤ p1157c_degIn E V x)
    (hV : V.Nonempty) (i : Fin 3) : k ≤ (V.filter (fun x => col x = i)).card := by
  set K := p1157c_ind E V
  have hK3 : ∀ e ∈ K, e.card = 3 := fun e he => hE3 e (Finset.mem_filter.mp he).1
  have hKR : ∀ e ∈ K, (e.image col).card = 3 := fun e he => hRain e (Finset.mem_filter.mp he).1
  have hKL : ∀ e ∈ K, ∀ f ∈ K, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f :=
    fun e he f hf => hLin e (Finset.mem_filter.mp he).1 f (Finset.mem_filter.mp hf).1
  have hKS : ∀ e ∈ K, e ⊆ V := fun e he => (Finset.mem_filter.mp he).2
  have nbr_sub : ∀ x, p1157c_nbr K col V x i ⊆ V.filter (fun z => col z = i) := by
    intro x z hz
    simp only [p1157c_nbr, Finset.mem_filter] at hz ⊢
    exact ⟨hz.1, hz.2.1⟩
  -- from any vertex whose colour differs from i
  have from_vertex : ∀ x ∈ V, col x ≠ i → k ≤ (V.filter (fun z => col z = i)).card := by
    intro x hx hxi
    have h1 : k ≤ (K.filter (fun e => x ∈ e)).card := hmin x hx
    have h2 := p1157c_deg_le_nbr K col V hKS hK3 hKR hKL x i hxi
    have h3 := Finset.card_le_card (nbr_sub x)
    omega
  obtain ⟨x, hx⟩ := hV
  by_cases hxi : col x = i
  · -- take an edge at x inside V and a point of another colour on it
    have h1 : k ≤ (K.filter (fun e => x ∈ e)).card := hmin x hx
    obtain ⟨f, hf⟩ : ((K.filter (fun e => x ∈ e))).Nonempty := Finset.card_pos.mp (by omega)
    rw [Finset.mem_filter] at hf
    obtain ⟨y, hy, hyc⟩ := p1157c_rainbow_surj col (hKR f hf.1) (i + 1)
    have hyi : col y ≠ i := by rw [hyc]; omega
    exact from_vertex y (hKS f hf.1 hy) hyi
  · exact from_vertex x hx hxi

open Classical in
/-- Summed degree cap: 3·Σ_{x∈e} deg x ≤ 2|S| + 3 for a (7,4)-free linear rainbow family inside S. -/
theorem p1157c_H7b (E : Finset (Finset (Fin n))) (col : Fin n → Fin 3) (S : Finset (Fin n))
    (hS : ∀ e ∈ E, e ⊆ S) (hE3 : ∀ e ∈ E, e.card = 3) (hRain : ∀ e ∈ E, (e.image col).card = 3)
    (hLin : ∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (hFree : p1157c_Free74 E) (e : Finset (Fin n)) (he : e ∈ E) :
    3 * ∑ x ∈ e, (E.filter (fun f => x ∈ f)).card ≤ 2 * S.card + 3 := by
  obtain ⟨a, b, g, hab, hag, hbg, rfl⟩ := Finset.card_eq_three.mp (hE3 e he)
  have ha : a ∈ ({a, b, g} : Finset (Fin n)) := by simp
  have hb : b ∈ ({a, b, g} : Finset (Fin n)) := by simp
  have hg : g ∈ ({a, b, g} : Finset (Fin n)) := by simp
  have h1 := p1157c_degsum_le E col S hS hE3 hRain hLin hFree _ he a b g ha hb hg hab hag hbg
  have h2 := p1157c_degsum_le E col S hS hE3 hRain hLin hFree _ he b a g hb ha hg hab.symm hbg hag
  have h3 := p1157c_degsum_le E col S hS hE3 hRain hLin hFree _ he a g b ha hg hb hag hab hbg.symm
  have hsum : ∑ x ∈ ({a, b, g} : Finset (Fin n)), (E.filter (fun f => x ∈ f)).card =
      (E.filter (fun f => a ∈ f)).card + (E.filter (fun f => b ∈ f)).card +
        (E.filter (fun f => g ∈ f)).card := by
    rw [Finset.sum_insert (by simp [hab, hag]), Finset.sum_insert (by simp [hbg]),
      Finset.sum_singleton, add_assoc]
  have colne : ∀ x y : Fin n, x ∈ ({a, b, g} : Finset (Fin n)) → y ∈ ({a, b, g} : Finset (Fin n)) →
      x ≠ y → col x ≠ col y := fun x y hx hy hxy hc =>
    hxy (p1157c_rainbow_inj col (hE3 _ he) (hRain _ he) hx hy hc)
  have dAB : Disjoint (S.filter (fun z => col z = col a)) (S.filter (fun z => col z = col b)) :=
    Finset.disjoint_filter.mpr (fun z _ h1 h2 => colne a b ha hb hab (h1 ▸ h2))
  have dAG : Disjoint (S.filter (fun z => col z = col a)) (S.filter (fun z => col z = col g)) :=
    Finset.disjoint_filter.mpr (fun z _ h1 h2 => colne a g ha hg hag (h1 ▸ h2))
  have dBG : Disjoint (S.filter (fun z => col z = col b)) (S.filter (fun z => col z = col g)) :=
    Finset.disjoint_filter.mpr (fun z _ h1 h2 => colne b g hb hg hbg (h1 ▸ h2))
  have hU : (S.filter (fun z => col z = col a) ∪ S.filter (fun z => col z = col b) ∪
      S.filter (fun z => col z = col g)).card ≤ S.card :=
    Finset.card_le_card (Finset.union_subset (Finset.union_subset (Finset.filter_subset _ _)
      (Finset.filter_subset _ _)) (Finset.filter_subset _ _))
  rw [Finset.card_union_of_disjoint (Finset.disjoint_union_left.mpr ⟨dAG, dBG⟩),
    Finset.card_union_of_disjoint dAB] at hU
  rw [hsum]
  omega

/-- (H11) ingredient: tri F ≤ 9·|S|·|F| when all members lie in S. -/
theorem p1157c_tri_le_S (F : Finset (Finset (Fin n))) (S : Finset (Fin n)) (hS : ∀ e ∈ F, e ⊆ S)
    (hF3 : ∀ e ∈ F, e.card = 3)
    (hLin : ∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f) :
    ((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card ≤ 9 * S.card * F.card := by
  have hsub : (F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6) ⊆
      F.biUnion (fun e => (S ×ˢ (e ×ˢ e)).image
        (fun x => ({e, p1157_edgeThrough F x.2.1 x.1, p1157_edgeThrough F x.2.2 x.1} :
          Finset (Finset (Fin n))))) := by
    intro J hJ
    rw [Finset.mem_filter, Finset.mem_powersetCard] at hJ
    obtain ⟨⟨hJF, hJc⟩, hJu⟩ := hJ
    obtain ⟨e1, e2, e3, d12, d13, d23, rfl⟩ := Finset.card_eq_three.mp hJc
    have he1 : e1 ∈ F := hJF (by simp)
    have he2 : e2 ∈ F := hJF (by simp)
    have he3 : e3 ∈ F := hJF (by simp)
    rw [p1157_biUnion_three] at hJu
    have i12 := p1157_lin_inter_le_one F hLin e1 e2 he1 he2 d12
    have i13 := p1157_lin_inter_le_one F hLin e1 e3 he1 he3 d13
    have i23 := p1157_lin_inter_le_one F hLin e2 e3 he2 he3 d23
    have t := p1157_card_union3 e1 e2 e3
    have c1 := hF3 e1 he1
    have c2 := hF3 e2 he2
    have c3 := hF3 e3 he3
    obtain ⟨p, hp⟩ : (e1 ∩ e2).Nonempty := Finset.card_pos.mp (by omega)
    obtain ⟨q, hq⟩ : (e1 ∩ e3).Nonempty := Finset.card_pos.mp (by omega)
    obtain ⟨z, hz⟩ : (e2 ∩ e3).Nonempty := Finset.card_pos.mp (by omega)
    rw [Finset.mem_inter] at hp hq hz
    have h0 : e1 ∩ e2 ∩ e3 = ∅ := Finset.card_eq_zero.mp (by omega)
    have hz1 : z ∉ e1 := by
      intro hz1
      have hmem : z ∈ e1 ∩ e2 ∩ e3 := by
        rw [Finset.mem_inter, Finset.mem_inter]; exact ⟨⟨hz1, hz.1⟩, hz.2⟩
      rw [h0] at hmem
      simp at hmem
    have hpz : p ≠ z := fun h => hz1 (h ▸ hp.1)
    have hqz : q ≠ z := fun h => hz1 (h ▸ hq.1)
    have g2 := p1157_edgeThrough_eq F hLin p z e2 he2 hp.2 hz.1 hpz
    have g3 := p1157_edgeThrough_eq F hLin q z e3 he3 hq.2 hz.2 hqz
    rw [Finset.mem_biUnion]
    refine ⟨e1, he1, ?_⟩
    rw [Finset.mem_image]
    refine ⟨(z, (p, q)), ?_, ?_⟩
    · exact Finset.mem_product.mpr ⟨hS e2 he2 hz.1, Finset.mem_product.mpr ⟨hp.1, hq.1⟩⟩
    · show ({e1, p1157_edgeThrough F p z, p1157_edgeThrough F q z} :
          Finset (Finset (Fin n))) = {e1, e2, e3}
      rw [g2, g3]
  calc ((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card
      ≤ _ := Finset.card_le_card hsub
    _ ≤ _ := Finset.card_biUnion_le
    _ ≤ ∑ e ∈ F, 9 * S.card := by
        apply Finset.sum_le_sum
        intro e he
        calc _ ≤ (S ×ˢ (e ×ˢ e)).card := Finset.card_image_le
          _ = S.card * (e.card * e.card) := by rw [Finset.card_product, Finset.card_product]
          _ = 9 * S.card := by rw [hF3 e he]; ring
    _ = 9 * S.card * F.card := by rw [Finset.sum_const, smul_eq_mul]; ring

end hyps
