-- ===== converse layers (epoch 5) =====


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




section degcap
variable {n : ℕ} (K : Finset (Finset (Fin n))) (col : Fin n → Fin 3)

/-- In a rainbow edge, colour determines the point. -/
theorem p1157c_rainbow_inj {e : Finset (Fin n)} (he3 : e.card = 3) (hr : (e.image col).card = 3)
    {x y : Fin n} (hx : x ∈ e) (hy : y ∈ e) (hc : col x = col y) : x = y := by
  have hinj : Set.InjOn col e := by
    rw [← Finset.card_image_iff, hr, he3]
  exact hinj hx hy hc

/-- Every rainbow edge has a point of each colour. -/
theorem p1157c_rainbow_surj {e : Finset (Fin n)} (hr : (e.image col).card = 3) (i : Fin 3) :
    ∃ z ∈ e, col z = i := by
  have : e.image col = Finset.univ := by
    apply Finset.eq_univ_of_card; rw [hr]; simp
  have hi : i ∈ e.image col := by rw [this]; exact Finset.mem_univ _
  obtain ⟨z, hz, hzi⟩ := Finset.mem_image.mp hi
  exact ⟨z, hz, hzi⟩

/-- Linearity in the form used below: two members sharing two distinct points are equal. -/
theorem p1157c_lin_two
    (hLin : ∀ e ∈ K, ∀ f ∈ K, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    {e f : Finset (Fin n)} (he : e ∈ K) (hf : f ∈ K) {x y : Fin n} (hxy : x ≠ y)
    (hxe : x ∈ e) (hye : y ∈ e) (hxf : x ∈ f) (hyf : y ∈ f) : e = f := by
  apply hLin e he f hf {x, y} (Finset.card_pair hxy)
  · intro z hz; simp only [Finset.mem_insert, Finset.mem_singleton] at hz
    rcases hz with rfl | rfl <;> assumption
  · intro z hz; simp only [Finset.mem_insert, Finset.mem_singleton] at hz
    rcases hz with rfl | rfl <;> assumption

open Classical in
/-- The colour-i neighbours of x inside S. -/
noncomputable def p1157c_nbr (S : Finset (Fin n)) (x : Fin n) (i : Fin 3) : Finset (Fin n) :=
  S.filter (fun z => col z = i ∧ ∃ f ∈ K, x ∈ f ∧ z ∈ f)

open Classical in
/-- deg x ≤ number of colour-i neighbours, for i ≠ col x. -/
theorem p1157c_deg_le_nbr (S : Finset (Fin n)) (hS : ∀ e ∈ K, e ⊆ S)
    (hK3 : ∀ e ∈ K, e.card = 3) (hRain : ∀ e ∈ K, (e.image col).card = 3)
    (hLin : ∀ e ∈ K, ∀ f ∈ K, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (x : Fin n) (i : Fin 3) (hi : col x ≠ i) :
    (K.filter (fun f => x ∈ f)).card ≤ (p1157c_nbr K col S x i).card := by
  let pt : Finset (Fin n) → Fin n := fun f =>
    if h : ∃ z ∈ f, col z = i then h.choose else x
  have hpt : ∀ f ∈ K, pt f ∈ f ∧ col (pt f) = i := by
    intro f hf
    have h := p1157c_rainbow_surj col (hRain f hf) i
    simp only [pt, dif_pos h]
    exact h.choose_spec
  apply Finset.card_le_card_of_injOn pt
  · intro f hf
    rw [Finset.mem_coe, Finset.mem_filter] at hf
    obtain ⟨h1, h2⟩ := hpt f hf.1
    simp only [Finset.mem_coe, p1157c_nbr, Finset.mem_filter]
    exact ⟨hS f hf.1 h1, h2, f, hf.1, hf.2, h1⟩
  · intro f hf f' hf' heq
    rw [Finset.mem_coe, Finset.mem_filter] at hf hf'
    obtain ⟨h1, h2⟩ := hpt f hf.1
    obtain ⟨h1', h2'⟩ := hpt f' hf'.1
    have hne : x ≠ pt f := fun h => hi (h ▸ h2)
    exact p1157c_lin_two K hLin hf.1 hf'.1 hne hf.2 h1 hf'.2 (heq ▸ h1')


/-- |a ∪ b| ≤ |a| + |b| - k whenever k points lie in both (card form). -/
theorem p1157c_card_union_le {α : Type*} [DecidableEq α] (u v w : Finset α) (hw : w ⊆ u ∩ v) :
    (u ∪ v).card + w.card ≤ u.card + v.card := by
  have := Finset.card_union_add_card_inter u v
  have := Finset.card_le_card hw
  omega

open Classical in
/-- (H7b) core: in a (7,4)-free linear rainbow family, for an edge e ∋ a, b, g (distinct),
deg a + deg b + deg g ≤ |A| + |Γ| + 1, where A, Γ are the colour classes of a, g inside S. -/
theorem p1157c_degsum_le (S : Finset (Fin n)) (hS : ∀ e ∈ K, e ⊆ S)
    (hK3 : ∀ e ∈ K, e.card = 3) (hRain : ∀ e ∈ K, (e.image col).card = 3)
    (hLin : ∀ e ∈ K, ∀ f ∈ K, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (hFree : p1157c_Free74 K) (e : Finset (Fin n)) (he : e ∈ K) (a b g : Fin n)
    (ha : a ∈ e) (hb : b ∈ e) (hg : g ∈ e) (hab : a ≠ b) (hag : a ≠ g) (hbg : b ≠ g) :
    (K.filter (fun f => a ∈ f)).card + (K.filter (fun f => b ∈ f)).card +
      (K.filter (fun f => g ∈ f)).card ≤
      (S.filter (fun z => col z = col a)).card + (S.filter (fun z => col z = col g)).card + 1 := by
  have colne : ∀ x ∈ e, ∀ y ∈ e, x ≠ y → col x ≠ col y := fun x hx y hy hxy hc =>
    hxy (p1157c_rainbow_inj col (hK3 e he) (hRain e he) hx hy hc)
  have cab := colne a ha b hb hab
  have cag := colne a ha g hg hag
  have cbg := colne b hb g hg hbg
  set Na := p1157c_nbr K col S a (col g)
  set Nb := p1157c_nbr K col S b (col g)
  set NA := p1157c_nbr K col S g (col a)
  set A := S.filter (fun z => col z = col a)
  set Γ := S.filter (fun z => col z = col g)
  have hda : (K.filter (fun f => a ∈ f)).card ≤ Na.card :=
    p1157c_deg_le_nbr K col S hS hK3 hRain hLin a (col g) cag
  have hdb : (K.filter (fun f => b ∈ f)).card ≤ Nb.card :=
    p1157c_deg_le_nbr K col S hS hK3 hRain hLin b (col g) cbg
  have hdg : (K.filter (fun f => g ∈ f)).card ≤ NA.card :=
    p1157c_deg_le_nbr K col S hS hK3 hRain hLin g (col a) (Ne.symm cag)
  have hUΓ : Na ∪ Nb ⊆ Γ := by
    intro z hz
    simp only [Na, Nb, Γ, p1157c_nbr, Finset.mem_union, Finset.mem_filter] at hz ⊢
    rcases hz with h | h <;> exact ⟨h.1, h.2.1⟩
  have hNAA : NA ⊆ A := by
    intro z hz
    simp only [NA, A, p1157c_nbr, Finset.mem_filter] at hz ⊢
    exact ⟨hz.1, hz.2.1⟩
  have hIU := Finset.card_union_add_card_inter Na Nb
  have hUc := Finset.card_le_card hUΓ
  set Z := (Na ∩ Nb).erase g
  have hZ : (Na ∩ Nb).card ≤ Z.card + 1 :=
    (Finset.card_le_card (Finset.insert_erase_subset g (Na ∩ Nb))).trans (Finset.card_insert_le _ _)
  -- the edge through b and z, and its colour-(col a) point
  let Gz : Fin n → Finset (Fin n) := fun z =>
    if h : ∃ f ∈ K, b ∈ f ∧ z ∈ f then h.choose else ∅
  let pt : Finset (Fin n) → Fin n := fun f =>
    if h : ∃ x ∈ f, col x = col a then h.choose else a
  have hGz : ∀ z ∈ Z, Gz z ∈ K ∧ b ∈ Gz z ∧ z ∈ Gz z := by
    intro z hz
    have hz' : z ∈ Nb := (Finset.mem_inter.mp (Finset.mem_of_mem_erase hz)).2
    simp only [Nb, p1157c_nbr, Finset.mem_filter] at hz'
    have h := hz'.2.2
    simp only [Gz, dif_pos h]
    exact h.choose_spec
  have hpt : ∀ f ∈ K, pt f ∈ f ∧ col (pt f) = col a := by
    intro f hf
    have h := p1157c_rainbow_surj col (hRain f hf) (col a)
    simp only [pt, dif_pos h]
    exact h.choose_spec
  -- the key claim
  have hmaps : ∀ z ∈ Z, pt (Gz z) ∈ A \ NA := by
    intro z hz
    obtain ⟨hzg, hzN⟩ := Finset.mem_erase.mp hz
    obtain ⟨hza, hzb⟩ := Finset.mem_inter.mp hzN
    obtain ⟨hGK, hbG, hzG⟩ := hGz z hz
    obtain ⟨hpG, hpc⟩ := hpt _ hGK
    set G := Gz z
    set az := pt G
    have hzS : z ∈ S := (Finset.mem_filter.mp hza).1
    have hzc : col z = col g := (Finset.mem_filter.mp hza).2.1
    obtain ⟨f, hfK, haf, hzf⟩ := (Finset.mem_filter.mp hza).2.2
    have hz_e : z ∉ e := fun h => hzg (p1157c_rainbow_inj col (hK3 e he) (hRain e he) h hg hzc)
    have haz_b : az ≠ b := fun h => cab (h ▸ hpc).symm
    refine Finset.mem_sdiff.mpr ⟨Finset.mem_filter.mpr ⟨hS G hGK hpG, hpc⟩, ?_⟩
    intro hNA
    obtain ⟨_, _, h, hhK, hgh, hazh⟩ := Finset.mem_filter.mp hNA
    -- distinctness of e, f, G, h
    have d_ef : e ≠ f := fun h' => hz_e (h' ▸ hzf)
    have d_eG : e ≠ G := fun h' => hz_e (h' ▸ hzG)
    have d_fG : f ≠ G := by
      intro h'
      have : f = e := p1157c_lin_two K hLin hfK he hab haf (h' ▸ hbG) ha hb
      exact d_ef this.symm
    have d_eh : e ≠ h := by
      intro h'
      have haz_e : az ∈ e := h' ▸ hazh
      have : az = a := p1157c_rainbow_inj col (hK3 e he) (hRain e he) haz_e ha hpc
      have : G = e := p1157c_lin_two K hLin hGK he hab (this ▸ hpG) hbG ha hb
      exact d_eG this.symm
    have d_fh : f ≠ h := by
      intro h'
      have : f = e := p1157c_lin_two K hLin hfK he hag haf (h' ▸ hgh) ha hg
      exact d_ef this.symm
    have d_Gh : G ≠ h := by
      intro h'
      have : G = e := p1157c_lin_two K hLin hGK he hbg hbG (h' ▸ hgh) hb hg
      exact d_eG this.symm
    have hfree := hFree e he f hfK G hGK h hhK d_ef d_eG d_eh d_fG d_fh d_Gh
    -- union bound ≤ 7
    have c1 := p1157c_card_union_le e f {a} (by
      intro x hx; rw [Finset.mem_singleton] at hx; subst hx; exact Finset.mem_inter.mpr ⟨ha, haf⟩)
    have hbz : b ≠ z := fun h' => hz_e (h' ▸ hb)
    have c2 := p1157c_card_union_le (e ∪ f) G {b, z} (by
      intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl
      · exact Finset.mem_inter.mpr ⟨Finset.mem_union_left _ hb, hbG⟩
      · exact Finset.mem_inter.mpr ⟨Finset.mem_union_right _ hzf, hzG⟩)
    have hgaz : g ≠ az := fun h' => cag (h' ▸ hpc).symm
    have c3 := p1157c_card_union_le (e ∪ f ∪ G) h {g, az} (by
      intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl
      · exact Finset.mem_inter.mpr ⟨Finset.mem_union_left _ (Finset.mem_union_left _ hg), hgh⟩
      · exact Finset.mem_inter.mpr ⟨Finset.mem_union_right _ hpG, hazh⟩)
    rw [Finset.card_singleton] at c1
    rw [Finset.card_pair hbz] at c2
    rw [Finset.card_pair hgaz] at c3
    rw [hK3 e he, hK3 f hfK] at c1
    rw [hK3 G hGK] at c2
    rw [hK3 h hhK] at c3
    omega
  have hinj : Set.InjOn (fun z => pt (Gz z)) Z := by
    intro z hz z' hz' heq
    obtain ⟨hGK, hbG, hzG⟩ := hGz z hz
    obtain ⟨hGK', hbG', hzG'⟩ := hGz z' hz'
    obtain ⟨hpG, hpc⟩ := hpt _ hGK
    obtain ⟨hpG', hpc'⟩ := hpt _ hGK'
    simp only at heq
    have haz_b : pt (Gz z) ≠ b := fun h => cab (h ▸ hpc).symm
    have hGG : Gz z = Gz z' :=
      p1157c_lin_two K hLin hGK hGK' haz_b hpG hbG (heq ▸ hpG') hbG'
    have hzc : col z = col g :=
      (Finset.mem_filter.mp (Finset.mem_inter.mp (Finset.mem_of_mem_erase hz)).1).2.1
    have hzc' : col z' = col g :=
      (Finset.mem_filter.mp (Finset.mem_inter.mp (Finset.mem_of_mem_erase hz')).1).2.1
    exact p1157c_rainbow_inj col (hK3 _ hGK) (hRain _ hGK) hzG (hGG ▸ hzG') (hzc.trans hzc'.symm)
  have hZle := Finset.card_le_card_of_injOn (fun z => pt (Gz z)) (fun z hz => hmaps z hz) hinj
  rw [Finset.card_sdiff_of_subset hNAA] at hZle
  have := Finset.card_le_card hNAA
  omega

end degcap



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
