theorem p1157_lin_inter_le_one {n : ℕ} (E : Finset (Finset (Fin n)))
    (hLin : ∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (e f : Finset (Fin n)) (he : e ∈ E) (hf : f ∈ E) (hne : e ≠ f) : (e ∩ f).card ≤ 1 := by
  by_contra h
  have h' : 2 ≤ (e ∩ f).card := by omega
  obtain ⟨U, hU, hUc⟩ := Finset.exists_subset_card_eq h'
  exact hne (hLin e he f hf U hUc (hU.trans Finset.inter_subset_left)
    (hU.trans Finset.inter_subset_right))
theorem p1157_closed_insert_one {n : ℕ} (E : Finset (Finset (Fin n))) (W : Finset (Fin n))
    (x : Fin n) (hE : ∀ e ∈ E, e.card = 3)
    (hW : ∀ e ∈ E, 2 ≤ (e ∩ W).card → e ⊆ W) :
    E.filter (· ⊆ insert x W) = E.filter (· ⊆ W) := by
  ext e
  simp only [Finset.mem_filter]
  constructor
  · rintro ⟨he, hsub⟩
    refine ⟨he, hW e he ?_⟩
    have h1 : e ⊆ insert x (e ∩ W) := by
      intro y hy
      have hy' := hsub hy
      rw [Finset.mem_insert] at hy' ⊢
      rcases hy' with h | h
      · exact Or.inl h
      · exact Or.inr (Finset.mem_inter.mpr ⟨hy, h⟩)
    have h2 := Finset.card_le_card h1
    have h3 := Finset.card_insert_le x (e ∩ W)
    rw [hE e he] at h2
    omega
  · rintro ⟨he, hsub⟩
    exact ⟨he, hsub.trans (Finset.subset_insert x W)⟩
theorem p1157_s4_triangle_closed {n : ℕ} (E J : Finset (Finset (Fin n)))
    (hJE : J ⊆ E) (hJc : J.card = 3) (hJu : (J.biUnion id).card = 6)
    (W : Finset (Fin n)) (hTW : J.biUnion id ⊆ W) (hW : W.card ≤ 4 + 2)
    (hk : (E.filter (· ⊆ W)).card < 4)
    (hcl : ∀ e ∈ E, 2 ≤ (e ∩ W).card → e ⊆ W) :
    ∀ e ∈ E, 2 ≤ (e ∩ J.biUnion id).card → e ∈ J := by
  have hWT : J.biUnion id = W := Finset.eq_of_subset_of_card_le hTW (by omega)
  subst hWT
  intro e he h2
  have heT := hcl e he h2
  by_contra hne
  have hsub : insert e J ⊆ E.filter (· ⊆ J.biUnion id) := by
    intro f hf
    rw [Finset.mem_insert] at hf
    rw [Finset.mem_filter]
    rcases hf with hfe | hf
    · subst hfe
      exact ⟨he, heT⟩
    · exact ⟨hJE hf, fun y hy => Finset.mem_biUnion.mpr ⟨f, hf, hy⟩⟩
  have hc := Finset.card_le_card hsub
  rw [Finset.card_insert_eq_ite, if_neg hne, hJc] at hc
  omega
theorem p1157_closed_pair_third {n : ℕ} (E J : Finset (Finset (Fin n))) (T : Finset (Fin n))
    (hcl : ∀ e ∈ E, 2 ≤ (e ∩ T).card → e ∈ J)
    (e2 e3 g : Finset (Fin n)) (h2T : e2 ⊆ T) (h3T : e3 ⊆ T) (hg : g ∈ E)
    (hc2 : e2.card = 3) (hc3 : e3.card = 3) (hcg : g.card = 3)
    (h23 : (e2 ∩ e3).card ≤ 1) (hu : (e2 ∪ e3 ∪ g).card = 6) : g ∈ J := by
  apply hcl g hg
  have hA := Finset.card_union_add_card_inter e2 e3
  have hB := Finset.card_union_add_card_inter (e2 ∪ e3) g
  have hsub : (e2 ∪ e3) ∩ g ⊆ g ∩ T := by
    intro y hy
    rw [Finset.mem_inter] at hy ⊢
    refine ⟨hy.2, ?_⟩
    rcases Finset.mem_union.mp hy.1 with h | h
    · exact h2T h
    · exact h3T h
  have hC := Finset.card_le_card hsub
  omega
theorem p1157_s4_witness_of_nonclosed {n : ℕ} (E F J : Finset (Finset (Fin n)))
    (hJE : J ⊆ E) (hJc : J.card = 3) (hJu : (J.biUnion id).card = 6) (hJF : (J ∩ F).Nonempty)
    (e : Finset (Fin n)) (he : e ∈ E) (heJ : e ∉ J) (he3 : e.card = 3)
    (h2 : 2 ≤ (e ∩ J.biUnion id).card) :
    ∃ W : Finset (Fin n), W.card ≤ 4 + 3 ∧
      2 * W.card + 4 ≤ 3 * (E.filter (· ⊆ W)).card + 6 ∧
      ∃ J' ⊆ E.filter (· ⊆ W), J'.card = 3 ∧ (J'.biUnion id).card = 6 ∧ (J' ∩ F).Nonempty := by
  have hU := Finset.card_union_add_card_inter (J.biUnion id) e
  have hI : (J.biUnion id ∩ e).card = (e ∩ J.biUnion id).card := by rw [Finset.inter_comm]
  have hJsub : J ⊆ E.filter (· ⊆ J.biUnion id ∪ e) := by
    intro f hf
    rw [Finset.mem_filter]
    exact ⟨hJE hf, fun y hy => Finset.mem_union_left _ (Finset.mem_biUnion.mpr ⟨f, hf, hy⟩)⟩
  refine ⟨J.biUnion id ∪ e, by omega, ?_, J, hJsub, hJc, hJu, hJF⟩
  have hsub : insert e J ⊆ E.filter (· ⊆ J.biUnion id ∪ e) := by
    intro f hf
    rw [Finset.mem_insert] at hf
    rcases hf with hfe | hf
    · subst hfe
      rw [Finset.mem_filter]
      exact ⟨he, fun y hy => Finset.mem_union_right _ hy⟩
    · exact hJsub hf
  have hc := Finset.card_le_card hsub
  rw [Finset.card_insert_eq_ite, if_neg heJ, hJc] at hc
  omega
theorem p1157_witness_of_config {n : ℕ} (E F K J : Finset (Finset (Fin n))) (s : ℕ)
    (hFE : F ⊆ E) (hKF : K ⊆ F) (hKs : s ≤ K.card) (hKv : (K.biUnion id).card ≤ s + 3)
    (hJK : J ⊆ K) (hJc : J.card = 3) (hJu : (J.biUnion id).card = 6) :
    ∃ W : Finset (Fin n), W.card ≤ s + 3 ∧
      2 * W.card + s ≤ 3 * (E.filter (· ⊆ W)).card + 6 ∧
      ∃ J' ⊆ E.filter (· ⊆ W), J'.card = 3 ∧ (J'.biUnion id).card = 6 ∧ (J' ∩ F).Nonempty := by
  have hsub : K ⊆ E.filter (· ⊆ K.biUnion id) := by
    intro f hf
    rw [Finset.mem_filter]
    exact ⟨hFE (hKF hf), fun y hy => Finset.mem_biUnion.mpr ⟨f, hf, hy⟩⟩
  have hk := Finset.card_le_card hsub
  have hJne : J.Nonempty := by
    rw [← Finset.card_pos, hJc]
    omega
  obtain ⟨j, hj⟩ := hJne
  exact ⟨K.biUnion id, hKv, by omega, J, hJK.trans hsub, hJc, hJu,
    ⟨j, Finset.mem_inter.mpr ⟨hj, hKF (hJK hj)⟩⟩⟩
theorem p1157_card_union3 {α : Type*} [DecidableEq α] (a b c : Finset α) :
    (a ∪ b ∪ c).card + (a ∩ b).card + (a ∩ c).card + (b ∩ c).card
      = a.card + b.card + c.card + (a ∩ b ∩ c).card := by
  have h1 := Finset.card_union_add_card_inter a b
  have h2 := Finset.card_union_add_card_inter (a ∪ b) c
  have h3 : (a ∪ b) ∩ c = a ∩ c ∪ b ∩ c := by
    ext x; simp only [Finset.mem_union, Finset.mem_inter]; tauto
  have h4 := Finset.card_union_add_card_inter (a ∩ c) (b ∩ c)
  have h5 : a ∩ c ∩ (b ∩ c) = a ∩ b ∩ c := by
    ext x; simp only [Finset.mem_inter]; tauto
  rw [h3] at h2
  rw [h5] at h4
  omega
theorem p1157_aux_fourth {α : Type*} [DecidableEq α] (e1 e2 e3 e4 : Finset α)
    (h4c : e4.card = 3) (h14 : (e1 ∩ e4).card ≤ 1) (h24 : (e2 ∩ e4).card ≤ 1)
    (h34 : (e3 ∩ e4).card ≤ 1)
    (hT : 7 ≤ (e1 ∪ e2 ∪ e3).card) (hU : (e1 ∪ e2 ∪ e3 ∪ e4).card ≤ 7) :
    (e1 ∩ e4).card = 1 ∧ (e2 ∩ e4).card = 1 ∧ (e3 ∩ e4).card = 1 ∧
      (e1 ∩ e2 ∩ e4).card = 0 ∧ (e1 ∩ e3 ∩ e4).card = 0 ∧ (e2 ∩ e3 ∩ e4).card = 0 := by
  have hA := Finset.card_union_add_card_inter (e1 ∪ e2 ∪ e3) e4
  have hI : (e1 ∪ e2 ∪ e3) ∩ e4 = (e1 ∩ e4) ∪ (e2 ∩ e4) ∪ (e3 ∩ e4) := by
    ext x; simp only [Finset.mem_union, Finset.mem_inter]; tauto
  rw [hI] at hA
  have hB := p1157_card_union3 (e1 ∩ e4) (e2 ∩ e4) (e3 ∩ e4)
  have q1 : (e1 ∩ e4) ∩ (e2 ∩ e4) = e1 ∩ e2 ∩ e4 := by
    ext x; simp only [Finset.mem_inter]; tauto
  have q2 : (e1 ∩ e4) ∩ (e3 ∩ e4) = e1 ∩ e3 ∩ e4 := by
    ext x; simp only [Finset.mem_inter]; tauto
  have q3 : (e2 ∩ e4) ∩ (e3 ∩ e4) = e2 ∩ e3 ∩ e4 := by
    ext x; simp only [Finset.mem_inter]; tauto
  have q4 : (e1 ∩ e4) ∩ (e2 ∩ e4) ∩ (e3 ∩ e4) = e1 ∩ e2 ∩ e3 ∩ e4 := by
    ext x; simp only [Finset.mem_inter]; tauto
  rw [q4, q1, q2, q3] at hB
  have m1 : (e1 ∩ e2 ∩ e3 ∩ e4).card ≤ (e1 ∩ e2 ∩ e4).card :=
    Finset.card_le_card (fun x hx => by simp only [Finset.mem_inter] at hx ⊢; tauto)
  have m2 : (e1 ∩ e2 ∩ e3 ∩ e4).card ≤ (e1 ∩ e3 ∩ e4).card :=
    Finset.card_le_card (fun x hx => by simp only [Finset.mem_inter] at hx ⊢; tauto)
  have hle : ((e1 ∩ e4) ∪ (e2 ∩ e4) ∪ (e3 ∩ e4)).card ≤ e4.card :=
    Finset.card_le_card (fun x hx => by
      simp only [Finset.mem_union, Finset.mem_inter] at hx; tauto)
  omega
theorem p1157_four_edges_seven_points {α : Type*} [DecidableEq α] (e1 e2 e3 e4 : Finset α)
    (c1 : e1.card = 3) (c2 : e2.card = 3) (c3 : e3.card = 3) (c4 : e4.card = 3)
    (i12 : (e1 ∩ e2).card ≤ 1) (i13 : (e1 ∩ e3).card ≤ 1) (i14 : (e1 ∩ e4).card ≤ 1)
    (i23 : (e2 ∩ e3).card ≤ 1) (i24 : (e2 ∩ e4).card ≤ 1) (i34 : (e3 ∩ e4).card ≤ 1)
    (hU : (e1 ∪ e2 ∪ e3 ∪ e4).card ≤ 7) :
    (e1 ∪ e2 ∪ e3).card = 6 ∨ (e1 ∪ e2 ∪ e4).card = 6 ∨
      (e1 ∪ e3 ∪ e4).card = 6 ∨ (e2 ∪ e3 ∪ e4).card = 6 := by
  by_contra h
  simp only [not_or] at h
  obtain ⟨h123, h124, h134, h234⟩ := h
  have t123 := p1157_card_union3 e1 e2 e3
  have t134 := p1157_card_union3 e1 e3 e4
  have t234 := p1157_card_union3 e2 e3 e4
  have s123 : (e1 ∩ e2 ∩ e3).card ≤ (e1 ∩ e2).card :=
    Finset.card_le_card Finset.inter_subset_left
  have s134 : (e1 ∩ e3 ∩ e4).card ≤ (e1 ∩ e3).card :=
    Finset.card_le_card Finset.inter_subset_left
  have s234 : (e2 ∩ e3 ∩ e4).card ≤ (e2 ∩ e3).card :=
    Finset.card_le_card Finset.inter_subset_left
  have g123 : 7 ≤ (e1 ∪ e2 ∪ e3).card := by omega
  have g134 : 7 ≤ (e1 ∪ e3 ∪ e4).card := by omega
  have g234 : 7 ≤ (e2 ∪ e3 ∪ e4).card := by omega
  have hU1 : (e2 ∪ e3 ∪ e4 ∪ e1).card ≤ 7 := by
    rw [show e2 ∪ e3 ∪ e4 ∪ e1 = e1 ∪ e2 ∪ e3 ∪ e4 by
      ext x; simp only [Finset.mem_union]; tauto]
    exact hU
  have hU2 : (e1 ∪ e3 ∪ e4 ∪ e2).card ≤ 7 := by
    rw [show e1 ∪ e3 ∪ e4 ∪ e2 = e1 ∪ e2 ∪ e3 ∪ e4 by
      ext x; simp only [Finset.mem_union]; tauto]
    exact hU
  have i21 : (e2 ∩ e1).card ≤ 1 := by rw [Finset.inter_comm]; exact i12
  have i31 : (e3 ∩ e1).card ≤ 1 := by rw [Finset.inter_comm]; exact i13
  have i41 : (e4 ∩ e1).card ≤ 1 := by rw [Finset.inter_comm]; exact i14
  have i32 : (e3 ∩ e2).card ≤ 1 := by rw [Finset.inter_comm]; exact i23
  have i42 : (e4 ∩ e2).card ≤ 1 := by rw [Finset.inter_comm]; exact i24
  obtain ⟨a21, a31, -, z231, -, -⟩ :=
    p1157_aux_fourth e2 e3 e4 e1 c1 i21 i31 i41 g234 hU1
  obtain ⟨-, a32, -, -, -, -⟩ :=
    p1157_aux_fourth e1 e3 e4 e2 c2 i12 i32 i42 g134 hU2
  have a12 : (e1 ∩ e2).card = 1 := by rw [Finset.inter_comm]; exact a21
  have a13 : (e1 ∩ e3).card = 1 := by rw [Finset.inter_comm]; exact a31
  have a23 : (e2 ∩ e3).card = 1 := by rw [Finset.inter_comm]; exact a32
  have z123 : (e1 ∩ e2 ∩ e3).card = 0 := by
    rw [show e1 ∩ e2 ∩ e3 = e2 ∩ e3 ∩ e1 by
      ext x; simp only [Finset.mem_inter]; tauto]
    exact z231
  omega
theorem p1157_biUnion_three {α : Type*} [DecidableEq α] (a b c : Finset α) :
    ({a, b, c} : Finset (Finset α)).biUnion id = a ∪ b ∪ c := by
  ext x
  simp only [Finset.mem_biUnion, Finset.mem_insert, Finset.mem_singleton, id_eq,
    Finset.mem_union]
  constructor
  · rintro ⟨i, hi, hx⟩
    rcases hi with rfl | rfl | rfl
    · exact Or.inl (Or.inl hx)
    · exact Or.inl (Or.inr hx)
    · exact Or.inr hx
  · rintro ((hx | hx) | hx)
    · exact ⟨a, Or.inl rfl, hx⟩
    · exact ⟨b, Or.inr (Or.inl rfl), hx⟩
    · exact ⟨c, Or.inr (Or.inr rfl), hx⟩
theorem p1157_s4_witness_of_triple {n : ℕ} (E F : Finset (Finset (Fin n)))
    (a b c d : Finset (Fin n)) (hFE : F ⊆ E) (ha : a ∈ F) (hb : b ∈ F) (hc : c ∈ F)
    (hd : d ∈ F) (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hbc : b ≠ c) (hbd : b ≠ d)
    (hcd : c ≠ d) (h6 : (a ∪ b ∪ c).card = 6) (h7 : (a ∪ b ∪ c ∪ d).card ≤ 7) :
    ∃ W : Finset (Fin n), W.card ≤ 4 + 3 ∧
      2 * W.card + 4 ≤ 3 * (E.filter (· ⊆ W)).card + 6 ∧
      ∃ J ⊆ E.filter (· ⊆ W), J.card = 3 ∧ (J.biUnion id).card = 6 ∧ (J ∩ F).Nonempty := by
  have hsub4 : ({a, b, c, d} : Finset (Finset (Fin n))) ⊆ E.filter (· ⊆ a ∪ b ∪ c ∪ d) := by
    intro f hf
    simp only [Finset.mem_insert, Finset.mem_singleton] at hf
    rw [Finset.mem_filter]
    rcases hf with rfl | rfl | rfl | rfl
    · exact ⟨hFE ha, fun x hx => by simp only [Finset.mem_union]; tauto⟩
    · exact ⟨hFE hb, fun x hx => by simp only [Finset.mem_union]; tauto⟩
    · exact ⟨hFE hc, fun x hx => by simp only [Finset.mem_union]; tauto⟩
    · exact ⟨hFE hd, fun x hx => by simp only [Finset.mem_union]; tauto⟩
  have hc3 : ({b, c, d} : Finset (Finset (Fin n))).card = 3 :=
    Finset.card_eq_three.mpr ⟨b, c, d, hbc, hbd, hcd, rfl⟩
  have hnot : a ∉ ({b, c, d} : Finset (Finset (Fin n))) := by
    simp only [Finset.mem_insert, Finset.mem_singleton]; tauto
  have hc4 : ({a, b, c, d} : Finset (Finset (Fin n))).card = 4 := by
    rw [Finset.card_insert_eq_ite, if_neg hnot, hc3]
  have hk := Finset.card_le_card hsub4
  refine ⟨a ∪ b ∪ c ∪ d, by omega, by omega, {a, b, c}, ?_, ?_, ?_, ?_⟩
  · intro f hf
    apply hsub4
    simp only [Finset.mem_insert, Finset.mem_singleton] at hf ⊢
    tauto
  · exact Finset.card_eq_three.mpr ⟨a, b, c, hab, hac, hbc, rfl⟩
  · rw [p1157_biUnion_three]; exact h6
  · exact ⟨a, Finset.mem_inter.mpr ⟨Finset.mem_insert_self a _, ha⟩⟩
theorem p1157_s4_witness_of_four {n : ℕ} (E F : Finset (Finset (Fin n)))
    (hFE : F ⊆ E) (hE : ∀ e ∈ E, e.card = 3)
    (hLin : ∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (e1 e2 e3 e4 : Finset (Fin n)) (h1 : e1 ∈ F) (h2 : e2 ∈ F) (h3 : e3 ∈ F) (h4 : e4 ∈ F)
    (d12 : e1 ≠ e2) (d13 : e1 ≠ e3) (d14 : e1 ≠ e4) (d23 : e2 ≠ e3) (d24 : e2 ≠ e4)
    (d34 : e3 ≠ e4) (hU : (e1 ∪ e2 ∪ e3 ∪ e4).card ≤ 7) :
    ∃ W : Finset (Fin n), W.card ≤ 4 + 3 ∧
      2 * W.card + 4 ≤ 3 * (E.filter (· ⊆ W)).card + 6 ∧
      ∃ J ⊆ E.filter (· ⊆ W), J.card = 3 ∧ (J.biUnion id).card = 6 ∧ (J ∩ F).Nonempty := by
  have c1 := hE e1 (hFE h1)
  have c2 := hE e2 (hFE h2)
  have c3 := hE e3 (hFE h3)
  have c4 := hE e4 (hFE h4)
  have i12 := p1157_lin_inter_le_one E hLin e1 e2 (hFE h1) (hFE h2) d12
  have i13 := p1157_lin_inter_le_one E hLin e1 e3 (hFE h1) (hFE h3) d13
  have i14 := p1157_lin_inter_le_one E hLin e1 e4 (hFE h1) (hFE h4) d14
  have i23 := p1157_lin_inter_le_one E hLin e2 e3 (hFE h2) (hFE h3) d23
  have i24 := p1157_lin_inter_le_one E hLin e2 e4 (hFE h2) (hFE h4) d24
  have i34 := p1157_lin_inter_le_one E hLin e3 e4 (hFE h3) (hFE h4) d34
  rcases p1157_four_edges_seven_points e1 e2 e3 e4 c1 c2 c3 c4 i12 i13 i14 i23 i24 i34 hU
    with h | h | h | h
  · exact p1157_s4_witness_of_triple E F e1 e2 e3 e4 hFE h1 h2 h3 h4
      d12 d13 d14 d23 d24 d34 h hU
  · have hU' : (e1 ∪ e2 ∪ e4 ∪ e3).card ≤ 7 := by
      rw [show e1 ∪ e2 ∪ e4 ∪ e3 = e1 ∪ e2 ∪ e3 ∪ e4 by
        ext x; simp only [Finset.mem_union]; tauto]
      exact hU
    exact p1157_s4_witness_of_triple E F e1 e2 e4 e3 hFE h1 h2 h4 h3
      d12 d14 d13 d24 d23 d34.symm h hU'
  · have hU' : (e1 ∪ e3 ∪ e4 ∪ e2).card ≤ 7 := by
      rw [show e1 ∪ e3 ∪ e4 ∪ e2 = e1 ∪ e2 ∪ e3 ∪ e4 by
        ext x; simp only [Finset.mem_union]; tauto]
      exact hU
    exact p1157_s4_witness_of_triple E F e1 e3 e4 e2 hFE h1 h3 h4 h2
      d13 d14 d12 d34 d23.symm d24.symm h hU'
  · have hU' : (e2 ∪ e3 ∪ e4 ∪ e1).card ≤ 7 := by
      rw [show e2 ∪ e3 ∪ e4 ∪ e1 = e1 ∪ e2 ∪ e3 ∪ e4 by
        ext x; simp only [Finset.mem_union]; tauto]
      exact hU
    exact p1157_s4_witness_of_triple E F e2 e3 e4 e1 hFE h2 h3 h4 h1
      d23 d24 d12.symm d34 d13.symm d14.symm h hU'
open Classical in
noncomputable def p1157_edgeThrough {n : ℕ} (F : Finset (Finset (Fin n))) (p z : Fin n) :
    Finset (Fin n) :=
  if h : ∃ f ∈ F, p ∈ f ∧ z ∈ f then h.choose else ∅
theorem p1157_edgeThrough_eq {n : ℕ} (F : Finset (Finset (Fin n)))
    (hLin : ∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (p z : Fin n) (f : Finset (Fin n)) (hf : f ∈ F) (hp : p ∈ f) (hz : z ∈ f) (hpz : p ≠ z) :
    p1157_edgeThrough F p z = f := by
  have h : ∃ f ∈ F, p ∈ f ∧ z ∈ f := ⟨f, hf, hp, hz⟩
  rw [p1157_edgeThrough, dif_pos h]
  obtain ⟨hf0, hp0, hz0⟩ := h.choose_spec
  apply hLin _ hf0 f hf {p, z} (Finset.card_pair hpz)
  · intro x hx
    rw [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with hx | hx
    · rw [hx]; exact hp0
    · rw [hx]; exact hz0
  · intro x hx
    rw [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with hx | hx
    · rw [hx]; exact hp
    · rw [hx]; exact hz
theorem p1157_tri_le {n : ℕ} (F : Finset (Finset (Fin n))) (hF3 : ∀ e ∈ F, e.card = 3)
    (hLin : ∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f) :
    ((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card ≤ 9 * n * F.card := by
  have hsub : (F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6) ⊆
      F.biUnion (fun e => ((Finset.univ : Finset (Fin n)) ×ˢ (e ×ˢ e)).image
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
    · exact Finset.mem_product.mpr ⟨Finset.mem_univ _,
        Finset.mem_product.mpr ⟨hp.1, hq.1⟩⟩
    · show ({e1, p1157_edgeThrough F p z, p1157_edgeThrough F q z} :
          Finset (Finset (Fin n))) = {e1, e2, e3}
      rw [g2, g3]
  calc ((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card
      ≤ _ := Finset.card_le_card hsub
    _ ≤ _ := Finset.card_biUnion_le
    _ ≤ ∑ e ∈ F, 9 * n := by
        apply Finset.sum_le_sum
        intro e he
        calc _ ≤ ((Finset.univ : Finset (Fin n)) ×ˢ (e ×ˢ e)).card := Finset.card_image_le
          _ = n * (e.card * e.card) := by
            rw [Finset.card_product, Finset.card_product, Finset.card_univ, Fintype.card_fin]
          _ = 9 * n := by rw [hF3 e he]; ring
    _ = 9 * n * F.card := by rw [Finset.sum_const, smul_eq_mul]; ring
theorem p1157_s4_of_bes74
    (hB : ∀ c : ℝ, 0 < c → ∀ᶠ n : ℕ in Filter.atTop, ∀ F : Finset (Finset (Fin n)),
      (∀ e ∈ F, e.card = 3) →
      (∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f) →
      c * (n : ℝ) ^ 2 ≤ F.card →
      ∃ e1 ∈ F, ∃ e2 ∈ F, ∃ e3 ∈ F, ∃ e4 ∈ F, e1 ≠ e2 ∧ e1 ≠ e3 ∧ e1 ≠ e4 ∧ e2 ≠ e3 ∧
        e2 ≠ e4 ∧ e3 ≠ e4 ∧ (e1 ∪ e2 ∪ e3 ∪ e4).card ≤ 7)
    (η : ℝ) (hη : 0 < η) :
    ∀ᶠ n : ℕ in Filter.atTop, ∀ E F : Finset (Finset (Fin n)), (∀ e ∈ E, e.card = 3) →
      (∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f) →
      F ⊆ E →
      η * (n : ℝ) ^ 3 ≤
        (((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card : ℝ) →
      ∃ W : Finset (Fin n), W.card ≤ 4 + 3 ∧
        2 * W.card + 4 ≤ 3 * (E.filter (· ⊆ W)).card + 6 ∧
        ∃ J ⊆ E.filter (· ⊆ W), J.card = 3 ∧ (J.biUnion id).card = 6 ∧ (J ∩ F).Nonempty := by
  filter_upwards [hB (η / 9) (by positivity), Filter.eventually_gt_atTop 0] with n hn hpos
  intro E F hE hLin hFE htri
  have hLinF : ∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f :=
    fun e he f hf U hU h1 h2 => hLin e (hFE he) f (hFE hf) U hU h1 h2
  have hF3 : ∀ e ∈ F, e.card = 3 := fun e he => hE e (hFE he)
  have hcount := p1157_tri_le F hF3 hLinF
  have hcountR : (((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card : ℝ)
      ≤ 9 * (n : ℝ) * F.card := by exact_mod_cast hcount
  have hnR : (0 : ℝ) < n := by exact_mod_cast hpos
  have hF : η / 9 * (n : ℝ) ^ 2 ≤ F.card := by
    have key : 9 * (n : ℝ) * (η / 9 * (n : ℝ) ^ 2) = η * (n : ℝ) ^ 3 := by ring
    refine le_of_mul_le_mul_left ?_ (by positivity : (0 : ℝ) < 9 * (n : ℝ))
    rw [key]
    linarith
  obtain ⟨e1, h1, e2, h2, e3, h3, e4, h4, d12, d13, d14, d23, d24, d34, hU⟩ :=
    hn F hF3 hLinF hF
  exact p1157_s4_witness_of_four E F hFE hE hLin e1 e2 e3 e4 h1 h2 h3 h4
    d12 d13 d14 d23 d24 d34 hU
open Finset
def p1157c_Free74 {n : ℕ} (K : Finset (Finset (Fin n))) : Prop :=
  ∀ e1 ∈ K, ∀ e2 ∈ K, ∀ e3 ∈ K, ∀ e4 ∈ K, e1 ≠ e2 → e1 ≠ e3 → e1 ≠ e4 → e2 ≠ e3 → e2 ≠ e4 →
    e3 ≠ e4 → 7 < (e1 ∪ e2 ∪ e3 ∪ e4).card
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
theorem p1157c_rainbow_inj {n : ℕ} (col : Fin n → Fin 3) {e : Finset (Fin n)} (he3 : e.card = 3) (hr : (e.image col).card = 3)
    {x y : Fin n} (hx : x ∈ e) (hy : y ∈ e) (hc : col x = col y) : x = y := by
  have hinj : Set.InjOn col e := by
    rw [← Finset.card_image_iff, hr, he3]
  exact hinj hx hy hc
theorem p1157c_rainbow_surj {n : ℕ} (col : Fin n → Fin 3) {e : Finset (Fin n)} (hr : (e.image col).card = 3) (i : Fin 3) :
    ∃ z ∈ e, col z = i := by
  have : e.image col = Finset.univ := by
    apply Finset.eq_univ_of_card; rw [hr]; simp
  have hi : i ∈ e.image col := by rw [this]; exact Finset.mem_univ _
  obtain ⟨z, hz, hzi⟩ := Finset.mem_image.mp hi
  exact ⟨z, hz, hzi⟩
theorem p1157c_lin_two {n : ℕ} (K : Finset (Finset (Fin n)))
    (hLin : ∀ e ∈ K, ∀ f ∈ K, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    {e f : Finset (Fin n)} (he : e ∈ K) (hf : f ∈ K) {x y : Fin n} (hxy : x ≠ y)
    (hxe : x ∈ e) (hye : y ∈ e) (hxf : x ∈ f) (hyf : y ∈ f) : e = f := by
  apply hLin e he f hf {x, y} (Finset.card_pair hxy)
  · intro z hz; simp only [Finset.mem_insert, Finset.mem_singleton] at hz
    rcases hz with rfl | rfl <;> assumption
  · intro z hz; simp only [Finset.mem_insert, Finset.mem_singleton] at hz
    rcases hz with rfl | rfl <;> assumption
open Classical in
noncomputable def p1157c_nbr {n : ℕ} (K : Finset (Finset (Fin n))) (col : Fin n → Fin 3) (S : Finset (Fin n)) (x : Fin n) (i : Fin 3) : Finset (Fin n) :=
  S.filter (fun z => col z = i ∧ ∃ f ∈ K, x ∈ f ∧ z ∈ f)
open Classical in
theorem p1157c_deg_le_nbr {n : ℕ} (K : Finset (Finset (Fin n))) (col : Fin n → Fin 3) (S : Finset (Fin n)) (hS : ∀ e ∈ K, e ⊆ S)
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
theorem p1157c_card_union_le {α : Type*} [DecidableEq α] (u v w : Finset α) (hw : w ⊆ u ∩ v) :
    (u ∪ v).card + w.card ≤ u.card + v.card := by
  have := Finset.card_union_add_card_inter u v
  have := Finset.card_le_card hw
  omega
open Classical in
theorem p1157c_degsum_le {n : ℕ} (K : Finset (Finset (Fin n))) (col : Fin n → Fin 3) (S : Finset (Fin n)) (hS : ∀ e ∈ K, e ⊆ S)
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
def p1157c_T {n : ℕ} (K : Finset (Finset (Fin n))) : Finset (Finset (Finset (Fin n))) :=
  (K.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)
def p1157c_tdeg {n : ℕ} (K : Finset (Finset (Fin n))) (e : Finset (Fin n)) : ℕ :=
  ((p1157c_T K).filter (fun J => e ∈ J)).card
theorem p1157c_T_mono {n : ℕ} {K L : Finset (Finset (Fin n))} (h : K ⊆ L) : p1157c_T K ⊆ p1157c_T L := by
  intro J hJ
  simp only [p1157c_T, Finset.mem_filter, Finset.mem_powersetCard] at hJ ⊢
  exact ⟨⟨hJ.1.1.trans h, hJ.1.2⟩, hJ.2⟩
theorem p1157c_T_sub {n : ℕ} (G F : Finset (Finset (Fin n))) (h : G ⊆ F) :
    p1157c_T G = (p1157c_T F).filter (fun J => J ⊆ G) := by
  ext J
  simp only [p1157c_T, Finset.mem_filter, Finset.mem_powersetCard]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨⟨⟨h1.trans h, h2⟩, h3⟩, h1⟩
  · rintro ⟨⟨⟨h1, h2⟩, h3⟩, h4⟩; exact ⟨⟨h4, h2⟩, h3⟩
theorem p1157c_T_erase {n : ℕ} (K : Finset (Finset (Fin n))) (e : Finset (Fin n)) :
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
theorem p1157c_prune {n : ℕ} (k : ℕ) : ∀ K : Finset (Finset (Fin n)), ∃ F ⊆ K,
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
theorem p1157c_robust {n : ℕ} (F : Finset (Finset (Fin n))) (k : ℕ) (hmin : ∀ e ∈ F, k ≤ p1157c_tdeg F e)
    (G : Finset (Finset (Fin n))) (hG : G ⊆ F) :
    k * (F.card - G.card) + 3 * (p1157c_T G).card ≤ 3 * (p1157c_T F).card := by
  set D := F \ G
  have hD : D.card = F.card - G.card := Finset.card_sdiff_of_subset hG
  have hsplit := Finset.card_filter_add_card_filter_not (s := p1157c_T F) (fun J => J ⊆ G)
  rw [← p1157c_T_sub G F hG] at hsplit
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
def p1157c_ind {n : ℕ} (E : Finset (Finset (Fin n))) (V : Finset (Fin n)) : Finset (Finset (Fin n)) :=
  E.filter (fun e => e ⊆ V)
def p1157c_degIn {n : ℕ} (E : Finset (Finset (Fin n))) (V : Finset (Fin n)) (x : Fin n) : ℕ :=
  ((p1157c_ind E V).filter (fun e => x ∈ e)).card
theorem p1157c_ind_erase {n : ℕ} (E : Finset (Finset (Fin n))) (V : Finset (Fin n)) (x : Fin n) :
    (p1157c_ind E V).card ≤ (p1157c_ind E (V.erase x)).card + p1157c_degIn E V x := by
  have h := Finset.card_filter_add_card_filter_not (s := p1157c_ind E V) (fun e => x ∈ e)
  have hsub : (p1157c_ind E V).filter (fun e => ¬ x ∈ e) ⊆ p1157c_ind E (V.erase x) := by
    intro e he
    simp only [p1157c_ind, Finset.mem_filter] at he ⊢
    exact ⟨he.1.1, fun y hy => Finset.mem_erase.mpr ⟨fun hyx => he.2 (hyx ▸ hy), he.1.2 hy⟩⟩
  have := Finset.card_le_card hsub
  rw [p1157c_degIn]
  omega
theorem p1157c_peel {n : ℕ} (E : Finset (Finset (Fin n))) (k : ℕ) : ∀ V₀ : Finset (Fin n), ∃ V ⊆ V₀,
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
theorem p1157c_H6 {n : ℕ} (E : Finset (Finset (Fin n))) (hE3 : ∀ e ∈ E, e.card = 3) (V : Finset (Fin n))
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
theorem p1157c_supersat {n : ℕ} (E : Finset (Finset (Fin n))) (hE3 : ∀ e ∈ E, e.card = 3)
    (hLin : ∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (ε : ℝ) (hε : ε * ((n ^ 2 : ℕ) : ℝ) ≤ (E.card : ℝ)) :
    SimpleGraph.triangleRemovalBound ε * (n : ℝ) ^ 3 ≤ (E.card : ℝ) + 20 * ((p1157c_T E).card : ℝ) := by
  classical
  let G : SimpleGraph (Fin n) := SimpleGraph.fromRel (fun x y => ∃ e ∈ E, x ∈ e ∧ y ∈ e)
  have adj_get : ∀ u v, G.Adj u v → u ≠ v ∧ ∃ e ∈ E, u ∈ e ∧ v ∈ e := by
    intro u v h
    rw [SimpleGraph.fromRel_adj] at h
    rcases h with ⟨huv, ⟨e, he, hu, hv⟩ | ⟨e, he, hv, hu⟩⟩
    · exact ⟨huv, e, he, hu, hv⟩
    · exact ⟨huv, e, he, hu, hv⟩
  have hcl : E ⊆ G.cliqueFinset 3 := by
    intro e he
    rw [SimpleGraph.mem_cliqueFinset_iff, SimpleGraph.isNClique_iff]
    refine ⟨fun x hx y hy hxy => ?_, hE3 e he⟩
    rw [SimpleGraph.fromRel_adj]
    exact ⟨hxy, Or.inl ⟨e, he, hx, hy⟩⟩
  have hpd : (E : Set (Finset (Fin n))).Pairwise fun x y ↦ (x ∩ y : Set (Fin n)).Subsingleton := by
    intro e he f hf hef
    have h1 := p1157_lin_inter_le_one E hLin e f he hf hef
    intro u hu v hv
    have hu' : u ∈ e ∩ f := by simpa using hu
    have hv' : v ∈ e ∩ f := by simpa using hv
    exact Finset.card_le_one.mp h1 u hu' v hv'
  have hfar : G.FarFromTriangleFree ε := by
    apply SimpleGraph.farFromTriangleFree_of_disjoint_triangles E hcl hpd
    simpa [Fintype.card_fin] using hε
  have hlow := hfar.le_card_cliqueFinset
  rw [Fintype.card_fin] at hlow
  set C := G.cliqueFinset 3
  have hsplit := Finset.card_filter_add_card_filter_not (s := C) (fun s => s ∈ E)
  have hexp : (C.filter (fun s => s ∈ E)).card ≤ E.card :=
    Finset.card_le_card (fun s hs => (Finset.mem_filter.mp hs).2)
  let Φ : Finset (Fin n) → Finset (Finset (Fin n)) := fun s => E.filter (fun e => 2 ≤ (e ∩ s).card)
  have hΦ : ∀ s ∈ C.filter (fun s => s ∉ E), Φ s ∈ p1157c_T E ∧ s ⊆ (Φ s).biUnion id := by
    intro s hs
    rw [Finset.mem_filter] at hs
    obtain ⟨hsC, hsE⟩ := hs
    rw [SimpleGraph.mem_cliqueFinset_iff, SimpleGraph.is3Clique_iff] at hsC
    obtain ⟨x, y, z, hxy, hxz, hyz, rfl⟩ := hsC
    obtain ⟨nxy, exy, hexy, hx1, hy1⟩ := adj_get _ _ hxy
    obtain ⟨nxz, exz, hexz, hx2, hz2⟩ := adj_get _ _ hxz
    obtain ⟨nyz, eyz, heyz, hy3, hz3⟩ := adj_get _ _ hyz
    have hno : ∀ e ∈ E, ¬ (x ∈ e ∧ y ∈ e ∧ z ∈ e) := by
      rintro e he ⟨h1, h2, h3⟩
      have hsub : ({x, y, z} : Finset (Fin n)) ⊆ e := by
        intro w hw; simp only [Finset.mem_insert, Finset.mem_singleton] at hw
        rcases hw with rfl | rfl | rfl <;> assumption
      have hc : ({x, y, z} : Finset (Fin n)).card = 3 := Finset.card_eq_three.mpr ⟨x, y, z, nxy, nxz, nyz, rfl⟩
      have := Finset.eq_of_subset_of_card_le hsub (by rw [hE3 e he, hc])
      exact hsE (this ▸ he)
    have d1 : exy ≠ exz := fun h => hno exy hexy ⟨hx1, hy1, h ▸ hz2⟩
    have d2 : exy ≠ eyz := fun h => hno exy hexy ⟨hx1, hy1, h ▸ hz3⟩
    have d3 : exz ≠ eyz := fun h => hno exz hexz ⟨hx2, h ▸ hy3, hz2⟩
    have hΦeq : Φ ({x, y, z}) = {exy, exz, eyz} := by
      ext f
      simp only [Φ, Finset.mem_filter, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro ⟨hf, h2⟩
        by_cases hx : x ∈ f <;> by_cases hy : y ∈ f <;> by_cases hz : z ∈ f
        · exact absurd ⟨hx, hy, hz⟩ (hno f hf)
        · exact Or.inl (p1157c_lin_two E hLin hf hexy nxy hx hy hx1 hy1)
        · exact Or.inr (Or.inl (p1157c_lin_two E hLin hf hexz nxz hx hz hx2 hz2))
        · exfalso
          have : f ∩ {x, y, z} ⊆ {x} := by
            intro w hw; simp only [Finset.mem_inter, Finset.mem_insert, Finset.mem_singleton] at hw ⊢
            rcases hw with ⟨hw, rfl | rfl | rfl⟩ <;> first | rfl | exact absurd hw ‹_›
          have := Finset.card_le_card this; simp at this; omega
        · exact Or.inr (Or.inr (p1157c_lin_two E hLin hf heyz nyz hy hz hy3 hz3))
        · exfalso
          have : f ∩ {x, y, z} ⊆ {y} := by
            intro w hw; simp only [Finset.mem_inter, Finset.mem_insert, Finset.mem_singleton] at hw ⊢
            rcases hw with ⟨hw, rfl | rfl | rfl⟩ <;> first | rfl | exact absurd hw ‹_›
          have := Finset.card_le_card this; simp at this; omega
        · exfalso
          have : f ∩ {x, y, z} ⊆ {z} := by
            intro w hw; simp only [Finset.mem_inter, Finset.mem_insert, Finset.mem_singleton] at hw ⊢
            rcases hw with ⟨hw, rfl | rfl | rfl⟩ <;> first | rfl | exact absurd hw ‹_›
          have := Finset.card_le_card this; simp at this; omega
        · exfalso
          have : f ∩ {x, y, z} = ∅ := by
            ext w; simp only [Finset.mem_inter, Finset.mem_insert, Finset.mem_singleton,
              Finset.notMem_empty, iff_false, not_and]
            rintro hw (rfl | rfl | rfl) <;> contradiction
          rw [this] at h2; simp at h2
      · have two : ∀ e ∈ E, ∀ u v : Fin n, u ≠ v → u ∈ e → v ∈ e →
            u ∈ ({x, y, z} : Finset (Fin n)) → v ∈ ({x, y, z} : Finset (Fin n)) →
            2 ≤ (e ∩ {x, y, z}).card := by
          intro e he u v huv hu hv hu' hv'
          have : ({u, v} : Finset (Fin n)) ⊆ e ∩ {x, y, z} := by
            intro w hw; simp only [Finset.mem_insert, Finset.mem_singleton] at hw
            rcases hw with rfl | rfl
            · exact Finset.mem_inter.mpr ⟨hu, hu'⟩
            · exact Finset.mem_inter.mpr ⟨hv, hv'⟩
          have := Finset.card_le_card this
          rwa [Finset.card_pair huv] at this
        rintro (rfl | rfl | rfl)
        · exact ⟨hexy, two _ hexy x y nxy hx1 hy1 (by simp) (by simp)⟩
        · exact ⟨hexz, two _ hexz x z nxz hx2 hz2 (by simp) (by simp)⟩
        · exact ⟨heyz, two _ heyz y z nyz hy3 hz3 (by simp) (by simp)⟩
    rw [hΦeq]
    refine ⟨?_, ?_⟩
    · simp only [p1157c_T, Finset.mem_filter, Finset.mem_powersetCard]
      refine ⟨⟨?_, Finset.card_eq_three.mpr ⟨exy, exz, eyz, d1, d2, d3, rfl⟩⟩, ?_⟩
      · intro f hf; simp only [Finset.mem_insert, Finset.mem_singleton] at hf
        rcases hf with rfl | rfl | rfl <;> assumption
      · rw [p1157_biUnion_three]
        have i12 := p1157_lin_inter_le_one E hLin exy exz hexy hexz d1
        have i13 := p1157_lin_inter_le_one E hLin exy eyz hexy heyz d2
        have i23 := p1157_lin_inter_le_one E hLin exz eyz hexz heyz d3
        have g12 : 1 ≤ (exy ∩ exz).card := Finset.card_pos.mpr ⟨x, Finset.mem_inter.mpr ⟨hx1, hx2⟩⟩
        have g13 : 1 ≤ (exy ∩ eyz).card := Finset.card_pos.mpr ⟨y, Finset.mem_inter.mpr ⟨hy1, hy3⟩⟩
        have g23 : 1 ≤ (exz ∩ eyz).card := Finset.card_pos.mpr ⟨z, Finset.mem_inter.mpr ⟨hz2, hz3⟩⟩
        have h0 : (exy ∩ exz ∩ eyz).card = 0 := by
          rw [Finset.card_eq_zero, Finset.eq_empty_iff_forall_notMem]
          intro w hw
          simp only [Finset.mem_inter] at hw
          have hwx : w = x := Finset.card_le_one.mp i12 w (Finset.mem_inter.mpr ⟨hw.1.1, hw.1.2⟩) x
            (Finset.mem_inter.mpr ⟨hx1, hx2⟩)
          have hwy : w = y := Finset.card_le_one.mp i13 w (Finset.mem_inter.mpr ⟨hw.1.1, hw.2⟩) y
            (Finset.mem_inter.mpr ⟨hy1, hy3⟩)
          exact nxy (hwx.symm.trans hwy)
        have := p1157_card_union3 exy exz eyz
        rw [hE3 _ hexy, hE3 _ hexz, hE3 _ heyz] at this
        omega
    · intro w hw; simp only [Finset.mem_insert, Finset.mem_singleton] at hw
      rw [p1157_biUnion_three]
      simp only [Finset.mem_union]
      rcases hw with rfl | rfl | rfl
      · exact Or.inl (Or.inl hx1)
      · exact Or.inl (Or.inl hy1)
      · exact Or.inl (Or.inr hz2)
  have hacc : (C.filter (fun s => s ∉ E)).card ≤ 20 * (p1157c_T E).card := by
    apply Finset.card_le_mul_card_image_of_maps_to (f := Φ) (fun s hs => (hΦ s hs).1) 20
    intro J hJ
    have hsub : (C.filter (fun s => s ∉ E)).filter (fun s => Φ s = J) ⊆ (J.biUnion id).powersetCard 3 := by
      intro s hs
      rw [Finset.mem_filter] at hs
      obtain ⟨hs1, hs2⟩ := hs
      rw [Finset.mem_powersetCard]
      refine ⟨hs2 ▸ (hΦ s hs1).2, ?_⟩
      have := (Finset.mem_filter.mp hs1).1
      rw [SimpleGraph.mem_cliqueFinset_iff, SimpleGraph.isNClique_iff] at this
      exact this.2
    have hJ6 : (J.biUnion id).card = 6 := (Finset.mem_filter.mp hJ).2
    calc _ ≤ _ := Finset.card_le_card hsub
      _ = 20 := by rw [Finset.card_powersetCard, hJ6]; rfl
  have hC : (C.card : ℝ) ≤ E.card + 20 * (p1157c_T E).card := by
    have : C.card ≤ E.card + 20 * (p1157c_T E).card := by omega
    exact_mod_cast this
  linarith
open Classical in
theorem p1157c_H4c {n : ℕ} (E : Finset (Finset (Fin n))) (col : Fin n → Fin 3)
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
theorem p1157c_H4b {n : ℕ} (E : Finset (Finset (Fin n))) (col : Fin n → Fin 3)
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
  have from_vertex : ∀ x ∈ V, col x ≠ i → k ≤ (V.filter (fun z => col z = i)).card := by
    intro x hx hxi
    have h1 : k ≤ (K.filter (fun e => x ∈ e)).card := hmin x hx
    have h2 := p1157c_deg_le_nbr K col V hKS hK3 hKR hKL x i hxi
    have h3 := Finset.card_le_card (nbr_sub x)
    omega
  obtain ⟨x, hx⟩ := hV
  by_cases hxi : col x = i
  ·
    have h1 : k ≤ (K.filter (fun e => x ∈ e)).card := hmin x hx
    obtain ⟨f, hf⟩ : ((K.filter (fun e => x ∈ e))).Nonempty := Finset.card_pos.mp (by omega)
    rw [Finset.mem_filter] at hf
    obtain ⟨y, hy, hyc⟩ := p1157c_rainbow_surj col (hKR f hf.1) (i + 1)
    have hyi : col y ≠ i := by rw [hyc]; omega
    exact from_vertex y (hKS f hf.1 hy) hyi
  · exact from_vertex x hx hxi
open Classical in
theorem p1157c_H7b {n : ℕ} (E : Finset (Finset (Fin n))) (col : Fin n → Fin 3) (S : Finset (Fin n))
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
theorem p1157c_tri_le_S {n : ℕ} (F : Finset (Finset (Fin n))) (S : Finset (Fin n)) (hS : ∀ e ∈ F, e ⊆ S)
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
theorem p1157c_transfer {n : ℕ} (A : Finset (Finset (Fin n))) (φ : Finset (Fin n) → Finset (Fin n))
    (ψ : Fin n → Fin n) (hinv : ∀ e ∈ A, (φ e).image ψ = e) (hc : ∀ e ∈ A, (φ e).card = 3)
    (hA3 : ∀ e ∈ A, e.card = 3)
    (hLin : ∀ e ∈ A, ∀ f ∈ A, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (hFree : p1157c_Free74 A) :
    (∀ e ∈ A.image φ, e.card = 3) ∧
    (∀ e ∈ A.image φ, ∀ f ∈ A.image φ, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f) ∧
    p1157c_Free74 (A.image φ) ∧ (A.image φ).card = A.card := by
  have hinj : Set.InjOn φ A := by
    intro e he f hf h
    rw [← hinv e he, ← hinv f hf, h]
  have hψinj : ∀ e ∈ A, Set.InjOn ψ (φ e) := by
    intro e he
    rw [← Finset.card_image_iff, hinv e he, hA3 e he, hc e he]
  refine ⟨?_, ?_, ?_, Finset.card_image_of_injOn hinj⟩
  · intro e' he'
    obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp he'
    exact hc e he
  · intro e' he' f' hf' U hU hUe hUf
    obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp he'
    obtain ⟨f, hf, rfl⟩ := Finset.mem_image.mp hf'
    have hUc : (U.image ψ).card = 2 := by
      rw [Finset.card_image_of_injOn ((hψinj e he).mono (Finset.coe_subset.mpr hUe)), hU]
    have h1 : U.image ψ ⊆ e := hinv e he ▸ Finset.image_subset_image hUe
    have h2 : U.image ψ ⊆ f := hinv f hf ▸ Finset.image_subset_image hUf
    rw [hLin e he f hf _ hUc h1 h2]
  · intro e1' h1 e2' h2 e3' h3 e4' h4 d12 d13 d14 d23 d24 d34
    obtain ⟨e1, he1, rfl⟩ := Finset.mem_image.mp h1
    obtain ⟨e2, he2, rfl⟩ := Finset.mem_image.mp h2
    obtain ⟨e3, he3, rfl⟩ := Finset.mem_image.mp h3
    obtain ⟨e4, he4, rfl⟩ := Finset.mem_image.mp h4
    have hne : ∀ {a b : Finset (Fin n)}, φ a ≠ φ b → a ≠ b := fun h hab => h (hab ▸ rfl)
    have key := hFree e1 he1 e2 he2 e3 he3 e4 he4 (hne d12) (hne d13) (hne d14) (hne d23)
      (hne d24) (hne d34)
    have himg : e1 ∪ e2 ∪ e3 ∪ e4 = (φ e1 ∪ φ e2 ∪ φ e3 ∪ φ e4).image ψ := by
      rw [Finset.image_union, Finset.image_union, Finset.image_union, hinv e1 he1, hinv e2 he2,
        hinv e3 he3, hinv e4 he4]
    rw [himg] at key
    exact lt_of_lt_of_le key Finset.card_image_le
def p1157c_colq {n : ℕ} (q : ℕ) (p : Fin n) : Fin 3 := if p.val < q then 0 else if p.val < 2 * q then 1 else 2
def p1157c_Sq (n q : ℕ) : Finset (Fin n) := Finset.univ.filter (fun p : Fin n => p.val < 3 * q)
noncomputable def p1157c_srt {n : ℕ} (hn : 0 < n) (e : Finset (Fin n)) (i : Fin 3) : Fin n :=
  if h : e.card = 3 then e.orderEmbOfFin h i else ⟨0, hn⟩
theorem p1157c_srt_spec {n : ℕ} (hn : 0 < n) (e : Finset (Fin n)) (he : e.card = 3) :
    p1157c_srt hn e 0 < p1157c_srt hn e 1 ∧ p1157c_srt hn e 1 < p1157c_srt hn e 2 ∧
      e = {p1157c_srt hn e 0, p1157c_srt hn e 1, p1157c_srt hn e 2} := by
  simp only [p1157c_srt, dif_pos he]
  refine ⟨(e.orderEmbOfFin he).strictMono (by decide), (e.orderEmbOfFin he).strictMono (by decide), ?_⟩
  have hsub : ({e.orderEmbOfFin he 0, e.orderEmbOfFin he 1, e.orderEmbOfFin he 2} : Finset (Fin n)) ⊆ e := by
    intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl <;> exact Finset.orderEmbOfFin_mem e he _
  have h01 := (e.orderEmbOfFin he).strictMono (show (0 : Fin 3) < 1 by decide)
  have h12 := (e.orderEmbOfFin he).strictMono (show (1 : Fin 3) < 2 by decide)
  have hc : ({e.orderEmbOfFin he 0, e.orderEmbOfFin he 1, e.orderEmbOfFin he 2} : Finset (Fin n)).card = 3 :=
    Finset.card_eq_three.mpr ⟨_, _, _, h01.ne, (h01.trans h12).ne, h12.ne, rfl⟩
  exact (Finset.eq_of_subset_of_card_le hsub (by rw [he, hc])).symm
theorem p1157c_split {n : ℕ} (H : Finset (Finset (Fin n))) (hH3 : ∀ e ∈ H, e.card = 3)
    (hLin : ∀ e ∈ H, ∀ f ∈ H, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (hFree : p1157c_Free74 H) (q : ℕ) (hq : 0 < q) (h3q : 3 * q ≤ n) (h16 : n ≤ 16 * q) :
    ∃ E : Finset (Finset (Fin n)), (∀ e ∈ E, e.card = 3) ∧
      (∀ e ∈ E, ∀ f ∈ E, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f) ∧
      p1157c_Free74 E ∧ H.card ≤ 4096 * E.card ∧ (∀ e ∈ E, e ⊆ p1157c_Sq n q) ∧
      (∀ e ∈ E, (e.image (p1157c_colq q)).card = 3) := by
  classical
  have hn : 0 < n := by omega
  let x : Finset (Fin n) → Fin 3 → ℕ := fun e i => (p1157c_srt hn e i).val
  have hxn : ∀ e i, x e i < n := fun e i => (p1157c_srt hn e i).isLt
  have hdiv : ∀ e i, x e i / q < 16 := fun e i => by
    have := hxn e i
    exact Nat.div_lt_of_lt_mul (by omega)
  let key : Finset (Fin n) → Fin 16 × Fin 16 × Fin 16 := fun e =>
    (⟨x e 0 / q, hdiv e 0⟩, ⟨x e 1 / q, hdiv e 1⟩, ⟨x e 2 / q, hdiv e 2⟩)
  obtain ⟨κ, -, hκ⟩ := Finset.exists_le_card_fiber_of_nsmul_le_card_of_maps_to
    (s := H) (t := Finset.univ) (f := key) (b := (H.card : ℝ) / 4096)
    (fun _ _ => Finset.mem_univ _) Finset.univ_nonempty (by
      rw [Finset.card_univ]; simp [Fintype.card_prod, Fintype.card_fin]; ring_nf; rfl)
  set Hκ := H.filter (fun e => key e = κ) with hHκ
  have hHκcard : H.card ≤ 4096 * Hκ.card := by
    have : (H.card : ℝ) ≤ 4096 * Hκ.card := by linarith
    exact_mod_cast this
  have hr : ∀ e i, x e i % q < q := fun e i => Nat.mod_lt _ hq
  let φ : Finset (Fin n) → Finset (Fin n) := fun e =>
    {⟨x e 0 % q, by have := hr e 0; omega⟩, ⟨q + x e 1 % q, by have := hr e 1; omega⟩,
      ⟨2 * q + x e 2 % q, by have := hr e 2; omega⟩}
  let ψ : Fin n → Fin n := fun p =>
    ⟨(if p.val < q then (κ.1 : ℕ) * q + p.val
      else if p.val < 2 * q then (κ.2.1 : ℕ) * q + (p.val - q)
      else (κ.2.2 : ℕ) * q + (p.val - 2 * q)) % n, Nat.mod_lt _ hn⟩
  have hkey : ∀ e ∈ Hκ, x e 0 / q = κ.1 ∧ x e 1 / q = κ.2.1 ∧ x e 2 / q = κ.2.2 := by
    intro e he
    have h := (Finset.mem_filter.mp he).2
    rw [← h]
    exact ⟨rfl, rfl, rfl⟩
  have hdm : ∀ v, v / q * q + v % q = v := fun v => by rw [mul_comm]; exact Nat.div_add_mod v q
  have hψ0 : ∀ e ∈ Hκ, ψ ⟨x e 0 % q, by have := hr e 0; omega⟩ = p1157c_srt hn e 0 := by
    intro e he
    apply Fin.ext
    simp only [ψ, if_pos (hr e 0)]
    rw [← (hkey e he).1, hdm]; exact Nat.mod_eq_of_lt (hxn e 0)
  have hψ1 : ∀ e ∈ Hκ, ψ ⟨q + x e 1 % q, by have := hr e 1; omega⟩ = p1157c_srt hn e 1 := by
    intro e he
    apply Fin.ext
    have h1 := hr e 1
    simp only [ψ, if_neg (show ¬ (q + x e 1 % q < q) by omega), if_pos (show q + x e 1 % q < 2 * q by omega)]
    rw [show q + x e 1 % q - q = x e 1 % q by omega, ← (hkey e he).2.1, hdm]
    exact Nat.mod_eq_of_lt (hxn e 1)
  have hψ2 : ∀ e ∈ Hκ, ψ ⟨2 * q + x e 2 % q, by have := hr e 2; omega⟩ = p1157c_srt hn e 2 := by
    intro e he
    apply Fin.ext
    have h2 := hr e 2
    simp only [ψ, if_neg (show ¬ (2 * q + x e 2 % q < q) by omega),
      if_neg (show ¬ (2 * q + x e 2 % q < 2 * q) by omega)]
    rw [show 2 * q + x e 2 % q - 2 * q = x e 2 % q by omega, ← (hkey e he).2.2, hdm]
    exact Nat.mod_eq_of_lt (hxn e 2)
  have hHκ3 : ∀ e ∈ Hκ, e.card = 3 := fun e he => hH3 e (Finset.mem_filter.mp he).1
  have hinv : ∀ e ∈ Hκ, (φ e).image ψ = e := by
    intro e he
    obtain ⟨-, -, hE⟩ := p1157c_srt_spec hn e (hHκ3 e he)
    simp only [φ, Finset.image_insert, Finset.image_singleton, hψ0 e he, hψ1 e he, hψ2 e he]
    exact hE.symm
  have hc : ∀ e ∈ Hκ, (φ e).card = 3 := by
    intro e he
    have h0 := hr e 0; have h1 := hr e 1; have h2 := hr e 2
    apply Finset.card_eq_three.mpr
    refine ⟨_, _, _, ?_, ?_, ?_, rfl⟩ <;> intro h <;> have := congrArg Fin.val h <;> simp at this <;> omega
  have hLinκ : ∀ e ∈ Hκ, ∀ f ∈ Hκ, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f :=
    fun e he f hf => hLin e (Finset.mem_filter.mp he).1 f (Finset.mem_filter.mp hf).1
  have hFreeκ : p1157c_Free74 Hκ := fun e1 h1 e2 h2 e3 h3 e4 h4 =>
    hFree e1 (Finset.mem_filter.mp h1).1 e2 (Finset.mem_filter.mp h2).1 e3 (Finset.mem_filter.mp h3).1
      e4 (Finset.mem_filter.mp h4).1
  obtain ⟨hE3, hELin, hEFree, hEcard⟩ := p1157c_transfer Hκ φ ψ hinv hc hHκ3 hLinκ hFreeκ
  refine ⟨Hκ.image φ, hE3, hELin, hEFree, hEcard ▸ hHκcard, ?_, ?_⟩
  · intro e' he'
    obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp he'
    have h0 := hr e 0; have h1 := hr e 1; have h2 := hr e 2
    intro p hp
    simp only [φ, Finset.mem_insert, Finset.mem_singleton] at hp
    simp only [p1157c_Sq, Finset.mem_filter, Finset.mem_univ, true_and]
    rcases hp with rfl | rfl | rfl <;> simp <;> omega
  · intro e' he'
    obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp he'
    have h0 := hr e 0; have h1 := hr e 1; have h2 := hr e 2
    have : (φ e).image (p1157c_colq q) = {0, 1, 2} := by
      simp only [φ, Finset.image_insert, Finset.image_singleton, p1157c_colq]
      rw [if_pos (show x e 0 % q < q from h0),
        if_neg (show ¬ (q + x e 1 % q < q) by omega), if_pos (show q + x e 1 % q < 2 * q by omega),
        if_neg (show ¬ (2 * q + x e 2 % q < q) by omega),
        if_neg (show ¬ (2 * q + x e 2 % q < 2 * q) by omega)]
    rw [this]; decide
def p1157_nodeProp : Prop :=
  (letI := Classical.propDecidable
   let Lin {n : ℕ} (K : Finset (Finset (Fin n))) := ∀ e ∈ K, ∀ f ∈ K, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f
   let tri {n : ℕ} (K : Finset (Finset (Fin n))) : ℝ := (((K.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card : ℝ)
   ∀ η : ℝ, 0 < η → ∀ s : ℕ, 4 ≤ s → ∀ ε : ℝ, 0 < ε → ε ≤ ((s - 2 : ℕ) : ℝ) / (9 * ((s - 1 : ℕ) : ℝ)) →
   ∀ᶠ n : ℕ in Filter.atTop, ∀ (E : Finset (Finset (Fin n))) (S V : Finset (Fin n)),
   (∀ e ∈ E, e.card = 3 ∧ e ⊆ S) → Lin E → V ⊆ S → V.Nonempty →
   (∃ c : Fin n → Fin 3, (∀ e ∈ E, (e.image c).card = 3) ∧ (∀ i : Fin 3, 2 * (ε * (n : ℝ)) ≤ 9 * ((V.filter (fun x => c x = i)).card : ℝ)) ∧ (∀ U : Finset (Fin n), ∀ i j : Fin 3, i ≠ j → (E.filter (· ⊆ U)).card ≤ (U.filter (fun x => c x = i)).card * (U.filter (fun x => c x = j)).card)) →
   2 * (ε * (n : ℝ)) * S.card ≤ 9 * (E.card : ℝ) →
   (∀ D : Finset (Fin n), D ⊆ V → 2 * (ε * (n : ℝ)) * D.card ≤ 9 * ((E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D)).card : ℝ)) →
   (let b := ((s - 1 : ℕ) : ℝ)
    let cap := b * (b + 3) + ((s - 2 : ℕ) : ℝ) * S.card
    b * (9 * (ε * n)) ≤ cap ∧ ∀ e ∈ E, b * (∑ x ∈ e, ((E.filter (fun f => x ∈ f)).card : ℝ)) ≤ cap) →
   ∀ F : Finset (Finset (Fin n)), F ⊆ E → η * (n : ℝ) ^ 3 ≤ tri F →
   (∀ G : Finset (Finset (Fin n)), G ⊆ F → η * n * ((F.card : ℝ) - G.card) ≤ tri F - tri G) →
   (∀ J ∈ (F.powersetCard 3).filter (fun J => (J.biUnion id).card=6),
      ∃ W : Finset (Fin n), J.biUnion id ⊆ W ∧ W.card ≤ s+2 ∧
        W.card ≤ (E.filter (· ⊆ W)).card+3 ∧ (E.filter (· ⊆ W)).card < s ∧
        ∀ e ∈ E, 2 ≤ (e ∩ W).card → e ⊆ W) →
   (s=4 → 486*((F.powersetCard 3).filter (fun J => (J.biUnion id).card=6)).card ≤
     n*(2*n+9)*(2*n+18)) →
   ∃ W : Finset (Fin n), W.card ≤ s+3 ∧
    2*W.card+s ≤ 3*(E.filter (· ⊆ W)).card+6 ∧
    ∃ J ⊆ E.filter (· ⊆ W), J.card=3 ∧ (J.biUnion id).card=6 ∧ (J ∩ F).Nonempty)
def p1157_nodeAt (η : ℝ) (s : ℕ) (ε : ℝ) (n : ℕ) : Prop :=
  (letI := Classical.propDecidable
   let Lin {n : ℕ} (K : Finset (Finset (Fin n))) := ∀ e ∈ K, ∀ f ∈ K, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f
   let tri {n : ℕ} (K : Finset (Finset (Fin n))) : ℝ := (((K.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card : ℝ)
   ∀ (E : Finset (Finset (Fin n))) (S V : Finset (Fin n)),
   (∀ e ∈ E, e.card = 3 ∧ e ⊆ S) → Lin E → V ⊆ S → V.Nonempty →
   (∃ c : Fin n → Fin 3, (∀ e ∈ E, (e.image c).card = 3) ∧ (∀ i : Fin 3, 2 * (ε * (n : ℝ)) ≤ 9 * ((V.filter (fun x => c x = i)).card : ℝ)) ∧ (∀ U : Finset (Fin n), ∀ i j : Fin 3, i ≠ j → (E.filter (· ⊆ U)).card ≤ (U.filter (fun x => c x = i)).card * (U.filter (fun x => c x = j)).card)) →
   2 * (ε * (n : ℝ)) * S.card ≤ 9 * (E.card : ℝ) →
   (∀ D : Finset (Fin n), D ⊆ V → 2 * (ε * (n : ℝ)) * D.card ≤ 9 * ((E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D)).card : ℝ)) →
   (let b := ((s - 1 : ℕ) : ℝ)
    let cap := b * (b + 3) + ((s - 2 : ℕ) : ℝ) * S.card
    b * (9 * (ε * n)) ≤ cap ∧ ∀ e ∈ E, b * (∑ x ∈ e, ((E.filter (fun f => x ∈ f)).card : ℝ)) ≤ cap) →
   ∀ F : Finset (Finset (Fin n)), F ⊆ E → η * (n : ℝ) ^ 3 ≤ tri F →
   (∀ G : Finset (Finset (Fin n)), G ⊆ F → η * n * ((F.card : ℝ) - G.card) ≤ tri F - tri G) →
   (∀ J ∈ (F.powersetCard 3).filter (fun J => (J.biUnion id).card=6),
      ∃ W : Finset (Fin n), J.biUnion id ⊆ W ∧ W.card ≤ s+2 ∧
        W.card ≤ (E.filter (· ⊆ W)).card+3 ∧ (E.filter (· ⊆ W)).card < s ∧
        ∀ e ∈ E, 2 ≤ (e ∩ W).card → e ⊆ W) →
   (s=4 → 486*((F.powersetCard 3).filter (fun J => (J.biUnion id).card=6)).card ≤
     n*(2*n+9)*(2*n+18)) →
   ∃ W : Finset (Fin n), W.card ≤ s+3 ∧
    2*W.card+s ≤ 3*(E.filter (· ⊆ W)).card+6 ∧
    ∃ J ⊆ E.filter (· ⊆ W), J.card=3 ∧ (J.biUnion id).card=6 ∧ (J ∩ F).Nonempty)

def p1157_BES74 : Prop :=
  ∀ c : ℝ, 0 < c → ∀ᶠ n : ℕ in Filter.atTop, ∀ F : Finset (Finset (Fin n)),
    (∀ e ∈ F, e.card = 3) →
    (∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f) →
    c * (n : ℝ) ^ 2 ≤ F.card →
    ∃ e1 ∈ F, ∃ e2 ∈ F, ∃ e3 ∈ F, ∃ e4 ∈ F, e1 ≠ e2 ∧ e1 ≠ e3 ∧ e1 ≠ e4 ∧ e2 ≠ e3 ∧
      e2 ≠ e4 ∧ e3 ≠ e4 ∧ (e1 ∪ e2 ∪ e3 ∪ e4).card ≤ 7
theorem p1157c_card_interval {n : ℕ} (a m : ℕ) :
    (Finset.univ.filter (fun p : Fin n => a ≤ p.val ∧ p.val < a + m)).card ≤ m := by
  have : (Finset.univ.filter (fun p : Fin n => a ≤ p.val ∧ p.val < a + m)).card ≤ (Finset.range m).card := by
    apply Finset.card_le_card_of_injOn (fun p => p.val - a)
    · intro p hp
      simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_setOf_eq] at hp
      simp only [Finset.coe_range, Set.mem_Iio]; omega
    · intro p hp p' hp' h
      simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_setOf_eq] at hp hp'
      simp only at h
      exact Fin.ext (by omega)
  simpa using this
theorem p1157c_Sq_card {n q : ℕ} (h3q : 3 * q ≤ n) : (p1157c_Sq n q).card = 3 * q := by
  have hle : (p1157c_Sq n q).card ≤ 3 * q := by
    have := p1157c_card_interval (n := n) 0 (3 * q)
    simp only [zero_le, true_and, zero_add] at this
    simpa [p1157c_Sq] using this
  have hge : 3 * q ≤ (p1157c_Sq n q).card := by
    rcases Nat.eq_zero_or_pos q with hq | hq
    · omega
    have hn : 0 < n := by omega
    have : (Finset.range (3 * q)).card ≤ (p1157c_Sq n q).card := by
      apply Finset.card_le_card_of_injOn (fun i => (⟨i % n, Nat.mod_lt _ hn⟩ : Fin n))
      · intro i hi
        simp only [Finset.coe_range, Set.mem_Iio] at hi
        simp only [p1157c_Sq, Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_setOf_eq]
        rw [Nat.mod_eq_of_lt (by omega)]; exact hi
      · intro i hi j hj h
        simp only [Finset.coe_range, Set.mem_Iio] at hi hj
        have := congrArg Fin.val h
        simp only at this
        rwa [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at this
    simpa using this
  omega

theorem p1157c_nodeAt_of (hN : p1157_nodeProp) (η : ℝ) (hη : 0 < η) (ε : ℝ) (hε : 0 < ε)
    (hε' : ε ≤ ((4 - 2 : ℕ) : ℝ) / (9 * ((4 - 1 : ℕ) : ℝ))) :
    ∀ᶠ n : ℕ in Filter.atTop, p1157_nodeAt η 4 ε n :=
  hN η hη 4 le_rfl ε hε hε'
theorem p1157c_ar_tri (n δ₀ η k E TE TF : ℝ) (hn : 0 < n) (hδ : 200 ≤ δ₀ * n) (hη : η = δ₀ / 100)
    (hsup : δ₀ * n ^ 3 ≤ E + 20 * TE) (hTE : TE ≤ TF + k * E) (hk : k < 3 * η * n + 1)
    (hE : E * 225 ≤ n ^ 2) (hE0 : 0 ≤ E) : η * n ^ 3 ≤ TF := by
  have hδ0 : 0 < δ₀ := by
    by_contra h; push_neg at h; nlinarith
  have hη0 : 0 ≤ η := by rw [hη]; positivity
  have h1 : k * E ≤ (3 * η * n + 1) * E := mul_le_mul_of_nonneg_right hk.le hE0
  have h2 : (3 * η * n + 1) * E ≤ (3 * η * n + 1) * (n ^ 2 / 225) :=
    mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  have h3 : 200 * n ^ 2 ≤ δ₀ * n ^ 3 := by
    have : 200 * n ^ 2 ≤ (δ₀ * n) * n ^ 2 := mul_le_mul_of_nonneg_right hδ (by positivity)
    calc 200 * n ^ 2 ≤ (δ₀ * n) * n ^ 2 := this
      _ = δ₀ * n ^ 3 := by ring
  have e1 : (3 * η * n + 1) * (n ^ 2 / 225) = 3 * (η * n ^ 3) / 225 + n ^ 2 / 225 := by ring
  have e2 : η * n ^ 3 = δ₀ * n ^ 3 / 100 := by rw [hη]; ring
  linarith
theorem p1157c_ar_Vpos (n c₁ ε k' E I S : ℝ) (hn : 0 < n) (hc : 10 ≤ c₁ * n) (hε0 : 0 < ε)
    (hε : ε ≤ c₁ / 14) (hEc : c₁ * n ^ 2 ≤ E) (hcnt : E ≤ I + k' * S) (hS : S ≤ n) (hS0 : 0 ≤ S)
    (hk' : k' < 2 / 3 * ε * n + 1) : 0 < I := by
  have h1 : k' * S ≤ (2 / 3 * ε * n + 1) * n := mul_le_mul hk'.le hS hS0 (by positivity)
  have h3 : ε * (n * n) ≤ c₁ / 14 * (n * n) := mul_le_mul_of_nonneg_right hε (by positivity)
  have h4 : 10 * n ≤ c₁ * n * n := mul_le_mul_of_nonneg_right hc hn.le
  have e1 : (2 / 3 * ε * n + 1) * n = 2 / 3 * (ε * (n * n)) + n := by ring
  have e2 : c₁ * n ^ 2 = c₁ * n * n := by ring
  have e3 : c₁ / 14 * (n * n) = (c₁ * n * n) / 14 := by ring
  linarith
theorem p1157c_ar_H5 (n c₁ ε E S : ℝ) (hn : 0 ≤ n) (hε0 : 0 ≤ ε) (hε : ε ≤ c₁ / 14)
    (hS : S ≤ n) (hEc : c₁ * n ^ 2 ≤ E) : 2 * (ε * n) * S ≤ 9 * E := by
  have h1 : ε * n * S ≤ ε * n * n := mul_le_mul_of_nonneg_left hS (by positivity)
  have h2 : ε * (n * n) ≤ c₁ / 14 * (n * n) := mul_le_mul_of_nonneg_right hε (by positivity)
  have hc : 0 ≤ c₁ := by linarith
  have h3 : 0 ≤ c₁ * n ^ 2 := by positivity
  have e1 : ε * n * n = ε * (n * n) := by ring
  have e2 : c₁ / 14 * (n * n) = c₁ * n ^ 2 / 14 := by ring
  linarith
theorem p1157c_ar_cap (n q ε : ℝ) (hq : n ≤ 16 * q) (hε : ε ≤ 1 / 100) (hn : 0 ≤ n) :
    27 * (ε * n) ≤ 18 + 6 * q := by
  have h1 : ε * n ≤ 1 / 100 * n := mul_le_mul_of_nonneg_right hε hn
  linarith
theorem p1157c_ar_q3 (q n : ℕ) (h : 15 * q ≤ n) :
    486 * (9 * (3 * q) * (q * q)) ≤ n * (2 * n + 9) * (2 * n + 18) := by
  have h1 : (15 * q) * (15 * q) * (15 * q) ≤ n * n * n := Nat.mul_le_mul (Nat.mul_le_mul h h) h
  have h2 : n * (2 * n) * (2 * n) ≤ n * (2 * n + 9) * (2 * n + 18) :=
    Nat.mul_le_mul (Nat.mul_le_mul le_rfl (by omega)) (by omega)
  have e1 : 486 * (9 * (3 * q) * (q * q)) = 13122 * (q * q * q) := by ring
  have e2 : (15 * q) * (15 * q) * (15 * q) = 3375 * (q * q * q) := by ring
  have e3 : n * (2 * n) * (2 * n) = 4 * (n * n * n) := by ring
  rw [e1]; rw [e2] at h1; rw [e3] at h2
  omega
theorem p1157c_ar_E225 (E q n : ℕ) (h1 : E ≤ q * q) (h2 : 15 * q ≤ n) : E * 225 ≤ n ^ 2 := by
  have h3 := Nat.mul_le_mul h2 h2
  calc E * 225 ≤ q * q * 225 := Nat.mul_le_mul_right _ h1
    _ = (15 * q) * (15 * q) := by ring
    _ ≤ n * n := h3
    _ = n ^ 2 := by ring
theorem p1157c_core (c₁ ε : ℝ) (n : ℕ) (hc₁ : 0 < c₁) (hε0 : 0 < ε) (hε1 : ε ≤ c₁ / 14)
    (hε2 : ε ≤ 1 / 100)
    (hn : p1157_nodeAt (SimpleGraph.triangleRemovalBound c₁ / 100) 4 ε n)
    (h210 : 210 ≤ n) (hbig1 : 200 ≤ SimpleGraph.triangleRemovalBound c₁ * n)
    (hbig2 : 10 ≤ c₁ * n) (H : Finset (Finset (Fin n))) (hH3 : ∀ e ∈ H, e.card = 3)
    (hHLin : ∀ e ∈ H, ∀ f ∈ H, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f)
    (hFree : p1157c_Free74 H) (hHcard : 4096 * (c₁ * (n : ℝ) ^ 2) ≤ H.card) : False := by
  unfold p1157_nodeAt at hn
  set δ₀ := SimpleGraph.triangleRemovalBound c₁ with hδ₀def
  set η := δ₀ / 100 with hηdef
  have hδ₀ : 0 < δ₀ := SimpleGraph.triangleRemovalBound_pos hc₁
  have hη : 0 < η := by positivity
  have hnpos : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  set q := n / 15 with hqdef
  have hq : 0 < q := by omega
  have h3q : 3 * q ≤ n := by omega
  have h16 : n ≤ 16 * q := by omega
  have h15q : 15 * q ≤ n := by omega
  obtain ⟨E, hE3, hELin, hEFree, hHE, hES, hERain⟩ := p1157c_split H hH3 hHLin hFree q hq h3q h16
  set S := p1157c_Sq n q with hSdef
  set col : Fin n → Fin 3 := p1157c_colq q with hcoldef
  have hScard : S.card = 3 * q := p1157c_Sq_card h3q
  have hS0 : (S.filter (fun x => col x = 0)).card ≤ q := by
    refine le_trans (Finset.card_le_card ?_) (p1157c_card_interval (n := n) 0 q)
    intro p hp
    simp only [hSdef, hcoldef, p1157c_Sq, p1157c_colq, Finset.mem_filter, Finset.mem_univ, true_and] at hp ⊢
    split_ifs at hp with h1 h2 <;> first | omega | (simp at hp)
  have hS1 : (S.filter (fun x => col x = 1)).card ≤ q := by
    refine le_trans (Finset.card_le_card ?_) (p1157c_card_interval (n := n) q q)
    intro p hp
    simp only [hSdef, hcoldef, p1157c_Sq, p1157c_colq, Finset.mem_filter, Finset.mem_univ, true_and] at hp ⊢
    split_ifs at hp with h1 h2 <;> first | omega | (simp at hp) | (exact absurd hp (by decide))
  have hEeq : E.filter (· ⊆ S) = E := Finset.filter_true_of_mem hES
  have hEq2 : E.card ≤ q * q := by
    have := p1157c_H4c E col hE3 hERain hELin S 0 1 (by decide)
    rw [hEeq] at this
    exact this.trans (Nat.mul_le_mul hS0 hS1)
  have hEc : c₁ * (n : ℝ) ^ 2 ≤ E.card := by
    have : (H.card : ℝ) ≤ 4096 * E.card := by exact_mod_cast hHE
    linarith
  have hsup := p1157c_supersat E hE3 hELin c₁ (by push_cast; exact hEc)
  set k : ℕ := ⌈3 * η * n⌉₊ with hkdef
  obtain ⟨F, hFE, hFmin, hFtri⟩ := p1157c_prune k E
  have hk1 : (3 * η * n : ℝ) ≤ k := Nat.le_ceil _
  have hk2 : (k : ℝ) < 3 * η * n + 1 := Nat.ceil_lt_add_one (by positivity)
  have hE225 : (E.card : ℝ) * 225 ≤ (n : ℝ) ^ 2 := by
    exact_mod_cast p1157c_ar_E225 E.card q n hEq2 h15q
  have htriF : η * (n : ℝ) ^ 3 ≤ (p1157c_T F).card := by
    have hTE : ((p1157c_T E).card : ℝ) ≤ (p1157c_T F).card + k * E.card := by exact_mod_cast hFtri
    exact p1157c_ar_tri n δ₀ η k E.card (p1157c_T E).card (p1157c_T F).card hnpos hbig1 rfl
      hsup hTE hk2 hE225 (by positivity)
  set k' : ℕ := ⌈(2 / 3) * ε * n⌉₊ with hk'def
  obtain ⟨V, hVS, hVmin, hVcnt⟩ := p1157c_peel E k' S
  have hk'1 : ((2 / 3) * ε * n : ℝ) ≤ k' := Nat.le_ceil _
  have hk'2 : (k' : ℝ) < (2 / 3) * ε * n + 1 := Nat.ceil_lt_add_one (by positivity)
  have hk'pos : 1 ≤ k' := Nat.one_le_iff_ne_zero.mpr (by
    intro h; rw [h] at hk'1
    have : (0 : ℝ) < 2 / 3 * ε * n := by positivity
    push_cast at hk'1; linarith)
  have hindS : p1157c_ind E S = E := hEeq
  have hSn : (S.card : ℝ) ≤ n := by
    have := Finset.card_le_univ S; rw [Fintype.card_fin] at this; exact_mod_cast this
  have hVne : V.Nonempty := by
    have hcnt : (E.card : ℝ) ≤ (p1157c_ind E V).card + k' * S.card := by
      have h0 := hVcnt; rw [hindS] at h0; exact_mod_cast h0
    have hpos : (0 : ℝ) < (p1157c_ind E V).card :=
      p1157c_ar_Vpos n c₁ ε k' E.card _ S.card hnpos hbig2 hε0 hε1 hEc hcnt hSn (by positivity) hk'2
    obtain ⟨e, he⟩ := Finset.card_pos.mp (by exact_mod_cast hpos)
    have he' := Finset.mem_filter.mp he
    obtain ⟨x, hx⟩ : e.Nonempty := Finset.card_pos.mp (by rw [hE3 e he'.1]; norm_num)
    exact ⟨x, he'.2 hx⟩
  have hFS : ∀ e ∈ F, e ⊆ S := fun e he => hES e (hFE he)
  have hF3 : ∀ e ∈ F, e.card = 3 := fun e he => hE3 e (hFE he)
  have hFLin : ∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f :=
    fun e he f hf => hELin e (hFE he) f (hFE hf)
  have hFcard : F.card ≤ q * q := (Finset.card_le_card hFE).trans hEq2
  have hH5 : 2 * (ε * n) * S.card ≤ 9 * (E.card : ℝ) :=
    p1157c_ar_H5 n c₁ ε E.card S.card hnpos.le hε0.le hε1 hSn hEc
  have hcap1 : 27 * (ε * n) ≤ 18 + 6 * (q : ℝ) :=
    p1157c_ar_cap n q ε (by exact_mod_cast h16) hε2 hnpos.le
  have hS3 : (S.card : ℝ) = 3 * q := by exact_mod_cast hScard
  have hq3 := p1157c_ar_q3 q n h15q
  obtain ⟨W, hW, hk, J, hJ, hJc, hJu, hJF⟩ := hn E S V (fun e he => ⟨hE3 e he, hES e he⟩) hELin
    hVS hVne
    ⟨col, fun e he => by convert hERain e he,
      fun i => by
        have h := p1157c_H4b E col hE3 hERain hELin V k' hk'pos hVmin hVne i
        have h' : (k' : ℝ) ≤ ((V.filter (fun x => col x = i)).card : ℝ) := by exact_mod_cast h
        have : 2 * (ε * n) ≤ 9 * ((V.filter (fun x => col x = i)).card : ℝ) := by linarith
        convert this,
      fun U i j hij => by convert p1157c_H4c E col hE3 hERain hELin U i j hij⟩
    hH5
    (fun D hD => by
      have h := p1157c_H6 E hE3 V k' hVmin D hD
      have h' : (k' : ℝ) * D.card ≤ 3 * ((E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D)).card : ℝ) := by
        exact_mod_cast h
      have hD0 : (0 : ℝ) ≤ D.card := by positivity
      have : 2 * (ε * n) * D.card ≤ 3 * (k' : ℝ) * D.card := by
        apply mul_le_mul_of_nonneg_right _ hD0; linarith
      convert (show 2 * (ε * n) * D.card ≤ 9 * ((E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D)).card : ℝ) by
        linarith))
    (by
      dsimp only
      refine ⟨?_, ?_⟩
      · norm_num
        linarith
      · intro e he
        have h := p1157c_H7b E col S hES hE3 hERain hELin hEFree e he
        have h' : 3 * ((∑ x ∈ e, (E.filter (fun f => x ∈ f)).card : ℕ) : ℝ) ≤ 2 * S.card + 3 := by
          exact_mod_cast h
        push_cast at h'
        norm_num
        convert (show 3 * ∑ x ∈ e, ((E.filter (fun f => x ∈ f)).card : ℝ) ≤ 3 * (3 + 3) + 2 * S.card by
          linarith) using 3
        · congr!
        · norm_num)
    F hFE
    (by convert htriF using 3; unfold p1157c_T; congr!)
    (fun G hG => by
      have h := p1157c_robust F k hFmin G hG
      have hGF : G.card ≤ F.card := Finset.card_le_card hG
      have h' : (k : ℝ) * ((F.card : ℝ) - G.card) + 3 * (p1157c_T G).card ≤ 3 * (p1157c_T F).card := by
        have := h; rw [← Nat.cast_le (α := ℝ)] at this; push_cast [Nat.cast_sub hGF] at this; linarith
      have hFG : (0 : ℝ) ≤ (F.card : ℝ) - G.card := by
        have : (G.card : ℝ) ≤ F.card := by exact_mod_cast hGF
        linarith
      have : η * n * ((F.card : ℝ) - G.card) ≤ (k : ℝ) / 3 * ((F.card : ℝ) - G.card) :=
        mul_le_mul_of_nonneg_right (by linarith) hFG
      convert (show η * n * ((F.card : ℝ) - G.card) ≤ (p1157c_T F).card - (p1157c_T G).card by
        linarith) using 4 <;> (unfold p1157c_T; congr!))
    (fun J hJ => by
      have := p1157c_closed_of_free E F hFE hE3 hEFree J (by convert hJ)
      convert this)
    (fun _ => by
      have h := p1157c_tri_le_S F S hFS hF3 hFLin
      have h2 : 486 * ((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card ≤
          n * (2 * n + 9) * (2 * n + 18) := by
        rw [hScard] at h
        calc _ ≤ 486 * (9 * (3 * q) * F.card) := by omega
          _ ≤ 486 * (9 * (3 * q) * (q * q)) := by
              apply Nat.mul_le_mul_left; exact Nat.mul_le_mul_left _ hFcard
          _ ≤ _ := hq3
      convert h2)
  exact p1157c_conclusion_absurd E F hEFree W hW (by convert hk) J (by convert hJ) (by convert hJu)
theorem p1157_bes74_of_node (hN : p1157_nodeProp) : p1157_BES74 := by
  intro c hc
  have hc₁ : 0 < c / 4096 := by positivity
  have hδ₀ : 0 < SimpleGraph.triangleRemovalBound (c / 4096) :=
    SimpleGraph.triangleRemovalBound_pos hc₁
  have hε0 : 0 < min (c / 4096 / 14) (1 / 100 : ℝ) := lt_min (by positivity) (by norm_num)
  have hε1 : min (c / 4096 / 14) (1 / 100 : ℝ) ≤ c / 4096 / 14 := min_le_left _ _
  have hε2 : min (c / 4096 / 14) (1 / 100 : ℝ) ≤ 1 / 100 := min_le_right _ _
  have hnode := p1157c_nodeAt_of hN (SimpleGraph.triangleRemovalBound (c / 4096) / 100)
    (by positivity) _ hε0 (by norm_num; try linarith)
  filter_upwards [hnode, Filter.eventually_ge_atTop 210,
    tendsto_natCast_atTop_atTop.eventually_ge_atTop (200 / SimpleGraph.triangleRemovalBound (c / 4096)),
    tendsto_natCast_atTop_atTop.eventually_ge_atTop (10 / (c / 4096))] with n hn h210 hbig1 hbig2
  intro H hH3 hHLin hHcard
  by_contra hno
  have hFree : p1157c_Free74 H := by
    intro e1 h1 e2 h2 e3 h3 e4 h4 d12 d13 d14 d23 d24 d34
    by_contra hle
    exact hno ⟨e1, h1, e2, h2, e3, h3, e4, h4, d12, d13, d14, d23, d24, d34, by omega⟩
  have hb1 : 200 ≤ SimpleGraph.triangleRemovalBound (c / 4096) * n := by
    have := (div_le_iff₀ hδ₀).mp hbig1; linarith
  have hb2 : 10 ≤ c / 4096 * n := by
    have := (div_le_iff₀ hc₁).mp hbig2; linarith
  exact p1157c_core (c / 4096) _ n hc₁ hε0 hε1 hε2 hn h210 hb1 hb2 H hH3 hHLin hFree
    (by linarith)
