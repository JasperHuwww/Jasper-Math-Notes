import Mathlib
set_option linter.deprecated false
set_option linter.unusedVariables false

open Finset

def p1157c_Free74 {n : ℕ} (K : Finset (Finset (Fin n))) : Prop :=
  ∀ e1 ∈ K, ∀ e2 ∈ K, ∀ e3 ∈ K, ∀ e4 ∈ K, e1 ≠ e2 → e1 ≠ e3 → e1 ≠ e4 → e2 ≠ e3 → e2 ≠ e4 →
    e3 ≠ e4 → 7 < (e1 ∪ e2 ∪ e3 ∪ e4).card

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
