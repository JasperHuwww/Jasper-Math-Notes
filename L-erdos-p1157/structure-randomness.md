# (c) Structure vs randomness around Theorem Q (2026-12-25)

**Later counting results.** [Uniform relabellings](mixed-lifts.md) need no aspect ratio condition. [One-point uniform relabellings](transitive-lifts.md) include group shifts when $\log r=o(m^2)$ by [block moments](block-moments.md). Both use arbitrary partial blocks and just supersaturation on the quotient.

**Update, 2026-12-27.** [QH and QH′ fail](qh-counterexample.md), even with a mixing one-cell operator. Section 6 there treats DQH with an exact group interpretation in higher dimension. See also [closed colours](flat-colours.md) and [spectral tails](hereditary-tail.md). The historical conjectures below are retained for context. [One-part counting](one-part-counting.md) strengthens §6.3, [extension counting](extension-counting.md) addresses §7.2, and [negative energy](negative-energy.md) and [partial trace](partial-trace.md) give necessary conditions on a partial-square obstruction. [Fixed exponents](fixed-exponents.md) replaces the old twisted-field route. General BES remains open here.

Notation as in theorem-Q.md. Recall Lemma 0: ‖k‖_G⁸ = n²⟨□k, W²□k⟩, where W = n⁻¹Σ_s τ_s is self-adjoint and 0 ≤ W² ≤ I.

## 1. [PROOF] The right form of (H): V-uniformity, not a W-gap

**Proposition V.** Let V ⊆ L²(boxes) be any subspace with W² ≤ Π_V + η·I. Then for |k| ≤ 2:

    ‖k‖_G⁸ ≤ n²‖Π_V □k‖² + 2⁸η n⁶.

Hence (H) holds as soon as □k is **V-uniform**: ‖Π_V□k‖² ≤ n⁴(Γ₀(‖k‖_□⁴/n⁴) + η′).

- Lemma 1 of theorem-Q.md is the case V = constants ⊕ L²(D′), where V-uniformity is automatic.
- §2 shows this is too restrictive: in quasirandom groups V has dimension ≈ n², the W-gap fails badly, and yet (H)
  holds because □k is V-uniform.

## 2. [PROOF] Group hosts: (H) holds in every quasirandom group

**Setting.** L(x,y) = xy on a finite group G of order n. Let D be the minimal dimension of a nontrivial irrep.
- r_y(s) = sy⁻¹ and e_x(s) = x⁻¹s, so τ_s(x,x′,y,y′) = (sy⁻¹, sy′⁻¹, x⁻¹s, x′⁻¹s).
- τ_sτ_{s′}(x,x′,y,y′) = (gx, gx′, yh, y′h), with g = ss′⁻¹ and h = s′⁻¹gs′.
- Hence W² = E_g [λ(g)^{⊗2} ⊗ E_{s′} ρ(s′⁻¹gs′)^{⊗2}].

**Spectrum of W².**
- Decompose L²(G²)_rows under the diagonal left action into isotypic parts τ, and L²(G²)_cols under the diagonal
  right action into isotypic parts σ.
- Schur: the class average E_{s′}σ(s′⁻¹gs′) = (χ_σ(g)/d_σ)·I.
- On the τ⊗σ part, W² = d_σ⁻¹E_g χ_σ(g)τ(g). By Schur orthogonality this is (d_σd_τ)⁻¹·I if τ ≅ σ̄, and 0 otherwise.
- So **W² = Π_V + R with 0 ≤ R ≤ D⁻²**, where V is the space of functions of (x⁻¹x′, yy′⁻¹), dim V = n².

**Projection formula.** n²‖Π_V□k‖² = Σ_{a,b}|Σ_{x,y} m_a(x,y) m̄_a(x,by)|², where m_a(x,y) := k(x,y)k̄(xa,y).

**PSD–Fourier lemma.** Let f_x : G → ℂ, |f_x| ≤ B, and Q(b) := E_xE_y f_x(y)f̄_x(by). Then

    E_b|Q(b)|² ≤ (E_x|E_y f_x|²)² + B⁴/D.

- Proof: the Fourier transform of y ↦ … at π is Q̂(π) = E_x B_x(π)^*B_x(π), with B_x(π) = E_y f̄_x(y)π(y)^*. This is
  PSD, with tr Q̂(π) = E_x‖B_x(π)‖²_HS ≤ B²/d_π.
- By Plancherel, Σ_π d_π tr Q̂(π) = E|f|² ≤ B².
- So Σ_{π≠1} d_π‖Q̂(π)‖²_HS ≤ Σ_{π≠1} d_π(tr Q̂(π))² ≤ (B²/D)·B².
- The trivial π gives (E_x|E_y f_x|²)².

**Apply with f_x = m_a(x,·), B = 4.** E_x|E_y m_a|² = E_x|M(x,xa)|², where M(x,x′) := E_y k(x,y)k̄(x′,y). Then

    E_a(E_x|M(x,xa)|²)² ≤ 16·E_{x,x′}|M|² = 16‖k‖_□⁴/n⁴.

**Conclusion.** ‖k‖_G⁸ ≤ n⁶(16‖k‖_□⁴/n⁴ + 2⁹/D). That is (H) with Γ₀(t) = 16t and η = 2⁹/D.

**With (Q).** Gowers/Babai–Nikolov–Pyber mixing [LIT, standard] gives (Q) with θ = 3D^{−1/2}. So Theorem Q applies:
every S ⊆ G×G with |S| ≥ κn² contains ≥ c(κ)n³ "naive squares" {(x,y),(xt,y),(x,ty),(xt,ty)}, for D ≥ D₀(κ).

**Status.** This is NOT new: BES(7,4) is known in all groups (Solymosi 1309.0133; NST). It is a consistency check that
Theorem Q's hypotheses are met by a structured family where Lemma 1 fails.

**[DATA] Exact check** (scratchpad grp/grpH.py, A5 and S4).
- G8 − PV lies in [0, n²D⁻²‖□k‖²].
- PV/n⁶ ≈ ‖k‖_□⁴/n⁴ (e.g. 0.0335 vs 0.0330 at A5). So the 1/D term is lossy in practice.

## 3. [PROOF] Where (H) fails, and the shape of the obstruction

- **Abelian G.** The same formula holds with no 1/D gain, since all irreps are characters:
  ‖k‖_G⁸ ≈ Σ_{a,b}|Σ_{x,y}Δ_{a,b}k|², with Δ_{a,b}k = k(x,y)k̄(x+a,y)k̄(x,y+b)k(x+a,y+b). This is the box norm on G²
  along (e₁, e₂, G²).
- **Bilinear phases are the extremal obstruction.** For k = e(αxy/n), ‖k‖_□⁴ = O(n³) but Δ_{a,b}k = e(−αab/n) is
  constant, so ‖k‖_G⁸ ≍ n⁶. Also φ(x − y) gives K_s independent of s.
- **Global abelian obstructions are killed by (Q)** [PROOF]. For an abelian (or any non-quasirandom) group host,
  χ(x)χ(y)χ̄(xy) ≡ 1 witnesses the failure of (Q) at scale n².
- **Local abelian pieces are (Q)-visible too** [PROOF].
  - Setup: L agrees with an abelian group isotope on E, |E| ≥ cn². That is, L(x,y) = γ(α(x) + β(y)) for
    (x,y) ∈ E ⊆ X×Y, with α, β, γ maps into an abelian group A (not necessarily injective).
  - Test (Q) with f = χ∘α·1_X, g = χ∘β·1_Y, h = χ̄∘γ⁻¹ on γ(A), and average over χ ∈ Â.
  - Cell sum: E_χΣ_cells fgh = #{cells with α(x) + β(y) ∈ γ⁻¹(L(x,y))} ≥ |E|. Every term is ≥ 0, so cells off E
    cannot cancel.
  - Main term: E_χ n⁻¹ΣfΣgΣh = n⁻¹#{(x,y,z) : α(x) + β(y) ∈ γ⁻¹(z)} ≤ n·max fibre size of γ.
  - So some χ violates (Q) with θ ≥ c − o(1), as long as γ has fibres o(n).
  - The same works for a group H with an abelian quotient H/N, |N| = o(n). It fails for quasirandom H, as it must.
- So under (Q), the remaining possible obstructions to (H) are (i) pieces of quasirandom groups, which satisfy (H) by
  §2 on the whole group but need a relative version on pieces, and (ii) non-group structure.

## 4. The general picture: one conjecture

Theorem Q + §2 + §3 say: (Q) removes every *dense* obstruction, and the known *sparse* obstruction (bilinear phases on
an abelian host) is dense-visible, globally and (§3) also locally on any piece of density c. This suggests:

**Conjecture QH** [REFUTED by the skew example above]. For every γ > 0 there are θ, t > 0 such that every Latin
square satisfying (Q) with parameter θ, and every k : cells → [−2,2] with ‖k‖_□⁴ ≤ tn⁴, has ‖k‖_G⁸ ≤ γn⁶.

- **If true:** BES(7,4) holds for every cut-quasirandom Latin square, with supersaturation.
- **Evidence:**
  - random squares (EMM ρ = o(1) plus W-gap, numerical);
  - quasirandom groups (§2, proof);
  - twisted fields: (H) PROVED for p = 3, 5, 7 (twisted-H.md; attack-log §12.81–12.98), modulo CFSG, cited tables, Lang–Weil and certificates.
- **Not implied by EMM spectral quasirandomness in any obvious way.** A is the single-particle walk and W the coupled
  pair walk; groups show that the pair walk can have n² invariants while ρ = 1/D. The group proof needed the pair
  invariants to be *Fourier-analysable*: functions of x⁻¹x′.
- **Equivalent sharp form.** For (Q) hosts, every eigenfunction F of W² with eigenvalue ≥ 1 − γ satisfies
  |⟨F, □k⟩| = o(n²) for box-uniform k. So the structure to classify is the **near-invariant pair-functions of the move
  group 𝔐 = ⟨T_sT_{s′}⟩**.
  - Rows move by α_{s,s′}(x) = s/(x\s′), a product of two middle translations.
  - For groups, α_{s,s′} = left multiplication by ss′⁻¹, and the invariants are x⁻¹x′.
- **Route.**
  1. **Inverse step:** near-invariant pair-functions of 𝔐 ⇒ many quadrangles on a dense piece ⇒ a group-isotope piece
     (Gowers–Long 1904.08732, rough approximate groups). This is wall (ii).
  2. **Fourier step:** on a group piece, the §2 PSD argument gives V-uniformity from (Q). This is new and works for any
     group with no small irreps.
  3. **Gluing:** pieces are only dense, not 1 − o(1), so a relative version of §2 is needed, with errors summed over
     pieces.
- **Removing (Q)** [SKETCH, unchecked]. Regularise the host L itself (Lemma 6 applied to the 3-partite cell structure)
  and run Theorem Q's proof inside a regular host block. Lemmas 3–5 need relative versions for partial Latin squares
  with regular degrees. Then BES(7,4) ⇐ the relative Conjecture QH on regular blocks.

## 5. What this buys, honestly

- **Proved:** Theorem Q (full proof, theorem-Q.md); Proposition V; the group computation of §2.
- **Reduction:** BES(7,4) ⇐ relative Conjecture QH (modulo the removing-(Q) sketch). This is cleaner than the walls
  list:
  - wall (i) (twisted fields) becomes an instance of QH;
  - wall (ii) is the inverse step of QH;
  - wall (iii) (HJ strength) does not enter for (Q) hosts.
- **Historical status, superseded:** the inverse step was not proved. At that point no counterexample to QH was known, and a (Q) host with a sparse, non-group obstruction
  would kill it. The natural test family is nonassociative simple Moufang/Paige loops, but these are too small to be
  asymptotic at computable orders.

## 6. Removing (Q): what is possible and what is not (2026-12-25, later)

### 6.1 [PROOF] (Q) cannot be removed by regularity alone
- Z_n is a (7,4)-host for which BES(7,4) has 4-AP Szemerédi strength (Shapira–Tyomkyn, see §12.x of the log). Its
  (7,4)s are the squares {a, a+t} × {c, c+t}.
- Z_n has no regular host block at any bounded complexity. Sparse triple energy
  E₃(𝒫) := n·Σ_blocks e(X,Y,Z)²/(|X||Y||Z|): interval partitions into m parts give E₃ ≈ n²m/2, and every block is
  again a copy of Z_{n/m}. So host regularity never terminates. This is the sparse-regularity obstruction at density
  1/n.
- So any argument that replaces (Q) by "regularise the host" must exclude Z_n-like hosts, or contain a 4-AP theorem.

### 6.2 The right weakening: upper-regularity
**(U_{K,η})**: e(X,Y,Z) ≤ K|X||Y||Z|/n for all X, Y, Z with sizes ≥ ηn.
- (Q) with θ implies (U_{1+θη⁻³, η}).
- Random squares satisfy (U) with K = 1 + o(1).
- G × Z₂ (G quasirandom) satisfies (U_{2,η}) but not (Q).
- Z_n fails (U_{K,η}) whenever η < 1/(4K), via I, J, I+J.

**[PROOF] Dense spots.** Failure of (U_{K,η}) means a "dense spot": X, Y, Z with sides in [ηn, n/K] and
e ≥ K|X||Y||Z|/n. Since e ≤ min(|X||Y|, …), all sides are ≤ n/K. So a dense spot is a positively filled
near-subsquare of order between ηn and n/K.

**[PROOF] Dense abelian pieces create dense spots.** An abelian piece with cn² cells and small fibres gives, through
Bohr/interval sums, a spot with K ≈ c/(4η). So fine-scale (U) excludes them, like (Q) does in §3.

### 6.3 Theorem Q′ [PROOF SKETCH; sparse-regularity technicalities = standard, Kohayakawa–Rödl type]
**Statement.** For κ, Γ₀, K there are η, η₀, c: (U_{K,η}) + (H with Γ₀, η₀) ⇒ c n³ (7,4)s in every κn²-subset.

**Changes from Theorem Q.**
- **Host regularity.** Regularise S (cell σ-algebra) and the host (triple energy E₃, bounded by Kn² on η-large
  partitions under (U)) jointly. Lemmas 3b, 4 and 5 become statements about the host's step function plus a
  cut-small and an L²-small error.
- **Main term needs no regularity.** With slots 1 and 4 constant (U″) on X×Y and slots 2 and 3 constant (p) on blk,
  the main term is exactly U″²p²·#configs, and #configs = Σ_{s∈Z}λ(s)² ≥ |blk|²/|Z| by Cauchy–Schwarz.
- **Relative thresholds.** The new difficulty is that block host-densities b can be small (≥ poly(1/m)), while the
  L²-thresholds must not depend on m.
  - **Mass lemma [PROOF]:** if Σ_B E_B ≤ δ²n² and block B is bad when E_B > δ″b_B²|B|, then the cell mass of bad
    blocks is Σ_bad b_B|B| ≤ (Σ_bad b_B²|B|)^{1/2}(Σ|B|)^{1/2} ≤ δn²/δ″^{1/2}.
  - So one can discard blocks where the host's L²-error is large *relative to b²*, at m-free cost.
- **Second moments.**
  - ‖D‖₂² ≤ ‖B‖_□²‖A‖_□² (Schatten-4), with B and A the row–symbol and column–symbol host matrices.
  - The variance of λ(s) is a column-sum variance of B.
  - Both are then within (1 + small) of their step-function values. This gives T2 and T3 with errors
    ≤ C√δ′·#configs, and T1 and T4 with errors poly(1/m)-small via F and η₀.
- The symbol-dependent part of P₁ on X×Y is controlled through the χ² form of the triple-energy increment. This is
  why E₃, and not plane energies, is the host energy: plane energies are not monotone under refining the third
  partition.

### 6.4 The resulting reduction
BES(7,4) ⇐ the two structured cases:
- **(a) Upper-regular hosts failing (H).** Conjecture QH′ [INSTINCT]: (U) ⇒ (H). Known (H)-obstructions are abelian
  pieces, and these break (U) (§6.2).
- **(b) Wild hosts,** with dense spots at all scales η → 0. Z_n and Z_n × (anything) are examples. Here 4-AP-strength
  input is unavoidable (§6.1).
  - Natural conjecture: dense spots at all scales ⇒ Bohr-set / approximate-group structure (Gowers–Long, robust
    version) ⇒ handled by group BES (Solymosi/NST, group-embeddable theorem) plus relative counting.
  - This is wall (ii) in its cleanest form: "multiscale near-subsquares ⇒ group".

## 7. Existence suffices: pieces of any order, and a decomposition conjecture

The node only needs **existence** of one (7,4) (Node(s=4) ⇔ BES(7,4)). So the following works:
1. Find a piece of L (a partial Latin square of order n′ → ∞, with fill ≥ c·n′²) on which S has relative density
   ≥ κ/2.
2. Apply a host theorem to that piece.

Supersaturation is only needed inside the host theorem.

### 7.1 [PROOF] Hybrid test model E(m,r): extensions are harmless for existence
**Model.** Take a quotient Latin square Q of order m (e.g. Z_m) and fibre squares R_{ab} of order r, and set
L((a,i),(b,j)) = (Q(a,b), R_{ab}(i,j)).
- This is Latin for all choices, and it is exactly the Latin squares with a subsquare partition (a congruence).
- With Q = Z_m and independent random R_{ab}, as m, r → ∞, L fails (U) and (H), and has no dense exact group piece
  (first moment). So neither Theorem Q nor group BES applies globally.

**Existence nevertheless.**
- **r ≥ r₀(κ):** some fibre has S-density ≥ κ. If fibres are quasirandom, apply Theorem Q to that fibre.
- **r < r₀:** a fibre type (S_{ab}, R_{ab}) takes boundedly many values, so a colour class C ⊆ Q-cells has density
  ≥ κ/T(r).
  - BES in Q applied to C gives coarse cells (a,b),(a′,b′),(a,b′),(a′,b) ∈ C with Q(a,b′) = Q(a′,b) and a ≠ a′.
  - Any (i,j) ∈ T gives the (7,4) ((a,i),(b,j)), ((a′,i),(b′,j)), ((a,i),(b′,j)), ((a′,i),(b,j)). It is valid
    because R_{ab′} = R_{a′b} = R.
- **Caveat.** This recursion does NOT close in general: the density drops κ → κ/2 or κ/T(r). So it only helps when
  the leaves are pieces of a known-good kind (quasirandom, or group).

### 7.2 [PROOF] Supersaturation in E(m,r) via type-aligned FK, given a bounded global type structure
Suppose:
- (i) S has a global weak-regularity partition of rows, columns and symbols of complexity M; and
- (ii) the fibre pairs (R_{ab′}, R_{a′b}) satisfy a cross counting lemma, so that the fibre (7,4)-count in a type
  pattern ≈ product of densities × r³ × type weights, on average over coarse squares.

Then restrict the type pattern to τ = τ′ (row types), σ = σ′ (column types), one symbol type ς.
- All four coarse corners are tested on the same set P_{τσς} = {(a,b) : d_{ab}(τ,σ,ς), d_{ab}(τ,σ,·) ≥ ε}.
- By pigeonhole some P_{τσς} is dense, and FK supersaturation on it gives ≥ c m³ r³ = c n³.

The obstruction to (i) is real: S can carry per-coarse-cell structure (e.g. per-cell symbol classes Σ_{ab}).
- Symbol profiles are handled by a random-coordinate trick: on each antidiagonal, Σ_{u,v}⟨G_u, G_v⟩ ≥ κ²m²r by
  Cauchy–Schwarz, and FK is applied to P′_ℓ := {G(ℓ) ≥ κ/4} ∩ {F ≥ κ/2} for a random symbol coordinate ℓ.
- Joint row/column/symbol per-cell structure needs a *relative* regularity over an unbounded coarse factor, which I do
  not have.

### 7.3 Decomposition Conjecture DC [INSTINCT]
Every Latin square of order n can be covered, up to εn² cells and with bounded overlap, by c-filled pieces of order
≥ n₀(ε) such that each piece is either:
- (Q-piece) relatively (Q) + (H), or
- (G-piece) an exact group piece (group-embeddable, c-filled).

**Consequences.**
- [PROOF] BES(7,4) ⇐ DC, given relative Theorem Q for partial hosts (needs the relative Lemmas 3–5) and Lemma R
  (§1.3, NST).
- [PROOF] DC holds for:
  - groups, products, and extensions of good pieces (§7.1);
  - twisted fields x∘y = xy − cx^py^{p²}, p ∈ {3, 5, 7} (twisted-H.md, modulo CFSG, cited tables, Lang–Weil and
    certificates).
- [DATA, not proof] Random squares look the same: (Q) is proved (EMM), but (H) only has numerical support.
- **Expected mechanism:** zoom into dense spots (§6.2) until (U) holds relatively, then apply QH′. Bottoming out
  means near-subsquares at every scale, which should be group-like (Gowers–Long).
- **Weak point:** S-density must transfer to some leaf. That requires the leaves to *cover* L, not just to exist.
  This is the multiscale-regularity issue of §6.1 again.

## 8. Definable hosts: an Elekes–Szabó-type dichotomy (2026-12-25, direction only)

**Setting.** Latin squares uniformly definable in finite fields: bounded formula complexity, q → ∞. In the
ultraproduct these are definable quasigroups in a pseudofinite field F.
- Twisted fields are 1-dim examples (F itself with x∘y = xy − cx^py^{p²}). They are not group isotopes, and over F̄_p
  they are not even quasigroups: bijectivity holds only on F_q-points.

**Conjecture DQH** [INSTINCT]. For such squares, either (Q) + (H) holds, or a definable piece of positive density is
generically isotopic to a definable group.
- For dim 1, the group would be abelian (G_a, G_m, an elliptic curve, or twisted tori).

**What it would give** [PROOF modulo DQH and the relative Theorem Q of §6.3/§7.3]. BES(7,4) for definable Latin
squares:
- group pieces are covered by Solymosi's finite-group (7,4) theorem;
- expanding pieces are covered by Theorem Q.

**Why it is plausible.**
- In the definable setting, failure of (Q) or (H) is equivalent, by Lang–Weil, to an extra Frobenius-stable
  top-dimensional component of the 4-, 6- or 2m-walk varieties. That is an algebraic invariant relation among walk
  endpoints.
- This is the input shape of the group configuration theorem. That theorem holds in supersimple theories
  (Ben-Yaacov–Tomašić–Wagner 2004), and pseudofinite fields have SU-rank 1.
- Definable groups in pseudofinite fields are virtually algebraic (Hrushovski–Pillay 1994).
- Over C the analogous statement is the Elekes–Szabó theorem (Raz–Sharir–de Zeeuw; Bays–Breuillard for the
  general form). Hrushovski's "pseudo-finite dimensions" gives a pseudofinite framework. [LIT pointers, not
  re-read.]

**Gap.**
- An extra component is a relation on *pair walks*, not a group configuration, so one must extract one.
- For twisted fields, the extra components that could occur (§12.91–98) were exactly tree or backtrack families
  (free-group trivial). This suggests that a non-tree invariant forces associativity relations, i.e. the
  Reidemeister condition generically, and hence a group via Weil's group-chunk theorem.
- Unproved. This is wall (ii) in the definable world, where the inverse theorem is model theory rather than additive
  combinatorics.

**Dim-1 sharpening** [PROOF sketch for (a); INSTINCT for (b)].
- **(a) ACF-definable 1-dim quasigroups are group isotopes.**
  - R_a^{−1}R_b is a 2-parameter family in Bir(Y), so genus(Y) ≤ 1.
  - Genus 0: the operation is a nondegenerate 2×2×2 trilinear form. Over F̄ it lies in the single dense
    GL₂³-orbit, with normal form 1 + xyz, hence a G_m-isotope; degenerate forms give G_a or no quasigroup.
  - Genus 1: the maps lie in E ⋊ (finite), giving an E-isotope.
- **(b) So every non-group 1-dim pseudofinite example is a Frobenius twist.**
  - Each partial map y ↦ f(x, y) must be *exceptional* (bijective on F_q-points only). Fried–Guralnick–Saxl,
    Müller and Lenstra–Zieve classify these: Dickson and power compositions, additive (sub-additive) polynomials, and
    sporadic families in char 2 and 3.
  - Natural conjecture: bounded-degree local permutation polynomials f(x, y) over F_q (q large) are either
    exceptional-isotopes of + or ×, or **biadditive presemifields** Σ c_{ij}x^{p^i}y^{p^j} (up to exceptional isotopy),
    or sporadic.
  - If so, **BES(7,4) for all bounded-degree polynomial Latin squares reduces to bounded-degree presemifields.**
    That is exactly the class where the twisted-field monodromy machinery (§12.81–98) applies.
  - [LIT to check] "local permutation polynomials" (Mullen; Gutierrez–Urroz) for an existing classification.
