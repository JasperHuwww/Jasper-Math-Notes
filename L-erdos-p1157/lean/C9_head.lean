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
