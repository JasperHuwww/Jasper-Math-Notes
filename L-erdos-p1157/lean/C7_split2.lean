
section split2
variable {n : ℕ}

/-- Block colouring of Fin n with blocks [0,q), [q,2q), [2q,n). -/
def p1157c_colq (q : ℕ) (p : Fin n) : Fin 3 := if p.val < q then 0 else if p.val < 2 * q then 1 else 2

/-- The support S = [0, 3q). -/
def p1157c_Sq (n q : ℕ) : Finset (Fin n) := Finset.univ.filter (fun p : Fin n => p.val < 3 * q)

/-- Sorted points of a 3-set. -/
noncomputable def p1157c_srt (hn : 0 < n) (e : Finset (Fin n)) (i : Fin 3) : Fin n :=
  if h : e.card = 3 then e.orderEmbOfFin h i else ⟨0, hn⟩

theorem p1157c_srt_spec (hn : 0 < n) (e : Finset (Fin n)) (he : e.card = 3) :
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

/-- The split: from a linear (7,4)-free 3-graph H, a linear (7,4)-free rainbow 3-graph E inside
[0,3q) with |H| ≤ 4096|E|. -/
theorem p1157c_split (H : Finset (Finset (Fin n))) (hH3 : ∀ e ∈ H, e.card = 3)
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
  -- pigeonhole
  obtain ⟨κ, -, hκ⟩ := Finset.exists_le_card_fiber_of_nsmul_le_card_of_maps_to
    (s := H) (t := Finset.univ) (f := key) (b := (H.card : ℝ) / 4096)
    (fun _ _ => Finset.mem_univ _) Finset.univ_nonempty (by
      rw [Finset.card_univ]; simp [Fintype.card_prod, Fintype.card_fin]; ring_nf; rfl)
  set Hκ := H.filter (fun e => key e = κ) with hHκ
  have hHκcard : H.card ≤ 4096 * Hκ.card := by
    have : (H.card : ℝ) ≤ 4096 * Hκ.card := by linarith
    exact_mod_cast this
  -- the edge map φ and the projection ψ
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

end split2
