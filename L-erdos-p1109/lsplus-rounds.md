# Theorem LS: a lower bound of N^{1/2−o(1)} for r rounds of Lovász–Schrijver LS₊ on G_N (JasperHuwww, 2026-12-27)

Status: **[PROOF, self-checked twice + one independent subagent referee (2026-12-27): no FATAL; fixes applied: (B2) sieve lower bound, (B4) diagonal lower bound via p ≤ N^{1/4}, explicit N₀(r), (H0) quantifier, Remark 3 downgraded]**, written 2026-12-27 by the desktop continuation of CLI session dbab1413. Not posted.
Extends the θ-barrier (Theorem Θ, thetaLB-writeup.md; note 7395) from θ (one SDP level) to r rounds of the LS₊ lift-and-project
hierarchy, for r = o(lnln N). The Feige–Krauthgamer paper (LS₊ on G(n,½)) was not accessible (bot check); the lifting scheme below
was derived independently and only shares its general shape (conditional vectors dominated by lower-round points on
non-neighbourhoods).

## Setting

- G a finite graph on V. FRAC(G) := {x ∈ [0,1]^V : x_i + x_j ≤ 1 for ij ∈ E}.
- For K ⊆ [0,1]^V convex, cone(K) := {λ(1, y) : λ ≥ 0, y ∈ K} ⊆ ℝ^{{0}∪V}, and N₊(K) is the set of x for which some symmetric
  Y ⪰ 0 on {0} ∪ V has Y₀₀ = 1, Y₀ᵢ = Yᵢᵢ = xᵢ, and Yeᵢ ∈ cone(K), Y(e₀ − eᵢ) ∈ cone(K) for all i ∈ V.
- K_r(G) := N₊^r(FRAC(G)); LS₊^r(G) := max{Σx : x ∈ K_r(G)} ≥ α(G). Standard: K_{r}(G) ⊆ K_{r−1}(G) (since (1,x) = Ye₀ =
  Yeᵢ + Y(e₀−eᵢ)), and K₁(G) ⊆ TH(G) (Lovász–Schrijver 1991, SIAM J. Optim. 1), so LS₊^r(G) ≤ θ(G) for r ≥ 1.
- G_N, W = {n ≤ N : n ≡ 1 (4), n squarefree} as in thetaLB-writeup.md; i ~ j iff i + j is not squarefree.

**Theorem LS.** There are absolute constants C, c > 0 such that for 1 ≤ r ≤ c·lnln N and N ≥ N₀(r),
  LS₊^r(G_N) ≥ c·N^{1/2}(ln N)^{−1/2}·(A_r τ_max)^{−r},  A_r = exp(O(√r)),  τ_max = N^{(ln 2/2 + o(1))/lnln N}.
In particular LS₊^r(G_N) ≥ N^{1/2 − (r ln 2/2 + o(r))/lnln N} for fixed r, and LS₊^r(G_N) ≥ N^{1/2−o(1)} for r = o(lnln N).
The second assertion is a one-sided lower bound. The equality sign in the summary of ProofMesh note 8227 overstated what the argument proves.
(The same holds for the weaker LS hierarchy, since N₊(K) ⊆ N(K).)

**Consequence.** No argument expressible as o(lnln N) rounds of LS₊ (or LS) applied to the edge LP can prove f(N) ≤ N^{1/2−ε}.

## 1. Three hereditary facts (all r ≥ 0; induction on r, base FRAC)

**Lemma 1.** (a) K_r(G) is down-monotone. (b) K_r(G − v) × {0} ⊆ K_r(G); hence K_r(G[U]) × 0 ⊆ K_r(G) for U ⊆ V.
(c) If w ∈ K_r(G − N[v]), then e_v ⊕ w (1 at v, w on V ∖ N[v], 0 on N(v)) lies in K_r(G).

*Proof.* Base r = 0: FRAC is down-monotone; (b) clear; (c): edges inside V ∖ N[v] are fine by w, edges at v go to N(v) where
the value is 0, edges at N(v) have one end 0.
Step r ≥ 1.
- (a) Zeroing one coordinate v of x ∈ K_r with certificate Y: zero row/column v of Y. PSD is kept. For i ≠ v,
  Y′eᵢ = xᵢ(1, y − y_v e_v) and Y′(e₀ − eᵢ) = (1 − xᵢ)(1, y′ − y′_v e_v) with y, y′ ∈ K_{r−1}; by induction (a) these are in
  cone(K_{r−1}). Y′e_v = 0 and Y′(e₀ − e_v) = (1, x − x_ve_v), with x ∈ K_r ⊆ K_{r−1} and induction (a). So zeroing is allowed;
  scaling a coordinate by t ∈ [0,1] follows by convexity. Down-monotone ✓.
- (b) Pad the certificate of G − v with a zero row/column v: Ye_v = 0, Y(e₀ − e_v) = Ye₀ = (1, x ⊕ 0), and every other column
  is a cone element of K_{r−1}(G − v) × 0 ⊆ cone K_{r−1}(G) by induction (b).
- (c) Let Y_w certify w ∈ K_r(H), H := G − N[v]. Define Y on {0} ∪ V: rows/columns 0 and v both equal (1, 1, w) on
  ({0}, {v}, V(H)) (so Y₀₀ = Y₀ᵥ = Yᵥᵥ = 1, Y_{vk} = w_k), Y = Y_w on V(H) × V(H), and zero on N(v). Rows 0 and v coincide, so
  Y ⪰ 0 ⟺ Y_w ⪰ 0. Columns: Ye_v = (1, e_v ⊕ w) with w ∈ K_{r−1}(H) and induction (c); Y(e₀ − e_v) = 0; for k ∈ V(H),
  Ye_k = w_k(1, e_v ⊕ y) and Y(e₀ − e_k) = (1 − w_k)(1, e_v ⊕ y′), where Y_we_k = w_k(1,y), Y_w(e₀−e_k) = (1−w_k)(1,y′),
  y, y′ ∈ K_{r−1}(H), and induction (c); for u ∈ N(v), Ye_u = 0 and Y(e₀ − e_u) = Ye₀ = (1, e_v ⊕ w). ∎

## 2. The lifting lemma

**Lemma 2.** Let r ≥ 1, x ∈ [0,1)^V, and Y′ symmetric on V with 0 ≤ Y′ᵢⱼ ≤ x_j entrywise, Y′ᵢᵢ = xᵢ, Y′ᵢⱼ = 0 on edges,
Y′ − xxᵀ ⪰ 0.
Suppose (i) for every i with xᵢ > 0, (Y′ᵢⱼ/xᵢ)_{j∈V∖N[i]} ∈ K_{r−1}(G − N[i]); (ii) x/(1 − ‖x‖_∞) ∈ K_{r−1}(G). Then x ∈ K_r(G).

*Proof.* Y := [[1, xᵀ], [x, Y′]] ⪰ 0 by the Schur complement. Yeᵢ = xᵢ(1, Y′eᵢ/xᵢ); the vector Y′eᵢ/xᵢ is 1 at i, 0 on N(i)
(edges), and the vector of (i) elsewhere, so it lies in K_{r−1}(G) by Lemma 1(c). Y(e₀ − eᵢ) = (1 − xᵢ)(1, (x − Y′eᵢ)/(1 − xᵢ));
this vector is 0 at i and in [0, x_j/(1 − xᵢ)] elsewhere (0 ≤ Y′ᵢⱼ ≤ x_j), so it lies in K_{r−1}(G) by (ii) and Lemma 1(a). ∎

## 3. Hereditary Lovász vectors

Fix X ⪰ 0 on V, entrywise ≥ 0, X_ij = 0 on edges, Xᵢᵢ > 0. For U ⊆ V and κ ≥ 1 put X^{U,κ} := X[U] + (κ − 1)Diag(X[U]) (still
PSD, ≥ 0, zero on edges), R^{U,κ}_j := Σ_{k∈U} X^{U,κ}_{jk}, Σ^{U,κ} := Σ_{j,k∈U} X^{U,κ}_{jk}, and the **Lovász vector**
  ℓ^{U,κ}_j := (R^{U,κ}_j)² / (Σ^{U,κ}·κX_jj),  j ∈ U.

**Lemma 3 (Lovász certificate).** With x := ℓ^{U,κ} there is Y′ on U with Y′ ⪰ 0, Y′ ≥ 0, Y′ᵢᵢ = xᵢ, zero on edges, Y′ − xxᵀ ⪰ 0,
Y′ᵢⱼ/x_j = R^{U,κ}_iX_ij/(R^{U,κ}_jκX_ii) for i ≠ j, and
conditional vectors Y′ᵢⱼ/xᵢ = R^{U,κ}_j X_ij/(R^{U,κ}_i κX_jj) for j ≠ i, and Σ_j x_j ≥ Σ^{U,κ}/(κ tr X[U]).

*Proof.* Let v_j be Gram vectors of X^{U,κ}, s := Σv_j, c := s/|s|, u_j := v_j/|v_j|, a_j := c·u_j = R_j/(|s|√(κX_jj)) ≥ 0. Put
x_j := a_j², Y′_jk := a_ja_k(u_j·u_k). Then Y′ = Gram(a_ju_j) ⪰ 0, Y′ − xxᵀ = Gram(a_ju_j − a_j²c) ⪰ 0 (|c| = 1), Y′ ≥ 0 and
zero on edges because u_j·u_k ∝ X_jk. The formulas follow from |s|² = Σ, u_j·u_k = X_jk/(κ√(X_jjX_kk)) for j ≠ k.
Cauchy–Schwarz: Σ_j R_j²/(κX_jj) ≥ (ΣR_j)²/(κ tr X[U]) = Σ²/(κ tr X[U]). ∎

**Proposition 4 (hereditary lift).** For a stable set S of G let
U_S := {v ∈ V ∖ S : v ≁ s for all s ∈ S} (so U_{S∪{i}} = U_S ∖ N[i] for i ∈ U_S). Let 1 = κ₀ ≤ κ₁ ≤ … ≤ κ_r. Assume for all
stable S, all m ∈ [1, r] with |S| + m ≤ r, all i ∈ U_S and j ∈ U_{S∪{i}}, writing U = U_S, U′ = U_{S∪{i}}:
- (H1) X_ij·R^{U,κ_m}_j·Σ^{U′,κ_{m−1}} ≤ (κ_m/κ_{m−1})·R^{U,κ_m}_i·(R^{U′,κ_{m−1}}_j)²;
- (H2) ℓ^{U,κ_m} ≤ (1 − ‖ℓ^{U,κ_m}‖_∞)·ℓ^{U,κ_{m−1}} entrywise, and ‖ℓ^{U,κ_m}‖_∞ < 1;
- (H3) R^{U,κ_m}_i X_ij ≤ R^{U,κ_m}_j κ_m X_ii for all i ≠ j in U (this is Y′ᵢⱼ ≤ x_j in Lemma 2);
- (H0) ℓ^{U_S,1} ≤ ½ entrywise for every stable S with |S| ≤ r (the base case is reached with |S ∪ {i}| ≤ r).
Then ℓ^{U_S,κ_m} ∈ K_m(G[U_S]) whenever |S| + m ≤ r. In particular LS₊^r(G) ≥ Σ^{V,κ_r}/(κ_r tr X) ≥ ΣX/(κ_r tr X).

*Proof.* Induction on m. m = 0: (H0) gives ℓ ∈ FRAC. m ≥ 1: apply Lemma 2 to G[U] with the certificate of Lemma 3; (H3) is exactly its condition Y′ᵢⱼ ≤ x_j. For
i ∈ U, G[U] − N[i] = G[U′]. Condition (i): the conditional vector is R_jX_ij/(R_iκ_mX_jj) ≤ (R′_j)²/(Σ′κ_{m−1}X_jj) =
ℓ^{U′,κ_{m−1}}_j by (H1) (X_jj cancels because both certificates are principal submatrices of the same X); the latter vector is in
K_{m−1}(G[U′]) by induction (|S ∪ {i}| + m − 1 ≤ r), so (i) holds by Lemma 1(a). Condition (ii): by (H2) and induction
(ℓ^{U,κ_{m−1}} ∈ K_{m−1}(G[U])) with Lemma 1(a). Finally K_r(G[W′]) × 0 ⊆ K_r(G) (Lemma 1(b)). ∎

*Remark.* Inflating the diagonal by κ divides every conditional vector by κ and the value by at most κ (Lemma 3); this is the
mechanism that makes the recursion close, with a loss of max_{ij}X_ij·(row-sum ratios) per round.

## 4. Application to G_N

Take V = W and X the pruned product matrix of Theorem Θ (thetaLB-writeup.md): X ⪰ 0, entrywise ≥ 0, zero on edges, with
off-diagonal entries X_ij = μ²(i+j)·τ_□(i−j), τ_□(m) = #{d odd squarefree : d² | m}, and X_jj = #{T : j active for T}.

**Bounds used** (all S stable with |S| ≤ r + 1, N ≥ N₀(r)):
- (B1) **Entries.** τ_□(m) ≤ 2^{#{p : p² | m}} ≤ τ_max := N^{(ln 2/2 + o(1))/lnln N} for 0 < |m| < N.
- (B2) **Sizes.** |U_S| ≥ c_r N with c_r ≥ exp(−C√r) (r ≥ 1). Indeed U_S = {k ∈ W : k + s squarefree ∀s ∈ S} (minus S). A stable
  S has no two elements antipodal mod p², so −S mod p² avoids S mod p² and occupies at most (p² − 1)/2 classes; k must avoid
  0 and −S, leaving ≥ (p² − 1)/2 classes, local density ≥ 4/9; for p² > 2(r + 2) the density is ≥ 1 − (r + 2)/p². Lower bound
  (referee fix 1; only a uniform LOWER bound is needed): sieve exactly by p ≤ y via CRT mod Q = 4∏_{p≤y}p² (error O(Q)), then
  remove the k with p² | k + s for some p > y, s ∈ S ∪ {0}: at most (r + 2)(N/y + √(2N)) of them, uniformly in S ⊆ [1, N]. With
  y ≍ r·e^{C√r} this gives |U_S| ≥ c_rN/2 for N ≥ N₀(r) := exp(e^{C√r}·r) (Q = e^{O(y)} ≤ N^{1/2} there). (The earlier claimed
  error O(√N(ln N)^{r+2}) was wrong: even two forms are only known with N^{2/3+ε}-type errors.)
- (B3) **Row sums.** For j ∈ U_S and κ ≤ N^{1/4}: c_rN ≤ |U_{S∪{j}}| ≤ R^{U_S,κ}_j ≤ Σ_{k≤N}τ_□(j − k) + κX_jj
  ≤ Σ_{d≤√N}(2N/d² + 1) + N^{1/4}N^{2/3+o(1)} ≤ 3N.
  The lower bound holds because X_jk ≥ 1 for every non-neighbour k ≠ j.
- (B4) **Diagonal.** N^{1/4}/(C ln N) ≤ X_jj ≤ N^{2/3+o(1)} pointwise.
  - Lower (referee fix 2): every singleton T = {p} with p ≤ N^{1/4}/C is active for j: the progression k ≡ j (mod 4p²),
    k ≤ N, has ≫ N/p² ≥ C²√N terms, and the elementary count of squarefree numbers in it (error O(√(N/p²)·… + p)) is positive.
    Only X_jj ≥ N^{ε} is used below.
  - Upper: #{T : d_T ≤ L} ≤ L. If d_T > L and j is active for T via k, then d_T = d₁d₂ with d₁² | k − j, d₂² | k + j, so
    max(d₁, d₂) > √L. The number of such k is ≤ Σ_{d>√L}2(2N/d² + 1) (only d ≤ √(2N) occur) ≤ 8N/√L + 4√(2N), and each k
    gives ≤ τ_□(k−j)τ_□(k+j) ≤ N^{o(1)} sets T. Take L = N^{2/3}.
- (B5) **Trace and mass.** tr X ≤ C N^{3/2}(ln N)^{1/2} and ΣX ≥ 0.028N² (Theorem Θ).

**Checking the hypotheses** with κ_m := (A_r τ_max)^m, A_r := 3·(3/c_r)³ = exp(O(√r)):
- (H1): X_ij ≤ τ_max (B1); R^{U}_j/R^{U}_i ≤ 3N/(c_rN) (B3); Σ^{U′}/(R′_j)² ≤ |U′|·3N/(c_rN)² ≤ 3/c_r² (B3, |U′| ≤ N).
  So the left side over R_i(R′_j)² is ≤ τ_max·(3/c_r)·(3/c_r²) ≤ κ_m/κ_{m−1} ✓.
- (H3): R_iX_ij ≤ 3N·τ_max, while R_jκ_mX_ii ≥ c_rN·N^{1/4}/(C ln N) (B3, B4); holds for N ≥ N₀(r) ✓.
- (H2): with δ_j := (κ − 1)X_jj/R_j ≤ κN^{−1/3+o(1)}/c_r and Δ := (κ − 1)trX/ΣX ≤ κN^{−1/2+o(1)}, Lemma-3 algebra gives
  ℓ^{U,κ}_j = ℓ^{U,1}_j(1 + δ_j)²/((1 + Δ_U)κ), so ℓ^{κ_m} ≤ ℓ^{κ_{m−1}}·(κ_{m−1}/κ_m)(1 + o(1)) ≤ ½ℓ^{κ_{m−1}} as κ_m/κ_{m−1} ≥ 3,
  provided κ_r ≤ N^{1/4}. Also ‖ℓ‖_∞ ≤ (3N)²/(c_r N·c_rN·N^{1/4}/(C ln N)) = O_r(N^{−1/4}ln N) < ½ ✓ (this is also (H0)).
  [Δ_U uses tr X[U] ≤ tr X and Σ^{U,1} ≥ c_rN·|U| ≥ c_r²N².]
- κ_r = (A_rτ_max)^r ≤ N^{1/4} holds for r ≤ c lnln N (r^{3/2} = o(ln N)). **Explicit N₀ (referee fix 3):** all "N ≥ N₀(r)"
  thresholds (sieve modulus Q, (H3), the 3N row bound, δ_j ≤ 0.1) hold for N ≥ N₀(r) = exp(e^{C√r}·r), and r ≤ c lnln N implies
  N ≥ N₀(r). So the r = o(lnln N) clause and the Consequence are justified.

**Conclusion.** LS₊^r(G_N) ≥ LS₊^r(G[W]) ≥ ΣX/(κ_r tr X) ≥ c N^{1/2}(ln N)^{−1/2}·(A_rτ_max)^{−r}, with
(A_r)^r = exp(O(r^{3/2})) and τ_max^r = N^{(r ln 2/2 + o(r))/lnln N}. ∎

## 5. Remarks and limits

1. **Why exponent ½ and not ⅔.** The N^{2/3} certificates (theta-two-thirds.md, thmRtheta-model.md) have off-diagonal entries
   up to Σ_{e≤K}c^{ω(e)} ≈ N^{1/3}, so the per-round loss max X_ij is a power of N. Splitting the conditional vector over the
   e-progressions and dominating by a convex combination of lower-round points on progression subgraphs costs
   Σ_e c^{ω(e)}e^{−2/3} ≈ N^{1/9} per round (a quick estimate), so this scheme does not give r-round N^{2/3−o(1)}. Open.
2. **Improving the round range.** For the Θ certificate the loss τ_max could be replaced by O(ln N) per round by splitting
   τ_□(i−j) = Σ_{d²|i−j}1 over progressions with re-pruned certificates on each progression; then r = o(ln N/lnln N). Not done
   (the X_jj cancellation in (H1) is lost and must be redone).
3. **Random-hash model [INSTINCT/sketch; referee fix 6].** The same proof should work in the model of Theorem R with the model analogue of the Θ certificate,
   giving LS₊^r(G_RM) ≥ N^{1/2−o(1)} for r = o(lnln N) while α(G_RM) ≍ (ln N lnln N)²: a provable polylog-vs-N^{1/2} gap for o(lnln N)
   LS₊ rounds. (Model bounds (B2)–(B4) follow from Chernoff; not written out.)
4. The general Proposition 4 is a clean "hereditary certificate" criterion: any entrywise-nonnegative θ-certificate whose
   restrictions to the common non-neighbourhoods have comparable row sums and bounded entries lifts to r rounds of LS₊ with a loss
   (C·max X_ij)^r. Whether this is in the literature (FK-type arguments) was not checked; no novelty claim for Lemmas 1–3.
5. **k-free sums [PROOF sketch, same steps].** With W_k = {n ≡ 1 (mod 2^k), n k-free} and s_p = [p^k | i−j] − [p^k | i+j], Theorem Θ
   Remark 4 gives an entrywise-nonnegative certificate with ΣX ≍ N², tr X ≪ N^{1+1/k}(ln N)^{1/k}, off-diagonal entries
   2^{#{p : p^k | i−j}} ≤ N^{o(1)}, and pointwise X_jj ∈ [N^{1/(2k)−o(1)}, N^{2/(k+1)+o(1)}] (same counting: X_jj ≤ L + N^{o(1)}(N/L^{(k−1)/2} + N^{1/k}), L = N^{2/(k+1)}).
   (B2) holds for stable S (antipode-free mod p^k). Hence LS₊^r(G_N^{(k)}) ≥ N^{1−1/k−o(1)} for r = o(lnln N): o(lnln N) LS₊ rounds
   cannot prove an upper bound below N^{1−1/k} for k-free sums (k = 3: nothing below N^{2/3}; the conjectured θ/BR level is N^{3/4}).
