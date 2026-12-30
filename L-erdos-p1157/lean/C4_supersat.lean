
section supersat
variable {n : ℕ}

/-- Supersaturation (via Mathlib's triangle removal lemma): a linear 3-uniform family with
ε n² edges has many triangles: R(ε)·n³ ≤ |E| + 20·tri E. -/
theorem p1157c_supersat (E : Finset (Finset (Fin n))) (hE3 : ∀ e ∈ E, e.card = 3)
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
  -- split the cliques
  set C := G.cliqueFinset 3
  have hsplit := Finset.card_filter_add_card_filter_not (s := C) (fun s => s ∈ E)
  have hexp : (C.filter (fun s => s ∈ E)).card ≤ E.card :=
    Finset.card_le_card (fun s hs => (Finset.mem_filter.mp hs).2)
  -- accidental cliques map to triangles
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
    -- no edge contains x, y, z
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

end supersat
