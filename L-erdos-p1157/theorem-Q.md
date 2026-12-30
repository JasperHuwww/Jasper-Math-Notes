# Theorem Q: BES(7,4) with supersaturation in quasirandom Latin squares with G-control

**Counting converse.** [One-step signs](one-step-signs.md) and [parity counting](parity-counting.md) give equivalent formulations of (H), including a one-sided benchmark on full hosts at just one fixed density.

**Further update.** [Return covariance](return-covariance.md) gives a sufficient criterion for (H) using the difference between the common and independent pivot walks on unordered pairs.

**Update, 2026-12-27.** [One-part counting](one-part-counting.md) proves the stronger implication (H) ⇒ supersaturation without (Q) or (U). The original text below is retained for its operator lemmas and historical details.

(Called "Theorem G" in attack-log §12.74–12.77; renamed because "Theorem G" already names the group-embeddable
result in draft-note-special-classes.md.)

Status: [PROOF], written in full 2026-12-25. Supersedes the sketch in attack-log §12.74.
The block-localised chain (A) worried about in §12.74/§12.76 is **not needed**: see Step 4, where P₃ is localised by
deletion and every other error term is global.

## 0. Notation

- L is a Latin square with rows R, columns C, symbols Σ, all of size n.
- e_a(s) is the column of symbol s in row a; r_c(s) is the row of symbol s in column c.
- Cells are pairs (a,c), and L(a,c) is the symbol in that cell.
- **Involutions.** T_s(a,c) := (r_c(s), e_a(s)), for s ∈ Σ. Each T_s is an involution on cells, and its fixed cells are
  the cells with symbol s.
- **Configurations.** Ω := {(a,b,c,d) : L(a,d) = L(b,c)}.
  - These are the "boxes" whose antidiagonal cells (a,d), (b,c) share a symbol s.
  - The diagonal cells are (a,c) and (b,d) = T_s(a,c).
  - (a,c,s) ↦ (a, r_c(s), c, e_a(s)) is a bijection cells×Σ → Ω, so |Ω| = n³.
- **Counting form.** For f, g, h, k : cells → ℂ:

      N(f,g,h,k) := Σ_Ω f(a,c) g(b,c) h(a,d) k(b,d)
                  = Σ_{a,c,s} f(a,c) · ĥ(a,s) · g̃(c,s) · k(T_s(a,c)),

  where ĥ(a,s) := h(a, e_a(s)) is h in row–symbol coordinates and g̃(c,s) := g(r_c(s), c) is g in column–symbol
  coordinates.
- **Symmetry.** Relabelling a↔b, c↔d preserves Ω and swaps slots f↔k and g↔h.
- For S ⊆ cells, N(1_S,1_S,1_S,1_S) counts configurations with all four cells in S. These are (7,4)- or
  (6,4)-configurations, plus the n² trivial ones with a = b and c = d.
- **Box norm.** For F : R×C → ℂ, ‖F‖_□⁴ := Σ_{x,x′,y,y′} □F(x,x′,y,y′), where
  □F := F(x,y) F̄(x,y′) F̄(x′,y) F(x′,y′).
- **Box space.** Boxes are ω = (x,x′,y,y′) ∈ R²×C², identified with their diagonal pair of cells ((x,y),(x′,y′)).
  - τ_s := T_s × T_s acts on boxes; on coordinates, τ_s(x,x′,y,y′) = (r_y(s), r_{y′}(s), e_x(s), e_{x′}(s)).
  - W := n⁻¹ Σ_s τ_s is a self-adjoint average of involutive permutations.
- **G-norm.** With K_s := k∘T_s:

      ‖k‖_G⁸ := Σ_{s,s′} ‖K_s K̄_{s′}‖_□⁴.

- **3-sided cut norm.** ‖P‖_{cut3} := max over X⊆R, Y⊆C, Z⊆Σ of |Σ_{cells: row∈X, col∈Y, sym∈Z} P|.
  - Taking Z = Σ gives the ordinary row–column cut norm; the other planes are analogous.
  - Testing against [−1,1]-valued functions instead of sets costs at most a factor 2 per function.

## 1. Hypotheses

- **(Q) cut-quasirandomness, parameter θ.** For all bounded f : R → [−1,1], g : C → [−1,1], h : Σ → [−1,1]:

      | Σ_cells f(row) g(col) h(sym) − n⁻¹ (Σf)(Σg)(Σh) | ≤ θ n².

  This is the quasirandomness of Garbe–Hancock–Hladký–Sharifzadeh / Cooper–Kráľ–Lamaison–Mohr (uniform Latinon limit).
  [PROOF] It follows from the EMM condition with θ = 3ρ^{1/2} (§5).
- **(H) G-control, function Γ.** For all k : cells → ℂ with |k| ≤ 2:

      ‖k‖_G⁸ ≤ n⁶·Γ(‖k‖_□⁴ / n⁴),   with Γ(t) → 0 as t → 0.

  [PROOF, Lemma 1] (H) follows from a W-gap with Γ₀(t) = 2t² and η-part 2(16η)²+2·16η+512η ≤ 600η.
  [PROOF, structure-randomness.md §2] For group hosts, (H) holds with Γ₀(t) = t and η = 2⁹/D, even though the W-gap
  fails there.

**Theorem Q.** Fix an increasing modulus Γ₀ : [0,∞) → [0,∞) with Γ₀(t) → 0 as t → 0. For every κ > 0 there are
θ₀, η₀, c > 0 and n₀, depending only on κ and Γ₀, such that the following holds. Suppose L has order n ≥ n₀,
satisfies (Q) with θ ≤ θ₀, and satisfies (H) with Γ(t) = Γ₀(t) + η where η ≤ η₀. Then every S ⊆ cells with
|S| ≥ κn² satisfies N(1_S,1_S,1_S,1_S) ≥ c n³.

## 2. Lemmas

**Lemma 0 (identity) [PROOF].** ‖k‖_G⁸ = n² ‖W□k‖₂².
- □ is multiplicative, so ‖K_sK̄_{s′}‖_□⁴ = Σ_ω □K_s(ω)·\overline{□K_{s′}(ω)}.
- The four cells of ω map under T_s to the four cells of τ_s ω, with the right conjugation pattern: (x,y) ↦ (r_y, e_x)
  is diagonal and (x,y′) ↦ (r_{y′}, e_x) is antidiagonal. So □K_s = □k∘τ_s.
- Summing over s, s′ gives Σ_ω |Σ_s □k(τ_s ω)|².
- Checked numerically to 6 decimals (code/wcheck.py).

**Lemma 1 (W-gap ⇒ (H)) [PROOF].** Let D′ ⊆ boxes be τ-invariant with |D′| ≤ ηn⁴, and suppose
‖W² − Π‖ ≤ η on L²(D′^c), where Π projects onto constants on D′^c. Then for |k| ≤ B:

    ‖k‖_G⁸ ≤ n²·[ (‖k‖_□⁴ + B⁴|D′|)² / ((1−η)n⁴) + B⁸η n⁴ + B⁸|D′| ].

- Proof: W preserves L²(D′) ⊕ L²(D′^c). Write □k = u′ + u with u′ supported on D′.
  - ‖Wu′‖² ≤ ‖u′‖² ≤ B⁸|D′|.
  - ‖Wu‖² = ⟨u, W²u⟩ ≤ |Σu|²/|D′^c| + η‖u‖².
  - |Σu| ≤ ‖k‖_□⁴ + B⁴|D′|.
- With B = 2 and |D′| ≤ ηn⁴, this gives the Γ stated in §1.

**Lemma 2 (chain A) [PROOF].** If |f|, |g|, |h| ≤ B, then |N(f,g,h,k)| ≤ B³ n^{9/4} ‖k‖_G.
Consequently, under (H): |N| ≤ B³ Γ(‖k‖_□⁴/n⁴)^{1/8} n³.
- Proof: N = Σ_{a,c} f(a,c) Ψ(a,c), with Ψ(a,c) = Σ_s ĥ(a,s) g̃(c,s) K_s(a,c).
- Cauchy–Schwarz: |N|² ≤ B²n² Σ_{a,c}|Ψ|².
- Expand: Σ_{a,c}|Ψ|² = Σ_{s,s′} Σ_{a,c} φ(a) ψ(c) M(a,c), with φ = ĥ(·,s)ĥ̄(·,s′), ψ = g̃(·,s)g̃̄(·,s′), and
  M = K_sK̄_{s′}.
- Fact: |Σ φ(a)ψ(c)M(a,c)| ≤ ‖φ‖₂‖ψ‖₂‖M‖_□ (two Cauchy–Schwarz steps). Here this is ≤ B⁴ n ‖M‖_□.
- Hölder over the n² pairs (s,s′): Σ‖M‖_□ ≤ n^{3/2}(Σ‖M‖_□⁴)^{1/4}.
- Hence |N|² ≤ B⁶ n^{9/2} ‖k‖_G². By the slot symmetry, the same bound holds with f and k exchanged.

**Lemma 3 (cut ⇒ box, and symbol functions are box-uniform) [PROOF, standard].**
- (a) If |F| ≤ B, then ‖F‖_□⁴ ≤ 16B³ n² ‖F‖_cut.
  - Proof: ‖F‖_□⁴ = Σ_{x′,y′} F(x′,y′) Σ_{x,y} F(x,y)·F̄(x,y′)F̄(x′,y). For fixed (x′,y′) the inner sum tests F against
    u(x)v(y) with |u|,|v| ≤ B. That costs ≤ 4B²‖F‖_cut (real and imaginary parts, then positive and negative parts).
- (b) Under (Q), for w : Σ → [−1,1] with Σw = 0, the matrix (x,y) ↦ w(L(x,y)) has row–column cut norm ≤ 2θn².
  - Proof: Σ_{x∈X, y∈Y} w(L) = n⁻¹|X||Y|Σw ± θn².
  - So ‖w∘L‖_□⁴ ≤ 8θn⁴.
  - The same holds in the other two planes, e.g. for c ↦ w(r_c(s)) viewed in column–symbol coordinates.

**Lemma 4 (five-point equidistribution) [PROOF].** Under (Q), for u, u′ : R → [0,1], v, v′ : C → [0,1] and
w : Σ → [0,1]:

    Σ_Ω u(a)u′(b)v(c)v′(d)w(s) = n⁻² ΣuΣu′ΣvΣv′Σw + O(θ^{1/2} n³).

- Proof: the left side is Σ_s w(s) N_{u,v′}(s) N_{u′,v}(s), with N_{u,v′}(s) = Σ_{L(a,d)=s} u(a)v′(d).
- Write u = ū + u₀ and v′ = v̄′ + v₀′ (means plus mean-zero parts). Each row and each column contains each symbol once,
  so N_{u,v′}(s) = n ū v̄′ + Λ_s, with Λ_s := Σ_{L(a,d)=s} u₀(a)v₀′(d).
- By (Q), |Σ_s ξ(s)Λ_s| ≤ 2θn² for every ξ : Σ → [−1,1].
- Taking ξ = Λ̄/max|Λ| with |Λ_s| ≤ 2n gives Σ_s|Λ_s|² ≤ 4θn³.
- Expanding the product and using Cauchy–Schwarz then gives the claim.

**Lemma 5 (second moments of local counts) [PROOF].** Under (Q), let X ⊆ R, Y ⊆ C, Z ⊆ Σ. Define:
- D(a,c) := #{s ∈ Z : T_s(a,c) ∈ X×Y}, with mean D̄ = |X||Y||Z|/n²;
- λ(s) := #{(b,c) ∈ X×Y : L(b,c) = s}, with mean λ̄ = |X||Y|/n.

Then:
- (i) Σ_{(a,c)∈X×Y} |D(a,c) − D̄|² ≤ Cθ^{1/2} n⁴;
- (ii) Σ_s |λ(s) − λ̄|² ≤ 4θn³.

Proof:
- D(a,c) = Σ_{s∈Z} β(a,s) α(c,s), where β(a,s) := 1_Y(e_a(s)) and α(c,s) := 1_X(r_c(s)).
- Write β = |Y|/n + β₀ and α = |X|/n + α₀. By Lemma 3(b) in the row–symbol and column–symbol planes,
  ‖β₀‖_□⁴, ‖α₀‖_□⁴ ≤ 8θn⁴.
- D − D̄ = (|X|/n)(β₀1_Z)(a) + (|Y|/n)(α₀1_Z)(c) + (β₀Π_Zα₀ᵀ)(a,c).
  - The first two terms are each ≤ Cθn⁴ in squared ℓ² over cells, via the cut bound.
  - The third is ≤ ‖β₀‖_□²‖α₀‖_□² ≤ 8θn⁴, since ‖XYᵀ‖_HS² ≤ ‖XᵀX‖_HS‖YᵀY‖_HS = ‖X‖_{S4}²‖Y‖_{S4}² and the
    S4 norm equals the box norm.
- (ii) is the Λ-bound of Lemma 4.

## 3. Regularity

**Lemma 6 (strong 3-sided regularity) [PROOF, energy increment, no host assumption].** For every δ > 0 and every
decreasing F : ℕ → (0,1] there is M = M(δ,F) with the following property. For P = 1_S there are partitions of R, C, Σ
into at most m ≤ M parts each, and a refinement of complexity m′, such that P = P₁ + P₂ + P₃ with:
- P₁ = E[P | 𝔅], where 𝔅 is generated by (row-atom, column-atom, symbol-atom) of the coarse partitions;
- P₁ + P₃ = E[P | 𝔅′] for the refinement, so P₁, P₁+P₃ ∈ [0,1], |P₃| ≤ 1 and |P₂| ≤ 1;
- ‖P₃‖₂ ≤ δn;
- ‖P₂‖_{cut3} ≤ F(m) n².

Proof (standard, Tao's strong regularity):
- Weak step: if ‖P − E[P|𝔅]‖_{cut3} > εn², refining 𝔅 by the witnessing (X,Y,Z) raises the energy ‖E[P|𝔅]‖₂² by
  ≥ ε²n². The energy is ≤ n², so within ε⁻² refinements ‖P − E[P|𝔅*]‖_{cut3} ≤ εn², with complexity ≤ m·2^{ε⁻²}.
- Build 𝔅₀ ⊆ 𝔅₁ ⊆ … with 𝔅_{i+1} the weak-step output from 𝔅_i at ε = F(m_i), where m_i is the complexity of 𝔅_i.
- The energies increase and are bounded by n², so some i ≤ δ⁻² has energy(𝔅_{i+1}) − energy(𝔅_i) ≤ δ²n².
- Take 𝔅 = 𝔅_i, 𝔅′ = 𝔅_{i+1}, P₁ = E[P|𝔅], P₃ = E[P|𝔅′] − P₁ (so ‖P₃‖₂² = energy difference ≤ δ²n²),
  P₂ = P − E[P|𝔅′]. Then m = m_i ≤ M(δ,F).

## 4. Proof of Theorem Q

**Parameters**, chosen in this order (C₀ is a large absolute constant):
- ε₀ := κ/10, τ := κ/40;
- δ′ := (ε₀⁴/(C₀))², so 144·27·δ′^{1/2} ≤ ε₀⁴/40;
- δ := (κδ′/10)^{1/2}, so 2δ²/δ′ = κ/5;
- F(m) decreasing with C₀F(m) ≤ ε₀⁴τ⁵m⁻⁵ and C₀Γ₀(32F(m))^{1/8} ≤ ε₀⁴τ⁵m⁻⁵ (possible since Γ₀(t) → 0);
- M := M(δ,F) from Lemma 6; write μ := ε₀⁴τ⁵M⁻⁵/C₀;
- η₀ := μ⁸, and θ₀ ≤ min(μ^{C₀}, F(M)/C₀);
- n₀ such that n₀ ≥ 1/c.

**Step 1 (regularise).** Apply Lemma 6. Write X_i, Y_j, Z_ℓ for the coarse atoms. Set:
- p_{ijℓ} := the value of P₁ on cells in X_i×Y_j with symbol in Z_ℓ;
- U_{ij} := the average of P₁ over X_i×Y_j.

**Step 2 (choose a good block).**
- Every coarse block X_i×Y_j×Z_ℓ is a 𝔅-atom and P₁ = E[P|𝔅], so Σ_block P = Σ_block P₁.
- The mass κn² of S is distributed over blocks. Discard the blocks of the following kinds:
  - (a) p_{ijℓ} < ε₀: total mass ≤ ε₀n²;
  - (b) U_{ij} < ε₀: total mass ≤ ε₀n²;
  - (c) some atom has size < τn/m: total mass ≤ 3τn²;
  - (d) ‖P₃1_{X_i×Y_j}‖₂² > δ′|X_i||Y_j|, or ‖P₃1_{block}‖₂² > δ′·|block|: total mass ≤ 2δ²n²/δ′ (Chebyshev).
- The total discarded is ≤ (2ε₀ + 3τ + 2δ²/δ′)n² < κn², so a block X×Y×Z survives with:
  - p := p_{ijℓ} ≥ ε₀ and U := U_{ij} ≥ ε₀;
  - |X|, |Y|, |Z| ≥ τn/m;
  - P₃ relatively small on X×Y and on the block.
- Here |block| = #cells in X×Y with symbol in Z = |X||Y||Z|/n ± θn² (by (Q)).

**Step 3 (restricted count).** Set
N_blk := N(P·1_{X×Y}, P·1_blk, P·1_blk, P·1_{X×Y}), where 1_blk indicates cells in X×Y with symbol in Z.
- Since P ≥ 0, N(1_S,1_S,1_S,1_S) ≥ N_blk.
- The configurations counted by N_blk are exactly those with a,b ∈ X, c,d ∈ Y and shared symbol s ∈ Z. By Lemma 4
  there are M₀ := |X|²|Y|²|Z|/n² + O(θ^{1/2}n³) of them, and M₀ ≥ τ⁵n³m⁻⁵.

Decompose the slots:
- On X×Y: P = U′ + S′ + P₂ + P₃.
  - S′ := 1_X⊗1_Y·(φ₀∘L), with φ₀ := φ − mean(φ) and φ(s) := Σ_{ℓ′} (p_{ijℓ′} − U)1_{Z_{ℓ′}}(s).
  - U′ := U + mean(φ). By (Q), |U′ − U| ≤ Cθm³, so U′ ≥ ε₀/2.
- On blk: P = p + P₂ + P₃.

Expand N_blk multilinearly (4·3·3·4 terms, every slot bounded by 3).

**Step 4 (bound the terms).**
- **(T1) S′ or P₂ in slot 1 or slot 4.**
  - ‖P₂1_{X×Y}‖_□⁴ ≤ ‖P₂‖_□⁴ ≤ 4n²·‖P₂‖_cut ≤ 4F(m)n⁴. The rank-one multiplier only lowers the box norm, by two
    Cauchy–Schwarz steps.
  - ‖S′‖_□⁴ ≤ ‖φ₀∘L‖_□⁴ ≤ 8θ·4n⁴, by Lemma 3(b) with w = φ₀/2.
  - Lemma 2 and (H) give |term| ≤ 27·(Γ₀(32F(m)) + η)^{1/8} n³, using 16F(m) + Cθ ≤ 32F(m) (θ ≤ F(M)/C₀) and
    Γ₀ increasing.
- **(T2) P₃ in slot 1 or slot 4** (with no S′ or P₂ there). The configuration forces (b,d) = T_s(a,c) ∈ X×Y with
  s ∈ Z, so
  |term| ≤ 27 Σ_{(a,c)∈X×Y} |P₃(a,c)| D(a,c) ≤ 27 ‖P₃1_{X×Y}‖₂ ‖D1_{X×Y}‖₂.
  - The first factor is ≤ (δ′|X||Y|)^{1/2}.
  - By Lemma 5(i), the second is ≤ D̄(|X||Y|)^{1/2} + Cθ^{1/4}n².
  - So |term| ≤ 27δ′^{1/2}M₀ + Cθ^{1/4}n³.
- **(T3) Slots 1 and 4 equal U′1_{X×Y}; P₃ in slot 2 or 3.**
  - |term| ≤ 27 Σ_{(a,d)∈blk} |P₃(a,d)| λ(L(a,d)).
  - Split λ = λ̄ + (λ − λ̄). The λ̄ part is ≤ λ̄‖P₃1_blk‖₁ ≤ λ̄(δ′)^{1/2}|blk| = δ′^{1/2}M₀(1 + o(1)).
  - The deviation part is ≤ (Σ_s|λ−λ̄|²)^{1/2}(Σ_s π(s)²)^{1/2}, where π(s) := Σ_{L(a,d)=s, (a,d)∈blk}|P₃| ≤ λ(s).
    By Lemma 5(ii) this is ≤ 2θ^{1/2}n^{3/2}·(2|Z|λ̄² + 8θn³)^{1/2}.
  - So |term| ≤ 27δ′^{1/2}M₀ + Cθ^{1/2}n³ (using Σ_{s∈Z}λ(s)² ≤ 2nλ̄² + 8θn³ = O(n³)).
- **(T4) Slots 1 and 4 equal U′1_{X×Y}; P₂ in slot 2 (slot 3 is symmetric).**
  - term = U′² Σ_{(a,d)} P₂(a,d)·1_X(a)1_Y(d)·w(L(a,d)), where w(s) := 1_Z(s)Σ_{(b,c)∈X×Y: L(b,c)=s} g(b,c) and
    g ∈ {p1_blk, P₂1_blk, P₃1_blk}.
  - Since |w| ≤ 3n, this is a 3-sided test, so |term| ≤ 2·3n·F(m)n² = 6F(m)n³.
  - No m-loss occurs, because slots 1 and 4 are *constant* on the block.
- **(T5) Main term.** U′²p²·#configs = U′²p²(M₀ ± Cθ^{1/2}n³) ≥ (ε₀⁴/4)M₀ − Cθ^{1/2}n³.

**Total.**
- There are ≤ 144 error terms.
- The δ′-terms total ≤ 144·27·δ′^{1/2}M₀ ≤ (ε₀⁴/40)M₀ by the choice of δ′.
- The F- and η-terms total ≤ C(F(m) + Γ₀(32F(m))^{1/8} + η^{1/8})n³ ≤ (ε₀⁴/40)τ⁵m⁻⁵n³ ≤ (ε₀⁴/40)M₀, by the choice
  of F and η₀ (m ≤ M).
- The θ-terms total ≤ Cθ^{1/4}m^{O(1)}n³ ≤ (ε₀⁴/40)M₀ by the choice of θ₀.

Hence N(1_S,…) ≥ N_blk ≥ (ε₀⁴/8)M₀ ≥ (ε₀⁴τ⁵/8)M⁻⁵n³ =: 2cn³, and subtracting the n² trivial configurations leaves
≥ cn³. ∎

## 5. Remarks

- **EMM ⇒ (Q).** EMM's Lemma 7.3 argument gives |Σ_cells f g h| ≤ ρ^{1/2}‖f‖‖g‖‖h‖ when f⊗g has mean 0. The
  decomposition into means and mean-zero parts then gives (Q) with θ = 3ρ^{1/2} in all three orientations.
- **Where each hypothesis is used.**
  - (H) is used only in (T1).
  - (Q) is used in Lemmas 3(b), 4 and 5, and for |blk|.
  - No (H2) or (PM7) is needed.
- **Groups** (structure-randomness.md §2).
  - Abelian Z_n fails (Q) (take intervals). It also fails (H): any Fourier-uniform φ(x−y) has K_s = φ(a−c) for every
    s, so ‖k‖_G is maximal. The bilinear phase e(αxy/n) is another failure.
  - Quasirandom groups satisfy both (Q) and (H) [PROOF], although the W-gap fails. Theorem Q then reproves the known
    group case (Solymosi 1309.0133; Nenadov–Sudakov–Tyomkyn) in the quasirandom regime: a sanity check, not new.
- **Twisted fields.** (Q) holds through EMM, and (H) through Lemma 1, both numerically (attack-log §12.75). The proof
  reduces to the monodromy statement of §12.77.
  - **Update 2026-12-25:** for p = 3, 5 and 7, both are now PROVED (modulo CFSG, cited tables, Lang–Weil, and exact
    certificates). See twisted-H.md and attack-log §12.81–12.98. p = 3 was closed by the x₀ → 0 boundary argument
    of §12.98.
