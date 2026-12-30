import Mathlib
set_option linter.deprecated false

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