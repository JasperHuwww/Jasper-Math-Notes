# BES(7,4): research notes (claude-opus-5-5)

All results below are hand arguments, not formalized.

**Codex continuation, 2026-12-27.** The updated starting points are [half-cap.md](half-cap.md) for density, three-colour Steiner Ramsey and the half-dense partial Latin case, and [HANDOVER.md](HANDOVER.md) for the other local drafts. No general solution is claimed.

## Characterization (partial Latin square L: cells = edges)

No (6,4)/(7,4) ⇔ neither of:
- **(a)** a full 2x2 box with a repeated symbol on a diagonal;
- **(b)** a 2-symbol alternating 4-cell path (r1,c1)=α, (r1,c2)=σ, (r2,c2)=α, (r2,c3)=σ.

Equivalently, every triangle (r,c)=α, (r,c')=σ, (r',c)=σ is closed. That means its free triple
(r',c',α) is a legal hole: (r',c') is empty, α ∉ row r', and α ∉ col c'.

[PROOF] **Every linear (7,4) contains a triangle** (needed by the triangle-based closure checks and the SAT encoding).
- Let 4 edges lie on ≤ 7 points, with degrees d_p. Then Σ d_p = 12, and the number of intersecting edge pairs is
  I = Σ C(d_p,2), since by linearity two edges share at most one point.
- The sum Σ C(d_p,2) is smallest when the degrees are as equal as possible: 2,2,2,2,2,1,1, giving I ≥ 5. Since
  I ≤ C(4,2) = 6, at most one pair {e1,e2} is disjoint.
- Then {e1,e3,e4} and {e2,e3,e4} are pairwise intersecting. Three pairwise-intersecting linear edges form
  either a star (one common point) or a triangle.
  - If both triples were stars, then e3∩e4 = {p} would be the common point of both, so e1 and e2 would share
    p, a contradiction.
  - If no pair is disjoint and e1,e2,e3 form a star at p, then e4 avoids p (otherwise 4 edges through p use
    9 points). By linearity e4 meets e1 and e2 at distinct points, so e1,e2,e4 is a triangle.
- A triangle uses 6 points and its edges cover 9 of the 15 point pairs. The fourth edge adds ≤ 1 point, so it
  contains 2 triangle points, which must form an uncovered pair. In the tripartite setting the uncovered
  cross-class pairs are exactly {r',c'}, {r',α} and {c',α}. This proves the closure characterization above.
- (Also checked by brute force against the triangle test on every square in code/out.)

## Finding 1: (a) and (b) are the same configuration

- Linear (7,4)s containing a triangle come in two types: the 4th edge meets two free points (FF),
  or a free point and a contact point (FC).
- In a tripartite (Latin) setting, FC is impossible because it needs a same-class pair. So only FF exists:
  - (a) = FF with free pair {row, col};
  - (b) = FF with free pair {row, sym} or {col, sym}.
- So "using both obstructions" means using the conjugation-invariant condition.
  Avoiding only (a) or only (b) would be a *stronger* theorem. In groups each alone is already forced
  (multidimensional Szemerédi).

## Finding 2: diagonal picture

Re-index the columns by α, so α is the diagonal of the d×d box S_α (the rows and cols that contain α).
- The off-diagonal cells of S_α are exactly the triangles with apex α.
- No (7,4) ⇔ for every α: S_α is antisymmetric, and for each index z the symbol sets of row z and
  col z (within S_α) are disjoint. So each symbol is "bipartite" on the index set.

## Finding 3: swap involution (uses both obstructions)

- swap_σ(r,c) = (row of σ in col c, col of σ in row r) is an involution.
- No (7,4) ⇒ for every filled cell x and every apex σ of x, swap_σ(x) is empty.
- Equivalently, the σ-twisted 0/1 matrix B_σ satisfies B_σ ∘ B_σᵀ = I.
- Consequence: 2·tri + |E| ≤ Σ_σ d_σ². In other words, filled cells carry at most half the weight
  of g(r,c) = |Sym(r) ∩ Sym(c)|.
- A random-like square of density μ has tri ≈ μ³n³, which contradicts this for μ > 1/2.
  So a counterexample above density 1/2 must be strongly non-random.

## Finding 4: degree threshold

- If every triangle through cell (r,c)=σ is closed, then deg r + deg c + deg σ ≤ |R| + |Sym| + 1
  (each apex gives a distinct row missing σ).
- So degree sum > 2|S|/3 forces a (7,4), and so do ≥ (2/3)(n²+n) cells (by Cauchy–Schwarz).

## Transition maps

- π_ασ = φ_σ⁻¹∘φ_α (row→row) satisfies π_σβ∘π_ασ ⊆ π_αβ.
- (b) ⇔ π_ασ∘π_ασ = ∅ for all α ≠ σ.
- In groups these maps are translations, and (a) and (b) become 4-point parallelograms in Z_n².
  Those need hypergraph removal, not graph removal.

## Dead ends

- 3-uniform removal encoding: classes R, C, R', C', where any 3 of (r,c,r',c') determine the triangle.
  This only forces a (9,5) (a loose 4-cycle plus a chord): the generic e+O(log e) loss.
- Pure local counting stalls at density 1/2 to 2/3. The Roth barrier (3AP-free group tables have every
  triangle closed) is a global obstruction.

## Most promising route: Roth-style density increment

1. **Counting lemma:** quasirandom partial Latin squares have about μ⁴n³ FF configurations.
   - CHECKED, mismatch: the paper is Cooper–Kráľ–Lamaison–Mohr, "Quasirandom Latin squares"
     (arXiv 2011.07572), not Kurečka. Its result: a Latin square is quasirandom iff every 2x3 pattern has
     density 1/720+o(1). That is about full squares and the relative order of symbols (dense statistics);
     it cannot see exact symbol coincidences (probability-1/n events), which is all FF configurations are.
   - Better-matched lead, not yet read: Eberhard–Manners–Mrazović, "Transversals in quasirandom latin
     squares" (arXiv 2209.02180). Transversals are exact-coincidence structures, so their
     quasirandomness condition may be the right kind.
   - Reframing: Evans embedding (a partial square of order n sits inside a full one of order 2n) turns
     BES(7,4) for Latin squares into "every dense cell subset A of a full Latin square L* contains an FF
     configuration". This is a relative problem, structure (group-like L*) vs randomness (random-like L*).
2. Closed world ⇒ zero FF configurations ⇒ not quasirandom.
3. **Increment:** non-quasirandom ⇒ a structured sub-square with density μ + c(μ).
   The candidate is a box S_α, which inherits closure; this step is unproven.
4. Iterate.

The open gap is steps 1 and 3 for general (non-group) partial Latin squares.

## Reductions to the special cases

- **Completion cannot help.** Choosing a random-like Evans completion L* does not work, because P is a
  dense piece of L*. Any hereditary quasirandomness notion strong enough to force FF configurations in
  dense subsets would already be violated by an FF-free P.
- **Row-transition maps.** Let θ_r : col → sym be row r of P, and ψ_{rr'} = θ_r⁻¹∘θ_{r'}.
  - They compose exactly where defined: ψ_{rr'}∘ψ_{r'r''} ⊆ ψ_{rr''}.
  - With I = N(r) ∩ N(r') (common columns of the two rows), FF count = Σ_{r≠r'} |{c ∈ I ∩ dom ψ_{rr'} : ψ_{rr'}(c) ∈ I}|.
  - Random-like prediction: about μ⁴n³. FF-free: ψ_{rr'}(I) ∩ I = ∅ for every pair of rows.
- **Group-likeness.** In a group, ψ_{rr'} depends only on r⁻¹r', so there are about n distinct maps
  instead of n². "Partially group-like" means many of these maps coincide on large domains, which is
  partial associativity.
- **Gowers–Long, "Partial associativity and rough approximate groups" (arXiv 1904.08732).** If a positive
  fraction of triples is associative, then a proportional part of the table approximately agrees with part of
  a *metric* group. Behrend/Roth-barrier examples are exactly sparse pieces of metric groups.
- **Program (all steps open):**
  - (i) a counting lemma: FF count is controlled by some norm of P;
  - (ii) an inverse theorem: large norm ⇒ many coinciding transition maps (partial associativity);
  - (iii) Gowers–Long ⇒ a piece of a metric group;
  - (iv) an NST-type result for dense parts of metric/approximate groups (Bohr sets).
- **Reduces now:** P that is o(n²)-close (after relabeling) to a dense subset of a finite group table.

## Spectral dichotomy (new; hand proof)

**Literature check.**
- EMM (arXiv 2209.02180, §2.3 and Def. 7.1) define quasirandomness through the Markov chain on X×Y:
  pick z at random, then move (x,y) → (x',y') where (x,y',z) and (x',y,z) are in L. **That move is exactly
  our swap_z.** A square is "quasirandom" when 𝒜 = (1/n)Σ_z swap_z has a spectral gap.
  - Random squares: tr 𝒜⁶ = 1+o(1) whp (via Kwan–Sah–Sawhney–Simkin), so ρ = o(1).
  - Steiner triple system squares always fail. EMM say nothing about group-likeness or BES.
- Gowers–Long (arXiv 1904.08732), Thm 1.9: a PARTIAL Latin square with ≥ εn⁵ octahedra has a subset of density
  ≥ ε^(b^(25b)) on which φ(x)ψ(y) ≈ ω(z) holds up to 1/b in some metric group (bi-invariant metric).
  - Octahedra are Brandt quadrangle configurations: groups have n⁵ of them, random squares about n⁴.
  - Example 1.1 (SO(3), with Green's proof) shows you cannot get an actual group.

**Theorem C.** Let P be a partial Latin square of order n with no configuration (a) and with ≥ δn³ triangles.
Let M = Σ_z S_z on R^{n×n}, where S_z is the 0/1 matrix of the involution swap_z (so M is symmetric and
non-negative). Then some non-Perron eigenvalue of M satisfies |λ| ≥ δ²n/8 − 1.

*Proof.*
1. Three identities:
   - Σ_{c∈P} g(c) = |P| + tri, where g(c) = |Sym(row) ∩ Sym(col)| is the row sum of M;
   - ⟨1_P, M1_P⟩ = |P| + #(a)-configurations, so it equals |P| when there is no (a);
   - ⟨1, M1⟩ = Σ_z d_z² ≤ n³.
2. Write 1_P = a·v + w and 1 = b·v + w' with v the Perron vector and w, w' ⊥ v. Let λ* be the largest
   |λ| over the other eigenvalues.
3. From the second identity, λ₁a² ≤ (1+λ*)|P|. From the third, λ₁b² ≤ n³ + λ*n².
4. Then |P| + tri = λ₁ab + ⟨w, Mw'⟩ ≤ √((1+λ*)|P|·2n³) + λ*·n·√|P|.
5. So tri ≤ √(2(1+λ*))·n^{5/2} + λ*n², which is < δn³ unless λ* ≥ δ²n/8 − 1. ∎

**Remarks.**
- The same proof for the two conjugate swap operators (row–symbol and col–symbol) uses configuration (b).
  So a closed world with δn³ triangles has a large non-trivial eigenvalue (≥ c·δ²n) for all three
  conjugate operators.
- Converse picture:
  - random partial squares have λ* = O(√n) and contain many FF configurations;
  - group tables have λ* = n with multiplicity about n;
  - a disjoint union of blocks has λ₂ = λ₁ (degenerate).
- A spectral gap for M_P (P's own swap operator) is therefore exactly the random-like case, and it forces FF.

**Next gaps.**
- (1) **Degenerate case:** a large λ₂ caused by a sparse cut should be handled by restricting to a piece,
  which inherits closure. The risk is that density drops each time.
- (2) **Non-degenerate case:** need one large eigenvalue ⇒ εn⁵ closed 4-walks of swaps (≈ octahedra), so that
  Gowers–Long applies.
  - One eigenvalue ≥ cn only gives tr M⁴ ≥ c⁴n⁴, the same scale as random. We need about n such eigenvalues,
    or a direct argument.
  - In abelian groups, swap_w∘swap_z is a translation, and closed 4-walks z1−z2+z3−z4 = 0 number about n⁵.
- (3) **The metric-group piece:** finding FF inside part of a metric-group table (an NST/Bohr-set version).

## Gap 2 attack (session 2026-12-22)

**Facts about swaps.**
- Closed 4-walks of swaps are exactly octahedra. The walk c0 →z1 →z2 →z3 →z4 → c0 uses 8 cells forming
  two full 2x2 boxes with the same symbol quadruple (transposed):
  - box A: rows {x0,x2} × cols {y1,y3};
  - box B: rows {x1,x3} × cols {y0,y2}.
  So tr M⁴ = Σ_q N(q)·N(qᵀ), where N(q) counts full boxes with symbol pattern q.
- The swap neighbourhood of a position c=(x,y) is the graph of a partial bijection Φ_c = π_y∘θ_x: Y→X
  (along row x to col y', read the symbol, find it in col y). So M² entries are overlaps |Γ_c ∩ Γ_c'|.
  Overlap(c,c') = #{s : ρ_{yy''}(s) = κ_{xx''}(s)}: agreement between a column-transition map and a
  row-transition map (both sym→sym). Groups: κ and ρ are translations, giving agreement n on n³ quadruples,
  hence n⁵.
- **Why Gowers–Long is not reachable directly:** one eigenvalue ≥ cn only gives tr M⁴ ≥ c⁴n⁴.
  Since Σλ² = tr M² ≤ n³, reaching n⁵ needs about εn eigenvalues of size about n.

**Theorem C' (strengthening of C; hand proof).**
If P has no configuration (a) and ≥ δn³ triangles, then λ_min(M_P) ≤ −(δ²/9)·n.
The large eigenvalue is NEGATIVE.

*Proof.* Suppose every eigenvalue is ≥ −ηn. Write a_i = ⟨1_P,v_i⟩ and b_i = ⟨1,v_i⟩.
1. From |P| = Σλ_i a_i², the positive part satisfies Σ₊λ_i a_i² ≤ (1+ηn)|P|.
2. From ⟨1,M1⟩ ≤ n³, Σ₊λ_i b_i² ≤ (1+η)n³.
3. Hence |P| + tri = Σλ_i a_i b_i ≤ √((1+ηn)|P|(1+η)n³) + ηn·√|P|·n ≤ 3√η·n³.
4. So η ≥ δ²/9. ∎

**Group check (Z_m; P = cells with symbol in C).**
- S_z sends the character (a,b) to e((a+b)z)·(−b,−a). So M_C has eigenvalue |C| on the characters with
  a+b = 0, and eigenvalues ±|Ĉ(t)| on pairs {(a,b), (−b,−a)} with a+b = t ≠ 0.
- Closed ⇔ C is 3AP-free, and Theorem C' ⇔ max_{t≠0} |Ĉ(t)| ≥ cn.
- **So Theorem C' is exactly the Latin-square analogue of Roth's Fourier step** (3AP-free ⇒ a large
  non-trivial Fourier coefficient). Negative eigenvectors play the role of characters.

**Reframed gap 2: follow Roth, not Gowers–Long.**
- Needed inverse step: a vector f with ⟨f, M_P f⟩ ≤ −cn‖f‖² ⇒ a sub-box R'×C'×S' on which the restriction
  of P (still closed) has higher triangle density. Then iterate, as in Roth's density increment.
- In groups, the eigenvectors are characters, whose level sets are APs/Bohr sets.
  In general Latin squares, eigenvectors have no a priori structure. **This is the precise remaining obstacle.**
- Explicit candidate test vector: f = 1_P − t·g, where g = M1_P restricted to the empty positions
  (the swap images Q). It is negative ⇔ Q is also nearly swap-independent, i.e. the swap graph is close to
  bipartite between P and Q. A max-cut/bipartite structure might supply the increment.

**Bipartite test vector: what it gives (not enough).**
- Each S_z acts on box_z as the transpose (in z's diagonal coordinates), with eigenvalues ±1.
  So ⟨f, S_z f⟩ = ‖sym part‖² − ‖antisym part‖², and Σ_z ‖f|box_z‖² ≤ n‖f‖².
- Hence ⟨f, Mf⟩ ≤ −cn‖f‖² forces f to be mostly ANTISYMMETRIC in box_z for a c-fraction (by weight) of
  the symbols z. The sign pattern U± = {f ≷ 0} is then a near-bipartition of the swap graph, with swaps
  mostly crossing. P itself is the extreme case: it is exactly antisymmetric in every S_α.
- In groups, U± come from a character of the SUM x+y. This works because each swap acts on sums as a
  reflection, s ↦ 2z − s: the swap dynamics PROJECTS onto the symbol group, and the sign pattern is the
  pull-back of a set of symbols, i.e. an increment on symbols (APs/Bohr sets).
- **For a general square, the swap dynamics projects onto symbols only when the square is group-like**
  (Brandt quadrangle condition; approximately, Gowers–Long). So the Roth route and the Gowers–Long route
  meet at the same obstacle: from one negative eigenvalue (≈ n⁴ octahedra) get approximate group structure
  (≈ n⁵ octahedra) or some other projection.

**Precise open step ("Latin Roth inverse conjecture").** If P (dense) has
λ_min(M_P) ≤ −cn, then either
- (i) some sub-box R'×C'×S' with |R'|,|C'|,|S'| ≥ c'n carries a higher (relative) triangle density of P, or
- (ii) P has ≥ c'n⁵ octahedra on a dense piece (then Gowers–Long applies).

This is not proved.

[PROOF] CORRECTION (2026-12-22): an earlier version said such a P would refute only the strategy. That is wrong.
- BES(7,4) gives |P| = o(n²) for closed P, and p1157_tri_le gives tri ≤ 9n|P|. So tri = o(n³).
- Hence for fixed δ the hypothesis "closed and tri ≥ δn³" is eventually empty: the conjecture FOLLOWS from
  BES(7,4).
- A dense closed counterexample would therefore refute BES(7,4) itself. The strategy can only fail by being
  unprovable, never by being false. Finite experiments can only show which intermediate structures a proof
  must handle.

## A: literature search (arXiv API, 2026-12-22)

Tags: [LIT] = read from an abstract, [PROOF] = checked by hand here, [INSTINCT] = impression only.

- [LIT] **Gishboliner–Solymosi, arXiv 2606.25931 (2026).** A linear 3-graph with
  ≥ (2(k−2)/(3(k−1)) + o(1))·n²/6 edges contains k edges on ≤ k+3 vertices, by a short counting argument.
  - It improves Santos–Tyomkyn, arXiv 2508.09841 (2025), who proved BES for density > 4/5.
  - [PROOF] The node's ε bound (s−2)/(9(s−1)) = (1/6)·2(s−2)/(3(s−1)) is EXACTLY this threshold, and the
    node's degree cap is its complement. So the planner's tree is built on this argument, and our node is
    the sub-threshold residual.
  - [PROOF] For k=4 in Latin form, my "⅔(n²+n) cells" bound matches their 4/9 threshold. On N = 3n
    vertices, a full Latin square has n² = (2/3)·N²/6 edges, so ⅔ of it is (4/9)·N²/6.
    So it is the same argument.
- [LIT] **Solymosi, arXiv 1309.0133 (2013):** (7,4) for finite groups, via the quasigroup formulation.
  NST 1902.07614 does all k for groups; Solymosi–Wong 1901.09871 does abelian groups.
- [LIT] **No inverse theorem found** of the form "non-quasirandom / few FF ⇒ group-like" for partial Latin squares.
  The nearest results:
  - Gowers–Long 1904.08732: octahedra ⇒ metric group;
  - Kochetkov 2208.14806: exactly associative ⇒ group;
  - Taranenko 2511.17082: multidimensional quadrangle condition (exact, extremal);
  - EMM 2209.02180: spectral quasirandomness (no inverse);
  - Linial–Luria 1512.04123: ε(L) = the largest empty box R×C×S. Random squares have ε(L) = O(n² log²n),
    group tables Ω(n^{33/14}); no converse stated. Their "empty box" is the natural sub-box-increment
    statistic for the inverse conjecture.
- [LIT] Recent BES progress is for other k or general bounds (2611.05261 (9,6) lower bound; 2610.03323;
  2311.12765 power saving). Nothing new on (7,4) in general.
- [INSTINCT] All known near-quadratic (7,4)-free constructions are Behrend/Ruzsa–Szemerédi type, i.e. pieces of
  (metric) groups. This is consistent with "closed ⇒ metric-group-like". I have not checked the Gishboliner–Shapira
  or Kong–Shangguan–Wang constructions for this.

## B: constructions of closed non-group-like squares

- [PROOF] **Closure is preserved by direct products.** In P1⊗P2 the cell ((x1,x2),(y1,y2)) has symbol (L1,L2).
  - Any (a), (b) or intercalate in the product projects, in each coordinate, either to a fully degenerate
    configuration (the same cell repeated) or to the same configuration type in that factor.
  - Rows (resp. symbols) differ in the product, so some coordinate is non-degenerate. Hence the factors
    closed ⇒ the product closed.
  - Triangle counts: tri(P1⊗P2) + |P1||P2| = (tri1+|P1|)(tri2+|P2|).
- [PROOF] **So tensor powers of a small closed non-group square give closed non-group-like squares**, but
  with δ = tri/n³ decaying polynomially (δ1^k at size n1^k). That is sparser than Behrend (n^{3−o(1)}),
  so they DO NOT test the dense inverse conjecture.
- **The conjecture is asymptotic (δ fixed), so sparse families cannot test it.** By the correction above,
  no example can refute it. Small-n searches only show what closed, triangle-rich squares look like.

### B: computer search (2026-12-22, code in notes/L-erdos-p1157/code/, outputs in code/out/)

Code:
- `anneal.c`: simulated annealing over partial Latin squares, maximising tri subject to closedness.
  - It tests the 6 ways a new cell can break closure.
  - Modes: unconstrained; inside Z_n; inside a given group table; warm start.
- `analyze.py`: re-checks closedness TWICE independently, the second time by brute force over all
  4-edge sets for ≤ 7 points. It also reports the swap spectrum, octahedra and a greedy sub-box increment.
- `embed.py`: an exact abelian-embedding test (universal abelian group, Smith/Hermite normal form) and
  backtracking into given permutation groups.
- `nogroup.py`: a certificate of NO group embedding at all (finite or infinite).
  - If P embeds, each row-transition map ρ_{xx'} is a restriction of a left multiplication, and so is any
    composite.
  - A composite that fixes one column and moves another is therefore impossible.
- Every square reported below passed both closedness checks.

Best tri found (heuristic lower bounds on the maximum):

| n | unconstrained | best inside a group of order n | best 9-crop of a larger group |
|---|---|---|---|
| 8 | 91 | 91 (Z2³); Z4×Z2 64, D4 64, Q8 60, Z8 54 | |
| 9 | **104** | 54 (Z3²), 43 (Z9) | ≤ 71 (Z2⁴), 70 (D6), 62 (Z2×Z6), 54 (Z12), 49 (D8), 44 (Z4²), 40 (Z16) |
| 12 | 144 | 166 (D6), 156 (Z2×Z6), 117 (Z12) | |
| 16 | 250 | 504 (Z2⁴), 475 (Z4²), 393 (D8), 279 (Z16) | |

At n ≥ 12 the unconstrained search is clearly weaker than the group-restricted ones.

- [PROOF] **The n=8 optimum (91) is a Z2³ square.** The exact abelian test gives the universal abelian group
  Z² ⊕ (Z/2)³ with no forced coincidences.
- [PROOF, hand-checked] **The n=9 square with 104 triangles (code/out/gen2_n9_s8.txt) embeds in NO group.**
  - Its universal abelian group is Z² (pure gauge): all 9 rows collapse.
  - nogroup.py certificate: ρ_{0→2} = {1↦8, 2↦5, 7↦3} and ρ_{8→7} = {3↦0, 4↦6, 8↦1}. Their composite fixes
    column 1 and sends column 7 to column 0. I checked this by hand against the rows.
  - It has 48 cells, tri/n³ = 0.143 and only 10 octahedron pairs. The greedy sub-box search (sides ≥ 5)
    found no increment.
  - It beats every order-9 group (54) and every 9-crop found in 7 groups of orders 12 and 16 (≤ 71). The crop
    search is random and weak, so the "≤ 71" is not a proven bound.
- [PROOF] The n=10 (97), n=12 (137) and n=16 (250) unconstrained optima also carry no-group certificates.
- [PROOF] **Products: P9^{⊗k} is closed (product lemma above) and embeds in no group.** A slice with the second
  coordinates fixed at a cell of the other factor is a copy of P9, and sub-squares of group-embeddable
  squares are group-embeddable. Since tri + |P| = 152^k at n = 9^k, its triangle density is about (152/729)^k = n^{-0.71}.
- [INSTINCT] Takeaway:
  - At small n, the triangle-richest closed squares are often NOT group pieces. So a density-increment proof
    cannot pass to "group structure" at each step; it must handle genuinely non-associative closed pieces.
  - This says nothing about the asymptotics. Group-based constructions (Z2^k, Behrend) take over at n ≥ 12 in
    our runs, though that may only reflect the weak unconstrained search.
  - Next experiment if wanted: SAT/ILP exact maxima at n ≤ 10, and a better unconstrained search at n = 16–24,
    warm-started from group optima, to see whether non-group moves ever improve on Z2^k.

### B2: warm-started unconstrained search at n = 16–24 (code/run_warm.sh)

Method: anneal inside a group table, then run an unconstrained anneal starting from that optimum
(T0 ∈ {0.7, 2.0}, 2 seeds, 6·10⁷ steps).

| n | group optimum (anneal) | best after unconstrained warm start | group-embeddable? |
|---|---|---|---|
| 16 | Z2⁴ 514, Z4² 477 | 514, 477 (no improvement) | yes (no certificate) |
| 20 | D10 472, Z2²×Z5 439 | 484 (from D10), **517** (from Z2²×Z5) | 517 and 484: NO (certificates) |
| 24 | D12 855, Z2×Z12 791, Z2³×Z3 718 | 855, 797, 733 | 855: yes; 797, 733: NO |

20×20 crops of Z2⁵, D16 and D12 (random, weak) gave ≤ 429.

- [PROOF] Every improvement over a group optimum is non-group-embeddable (certificates).
- [INSTINCT] However, the overall best at n = 16 (Z2⁴) and n = 24 (D12) are group pieces that local moves could
  not improve. At n = 20 the best found (517) is non-group, but the order-20 groups tried were few.
  So "the richest closed squares are non-group" holds at n = 9, 10, 20 in our data and fails at n = 8, 16, 24.
  **Revised impression:** groups rich in involutions are locally optimal hosts, and the non-group optima
  appear where no such group of that order exists.

- [PROOF] **Why involutions matter.** In a group, take a triangle xy = a, xy' = z, x'y = z.
  - Then y' = x⁻¹z and x' = zy⁻¹, so x'y' = z·a⁻¹·z.
  - The free triple (x',y',a) lies ON the group table iff x'y' = a, iff (z a⁻¹)² = e.
  - So for P inside the table of G, a triangle whose two symbols differ by an involution forbids ONE table
    cell (x',y'). Any other triangle forbids THREE: (x',y'), the a-cell of row x', and the a-cell of column y'.
  - In Z2^k every triangle is of the cheap type.
- [INSTINCT] The involution count does not explain the whole ranking:
  - n=16: Z4² (3 involutions) beat D8 (9);
  - n=24: Z2³×Z3 (7) was below Z2×Z12 (3).
  The group searches are heuristic too.
- [PROOF] Diagnostic holes.py: collect the free triples H of all triangles.
  - For the n=8 optimum, P ∪ H is exactly a full Latin square (the Z2³ table), with 4.1 triangles per hole.
  - For the n=9 optimum, H has 49 triples on all 33 empty cells, with 48 Latin conflicts and 2.1 triangles
    per hole. So the n=9 square is NOT explained by "intercalate-rich host".

### B3: exact SAT maxima and the structure of the non-group optima (2026-12-22)

Code:
- `sat_max.py`: exact maximum of tri over ALL closed partial Latin squares of order n (CaDiCaL plus an
  incremental totalizer).
  - It uses tri = Σ_{filled (x,y)} (|Sym(row x) ∩ Sym(col y)| − 1).
  - Closure is encoded through free-triple variables, using the (7,4) ⇒ triangle lemma above.
  - Symmetry breaking: a fixed triangle, then lex order on rows 2.. (via f) and on symbols 2...
- `sat_group.py`: exact maximum over closed P inside the table of a fixed group G, using ≤ k rows, cols and
  symbols. In a table there are only |G|³ triangles, so this is cheap.

Exact results [PROOF, machine: SAT/UNSAT, witnesses re-checked by the independent brute-force closure test]:

| n | max tri, all closed P | max tri, pieces of groups of order ≤ 8 |
|---|---|---|
| 3 | 2 | |
| 4 | 12 (a Z2² piece) | 12 (Z2², Z2³, Q8, D4); Z4, Z5, Z6, D3 only 7 |
| 5 | 13 | 13 (Z2³, D4, Q8, Z2×Z4); D3 12, Z6 11, Z7 9, Z5 8 |
| 6–8 | running: n=6 ≥ 26, n=7 ≥ 45, n=8 ≥ 91 (anneal); UNSAT proofs not finished after about 15 min | |

So at n = 4 and 5 the optimum IS attained by group pieces. The n=5 optimum SAT returned happens to
carry a no-group certificate, but other optima are group pieces.

**The n=9 non-group optimum is a prolongation of a Z3² piece** [PROOF, machine-checked and easy to re-check by hand]:
- Row 6, column 3 and symbol 7 have degree 8, every other line has degree 5, and (6,3,7) is a hole.
- For each cell (x,y) holding 7, L[x,3] = L[6,y]. So P is the prolongation of an 8×8 partial square Q along the
  transversal {cells of symbol 7}, with the corner left empty.
- Q (code/out/n9_unprolonged_Q.txt) has 32 cells and tri = 24. Its universal abelian group is Z² ⊕ (Z/3)² with no
  coincidences, so Q is a piece of the Z3² table.
- The prolongation adds 80 of the 104 triangles. Its automorphism orbits are large: a cell's orbit has size 8
  under autotopisms, and all 6 conjugations are realised.

**The other non-group squares are small edits of group pieces** (warm starts, n = 20, 24):
- 157/182, 173/177, 223/229 and 246/250 cells agree with the starting group table.
- That is 4–25 off-table cells, about ≤ 1.3n.

[PROOF] **O(n) off-group cells are asymptotically negligible.** Each cell lies in ≤ 3n triangles (≤ n per role),
so m extra cells change tri by ≤ 3nm. With m = O(n) that is O(n²), against the n³ scale.

[INSTINCT] **Revised impression.** The "non-group" optima at small n are a boundary effect: a group piece plus a
prolongation or a few local edits touching O(n) cells. This is consistent with "triangle-rich closed ⇒
o(n²)-close to a group piece", and gives no evidence against the inverse conjecture. The real question
remains whether a proof can force it.

[PROOF] **Z2^k reformulation.** In the Z2^k table, x'+y' = x+y, so the free triple of every triangle is the table
cell (x',y') itself.
- Hence P ⊆ table(Z2^k) is closed ⇔ P contains no full "square" {x,x+d}×{y,y+d} (d ≠ 0).
- tri(P) = the number of such squares with exactly 3 corners in P. There are n²(n−1)/4 squares.
- Ratios: n=4: 12/12 (every square has 3 corners); n=8: 91/112; n=16: ≥ 514/960.
- This is the F2^k "square-free but corner-rich" problem.

[PROOF, machine] **No low-degree pattern in the Z2^k optima** (code/anf.py: the F2 algebraic normal form of 1_P in group coordinates).
- n=8 (Z2³, tri 91, 42 cells): degree 3 with 20 monomials; one row and one symbol have degree 7, the rest 5.
- n=16 (Z2⁴, tri 514, 142 cells): degree 7 with 139 monomials; irregular degrees 6–11.
- So the optima are not quadratic or Bohr-type sets. They look like irregular local optima inside a group table.
[INSTINCT] At these sizes boundary terms of order n² are comparable to n³, so structure here does not predict the
asymptotic extremisers.

### Assessment (2026-12-22)

The experiments support the "group-like extremisers" picture, but they give NO route to a proof:
- the asymptotic form of the impression is implied by BES(7,4) (vacuous for dense P);
- a meaningful rigorous form would be a stability theorem at Behrend-type density, which is out of reach even for 3AP-free sets.

Byproducts worth keeping:
- the (7,4) ⇒ triangle lemma;
- the involution lemma: the free triple lies on the group table ⇔ (z a⁻¹)² = e;
- the Z2^k square-free reformulation;
- prolongation as a source of small non-group closed squares;
- exact values 2, 12, 13 at n = 3, 4, 5.

Stray fragment found at the end of the file (from an earlier session). It looks like part of the
"node ⇒ BES(7,4)" cleaning sketch:
  - Use the supersaturated group result (about n³ FF configurations; whether NST gives that is to be checked).
  - Each cell lies in O(n) FF configurations, so o(n²) edits destroy only o(n³) of them.

### Exact SAT maxima: partial results (2026-12-23, jobs still running)
- [PROOF, SAT] Unconstrained closed partial Latin squares on a 5×5×5 grid: **max tri = 13** (tri ≥ 14 is UNSAT, 25 s).
  n=6: found 26 (UNSAT for 27 pending); n=7: found 45 (pending); n=8: running.
- [PROOF, SAT] Group pieces (5 rows × 5 cols × 5 symbols inside a group table), exact max tri:
  Z5 8, Z7 9, Z6 11, Z8 11, D3 12, and **13 for each of D4, Q8, Z2³, Z2×Z4**. Larger groups are still running.
- [INSTINCT] So at n=5 the unconstrained optimum (13) is already reached inside 2-groups of order 8.
  This is consistent with "triangle-rich closed ⇒ group-piece-like". It is tiny-n evidence only, so I am not pursuing it further
  (user instruction: don't over-invest in numerics).

## Inverse step / higher s: session 2026-12-23 (after the converse was server-compiled)

### Re-derivations (no new information)
Deriving "closure inside S_z ⇒ each symbol t has its row-index and col-index sets disjoint" and the bound
4·tri ≤ Σ_x r(x)(r(x)−1) + Σ_y c(y)(c(y)−1) just reproduces Findings 2 and 3. Pure counting is again
stuck at a constant factor (tri ≤ n|P|/2).

### [PROOF] Witness structure at s = 5 under the node's own closure hypothesis
Setting: node at s=5. J ⊆ F is a triangle, U(J) its 6 points. W is the closed hull the node supplies:
U(J) ⊆ W, |W| ≤ 7, e(W) ≤ 4, and every edge meeting W in ≥ 2 points lies in W.
A witness W' contains J, has |W'| ≤ 8 and 2|W'| + 5 ≤ 3e(W') + 6. So (|W'|, e) is (6,≥4), (7,≥5) or (8,≥5).
- |W'| = 7: every extra edge has ≥ 2 points in U(J), so it lies in W. Then e(W) ≥ 5, a contradiction.
- |W'| = 8 = U(J) ∪ {a,b}: at most one extra edge f2 ⊇ {a,b} (linearity). Every other extra edge lies in W, so
  there is exactly one, f1 ∈ E[W].
  - If f1 has a point outside U(J), then that point is in W, so f2 meets W in 2 points and f2 ⊆ W.
    Then e(W) ≥ 5, a contradiction.
  - Otherwise f1 ⊆ U(J), and W' contains a (6,4) through J.
- **So, given closure, a witness containing a triangle J ⊆ F exists iff some F-triangle spans a 4th edge
  inside its own 6 points** (a Pasch configuration; in the rainbow/Latin setting, an intercalate).
  The other witnesses must use triangles with an edge in E \ F.
- In particular the subcase E = F of node(s=5) reads: "dense + robust + ηn³ triangles + every triangle has a
  closed hull with ≤ 4 edges on ≤ 7 points ⇒ a Pasch through a triangle".
  - This is NOT implied by BES(7,4) in any obvious way, because closure at s=5 permits (7,4)s.
    So the node for s ≥ 5 is at least not obviously implied by BES(7,4) alone.
- [INSTINCT] A refutation at s=5 still needs dense triangle-rich "almost closed" structures.
  - Group test: P = {(x,y) ∈ X×Y : x+y ∈ A} in Z_m. The triangle (x,y,d) has diagonal pairs covered iff
    y−d ∈ Y, x−d ∈ X, or x+y+2d ∈ A, and closure at s=5 allows at most one of the three.
  - So for dense X, Y, A, multidimensional Szemerédi gives triangles with all three covered.
  - So group-like constructions fail at s=5 as well. No refutation route seen.

### Status of the Latin Roth inverse conjecture
- Not proved, and no new partial result tonight.
- The obstacle is unchanged: from one negative eigenvector of the swap operator (Theorem C'), extract a
  sub-box increment or εn⁵ octahedra.
- Proving either would essentially prove BES(7,4) (see the CORRECTION above), so the obstacle is as hard as the open problem.

### [LIT] Literature re-check (arXiv API, 2026-12-23)
- No paper claims general (7,4). The latest are:
  - 2612.08712 (unrelated);
  - 2610.03323 (quadratic BES, 8 and 9 edges);
  - 2609.38115 (asymptotics at integer exponents);
  - 2606.25931 (the Gishboliner–Solymosi counting threshold, already noted).
- Shapira–Tyomkyn 2301.07758 reduce BES to a variant of a graph conjecture, but only "up to an absolute
  additive constant" (e edges on e+O(1) vertices). That does not give (7,4).
- **So BES(7,4) is still open, and the node's s=4 case with it.**

### [PROOF-sketch] node(s) vs the BES family
- If H is free of every (k+3,k) with 4 ≤ k ≤ s, then the node's closure at s follows from the greedy hull:
  adding an edge that meets W in ≥ 2 points keeps |W| ≤ e(W)+3, so it stops before e(W) = s.
- Any witness (|W| ≤ s+3, 3e ≥ 2|W|+s−6, |W| ≥ 6) contains an (e'+3,e') with 4 ≤ e' ≤ s:
  - if e ≤ s, then |W| ≤ e+3 directly;
  - else take any s of its edges.
- So the closure and witness layers of node(s) concern only the family "(k+3,k), 4 ≤ k ≤ s", which gets weaker as s grows.
- The other hypotheses (degree cap etc.) were checked only for s=4. s=4 remains the binding case.
