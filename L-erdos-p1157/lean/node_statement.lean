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