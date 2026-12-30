
section split
variable {n : ℕ}

/-- Transfer along an edge map φ with a pointwise left inverse ψ. -/
theorem p1157c_transfer (A : Finset (Finset (Fin n))) (φ : Finset (Fin n) → Finset (Fin n))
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

end split
