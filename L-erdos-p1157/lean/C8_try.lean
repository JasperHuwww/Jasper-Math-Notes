

/-- The frozen node statement of `blue1157_closed_induced_witness`, verbatim. -/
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

/-- BES(7,4) for linear 3-graphs, in the form used by `p1157_s4_of_bes74`. -/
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

set_option maxHeartbeats 4000000 in
/-- **Converse direction.** The frozen node statement implies BES(7,4).
Together with `p1157_s4_of_bes74` this shows the s = 4 case of the node is equivalent to BES(7,4). -/
theorem p1157_bes74_of_node (hN : p1157_nodeProp) : p1157_BES74 := by
  intro c hc
  have hN' := hN
  unfold p1157_nodeProp at hN'
  set c₁ : ℝ := c / 4096 with hc₁def
  have hc₁ : 0 < c₁ := by positivity
  set δ₀ : ℝ := SimpleGraph.triangleRemovalBound c₁ with hδ₀def
  have hδ₀ : 0 < δ₀ := SimpleGraph.triangleRemovalBound_pos hc₁
  set η : ℝ := δ₀ / 100 with hηdef
  have hη : 0 < η := by positivity
  set ε : ℝ := min (c₁ / 14) (1 / 100) with hεdef
  have hε0 : 0 < ε := lt_min (by positivity) (by norm_num)
  have hε1 : ε ≤ c₁ / 14 := min_le_left _ _
  have hε2 : ε ≤ 1 / 100 := min_le_right _ _
  have hnode := hN' η hη 4 le_rfl ε hε0 (by norm_num; linarith)
  clear hN' hN
  filter_upwards [hnode, Filter.eventually_ge_atTop 210,
    tendsto_natCast_atTop_atTop.eventually_ge_atTop (200 / δ₀),
    tendsto_natCast_atTop_atTop.eventually_ge_atTop (10 / c₁)] with n hn h210 hbig1 hbig2
  intro H hH3 hHLin hHcard
  by_contra hno
  have hFree : p1157c_Free74 H := by
    intro e1 h1 e2 h2 e3 h3 e4 h4 d12 d13 d14 d23 d24 d34
    by_contra hle
    exact hno ⟨e1, h1, e2, h2, e3, h3, e4, h4, d12, d13, d14, d23, d24, d34, by omega⟩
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
  -- class sizes of S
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
  -- |E| ≥ c₁ n²
  have hEc : c₁ * (n : ℝ) ^ 2 ≤ E.card := by
    have : (H.card : ℝ) ≤ 4096 * E.card := by exact_mod_cast hHE
    rw [hc₁def]; linarith
  -- supersaturation
  have hsup := p1157c_supersat E hE3 hELin c₁ (by push_cast; exact hEc)
  -- pruning
  set k : ℕ := ⌈3 * η * n⌉₊ with hkdef
  obtain ⟨F, hFE, hFmin, hFtri⟩ := p1157c_prune k E
  have hk1 : (3 * η * n : ℝ) ≤ k := Nat.le_ceil _
  have hk2 : (k : ℝ) < 3 * η * n + 1 := Nat.ceil_lt_add_one (by positivity)
  have hE225 : (E.card : ℝ) * 225 ≤ (n : ℝ) ^ 2 := by
    have h1 : E.card * 225 ≤ n ^ 2 := by
      have : (15 * q) * (15 * q) ≤ n * n := Nat.mul_le_mul h15q h15q
      nlinarith [hEq2]
    exact_mod_cast h1
  have hδn : 200 * (n : ℝ) ^ 2 ≤ δ₀ * (n : ℝ) ^ 3 := by
    have h1 : 200 ≤ δ₀ * n := by
      have := (div_le_iff₀ hδ₀).mp hbig1; linarith
    nlinarith [sq_nonneg (n : ℝ)]
  have htriF : η * (n : ℝ) ^ 3 ≤ (p1157c_T F).card := by
    have hTE : ((p1157c_T E).card : ℝ) ≤ (p1157c_T F).card + k * E.card := by exact_mod_cast hFtri
    have hkE : (k : ℝ) * E.card ≤ (3 * η * n + 1) * ((n : ℝ) ^ 2 / 225) :=
      mul_le_mul hk2.le (by linarith) (by positivity) (by positivity)
    have hexp : (3 * η * n + 1) * ((n : ℝ) ^ 2 / 225) = 3 * η * (n : ℝ) ^ 3 / 225 + (n : ℝ) ^ 2 / 225 := by ring
    have hηn : η * (n : ℝ) ^ 3 = δ₀ * (n : ℝ) ^ 3 / 100 := by rw [hηdef]; ring
    have hE0 : (E.card : ℝ) ≤ (n : ℝ) ^ 2 / 225 := by linarith
    linarith [hsup, hTE, hkE, hexp, hηn, hδn, hE0]
  -- peeling
  set k' : ℕ := ⌈(2 / 3) * ε * n⌉₊ with hk'def
  obtain ⟨V, hVS, hVmin, hVcnt⟩ := p1157c_peel E k' S
  have hk'1 : ((2 / 3) * ε * n : ℝ) ≤ k' := Nat.le_ceil _
  have hk'2 : (k' : ℝ) < (2 / 3) * ε * n + 1 := Nat.ceil_lt_add_one (by positivity)
  have hk'pos : 1 ≤ k' := Nat.one_le_iff_ne_zero.mpr (by
    intro h; rw [h] at hk'1; simp at hk'1; nlinarith)
  have hindS : p1157c_ind E S = E := hEeq
  have hVne : V.Nonempty := by
    have hcnt : (E.card : ℝ) ≤ (p1157c_ind E V).card + k' * S.card := by
      have h0 := hVcnt; rw [hindS] at h0; exact_mod_cast h0
    have hSn : (S.card : ℝ) ≤ n := by
      have := Finset.card_le_univ S; rw [Fintype.card_fin] at this; exact_mod_cast this
    have hc₁n : 10 ≤ c₁ * n := by have := (div_le_iff₀ hc₁).mp hbig2; linarith
    have hk'S : (k' : ℝ) * S.card ≤ ((2 / 3) * ε * n + 1) * n :=
      mul_le_mul hk'2.le hSn (by positivity) (by positivity)
    have hpos : (0 : ℝ) < (p1157c_ind E V).card := by
      have : ((2 / 3) * ε * n + 1) * n ≤ (2 / 3) * (c₁ / 14) * n * n + n := by nlinarith
      nlinarith
    obtain ⟨e, he⟩ := Finset.card_pos.mp (by exact_mod_cast hpos)
    have he' := Finset.mem_filter.mp he
    obtain ⟨x, hx⟩ : e.Nonempty := Finset.card_pos.mp (by rw [hE3 e he'.1]; norm_num)
    exact ⟨x, he'.2 hx⟩
  have hSn : (S.card : ℝ) ≤ n := by
    have := Finset.card_le_univ S; rw [Fintype.card_fin] at this; exact_mod_cast this
  have hFS : ∀ e ∈ F, e ⊆ S := fun e he => hES e (hFE he)
  have hF3 : ∀ e ∈ F, e.card = 3 := fun e he => hE3 e (hFE he)
  have hFLin : ∀ e ∈ F, ∀ f ∈ F, ∀ U : Finset (Fin n), U.card = 2 → U ⊆ e → U ⊆ f → e = f :=
    fun e he f hf => hELin e (hFE he) f (hFE hf)
  have hFcard : F.card ≤ q * q := (Finset.card_le_card hFE).trans hEq2
  obtain ⟨W, hW, hk, J, hJ, hJc, hJu, hJF⟩ := hn E S V (fun e he => ⟨hE3 e he, hES e he⟩) hELin
    (fun x _ => Finset.mem_univ x |> fun _ => by
      exact (hVS ‹_›)) hVne
    ⟨col, fun e he => by convert hERain e he <;> first | rfl | norm_num,
      fun i => by
        have h := p1157c_H4b E col hE3 hERain hELin V k' hk'pos hVmin hVne i
        have h' : (k' : ℝ) ≤ ((V.filter (fun x => col x = i)).card : ℝ) := by exact_mod_cast h
        have : 2 * (ε * n) ≤ 9 * (k' : ℝ) := by linarith
        convert this.trans (by linarith : 9 * (k' : ℝ) ≤ 9 * ((V.filter (fun x => col x = i)).card : ℝ)) <;> first | rfl | norm_num,
      fun U i j hij => by convert p1157c_H4c E col hE3 hERain hELin U i j hij <;> first | rfl | norm_num⟩
    (by
      have : 2 * (ε * n) * S.card ≤ 2 * (c₁ / 14 * n) * n := by
        apply mul_le_mul (by nlinarith) hSn (by positivity) (by positivity)
      nlinarith)
    (fun D hD => by
      have h := p1157c_H6 E hE3 V k' hVmin D hD
      have h' : (k' : ℝ) * D.card ≤ 3 * ((E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D)).card : ℝ) := by
        exact_mod_cast h
      have hD0 : (0 : ℝ) ≤ D.card := by positivity
      have : 2 * (ε * n) * D.card ≤ 3 * (k' : ℝ) * D.card := by
        apply mul_le_mul_of_nonneg_right _ hD0; linarith
      convert (show 2 * (ε * n) * D.card ≤ 9 * ((E.filter (fun e => e ⊆ V ∧ ¬ Disjoint e D)).card : ℝ) by
        linarith) <;> first | rfl | norm_num)
    (by
      dsimp only
      refine ⟨?_, ?_⟩
      · have hq16 : (n : ℝ) ≤ 16 * q := by exact_mod_cast h16
        have hS3 : (S.card : ℝ) = 3 * q := by exact_mod_cast hScard
        norm_num
        nlinarith
      · intro e he
        have h := p1157c_H7b E col S hES hE3 hERain hELin hEFree e he
        have h' : 3 * ((∑ x ∈ e, (E.filter (fun f => x ∈ f)).card : ℕ) : ℝ) ≤ 2 * S.card + 3 := by
          exact_mod_cast h
        push_cast at h'
        norm_num
        convert (show 3 * ∑ x ∈ e, ((E.filter (fun f => x ∈ f)).card : ℝ) ≤ 3 * (3 + 3) + 2 * S.card by
          linarith) <;> first | rfl | norm_num)
    F hFE
    (by convert htriF <;> first | rfl | norm_num)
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
        linarith) <;> first | rfl | norm_num)
    (fun J hJ => by
      have := p1157c_closed_of_free E F hFE hE3 hEFree J (by convert hJ <;> first | rfl | norm_num)
      convert this <;> first | rfl | norm_num)
    (fun _ => by
      have h := p1157c_tri_le_S F S hFS hF3 hFLin
      have h2 : 486 * ((F.powersetCard 3).filter (fun J => (J.biUnion id).card = 6)).card ≤
          n * (2 * n + 9) * (2 * n + 18) := by
        have hq3 : 486 * (9 * (3 * q) * (q * q)) ≤ n * (2 * n + 9) * (2 * n + 18) := by
          have : (15 * q) * (15 * q) * (15 * q) ≤ n * n * n :=
            Nat.mul_le_mul (Nat.mul_le_mul h15q h15q) h15q
          nlinarith
        rw [hScard] at h
        calc _ ≤ 486 * (9 * (3 * q) * F.card) := by omega
          _ ≤ 486 * (9 * (3 * q) * (q * q)) := by
              apply Nat.mul_le_mul_left; exact Nat.mul_le_mul_left _ hFcard
          _ ≤ _ := hq3
      convert h2 <;> first | rfl | norm_num)
  exact p1157c_conclusion_absurd E F hEFree W hW (by convert hk <;> first | rfl | norm_num) J (by convert hJ <;> first | rfl | norm_num) hJu
