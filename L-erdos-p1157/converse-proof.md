# Node (s = 4) ⇒ BES(7,4): full proof [PROOF, hand; Lean formalization in progress in lean/]

Together with the Lean theorem `p1157_s4_of_bes74` (BES(7,4) ⇒ node conclusion at s = 4), this shows that the
s = 4 case of `blue1157_closed_induced_witness` is EQUIVALENT to BES(7,4) for linear 3-graphs, which is open
(Shapira–Tyomkyn 2301.07758: BES known only for e = 3).

## Statements

**BES(7,4)** (the form used by `p1157_s4_of_bes74`):
∀ c > 0, eventually in n, every linear 3-uniform H ⊆ 2^{Fin n} with |H| ≥ c n² has 4 distinct edges whose union
has ≤ 7 points.

**Node** (frozen statement, see lean/node_statement.lean): for all η > 0, s ≥ 4, 0 < ε ≤ (s−2)/(9(s−1)),
eventually in n, for all E, S, V, colourings c, and F, hypotheses (H1)–(H11) imply the conclusion (C).
At s = 4 (b = 3, cap = 18 + 2|S|, ε ≤ 2/27):
- (H1) every e ∈ E has |e| = 3 and e ⊆ S; (H2) E linear; (H3) V ⊆ S, V ≠ ∅;
- (H4) a colouring c : Fin n → Fin 3 with (a) every edge rainbow, (b) each colour class of V has
  ≥ (2/9)εn vertices, (c) ∀ U, ∀ i ≠ j: |E[U]| ≤ |U_i|·|U_j|;
- (H5) 2εn|S| ≤ 9|E|;
- (H6) ∀ D ⊆ V: 2εn|D| ≤ 9·#{e ∈ E : e ⊆ V, e ∩ D ≠ ∅};
- (H7) 27εn ≤ 18 + 2|S| and ∀ e ∈ E: 3·Σ_{x∈e} deg_E(x) ≤ 18 + 2|S|;
- (H8) F ⊆ E, ηn³ ≤ tri F;
- (H9) ∀ G ⊆ F: ηn(|F| − |G|) ≤ tri F − tri G;
- (H10) every F-triangle J has W ⊇ ∪J with |W| ≤ 6, |W| ≤ |E[W]| + 3, |E[W]| < 4, and W closed
  (every e ∈ E with |e ∩ W| ≥ 2 lies in W);
- (H11) 486·tri F ≤ n(2n+9)(2n+18).
- (C) ∃ W, |W| ≤ 7, 2|W| + 4 ≤ 3|E[W]| + 6, and a triangle J ⊆ E[W] with J ∩ F ≠ ∅.

Here tri K = #{J ⊆ K : |J| = 3, |∪J| = 6}. For linear K this counts "triangles": 3 edges, pairwise meeting
in single distinct points (union 6 ⇔ pairwise intersections 1,1,1 with empty triple intersection).

## Theorem. Node ⇒ BES(7,4).

Suppose BES(7,4) fails for some c > 0: for infinitely many n there is a linear 3-uniform H on Fin n with
|H| ≥ cn² and no 4 distinct edges on ≤ 7 points ("(7,4)-free"). Constants:
- c₁ := c/4096; ε₀ := c₁; δ₀ := triangleRemovalBound(ε₀) > 0 (Mathlib);
- η := δ₀/500; ε := min(1/100, c₁/2) (so 0 < ε ≤ 2/27).
Apply the node with s = 4, these η, ε. It yields N such that the implication holds for all n ≥ N. Pick a bad n ≥ N
that is also large enough for the finitely many "n large" estimates below. We build E, S, V, c, F from H that
satisfy (H1)–(H11). (C) then gives 4 distinct edges of E on ≤ 7 points, which yields such edges in H (Step 1),
a contradiction.

### Step 1: tripartite split (replaces random colouring; deterministic)
Let q := ⌊n/15⌋ and k(x) := ⌊x/q⌋ ∈ {0,…,15} (n large). Write each edge as x₀ < x₁ < x₂ and give it the
class (k(x₀), k(x₁), k(x₂)) ∈ {0..15}³. By pigeonhole, some class (a₀,a₁,a₂) contains ≥ |H|/4096 edges.
Let t := {(x₀ mod q, x₁ mod q, x₂ mod q)} ⊆ (Z/q)³ over those edges. Embed emb(r₀,r₁,r₂) := {r₀, q + r₁, 2q + r₂}
⊆ S := {0,…,3q−1} ⊆ Fin n, and let E := emb(t).
- Within the class, xᵢ = aᵢq + rᵢ, so edge ↦ triple is injective: |E| = |t| ≥ |H|/4096 ≥ c₁n².
- Projection ψ: block i ∋ iq + r ↦ aᵢq + r maps each E-edge onto its H-edge, and different E-edges go to
  different H-edges.
- **t is "explicitly disjoint"** (any two coordinates determine the third). If two triples agree in
  coordinates i < j, the H-edges share the points aᵢq + rᵢ and aⱼq + rⱼ. These are its i-th and j-th smallest
  points, so they are distinct. Linearity of H makes the edges, hence the triples, equal. So E is linear: two
  E-edges sharing 2 points share 2 coordinates.
- **(7,4) transfer:** if 4 distinct E-edges lie in a set W with |W| ≤ 7, their ψ-images are 4 distinct H-edges in
  ψ(W), and |ψ(W)| ≤ 7. So **E is (7,4)-free**.
- Colouring: c(x) := block of x (0, 1 or 2) for x ∈ S, arbitrary elsewhere. Every E-edge is rainbow.

### Step 2: supersaturation (Mathlib triangle removal)
Let G := TripartiteFromTriangles.graph t on Fin q ⊕ Fin q ⊕ Fin q (3q vertices). Since t is explicitly disjoint
and ε₀(3q)² ≤ c₁n² ≤ |t|, Mathlib `farFromTriangleFree` and `FarFromTriangleFree.le_card_cliqueFinset` give
#triangles(G) ≥ δ₀(3q)³.
- Every triangle of G is {in₀ a, in₁ b, in₂ c} with (a,b,c′), (a,b′,c), (a′,b,c) ∈ t (`graph_triple`).
- If a = a′, b = b′ or c = c′, explicit disjointness gives (a,b,c) ∈ t; there are ≤ |t| such triangles.
- Otherwise the three triples are distinct. Their emb-images pairwise meet in exactly one point (2q+c, q+b, a
  respectively), and no point lies in all three, so they form an E-triangle. The map is injective, since the
  pairwise meeting points recover (a,b,c).
- Hence tri E ≥ δ₀(3q)³ − |t| ≥ δ₀ 27(n/15 − 1)³ − n² ≥ (δ₀/250)n³ for n large (27/3375 = 1/125).

### Step 3: robust F (pruning)
Let k := 3ηn. Repeatedly delete from F (starting at F = E) an edge lying in < k triangles of the current F.
- Each deletion destroys < k triangles, and there are ≤ |E| ≤ q² ≤ n²/225 deletions. So
  tri F ≥ (δ₀/250)n³ − 3ηn·n²/225 ≥ (δ₀/500)n³ = ηn³ — this is (H8).
- In the final F every edge lies in ≥ k triangles of F.
- (H9): for G ⊆ F, the triangles of F not in G are those using an edge of D := F∖G. Each such triangle is
  counted at most 3 times in Σ_{e∈D} t_F(e) ≥ k|D|, so tri F − tri G ≥ k|D|/3 = ηn(|F| − |G|).

### Step 4: V (peeling) and (H3), (H4b), (H6)
Let k′ := (2/3)εn. Repeatedly delete from V (starting at V = S) a vertex lying in < k′ edges of E[V].
- At most |S| ≤ n deletions, each killing < k′ edges, so < k′n = (2/3)εn² ≤ (c₁/3)n² < |E| edges are lost.
  Hence E[V] ≠ ∅, so V ≠ ∅ (H3), and every x ∈ V has deg_{E[V]}(x) ≥ k′.
- (H6): #{e ⊆ V : e ∩ D ≠ ∅} ≥ (1/3)Σ_{x∈D} deg_{E[V]}(x) ≥ k′|D|/3 = (2/9)εn|D|.
- (H4b): take x ∈ V of colour i. Its ≥ k′ edges in E[V] are rainbow and, by linearity, pairwise share only x.
  So for each j ≠ i they have distinct colour-j vertices in V: |V_j| ≥ k′. Doing the same from a vertex of
  another colour gives |V_i| ≥ k′. And k′ = (2/3)εn ≥ (2/9)εn.

### Step 5: the remaining hypotheses
- (H1), (H2), (H4a): Step 1. (H4c): e ↦ (colour-i point, colour-j point) is injective on E[U] by linearity, with
  values in U_i × U_j.
- (H5): 2εn|S| ≤ 2εn² ≤ c₁n² ≤ |E|, and 9 ≥ 1.
- (H7a): 27εn ≤ 0.27n ≤ 2·3q ≤ 18 + 2|S|, since 6q ≥ 6(n/15 − 1) = 0.4n − 6 and n is large.
- **(H10) from (7,4)-freeness.** Take W := ∪J (6 points). E[W] = J: a 4th edge inside W would give 4 edges on
  6 points. Closed: an e ∈ E∖J with |e ∩ W| ≥ 2 gives J ∪ {e}, 4 edges on ≤ 7 points. Then |W| = 6 ≤ 6,
  6 ≤ 3 + 3, and 3 < 4.
- **(H7b) from (7,4)-freeness.** Let e = {a,b,γ} with colour classes A, B, Γ of S.
  - For a vertex x and a class X not containing x, the X-neighbours of x are in bijection with the edges at x
    (linear and rainbow), so |N_X(x)| = deg x.
  - Let Z := (N_Γ(a) ∩ N_Γ(b)) ∖ {γ}, so |Z| ≥ deg a + deg b − |Γ| − 1.
  - For z ∈ Z let f = {a, b_z, z} and g = {a_z, b, z}. Then e, f, g are 3 distinct edges, pairwise meeting in
    a, b, z: a triangle.
  - If some edge h contained a_z and γ, then h ∉ {e, f, g}: h = e would force a_z = a, which forces f = g ∋ b,
    so f = e, but z ≠ γ; h = f would force a_z = a; h = g would force z = γ. Then {e, f, g, h} would be 4 edges
    on ≤ 7 points. So a_z ∉ N_A(γ).
  - z ↦ a_z is injective (b fixed, linearity) into A ∖ N_A(γ), so |Z| ≤ |A| − deg γ.
  - Therefore deg a + deg b + deg γ ≤ |A| + |Γ| + 1. Permuting roles gives the same with any two classes.
    Summing the three: 3·Σ_{x∈e} deg x ≤ 2(|A| + |B| + |Γ|) + 3 ≤ 2|S| + 18.
- **(H11).** A triangle is determined by an edge e₁ ∈ F, the apex z ∈ S, and two points of e₁ (as in
  `p1157_tri_le`, apex restricted to S). So tri F ≤ 9|S||F| ≤ 9·3q·q² = 27q³ ≤ 27n³/3375 = n³/125.
  Then 486·tri F ≤ 486·27q³ ≤ 13122n³/3375 ≈ 3.89n³ ≤ 4n³ ≤ n(2n+9)(2n+18).
  (An earlier draft wrote 8n³ here. The right side is ≈ 4n³, which still suffices because q ≤ n/15.)

### Step 6: contradiction
The node gives W with |W| ≤ 7 and 2|W| + 4 ≤ 3|E[W]| + 6, containing a triangle J ⊆ E[W]. So |W| ≥ |∪J| = 6,
hence 3|E[W]| ≥ 2·6 − 2 = 10, so |E[W]| ≥ 4: four distinct E-edges inside W, |W| ≤ 7. By Step 1 this gives a
(7,4) in H. Contradiction. ∎

Remarks.
- Only s = 4 is used. The node at s = 4 alone implies BES(7,4), so the node as a whole is at least as hard
  as BES(7,4).
- The node's ε-bound 2/27 is exactly the Gishboliner–Solymosi threshold (see bes74-research.md A). Our instance
  is far below it (ε ≈ c/8192), as it must be.

## Formal status (2026-12-23, epoch 5): [PROOF, Lean-checked locally and server-compiled]

`lean/helpers_epoch5c.lean` (server-compatible: no set_option/variable, default heartbeats, 0 warnings) proves
`p1157_bes74_of_node : p1157_nodeProp → p1157_BES74`. `p1157_nodeProp` is the frozen node statement, verbatim.
Together with `p1157_s4_of_bes74`, this gives **node(s=4) ⇔ BES(7,4)** for linear 3-graphs.
Both theorems use only the axioms [propext, Classical.choice, Quot.sound].
Server drafts:
- vj_eb527f2bd3160634528b9d37f7037bf4: rejected, because set_option, variable and maxHeartbeats are banned.
- vj_4ae72effd0edd5c8a6276c06efa41f31: WORKER_ENV_FAULT (deprecation-warning flood).
- **vj_70bd6ad43abbd2ed37e62ab5c9c32cf5: all helpers compiled.** The only error is the deliberately failing dummy body at line 1528.
Checkpoint jh-e5-ckpt-conv-01 was saved with a summary.

Constants in the formal version differ from the hand proof above:
- Supersaturation uses Mathlib's triangle removal on the **shadow graph** of E, not on tripartite triples.
  Each non-edge triangle of the shadow sits inside the 6-point union of a linear triangle J; there are ≤ C(6,3)=20 per J.
  So `δ₀·n³ ≤ |E| + 20·tri(E)`.
- Split: q=⌊n/15⌋, keys (x_i/q) ∈ Fin 16³, so |H| ≤ 4096|E|. E lives on S=[0,3q) with colour blocks of size q.
- |E| ≤ q² ≤ n²/225 (from H4c on S), which pays for the pruning loss k|E|.
- Parameters: c₁=c/4096, δ₀=triangleRemovalBound c₁, η=δ₀/100, k=⌈3ηn⌉, ε=min(c₁/14,1/100), k'=⌈(2/3)εn⌉.
- Large n: n≥210, n≥200/δ₀, n≥10/c₁.
