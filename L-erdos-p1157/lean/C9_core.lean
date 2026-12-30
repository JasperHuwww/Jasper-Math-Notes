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
