# p1085_balanced_above_five_sixth_from_reiman (K22-free node): notes, started 2026-12-23
Earlier triage is in node-status.md ("Balanced node attempt"). There, the padding argument shows
node ⟺ K: K22-free unit-distance relations R ⊆ B × C in R^3 have |R| <= c m^(4/3) loglog m.
The known range is [n^(4/3) (EHP), about n^(7/5) (partitioning + KST)].

## [LIT, important context for the whole task] The planar disproof does not transfer to R^3
- In May 2026 an OpenAI model disproved Erdős's PLANAR unit-distance conjecture: there are n^(1+δ)
  unit distances.
  - Human digest: arXiv 2605.20695.
  - Explicit bound n^1.014: Sawin, arXiv 2605.20579.
  - Further improvements: Emmerich 2606.03419 (n^1.0152, n^1.031). The higher MathOverflow values
    are unverified.
- Method: CM fields K = L(i) in a Golod–Shafarevich tower (bounded root discriminant). Unit-modulus
  ratios α/ᾱ act as translations on the Minkowski lattice, and one coordinate is projected to the
  plane.
- R^3: 2605.20695 contains Sawin's remark. A number-field version with a positive definite ternary
  form over O_F would need L(1, χ) > (N Δ_Q)^(1/3) sqrt(Δ_F), inert primes add penalties, and so the
  method "does not obviously transfer" ("like distinct distances, except worse").
- So the task's target n^(4/3) loglog n is NOT known to be false. Wikipedia (checked 2026-12-23)
  still lists 3-D as open with Ω(n^(4/3) loglog n) and O(n^(295/197+eps)).

## !! CORRECTION (2026-12-23, after re-reading the node statement)
- In the node, R is an ARBITRARY K22-free subset of the unit pairs in B × (P \ B). It is not the
  full unit-distance graph.
- So the crossing-lemma proof of K1 below has a gap. An arc between consecutive points of N_R(a)
  on γ_a may pass through a point c ∈ C ∩ γ_a with (a, c) ∉ R. The crossing lemma fails for
  drawings whose edges pass through vertices.
- FIX: replace the crossing lemma by the cutting argument. It uses only KST inside cells, which is
  valid for every K22-free bipartite graph. See K1' below. The crossing-lemma version is kept only
  for the case where R is the full unit graph.

## [PROOF-sketch, standard cutting technicalities] Lemma K1': one side on a bounded-degree surface
Claim. Let Z ⊂ R^3 be an algebraic surface of degree <= d, C ⊂ Z, and R ⊆ B × C a K22-free set of
unit pairs. Then
  |R| <= C_d (|B|^(2/3) |C|^(2/3) + |B| + |C|).
Proof.
1. Reduce to Z irreducible: there are <= d components, then use Hölder.
2. The one a with S(a) = Z, if any, contributes <= |C|.
3. For every other a, γ_a := S(a) ∩ Z is a curve of degree <= 2d.
4. Split γ_a into irreducible components. A component that is a circle lies on <= 2 unit spheres
   (its poles). A non-circle component lies on <= 1 unit sphere, since two unit spheres meet in a
   circle. So every component curve has multiplicity <= 2.
5. Project generically to a plane. The projection is injective on C, keeps distinct components
   distinct, and gives plane algebraic curves of degree <= 2d. Two of them meet in <= 4d^2 points
   (Bezout).
6. Take a (1/r)-cutting of the component curves: O_d(r^2) cells, each crossed by <= |B|·2d/r
   curves. Inside a cell, the incidence graph between its points and the a's whose curves cross it
   is a subgraph of R, hence K22-free. KST gives
     I_cell <= m_cell (n/r)^(1/2) + n/r.
   Points on the cell boundaries are handled in the usual way.
7. Summing gives I <~ m (n/r)^(1/2) + n r + (boundary terms). Take r = m^(2/3)/n^(1/3).
Consequence: if the C-side (or the B-side) lies on boundedly many bounded-degree surfaces, the
node's bound holds with no loglog.
Limit: polynomial partitioning handles the zero set this way for constant D, but the cells still
need 3α + β > 3 for the induction to close. With α = β = 2/3 this fails (8/3 < 3), so it stays at 7/5.

## [PROOF mod the crossing lemma; VALID ONLY when R is the full unit graph] Lemma K1: one side on a sphere or plane
Claim. Let R ⊆ B × C be a K22-free set of unit pairs in R^3, with C contained in a sphere or plane Σ
(or, symmetrically, B contained in one). Then
  |R| <= 8 |B|^(2/3) |C|^(2/3) + 9|C| + |B|.
Proof.
1. For a ∈ B, N(a) ⊆ S(a) ∩ Σ, which is a circle γ_a, a point, or empty. The one exception is
   Σ = S(a); at most one a can have this, and it contributes <= |C|. Point cases contribute <= |B|.
2. A circle γ is S(a) ∩ Σ for at most 2 points a: the centres of the unit spheres through γ, i.e.
   its two poles; in the plane case, the mirror pair. Split B = B1 ∪ B2 so that within each B_i
   distinct a give distinct circles.
3. Fix i. Build the graph G on C whose edges join consecutive points of N(a) along γ_a, a ∈ B_i.
   - It has e >= I_i - |B_i| edges, where I_i = |R ∩ (B_i × C)|.
   - G is simple: if p, q were joined via a and a', then p, q ∈ N(a) ∩ N(a'), which is a K22.
   - Project stereographically from a point of Σ that lies off all the circles. The circles become
     circles or lines, and two of them meet in <= 2 points. So cr(G) <= 2 C(|B_i|, 2) <= |B_i|^2.
4. Crossing lemma (e >= 4v ⇒ cr >= e^3/(64 v^2)) gives
   I_i - |B_i| <= max(4|C|, 4 |C|^(2/3) |B_i|^(2/3)).
5. Add up over i = 1, 2 and the exceptional cases.
So if either side lies on one sphere or plane, the node's bound holds with c = 9 and no loglog.
Corollary: if B lies on M spheres or planes, Hölder gives |R| <= 8 M^(1/3) |B|^(2/3) |C|^(2/3) + 9M|C| + |B|,
which is fine for M <= polyloglog.
Remark: the general zero-set case of polynomial partitioning (irreducible surfaces of degree D)
needs the crossing lemma on algebraic surfaces, with genus terms. Not done. The cells, not the zero
set, are the real bottleneck (they give the 7/5).

## [PROOF] Construction K2: K22-free relations from Sidon subsets of lattice spheres (parity trick)
- Take m odd and S_m = Z^3 ∩ sqrt(m) S^2. Every d ∈ S_m has d1 + d2 + d3 ≡ m ≡ 1 (mod 2), so unit
  steps flip the parity of x1 + x2 + x3.
- Pick H ⊆ S_m with H ∩ (-H) = ∅. Let B = even points, C = odd points of a box, and
  R = {(x, x + h) : x even, h ∈ H} (scaled by 1/sqrt(m)).
- 4-cycles in R correspond exactly to h1 + h3 = h2 + h4 with h2 ∉ {h1, h3}, i.e. to proper
  additive quadruples in H. Sums of two elements of H are never 0.
- So R is K22-free iff H is a Sidon set on the sphere, and then |R| ≈ |B| |H|.
- Sizes:
  - Random-then-delete with X(m) << m^(5/6+eps) (note 7330) gives |H| >~ N^(7/9). That is
    n^(34/27) < n^(4/3), weaker than EHP.
  - The heuristic X(m) ≈ N^(1+o(1)) would give |H| ≈ N/polylog, i.e. about n^(4/3)·(loglog)/polylog.
  - A Sidon H with |H| >= δN would give K22-free n^(4/3) loglog n, matching the node's bound up to
    the constant. So the loglog in the node is plausibly sharp, and the node is consistent with the
    lattice picture.
- Neither route can REFUTE the node: |R| <= n N <= n^(4/3) (C loglog n) under GRH-size L(1, χ).

## Attempts at the cells (user: "go for it", 2026-12-23)
[PROOF] (C1) 7/5 is a fixed point of partitioning.
- Easy bound: partition C with degree D (D^3 cells, m/D^3 points each, every unit sphere crosses
  <= D^2 cells). KST in cells, I_i <= m_i n_i^(1/2) + n_i, gives
    I <~ m n^(1/2) D^(-1/2) + n D^2.
  With D = m^(2/5) n^(-1/5): I <~ m^(4/5) n^(3/5) (+ zero set), balanced n^(7/5).
- Feeding I <= A m^(4/5) n^(3/5) back into the cells gives the factor D^(3 - 12/5 - 3/5) = D^0.
  The exponent is borderline, exactly like m^(3/4) n^(3/4) for K33-free.
- So partitioning plus induction plus any zero-set lemma (K1') can at best shave n^(-eps) off 7/5,
  Zahl-style, never reach 4/3. Reaching 4/3 needs a cell bound beating KST by a POWER. In the cell
  extremal case that means: m points, n unit spheres, K22-free, I ~ m n^(1/2), i.e. a
  projective-plane-like configuration, which is the conjecture itself.
[PROOF, structural] (C2) Inversion at a point.
- For c ∈ C, the spheres S(a), a ∈ N_R(c), all pass through c, and the sets N_R(a) \ {c} are pairwise
  disjoint (K22-free).
- Inversion at c maps them to planes {y : (y - c)·(a - c) = 1/2}, tangent to the sphere of radius 1/2
  around c. So T(c) = N_R^(2)(c) is a point set, each point on exactly one of d_c tangent planes,
  inside B(c, 2).
- Σ_c |T(c)| = Σ_a d_a(d_a - 1) <= m^2 recovers KST. I found no further geometric constraint between
  T(c1) and T(c2). [FAILED to gain]
[FAILED] (C3) Better KST in cells via covered-pair geometry.
- A covered pair (c, c') needs |c - c'| <= 2 and a on the circle S(c) ∩ S(c').
- All pairs can be short (a configuration inside small balls). In the small-ball limit the lifting
  |c - a|^2 = 1 ⇔ point/hyperplane incidence in R^4 with points on the paraboloid makes the local
  model look like general K22-free point–plane incidences in R^3.
- Even there the sharp real bound is open: Milojević–Sudakov–Tomon (2401.06670) say matching lower
  bounds are known only for d = 2.
[HEURISTIC, not a proof] (C4) A 3-D analogue of the planar number-field disproof, with quaternions.
- Construction: a definite quaternion algebra D over a totally real L of degree f, root
  discriminant δ (Golod–Shafarevich tower). Unit vectors come from u = q i q̄/N(q), N(q) = p^k.
  Points come from p^(-k) O_L^3 ⊂ (R^3)^f in a box of radius R.
- Count: left ideals of norm P^k number about p^k per split P (Hecke tree), against 2-D's k + 1.
  So |U| ≈ p^(kf)/h_D and |Λ| ≈ (R^3 p^(3k))^f/δ^(1.5f).
- Exponent ≈ 1 + (k log p - log h_D/f)/(3k log p + 3 log R - 1.5 log δ). The k-terms give exactly
  4/3 in the limit (the same as Z^3). The surplus over 4/3 needs, roughly,
    3 log R < 3 log(2π^2) - 3 log δ - (mass-formula constants),
  i.e. δ < about 2π^2 ≈ 20, with R >= 1.
- Under GRH (a theorem in this cluster), Odlyzko–Serre gives δ >= 8π e^(γ + π/2) ≈ 215 for totally
  real fields of large degree. So this family cannot beat 4/3, consistent with Sawin's "worse"
  remark in 2605.20695.
- My constants are rough (units, mass formula, R), so this is an [INSTINCT]-level explanation only.
  Not for posting.

## Round 2 (user: "keep working on it")
[PROOF] (K3) The exponent 4/3 is SHARP for K22-free relations. Szemerédi–Trotter grid, pushed onto a
sphere.
- Take a planar point–line configuration with m points, n lines and Θ((mn)^(2/3)) incidences
  (for example a grid). Any two lines share <= 1 point, so it is K22-free.
- Stereographically project it onto a sphere Σ of radius 1/2, from a pole N that is not one of the
  points. The lines become circles γ on Σ through N.
- Every circle of radius ρ <= 1/2 <= 1 on Σ equals S(a) ∩ Σ for exactly 2 points a on its axis.
  Pick one a_γ per circle and set B = {a_γ}, C = image points ⊂ Σ.
- Then S(a_γ) ∩ Σ = γ. So the FULL unit graph between B and C is exactly the incidence graph, which is
  K22-free, with Θ((|B||C|)^(2/3)) edges.
- So the node's exponent 4/3 cannot be lowered, and only the loglog is slack. This beats the Sidon
  construction (n^(34/27)) and needs no number theory.
- [INSTINCT] This is surely folklore (compare Erdős–Hickerson–Pach on spheres). Not new, but it
  pins down the node.
[PROOF mod standard cutting facts] (C5) A clean 7/5 for K22-free, via cuttings.
- Use a (1/r)-cutting of the n unit spheres: vertical decomposition, O(r^3) cells, each crossed by
  <= n/r spheres. Choose "vertical" generically so that no point of C off the sample spheres lies on
  a vertical wall.
- Interior points: KST gives I <= m (n/r)^(1/2) + n r^2.
- Points on the r sample spheres: K1' on each, Σ_j 8 n^(2/3) m_j^(2/3) <= 8 n^(2/3) m^(2/3) r^(1/3).
- With r = n^(1/5) (balanced case): I <~ n^(7/5) with NO eps.
- Compare: Fox–Pach–Sheffer–Suk–Zahl (K_{2,t}, points in R^3) give m^(3/5) n^(4/5 + eps); the
  partition proof needs the zero set handled. Correction: my C1 "7/5" for partitioning silently
  needed this; partitioning plus K1' alone gives only n^(10/7), because K1' costs D^(2/3) on a
  degree-D zero set.
[PROOF] (R1) Degree reduction: only the band of R-degrees [n^(1/3), n^(4/9)] matters.
Balanced case, |B| = |C| = n, target n^(4/3) L with L = loglog n.
- Degrees >= Δ0 := n^(2/3): Σ_{d_a >= Δ0} d_a <= n^2/(Δ0 - 1) <~ n^(4/3), by KST counting
  (Σ d_a(d_a - 1) <= m^2).
- Degrees in [Δ, 2Δ]: the spheres with >= Δ R-points satisfy N_Δ Δ <= I(m, N_Δ) <~ m^(4/5) N_Δ^(3/5)
  by C5 (applied to the sub-relation). So N_Δ <~ m^2/Δ^(5/2), and that class contributes
  <~ m^2/Δ^(3/2). This sums geometrically for Δ >= n^(4/9).
- Degrees <= n^(1/3) L: trivially <= n^(4/3) L.
- So the node can only fail through B-vertices (and, symmetrically, C-vertices) of R-degree in
  [n^(1/3) L, n^(4/9)]: the "near-regular hard band". Dyadic summation over that band loses up to a
  log n factor, which the loglog target cannot afford. A band argument must therefore give decay
  in Δ.
[observation] (R2) In the hard band KST is far from tight.
- Covered pairs number Σ C(d_a, 2) ≈ n^(5/3 + 2θ) for degree n^(1/3 + θ), out of n^2 pairs.
- The node is exactly the statement that covered pairs number <~ n^(5/3) L^2.
- In the lattice: T(c) ⊂ c + (S_m - S_m) has size about N^2 ≈ n^(2/3).
- The ST-sphere example K3 also has Σ d_a^2 ≈ n^(5/3).
- So the core is: the 2-step graph G2 = ⊔_a K(N_R(a)) (edge-disjoint cliques on unit spheres) has
  <~ n^(5/3) L^2 edges.
[FAILED] (R3) Slicing by parallel planes or level sets.
- Planar K22-free point–circle bounds hold per slice, but each sphere's R-points generically lie on
  distinct slices. The 1-rich "+n_s" terms then sum to I, a circular bound.
- Nothing forces many points of N_R(a) onto one slice.
[FAILED] (R4) Disproof via several spheres or planes.
- C on M concentric spheres: one would need ST-extremal circle families on all of them at once,
  with common axes.
  - A common pole point is impossible for M >= 3: no point is at distance 1 from three collinear
    points.
  - Lattice-type families are the EHP configuration, which has K22s.
- C on M parallel planes with planar B: each c has only planar-unit-distance degree n^(o(1)).
- No construction beyond n^(4/3) found. Consistent with the node.

## Round 3 (user: "try to go further, don't post")
[PROOF, graph part] (H1) Hexagon reformulation of the hard band.
- Setting: R is K22-free bipartite with both sides of size about n, all degrees in [D, 2D], and
  D^3 >> n (the band D = n^(1/3 + θ)).
- Lower bound on hexagons:
  - Sidorenko for even cycles gives hom(C6) >= (2|R|)^6/(2n)^6 >~ D^6.
  - In a C4-free bipartite graph, a closed 6-walk is either a 6-cycle or has tree support with
    <= 3 edges. The tree ones number <~ Σ_v d_v^3 + Σ_{uv ∈ R} d_u d_v <~ n D^3 << D^6.
  - So #(unit hexagons a1 c2 a2 c3 a3 c1) >~ D^6.
- Each hexagon is determined by its pivots (a1, a2, a3), since common R-neighbours are unique. So
  hexagons = rainbow triangles of G2(B) = ⊔_c K(N_R(c)), an edge-disjoint union of cospherical
  cliques.
- Consequence: in the band, #rainbow triangles <~ n^2 L^6 ⇒ D <~ n^(1/3) L ⇒ the node holds.
  - Lattice check: about n N^3 ≈ n^2.
  - K3 check: ST configurations give about n^2 too.
- [assessment] This is a higher moment than R2's covered-pair count, so probably not easier. Kept as
  an alternative formulation (compare the planner's own node p1085_link_and_hexagon_core, which uses
  H6).
[PROOF, given a conjectural input] (N1) The node has number-theoretic content.
- Construction: lattice B = even and C = odd points of a box of side about 1 in m^(-1/2) Z^3 (m odd),
  so n ≈ m^(3/2). Keep each unit pair with probability p, then delete one edge from each K22.
- K22 count: about n·X(m), where X(m) = nontrivial h1 + h4 = h2 + h3 in S_m.
- If X(m) <= N (log N)^A, take p^3 ≈ 1/(2 (log N)^A). This gives a K22-free R with
  |R| >~ n N/(log N)^(A/3).
- So the node implies, for such m, r_3(m) <~ sqrt(m) · loglog m · (log m)^(A/3).
  - That beats the unconditional r_3(m) << sqrt(m) log m iff A < 3. The heuristic value is A = 2
    (via #Sq, P7).
  - So the node, combined with a strong additive-quadruple bound on lattice spheres, would give a
    class-number bound L(1, χ_{-4m}) << (log m)^(2/3) loglog m.
- No contradiction, since GRH (Littlewood: L(1, χ) << loglog) is a theorem here. But it shows no
  purely combinatorial argument that is blind to arithmetic can be "too strong".
  - Caveat: the proven X bound (N^(5/3)) is far from A < 3, so this is only a consistency/meta
    remark.
- It also confirms that K22-freeness does NOT force 2-D structure (heuristically, near-n^(4/3)
  K22-free lattice configurations exist).
[FAILED / not pursued] (P1) The local model: K22-free point–plane incidences in R^3.
- At scale ε, unit spheres look like planes, so the node is at least as hard locally as K22-free
  point–(near-)plane incidences, whose sharp exponent in R^3 seems open (MST 2401.06670: matching
  lower bounds only for d = 2).
- A quick lattice-plane construction (normals |u| ~ N^(1/2 + δ), I ≈ n^(3/2 - δ/3)) FAILS K22-freeness.
  Lines with short primitive directions (length about H^(1/2)) lie in about N^(3/4 - 5δ/2) chosen planes.
- Unit spheres are not planes in any case, so even a point–plane answer would not transfer exactly.
[FAILED] (H2) Per-petal and inversion counting inside H1.
- For fixed c1, invert at c1: the D petals become planes tangent to Σ_(1/2)(c1).
- Each other sphere S(a2) R-meets each petal in <= 1 point. Hexagons through c1 = Σ_{a2} C(k_{a2}, 2),
  with Σ k = D^3 over <= n spheres.
- Cauchy–Schwarz already gives the forced value n^(1 + 6θ). No geometric constraint found on k_{a2}
  beyond k <= D.

[LIT] Zahl, arXiv 2002.11677 (Lie line–sphere correspondence; MPCPS 2022).
- Repeated distances in F^3 (-1 a non-square, n <= p^2) are O(n^(3/2)). Remark 1.10: this cannot be
  improved without restrictions on n.
- Point–sphere incidences are O(n^(3/2)) under η-non-degeneracy, over any such field.
- So field-independent algebraic methods stop at 3/2 for unit distances. A proof of the node must use
  real (topological or ordering) input, as cuttings and partitioning do. Unverified: whether the F_p
  extremal examples are K22-free.
[observation] (S1) Scale. Cutting the unit-scale configuration into ε-cubes loses.
- An active cube pair (Q, Q') at distance about 1 is locally point–(near-)plane: ε^(-5) pairs with
  n ε^3 points each.
- Even assuming a conjectural K22-free point–plane bound (mn)^(2/3) in each pair, the total is
  n^(4/3) ε^(-1).
- So the 4/3 must come from unit-scale curvature, as in the lattice example, where the points span a
  box of side about 1. Local or planar approximations cannot give the node.

## Round 4 (user: "attack again, keep the library in mind")
[library check 2026-12-23] The ext/ogp library (about 35 repos: OurGoldbachProofs, ProofMesh,
Our-Proof-Nero) has no incidence geometry.
- Closest: Erdős 1084, contact numbers (packings, so bounded degree; PDF not renderable here) and
  Erdős 953 (integer-distance avoidance in the plane).
- The proved ERH/Vojta stack (anon-manuscript 383/384) only touches the arithmetic side (N1).

[PROOF] (CY1) Dense Cayley model via hexagons. Neither K22-freeness nor Szemerédi–Trotter is needed.
Setting:
- R ⊆ B × C, all unit vectors c - b lie in a fixed finite D ⊂ S^2, |D| = N.
- Every b ∈ B has R-degree >= δN; n_B = |B|, n_C = |C|.
Claim:
  (δN)^6 n_B^3/n_C^3 <= hom_B(C6) <= n_B E_3(D),
where E_3(D) = #{h1 + h3 + h5 = h2 + h4 + h6} and hom_B counts closed 6-walks starting in B.
Proof.
- Lower bound: Sidorenko for C6 in bipartite graphs gives hom_B(C6) >= |R|^6/(n_B n_C)^3.
- Upper bound: a closed walk b → b + h1 → b + h1 - h2 → ... is determined by (b, h1, ..., h6), with
  h1 - h2 + h3 - h4 + h5 - h6 = 0.
Consequence: if E_3(D) <= K N^3 and n_B ≈ n_C ≈ n, then N^3 <= K n/δ^6, so
  |R| <= n N <= (K/δ^6)^(1/3) n^(4/3).
- This applies to the whole Erdős #1085 problem in this model, not only the K22-free node.
- Lattice case D = m^(-1/2) S_m: heuristically E_3(S_m) ≈ C N^3 (1 + (N/sqrt m)^3) (trivial terms
  plus a singular-series main term N^6/m^(3/2)). That gives |R| <~ n^(4/3) (N/sqrt m)/δ^2, exactly
  the EHP order n^(4/3) loglog n under GRH (Littlewood). So CY1 reproduces the right answer, loglog
  included.
- [LIT] Unconditional: Benatar–Maffucci (arXiv 1708.07015, Thm 1.7, via FPSSZ incidences) give
  E_3(S_m) = |C^(3)_m(6)| << N^(11/3 + o(1)).
  - Plugging in: N^(7/3) <~ n/δ^6, so |R| <~ n^(10/7 + o(1)). That is weaker than C5's 7/5, so
    unconditionally no gain.
  - Note 7330's N^(5/3) for X(m) does not transfer to E_3 directly: E_3 <= N E_2 + m^eps N^4 only.
- So the node (and #1085) in the dense lattice model ⇐ the sharp 6-correlation bound
  E_3(S_m) <= C N^3 (1 + (N/sqrt m)^3). Heuristically true; best known N^(11/3).
  - This is the natural sixth-moment analogue of the SSW Cayley reduction (note 7316, which needed
    E_2).
[observation] (CY2) Hexagons in the general model are a 3-path multiplicity:
  hom_B(C6) = Σ_{x ∈ B, c'' ∈ C} e(N(x), N(c''))^2,
where e(N(x), N(c'')) = #(3-paths x - c - a - c''). With K22-free R this is a matching between D
points on S(x) and D points on S(c'').
- Total Σ e = n D^3, and the node in the band needs Σ e^2 <~ n^2 L^6, i.e. e = O(polyloglog) on
  average.
- In the lattice, e ≈ r_{S-S+S}(c'' - x) ≈ (N/sqrt m)^3.
- [FAILED to bound] Geometrically, the 3-chains x - c - a - c'' form a 3-dimensional family, and
  nothing prevents B and C from concentrating on it. A bound would be a "non-concentration of
  unit 3-chains" theorem: the general-model replacement for the 6-correlation bound.

## Round 5: attacking E_3(S_m) << N^(7/2 - eps) (user: "try it out")
Target: E_3 = #{h1 + h2 + h3 = h4 + h5 + h6, h_i ∈ S_m} << N^(7/2 - eps). Via CY1 this would beat 7/5
in the dense lattice model.
Heuristic: E_3 ≈ C N^3 (1 + (N/sqrt m)^3).
- Major arcs: f(a/q) ≈ N/q after Kloosterman cancellation, and the singular series Σ q^3 q^(-6)
  converges.
- Equivalently, E_3 counts points of a 9-dimensional variety in A^18 of height sqrt m:
  m^(9 - 6 - 3/2) = N^3.
[PROOF] (E1) The degenerate parts are fine.
- E_3 = Σ_{u, u'} r_{S+S}(u) r_{S+S}(u') r_{S-S}(u - u'), and r_{S±S}(w) << m^eps for w != 0.
- The terms with u = u', u = 0 or u' = 0 total <= 3 N E_2 + ... << N^(3 + eps), using
  E_2 << N^(2 + eps) (note 7330: X(m) << N^(5/3)).
- So E_3 = O(N^(3 + eps)) + m^eps · G, where G = generic count.
[PROOF] (E2) Reformulation as incidences. Let P = S + S (|P| <= N^2).
- r_3(y) <= m^eps |P ∩ (y + S)|, i.e. incidences of P with lattice-centred spheres of radius
  sqrt m. The incidence graph is K_{2,t}-free with t = m^eps (lattice points on a circle).
- So E_3 <~ Σ_y I(y)^2 + N^3. With Y_R = {y : I(y) >= R}:
  - Points-in-cells cutting with KST (C5 type, K_{2,t}): R|Y_R| <~ N^(8/5) |Y_R|^(3/5), so
    |Y_R| <~ N^4/R^(5/2).
  - Split at R0 = N^(2/3): E_3 <~ R0 N^3 + N^4 R0^(-1/2) = N^(11/3).
  - This REPRODUCES Benatar–Maffucci's Thm 1.7 exactly. Their 11/3 is the cutting/KST barrier
    (the same mechanism as the 7/5).
[PROOF] (E3) Circularity: incidence geometry cannot help here.
- Even the SHARP conjectural incidence bound I <~ (|P||Y|)^(2/3) + |P| + |Y| only gives
  |Y_R| <~ N^4/R^3, hence E_3 <~ N^(7/2) (at R0 = N^(1/2)).
- Fed into CY1, E_3 <= N^(7/2) gives exactly |R| <~ n^(1 + 1/(6 - 7/2)) = n^(7/5).
- So CY1 combined with any incidence-derived E_3 bound can NEVER beat 7/5, even assuming the full
  4/3 incidence conjecture. Getting below N^(7/2) must use arithmetic of S_m beyond incidence
  structure.
[PROOF mod standard facts] (E4) Arithmetic reformulation: triangles of chords.
- With p = h1 - h4, q = h2 - h5, r = h3 - h6 (p + q + r = 0), each chord w ∈ D' := S - S
  determines its pair up to m^eps choices: s ⊥ w, |s|^2 = 4m - |w|^2, s ≡ w (mod 2).
- So G <~ m^eps T, where T = #{(p, q) : p, q, p + q ∈ D'}.
- D' has about m = N^2 points in a ball of radius 2 sqrt m (density m^(-1/2)).
  Membership w = t w0 ∈ D' ⇔ 4m - |w|^2 is represented by ONE specific class Q_w of discriminant
  -4|w0|^2 (the restriction of x^2 + y^2 + z^2 to w0^⊥, in the right coset).
  The density m^(-1/2) is about 1/h(-4|w0|^2).
- T ≈ Σ_{p,q} Π_{w ∈ {p, q, p+q}} h_w^(-1) Σ_{χ_w ∈ Cl_w^∧} χ_w(·). Trivial characters give the main
  term N^3. A power saving over N^(7/2) needs cancellation in sums over (p, q) of PRODUCTS of
  class-group characters of three different imaginary quadratic fields, tied together by
  p + q + r = 0.
- [INSTINCT] That is a joint-equidistribution (mixing-type, Michel–Venkatesh flavour) statement
  for CM-type conditions. GRH/ERH gives cancellation within one field but not this coupling, so it
  looks out of reach. ERH from the library stack does not obviously apply (same diagnosis as for X(m)
  in note 7330).
[FAILED] (E5) Fourier/decoupling.
- Bourgain–Demeter at p = 6 (supercritical for the 2-sphere, critical exponent 4) gives only
  ‖f‖_6^6 <~ R^(2 + eps) |A|^3 = N^(5+eps) for the full sphere.
- Large-values splitting ∫|f|^6 <= λ^2 E_2 + ∫_{|f| > λ}|f|^6 needs sup_minor |f| << N^(3/4 - δ) for θ
  away from rationals with q <= N^(1/4). That is a pointwise bound for spherical lattice-point
  exponential sums at the lattice scale, beyond Duke/equidistribution (which handles fixed-scale
  test functions). No known input.

Conclusion of Round 5:
- The E_3 route is cleanly understood. 11/3 = KST/cutting barrier (E2).
- Even sharp incidences give only 7/2 (E3), so beating 7/5 through CY1 is a purely arithmetic
  problem (E4), requiring joint class-group cancellation.
- No proof of N^(7/2 - eps).

## Round 6: shared structure between the K22 node and E_3 (user: "find connections")
[PROOF for the Sidorenko inequalities; HEURISTIC for the lattice sizes of E_k] (D1) The cycle
hierarchy, and why C6 is the critical cycle.
- For a near-regular bipartite unit graph (degree d, n vertices), Sidorenko gives
  hom(C_{2k}) >= d^(2k).
- In the lattice/Cayley model (unit box, n ≈ m^(3/2)), heuristically
  hom(C_{2k}) = n E_k(S_m) ≈ n (c_k N^k + N^(2k)/m^(3/2)) ≈ n N^k + N^(2k):
  a "diagonal" term n d^k plus a "random" term d^(2k).
- At d = n^(1/3) these are n^(1 + k/3) and n^(2k/3). They CROSS exactly at k = 3.
- Consequences:
  - k = 2 (C4, E_2): d^4 <= n d^2 K only gives d <= (nK)^(1/2), i.e. KST/3-2 level. Energy (C4)
    information can never give 4/3 via cycle counting.
  - k = 3 (C6, E_3): d^6 <= K n d^3 gives d <= (Kn)^(1/3). This is the sharp exponent.
  - k >= 4: the random term dominates, so no information.
- So C6 is the unique cycle length carrying the exponent 4/3, while C4 carries the rich-circle
  (K_{2,t}) structure. The two match the planner's decomposition: SSW ≈ C4 / rich pole pairs,
  link_and_hexagon_core ≈ H6, and this node ≈ C6 in the C4-free world.
[PROOF] (D2) The lattice configuration is K_{2,t}-free with t = m^eps.
- Two lattice points share <= #(lattice points on a circle) <<_eps m^eps common unit neighbours.
- So the EHP extremal example is "K22-free up to n^(o(1))". #1085 splits as
  [rich circles / codegree > t: the SSW side] + [K_{2,t}-free graphs: this node's side].
- Caveat: node (t = 1) ⇒ the K_{2,t} case only with a loss.
  - Random sparsification costs (td)^(1/3) in general.
  - It is cheap when K22s are few, e.g. in the lattice, where K22s = n X(m) (cf. N1).
[CONJECTURE, unifying] (H_t) For a K_{2,t}-free bipartite unit-distance graph in R^3 on n vertices,
  #(injective 6-cycles) <= C t^A n^2 (loglog n)^6.
Consequences [PROOF of the implications]:
- (i) H_1 + R1 + H1 ⇒ the node in the hard band. Dyadic log losses still need care.
- (ii) H_t applied to the lattice graph in a unit box (n ≈ m^(3/2), t = m^eps):
  hexagons ≈ n E_3(S_m) gives E_3(S_m) <<_eps m^(3/2 + eps) (loglog)^6, the SHARP lattice
  6-correlation bound up to m^eps.
- (iii) H_{n^o(1)} gives #1085 up to n^(o(1)) for graphs without rich circles.
- Sanity: lattice (n E_3 ≈ n N^3 L^3 ≈ n^2 L^6 ✓), ST-on-sphere K3 (≈ n^2 ✓). K_{2,n} pencils are
  excluded by t.
- So H_t is a common generalization: the node and the sharp E_3 are two faces of one C6
  statement.
[PROOF] (D3) Dictionary: chords, pivots, triangles.
- Chord:
  - Arithmetic: w ∈ D' = S - S, with witness circle {s ⊥ w : |s|^2 = 4m - |w|^2}.
  - Geometric: a covered pair (a, a') ∈ G2(B), with pivot circle κ(a, a') = S(a) ∩ S(a').
- Chord membership:
  - Arithmetic: 4m - |w|^2 is represented by one specific class (probability about 1/h).
  - Geometric: κ(a, a') ∩ C contains an R-pivot.
- Multiplicity (codegree):
  - Arithmetic: c(w) = #witnesses <= m^eps.
  - Geometric: <= 1 (K22-free).
- Hexagon:
  - Arithmetic: a triangle of chords p + q + r = 0, E_3 = Σ c(p) c(q) c(r).
  - Geometric: a rainbow triangle (a1, a2, a3) of G2(B), with one pivot on each of the three circles
    κ_ij. These lie pairwise on the spheres S(a_i) and meet at the <= 2 "apexes"
    S(a1) ∩ S(a2) ∩ S(a3).
- 4-cycles:
  - Arithmetic: E_2 = Σ c(w)^2.
  - Geometric: K22s (excluded).
- In both settings the core is DECORRELATION of the pivot-existence events on the three circles of
  a triangle:
  - arithmetic: joint class-group conditions for three discriminants;
  - geometric: non-concentration of unit 3-chains (CY2).
[observation] (D4) The decoupling analogy (dimension counting).
- Circle: critical ℓ^2-decoupling exponent 6. So Bourgain–Demeter give the lattice-circle
  E_3 << m^eps N^3 (Bombieri–Bourgain range), and planar incidences (ST) are "critical": K1' and the
  ST grid give 4/3 exactly.
- 2-sphere: critical exponent 4. So E_2(S_m) << m^eps N^2 is known (and Jing–Wu for real spheres),
  while E_3 is SUPERCRITICAL by one step. Likewise the node (C6 on unit spheres in R^3) is the
  supercritical incidence problem.
- So both open problems sit exactly one step above what critical tools (crossing lemma / cuttings
  in 2-D, ℓ^2 decoupling at the critical exponent) can reach. This explains the matching barriers
  (7/5 ↔ 11/3, and 7/2 via E3).
!! CORRECTION to D4 (Round 7). The sentence "Bourgain–Demeter give the lattice-circle
E_3 << m^eps N^3" is NOT verified and is probably wrong.
- My memory [unverified LIT] is that the uniform L^6 / E_3 bound for lattice points on circles is
  open. Bombieri–Bourgain (IMRN 2015, "A problem on sums of two squares", doi
  10.1093/imrn/rnu005) treat this six-fold problem: as I recall, a uniform bound around N^(7/2)
  and the diagonal asymptotic for typical m via Z[i] / Hecke characters.
- Two web searches could not confirm the theorem statements. Do not cite D4's circle claim.
- If the memory is right, the analogy actually tightens. Circle E_3 is ALSO stuck at the
  incidence level 7/2 uniformly and is beaten only arithmetically: one class-number-1 field, Z[i].
  The sphere version (E4) needs class groups of many fields at once.
  UPDATE (Round 11): circle E_3 << N^(3+eps) IS known, via Cushman–Demeter–Wu 2608.12316
  (preprint, uniform over convex curves, non-arithmetic). The "beaten only arithmetically" remark
  above is therefore wrong for circles.
[FAILED quick attempt] (D5) Slicing S_m into parallel circles and using circle E_3.
- With Hölder, E_3 <= m^eps · (1-D sixth moment of the slice weights N_k^(1/2)) <~ N^5. The height
  coordinate is a full interval, so 1-D additive structure kills it.
- Slicing through the origin gives too few points per great circle.

## Round 7: the elevated view (local = 2-D critical, global = C6 supercritical)
[PROOF] (V1) Link lemma.
Setting: (x, z) a unit edge in R^3, P = N(z) \ {x} ⊂ S(z), Q = N(x) \ {z}, J = #unit pairs in P × Q.
- Every circle γ_q = S(q) ∩ S(z), q ∈ Q, passes through x, since x is a common unit neighbour of q
  and z.
- Stereographic projection of S(z) from x therefore sends P to points and {γ_q} to LINES, and
  preserves incidences (p ~ q ⇔ p ∈ γ_q).
- Distinct q give distinct lines: γ_q = γ_q' forces q' ∈ {q, z}, since the poles of γ_q are q and z.
- The case |q - z| = 2 gives γ_q = {x}, which contributes nothing.
Corollaries:
- (a) The link unit graph P × Q is K22-free, because two lines share <= 1 point. This is exactly the
  KST-on-links hypothesis that p1085_link_and_hexagon_core takes as a premise.
  - Direct check: a K22 {p, p'} × {q, q'} puts z, q, q' on κ(p, p') ∩ S(x). Then κ ⊂ S(x), so x is a
    pole of κ, so x ∈ {p, p'}, a contradiction.
- (b) Szemerédi–Trotter (Pach–Tóth constant): J <= 2.5 |P|^(2/3) |Q|^(2/3) + |P| + |Q|. This is
  sharper than KST (|P||Q|^(1/2)) and than general circle bounds.
- (c) Sharp: any ST grid embeds as a link (this is the K3 construction seen from x). So link
  incidences can genuinely reach d^(4/3).
- (d) #4-cycles <= (1/4) Σ_{(x,z) ∈ E} [2.5 (d_x d_z)^(2/3) + d_x + d_z], about n d^(7/3) for degree d.
  Compare the K33/KST level n d^3.
- (e) The ST richness in the link is codegree: deg_link(p) = codeg(p, x) - 1. So ST-extremal links
  force pole pairs of richness about d^(1/3).
  - (The pointwise rich-pair count this yields, d^3/k^4 + d^2/k^2, is WEAKER than the general
    rich-circle-on-S(x) bound d^3/k^(11/2) + ..., so it is not new for SSW. T3 remains better.)
[PROOF of the inequality] (V2) The hexagon route with a C4 correction, for general unit graphs (no
K22 hypothesis).
- Closed 6-walks that are not 6-cycles have support either a tree (<~ n d^3) or a C4 plus at most
  one pendant edge (<~ d·#C4). So
    d^6 <= hom(C6) <= 12 #C6 + O(n d^3 + d·#C4).
- With V1(d): d^6 <~ #C6 + n d^3 + n d^(10/3).
- Even granting #C6 <~ n^2, this gives only d <~ n^(3/8), i.e. |E| <~ n^(11/8).
- So in the planner's link/hexagon route, purely local (link) geometry, which is 2-D and ST-sharp,
  caps the exponent at 11/8. Reaching 4/3 needs links that are LIGHT on average:
  Σ_edges J <~ K n d^2 (codegrees O(K)), which is the SSW / rich-circle content.
- In the lattice, links are light automatically (J <= m^eps d: lattice points on circles).
- In the K22-free node, C4 = 0, so this correction vanishes and the route is purely C6 (H1).
[observation] (V3) The 2-neighbourhood is a "second-order link".
- Inversion at x turns the d spheres through x into planes tangent to Σ_(1/2)(x), carrying T(x).
- Hexagons through x = covered pairs inside T(x).
- So: first-order structure (links) is planar point–line (ST, critical, solved); second-order
  structure (2-neighbourhoods, hexagons) is point–tangent-plane plus spheres, the supercritical
  open part.
[PROOF mod Pach–Sharir] (V5) The 3-path ST lemma, generalizing V1 to non-adjacent u, v.
Definitions: p3(u, v) = #unit pairs in N(u) × N(v) (3-paths u - a - b - v). Assume the node's
geometric premise (three points have <= 2 common unit neighbours).
- On S(v), the points are N(v) and the curves are c_a = S(a) ∩ S(v), for a ∈ N(u) \ {v}.
- Two distinct circles c_a meet in <= 2 points.
  - c_a = c_a' forces a' ∈ {a, v}, since the two unit spheres containing c_a have centres a and v.
- Two points b, b' ∈ S(v) lie on <= 2 curves c_a, since a ∈ S(u) ∩ S(b) ∩ S(b') has <= 2 points.
- Stereographic projection turns these into plane circles with 2 degrees of freedom, so
  Pach–Sharir gives
    p3(u, v) <= C [(d_u d_v)^(2/3) + d_u + d_v].
- When u ~ v, every c_a passes through u and V1's lines appear (Pach–Tóth constant).
- Corollary: Σ p3^2 <= max p3 · Σ p3 <~ d^(4/3) · n d^3. Fed into d^6 <~ Σ p3^2, this gives only
  d <~ n^(3/5). So the POINTWISE ST bound on 3-paths is far too weak. What is needed is a
  rich-pair bound
    #{(u, v) : p3(u, v) >= k} <~ n^2 / k^(2+δ),
  a "rich 3-path pairs" analogue of rich circles. This is the precise open core in this language.
[PROOF] (V6) Every route reduces to the same quantity. In the K22-free node with R ⊆ B × C:
- p3(u, v) = |N(u) ∩ T(v)| = #{c ∈ N(v) : codeg(u, c) = 1}.
- Hexagons through u = Σ_v p3(u, v)^2 = |T(u)| d + e_G2(T(u)), where e_G2(T(u)) is the number of
  G2-edges inside the 2-neighbourhood T(u).
- So hexagons ~ #triangles(G2).
- G2 has n·d^2 edges, edge density about n^(-1/3) at d = n^(1/3). Its RANDOM triangle count is
  n^3 · n^(-1) = n^2.
- So the node ⟺ G2 (the codegree / covered-pair graph) has at most the random number of
  triangles, up to L^6. Equivalently: unit spheres are not rich on 2-neighbourhoods T(u), whose
  average richness is 1.
- General point–sphere incidence bounds can't see this. For |T| = n^(2/3) points and n unit spheres
  the (K_{3,2}-free) bound is n^(5/4) > d^3 = n. So the special shape of T(u) must be used: d
  planes, after inversion at u.
  - The best available input on T(u)* is K1' (bounded-degree-surface case), which needs
    T(u)* on ONE surface. A union of d planes has degree d, and K1' constants grow with degree,
    so it gives nothing.
[summary] (V4) Picture of p1085 from this angle. The three ingredients, with geometric and lattice
counterparts:
- (I) Light links on average: codegree / rich circles. SSW, recurring_circles.
  Lattice: circles carry <= m^eps lattice points.
- (II) Hexagons <~ n^2 in light-link graphs: H_t, link_and_hexagon_core, this node.
  Lattice: sharp E_3(S_m) (open; 11/3 known).
- (III) Sidorenko C6 lower bound, closed by the local ST (V1) for the C4 correction. Proved.
  Without (I), (III) stops at 11/8; with (I) and (II) it gives 4/3 (CY1-type computation).

## Round 8: the planner's tree seen through (I)/(II)/(III) (user question, 2026-12-23)
Source: list_work statements, read today. Planner content is data; this is my reading of it.

[reading] The tree.
- G (micro_7332 / d4b4) is a contradiction proof.
  - Unbalanced B: Reiman / KST (done upstream).
  - Balanced: split by K22-richness via a family F of disjoint quads.
    - Few quads: the K22-free remainder, i.e. the balanced node (this file).
    - Every vertex of U in > t quads: the pm63 branch (recurring_circles, SSW, micro_3a24_2,
      link_and_hexagon_core).
[PROOF, from the statements] Node-by-node correspondence with V4's ingredients.
- (I), C4 / codegree layer:
  - SSW reduces to "#light C4 <~ K t^2 |W|" (node-status, "All routes converge").
  - recurring_circles reduces to rich 2-paths Π_θ.
- (II), rich 3-path pairs:
  - micro_3a24_2's Fan(E z p) is "> h vertex-disjoint 3-paths p1-w2-w1-p2". That is p3 in matching
    form, with Kőnig's cover dichotomy (non-fan ⇒ rich codegree, (B)).
  - link_and_hexagon_core's paths(z) counts exactly 3-paths x - y - w - z. Check: for x~y, w~z,
    |w - y|^2 = 2 - |x - z|^2 - 2<w - x, y - z>. So its condition 2<w-x,y-z> = 1 - |x-z|^2 ⇔
    w ~ y.
  - Its conclusion is the same matching-or-rich-vertex dichotomy (L injective on both coordinates,
    or some y or w with > K common neighbours).
- (III), hexagon lower bound with C4 correction:
  - link_and_hexagon_core's hypothesis is
      191 J^6 <= 995328 Y^6 (H6 + 2k Σ_{i ∈ I} J(P i, Q i)).
    Here P i = S ∩ N(z) \ {x}, Q i = T ∩ N(x) \ {z} for the edge i = (x, z).
  - So Σ_i J(P i, Q i) counts 4-cycles through edges. This is EXACTLY V2's shape
    hom(C6) <= #C6 + k·#C4.
  - Its link hypothesis "J(C, D)^2 <= |C|(J + |D|(|D|-1))" for C ⊆ P i, D ⊆ Q i is Reiman for the
    link graph.
- The balanced node = (II) with (I) absent (C4 = 0), the cleanest instance.
[PROOF] (W1) The hexagon core's link hypothesis is a consequence of its own premises.
- A K22 {p, p'} × {q, q'} in the link of i = (x, z) makes {p, p', x} × {z, q, q'} complete:
  z, q, q' ~ p, p' by construction, and z, q, q' ∈ N(x).
- That is a K33, which the node's first premise (3-sets have <= 2 common unit neighbours)
  forbids. So the links are K22-free, and Reiman (a Cauchy–Schwarz fact) gives the hypothesis.
- V1 upgrades it to ST, J <= 2.5 (|C||D|)^(2/3) + |C| + |D|, but ST is not in Mathlib.
- The K22-freeness part is Lean-feasible from the premise. It is packaged with the ∃k hexagon
  inequality in one antecedent, so it cannot be discharged separately without a replan.
[PROOF of the arithmetic] (W2) Size of the C4 correction inside the hexagon core.
- Take J ≈ Y k (degree k in the cluster), |I| ≈ Y k, and links of size about k.
- The correction 2k Σ_i J(P i, Q i) is then:
  - <= Y k^4 trivially;
  - <~ Y k^(7/2) with the given Reiman links;
  - <~ Y k^(10/3) with V1 (ST).
- The lower side is J^6/Y^6 ≈ k^6.
- So the hexagon inequality yields a contradiction-type statement only when the correction is
  beaten:
  - k >> Y^(2/5) with Reiman links;
  - k >> Y^(3/8) with ST links;
  - versus the critical k ≈ Y^(1/3).
- Hence at the critical degree the node MUST get light links (#C4 about Y k^2) from elsewhere.
  - Its codegree hypothesis (|C| E(Y) <= 2Y(2Y + 2|C|), i.e. codeg <~ Y/k) is far too weak for
    that.
  - Whether its conclusion encodes a contradiction or a weaker inequality I have not decoded. I do
    NOT claim the node is false or vacuous; only that the C4 term is not killed by local
    geometry, so its content includes (I).
[observation] (W3) The density-increment conditions are 4/3-criticality.
- (R, Z) maximises J^3 / m^4 over sub-pairs, where J/m ~ degree, so J^3/m^4 ~ d^3/m.
- d^3/m is the average 3-path count p3, the C6-critical quantity (D1). So (R, Z) is a
  "4/3-densest" piece: induction on the 4/3 exponent.
- C1 shows that cutting-based use of such criticality does not close: m^a n^b with a = b = 2/3 has
  3a + b = 8/3 < 3. So the closing must come from C6 counting (II), not from partitioning. This
  agrees with the planner putting H6 next to it.
[INSTINCT] (W4) A warning about deep localisation.
- The slab / direction conditions (‖y - x - v‖ <= δ, slabs of width ~δ^2) zoom into pieces where
  unit spheres are paraboloid caps.
- In the paraboloid limit, unit-distance incidence becomes POINT–PLANE incidence in R^3 (lift
  y ↦ (y_w, y_v + |y_w|^2/2)).
- For K22-free point–plane incidences in R^3 the truth is unknown to me:
  - upper bound (mn)^(3/4) [LIT, MST 2401.06670 / Apfelbaum–Sharir];
  - lower bound n^(4/3) (K3 = ST on a sphere);
  - MST note matching lower bounds only for d = 2.
- So any argument whose ONLY input after zooming is the second-order (paraboloid) structure
  cannot be proved to beat the point–plane exponent. A proof must keep unit-scale curvature
  (cf. S1) or arithmetic. This is a methods-limit remark, not an implication: exact unit distances
  are not point–plane configurations.
[observation] (W5) Precision. Every node's thresholds (k, h, r, K) are polyloglog in c and L.
- So every node inherits the loglog = L(1,χ) arithmetic content (N1, Prop 3.5).
- The planar-grid local obstruction lives exactly in this window (K <= (log d)^0.35), and it is why
  Jing–Wu (N^(2+eps)) does not reach SSW.
- At n^eps precision those obstructions vanish, and the remaining problem is the pure exponent
  question H_{n^eps}: a C6 / rich-3-path bound, still open beyond 7/5 (K22) or 1.497 (general).
[suggestion, not proved] (W6) Redundancy.
- (II) is needed TWICE: in the balanced node and inside the pm63 branch (3a24_2 + hexagon core).
  A single shared lemma "rich 3-path pairs are rare in light-link unit graphs" would serve both.
- Obstacle: precision. A loss C(t) with t ~ codegree threshold ~ (cL)^1.5 breaks the pm63
  contradiction, because hom >= t^6 ≈ c^6 n^2 L^6 leaves no room for L-powers. The shared lemma
  would need to be loss-free in the codegree cap up to constants, or the pm63 thresholds would need
  to be absolute constants.

## Round 9: attack on layer (II) from the elevated view (user: "attack it from this perspective")
Setting: K22-free R ⊆ B × C, degrees about d, critical d ≈ n^(1/3).
Notation: T(u) = 2-neighbourhood of u, G2 = covered-pair graph.

[PROOF] (Z1) The richness barrier. This is why every attempt collapses to the same quantity.
- Codegrees: K22-free gives codeg <= 1, so every unit sphere S(v) meets each N(a) in <= 1 point.
- 2-path level: the incidence structures there (T(u) vs unit spheres, pencil circles
  S(b) ∩ S(b') vs C, circles c_a on S(v) vs N(v)) all have richness <= 1 on one side.
- Rich-object bounds are vacuous there. Any bound of the form I <~ (main) + m + N, or
  #k-rich <~ M^α/k^β + M/k, gives at most the trivial count when the objects are at most
  1-rich. Examples:
  - FPSSZ on T(u) (M = d^2): Σ_v deg_v^2 <~ Σ_k (M^2 k^(-1/2) + M k), which is d^4 = the KST
    bound.
  - Two-pencil circles for e(b, b') (d^2 circles, each <= 1 point): the "+N" term is the
    trivial d^2.
- The first level with genuine richness is the 3-path matching. Its 2-richness IS a hexagon.
- So "hexagon <~ n^2" cannot be fed by any known incidence theorem applied at the codegree
  level. This is also why C5 / FPSSZ stop at 7/5: they use K22-freeness only through KST in
  cells.
[PROOF] (Z2) The structure of p3, and an R^6 incidence form.
- The unit pairs between N(u) and N(v) form a MATCHING.
  - If a ~ b1, b2 ∈ N(v), then {b1, b2} × {a, v} is a K22. Symmetrically for the other side.
- View the edges of R as points (a, b) ∈ R^6. They lie on Σ = {|a - b| = 1}, and there are
  |R| ≈ n d of them.
- Use the varieties V_{u,v} = S(u) × S(v), with n^2 of them. Then I = Σ p3 = n d^3, and
  hexagons = 2 Σ_V C(|V ∩ R|, 2).
- This incidence graph is K22-free: two edges (a, b), (a', b') lie on <= 1 product, since
  u ∈ S(a) ∩ S(a') has codeg <= 1 and likewise v.
- The target says the average richness is about 1 and the products are NOT concentrated.
- Generic FPSSZ in R^6 (m^(6/11) n^(10/11)) is useless. Only the product structure plus the
  unit-scale geometry could help. No theorem found.
[PROOF] (Z3) Codegree caps are necessary in any hexagon bound.
- Take a, b, c pairwise at distance < 2, and put n/3 points on each of the circles κ(a,b),
  κ(b,c), κ(c,a).
- Then every (p, q, r) ∈ κ(a,b) × κ(b,c) × κ(c,a) gives a unit hexagon a - p - b - q - c - r - a.
- That is Θ(n^3) hexagons with O(n) edges.
- So "#C6 <~ n^2" fails for general unit graphs, which justifies H_t's K_{2,t}-free hypothesis.
  The V2 remark "even granting #C6 <~ n^2" applies only to capped graphs.
[PROOF] (Z4) CY3, a locally-Cayley hexagon bound (C6 analogue of note 7341).
Hypothesis: τ : B → [M] with N(b) - b ⊆ D_τ(b) for all b.
- A closed 6-walk b1 c1 b2 c2 b3 c3 is determined by b1 and the vectors
  e1 = c1 - b1, e2 = c1 - b2, ..., e6 = c3 - b1, where (e1, e6) ∈ D_τ1^2, (e2, e3) ∈ D_τ2^2 and
  (e4, e5) ∈ D_τ3^2.
- These satisfy (e1 - e6) + (e3 - e2) + (e5 - e4) = 0.
- With f_j = Σ_{e ∈ D_j} e(e·ξ) and Bohr means (Prop 3.6), the number of solutions is
  M(|f_τ1|^2 |f_τ2|^2 |f_τ3|^2) <= Π_j E_3(D_τj)^(1/3), by Hölder.
- Summing over τ2, τ3: closed 6-walks <= n_B M^2 max_j E_3(D_j).
- With σ_max >= |R| / sqrt(n_B n_C), this gives |R|^6 <= (n_B n_C)^3 n_B M^2 max E_3.
- So if every b has degree >= δN, |D_j| <= N and E_3(D_j) <= K N^3, then
    |R| <= (M^2 K / δ^6)^(1/3) n^(4/3) (n_B ≈ n_C).
- K22-freeness is not needed. CY1 is the case M = 1.
[PROOF of the algebra; heuristic for the lattice] (Z5) Spectral view, and what the planner's slab
regularisation does.
- hom(C6) = Σ_i σ_i(M)^6, where M is the B × C biadjacency matrix. The top term
  σ_1^6 >= |R|^6/(n_B n_C)^3 ≈ d^6 IS the main term.
- The node is equivalent to (top + non-principal sixth moment) <~ n^2 L^6.
  - Bulk eigenvalues are harmless: Σ_{σ <= λ} σ^6 <= λ^4 |R|, which is OK for λ <~ sqrt(d).
  - So only near-top eigenvalues matter: one needs #{σ_i >= θ d} <~ θ^(-6) at the critical d.
- Lattice: σ = exponential sums over S_m.
  - Near-top eigenvalues come from ξ near rationals of small denominator (MAJOR arcs, giving
    the singular series).
  - The minor arcs give n N^3.
- In general, near-top eigenfunctions are slowly varying functions, e.g. e(ξ·x) concentrated on
  slabs. link_and_hexagon_core's slab / direction / Lipschitz conditions (J ≤ 2 J(slab), the f, g
  with g(y) <= f(x) <= g(y) + h along edges) are exactly "large non-principal eigenvalue ⇒
  density increment on a slab". Together with W3 (a 4/3-densest piece) this is a Roth-type
  density-increment scheme.
  [reading of the planner's design: plausible, not confirmed]
- In a 4/3-densest piece with no slab increment, hexagons ≈ σ_1^6 ≈ λ^6 m^2. The contradiction
  then needs a GEOMETRIC upper bound hexagons <= C m^2 for such "unstructured" pieces.
- Precision consequence [PROOF modulo EHP lattice facts]:
  - The lattice (codeg <= m^eps) has hexagons ≈ n^2 L^6 with L ≈ L(1, χ) unbounded. So any
    absolute-constant inequality #C6 <= C n^2 is FALSE once the codegree cap is >= m^eps.
  - The pm63 branch caps codegrees only at h ~ (cL)^1.5, so its unstructured case must be
    L-sharp. That is arithmetic again.
  - For K22-free (t = 1) I know no example refuting #C6 <= C n^2 with absolute C. K3 and EHP
    give about n^2. So the balanced node may genuinely be "loglog-free". This is a point in
    favour of attacking it rather than the pm63 nodes.
[FAILED] (Z6) Attempts in this round.
- (i) FPSSZ rich unit spheres on T(u): gives d^4. See Z1.
- (ii) V5 pointwise plus Σ_v p3(u, v) = d^3: hexagons <~ n d^(13/3), so d <~ n^(3/5).
- (iii) Two-pencil circles for the G2-codegree |T(c) ∩ T(c')|: d^2 circles each <= 1 point. No
  saving (Z1).
- (iv) Inverting at b1 for the path b1 - c12 / c13: it gives two planes Π, Π', but the
  G2-relation between them is via spheres not through b1, so no line structure appears. V1's
  trick needs a common point on all the circles, and that exists only for 4-cycles, which are
  absent here.
- (v) Few G2-distances: if |b - b'| over G2-edges takes R values, then
  hexagons <= R^3 · max #congruent triangles. The congruent-triangle bound in R^3 is
  <= n^(5/3) [LIT from memory, unchecked], so hexagons <~ R^3 n^(5/3) and the node holds. This
  is a true but weak special case: the lattice has many distances.
[TARGET, cleanest form found] (Z7)
- "In a K22-free unit-distance configuration with no slab / direction density increment, the
  average 3-path matching size p3(u, v) over pairs at distance <= 3 is O(1)."
- Equivalently, hexagons <= C m^2 in unstructured pieces.
- Combined with the planner's density-increment scaffolding (W3, Z5), this would close the
  K22-free case. It is weaker than H_1 because it is needed only for unstructured pieces. It is
  still open, and Z1 shows that a new richness-1 input is required.
  !! CORRECTED in Round 10 (Y1, Y2). On unstructured pieces Z7 is equivalent to the node itself,
  and "no slab increment" does not give the needed unstructuredness. So Z7 is not a genuine
  weakening.

## Round 10: attack on Z7 (non-concentration of p3 in unstructured pieces)
[PROOF] (Y1) In the unstructured regime, hexagon counting is tautological. CORRECTION to Z7's
framing.
- "Unstructured" means the spectrum is dominated by σ_1 ≈ d. Then hexagons ≈ σ_1^6 ≈ d^6 and
  p3(u, v) ≈ d^3/m for pairs in range.
- So "hexagons <= C m^2" ⟺ d <= C^(1/6) m^(1/3). That is the node itself on such pieces.
- Z7 is therefore NOT a weaker problem. It is the node for unstructured pieces, restated as
  "typical p3 = O(1)". The hexagon method only helps by transferring d^6 <= hexagons onto an
  INDEPENDENT geometric bound on p3.
[PROOF] (Y2) Density increment does not make pieces unstructured in the needed sense.
- A slab or direction increment can only remove singular values >= θd, with θ fixed.
- The rest can contribute Σ_{sqrt d <= σ <= θd} σ^6 <= (θd)^4 |R| = θ^4 n d^5 >> n^2.
- One needs a LARGE-VALUES estimate, #{σ_i >= λ} <~ n^2/λ^6 for λ ∈ [sqrt d, θ d]. The trivial
  bound is n d/λ^2, so the required gain is d λ^4/n (about θ^4 n^(2/3) at λ = θd).
- In the Cayley model this is the large-values problem for exponential sums over D ⊂ S^2, the
  same wall as E5.
[PROOF modulo the conjectured sharp unit-sphere incidence bound] (Y3) Per-vertex 2-neighbourhood
arguments cap at exactly 7/5. This is a third independent appearance of the barrier, after C5
(cuttings) and E3 (lattice).
- Fix u. Hexagons through u = Σ_v p3(u, v)^2, with Σ_v p3 = d^3 and
  p3(u, v) = |S(v) ∩ T(u)|, where |T(u)| = M = d^2.
- Let N_K = #{v : p3 >= K}. Trivially N_K <= d^3/K.
- Assume the best conceivable point–unit-sphere bound, I <~ (M m)^(2/3) + M + m. It gives
  N_K <~ M^2/K^3 + M/K = d^4/K^3 + d^2/K.
- The crossover is at K* = sqrt d. Hence Σ_v p3^2 <~ Σ_K K^2 min(d^3/K, d^4/K^3) ≈ d^(7/2), and
  hexagons <~ m d^(7/2).
- Then d^6 <~ m d^(7/2) gives d <~ m^(2/5), i.e. |R| <~ m^(7/5).
- With the KNOWN (Mm)^(3/4) bound: N_K <~ d^6/K^4, so K* = d, hexagons <~ m d^4, and d <~ m^(1/2)
  (the KST bound).
- Moral: even an optimal incidence theorem, applied at ONE vertex's 2-neighbourhood, allows every
  unit sphere to be sqrt(d)-rich on T(u). Beating 7/5 requires coupling the 2-neighbourhoods of
  DIFFERENT vertices. This is the K22-free analogue of SSW's planar-grid local obstruction.
[PROOF-sketch, KST equality analysis] (Y4) The anatomy of 7/5-tightness.
- In C5's optimal (1/r)-cutting (r = n^(1/5), cells of side about n^(-1/5)), a cell has m_i about
  n^(2/5) points and n_i about n^(4/5) crossing spheres. That is exactly KST's corner
  m_i ≈ n_i^(1/2), where m_i n_i^(1/2) ≈ n_i.
- For |R| ≈ n^(7/5) (up to constants), a constant fraction of cells must be near-KST-extremal:
  - Σ_c C(|S(c) ∩ B_Ω|, 2) is about C(m_i, 2), so almost ALL pairs inside the cell are covered
    (have a common unit neighbour);
  - each crossing sphere carries about one or two points of the cell;
  - the degree is d ≈ r^2 = n^(2/5), spread at about one point per crossed cell.
- So: beating 7/5 ⟸ a "non-saturation" lemma. In cells of side s, at most an η-fraction of
  pairs of cell points are covered, for most cells.
- A single cell CAN be saturated: add a generic c_ij on κ(p_i, p_j) for each pair.
  Non-saturation must therefore come from the C-points' own degree requirement, i.e. coupling
  across cells. I found no contradiction. Inside a cell the traces of spheres are near-planes,
  and the pair directions p - p' just need centres on the matching great circles, which a
  generic arrangement allows.
[INSTINCT] (Y5) An inverse-theorem route.
- The known K22-free extremal configurations (K3: ST grid on a sphere; EHP) are strongly
  structured: algebraic, on one sphere, Cayley-sum along lines.
- Conjectured dichotomy: a K22-free configuration with |R| >= C n^(4/3) has a large piece
  concentrated on a surface of bounded degree. That piece is handled by K1' (constants depend on
  the degree).
- The generic part then needs only a bound better than 4/3 for "surface-avoiding" sets.
  Partitioning gives 7/5 for it, so this is still the same wall. A real proof would need the
  generic part to be strictly sparser, like Guth–Katz's cells, where the 4/3 recursion closes
  only if the exponent is subcritical.
Status after Round 10: no proof of Z7. Its content is the node itself. The 7/5 barrier is now
confirmed for three method classes:
- (a) cuttings / partitioning (C5);
- (b) lattice incidences for E_3 (E2/E3);
- (c) per-vertex 2-neighbourhood incidences, even with optimal theorems (Y3).
What is still unexplored: coupling arguments across 2-neighbourhoods (global rigidity), and
inverse theorems.

## Round 11: toolkit sixth-moment material + the inverse-theorem route
[LIT, preprint, card only] Cushman–Demeter–Wu, arXiv 2608.12316. For every strictly convex curve
γ and every finite X: J_3(γ(X)) <=_eps |X|^(3+eps), uniformly in γ. Lattice circles get
E_3 << N^(3+eps).
- This SETTLES the D4 correction. The circle sixth moment IS now known (preprint), by
  non-arithmetic means (alternation / recursion).
- So the circle is critical and solved, and the sphere E_3 is the supercritical open case. This
  is consistent with D4's dimension count.
[PROOF modulo CDW] (I1) Corollaries for the node.
- (a) If D ⊂ S^2 lies on M convex curves (e.g. M plane sections), then SixthMomentPartitionKit's
  inequality with a_i = b_i = N_i^(1/2) gives
    E_3(D) <= C_eps (Σ N_i^(1/2))^6 N^eps <= C_eps M^3 N^(3+eps).
  - Via CY1/CY3: Cayley-type configurations whose directions lie on M circles satisfy
    |R| <~ M δ^(-2) n^(4/3+eps).
  - This is weak: a lattice sphere needs M ≈ sqrt m slices, and then it is worse than trivial
    (that is D5's loss).
- (b) Mixing between slices is the obstruction: the 3-vs-3 relation runs across 6 concentric
  circles of different radii. That union is not one convex curve, and CDW does not apply. A
  "multi-curve CDW" (concentric circles with weights) would be the needed input.
[observation] (I2) PlanarRestrictionKit is the critical-dimension template of the planner's
scheme.
- Peak = a maximiser of E_3/(|A|^3 width^ρ). This is W3's 4/3-densest piece.
- Bending = curvature forcing far collisions to be close (localisation).
- Near collisions are handled by the induction / maximality; far ones by box counting,
  (width/s)^2 boxes.
- On S^2 (a 2-D surface) the far-box count becomes (width/s)^4 while the curvature gain is still
  quadratic. [INSTINCT] This bookkeeping loses a power, which is the supercritical loss. So the
  kit does not transfer directly.
[PROOF of the computation] (I3) Partitioning cannot force a bounded-degree surface. This is why a
naive inverse theorem fails.
- Take a degree-D partition with |R| >= λ n^(4/3). The cells contribute
  <~ n^(3/2) D^(-1/2) + n D^2 (K22 KST in cells).
- Making cells <= (λ/2) n^(4/3) needs D >= n^(1/3)/λ^2. But then n D^2 >= n^(5/3)/λ^4 >> n^(4/3).
- So no choice of D puts most edges on Z(f). The extremal-looking mass can sit in cells, at the
  7/5 balance D ≈ n^(1/5).
- An inverse theorem must come from a non-saturation lemma (Y4) or from inverse incidence
  theorems, not from partitioning alone.
[PROOF-sketch, equality analysis of Y3 and Y4] (I4) What a 7/5-tight K22-free configuration must
look like.
- d ≈ n^(2/5), and the typical p3(u, v) ≈ n^(1/5) = sqrt d, the per-vertex optimum K* of Y3.
- For most u, the pair (T(u), unit spheres centred in C) has incidences ≈ (M m)^(2/3) with every
  sphere about sqrt(d)-rich. That is ST-EXTREMAL point–unit-sphere structure.
- Close pairs (Y4): every point p has its d neighbours c each carrying a second point p' within
  distance s = n^(-1/5) of p. Every pair inside a cell is covered by exactly one centre (a design).
  The centres of a cell fill a shell of thickness s, one on each great-ish circle (p_j - p_i)^⊥.
- I checked the counting consistency of this picture: shell volumes n s = n^(4/5) = m_i^2, cell
  pairs at distance < 2 share about n^(3/5) centres. It is uniform-random-like, so counting
  yields NO contradiction.
[blueprint, not proved] (I5) The inverse route, with its missing pieces.
1. (have) Equality structure I4 for |R| >= n^(7/5 - η).
2. (MISSING) An inverse incidence theorem: point–unit-sphere configurations within n^η of the
   ST-extremal count concentrate on a surface of degree n^(O(η)). Not known even for lines;
   cf. the ST inverse work in arXiv 2510.09769, seen earlier, not checked.
3. (have) K1' on such surfaces, with C_D polynomial in D.
4. (MISSING) Closing the loop: T(u)'s surface must be inherited by B and C globally. The T(u)
   are unions of d spheres through u, so the surface would have to contain spheres. Degree
   growth is a risk here.
- Even the conjectural sharp incidence bound (step 2's hypothesis) gives exactly 7/5 per vertex
  (Y3). So the route needs the INVERSE form, not just the bound.
Verdict: the toolkit supplies the critical (curve) results, i.e. CDW and a Lean template, but
nothing for the supercritical sphere. The inverse route reduces to an inverse point–sphere
incidence theorem, which is open. The equality picture I4 is the sharpest description I have of
what a counterexample to "beating 7/5" would need.

## Round 12: cross-vertex coupling attempts
[PROOF] (X1) The linear-space form.
- K22-free ⇒ G2(B) is an EDGE-DISJOINT union of the n cliques N(c), c ∈ C. Two points of B lie
  on <= 1 "line" N(c).
- So (B, {N(c)}) is a partial linear space: n points, n lines, line size d, point degree d.
- Hexagons = non-degenerate triangles of this linear space: three lines pairwise meeting in
  three distinct points.
- So the node ⟺ "linear spaces realised by unit spheres in R^3 have <~ n^2 triangles".
- A quasirandom linear space of density p = d^2/n has about d^6 triangles, which is consistent
  for EVERY d. So no counting argument can work. Geometry must bound the density through an
  incidence theorem on a RICH object.
[PROOF] (X2) Inventory of rich objects, i.e. why coupling has nowhere to start.
- 1-rich, hence useless (Z1):
  - pair circles κ(b, b') vs C;
  - circles c_a = S(a) ∩ S(v) vs N(v);
  - pencil unions U_a;
  - per-sphere traces S(v) ∩ S(a) vs N(a).
- Rich in a 7/5-tight configuration:
  - (i) unit spheres vs 2-neighbourhoods T(u): richness sqrt d (Y3);
  - (ii) products V_{u,v} = S(u) × S(v) vs edges in R^6: richness sqrt d (Z2).
- Caution, a false start: a "dumbbell" model treated close pairs as circles carrying many
  centres. Sharir–Sheffer–Zahl point–circle bounds in R^3 [LIT from memory: m^(3/7) N^(6/7) +
  m^(2/3) N^(1/2) q^(1/6) + m^(6/11) N^(15/22) q^(3/22) + m + N, which is <= n^(15/11) at
  m = N = n] would then beat 7/5. But K22-freeness makes every κ(b, b') at most 1-rich, so the
  model is invalid. Circle incidence theorems cannot enter.
[PROOF of the computation] (X3) Generic incidence bounds on object (ii) are worse than 7/5.
- FPSSZ (K22-free) in R^6, with parameters (u, v) as points and the sets S(a) × S(b) for the edges:
  I <~ (n^2)^(6/11) (n d)^(10/11) = n^2 d^(10/11).
- With I = n d^3 this gives d <~ n^(11/23), i.e. |R| <~ n^(34/23) ≈ n^1.478.
- The other orientation is worse. So the product structure must be used explicitly.
[PROOF] (X4) The two-vertex coupling identity gives no geometry.
- Σ_v p3(u, v) p3(u', v) = #6-paths u -> u'.
- So Cauchy–Schwarz chains over vertices only produce longer cycles (C12, ...). No new
  constraint.
[PROOF-sketch] (X5) The planner's near-unit pairs (|1 - |x - z|^2| <= 1/5000 in the hexagon
core).
- For |x - z| = 1 + η, every circle c_a = S(a) ∩ S(z) (a ∈ N(x)) passes within O(η) of x. Projected
  from x they are near-lines, a link-like 2-D structure.
- The pointwise bound has the same exponent as V5 ((|F| d)^(2/3)). So this localisation alone
  gives no exponent gain. Its use must be in combination with the slab regularisation.
[PROOF of the counting] (X6) Shell saturation in 7/5-tight configurations (from I4).
- A cell Ω of side s = n^(-1/5) has a (1 ± s)-shell containing about n s = n^(4/5) = m_i^2
  C-points. Saturation needs about m_i^2/2 covering centres.
- So essentially EVERY C-point of the shell is a neighbour of about 2 points of Ω.
- Two cells at distance < 2 share about n s^2 = n^(3/5) shell points. Each serves one dumbbell
  pair (D, D'), out of about n^(8/5) pairs. Two near-unit circles meet in <= 2 points.
- Everything is consistent; no contradiction.
[analysis] (X7) The one remaining coupling candidate.
- Improve point–unit-sphere incidences for PENCIL-STRUCTURED point sets T(u): d groups N(a) on
  spheres through u, and every unit sphere meets each group in <= 1 point ("rainbow"
  incidences).
- After inversion at u these are d tangent planes of Σ_(1/2) with d points each, against a 3-param
  sphere family. Spheres through 3 points of 3 different planes: <= 2.
- I see no mechanism by which the rainbow condition improves (M m)^(2/3)-type bounds. Moreover,
  per Y3, even the sharp bound only gives 7/5, so one would need the rainbow condition to push
  the per-vertex optimum K* below sqrt d. OPEN; I could not even formulate a plausible
  intermediate lemma.
Status after Round 12: cross-vertex coupling produced no inequality beyond counting. All
geometric content available to K22-free configurations sits in (i)/(ii). Known theorems for them
give 3/2 (sphere (Mm)^(3/4)) or 1.478 (FPSSZ R^6). Conjectured sharp bounds for them give 7/5.
So beating 7/5 needs either a new inverse theorem (I5) or a genuinely new incidence phenomenon
for rainbow / pencil-structured sets.

## Round 13: another angle, multiscale "close chords" (after posting 7351–7354)
[LIT check] arXiv 2401.06670 (MST) and a web search found no bound for K22-free / C4-free unit
graphs in R^3 better than FPSSZ's 7/5. Frankl–Woodruff 2202.02919 mention ex_u(n, C4) but give no
R^3 upper bound in the abstract.
[PROOF] (M1) A localised KST lemma. For every δ ∈ (0, 2]:
    δ^2 Σ_c d_c^2 <= C0 (P_B(δ) + |R|),  where P_B(δ) = #{unordered pairs of B at distance <= δ}.
- Cover S(c) by about 4/δ^2 caps of diameter δ. By convexity, N(c) has >= d_c^2 δ^2/8 - d_c/2
  pairs inside common caps.
- Each such pair {p, p'} (|p - p'| <= δ, both in N(c)) determines c, since K22-free means
  codeg <= 1. So Σ_c (d_c^2 δ^2/8 - d_c/2) <= P_B(δ).
- Consequences (d-regular, |B| = |C| = n):
  - B "3-dimensional" (P_B(δ) ≈ n^2 δ^3 for all δ): a contradiction needs
    (C/d)^(1/2) < δ < d^2/(C n), which is possible iff d > C' n^(2/5). So d <~ n^(2/5), i.e. 7/5,
    by a two-line argument (this is C5's bound for Ahlfors-3-regular sets).
  - B "2-dimensional" (P_B ≈ n^2 δ^2): only d <~ n^(1/2). Weaker than K1', as it must be: K3 lives
    there.
- Equality case: every close pair of B is covered, and every N(c) is well spread on S(c). This is
  the Y4 design picture, now with the scale δ free.
[FAILED] (M2) The dual rich-point approach.
- Each c lies on about d^2 δ^2 of the close-pair circles κ(p, p'). So the points are RICH while the
  circles are 1-rich.
- Dual Sharir–Sheffer–Zahl [LIT, from memory] gives
  n <~ N^(3/2)/k^(7/4) + N^(3/2) q^(1/2)/k^3 + ... + N/k, with N = P_B(δ) and k = d^2 δ^2.
- For uniform B this forces only d <~ n^(4/9) (from δ >= 1/d), and with δ = 2 only d <~ n^(4/7).
  Worse than 7/5.
[observation] (M3) Tangent short chords.
- A covered close pair (p, p') with pivot c is a chord of S(c) of length δ, hence tangent to S(c)
  up to O(δ).
- So a 7/5-tight configuration is a system of n unit spheres, each carrying d/2 short tangent
  chords with endpoints in B, while every close pair of B is such a chord.
- This is a Wolff-type tangency structure. A δ-discretised tangency bound (in the style of
  Wolff's circular maximal function or lens counting) is the natural next tool. Not attempted
  yet.

## Round 14: the tangency / short-chord route (user: "give a try at this new route")
Setting: d-regular balanced case, and δ0 := d^(-1/2) is the scale where M1 is tight.

[PROOF] (M4) Local linear-space picture and a block-size lemma.
- In a δ-cell Q with k = |B ∩ Q| points, the spheres S(c) crossing Q cut it in "blocks" (exact
  spheres of radius 1/δ after rescaling). Two points lie in at most one common block (codeg <= 1).
- Lemma. If a fraction f of the pairs of B ∩ Q is covered and blocks have about t points, then
  f <~ t^(-1/5) + t/k.
- Proof: there are f k^2/t incidences on f k^2/t^2 spheres. C5 inside Q gives
  I <~ k^(4/5) N^(3/5) + k + N = f^(3/5) k^2 t^(-6/5) + ..., hence f^(2/5) <~ t^(-1/5).
- So exact designs (f = 1) in a cell need t = O(1), or t ≈ k (one sphere holds nearly everything,
  which is the K1' surface case).
- In the 7/5-tight picture t = d δ^2 and f = d^(5/2)/(n λ) with δ = λ δ0, so f = t^(-1/2) at
  d = n^(2/5). That satisfies the lemma. [no contradiction]

[PROOF, reduction] (M5) The Wolff hairbrush is V6 again.
- Stem S(c). The bush at b ∈ N(c) is {S(c') : c' ∈ N(b) \ {c}}. Its d(d - 1) spheres are distinct
  across b (K22-free), and each bush has d^2 distinct points T(b).
- So |hairbrush| >= d^6/(d^3 + hex(c)), where hex(c) = Σ_{b ≠ b' ∈ N(c)} |T(b) ∩ T(b')| =
  Σ e_G2(N(b), N(b')). This is exactly V6.
- Kakeya's gain comes from "pages" (planes through the stem, where the 2-D Córdoba bound applies).
  The analogue here: each hairbrush sphere S(c') corresponds to the unique circle S(c) ∩ S(c') on
  the stem, which contains exactly one point b of N(c). I found no page structure on which a
  lower-dimensional bound beats the trivial one. [FAILED to gain]

[LIT + PROOF-level consequence] (M6) The curvature-free local limit already allows 7/5.
- Inside a cell of radius r << 1 the exact unit spheres are r-curved plane pieces. The lift
  x ↦ (x, |x|^2) turns them into point–hyperplane incidences in R^4 with points on the paraboloid
  and hyperplanes from a 3-parameter family.
- Drop the curvature (r → 0 formally) and you get point–plane incidences in R^3.
- For those, [LIT] Sudakov–Tomon (quoted in Milojević–Sudakov–Tomon 2401.06670, html v2) construct
  K_{s,s}-free point–plane configurations in R^d with (mn)^(1 - (2d+3)/((d+2)(d+3))) incidences,
  for large s = s(d). At d = 3 that is (mn)^(7/10), i.e. n^(7/5) at m = n. The upper bound is
  (mn)^(3/4) (Apfelbaum–Sharir), and its sharpness over R is unknown.
- Consequence [PROOF-level heuristic, not a theorem]: any argument that is insensitive to (a) the
  exact unit curvature and (b) s = 2 versus large s is capped at 7/5. This is the fourth appearance
  of 7/5, and it EXPLAINS the cell-level barrier: C5's cell analysis treats spheres as generic
  2-surfaces with KST, i.e. exactly the curvature-free K_{s,s} setting.
- So a 4/3 proof must use one of:
  - (i) K_{2,2} rather than K_{s,s}. Point–plane with s = 2: I know of no construction beyond
    (mn)^(2/3) (the ST lift). [INSTINCT] K22-free point–plane in R^3 may itself satisfy (mn)^(2/3),
    which would be a "planar" statement. The obstruction: two planes meet in a line, so a K22 needs
    two points on a common line lying on both planes. K22-freeness = "no line carries >= 2 points of
    >= 2 of the planes". That is a Guth–Katz-type line condition, which suggests the Guth–Katz
    regulus/ruled-surface machinery as the tool.
  - (ii) curvature: unit spheres through two close points p, p' have centres on the circle κ(p,p'),
    which has radius ~1, not on a line. The point–plane analogue has those centres (planes) on a
    LINE (the pencil). This is the 1-rich circle structure Z1 found.
- Next concrete target (T14): K22-free point–plane incidences in R^3, I <~ (mn)^(2/3) + m + n?
  - If true, the local (small-cell) part of the node would follow by a limiting/stability version.
  - If false (a K22-free point–plane config with >> (mn)^(2/3)), that is a sign that curvature
    is essential.
  - Literature check needed: K_{2,2}-free point-plane in R^3 (maybe "rich lines" / Elekes–Tóth
    non-degenerate planes).

[PROOF] (M7) T14 status: the same tools stop at the same 7/5.
- Cutting the planes plus KST in cells gives I <~ m^(4/5) n^(3/5) + m + n.
- Points on the cut planes are handled by ST inside each plane: in R^3 the K22-free planes cut a
  given plane in distinct lines whenever a line has >= 2 points.
- So T14 is a curvature-free sibling of the node, stuck at the same 7/5.
- [LIT] For K_{c,c}-free point–plane incidences with large c there is a matching-type lower bound
  (mn)^(7/10) (Sudakov–Tomon; Milojević–Sudakov–Tomon 2207.13077 / 2401.06670). The case c = 2 is
  not addressed in the abstracts I could read.
[PROOF] (M8) Subfamilies where 4/3 does hold, all by the crossing lemma on the FULL incidence graph.
- (a) Points on one sphere or quadric vs planes. Plane sections are conics or circles, and
  stereographic projection turns them into point–circle incidences with no two circles sharing two
  points, so I <~ (mn)^(2/3) + m + n.
- (b) Planes tangent to a fixed sphere Σ vs points. Points become horizon circles on Σ and planes
  become points of Σ, so again I <~ (mn)^(2/3).
- Inverting (b) at the centre of Σ (with Σ of radius 1/2) gives exactly "unit spheres through a
  common point" = the bush at a vertex (C2 / V1). So bushes are 4/3-controlled.
- The difficulty is entirely in the interaction of different bushes (V6 / M5 again).
Verdict on the tangency route: [FAILED to beat 7/5].
- It gives a cleaner picture: tight configurations are local linear spaces with blocks of bounded
  size (M4), bushes are fine (M8), and the hairbrush equals V6 (M5).
- It also isolates T14 (K22-free point–plane incidences in R^3) as a curvature-free sibling with the
  same barrier.
- Any 4/3 proof must use s = 2 or the unit curvature essentially (M6).

## Round 15: T14 (K22-free point–plane incidences in R^3), user: "yup"
T14: m points P and n planes H in R^3, no two points on two common planes. Is
I <~ (mn)^(2/3) + m + n?

[PROOF] (T14.1) Why Guth–Katz does not apply directly.
- The natural line family is L = lines through >= 2 points of P that lie in a plane of H. Each such
  line lies in exactly one plane of H (K22-free).
- A plane π with k_π points in general position carries about k_π^2 of these lines. So L is
  maximally coplanar, and the Guth–Katz hypothesis (<= s lines in a plane) fails by design.
- Beck's theorem splits planes into "saturated" (about k^2 lines) and "rich-line" ones (one line ⊃
  ck points, owned by π). For the saturated ones, Σ k_π^2 <= m^2 is just KST again.
[PROOF] (T14.2) The same barriers as the node.
- The point link: central projection from p sends the planes through p to d_p lines in P^2, and
  every image point of P is on <= 1 of them. That is the 1-rich barrier Z1.
- Partitioning: a plane crosses D^2 of the D^3 cells, so KST in cells gives 7/5. Induction with
  (mn)^(2/3) in cells gains D^(1/3), which is the wrong direction.
- Points on a bounded-degree surface: plane sections are bounded-degree curves, so the crossing
  lemma on the full graph gives (mn)^(2/3). This is the K1' analogue.
[PROOF] (T14.3) Grid configurations ⟺ a packing problem in P^2(Q).
- Setting: P = [N]^3. H = all planes n·x = e meeting the box, with n in a set 𝒩 of primitive
  normals of height <= S.
- Two planes with the same normal are parallel. Planes with normals n1 ≠ n2 share two box points
  iff the primitive vector v of n1 × n2 has |v|_∞ < N (shared points differ by multiples of v; for
  ⇐ take p, p + v).
- So the configuration is K22-free iff every pair of normals spans a "high" intersection point.
  Projectively: the lines n^⊥ in P^2 pairwise meet only at points of height >= N.
- Counts: I = N^3 |𝒩| and n_H ≈ |𝒩| N S. So I >> (mn)^(2/3) iff |𝒩| >> S^2/N.
- Counting the low points (height < N) on the lines gives |𝒩| <~ N S.
- Constructions found, ALL exactly S^2/N, i.e. exactly (mn)^(2/3):
  - (a) A pencil: all n ⊥ x for one primitive x with |x|_∞ >= N. This has about S^2/|x| normals.
    But every plane then contains the direction x, so this is the planar ST grid lifted as a
    cylinder (no genuinely 3-D gain).
  - (b) A slice: n = (a, b, p), p prime ≈ N. It is K22-free iff no two (a, b) are proportional
    mod p, so at most p + 1 normals. Again S^2/N for S = N.
  - (c) Random greedy: each normal conflicts with about N S others [heuristic count], so greedy
    gives S^3/(N S) = S^2/N.
- So T14 for grid configurations ⟺ an arithmetic packing conjecture:
    any family of lines in P^2(Q) of height <= S, pairwise meeting only at points of height >= N,
    has size <~ S^2/N (up to N^ε).
  The trivial bound is N S. This is the exact analogue of K2 for the node, where lattice
  configurations ⟺ Sidon subsets of lattice spheres.
- Verdict: the line route does not even start. No counterexample to T14 either: all
  constructions are tight at (mn)^(2/3), so T14 looks true but is as hard as the node.
  [INSTINCT] Both are equally hard "K22-free incidence in R^3" problems, and T14 is the cleaner
  one to ask experts about.

## Reading: OpenAI "Local smoothing for the Euclidean wave equation" (2026-10-25 preprint)
[LIT, unrefereed AI-lab preprint, read only the intro and the kakeya/pencil sections]
Source: github.com/openai/math, preprints/Local-smoothing-..., and lean/docs/079.md (Lean scope).
- Claims:
  - Sogge local smoothing in all n >= 2 with an ε-loss. The critical exponent p_c = 2n/(n-1) holds
    with only a [log N]^(2/p) loss.
  - Consequences: Bochner–Riesz, Stein square function, full restriction ranges, Kakeya and
    Nikodym maximal conjectures with LOG losses. So Kakeya sets have full Hausdorff dimension.
  - In 3-D, the tube-union volume is >= c/(1 + log(1/δ))^66.
- Method: NOT polynomial partitioning, decoupling or induction on scales. It is a conserved-current
  and energy argument:
  - a positive semidefinite lifted tensor with divergence-free columns (light-ray fluxes);
  - a quaternionic Hessian-determinant (Monge–Ampère type) equation on fibres, with an
    Aubin–Mabuchi correction;
  - a barrier/propagation scheme in which each step loses 1/log.
- Kakeya comes from random signs on disjoint δ-caps (Jensen), giving an L^q tube-overlap bound
  with δ-separated directions, arbitrary centres and loss L(1/δ)^(2A), and then duality.
- "pencil" appendix = symmetric matrix pencils (a dispersive estimate), not geometric pencils.
Relevance to the node (my assessment):
- [PROOF-level reasons] No direct transfer.
  - (1) Everything is δ-discretized. Exact incidence bounds do not follow from Kakeya-type
    estimates: ST is not a consequence of planar Kakeya, and our node must hold for arbitrarily
    clustered sets.
  - (2) Local smoothing averages over the radius t ∈ [1, 2]. Our radius is fixed at 1, and
    fixed-time L^p-improving bounds give I <~ n^(3/2) δ^(-1/2) for exact sets (useless).
  - (3) For CY3's sixth moment of sparse sets D ⊂ S^2 (|D| ≈ N, N^(-1/2)-separated), extension
    estimates L^p → L^p or L^∞ → L^p give averages <~ N^(2p-4) or worse, i.e. trivial at p = 6.
    Sparse sets need decoupling-type input, which this paper does not provide.
- [INSTINCT] The only possible inspiration is the mechanism, a monotone current or energy with
  logarithmic losses. Historically continuum heat-flow monotonicity (multilinear Kakeya, BCT) and
  discrete incidence (joints) were unified only through the polynomial method. A discrete
  "current" for K22-free unit incidences is not something I can see yet. Not pursued.

## Round 16: generating functions / ATG-style "discrete derivatives" (user question, 2026-12-24)
[PROOF] (F1) Over F_q (q odd) the node FAILS: there are K22-free unit-distance relations with
|R| ≈ n^(3/2), the KST maximum.
- Let Σ = {|x|^2 = 1/4} ⊂ F_q^3, N ∈ Σ, and C = Σ \ {N} (about q^2 points).
- For each non-isotropic plane Π ∋ N, the poles a = t·u (u the normal of Π, the centre of Σ at
  0) solve 1/4 - 2t(u·N) + t^2|u|^2 = 1. That has a solution for about half the Π (discriminant a
  square).
- For such a, S(a) ∩ Σ is the plane section {u·x = const} ⊇ Σ ∩ Π, hence equals Σ ∩ Π (q ± 1
  points span Π). So distinct Π give distinct a. Take B = one pole per such Π (about q^2/2 points).
- K22-free: two planes through N meet in a line through N, which meets Σ in N and at most one more
  point.
- Then |R| = Σ_Π |Σ ∩ Π \ N| ≈ q^3/2 ≈ n^(3/2). This is the stereographic K3 construction, but
  over F_q, where point–line incidences reach q^3 for q^2 points and q^2 lines.
- Consequence: every argument valid over all fields cannot give better than 3/2. That rules
  out:
  - pure vanishing/degree counting;
  - Stepanov-type Frobenius tricks, DKSS multiplicities, Hasse derivatives;
  - the field-independent MST approach.
  A 4/3 proof needs archimedean (characteristic-0) input, as ST does: crossing lemma, cuttings,
  partitioning (real), or heights.
[PROOF-level reasons] (F2) Why ATG / Stepanov-over-Z does not apply to general configurations.
- (a) The "discrete derivative" at a prime p (Y^p - Y ≡ 0 mod p) is the integer analogue of the
  Frobenius vanishing in Stepanov's method. In incidence geometry the analogue IS the polynomial
  method with multiplicities. That is already how ST, 3/2 and 7/5 are proved, and multiplicity
  changes constants, not exponents (cells: M6).
- (b) A real configuration can be moved to coordinates in a real number field K (Tarski: the
  configuration variety is defined over Q, and real-algebraic points are dense in real points).
  But [K:Q] and the heights are uncontrolled, so the product formula gives nothing. ATG needs
  bounded height and integrality, i.e. LATTICE configurations.
- (c) The lattice case is exactly where generating functions (theta series) live. There the node
  ⟺ Sidon-type subsets of S_m / additive quadruples X(m) (K2, N1). That is the SSW/rectangle count
  already analysed in notes/arithmetic-tensor-geometry/insights.md §5b (ATG checklist items 1–2
  fail: no uniform Frobenius congruence, no explicit formula).
- (d) The ERH proof uses archimedean information only through the height of ONE integer
  (Vandermonde). Our archimedean input (order/topology: arcs, crossings, cells) is geometric, not a
  height. [INSTINCT] I see no way to encode "K22-free unit incidences" as an integer whose size is
  bounded by a height.
- Verdict: no. The finite-field example F1 is the clean obstruction to every Frobenius- or
  multiplicity-only approach. Generating functions help only the lattice sub-case, which is
  already reduced to a spectral / shifted-convolution problem.

## Round 17: the arithmetic packing question (user: "go back to the packing question", 2026-12-24)
Packing problem: find a set A ⊂ Z^3 of primitive vectors (one per projective point) of height
<= S such that every pair has |prim(a × b)| >= N.

[PROOF] (P1) Upper bounds.
- Counting gives |A| <~ N S.
- Clique cover: by Minkowski every a lies on a lattice line (a 2-D sublattice a ⊥ v) of height
  |v| <= ~sqrt(S). Each short line holds <= 1 point of A, so |A| <~ #{lines of height <= sqrt(S)}
  ≈ S^(3/2) (valid when sqrt(S) < N).
- The fractional (LP) relaxation is also ≈ S^(3/2): weight S^(-3/2) on all points with
  λ1(a^⊥) >= sqrt(S). So cliques alone cannot prove less than S^(3/2).
- Random, pencil, slice and conic constructions all give S^2/N. Random fails through Poisson
  collisions on lines of height ~sqrt(S) .. N.

[PROOF] (P2) A mod-p construction reaches S^(3/2), beating S^2/N.
- Let p be prime and r := 0.6 p^(2/3). Choose ℓ* ∈ P^2(F_p) that is NOT the reduction of any
  integer c with 0 < |c|_2 < r. This exists because there are ~(4π/3) r^3 < p^2 such c.
- Let ℓ0 = {x ∈ P^2(F_p) : ℓ*·x = 0}, which has p + 1 points.
- For x ∈ ℓ0, the lattice L_x = Z x~ + p Z^3 has index p^2. Hermite gives a nonzero vector of
  length <= 2^(1/6) p^(2/3). It is ≢ 0 mod p (since p > 2^(1/6) p^(2/3)). Make it primitive
  (the gcd is prime to p) and call it n_x.
- For x ≠ y: n_x × n_y ≢ 0 mod p, and it is ⊥ x, y mod p, so it is ∝ ℓ*. Its primitive part c
  has the same reduction (gcd prime to p). By the choice of ℓ*, |c|_2 >= r.
- So A = {n_x : x ∈ ℓ0} has p + 1 ≈ S^(3/2) elements with S = 1.12 p^(2/3), N = r/sqrt(3) ≈ S/3.
  That is the LP bound.

[PROOF] (P3) THEOREM: T14 is FALSE as stated. Unbalanced K22-free point–plane configurations in
R^3 with Θ(m^(4/5) n^(3/5)) incidences exist, which matches the cutting upper bound.
- Construction: P = {0..K-1}^3 with K - 1 < r/sqrt(3), and H = all planes n_x · z = e meeting the
  box, for x ∈ ℓ0.
- I = K^3 (p + 1), since each point lies on one plane per normal.
- K22-free: two common points z, z' of two planes force distinct normals (same-normal planes are
  parallel) and z' - z ∈ Z c with |c| >= r > |z' - z|. Contradiction.
- Counts with K = p^β, β <= 2/3: m = p^(3β), n ≈ p^(5/3 + β), I ≈ p^(1 + 3β) = m^(4/5) n^(3/5)
  EXACTLY, for every β.
- So for n^(1/2) <= m <= n^(6/7) (dually n^(1/2) <= ... with roles swapped), the maximum is
  Θ(m^(4/5) n^(3/5)).
- Upper bound (C5-type cutting, [PROOF-sketch standard]): a (1/r)-cutting of the planes, KST in the
  cells, ST on the sample planes, r = (m^2/n)^(1/5). Total m^(4/5) n^(3/5) + m^(2/5) n^(4/5) + m + n.
- At m = n^(6/7) this is n^(9/7). It beats (mn)^(2/3) by m^(2/15) n^(-1/15) (= p^(1/9) at β = 2/3).
- Limit: Z^3/L has order p^2 (L = Z ℓ* + p Z^3 contains every c), and any P with (P - P) ∩ L = 0
  has |P| <= p^2. So this family cannot reach the balanced case.
- [LIT/novelty, unverified] Sheffer (arXiv 1511.03298, 2015) says that for K_{2,t}-free
  point–plane in R^3 only the trivial Ω((mn)^(2/3)) was known. Brass–Knauer and Sudakov–Tomon
  need K_{s,s} with large s. A web search found no K22-free unbalanced construction. So this MAY be
  new (it is essentially a finite-field line lifted via Hermite's bound).
Consequences for the node:
- (i) The curvature-free sibling is NOT a (mn)^(2/3) problem. Cuttings + KST are exactly sharp for
  K22-free point–plane in the regime m <= n^(6/7). This turns M6's heuristic into a theorem: any
  argument that does not use the unit curvature (or balance m ≈ n) cannot beat the cutting bound.
- (ii) The trick needs FREE choice of normals (short representatives of a mod-p line). For unit
  spheres the analogous vectors must lie on a lattice sphere |h|^2 = M (K2), which is rigid. So
  curvature is exactly what blocks this construction. [INSTINCT] That is why the node can hope for
  4/3.
- (iii) The balanced point–plane question (m = n: is it n^(4/3) or up to n^(7/5)?) remains open.
  It is a natural next target, and maybe a mixture of several mod-p lines / primes could push the
  construction toward balance.
- No consequence for the node's truth: unbalanced configurations give at most n^(9/7) < n^(4/3)
  of the total size.

## Round 18: pushing the mod-p construction to balance (user: "try pushing it further")
[PROOF] (P4) The clean mechanism: lift the affine plane F_p^2 into R^3.
- L = Z ℓ* + p Z^3 (index p^2, Z^3/L ≅ F_p^3/<ℓ*> ≅ F_p^2). Λ0 = {a : ℓ*·a ≡ 0 mod p}.
- K22 lemma: if a, a' ∈ Λ0 are not proportional mod p and w ∈ Z^3 has w·a = w·a' = 0, then
  w ∈ L. (Mod p, w is orthogonal to two independent vectors of ℓ*^⊥, so w ∈ F_p ℓ*.)
- So for any P ⊂ Z^3 with (P - P) ∩ L = {0} and any A ⊂ Λ0 with one normal per class of ℓ0, the
  planes {a·z = e} (a ∈ A, e ∈ a·P) and the points P are K22-free.
- This is the Erdős–Rényi projective plane over F_p: each F_p-line is fibred into about V/p
  parallel real planes.
[PROOF-sketch] (P5) The balanced construction gives n^(11/8).
- Choose ℓ* with λ1(L) >= 0.5 p^(2/3) (possible: there are < p^2 short integer vectors). Then Λ0
  is well-rounded (transference: λ3(Λ0) <~ p/λ1(L) ≈ p^(1/3)).
- Points: P = Z^3 ∩ (cube of side K), K ≈ λ1(L)/sqrt(3). So m ≈ p^2.
- Normals: primitive a ∈ Λ0 with |a| <= S = p^σ, one per class mod p. There are about S^3/p of
  them.
- Same-class collisions: if a × a' = p u with |u| <= S^2/p, then {a, a'} is (essentially) a basis
  of u^⊥ ∩ Λ0, which has covolume p|u|. Here u ∉ L by the choice of ℓ*, so u^⊥ ⊄ Λ0. Summing,
  T <~ (S^2/p)^3 << S^3/p for σ < 2/3. So M ≈ S^3/p.
- Counts: n ≈ M S K, I = m M.
- Exponents for box side K = p^β (β <= 2/3) and σ ∈ (1/3, 2/3):
  m = p^(3β), n = p^(4σ + β - 1), I = p^(3β + 3σ - 1), i.e. I ≈ (mn)^(3/4) p^(-1/4).
- Taking p = m^(1/2) gives I ≈ m^(5/8) n^(3/4) for m^(1/2) <= n <= m^(7/6). The dual (swap
  points and planes) holds too.
- BALANCED (σ = 7/12, β = 2/3): m = n = p^2 and I = p^(11/4) = n^(11/8). This beats the n^(4/3)
  that Sheffer (2015) called the only known bound for K_{2,t}-free point–plane in R^3. The upper
  bound is n^(7/5) (cutting + KST).
- Checks: I <= m n^(1/2) (p^2.75 <= p^3); Σ C(k_π, 2) ≈ p^3.5 <= m^2 = p^4; p^2.75 <= p^2.8.
- Limit of the scheme: m <= [Z^3 : L] = q^2 for any modulus q, so I <= (mn)^(3/4) q^(-1/4)
  caps it at 11/8. Prime powers or other L give the same exponents.
[LIT] For comparison, Sudakov–Tomon's K_{s,s}-free (large s) bound (mn)^(7/10) is n^(7/5) at
m = n, which is exactly the K22 upper-bound exponent. So for K22 the open window is now
[11/8, 7/5]. [novelty of 11/8 unverified; two web searches found nothing]
Consequences for the node:
- (a) Inversion at a point O off all planes maps this to K22-free points vs spheres (varying radii,
  all through O) with n^(11/8). So the node's 4/3 can only come from the FIXED RADIUS.
- (b) Why the fixed radius kills the mechanism: in the paraboloid lift, the unit sphere around b
  is the hyperplane with normal (-2b, 1) and a FIXED offset M - |b|^2. There are no parallel
  classes (each normal carries exactly one sphere). So the "fibred F_p-line" structure is
  impossible. [PROOF of the structural fact; [INSTINCT] that this is the essential obstruction]
- (c) Partial answer to M6: s = 2 alone is not enough. K22-free flat (or free-radius) incidences
  exceed 4/3 by a power.

## Round 19: what exactly does the fixed radius obstruct? (user: "dive further into that instinct")
[PROOF] (Ob1) The lift dictionary. Lift points to Π = {s = |x|^2} ⊂ R^4.
- A plane a·x = e becomes a VERTICAL hyperplane (normal (a, 0)).
- A sphere of arbitrary radius becomes an arbitrary non-vertical hyperplane.
- A UNIT sphere S(b) becomes the hyperplane s = 2b·x - |b|^2 + 1, which is exactly the tangent
  hyperplane of the shifted paraboloid Π+ = {s = |x|^2 + 1} at x = b.
- So, in the dual P^4*:
  - flat sibling = Π vs a LINEAR 3-space of hyperplanes (vertical ones);
  - node = Π vs the dual QUADRIC 3-fold Π+*.
- Vertical hyperplanes come in parallel classes (fixed normal, any offset): these are the
  "fibres" used in P4/P5. Tangent hyperplanes of a strictly convex quadric are pairwise
  non-parallel (normals (-2b, 1) are distinct). So no fibring is possible.
[PROOF] (Ob2) The direct transfer of the mod-p lemma fails arithmetically.
- Lattice model: z, b ∈ Z^3, |z - b|^2 = M, displacements h ∈ H ⊂ S_M.
- If z ≠ z' ∈ S(b) ∩ S(b'), then w = z - z' ⊥ (b - b') and ⊥ (z + z' - 2b).
- Requiring H ⊂ Λ0 (= ℓ*^⊥ mod p) makes both vectors lie in Λ0. So, unless they are proportional
  mod p, w ∈ L ∩ Λ0 = p Z^3 (ℓ* anisotropic). Then |w| <= 2 sqrt(M) < p is needed.
- But |S_M ∩ Λ0| ≈ r_3(M)/p <~ sqrt(M) L/p < 1. So the degree vanishes.
- In the plane version the normals were free short vectors of Λ0 (S^3/p of them, with height S
  decoupled from the box). For spheres the "normal" at z is h itself, forced onto S_M.
[PROOF modulo r_3(M) <~ sqrt(M) L(1, χ) (GRH-type bound, a theorem here)] (Ob3) The obstruction
is exact within translation-invariant constructions.
- Class TI: P, Q are boxes (or bounded-doubling pieces) of one lattice, and the incidences are
  all translates of a fixed local pattern. This covers P5 (11/8) and EHP/K2.
- Planes in TI: degree = |A| (number of normal classes). The only constraint is the packing
  condition (pairwise |prim(a × a')|_∞ >= K). The LP bound |A| <~ S^(3/2) gives the TI ceiling
  n^(7/5), and P5 reaches n^(11/8).
- Unit spheres in TI: balance |C| ≈ |B| forces diam(H) <~ K (Plünnecke / box growth). With H not
  confined to a cap, sqrt(M) <~ K. So the degree is <= r_3(M) <~ K·L = m^(1/3) L and
  |R| <~ m^(4/3) L. EHP is extremal; this is the K2 remark.
- So the gap 11/8 vs 4/3 inside TI is EXACTLY:
  - #{integer normal directions of height <= S} ≈ S^3 (a 3-dim family, P^2(Q));
  - #{integer unit-directions at scale S} = r_3(S^2) ≈ S^(1+o(1)) (a quadric: codimension 1 in
    the direction space plus the norm condition).
  Fixing the radius cuts the arithmetic direction count by S^2.
- Cap-concentrated H (diam H = D << sqrt(M)): if D << M^(1/4), the lattice points of the cap lie
  on one plane section (deviation D^2/sqrt(M) < 1), i.e. on a circle. So caps do not help either.
  [sketch]
[INSTINCT] (Ob4) Beyond TI. The node conjecture is exactly that NO configuration (lattice or not)
beats 4/3, i.e. Ob3's arithmetic count is the "true" count of usable unit directions.
- Non-TI arithmetic constructions need number fields with many unit vectors. This is the
  quaternion route C4, killed (heuristically) by Odlyzko's discriminant bounds. It matches Sawin's
  "worse than distinct distances" remark.
- Non-arithmetic real constructions have no known mechanism. The only general tool (cuttings) is
  blind to Ob1.
- So "fixed radius" means, precisely, (i) no parallel classes (Ob1) and (ii) a 2-dim, not 3-dim,
  arithmetic family of directions (Ob3).
- A proof of the node must somehow use (i). A dual "Π vs Π+*" incidence theorem (quadric vs
  quadric in R^4) would be the honest formulation of the needed input.
Side target (T19): the TI ceiling for planes is n^(7/5) by LP.
- Reaching it would need |A| ≈ S^(3/2) normals of height S with pairwise |prim(a × a')| >= S^(5/4).
- The mod-p packing only gives pairwise >= S.
- Can a modulus-q construction with a 2-step (p^2 or two-prime) structure push the threshold to
  S^(5/4)? If yes: K22-free point–plane n^(7/5), which would be sharp.

## Round 20: two-level modulus constructions for T19 (user: "try the construction")
Target: |A| ≈ S^(3/2) normals of height S with pairwise |prim(a × a')| >= N = S^(5/4). That would
give K22-free point–plane n^(7/5).
[PROOF] (Q1) A useful identity. For primitive a, the map x ↦ a × x is an isomorphism
Z^3/Za → Γ_a := a^⊥ ∩ Z^3 (both have covolume |a|).
- So prim(a × a') = prim_Γa(a × a'). From a's viewpoint, A \ {a} sits on lines through a whose
  normals are primitive vectors of Γ_a of length >= N.
[PROOF] (Q2) General "lattice-landing" constructions are capped at 11/8.
- If A ⊂ Λ0 (covolume q) with pairs independent mod every p | q, then all prim(a × a') lie in
  L = q Λ0^* (covolume q^2, λ1 <~ q^(2/3)).
- |A| <= min_{p | q} (p + 1), since Λ0 mod p is at most a plane (a line in P^2(F_p)).
- Exponents:
  - q = p: 11/8 (P5).
  - q = p1 p2 or p^k: |A| <= p_min, which gives at best 4/3 (q = p^2: σ = 1, κ = 1 ⇒ m^(4/3)).
  - Shape changes of the point body: Mahler-invariant, still 11/8 (Round 18).
[PROOF] (Q3) Greedy thresholds beyond λ1(L) collapse to ST EXACTLY.
- Keep the mod-p normals of height S, but delete normals to force pairwise |c| >= R > λ1(L).
- Bad pairs number about R S^4/p^2. Turán then gives |A'| ≈ S^2/R. With the box of side R:
  m = R^3, n = S^3, I = R^2 S^2 = (mn)^(2/3).
- So the whole gain of P5 comes from the STRUCTURED absence of bad pairs below λ1(L).
  Beyond λ1 the pairs behave randomly.
[PROOF] (Q4) Nested (two-prime) refinement inside each class mod p.
- Inside a class lattice L_x (covolume p^2), a × a' = p·y with y ∈ Λ_x = {y : y·x ≡ 0 mod p}.
- Applying the mod-p' trick inside L_x gives |A| ≈ (p+1)(p'+1) with S ≈ (p p')^(2/3) and
  threshold min(p^(2/3), (p p'^2)^(1/3)) <= S·p'^(-2/3).
- So the threshold N/S DROPS. Nesting hurts.
[PROOF] (Q5) Curve constructions are worse.
- Conic (s^2, st, t^2): |A| ≈ S, threshold ≈ S.
- Degree-d rational curves: S^(2/d) points, threshold <= S^(2 - 2/d).
Status of the packing problem α(S, N) (N >= S):
- Lower: S^3/N^(3/2) (mod-p, optimizing S vs p).
- Upper: min(S^(3/2) [LP], S^4/N^2 [one point per angular cap of radius ~N/S^2]).
- At N = S^(5/4): lower S^(9/8), upper S^(3/2).
!! FALSE: see Round 24 Z4. The truth is α ≍ min(S^(3/2), S^4/N^2), and Q3's Turán step was too lossy.
CONJECTURE (Pk): α(S, N) ≈ S^(3/2) for √S <= N <= S, and ≈ S^3/N^(3/2) for S <= N <= S^2 (up to
S^ε). Under Pk, the TI ceiling for K22-free point–plane is exactly n^(11/8) [PROOF of the
implication: |A| = K^2/S <= S^3/K^(3/2) forces S >= K^(7/8), so I = K^5/S <= K^(33/8) = n^(11/8)].
- Heuristic for Pk: a typical pair needs gcd(a × a') <~ S^2/N. A set with all pairwise gcds
  < G seems limited to G^(3/2), not the pigeonhole G^2. The mod-p line attains G^(3/2).
  [INSTINCT]
Verdict: n^(7/5) NOT reached. Five construction families all stop at <= 11/8, and Pk would make
11/8 the TI truth. Non-TI constructions for planes are unexplored.

## Round 21: attacking the packing conjecture Pk (user: "attempt the packing conjecture")
Pk: if A ⊂ Z^3 is a set of primitive vectors of height <= S, pairwise non-proportional, and
|prim(a × a')| >= N for all pairs (S <= N <= S^2), then |A| <~ S^3/N^(3/2).

[PROOF] (K1) Pk holds for lattice sets: A = Λ ∩ ball(S) with Λ a lattice and S >= C λ3(Λ).
- Let V = covol(Λ). Minkowski's second theorem gives a primitive 2-D sublattice Π ⊂ Λ with
  covol(Π) <= λ1 λ2 <= C V^(2/3), and Π ∩ ball(S) contains two independent vectors a, a'
  (S >= λ2).
- prim(a × a') = prim(normal of Π) has length <= covol_Z(sat Π) <= covol(Π) <= C V^(2/3).
- So N <= C V^(2/3), i.e. V >= c N^(3/2), and |A| ≈ S^3/V <~ S^3/N^(3/2).
- The mod-p family is exactly this extremal case (V = p, λ1(L) ≈ p^(2/3)).
[PROOF] (K2) Multi-prime injectivity alone does NOT imply Pk. Any proof must use archimedean size.
- A typical pair has |a × a'| ≈ S^2, so the condition forces gcd(a × a') <~ Q := S^2/N. Hence A
  injects into P^2(F_q) for every prime q > C Q.
- But chart boxes A = {(1, x, y) : 0 <= x, y < Q} are projectively injective mod EVERY prime
  >= Q and have Q^2 points (pigeonhole-sharp), versus Pk's Q^(3/2).
- They fail Pk only archimedeanly: for radial pairs, prim(a × a') = max(|u|, |w|, |x w - y u|)
  for the primitive difference direction (u, w), which is small.
- So Pk is a genuinely MIXED (archimedean + arithmetic) statement. Large-sieve / larger-sieve
  arguments see only the arithmetic part, and they cannot bound injective sets anyway.
[PROOF] (K3) Reductions and partial bounds.
- Q1 (from a's viewpoint the other points sit on lines through a with normals in Γ_a of length
  >= N): a single base point gives no constraint. Each Γ_a ∩ disc(S|a|) has ~S^3 admissible
  images.
- Dual linear-space view: A and its spanned lines form a linear space whose lines all have
  height >= N and hold <= S^2/N points each. Real ST gives nothing when most lines are 2-rich
  (general position).
- Cap bound |A| <~ S^4/N^2 (injective mod one prime q ≈ S^2 ρ/N in each cap of angle ρ; the cap
  count cancels ρ). LP bound S^(3/2). At N = S^(5/4) both equal S^(3/2), so the target (S^(9/8))
  is out of reach of every argument found so far.
[FAILED] (K4) Attempted refinements.
- (a) Per-cap Farey/slope reformulation: wrong. The third minor u v' - v u' enters the gcd,
  so "difference slopes of height >= N" is NOT equivalent. Discarded.
- (b) A triangle relation (c_aa' × c_aa'' ∈ Z a) gives no inequality.
- (c) A higher LP (cliques = short lines) is provably stuck at S^(3/2): there is an explicit
  fractional weighting (Round 17).
Assessment [INSTINCT]: Pk needs an inverse theorem. A set with no two points on a low-height line
must be lattice-like at scale N^(3/2), and then K1 applies. That is in the spirit of Freiman
(structure from few "collisions"), but the collisions here are line-incidences of height < N,
not additive. I do not see a proof. Pk is probably as hard as the K22-free point–plane problem
inside TI constructions, which it controls (Round 20).

## Round 22: the inverse-theorem instinct (user: "have a look at the instinct")
Precise form (INV): if A satisfies Pk's hypotheses with |A| >= δ S^3/N^(3/2) (S <= N <= S^2),
then >= δ'|A| points of A lie in ONE mod-p plane Λ0(ℓ*) = {a : ℓ*·a ≡ 0 mod p} with p ≍ N^(3/2).
Equivalently, A mod p is concentrated on one line of P^2(F_p).
[PROOF] (V1) Lattice extremizers are rigid: they are exactly mod-p planes.
- Let Λ be a lattice of covolume V and A ⊂ Λ with pairwise good pairs and |A| >= 2.
- For a prime q | V, the reduction Λ mod q is a proper subspace of F_q^3.
  - If it has dim <= 1, all of A lies in one class mod q, so q | gcd(a × a') for all pairs.
  - If it has dim 2, A meets each of the q + 1 classes at most once (same class ⇒ q | gcd and
    the cross product lands outside L). So |A| <= q + 1.
- Hence |A| <= min_{q | V} (q + 1). Together with |A| <~ S^3/V (counting) and K1
  (N <= C V^(2/3)), near-extremality forces V to have no small prime factor, i.e. V ≈ p prime
  ≍ N^(3/2) with Λ mod p a plane. (Up to the sublattice pZ^3 ∩ ..., this is Λ0(ℓ*).)
[PROOF] (V2) INV's conclusion implies Pk with the right exponent, within a range: Pk for sets
inside ONE mod-p plane (any p), when N <= S^(4/3).
- Let A ⊂ Λ0(ℓ*) mod p with pairs in distinct classes, so |A| <= p + 1.
- Conflict lines inside Λ0 are exactly c^⊥ with c ∈ L = Z ℓ* + p Z^3, |c| < N (for c ∈ L,
  c^⊥ ∩ Z^3 ⊂ Λ0).
- Each a ∈ A lies on an L-line of height <= C sqrt(S p) (L ∩ a^⊥ has covolume |a| p). Such
  lines number about (S p)^(3/2)/p^2, so the clique cover gives |A| <~ S^(3/2) p^(-1/2) when
  sqrt(S p) < N.
- Also |A| <~ S^3/p (counting) for large p.
- Case analysis on p:
  - p >= c N^(3/2): counting gives |A| <~ S^3/p <~ S^3/N^(3/2). ✓
  - p <= S^3/N^(3/2): |A| <= p + 1. ✓
  - S^3/N^(3/2) < p < N^2/S: the clique cover gives |A| <~ S^(3/2)/sqrt(p) <= N^(3/4), which is
    <= S^3/N^(3/2) iff N <= S^(4/3). ✓ in that range.
  - N^2/S <= p < c N^(3/2) (a non-empty window whenever S < N < S^2): NOT covered. Here λ1(L) < N,
    so conflict lines exist, but not every point lies on one.
- So V2 proves Pk for mod-p-plane sets only for p outside the window [N^2/S, c N^(3/2)]
  (and N <= S^(4/3)). (Corrected after self-check: an earlier line claimed all p.)
[heuristic count] (V3) Unions of two mod-p-plane sets (different p or ℓ*) fail.
- Cross pairs are "random", with bad fraction ≈ N/S^2. So the bad cross pairs number about
  |A|^2 N/S^2 = (S/sqrt(N))·|A| >> |A|.
- This is consistent with INV: there is no room for two independent structured pieces.
[FAILED] (V4) Routes to INV.
- (a) Freiman-type: needs additive closure, but the conflict relation (a, a' on a short line
  through 0) is not additive. Good pairs do not propagate to a ± a'.
- (b) Determinants: for a lattice extremizer every triple determinant is ≡ 0 mod p. For general
  A, det(a, a', a'') = g·(c·a'') with c = prim(a × a'). No inequality forces a common divisor.
- (c) Siegel / determinant method: an auxiliary line of height <= S^2 through any two points is
  trivial. Forcing height < N from |A| large is exactly Pk. No auxiliary-curve argument found.
- (d) A finite-field shadow: mod p ≈ N^(3/2), A injects into P^2(F_p). But N^3 ≈ p^2 means
  EVERY F_p-line has a lift of length <~ N (Hermite). So "no short spanned line" is not visible
  mod p, and the concentration in INV is not forced by any mod-p pigeonhole.
Assessment:
- INV is well-defined and consistent with all examples: lattice extremizers are rigid (V1), and
  unions fail (V3).
- INV ⇒ Pk only partially: V2 covers single-plane sets except for p in the window
  [N^2/S, c N^(3/2)]. Pk ⇒ the TI ceiling n^(11/8) (Round 20).
- But I have no mechanism that converts "no two points on a low-height line" into concentration
  mod a single prime. (d) shows the relevant structure is invisible to any single modulus, which
  is why this looks hard. [INSTINCT] The most promising tool would be a geometry-of-numbers
  "successive minima for sets" (e.g. a Davenport–Heilbronn / Schmidt subspace-style statement in
  ∧^2 Z^3), not additive combinatorics.

## Round 23: second attempt at INV / Pk (user: "have a try again")
[PROOF] (W1) The adelic reformulation: Pk is a PRODUCT-distance packing problem, S-free.
- For primitive a, a' with g = gcd(a × a'):
    |prim(a × a')| = |a| |a'| · sinθ(a, a') · Π_q |a × a'|_q
                   = H(a) H(a') · δ_A(a, a'),
  where δ_∞ = sinθ and δ_q = q^(-v_q(g)) is the q-adic projective distance.
- With all heights ≍ S, Pk's hypothesis is δ_A(a, a') >= ε := N/S^2 for all pairs. Its
  conclusion |A| <~ S^3/N^(3/2) is EXACTLY |A| <~ ε^(-3/2), independent of S.
- Benchmarks in this language:
  - archimedean-only packing (caps): ε^(-2), the cap bound;
  - one-prime packing (injective mod one q): ε^(-2);
  - mod-p lattice construction: ε^(-3/2) (p^(2/3)/S^2 = ε, |A| = S^3/p);
  - "volume" of an adelic ball {δ_A < ε} among height-S points: ≈ ε (the blocked set has SN of
    S^3 points). It is a hyperbolic region (Σ over gcd g of (ε g)^2·g^(-2)·...), so the naive
    packing count 1/ε is NOT an upper bound: δ_A has no triangle inequality, and lattices beat it.
- So Pk says: rational points of P^2 that are pairwise ε-far in the product (adelic) distance
  number <~ ε^(-3/2), and the extremizers are p-adic lattices (mod-p planes).
[observation] (W2) Analogy: multiplicative Diophantine approximation.
- Conditions on products of distances over several places are the hallmark of Littlewood-type
  problems. Lattices from number fields / p-adic structure are the extremizers there too
  (Cassels–Swinnerton-Dyer; mixed archimedean–p-adic: the p-adic Littlewood conjecture of de
  Mathan–Teulié, still open).
- [INSTINCT] This places INV/Pk in a notoriously hard family. The "inverse theorem" would be a
  rigidity statement for adelic packings, akin to the measure-rigidity side of Littlewood
  (Einsiedler–Katok–Lindenstrauss). This explains why no elementary mechanism works.
[PROOF] (W3) Toy versions are trivial, and why they don't transfer.
- Affine 2-D (B ⊂ [n]^2, all differences with primitive direction >= N): |prim(w)| <= |w| forces
  N-separation, so |B| <= n^2/N^2. This is tight (lattice {y ≡ αx mod p}, p ≈ N^2).
- Affine 3-D: the same, n^3/N^3. 1-D adelic (p-free part of differences >= T): T-separation,
  X/T, tight.
- In all toys the archimedean factor alone already gives the tight bound. In Pk it does not:
  the cap bound ε^(-2) is far from ε^(-3/2). The projective cross product splits the "distance"
  across places essentially.
[PROOF] (W4) Weaker consequences of Pk's hypothesis are too weak.
- Every spanned plane Π satisfies λ1(Π) >= covol(Π)/S >= N/S. So no short vector (height < N/S)
  is collinear (in P^2) with two points of A.
- But this weaker condition admits greedy sets of size S^2 T^(-2) (T = N/S), which exceed
  S^3/N^(3/2). Discarded.
[FAILED] (W5)
- Fourier / dual-tube reformulation (the lattice discs Γ_a ∩ ball(N) are pairwise disjoint ⇔
  closed geodesics of T^3 in directions a overlap minimally): this is Parseval-tautological, no
  information.
- Cap/chart reduction to "rational points with all segment directions of height >= N": faithful
  only modulo primes dividing the denominators, and those carry the essential same-denominator
  information. Not faithful.
- Multiscale caps: lossless at every scale (ρ cancels), so the induction is at a fixed point, the
  same phenomenon as the 7/5 cutting barrier.
Status: Pk/INV unproved. The new understanding is W1: Pk is an S-free adelic packing statement
|A| <~ ε^(-3/2) with lattice extremizers, in the Littlewood family (W2). A natural intermediate
target is the TWO-PLACE model (archimedean × Q_p only, ignoring other primes): is the packing
number of P^2(R) × P^2(Q_p) under δ_∞·δ_p >= ε also ε^(-3/2)? Not attempted further.

## Round 24: the two-place model, and Pk is FALSE (2026-12-24, user: "continue from the two place model")
[PROOF] (Z1) The two-place relaxation is not faithful.
- Condition: |a × a'| / p^(v_p(gcd)) >= N, i.e. the archimedean place plus one prime p.
- For every prime p >= S^2/N there is a set of size ≈ S^4/N^2 = ε^(-2) satisfying it.
- Construction: one random height-S point per 3ε-cap, then delete one point of each pair that
  collides mod p.
- Collision count: Σ_a #{a' : p | a × a'} <~ S^(9/2)/p + S^6/p^2. This uses a' mod Za ↔ w ∈ Γ_a,
  w ∈ pΓ_a, and Σ_a 1/λ1(Γ_a) <~ S^(5/2).
- So the bad pairs are <= |A|/2.
- (A model with prime set P needs Σ_{q∈P} min(Q^-2, q^-2) >~ Q^(-3/2), i.e. >~ ε^(-1/2) primes.)
  This became moot after Z4.

[PROOF] (Z4) THEOREM: the packing number is α(S, N) ≍ S^(3/2) for √S <= N <= c S^(5/4). Pk and INV are false.
Setup.
- p is a large prime. S = 2 p^(2/3). N = c1 p^(5/6) ≍ S^(5/4), with c1 a small absolute constant.
- Choose ℓ* with λ1(L) >= p^(2/3)/2 and λ1(Λ0) >= 0.3 p^(1/3). Both exclude < p^2/2 choices, and
  L is then well-rounded.
Step 1: pairs from distinct classes have prim in L.
- For a, a' ∈ Λ0 independent mod p, c := prim(a × a') lies in L (mod p it is ∝ ℓ*, and the gcd is
  prime to p).
- c ⊥ a, so if |c| < N then a lies on a "conflict plane" c^⊥ with c ∈ L, 0 < |c| < N.
- Call such an a BAD.
Step 2: the bad points are few.
- #bad <= Σ_{c∈L, |c|<N} #(Γ_c ∩ ball S), where Γ_c = c^⊥ ∩ Z^3 has covolume |c| and Γ_c ⊂ Λ0, so
  λ1(Γ_c) >= λ1(Λ0).
- This gives <~ Σ_c (1 + S p^(-1/3) + S^2/|c|) <~ N^3 S/p^(7/3) + S^2 N^2/p^2
  = O(p^(5/6)) + O(c1^2) p <= p/10.
Step 3: every class has a point.
- Each of the p + 1 classes x ∈ ℓ0 has a point of height <= S. Hermite gives v ∈ L_x with
  |v| <= 2^(1/6) p^(2/3) < p; take its primitive part.
- So at most p/10 classes have only bad points.
Conclusion.
- A := one GOOD point per remaining class. Then |A| >= 0.9p ≍ S^(3/2), heights <= S, and
  |prim(a × a')| >= N ≍ S^(5/4) for all pairs.
- This matches the LP upper bound S^(3/2) (and the cap bound S^4/N^2, which equals S^(3/2) at
  N = S^(5/4)).
[PROOF-sketch] (Z4') The case N >= S^(5/4).
- Take p ≍ N^2/S (then S <= p^(2/3)), all good points of Λ0 ∩ ball(S), and remove same-class
  pairs (T <~ (S^2/p)^3, as in P5).
- This gives α >~ S^4/N^2, so the cap bound is TIGHT.
- Result: α(S, N) ≍ min(S^(3/2), S^4/N^2) on the whole range √S <= N <= S^2/C.
WHAT WENT WRONG BEFORE.
- Round 20 Q3 used Turán with the AVERAGE bad degree. The bad pairs are concentrated on few points
  (conflict planes hold many chosen points), so deleting bad POINTS is far cheaper.
- Pk (Round 20), INV (Round 22) and the Littlewood speculation (W2) are therefore all false or moot.
- W1's identity is still true, but the adelic packing number is just the pigeonhole ε^(-2) for
  ε >= S^(-3/4).
- V2's "uncovered window" [N^2/S, cN^(3/2)] is exactly where Z4 lives.
- The slice construction (a = (p, x, y), (x, y) in a mod-P' lattice, P' > 2p) also gives
  min(S, S^4/N^2). It is subsumed.

[PROOF] (Z5) COROLLARY: balanced K22-free point–plane incidences in R^3 are Θ(n^(7/5)).
- Plug the normals A of Z4 into the TI construction (P4).
  - Points P = [0, K)^3 with K = N/2.
  - Planes {a·z = e}, for a ∈ A and e ∈ a·P.
- K22-free: two common points z, z' of planes with normals a, a' give z' - z ∈ Z prim(a × a'), of
  length >= N > √3 K. Contradiction.
- m = K^3 ≍ S^(15/4), n <= |A|·2SK ≍ S^(15/4), I = |A| K^3 ≍ S^(21/4) = n^(7/5).
- The upper bound is n^(7/5) (C5 / cutting + KST; FPSSZ with d = 3, t = 2).
- So P5's n^(11/8) is superseded, and the window [11/8, 7/5] is closed.
- [LIT check 2026-12-24]
  - Milojević–Sudakov–Tomon (2401.06670) say matching lower bounds for K_{s,s}-free
    point–hyperplane are known only for d = 2.
  - Sudakov–Tomon's (2207.13077) best d = 3 construction is (mn)^(7/10) = n^(7/5), but it needs
    LARGE s.
  - FPSSZ say tightness is known only for d1 = d2 = 2.
  - So Z5 (with s = 2) appears NEW, as of the 2024 literature. No post-2024 search hit.
[PROOF] (Z6) COROLLARY for the node.
- Invert at a point O off all the planes of Z5. This gives K22-free points vs spheres (all through
  O, with varying radii) with n^(7/5) incidences.
- C5's cutting argument applies verbatim to any 3-parameter sphere family. So the cutting + KST
  bound n^(7/5) is SHARP for sphere families in general.
- Hence any proof of the node's 4/3 MUST use the fixed radius. This upgrades the posted 7/5-barrier
  note (7353) from a heuristic to a theorem.
- No change to the node's truth status.

## Round 25: which 3-parameter sphere families reach 7/5? (autonomous run, 2026-12-24)
[PROOF] (D1) All Möbius-LINEAR families reach Θ(n^(7/5)) K22-free incidences.
- Möbius model: the sphere/plane Σ(c, r) ↔ Y = (1, c, |c|^2 - r^2) ∈ R^(1,4), with
  B(X, Y) = X0 Y4 + X4 Y0 - 2 x·y.
- A point x ↔ the null vector X = (1, x, |x|^2). Then x ∈ Σ ⟺ B(X, Y) = 0, and
  B(X, Y) = |x - c|^2 - r^2.
- A linear family is W_V = {Y : B(Y, V) = 0}, for a fixed V ≠ 0 (a 3-parameter family). The types
  are classified by the sign of B(V, V).
  - V null: spheres through a fixed point (V = ∞: planes). Inversion maps these to planes. 7/5 by
    Z5.
  - V spacelike: spheres orthogonal to a fixed real sphere. A Möbius map takes them to spheres
    orthogonal to a plane, i.e. centred on it. Paraboloid lift: (x, y, z) ↦ (x, y, x^2 + y^2 + z^2)
    (for z > 0) turns "sphere centred at (u, v, 0) with radius ρ" into the non-vertical plane
    w = 2ux + 2vy + ρ^2 - u^2 - v^2. Every non-vertical plane meeting {w > x^2 + y^2} arises.
    Move Z5's box into that region and rotate so that no plane is vertical: 7/5.
  - V timelike: spheres cutting a fixed sphere in great circles. Stereographically, these are the
    great 2-spheres of S^3, i.e. point–plane incidences in P^3 (central projection). 7/5.
- Upper bound: C5 (cutting + KST) holds for arbitrary spheres. So Θ(n^(7/5)) for every linear
  family.
[PROOF] (D2) The exact dichotomy inside "centres on a plane".
- Unit spheres centred on the plane z = 0 give Θ((mn)^(2/3)).
  - Upper bound: K1' (B on a plane).
  - Lower bound: take C on the upper hemisphere of |x| = 1/2. Then S(b) ∩ Σ = Σ ∩ (vertical plane),
    since x·b = (|b|^2 - 3/4)/2 with b horizontal, and every vertical plane arises (t ↦
    (t^2 - 3/4)/(2t) is onto R).
  - Vertical projection is injective on the hemisphere and sends these sections to lines, so an ST
    grid in the disc gives (mn)^(2/3).
- Spheres of ARBITRARY radius centred on z = 0 give Θ(n^(7/5)) (by D1).
- So within one natural sub-family, fixing the radius is EXACTLY what drops 7/5 to 4/3. This is
  rigorous in both directions.
- Hölder interpolation: with k allowed radii, <= C k^(1/3) (mn)^(2/3) + km + n. Whether this is sharp
  up to k ≈ n^(1/5) is open.
[PROOF-sketch] (D3) Lie-sphere picture: where unit spheres sit.
- Lie quadric: signature (4, 2) in P^5. Points form the section e_r^⊥, and incidence is Lie
  orthogonality (oriented contact).
- Every 3-parameter family here is a section w^⊥. The pair (points, family) is classified, up to Lie
  maps fixing the point section (= Möbius), by the pencil <e_r, w>.
  - w ⊥ e_r: the Möbius-linear families (D1), all 7/5.
  - w not ⊥ e_r: "contact-type" families: Euclidean unit spheres (a DEGENERATE pencil containing the
    null vector ∞ ⊥ e_r), horospheres = spheres tangent to a fixed plane (w null, B(w, e_r) ≠ 0),
    fixed-angle families, and fixed-radius spheres of H^3 / S^3.
- The node's conjecture is that the unit (degenerate-pencil) contact type drops to 4/3.
- [INSTINCT] Conjecture D3*: every contact-type family is O(n^(4/3+o(1))).
  - Evidence: in the planar analogue, unit circles and horocycles both have arithmetic constructions
    of only n^(1+o(1)) (Ford-circle / EHP type), while every linear family is ST-sharp.
- [observation] Fibring is not the whole story.
  - Horospheres DO have parallel classes (common ideal point).
  - But the paraboloid lift turns them into PENCILS rotating about {z = 0}, and the projective map
    that straightens pencils (x, y, z) ↦ (x/z, y/z, 1/z, |p|^2/z) puts the points on a quadric
    (sparse lattice points). A count shows the Z5 mechanism then gives only I ≈ n.
  - So "dense points AND parallel classes" is what Z5 needs. Unit spheres have neither (Ob1).

## Round 26: barriers and the straightening dichotomy (autonomous run, 2026-12-24)
Summary:
- D4: p1085 implies a new planar multi-distance bound.
- D8: Zahl's paraboloid metric gives K22-free 7/5.
- D9: slabs via Székely, and partitioning cannot bootstrap.
- D10/D13: straightenable ⟺ linear ⟺ "3 points ⇒ 1 sphere"; Z5 transfers exactly to these.
- D12: concurrent-extremal slabs are impossible.
- Zahl's rich-circle method gives nothing in the K22-free regime.
- The node remains open. The best-supported picture is D3**: the node is the "3 points ⇒ 2 spheres" analogue
  of the planar UDC.
[PROOF] (D4) p1085's conjecture implies a NEW planar multi-distance bound (difficulty transfer).
- Setup: P ⊂ R^2 with |P| = n, δ > 0, an integer l with lδ < 1, and ρ_j := sqrt(1 - j^2 δ^2).
- Q := P × {δ, 2δ, ..., lδ} ⊂ R^3, so |Q| = nl.
- (p, iδ), (p', i'δ) are at unit distance ⟺ |p - p'| = ρ_{|i - i'|}. So
    f_3(nl) >= #unit pairs of Q >= Σ_{j=1}^{l-1} (l - j) u_{ρ_j}(P).
- If f_3(N) <= C N^(4/3) loglog N (the p1085 target), then
    (MD)  Σ_{1<=j<l/2} u_{ρ_j}(P) <= 2C n^(4/3) l^(1/3) loglog(nl).
- Known planar bounds for the total multiplicity of l given distances:
  - [WRONG, see correction below] n^(4/3) l^(2/3) (point–circle incidences). The correct known bound is
    n^(4/3) l (Székely), and also ATT/STT.
  - n^(3/2) l^(1/2) (log n)^(1/2) (Cauchy–Schwarz + Guth–Katz Σ a_k^2 <~ n^3 log n).
  - MD beats these.
- So any proof of p1085 must also prove a planar multi-distance bound that is currently unknown.
  - [LIT: not exhaustively checked; arXiv 2505.04283 cites only SST n^(4/3) and Guth–Katz Σ a^2.]
  - !! CORRECTION 2026-12-24 [LIT, read]: the comparison "known n^(4/3) l^(2/3)" above was WRONG. That would need
    a point–circle bound of (mn)^(2/3) for arbitrary radii, which is open.
    - Known (Solymosi–Tardos–Tóth, DCG 28 (2002), Cor. 3) for the k most frequent distances:
      f_n(k) = O(min(n^(4/3) k, n^(10/7) k^(5/7) [Akutsu–Tamaki–Tokuyama], n^(1.4571) k^(0.6286), n^2)), plus
      Guth–Katz n^(3/2) k^(1/2) (log n)^(1/2).
    - MD's n^(4/3) l^(1/3) beats all of these. At l = n^(1/3), MD gives n^(14/9) vs n^(5/3) for the others, a
      gap of n^(1/9).
    - The grid (top-l multiplicities ≈ n^(1+o(1)) each, for l <= √n) shows MD would be sharp at l = √n.
    - The natural conjecture f_n(k) <~ n^(1+o(1)) k (k <= √n) would imply MD. So MD sits strictly between
      the known bounds and the conjecture. D4 stands.
- Consistency checks.
  - The grid (1/Q)Z^2 with δ = 1/Q gives Σ ≈ n·l and saturates MD exactly at l = √n. This is EHP.
  - For two-line / collinear sub-configurations the count is #{(a, d): a + d ∈ P2} with
    D = {sqrt(1 - h^2 - j^2 δ^2)} concave. ST for translates of a convex set gives exactly
    n^(4/3) l^(1/3). So MD is the natural "convexity" exponent and is plausible.
- (For the K22-free node itself, D4 says nothing directly: slice products contain K22s.)
[FAILED / re-derived obstruction] (D5) Products with the planar number-field disproof.
- Idea: take P from the CM-field construction (2605.20695), which gives n^(1+δ) for EVERY radius
  |σ1(w0)| with w0 ∈ O_K "balanced". Then Q = P × heights would give l^2 n^(1+δ), i.e. N^(4/3 + 2δ/3)
  if l ≈ √n.
- Kill: heights t ∈ O_{K+} with differences d need w0 w0bar = 1 - d^2 exactly in K+. With
  K = K+(i) that is a^2 + b^2 + d^2 = 1 over O_{K+} with ALL conjugates on the unit sphere: a
  definite ternary form, so the solution count is governed by the mass formula / L(1, χ) and not
  by units.
- That is exactly Sawin's ternary obstruction (§LIT above). The naive l ≈ √n was wrong. Recorded
  so nobody retries it.
[observation] (D6) 4/3 is the random-deletion exponent.
- For any "pseudo-random" unit-distance graph (EHP; the arithmetic H^3 horosphere orbit graphs, where
  each pair is covered about once), deleting C4s randomly gives about m^(4/3).
- Beating 4/3 needs an ALGEBRAIC K22-free mechanism, like the fibred mod-p lattice of Z5.
- [INSTINCT] For unit spheres Ob1 removes fibring. So the node's 4/3 = "no algebraic C4-free
  structure is available". This is the heuristic content of the node.
[PROOF, trivial] (D7) Lattice configurations with small modulus.
- If B, C ⊂ M^(-1/2) Z^3 and M <= n^(2/3), then |R| <= n r_3(M) <~ n^(4/3) loglog n (GRH, a
  theorem here). So only sparse lattice sets (M > n^(2/3)) are open, and there the lattice is
  finer than the point spacing (no arithmetic leverage).

[PROOF] (D8) Euclidean-ness is essential: a strictly convex, positively curved norm with K22-free unit-distance
relations of size Θ(n^(7/5)). (3-D analogue of Valtr's planar strictly convex norm with n^(4/3) unit distances.
[LIT from memory, Valtr 2005, unchecked].)
- Lens K = {(w, z) ∈ R^2 × R : -1 + |w|^2 <= z <= 1 - |w|^2}. It is centrally symmetric and strictly convex.
  Its unit sphere contains the lower paraboloid cap z = -1 + |w|^2 (|w| < 1). The ridge |w| = 1 can be smoothed
  away from |w| <= 1/2 to make the norm smooth with positive curvature.
- If c - b = (Δw, Δz) with Δz = -1 + |Δw|^2 and |Δw| < 1, then ||c - b||_K = 1. Expanding,
    z_c - |w_c|^2 = -2 w_b·w_c + (z_b + |w_b|^2 - 1).
  So c ↦ (w_c, z_c - |w_c|^2) and b ↦ the plane t = -2 w_b·w + e_b is a bijection between points/centres
  and points/non-vertical planes that preserves incidences.
- Take Z5's configuration and rotate it so that no plane is vertical. Apply (w, t) ↦ (λw, λ^2 t), which maps
  planes to planes and scales normals by λ. For small λ every incident pair then has |w_c - w_b| < 1 (cap
  condition).
- The transported relation R is K22-free with Θ(n^(7/5)) pairs. The upper bound n^(7/5) holds by cutting + KST
  for translates of any fixed semi-algebraic surface.
- Consequence: the node's 4/3 (if true) cannot follow from strict convexity, positive curvature or
  translation-invariance of the unit sphere alone. It must use the EUCLIDEAN quadratic structure:
  |c - b|^2 = 1 is quadratic in BOTH c and b, whereas the paraboloid is linear in z_c - z_b. This is exactly
  Ob1: the paraboloid lift fibres paraboloid translates into parallel classes but not spheres.
- Generalization: works for ANY norm whose unit sphere contains an open piece of an elliptic paraboloid. So the
  dividing line is 4th-order / global geometry: sphere pieces are conjecturally 4/3, paraboloid pieces give
  7/5. This matches D3: planes and unit spheres share the Lie pencil <e_r, ∞>.
- [LIT checked 2026-12-24] Greilhuber–Schildkraut–Tidor (2410.07557) have no K22-free/7/5 result.
- !! PRIOR ART (read 2026-12-24): Zahl, "Breaking the 3/2 barrier" (1706.05118v3), Example 1.1 uses EXACTLY this
  metric, d*(x, y) = |Δw|^2 + |Δx3| (unit ball x3^2 <= (1 - |w|^2)^2). There it gives Ω(n^(3/2)) full unit
  distances via the grid A × A × B, to show 3/2 cannot be beaten without Euclidean structure.
  - Zahl's stated key Euclidean property: circles of radius r < 1 ↔ pairs of unit spheres with centres < 1 apart
    (1-1), whereas paraboloid translates share curves. That is the same insight as D10's "3 points ⇒ 2 spheres".
  - So D8's metric is NOT new. What is new is only the K22-FREE 7/5 statement (via Z5). The side remark below
    (K_{n,n}, so n^2 full unit distances for d*) sharpens Zahl's Ω(n^(3/2)); I checked it directly. Credit Zahl if
    posted.
  - Zahl's mechanism for the full problem: Lemma 6.1 reduces to I(Q, C0) with C0 = {S_p ∩ S_q : p, q in the same
    cell}. In the K22-FREE setting every such circle carries <= 1 centre, so that reduction gives only
    m^2/D^3 + nD^2, i.e. 7/5 again. Zahl's improvement exploits RICH circles, which K22-freeness forbids. So his
    method gives nothing beyond 7/5 for the node. [PROOF of the reduction count; INSTINCT that no variant helps]
- Side remark: for this norm the FULL unit-distance count is Θ(n^2). The translates by (0, s, -s^2) of the
  cap all contain the parabola {(t, 0, t^2 - 1)}, so n points on it and n centres give K_{n,n}.

[PROOF, easy] (D9) Slab / pancake cases via Székely, and why partitioning cannot self-improve.
- Points C on one plane π (or one sphere) and B arbitrary: each S(b) ∩ π is a circle. K22-free ⇒ two circles
  share <= 1 point of C ⇒ the "consecutive points along circles" drawing is a SIMPLE graph. Two circles cross
  <= 2 times, so the crossing lemma gives I <= 4(mn)^(2/3) + 4m + n.
- C on l planes/spheres: I <= 4 l^(1/3) (mn)^(2/3) + 4m + ln (Hölder). Dually the same holds for B, which is
  K1'. So "pancake" configurations are fine up to l <= n^o(1).
- Partition instability: with degree-D polynomial partitioning, a node-type bound (mn)^(2/3) in each cell sums
  to D^3 (m/D^3 · n/D)^(2/3) = D^(1/3) (mn)^(2/3). A sphere meets D^2 of the D^3 cells, so cell incidences are
  NOT reduced. Hence the node cannot be bootstrapped from a "small cells" case. Using KST in cells gives 7/5 at
  D = n^(1/5), where cells sit exactly at n' = m'^2 (the KST-trivial regime, each sphere has O(1) points).
  - So the whole difficulty is cells with n' ≈ m'^(5/3)..m'^2 at scale D ≈ n^(1/6)..n^(1/5).

[PROOF] (D10) The straightening principle, and why unit spheres are not straightenable.
- Lemma (affine placement). Let Ω ⊂ R^3 be open and U an open set of planes, each meeting Ω. Then some affine
  image of Z5's configuration has all points in Ω and all planes in U.
  - Proof:
    1. Pick x0 ∈ Ω and π0 ∈ U through x0, with coordinates so that π0 = {z3 = 0} and the normal is e3.
    2. Rotate Z5 generically so that every normal has a3 ≠ 0.
    3. Apply T(z) = x0 + λ diag(1, 1, μ) z. A plane a·z = e maps to a plane with normal ∝ (a1, a2, a3/μ),
       which tends to e3 as μ → 0, through a point near x0 as λ → 0.
    4. Finitely many planes, and U is open. ∎
- Transfer principle. Let F be a 3-parameter family of surfaces and φ: Ω → Ω' a diffeomorphism. Suppose φ maps
  each F-surface ∩ Ω into a plane, distinct surfaces go to distinct planes, and the image set of planes contains
  an open set. Then K22-free point–F incidences reach Θ(n^(7/5)). (Pull Z5 back via the Lemma; the upper bound
  is cutting + KST for a semi-algebraic F.)
  - Instances: planes; spheres through a point (inversion); D1's linear families; D8's paraboloid translates
    (φ(w, z) = (w, z - |w|^2)).
  - Algebraic form: F lies in a 3-dimensional (homaloidal) linear system of surfaces. Unit-sphere equations span
    {a|x|^2 + c·x + d}, which is projectively 4-dimensional. So no birational map straightens them, and the
    3-dimensional linear subsystems of spheres are exactly D1's.
- Non-straightenability of unit spheres (no smoothness or algebraicity of φ needed).
  - Suppose φ: Ω → Ω' is injective and continuous and maps every unit sphere meeting Ω into a plane, distinct
    spheres to distinct planes.
  - Take three non-collinear points of Ω with circumradius < 1, e.g. any small non-degenerate triangle. They lie
    on exactly two unit spheres. Their images lie on two distinct planes, hence are collinear.
  - Precisely:
    1. Take a ball B ⊂ Ω of diameter δ < 1/2 and p ≠ q in B.
    2. For x ∈ W := {x ∈ B : dist(x, line pq) > δ^2/2} we have R(p, q, x) = |qx||xp| / (2 dist(x, pq)) < 1.
    3. So φ(x) lies on the line L through φ(p) ≠ φ(q).
    4. W contains an open ball W0, and φ|W0 is an injective continuous map into L ≅ R. Its image is a
       non-degenerate interval. Pick x0 whose image is not an endpoint.
    5. Then W0 \ {x0} is connected, but its image (an interval minus an interior point) is not. Contradiction. ∎
  - Planes, by contrast, have "3 non-collinear points ⇒ exactly 1 surface". The local invariant is
    #F-surfaces through 3 generic points: planes/paraboloid translates give 1, unit spheres give 2.
[PROOF of the specific obstruction; INSTINCT beyond it] (D12) Can slabs reach 7/5?
- D9 allows I <= 4 l^(1/3) (mn)^(2/3) for C on l parallel planes. At l = n^(1/5) and m = n this is n^(7/5), so
  slab configurations are NOT excluded by D9. Tightness needs EVERY slice π_j (with m/l points, n circles
  S(b) ∩ π_j) to be ST-extremal for point–circle with the SAME centres b.
- The only known ST-extremal point–circle families [LIT from memory; STT 2002 p.640 remarks that higher counts
  occur "in highly symmetric configurations only"] are Möbius images of line configurations. Every Möbius image
  of a family of lines is a family of circles through a common point (the image of ∞), i.e. circles through a
  common point O_j ∈ π_j. If slice j uses that, then O_j ∈ S(b) for all (or a positive fraction of) b. With
  l >= 3 slices, the centres b lie on S(O_1) ∩ S(O_2) ∩ S(O_3), at most 2 points (three distinct unit spheres
  meet in <= 2 points, collinear centres included). Contradiction.
  - Fractional version: let B_j = {b : O_j ∈ S(b)} with |B_j| = f_j n. Centres lying in >= 3 of the B_j number
    <= 2 C(l, 3), since each triple of slices shares <= 2. So Σ_j |B_j| <= 2n + l·2C(l, 3), i.e.
    Σ_j f_j <= 2 + l^4/(3n) = O(1) for l <= n^(1/4).
  - Hence only O(1) slices' worth of "concurrent" extremality is available. [PROOF for this mechanism]
- (D14) [PROOF in the uniform model] Many hubs do not help either.
  - Model: hubs H; slice-wise ST grids around each hub (points partitioned, m_O = m/|H|); every sphere passes
    through h hubs, so n_O = nh/|H|. Any 3 hubs lie on <= 2 unit spheres, so n C(h, 3) <= 2 C(|H|, 3), i.e.
    |H| >~ n^(1/3) h.
  - ST term: Σ_O (m_O n_O)^(2/3) = h^(2/3) n^(4/3) |H|^(-1/3) (m = n) <~ h^(1/3) n^(4/3 - 1/9).
  - ST regime n_O <= m_O^2 means h|H| <= n, so h <= n^(1/3). Hence the ST term is <~ n^(4/3). EXACTLY the node's
    exponent!
  - Outside the ST regime each sphere has O(1) points per hub, and this is plain KST (no gain over 3/2/7/5
    heuristics). So hub (Möbius-of-lines) mechanisms are capped at n^(4/3), which is good evidence for the node's
    sharpness at 4/3 (the EHP lattice also gives 4/3).
- Lift per slice: circles in π_j ↔ planes in (x, y, s = x^2 + y^2) with points ON the paraboloid. The slice-j
  plane of b is the base plane of b shifted by 2 h_j b_z - h_j^2. So a slab construction is l simultaneous
  point–plane configurations on the paraboloid with a common normal set and offsets moving linearly in h_j.
  [INSTINCT] Lattice points on the paraboloid give only n^(o(1)) per circle (r_2), so no lattice mechanism helps
  either. Slabs are probably capped near n^(4/3) l^(o(1)).

[PROOF] (D13) The dichotomy for quadric sphere families: straightenable ⟺ linear.
- Setup: a 3-parameter sphere family F is cut out of Möbius sphere-space P^4 (vectors σ ∈ R^(1,4)) by ONE
  homogeneous equation. Either it is linear, <σ, V> = 0 (D1), or quadratic of fixed-angle type,
  <σ, P>^2 = c <σ, σ>. The quadratic type covers unit radius (P = ∞), fixed angle with a plane/sphere (P
  spacelike; this includes horospheres and the κ-families below), and fixed radius in S^3 or H^3.
- Spheres through three non-collinear points x1, x2, x3 form the pencil {σ0 + t σ1} of spheres containing their
  circumcircle.
  - Linear F: one linear equation in t ⇒ exactly 1 member (generically). By D1, F is straightenable and
    reaches 7/5.
  - Quadratic F: a quadratic in t ⇒ <= 2 members, and exactly 2 on a non-empty open set of triples. Example: a
    small triangle and unit spheres. For fixed angle θ ≠ 90° with a plane, take a small circle above the plane:
    two spheres through it meet the plane at angle θ. Then D10's argument shows F is NOT straightenable on any
    open set.
    - !! CORRECTION (2026-12-24, recomputed): the circle must be NON-horizontal.
      - Horizontal circle (centre (0, 0, h), radius ρ): spheres through it have centre (0, 0, h + t). With the
        ORIENTED angle condition (h + t)/R = κ, the quadratic (1 - κ^2) t^2 + 2ht + h^2 - κ^2 ρ^2 = 0 has only one
        root with the right sign. For horospheres (κ = 1) it is linear, so there is exactly 1 member.
      - Vertical circle (in the plane x = 0, centre (0, 0, h), radius ρ < h/κ): centres (s, 0, h) and
        R^2 = ρ^2 + s^2, so h/R = κ gives s = ±sqrt(h^2/κ^2 - ρ^2), i.e. 2 members with the correct orientation.
        This includes horospheres (κ = 1, s = ±sqrt(h^2 - ρ^2)).
      - Distinct real roots form an open condition, so 2 members hold on an open set of triples and the
        conclusion stands.
- So among sphere families: straightenable ⟺ linear ⟺ "3 points ⇒ 1 sphere". Z5 transfers exactly to these.
- Concrete leaf-function view (κ-families: centre (a, κr), radius r, 0 < κ < 1).
  - Each a gives a FOLIATION by the nested spheres r ↦ σ(a, r): (1 - κ^2) r^2 + 2κzr = |y - a|^2 + z^2 has
    exactly one positive root. So "parallel classes" exist for every a ∈ R^2.
  - But the leaf function r_a(x) is the algebraic root (-κz + sqrt(κ^2 z^2 + (1-κ^2)(|y-a|^2 + z^2)))/(1-κ^2),
    not polynomial.
  - For κ = 0 it is r_a^2 = |y - a|^2 + z^2: integer-valued on Z^3. That is why D1's lattice fibring works.
  - For κ = 1 (horospheres) it is (|y - a|^2 + z^2)/(2z): leaves carry only r_2-many lattice points.
  - So "foliations exist" is not enough. Z5 needs leaf functions that are simultaneously linearizable, which is
    straightenability.
- Refined conjecture D3** [INSTINCT]: a quadric (non-straightenable) sphere family has K22-free incidences
  n^(4/3 + o(1)). The node is the case P = ∞ (unit radius).

[INSTINCT] (D11) Exact analogy with the planar unit-distance problem.
- Planar: lines (2 points ⇒ 1 curve) are ST-tight n^(4/3). Parabola translates are too (Valtr's strictly convex
  norm puts parabola arcs on the unit circle). Unit circles (2 points ⇒ 2 curves) were conjectured n^(1+o(1)).
  !! CORRECTION: that conjecture is DISPROVED (2026). The number-field counterexample, digested in Alon–Bloom–
  Gowers–Litt–Sawin–Shankar–Tsimerman–Wang–Wood 2605.20695, gives n^(1+δ). See D5 / Sawin's ternary
  obstruction for why it does not lift to 3-D directly. So the planar analogy only says "unit < lines, exponent
  unknown". For the node it suggests "unit spheres < planes (7/5)", not specifically 4/3. The node's 4/3 rests on
  the 3-D lattice being optimal, which D5's ternary obstruction supports but does not prove.
  - Spherical sanity check: on S^2 of radius 1/√2, unit chord = 90°, so the unit circles are GREAT circles (a
    linear family) and n^(4/3) is attained. This fits D13: linear ⇒ ST-tight.
- 3-D K22-free: planes and paraboloid translates (3 points ⇒ 1 surface) are 7/5-tight (Z5, D8). Unit spheres
  (3 points ⇒ 2 surfaces) are conjecturally 4/3.
- So D8 is exactly the 3-D Valtr construction, and the node is the "triples" analogue of the planar UDC. This
  supports the D4 assessment that the node is at least as deep as planar unit-distance improvements.

## Round 27: where exactly K22-freeness bites (autonomous run, 2026-12-24, continued)
Summary:
- D15 [PROOF]: in the plane K22-free costs a factor 4, so the planar analogue of the node is false.
- D16/D17 [HEURISTIC]: arithmetic horosphere and Cayley-box constructions cap at 4/3 (a systematic version of
  Sawin's remark).
- D18: the open scale range [n^(1/6), n^(1/5)] is exactly where curvature is invisible.
- D19: the node's sibling is Wolff's circle tangency (light-cone translates), conjectured 4/3; Maldague–Ortiz
  handle the well-spaced case there.
- The D13 example was corrected.
- Polished write-up: writeup-straightening-barriers.md.
- [LIT check] No paper found on C4/K22-free unit distances in R^3 (searches 2026-12-24; not exhaustive).
- D20: the Maldague–Ortiz method gives C4-free well-spaced circle tangencies <~ N^(61/45+ε) (< 7/5). It does NOT
  transfer: the node is a two-slice restriction and spheres are unruled.
- D21 [PROOF]: an elementary cube-cluster proof of 7/5 for spread-out B, C, plus its near-design equality
  structure. Local arguments are capped at 7/5, so a global algebraic argument is needed.
[PROOF] (D15) In the PLANE, K22-freeness costs only a factor 4. So the planar analogue of the node is FALSE.
- Claim: let R ⊆ B × C be any set of unit pairs in R^2. Then R contains a K22-free subrelation of size >= |R|/2.
  Hence (random split P = B ⊔ C, another factor 2) max K22-free planar unit relations >= u(n)/4 >= n^(1+δ)
  (by the 2026 disproof, 2605.20695 / Sawin 2605.20579).
- Proof:
  1. Let U' := {e^(iθ) : 0 <= θ < π}, so U' ∩ (-U') = ∅ and S^1 = U' ⊔ (-U'). One of R+ := {(b, c) ∈ R : c - b ∈ U'}
     and R- has >= |R|/2 pairs. By symmetry take R+.
  2. Suppose b1 ≠ b2, c1 ≠ c2 with all four pairs in R+. Put u1 = c1 - b1, u2 = c1 - b2, u3 = c2 - b2, u4 = c2 - b1,
     all in U'. Then u1 + u3 = u2 + u4 =: s.
  3. If s = 0 then u3 = -u1 ∈ U' ∩ (-U') = ∅. Contradiction.
  4. If s ≠ 0, every unit u with |s - u| = 1 lies in S^1 ∩ (s + S^1), which has <= 2 points.
     - If u1 = u3, that set is {s/2}, so u2 = u1 and b1 = b2. Contradiction.
     - Otherwise {u1, u3} is that set, so u2 ∈ {u1, u3}: u2 = u1 gives b1 = b2, and u2 = u3 gives c1 = c2.
       Contradiction. ∎
- Geometric content: "a parallelogram inscribed in a circle is a rectangle", and rectangles are killed by
  orienting edges.
- 3-D contrast (exact): the same computation shows that the K22s of an oriented relation in R^3 are exactly the
  SKEW RHOMBI with u1, u2, u3, u4 on ONE circle Γ_s = {u ∈ S^2 : u·s = |s|^2/2}, where {u1, u3} and {u2, u4} are
  two pairs of points antipodal about s/2. No orientation removes them, since Γ_s carries a 1-parameter family of
  antipodal pairs.
- Consequences:
  - For Cayley-type constructions R = {(x, x + u) : u ∈ U} ∩ (B × C), K22-free ⟺ U is a Sidon set (B_2) on S^2
    (plus U ∩ -U = ∅). In the plane EVERY U ⊂ S^1 is Sidon. So the node's 4/3 cannot come from K22-freeness alone;
    it is the 3-D phenomenon "S^2 has additive quadruples", which is exactly why K2 needed Sidon subsets of
    lattice spheres.
  - This sharpens D11: in 2-D, K22-free = all unit distances (n^(1+δ)); in 3-D, the node conjectures that
    K22-free sits at the EHP exponent 4/3, while full unit distances lie somewhere in [4/3 + loglog, 1.4975].
[HEURISTIC count, INSTINCT-level] (D16) Arithmetic horosphere configurations stay below 4/3 (consistent with D3**).
- Points: the orbit Γ·j ∩ B_T of PSL_2(Z[i]) in H^3, n ≈ e^(2T). Horospheres: those based at cusps. Pairs on a
  common cusp horosphere ↔ unipotent γ with γx ∈ B_T, about X^(2+o(1)) = n^(1/2+o(1)) of them (X = e^(T/2),
  solutions of a^2 = -bc in Z[i]).
- Each pair lies on O(1) cusp horospheres (y = γx = γ'x ⇒ γ^(-1)γ' ∈ Stab(x), which is finite), so it is K22-free
  up to bounded multiplicity.
- Lattice covolume count: through x, about A horospheres have Γ_ξ-covolume <= A, and each holds about n^(1/2)/A
  points of B_T. So N_k (k-rich horospheres) ≈ n^(3/2)/k^2 and I ≈ m^(3/4) N^(1/2).
- That is below (mN)^(2/3) for N >= m^(1/2), giving n^(5/4) when balanced. The plain construction (C on a
  horizontal plane, Möbius image of an ST grid) gives n^(4/3).
- So the natural arithmetic object for the horosphere family behaves like EHP for unit spheres: no
  number-theoretic gain past 4/3. This supports D3** for another member of the quadratic type.
[HEURISTIC, a systematic form of Sawin's remark in 2605.20695; not new in substance] (D17) Dimension count for
dense "Cayley-box" constructions.
- Setup: any construction X = Γ ∩ box, U = unit vectors of Γ, with Γ = π(Z^r) ⊂ V^3 and V the Q-span of the
  coordinates (dim v, so r <= 3v).
- The unit equation |πx|^2 = 1 splits into w >= v rational quadratic equations, where w = dim_Q(V·V). The
  circle-method main term is |U| ≈ L^(r - 2w) <= L^(r/3) = |X|^(1/3).
- Equality holds only for Γ ≈ O_K^3, K a field (v = w, r = 3v). This is exactly EHP: |R| ≈ n^(4/3).
- In the plane the same count gives main term L^0, and the 2026 disproof gets its n^δ ENTIRELY from local
  densities (ideal counts in a tower). In 3-D any gain past 4/3 must likewise come from the local densities of a
  ternary form over K. By Siegel's mass formula those are L(1, χ)-sized, against a discriminant penalty, which is
  Sawin's obstruction.
- So among dense Cayley constructions, 4/3 is the generic ceiling. The node is the claim that NON-dense
  configurations (where X is sparse in Γ) cannot do better either. D7 already handles the dense rational case
  rigorously.
[HEURISTIC, scale computation is exact] (D18) The open regime is exactly where curvature is invisible.
- Homogeneous configuration in [0,1]^3, point spacing n^(-1/3). At partition degree D, cells have diameter
  ρ = 1/D, and a unit-sphere cap deviates from its tangent plane by about ρ^2 = D^(-2) across a cell.
- This deviation is below the point spacing n^(-1/3) exactly when D > n^(1/6).
- D9 located the whole open difficulty at D ∈ [n^(1/6), n^(1/5)]. So the open regime is EXACTLY the range of
  scales where, at the resolution of the point set, unit-sphere caps are indistinguishable from planes. And
  planes reach 7/5 (Z5).
- Consequence [INSTINCT]: any argument that only uses δ-discretized (metric) information at δ ≈ spacing cannot
  beat 7/5. A proof of 4/3 must use EXACT algebraic incidence inside cells of diameter n^(-1/5)..n^(-1/6). This
  matches Theorem B (non-straightenability is algebraic/topological, not metric) and D7 (arithmetic sees
  curvature: a lattice box of side K meets any sphere in <= K^(1+o(1)) points, whereas planes can carry K^2/|a|).
[PROOF of the dictionary; LIT checked 2026-12-24] (D19) "Translates of a quadric in R^3": the node's sibling is Wolff's
circle-tangency problem.
- Dictionary.
  - An oriented circle (centre c, signed radius r) ↔ the point (c, r) ∈ R^(2,1).
  - Oriented internal tangency |c - c'| = |r - r'| ⟺ (c', r') lies on the light cone translated to (c, r) ⟺ the two
    points lie on a common LIGHT RAY.
  - So circle tangency = points vs translates of the light cone in R^3. The node = points vs translates of the
    sphere. D8 = points vs translates of the paraboloid.
- Counts of surfaces through 3 generic points:
  - paraboloid translates: 1, straightenable, 7/5 (D8 / Theorem D);
  - sphere translates: 2, the node;
  - light-cone translates: 2 (the vertex v satisfies two linear equations and one quadric; Apollonius: 2 oriented
    circles are tangent to 3 given ones).
- [LIT] Literature on the cone case:
  - Ellenberg–Solymosi–Zahl (1509.05821): O(n^(3/2)) tangency points.
  - Lattice constructions give n^(4/3), and O(N^(4/3)) is the expected truth (Maldague–Ortiz 2504.14118 call it
    "sharp conjectured").
  - Maldague–Ortiz break 3/2 for WELL-SPACED circles: N^(25/18 + ε) internal tangencies, via refined decoupling for
    the light cone in R^3 plus a stopping-time argument.
- So for the light-cone member of the "3 points ⇒ 2" class, the community conjecture is exactly 4/3, even for
  full tangency counts. This is outside support for D3** and for the node's 4/3, and the planar (Wolff) version is
  attackable with real tools (light rays are real lines; decoupling).
- Possible route (open, [INSTINCT]): a "well-spaced node". If B and C are both n^(-1/3)-separated in [0,1]^3, a
  Maldague–Ortiz-type argument with decoupling for the cone in R^(3,1) (unit pairs = light rays from time 0 to
  time 1) might break 7/5.
  - Caveat from D18: at critical cells the configuration looks like well-spaced points vs planes that are
    direction-OVERDENSE by D^2 and offset-sparse. Z5's planes are the opposite (direction-sparse, offset-dense), so
    Z5 is not an obstruction to the well-spaced version.
  - Quick lattice check: with BOTH points and planes well-spaced, the Z4 packing gives only K22-free n^(11/9) for
    grid points (S = K^(4/3) is needed for n^(2/3) directions with |prim(a × a')| >= K).
- Also (twistor form): unit pairs in R^3 ↔ light rays in R^(3,1) between the slices t = 0 and t = 1 ↔ pairs of
  INTERSECTING twistor lines in CP^3. Each light ray meets each slice once, so intersections are simple. With the
  complex Guth–Katz/Kollár 2-rich bound (when no plane or regulus holds more than about √n lines; here, planes and
  reguli contain O(1) of them) this recovers u_3 = O(n^(3/2)) (KMSS). [sketch; I did not check whether this
  derivation is in the literature]
[LIT read 2026-12-24 + PROOF of a small corollary] (D20) What the Maldague–Ortiz method gives, and why it does not
transfer to the node directly.
- Their structure (2504.14118, proof of Thm 2.3):
  1. Cover all tangency sites by a maximal pairwise-incomparable family of 2-rich 1 × N^(-1/3) × N^(-2/3)
     lightplanks.
  2. Pigeonhole |X ∩ P| ~ μ.
  3. Apply a GENERAL bound to the μ circles of each plank (Wolff/ESZ μ^(3/2)).
  4. Use their Thm 1.2: μ^(4/3) |P_μ| <~ N^(4/3 + ε) (sharp, proved by refined cone decoupling plus a stopping
     time).
  5. Well-spacing gives μ <~ N^(1/3).
- Corollary [PROOF modulo their covering step]. For well-spaced X with no three circles tangent at a point, every
  C4-free set of internal tangencies has size <~ N^(61/45 + ε) (61/45 ≈ 1.356 < 7/5 = 1.4).
  - Proof: replace the per-plank bound μ^(3/2) by the K22-free cutting bound <~ μ^(7/5 + ε) for points vs
    light-cone translates (a 3-parameter family of degree-2 surfaces, C5 argument). A C4-free graph has a K22-free
    bipartite double cover.
  - Then the sum is <~ μ^(7/5 - 4/3) N^(4/3) <= N^(4/3 + 1/45).
  - So for the light-cone member of the "3 ⇒ 2" class, the 7/5 barrier IS broken for well-spaced sets. (Even the
    full count 25/18 is already below 7/5.)
- Why this does not carry over to the node:
  - (a) The method's "planks" come from the cone being RULED: tangency means a common light ray, which is a line.
    Unit spheres are not ruled over R. The twistor lines of D19 are complex.
  - (b) The node is the TWO-SLICE restriction of the 3-D sphere-tangency problem. Points are spheres of radius 0
    and centres carry radius 1, so in (centre, radius)-space R^(3,1) the configuration lies on the two
    hyperplanes r = 0 and r = 1. It is never well-spaced in the M–O sense.
  - Likewise, the PLANAR unit-distance problem is the two-slice restriction of Wolff's problem. There the
    restriction is exactly where arithmetic wins (n^(1+δ) vs the well-spaced 25/18 regime).
  - (c) Requiring B and C to be well-spaced in R^3 instead (a "well-spaced node") is a different hypothesis. In
    cells at the critical scale the caps become paraboloid translates (straightenable, D8), so the per-cell
    problem is the 7/5-sharp one. Any gain would have to come from a rich-cap counting theorem (an analogue of
    their Thm 1.2 for √δ-caps of unit spheres), and I have no candidate for it.
- Ladder (for orientation):
  - Wolff = oriented circle tangency = light-cone translates in R^3 = intersecting lines of a linear complex
    (Lie line–sphere correspondence). Conjectured 4/3; ESZ 3/2; well-spaced 25/18.
  - Its two-slice restriction is planar unit distances: n^(1+δ), and K22-free costs only a factor 4 (D15).
  - The 3-D sphere-tangency problem (spheres = points of R^(3,1)) has the node as its two-slice restriction. In
    3-D the two-slice restriction is believed NOT to gain arithmetically (EHP / Sawin).
[PROOF] (D21) An elementary 7/5 for spread-out sets, and the exact structure of its equality case.
- Hypotheses: B, C ⊂ [0,1]^3 with |B ∩ N_ρ(S)| <= A n ρ for every unit sphere S, and |C ∩ Q| <= A(n ρ^3 + 1)
  for every cube Q of side ρ, for all ρ >= n^(-1/3). Both hold if B and C are n^(-1/3)-separated with n points.
- Claim: every K22-free unit relation R ⊆ B × C has |R| <= C_A n^(7/5).
- Proof:
  1. Tile [0,1]^3 by cubes Q of side ρ. For c ∈ Q we have N(c) ⊂ S(c) ⊂ N_{√3 ρ}(S(c_Q)), and the sets N(c),
     c ∈ C ∩ Q, pairwise share <= 1 element (K22-free).
  2. By Bonferroni, Σ_{c ∈ Q} d_c <= |∪_c N(c)| + C(|C ∩ Q|, 2) <= 2A n ρ + A^2 (n ρ^3 + 1)^2.
  3. Summing over the ρ^(-3) cubes gives |R| <~ n ρ^(-2) + n^2 ρ^3 + ρ^(-3). Take ρ = n^(-1/5). ∎
- This needs no polynomial partitioning. It is the C5 bound, specialized.
- Equality structure: a configuration attaining n^(7/5) must have (at ρ = n^(-1/5)):
  - (i) in every ρ-cube Q, the n^(2/5) points of C ∩ Q have neighbourhoods of total multiplicity O(1) that
    together cover a positive fraction of the shell B ∩ N_ρ(S(c_Q)) (n^(4/5) centres).
  - !! CORRECTION (same day): a condition (ii) "almost every close pair has a common neighbour" was listed here.
    It is NOT forced: at ρ = n^(-1/5) the union term alone can carry the sum.
  - Equivalent dual form of (i): every sphere S(b) contains a point of C in a positive fraction of the n^(2/5)
    ρ-cubes it crosses. So N(b) is (up to constants) a ρ-NET of S(b), with ρ = n^(-1/5).
  - For comparison, EHP spheres carry n^(1/3) lattice points forming an n^(-1/6)-net (Duke equidistribution).
    Z5 planes carry 2-D lattice patches, which are n^(-1/5)-nets of the plane ∩ box.
- Point–plane analogue: Z5 attains 7/5, so it must nearly attain the plane version of this inequality,
  PROVIDED Z5's planes satisfy the shell hypothesis (#planes within ρ of a point <~ nρ). [unverified; Z5's
  offsets are dense, so the hypothesis may fail.] By D18,
  unit-sphere caps of size ρ = n^(-1/5) are flat at the resolution n^(-1/3). So (i) cannot be ruled out by any
  argument that only looks inside ρ-cubes.
- Conclusion [INSTINCT, supported by D18/D20/D21]: every local or metric counting argument stops at 7/5. The
  node needs a GLOBAL argument that ties the near-designs of different cubes together through exact algebra
  (the "3 ⇒ 2" rigidity of Theorem B).
- A well-spaced node (B, C both n^(-1/3)-separated) is therefore still open in [4/3 (EHP is well-spaced), 7/5].

## Round 28: looking for the global step (autonomous, 2026-12-24)
Summary:
- D22: a near-7/5 configuration must be a "bi-net": every sphere's points form a ρ-net of it at ρ = n^(-1/5).
  EHP achieves this only at n^(-1/6).
- D23: Conjecture L, a real-line model. Easy cases (parallel or concurrent A-lines) reduce to ST. Restricted to a
  linear complex it is Wolff's problem.
  - REFUTED by D27 [PROOF]: Z5 embeds exactly, using lines meeting the z-axis vs lines in planes x = const, which
    gives C4-free line intersections of size Θ(n^(7/5)). Free families contain linear sub-pencils.
- D25: cutting both sides into cubes, the 7/5 structure is a union of near-perfect matchings (locally
  tree-like), so the PRS rigidity method has no dense pieces to use.
- D24: improving 7/5 for the node is the exact 3-D analogue of improving SST's 4/3 for planar unit distances.
- D26: a dimension-free pattern conjecture.
- Also checked, with no contradiction or new bound:
  - correlation counting (pairs reproduce 7/5; triples give only 3/2);
  - unit-cospherical quadruples in four fixed cubes (trivially realizable by "layers");
  - group-orbit constructions (they collapse to lattices, i.e. EHP).
- No unit-sphere K_{r,r}-free incidence bound found in the literature (Zahl 1104.4987 and KMSS are for full
  counts).
[INSTINCT] (D26) A dimension-free pattern for K22-free "orthogonality on a quadric".
- Linear families have exponents that grow with dimension: point–line 4/3, point–plane 7/5 (Z5), and the cutting
  heuristic 2 - d/(2d - 1) for point–hyperplane in R^d.
- Quadric-type families have "d generic members ⇒ 2" (two unit spheres through 3 points; Apollonius; Schubert's
  2 transversals of 4 lines). Here every known construction gives 4/3, independent of dimension:
  - unit circles in R^2: the exception, n^(1+δ) < 4/3;
  - Wolff tangency (lines of a linear complex): 4/3 conjectured;
  - real lines vs lines, Conjecture L: 4/3 from ST, nothing better known to me. !! WRONG, see D27: general
    lines reach 7/5 via a totally null (linear-type) sub-pencil. Restrict this pattern to FIXED sections with a
    non-totally-null pencil;
  - unit spheres (the node): 4/3 by EHP.
- Conjecture: K22-free incidence for quadric-type families is n^(4/3+o(1)) in every dimension. This would
  contain the node, Conjecture L and the K22-free Wolff conjecture. The plane is the exception because there
  "2 ⇒ 2" coincides with the curve case and arithmetic (CM towers) wins.
[PROOF-sketch] (D22) Bi-net reformulation of near-extremality at 7/5 (spread-out B, C as in D21).
- Write k_{bQ} := |N(b) ∩ Q| for ρ-cubes Q, ρ = n^(-1/5).
- From D21: Σ_{c ∈ Q} d_c <= #{b : k_{bQ} >= 1} + Σ_b C(k_{bQ}, 2), and Σ_Q Σ_b C(k_{bQ}, 2) <= #close pairs
  <~ n^(7/5).
- So if |R| >= ε n^(7/5), a positive fraction of the incidences come from (b, Q) with k_{bQ} = O_ε(1) ("net"
  type), or else from clustered caps. Clustered caps (k_{bQ} = k large) cost about k pairs per incidence, and the
  pair budget then forces |R| <~ n^(7/5)/k^(1/2)-type losses. [sketch]
- In the net regime, every b with d_b ≈ n^(2/5) has a point of C in a positive fraction of the n^(2/5) ρ-cubes
  that S(b) crosses: N(b) is a ρ-net of S(b). Dually (unit distance is symmetric), N(c) is a ρ-net of S(c).
- BI-NET problem: can n points and n unit spheres in a unit box be MUTUAL ρ-nets (every sphere's points form a
  ρ-net of it, every point's sphere-centres form a ρ-net of S(c)) with no two spheres sharing two points, at
  ρ = n^(-1/5)?
  - EHP does this at ρ = n^(-1/6) (Duke equidistribution). Z5 does the plane version at ρ = n^(-1/5).
  - The node at 4/3 ⟺ (roughly) bi-nets of unit spheres cannot be finer than n^(-1/6+o(1)).
- Local structure of a bi-net, all consistent, so there is no contradiction from counting:
  - Shell partition: the C-points in the ρ-shell around S(b0) (n^(4/5) of them) are almost partitioned into the
    nets of the n^(2/5) spheres with centres in B(b0, ρ).
  - Two cubes Q1, Q2 at distance t ∈ (0, 2): about n ρ^2 = n^(3/5) spheres cross both, each using a distinct pair
    (c1, c2), whose centre lies EXACTLY on Γ(c1, c2) = S(c1) ∩ S(c2). This is a bundle of n^(4/5) circles in a
    ρ-tube, with n^(3/5) centres, each on exactly one circle.
  - Three cubes: n ρ^3 = n^(2/5) spheres, each an exact solution of "unit sphere through c1, c2, c3" (2 candidates
    per triple).
  - Four nearly cospherical cubes: about n^(2/5) EXACTLY unit-cospherical quadruples, pairwise sharing <= 1 point.
- The exact 4-point condition is where planes (coplanar quadruples are abundant in a lattice box) and unit spheres
  (unit-cospherical quadruples in a lattice box are rare: about one per n^(-1/6)-cap) differ. No proof that
  arbitrary point sets cannot have that many unit-cospherical quadruples across all near-cospherical 4-cube
  configurations. That is precisely the missing global input.
[DEFINITION + easy cases; the conjecture is REFUTED in D27 below] (D23) A real-line model of the node: "Conjecture L".
- Setup: A and B are n real lines each in R^3, and the full bipartite intersection graph is K_{3,3}-free.
  Conjecture L: every K22-free R ⊆ {(a, b) : a ∩ b ≠ ∅} has |R| = O(n^(4/3)).
- Why K_{3,3}-free: without it, one regulus gives K_{n,n} and hence a C4-free subgraph with n^(3/2) edges. The
  node's twistor version (D19) is K_{3,3}-free, since three unit spheres meet in <= 2 points.
- Easy cases [PROOF]:
  - (i) All A-lines parallel: project along their direction. The A-lines become points, each B-line becomes a line
    (B-lines parallel to A meet no A-line in general position), and incidence = intersection. So this is planar
    point–line, Szemerédi–Trotter, O(n^(4/3)) (K22-free if no two B-lines project to the same line; otherwise
    group them, and the K22-free condition caps each group's contribution).
  - (ii) All A-lines through one point O: central projection from O gives the same reduction.
  - (iii) The construction "vertical lines over P, horizontal lines over a planar line set at distinct heights"
    realizes exactly the planar point–line incidence graph. So n^(4/3) is attained and Conjecture L would be sharp.
- Restricting to lines of one linear complex gives Wolff's circle-tangency problem (D19/D20), where 4/3 is the
  community conjecture even for full counts. So Conjecture L is a K22-free, K33-free extension of Wolff's
  conjecture.
- The node is the analogous statement for the complex twistor lines lying in the null-twistor hypersurface PN.
- Status: I see no proof of Conjecture L beyond (i)–(ii). Guth–Katz bounds intersection POINTS (n^(3/2)) but
  is blind to the skew-quadrilateral (K22) condition.
[PROOF] (D27) !! Conjecture L (D23) is FALSE: real lines can have C4-free intersection graphs with Θ(n^(7/5)) edges.
- Dictionary:
  - point (m, h, s) ↦ A-line L = {(λ, λm, h + λs) : λ ∈ R}. It meets the z-axis and has direction (1, m, s).
  - plane {h + αs + βm = e} (α ≠ 0) ↦ B-line M = {(α, t, e - (β/α)t) : t ∈ R}. It lies in the plane x = α and
    has direction (0, 1, -β/α).
  - L ∩ M ≠ ∅ ⟺ λ = α, t = αm and h + αs = e - βm ⟺ (m, h, s) lies on the plane.
  - Directions (1, ·, ·) and (0, ·, ·) are never parallel, so there are no other coincidences. Distinct points
    give distinct A-lines and distinct planes give distinct B-lines.
- Apply this to Z5, rotated so that every plane has nonzero h- and s-coefficients. The FULL bipartite intersection
  graph of the 2n lines is isomorphic to Z5's incidence graph: K22-free (hence K33-free), with Θ(n^(7/5)) edges.
- Upper bound for the general line case: the cutting heuristic with 4-parameter families gives n^(10/7). The
  truth for general lines is in [7/5, 10/7].
- Klein-quadric reading: A lies in the special linear complex of lines meeting ℓ0 = z-axis; B lies in the special
  complex of lines meeting ℓ∞ = the line at infinity of the planes x = const. ℓ0 and ℓ∞ MEET (at the point at
  infinity of the z-axis), so the defining pencil <w1, w2> is TOTALLY NULL. That is the "linear" (straightenable)
  type, exactly as point–plane is.
- Corrections:
  - D23's Conjecture L is withdrawn. Its "easy cases" (i)–(ii) are still correct, but they were special.
  - D26's pattern must be restricted to families with FIXED defining sections whose pencil is not totally null
    (for example Wolff: a single non-null complex; the node: Lie pencil <e_r, e_r + ∞>, degenerate but not totally
    null since e_r is non-null).
  - Lesson: a "free" family like all lines contains linear-type sub-pencils and therefore reaches the
    straightenable exponent. The node has no such freedom: both of its families are fixed sections.
- Also: this gives K22-free LINE–LINE configurations at 7/5, a new corollary of Z5 (as far as I know; the
  dictionary itself is classical projective geometry).
[PROOF] (D28) Translates of a quadric Q ⊂ R^3 (3-parameter family, i.e. Q not translation-invariant):
straightenable ⟺ Q is a paraboloid (elliptic or hyperbolic).
- Central quadrics (sphere = node; cone = Wolff; hyperboloids of one or two sheets) are "3 ⇒ 2" on an open set:
  - three points at height 1 with circumradius R give vertices (circumcentre, 1 ± sqrt(R^2 - κ));
  - openness follows from a nonzero leading coefficient q(d) = -1 and a positive discriminant.
  So Theorem B applies and no straightening exists.
- Paraboloids: φ(w, z) = (w, z - w^T A' w) gives 7/5 (Theorem D, plus the hyperbolic case).
- Full write-up: Theorem G in writeup-straightening-barriers.md.
- [LIT] For Z5 novelty, note 7363 already says that the large-s (mn)^(7/10) is Sudakov–Tomon's (also
  Brass–Knauer, BCV). No correction needed.
[PROOF-sketch] (D29) Where "3 ⇒ 2" lives quantitatively: thin triangles at the curvature scale.
- For K22-free configurations "3 ⇒ 2" is combinatorially INVISIBLE: two points already share <= 1 member, so three
  points do too. Any proof of the node must use realizability, not the abstract incidence structure.
  - Theorem D is the proof of this: a strictly convex norm with K22-free 7/5. Planar analogue [LIT, from memory,
    UNVERIFIED]: Valtr's strictly convex norms with n^(4/3) unit distances.
- Orientation or caps do not remove the obstruction. Restrict unit vectors c - b to a cap of angular radius θ
  around e3. Two oriented members through p, q, x still exist on an open set:
  - x on a short bottom arc of a big circle Γ in a near-vertical plane;
  - centres o ± s n with n near-horizontal and s <~ θ.
- But such triangles have diameter δ <~ θ and height ≍ δ^2 (circumradius ≈ 1). Paraboloid caps have two members
  only on the codimension-1 set of triples collinear in the w-plane. Sphere = paraboloid + quartic |w|^4/8, and
  the second member is a quartic-order effect.
- So the non-straightenability is carried by triangles with height/diameter ≍ diameter. That is exactly D18's
  curvature-scale ρ^2 versus spacing n^(-1/3) mismatch, now explained via Theorem B. A proof of the node would
  have to count, at the critical scale ρ = n^(-1/5), "thin" point triples (height ≍ ρ^2 = n^(-2/5) < spacing)
  lying on a common member. Such triples are below the resolution of any spread configuration (D21 hypotheses):
  three points that close to collinear at that scale cannot all be n^(-1/3)-separated AND resolve height n^(-2/5).
  The well-spaced node can therefore only feel "3 ⇒ 2" at scales D >= n^(-1/6) (where D^2 >= n^(-1/3)).
  Consistent with EHP's bi-net scale n^(-1/6) (D22).
  - [INSTINCT] Conjecture: near-7/5 forces bi-nets at ρ = n^(-1/5), while "3 ⇒ 2" only bites at n^(-1/6).
    The gap between the two scales would then be the whole problem, and a multi-scale (induction-on-scales)
    argument linking them is the natural attack.
## Round 29: multi-scale / well-spaced route (autonomous, 2026-12-24)
[PROOF] (D30) Lift lemma: the spread node embeds in WELL-SPACED sphere tangency in R^3. This corrects D20(b).
- Setup:
  - an oriented sphere in R^3 is a point (x, r) ∈ R^(3,1);
  - (x, r) and (y, s) are tangent iff |x - y| = |r - s| (light-like separation);
  - tangency is invariant under r ↦ r + t.
- Lift: given R ⊆ B × C (unit pairs, K22-free) and T ⊂ [0, 1) of size k, put
  B~ = {(b, t)}, C~ = {(c, t + 1)}, and R~ = {((b, t), (c, t + 1)) : (b, c) ∈ R, t ∈ T}.
- Then:
  - R~ consists of tangencies, since |b - c| = 1 = |t - (t + 1)|;
  - |R~| = k|R|;
  - R~ is K22-free. In a K22, the four relations force s1 = t1 + 1 = t2 + 1, so t1 = t2 and s1 = s2, and the
    K22 descends to R.
- Well-spacing: if B, C are n^(-1/3)-spread in a unit cube (D21 hypotheses), take T = n^(-1/3) Z ∩ [0, 1), so
  k = n^(1/3).
  - B~ and C~ are then Ñ = n^(4/3)-point sets spread at Ñ^(-1/4) in R^4: well-spaced in the Maldague–Ortiz sense,
    one sphere per Ñ^(-1/4)-cube.
- Consequence: let α0 be any exponent with "K22-free tangencies between two well-spaced families of Ñ spheres in
  R^3 are <= Ñ^(α0)". Then the spread node satisfies |R| <= n^(-1/3) (n^(4/3))^(α0) = n^((4α0 - 1)/3).
  - α0 < 13/10 would beat 7/5.
  - α0 = 5/4 (the lifted-EHP value, and the natural "1 + 1/dim" guess) would give 4/3, i.e. the node.
- In 2-D the same lift (planar unit distances into Wolff) loses: Wolff's conjectured 4/3 gives only n^(3/2). In
  3-D the lift is tight against D31 below.
[PROOF] (D31) Theorem H: null slices give 7/5 for sphere tangency.
- Coordinates on R^(3,1): (x1, x2, u, v) with q = x1^2 + x2^2 + 2uv, where u, v ∝ x3 ∓ r.
- H0 = {v = 0}: the oriented spheres tangent to the plane z = 0 (up to normalization). H1 = {v = v0}: those
  tangent to a parallel plane.
- For a ∈ H0 and c ∈ H1:
    q(a - c) = 0 ⟺ u_a - |a'|^2/(2v0) = -(a'·c')/v0 + (u_c + |c'|^2/(2v0)).
  So with a ↦ (a', u_a - |a'|^2/(2v0)), tangency becomes point–plane incidence, bijectively onto non-vertical
  planes.
- Z5 then gives K22-free tangencies Θ(N^(7/5)) between N spheres tangent to one plane and N spheres tangent to a
  parallel plane.
  - Lie-pencil reading: the slices H0, H1 are NULL hyperplanes, the linear type of Theorem C/G. The node's slices
    r = 0, r = 1 are not.
- Lifting Theorem H by translations transverse to H0 (k = N^(1/3)) gives Ñ = N^(4/3) and K22-free tangencies
  N^(1/3 + 7/5) = Ñ^(13/10).
  - The A-side is well-spaced (Z5's points form a cube grid).
  - The C-side is well-spaced iff Z5's PLANES are spread in (slope, offset) space. They are not: Z5 has only
    |A| ≈ n^(2/5) normals, and U1 caps every lattice-type construction at S^(3/2) normals.
- Exact bookkeeping [PROOF]: let γ_sp be the K22-free point–plane exponent when points AND planes are spread
  (the plane spread condition read through the diffeomorphism c ↦ plane, which is bi-Lipschitz on compacts).
  Then α0 >= (3γ_sp + 1)/4. Hence α0 < 13/10 ⇒ γ_sp < 7/5.
- Conclusion: every well-spaced/decoupling route to "node < 7/5" must, as a by-product, prove the purely LINEAR
  statement P_sp: "doubly-spread K22-free point–plane incidences in R^3 are <= n^(7/5 - δ)".
  - P_sp is open. Lattice constructions cannot be doubly spread (U1), so P_sp may well be true; that is a hopeful
    sign.
  - A proof of P_sp would be a natural first test for the multi-scale method (Guth–Solomon–Wang-type well-spaced
    incidence estimates; Maldague–Ortiz lightplanks).
- [PROOF-sketch] Zoom structure of a near-extremal P_sp configuration at ρ = n^(-1/5): inside a ρ-cube there are
  n' = n^(2/5) points (still spread) and n'^2 planes, with slope spacing n'^(-5/6) but offset spacing n'^(-1/3).
  Each plane holds ~1 point (tree-like, as in D25). Zooming makes the plane family ANISOTROPICALLY well-spaced, so
  an induction on scales needs an incidence bound that improves with slope/offset anisotropy.
(D32) Doubly-spread point–plane (P_sp) on the grid: which mechanisms survive. Setup:
- P = full grid G of side n^(1/3) (n points, spacing 1 after scaling). Planes are rational with primitive normal a
  of height |a| ~ S, so each has <= C n^(2/3)/S grid points.
- Plane-spread forces at most f_a <= A n^(1/3) planes per normal and, with n planes, >= n^(2/3)/A distinct
  normals.
- 7/5 bookkeeping: per normal I_a <= A n/S, so I <= α n/S. With α ≈ n^(2/3) this requires S ≈ n^(4/15).
(a) [PROOF] Pencil lemma.
  - Statement: let w be primitive with |w| <= n^(1/3)/4. In a K22-free configuration, every grid point z with
    z ± w ∈ G lies on at most ONE plane whose normal is ⊥ w.
  - Proof: two such planes through z both contain z + Rw, hence z and z ± w. That is a K22. ∎
  - So for each short w the "w-pencil" of planes packs the grid (in the projection along w, selected lattice
    lines of different directions must not cross at projected lattice points).
(b) [PROOF-sketch] Random offset selection (f = n^(1/3) random lattice-plane offsets per normal, s = 1/S of
    them):
  - expected K22s are about n^(8/3)/S^4 per dyadic |prim(a×a')|;
  - deletion needs n^(8/3)/S^4 <= n^(5/3)/S, i.e. S >= n^(1/3), giving I <= n^(4/3).
(c) [PROOF-sketch] Residue-class selection (offsets of normal a ≡ r_a mod q, with q >= S prime, for the spread
    condition).
  - If a ≢ λa' mod q, then z ↦ (a·z, a'·z) mod q is onto F_q^2, so selected planes of a and a' meet along a
    line of every residue pattern. A K22 then appears as soon as they share a short pencil.
  - So within every short pencil w (|w| <= C√S) the normals of A must be pairwise proportional mod q. The
    same-class normals in w^⊥ ∩ B(S) form a sublattice of covolume q|w|, so there are <= C(S/|w| + 1) of them.
  - Minkowski: every a has some w ⊥ a with |w| <= C√|a|. Hence
    α <= Σ_{|w| <= C√S} C(S/|w| + 1) <= C' S^2.
  - Then I <= α n/S <= nS and I <= n·(n^(2/3)/S), so I <= n^(4/3).
  - (Within a class, distinct t_a = r_a/λ_a mod q make same-class planes point-disjoint; each class then
    partitions the grid, the "parallel lines in F_q^2 partition the plane" mechanism.)
(d) [PROOF] LP relaxation: maximize Σ I_a subject to I_a <= An/|a|, Σ f_a <= n, f_a <= An^(1/3), and the
    pencil packing Σ_{a ⊥ w} I_a <= n. This STILL allows 7/5: a density S^(-1/2) subset of height-S normals with
    S = n^(4/15) and α = S^(5/2) = n^(2/3). So the pencil lemma alone does not decide P_sp.
- The remaining gap is a 2-D combinatorial question:
  - In the projected lattice of each short pencil, partition the points exactly by lattice lines of about S
    different directions, n^(1/3) parallel lines each, with no two lines of different directions crossing at a
    lattice point. This must hold simultaneously for all pencils.
  - Periodic (residue) solutions are impossible for distinct directions over F_q (two non-parallel affine lines
    meet). This is the same phenomenon as the Mirsky–Newman / Herzog–Schönheim theorems on coset partitions
    [LIT flavour, not checked to apply].
- [INSTINCT] Conjecture P_sp*: doubly-spread K22-free point–plane incidences in R^3 are n^(4/3+o(1)).
  - Both natural mechanisms give exactly 4/3, the node's exponent.
  - With D30/D31 everything is consistent: P_sp* lifts to α0 >= 5/4, and α0 = 5/4 lifts back to node = 4/3. The
    "well-spaced world" would be uniformly at 4/3, and 7/5 would be a purely NON-spread (arithmetic
    concentration) phenomenon.
  - If true, P_sp* is a LINEAR model of the node. It is the natural next target, and it is the first place where
    exact-cover/coset-partition arguments could enter.
(D33) Attacking P_sp*: where rigidity holds and where it does not.
[PROOF] (a) Exact reformulation (grid version).
- Put E_a := {z ∈ G : a·z ∈ C_a} (the points on selected planes of normal a). The configuration is K22-free iff
  E_a ∩ E_a' ∩ G_bulk = ∅ for every pair with |prim(a × a')| <= N := n^(1/3)/4. Pairs with long prim are
  automatically fine.
- For such a pair, (a·z, a'·z) ranges over Λ = {(s, t) : t ≡ μs mod d}, with d = gcd(a × a') = |a × a'|/|prim|.
  Along each a-line (fixed s), t runs through an AP of step d.
- If gcd(a × a') = 1 the pair is forbidden outright (the U1-type clique constraint).
[PROOF] (b) Fourier rigidity in the "fat" regime.
- On a prime torus (Z/N)^2, ridge sets g_i(u_i·x) of distinct directions with Σ_i g_i(u_i·x) ≡ 1 force every
  g_i to be constant. Indeed the frequency lines {t u_i} meet only at 0, so ĝ_i(t) = 0 for t ≠ 0. Hence perfect
  pencil packings are impossible when each line is long compared to 1/density.
- On Z^2: pairwise disjointness only gives β_i β_j <= sqrt(V_ij V_ji), where V_ij is the variance of g_i's
  residue distribution mod d_ij. Summed with Parseval, this just REPRODUCES the LP constraint Σβ <= 1. No gain.
[PROOF] (c) The critical regime is NOT fat.
- At the 7/5 parameters (S = n^(4/15), pencil |w| ≈ √S), a projected selected line has n^(1/3)|w|/S ≈ n^(1/5)
  points. The selection density is β = 1/S = n^(-4/15), so β × (line length) = n^(-1/15) < 1.
- A typical line of one direction misses another direction's ridge set entirely, so within one pencil the packing
  is NOT rigid. Short-line tilings with many directions are not excluded by (b).
[PROOF-sketch] (d) Where the 4/3 comes from: long pencils.
- For any selection whose offsets are pairwise uncorrelated across normals, the expected number of K22s is
  Σ_{pairs with short prim} (n^(2/3) L)/S^2.
- With α = n^(2/3) normals at density δ = n^(-2/15) among the height-S ones, the pairs with prim ≈ L number about
  α δ L S. So the K22 total is ≈ n^(14/15) L^2. It is DOMINATED by L ≈ N = n^(1/3) and reaches n^(8/5), which
  exceeds I = n^(7/5) by n^(1/5).
- So a doubly-spread 7/5 configuration must CORRELATE offsets so as to cancel collisions on pencils whose
  direction w is nearly a full diameter long (w-lines carrying only ~2 grid points).
  - Residues mod q cannot do it across classes (D32(c)).
  - "Half-set sieves" (C_a occupying half the residues mod each d_{aa'}) would need ~n^(7/15) independent
    constraints per normal, against a density budget of only log2 S halvings.
  - Hence [INSTINCT] no sieve-type selection works, and the obstruction is a counting one for long pencils, not
    a rigidity one inside pencils.
- Status: P_sp* is unproven. The honest reduction is "control collisions along near-diameter pencils". That is a
  statement about pairs of grid points at distance ≈ n^(1/3) lying on two common planes, i.e. the same long-range
  (global) structure that the node needs. The linear model concentrates the difficulty in the same place but does
  not dissolve it.
(D34) Long-pencil collisions: multi-prime residue designs. Result: NO counting contradiction; every count is tight
at 7/5.
Setup (grid version, as in D32/D33):
- Offsets C_a are residue classes mod Q = q_1 ⋯ q_r. Spread needs f = SK/Q <= K, so Q >= S (K = n^(1/3)).
- Per normal, I_a = n/Q. Write t_i(a) := r_a/λ_a mod q_i for the normalized residue.
- A conflict pair (|prim(a × a')| <= K/4) is HANDLED iff for some i, a ≡ λa' (mod q_i) and t_i(a) ≠ t_i(a').
  Otherwise the selected planes meet along a short-direction line, which is a K22 (D32(c) argument).
[PROOF] (a) Cell bound.
- Pairs with the same vector τ = (t_i)_i are never handled, so each cell A_τ is a PACKING:
  |A_τ| <= α(S, K) ≍ S^(3/2), by U1.
- Hence α <= Q S^(3/2), and I = α n/Q <= n S^(3/2) = n^(7/5) at S = n^(4/15). This is tight for EVERY Q.
[PROOF] (b) Pencil bound.
- Within any pencil w^⊥ (|w| <= K/4) the A-members pairwise share a class mod some q_i. For r = 2, an
  intersecting family in P^1(F_q1) × P^1(F_q2) lies in a single row or column.
- So the members lie in one class mod q_1, say: at most S^2/(q_1|w|) + 1 of them. Their t_1-groups each lie in
  one class mod Q: at most S^2/(Q|w|) + 1 each, and at most q_2 each.
- Requiring m ≈ S members in short pencils (|w| ≈ √S) gives q_1^2 q_2 <= S^(3/2) and q_1 q_2^2 <= S^(3/2).
  Together with Q >= S this forces q_1 = q_2 = √S and Q = S, a borderline FEASIBLE point.
- Double counting over all pencils (Σ_a #{w ⊥ a, |w| <= K} = αK^2/S) gives α <= S^(5/2) + KS. That is again
  exactly the needed S^(5/2). For a single prime it gives S^2 (D32(c)).
[PROOF-sketch] (c) Natural designs that FAIL.
- Nested concentration (A inside one class mod q_1, then t_1-groups inside one class mod q_2, ...): the cells
  are packings inside one class mod Q, so |A_τ| <= S^(3/2)/Q, giving α <= S^(3/2) and I <= n S^(1/2).
- Z5-type packings on a line mod p combined with residues mod Q: the BAD-normal count S^2 K^2/p^2 is below the
  candidate count S^3/p only if p >= S^(3/2). That forces one normal per class mod p, so the same-class mod Q
  structure has nothing to handle, and α ≈ S^(3/2).
- Equidistributed A: a normal has ~S^(7/4) conflict partners, but only ~2α/S = 2S^(3/2) normals share a class
  mod q_1 or q_2 with it. So A must be strongly class-concentrated per pencil, yet (by (b)) different pencils
  may use different classes. No consistent global assignment is known to me.
Conclusion:
- P_sp* (doubly-spread = 4/3) is NOT decided by any counting argument I can find. Every necessary count (cells,
  pencils, double counting) is exactly tight at 7/5, at the unique point q_1 = q_2 = √S, Q = S.
- Deciding it needs an explicit arithmetic design or a structural impossibility proof. The design is a set of
  S^(5/2) normals of height S, split into S cells that are each an extremal packing, such that in every pencil
  w^⊥ (|w| <= K) the members share one class mod q_1 (or mod q_2).
- Same pattern as the node: the obstruction is not visible to counting. [INSTINCT] The design problem is a
  small, explicit finite question (moduli √S) and could be searched by computer at small S. Not done, per the
  instruction not to spend effort on numerics.
[NUMERICS, small; run by the user 2026-12-24] (D35) design_search.py: random-order greedy fill of residue designs.
- Parameters: S = 9..25, K = S^(5/4); one prime ≈ S, two primes, or the small primes {2, 3, 5}.
- Results: |A| = 7–26 (1 prime), 12–36 (2 primes), 16–55 (small primes). Log-log slopes in S are about
  1.3, 1.1 and 1.2. I/n = |A|/Q ≈ 0.6–1.8. Strict and loose modes barely differ.
- Interpretation: UNINFORMATIVE about P_sp*. All designs track |A| ≈ cS, below even the proven S^2 cap.
  - Greedy is in the random-independent-set regime. At these sizes the conflict probability of a random pair of
    normals is a constant (~0.3), not the asymptotic S^(-3/4).
  - Each accepted normal kills a constant fraction of the candidates outside its class, so |A| ≈ log(#normals)/
    (conflict rate) ≈ 25. This matches the 1-prime column.
  - The arithmetic structure (classes on a line mod p, per-pencil class alignment) that any 7/5 or even S^2
    design needs is invisible to random greedy.
  - The asymptotic regime needs S in the hundreds (10^6–10^7 normals) plus a structured (class-ordered) search.
    That is not "small", so stopped per instruction.
- Mild signal: more primes give larger |A| at every S (small primes about 2× one prime). This is consistent with
  D34's point that composite moduli relax the pencil constraint, but it is far too weak to bear on exponents.
(D36) Structure of a would-be 7/5 residue design: "shadow partitions" of short vectors.
Notation:
- N = K/4 ≈ S^(5/4). A "short vector" is a primitive v with |v| <= N.
- The SHADOW of a normal a is sh(a) := a^⊥ ∩ {short vectors}. It has about N^2/S = S^(3/2) elements.
- Conflict(a, b) ⟺ sh(a) ∩ sh(b) ≠ ∅ ⟺ |prim(a × b)| <= N.
[PROOF] (a) Packing reformulation.
- A is an N-packing ⟺ the shadows of its members are pairwise disjoint.
- U1 is the statement that shadows contain the O(1) vectors of length <= C√S, so at most ≈ S^(3/2) of them
  can be disjoint.
[PROOF-sketch] (b) Tightness forces a partition.
- At α = S^(5/2) every inequality of D34 is tight up to constants: Σ_v |A ∩ v^⊥|^2 by Cauchy–Schwarz against
  the class cap S^(3/2)/|v|, per length scale L <= N.
- Consequently, for a constant fraction of short v (at every scale L), A ∩ v^⊥ is a constant fraction of ONE
  residue class (mod q_1, say) inside v^⊥.
- The "component shadows" V_j := ∪_{a ∈ A_j} sh(a), over the conflict-components A_j of A, then PARTITION a
  constant fraction of all short vectors.
- Each component lies in a single class mod q_1, which has at most S^3/q_1^2 = S^2 normals. Hence there are
  >= S^(1/2) components, with pairwise long-prim cross pairs.
[PROOF] (c) Random-like A is impossible.
- If A were "generic" at density S^(-1/2), each member would have ≈ S^(7/4) conflict partners in A, and the
  conflict graph would be connected (very high-degree random-like graph). Then all of A lies in one class mod
  q_1, so |A| <= S^2.
- [The proof part is the implication "connected ⇒ one class ⇒ <= S^2". Connectivity for "generic" A is
  heuristic.]
[PROOF-sketch] (d) Linear shadow partitions cap at S^(3/2).
- Suppose the partition of short vectors is induced by v mod p, with parts = unions of fibres over P^2(F_p).
- sh(a) mod p fills the line ℓ_a = a^⊥ mod p as soon as N^2/S >> p. Two lines in P^2(F_p) always meet, so
  disjoint parts force N^2/S <~ p, i.e. p >~ S^(3/2).
- But then a class mod p holds about S^3/p^2 <= 1 normal, so |A| <~ #classes used <~ p·(1) ≈ S^(3/2). That is
  exactly Z5: lines through the point ℓ*, with BAD normals removed.
- So any 7/5 residue design needs a NON-LINEAR partition of the short vectors into >= √S parts. Each part must be
  closed under "short vectors of a^⊥" for S^(3/2)-ish normals a, and different parts must never share a lattice
  plane a^⊥ through members.
Status: I cannot exclude non-linear shadow partitions. [INSTINCT] They look implausible. A part is a union of
lattice-plane shadows, these shadows overlap heavily (each short v lies in ≈ S^(3/2)/|v| member shadows), and
making the overlap classes coincide with a partition is a rigidity statement like "a family of planes through 0
in Z^3, closed under intersection-at-short-vectors, must come from a linear structure mod p". A proof would go
through incidence geometry of lattice planes. That is the same flavour as the original problem, one level down.
(D37) Pushing the D32/D34/D36 sketches to proofs (grid model; bulk/boundary effects ignored throughout, as in D32).
Standing setup:
- G = [K]^3, n = K^3, N = K/4. Normals are primitive a with |a|_1 <= S, and S <= c K^2 so that C0√S <= N.
- Offsets of a are one residue class mod Q.
- Conflict(a, b) ⟺ a, b ∈ v^⊥ for a primitive v with |v| <= N. Then prim(a × b) = ±v.
[PROOF] Lemma R/C (row/column).
- Statement: let F be a multiset of points of X × Y such that any two elements agree in at least one coordinate.
  Then F ⊂ {x0} × Y or F ⊂ X × {y0}.
- Proof: if two elements of F have distinct joint values in the same row x0, i.e. (x0, y0) and (x0, y1) with
  y0 ≠ y1, then any (x, y) ∈ F with x ≠ x0 must have y = y0 and y = y1, which is impossible. So F ⊂ row x0.
  Otherwise all distinct joint values lie in distinct rows; pairwise they must then share columns, so all lie in
  one column. (Two distinct joint values in distinct rows and distinct columns are excluded by hypothesis.) ∎
[PROOF] Lemma PC (pencil cap).
- Let M ⊂ v^⊥ ∩ Z^3 be a sublattice of index m in v^⊥ (covolume m|v|). Then the number of pairwise
  non-proportional primitive vectors of M ∩ B(S) is <= C(S^2/(m|v|) + 1).
- Proof: take a reduced basis (u, w) of M with |u| = λ1. Vectors iu + jw ∈ B(S) have |j| <= 2Sλ1/covol(M) and,
  for each j, at most 2S/λ1 + 1 values of i. The row j = 0 contributes one direction. If 2Sλ1/covol < 1 only
  j = 0 occurs. Otherwise the count is <= C(Sλ1/covol)(S/λ1) = C S^2/covol. ∎
- For the class of x mod q inside v^⊥ (x ∈ v^⊥ mod q; q ∤ v since v is primitive), the sublattice
  {b : b mod q ∈ F_q x} has index q in v^⊥. So it holds <= C(S^2/(q|v|) + 1) normals.
[PROOF] Theorem RD (residue designs). Assume K22-freeness, i.e. every conflicting pair is handled (D34).
(1) One prime q (Q = q >= S):
  - In each pencil v, the members are pairwise proportional mod q (else the pair is unhandled), hence lie in one
    class, and they have pairwise distinct t mod q. So |A ∩ v^⊥| <= min(q, C(S^2/(q|v|) + 1)).
  - Minkowski: every a has some v ⊥ a with |v| <= C0√S <= N. Hence
    |A| <= Σ_{|v| <= C0√S} C(S^2/(q|v|) + 1) <= C(S^3/q + S^(3/2)).
  - Therefore I = |A|·n/q <= C n (S^3/q^2 + S^(3/2)/q) <= C n S (using q >= S).
  - Also I <= (#planes)·(points per plane) <= n·C K^2/S. So I <= C n·min(S, K^2/S) <= C n K = C n^(4/3).
  - So single-prime residue designs are capped at n^(4/3) [now a proof, not a sketch].
(2) Two primes q1 <= q2 (Q = q1 q2 >= S):
  - By Lemma R/C, each pencil's members lie in one class mod q1 or one class mod q2.
  - Case "mod q2": at most C(S^2/(q2|v|) + 1) members.
  - Case "mod q1": members with equal t1 must be handled by q2, so each t1-group lies in one joint class mod Q
    with distinct t2. That gives <= q1 groups of <= C(S^2/(Q|v|) + 1) each, i.e. <= C(S^2/(q2|v|) + q1).
  - Minkowski: |A| <= C(S^3/q2 + q1 S^(3/2)), so
    I/n = |A|/Q <= C(S^3/(q1 q2^2) + S^(3/2)/q2) <= C S^(3/2), using Q >= S and q2 >= √S.
  - With I <= nK^2/S this gives I <= C n·min(S^(3/2), K^2/S) <= C n^(7/5). Equality is only possible at
    q1 ≍ q2 ≍ √S and S ≍ K^(4/5). This is rigorous; D34's "tight" claim is now a theorem with an identified
    equality regime.
[PROOF] Lemma LC (linear partitions collapse).
- Let p <= c N/√S, and call a normal a well-rounded if λ1(a^⊥) >= c0 √|a|. This holds for all but an O(c0^2)
  fraction of normals of each height [standard equidistribution of lattice shapes; cite, not reproved].
- Then the shadow sh(a) mod p covers EVERY point of the line ℓ_a = P(a^⊥ mod p) ⊂ P^2(F_p).
- Proof:
  - p·a^⊥ has covering radius <= p(λ1 + λ2) <= C p √S. So every nonzero coset r + p a^⊥ contains some v with
    |v| <= C p √S <= N.
  - Write v = m v0 with v0 primitive. Then p ∤ m (since v ≢ 0 mod p), and v0 ≡ m^(-1) r, so [v0] = [r] in
    P^2(F_p) and v0 ∈ sh(a). ∎
- Consequence: if the shadows of different conflict-components have disjoint images mod p (a "linear-mod-p
  partition"), then all well-rounded members of A lie in ONE component, since ℓ_a ∩ ℓ_b ≠ ∅ always.
  - With a single prime, a component lies in one class mod q (members of a pencil share a class and the classes
    propagate along conflicts). So the well-rounded part of A then has size <= S^3/q^2.
  - So linear-mod-p partitions are useless for p <= cS^(3/4).
  - For S^(3/4) < p < S^(3/2) the coverage of ℓ_a is partial. The meeting point [a × b] is hit iff the index-p
    sublattice {v ∈ a^⊥ : v ∥ a × b mod p} has a vector of length <= N. Generically its λ1 ≈ √(pS), so it is
    hit for p <~ S^(3/2). Z5 is exactly the non-generic escape (a × b ≡ ℓ* with λ1(L(ℓ*)) large). [sketch]
Caveat found while pushing (2 primes): components need NOT lie in a single class. A conflict chain can alternate
"same class mod q1", "same class mod q2", .... So D36(b)'s "each component in one class" is valid for ONE prime
only. For two primes, the single-class statement holds per pencil (Lemma R/C) but not per component.
Net:
- Rigorous: residue designs give <= n^(4/3) with one prime and <= n^(7/5) with two primes, equality only at
  q1 ≍ q2 ≍ √S and S ≍ K^(4/5).
- Open core: whether two-prime designs can saturate. Saturation needs (i) every short pencil (|v| ≈ √S) to be
  of type "mod q1" with q1 FULL t1-groups, and (ii) global consistency along chains that alternate primes. A
  proof of P_sp* for residue designs would have to exclude (ii) at saturation. That is the next concrete
  target.
(D38) Two-prime saturation: structure at equality, a conditional reduction, and the crisp core problem SP.
Regime: q1 ≍ q2 ≍ √S, Q ≍ S, S ≍ K^(4/5), N ≍ S^(5/4), |A| ≍ S^(5/2).
[PROOF] (a) Saturation at ALL scales L ∈ [√S, S].
- The average of |A ∩ v^⊥| over pencils of length ≈ L is |A|·(L^2/S)/L^3 ≍ S^(3/2)/L. This equals the cap from
  D37(2) when L <= S.
- So a constant fraction of pencils at every such scale hold a constant fraction of ONE residue class (mod q1
  or mod q2) inside v^⊥ ∩ B(S). At L ≍ √S a saturated pencil is ≍ the ENTIRE class within v^⊥.
- Each cell A_τ (τ = (t1, t2), Q ≍ S cells) is then a near-extremal packing (≍ S^(3/2)) by D34(a).
[PROOF] (b) The per-residue refinement is also tight.
- Fix P0 ∈ P^2(F_q1). There are ≍ N^3/q1^2 pencils of length ≈ N with residue P0.
- A class x on the line P0^⊥ uses ≥ |A_x|·(N^2/S)/q1 ÷ (S^2/(q1 N)) ≍ N^3/q1^3 of them (average |A_x| ≍
  S^(3/2)). Summed over the q1 + 1 classes on that line, this exactly exhausts them.
- So disjointness across classes is again tight at the level of each residue. No linear count closes the gap.
[CONDITIONAL PROOF-sketch] (c) Mixed normals are excluded under an equidistribution hypothesis (EQ).
- (EQ): for saturated pencils w1, w2 through a common member a, pairs (b, c) ∈ (A ∩ w1^⊥) × (A ∩ w2^⊥) have
  |prim(b × c)| <= N at the generic rate S^(-3/4), jointly with their residue classes mod q1 q2.
- If w1 has type 1 and w2 type 2, the generic pair has x(c) ≠ x(b) and y(b) ≠ y(c), so it is unhandled.
  Expected unhandled conflicts ≍ S^(7/4)/|w2| >= S^(1/2) >= 1. Contradiction.
- So under (EQ) every member is "pure": all its pencils have the same type. Purity propagates along conflicts,
  hence whole components are pure type i and lie in a single class mod q_i.
- (EQ) is NOT proved. The joint modulus is ≈ S^(9/2) at |w| ≈ √S, larger than the box volume N^3 ≈ S^(15/4).
  So equidistribution would have to come from averaging over the many (g, g') divisor pairs. That is a
  sparse arithmetic count, not a box count.
[PROOF] (d) Under purity, the two-prime problem reduces to:
  Problem SP (cloud packing): for q ≍ √S, find sets A_x ⊂ {primitive a : |a| <= S, a ≡ x mod q}
  (x ∈ P^2(F_q)) with Σ_x |A_x| >= c S^(5/2), such that |prim(a × a')| > N ≍ S^(5/4) whenever a ∈ A_x,
  a' ∈ A_x', x ≠ x'.
  - Within a class the labels t1, t2 handle conflicts. Feasibility of that labelling is part of the design and
    is assumed here.
  - SP generalizes the packing problem: |A_x| <= 1 with q replaced by p ≈ S^(3/2) is Z5's mechanism.
  - Counting bounds for SP are again exactly tight at S^(5/2) (shadow volume Σ_x |V_x| <= N^3 with
    |V_x| >= |A_x| q S^(3/4)).
[PROOF-sketch] (e) Natural constructions for SP fail.
- "Classes on a line mod p, with p ≍ S^(3/4)" (giving |class| ≍ S^(3/2)) would yield S^(9/4) < S^(5/2), and
  anyway L(ℓ*) then has λ1 ≍ √S << N, so the BAD fraction is ≍ S^(3/2)/p = S^(3/4) and everything is BAD.
- Clouds = small direction caps: nearly parallel normals from different classes have tiny cross products, so
  they always conflict ✗. Random clouds: cross-class conflict rate S^(-3/4) over ≍ S^5 cross pairs ✗.
Status:
- The structure theory now pins any 7/5 doubly-spread residue design to a saturated, "pure" cloud packing
  (modulo (EQ)).
- [INSTINCT] SP has no solution: clouds of S^(3/2) normals per class must have pairwise-disjoint shadows that
  together tile ALL short vectors at every residue. That looks like a perfect code in the lattice-plane geometry.
- The cleanest formal target is now SP itself. A proof that SP forces Σ|A_x| = O(S^(5/2-δ)) would give
  P_sp* < 7/5 for residue designs (modulo EQ).
(D39) Second moment for SP / pure designs. Big classes are forced, archimedean geometry forces them to be FULL,
and a single spectral hypothesis gives 25/18 < 7/5.
Setting:
- "Pure" design: every conflict pencil is single-class mod ONE fixed prime q (= q1). Labels mod Q = q q2 >= S.
- General S, N = K/4, with S^2 >= qN so that the class cap at scale N is >= 1.
- Shadow scale N means pencils w with |w| ∈ [N/2, N]; s := |sh_N(a)| ≍ N^2/S.
- Class size V = S^3/q^2. Within-class degree at scale N: D = s·S^2/(qN) ≍ NS/q.
[PROOF] (a) Shadow Cauchy–Schwarz.
- T_x = Σ_w m_x(w) = |A_x| s and D_x = Σ_w m_x(w)^2 = T_x + E_x, where E_x = ordered pairs in A_x with prim
  at scale N (each pair shares exactly ONE pencil).
- Shadows of different classes are disjoint, so Σ_x T_x^2/D_x <= Σ_x |V_x| <= C N^3. Hence
    Σ_x E_x >= |A|^2 N/(C S^2) - |A| N^2/S.
- Consequence (no hypothesis): with E_x <= |A_x| min(|A_x|, D), a constant fraction of A lies in classes with
  |A_x| >~ D, and its members have >~ D within-class partners INSIDE A_x (near-maximal degree).
  - At N ≍ S^(5/4), q ≍ √S: D ≍ S^(7/4), so >= cS^(7/4) per big class and O(S^(3/4)) big classes.
[PROOF, computation] (b) The archimedean kernel.
- For a ≡ x, the scale-N pencils w ⊥ a are equidistributed on the circle a^⊥, and class members of w^⊥ are
  equidistributed on the great circle w^⊥. So the neighbour distribution of a is R(a, ·) = the average of the
  great circles through a, with kernel K(φ) = (2/π)/|sin φ| on S^2 (φ = angle to a).
- K >= 2/π everywhere. For 0 <= f <= 1 with ∫f = ρ, Rf(a) <= C√ρ: put the mass in a cap of radius √ρ around
  ±a, where ∫_{cap} K ≍ √ρ.
- Hence the archimedean prediction for within-class pairs is <= D|A_x| C√ρ_x, and for cross pairs (two classes)
  it is >= (2/π)(D'/V')|A_x||A_x'|. NOT an expander: R has eigenvalues P_2k(0) ~ (πk)^(-1/2) on spherical
  harmonics. So any spectral hypothesis must subtract this archimedean part.
[HYPOTHESIS] (EXP-arith, ε): for B ⊂ class x and B' ⊂ class x' (x = x' allowed), the number of pairs sharing a
  scale-N pencil equals the archimedean prediction (D/V)·V^2 ⟨f_B, R f_B'⟩ up to an error
  <= ε D sqrt(|B||B'|).
  - Related literature [LIT, from memory, unverified]: Aka–Einsiedler–Shapira on joint equidistribution of
    integer points and their orthogonal lattices. EXP-arith is a uniform-over-subsets L^2 version, considerably
    stronger.
[CONDITIONAL PROOF] (c) Under EXP-arith(ε) with ε <= S^(-2/5):
- Cross-class: zero cross pairs force sqrt(ρ_x ρ_x') <= Cε for x ≠ x'. So at most one class x* has
  ρ >= Cε, and Σ_{x ≠ x*} |A_x| √ρ_x <= C√ε |A|.
- Within class: E_x <= C D |A_x| (√ρ_x + ε).
- Plug into (a): |A|^2 N/S^2 <= C (NS/q)(|A_x*| + √ε |A|) + C|A|N^2/S, with |A_x*| <= V = S^3/q^2. Hence
    |A| <= C (S^3/q^(3/2) + √ε S^3/q + NS).
- Combine with the rigorous label/Minkowski cap (D37): |A| <= C(S^3/q2 + q S^(3/2)), so I/n = |A|/Q <= C q S at
  Q = S.
- Optimize: I/n <= C min(S^2/q^(3/2), qS) <= C S^(7/5) (at q = S^(2/5)). With I <= nK^2/S this gives
  S = K^(5/6) and
    I <= C n·K^(7/6) = C n^(25/18) ≈ n^1.389 < n^(7/5).
- Checks: the class cap S^2/(qN) = S^(2/5) >= 1; N <= K; the ε-term needs √ε S^2/q <= S^(7/5), i.e.
  ε <= S^(-2/5).
- (Coincidence noted: 25/18 is also Maldague–Ortiz's exponent for well-spaced circle tangencies.)
Status / honesty:
- Unconditional: (a) and the kernel computation (b).
- Conditional: (c) needs EXP-arith with a power saving, and applies to PURE designs (purity itself came from
  (EQ) in D38, and only in the saturated regime).
- So: "pure doubly-spread residue designs <= n^(25/18), given an L^2 equidistribution of orthogonal lattices".
  This is the first place where a concrete, plausible arithmetic input breaks 7/5 in the linear model.
(D40) Removing purity, and trying to weaken EXP-arith.
[CONDITIONAL PROOF] (a) Purity is NOT needed (two primes). Same hypothesis EXP-arith(ε), applied at moduli q1, q2
and Q = q1 q2.
- Unconditional lower bound: Cauchy–Schwarz over ALL scale-N pencils (no disjointness needed) gives, for ANY
  set A,
    E(A) := #conflict pairs at scale N >= |A|^2 N/S^2 - |A| N^2/S.
- Every conflict pair is handled, hence in the same class mod q1 or mod q2. So E(A) <= E_1 + E_2, where
  E_1 = Σ_x e(R_x) over rows R_x := A ∩ (class x mod q1), and E_2 = Σ_y e(C_y) over columns.
- Joint classes z = (x, y) mod Q. Pairs from z, z' differing in BOTH coordinates are unhandled, so they must
  not conflict. The EXP-arith lower bound (kernel >= 2/π) then gives sqrt(ρ_z ρ_z') <= Cε, with
  ρ_z := |A_z|/V_Q and V_Q = S^3/Q^2.
- By Lemma R/C the dense joint classes (ρ_z >= 2Cε) lie in ONE row x0 (or one column). Hence:
  - rows x ≠ x0 have ρ(R_x) <= 2Cε(q2 + 1)V_Q/V_1 ≈ 2Cε/q2;
  - every column has ρ(C_y) <= (1 + 2Cε q1)/q1^2.
- EXP-arith upper bound e(B) <= C D_i |B| (√ρ(B) + ε), with D_i = NS/q_i, then gives:
  - E_1 <= C(NS/q1)(S^3/q1^2 + (√ε + ε)|A|);
  - E_2 <= C(NS/q2)|A|(1/q1 + ε).
- Combining:
    |A| <= C (S^3/q_min^(3/2) + √ε S^3/q_min + S^3/Q + NS).
  This is the same as in the pure case. With D37 and I <= nK^2/S:
    I <= C n^(25/18) for ALL two-prime residue designs, under EXP-arith(ε <= S^(-2/5)) at moduli q1, q2, Q.
  (EQ) is no longer needed.
  - Three or more primes: Lemma R/C fails (intersecting families in X × Y × Z can be large), so not covered.
[PROOF-sketch / negative] (b) Weakening EXP-arith.
- What is used:
  - (i) an UPPER bound on internal conflict pairs for arbitrary subsets of a class (rows and columns);
  - (ii) a LOWER bound (existence of one cross pair) for two dense joint classes.
  (ii) is a positive-density statement and plausibly accessible. (i) must be uniform over subsets, because A is
  arbitrary. Averaged versions do not suffice: the gain comes precisely from non-dense rows having fewer
  internal pairs than the trivial D_1|R_x|.
- Large sieve attempt for (i):
  - Write e(B) <= Σ_g #{(a, b) ∈ B^2 : a ∥ b mod g, |a × b| <= gN}.
  - Conflicts at scale N have g ≈ |a × b|/N up to S^2/N = S^(3/4) (typical angle ~1). These moduli are BEYOND the
    large-sieve range (G^2 = S^(3/2) > S = box side).
  - The 3-D large sieve gives an error ~ S^(9/4)|B| for affine classes, and ~ S^3|B| after the projective loss
    (×g). The requirement is ε D|B| = S^(-2/5) S^(7/4)|B|. So it FAILS by a power.
- So (i) is genuinely an equidistribution statement for orthogonal lattices of integer vectors of height S,
  tested against shells of height ≈ S^(5/4) and uniform over subsets. That is homogeneous-dynamics or spectral
  (SL3/SO(3)) territory, not elementary. [INSTINCT: plausible but deep.]
- Sanity checks of EXP-arith on structured B: sub-classes mod g0, sublattices Λ0(ℓ), single pencils (pairs at a
  different scale). No violation found; the √ρ term absorbs concentrated sets.
Summary:
- The linear model's 7/5 for doubly-spread residue designs breaks to 25/18 given one arithmetic L^2
  equidistribution input.
- What is unconditional: every count-level argument stays at exactly 7/5.
[LIT] (D41) Literature check for EXP-arith (2026-12-24, web search; abstracts and snippets only, not full texts).
Known: ONE-POINT equidistribution (direction of a together with the shape of a^⊥).
- Aka–Einsiedler–Shapira, "Integer points on spheres and their orthogonal lattices", Invent. Math. 206 (2016),
  arXiv 1411.1272. Vectors on spheres, unipotent dynamics; d >= 6, d = 4, 5 with congruence conditions, d = 3 only
  for a restricted set of radii. Einsiedler–Rühr–Wirth (arXiv 1609.03070): shapes of orthogonal lattices, with a
  polynomial error term.
- Ball version (our setting: primitive vectors with |a| <= S): Schmidt's counting of primitive sublattices (1968,
  1998). Horesh–Karasik, arXiv 1903.01560: EFFECTIVE joint equidistribution of the direction, the orthogonal
  lattice and the shortest gcd solution, new for n > 2 (exponent not read). Horesh–Karasik 2012.04508 and
  Aka–Musso–Wieser: general rank.
- What these give: for most a with |a| <= S, the shadow sh(a) (short vectors of a^⊥) is "generic": count,
  direction distribution, residue distribution. This is a statement about each normal separately, averaged over
  ALL normals.
Not found: anything TWO-POINT and uniform over subsets.
- Useful reformulation: a, b conflict ⟺ the rational plane span(a, b) has height |prim(a × b)| <= N ⟺ the
  points [a], [b] ∈ P^2(Q) lie on a common rational line of height <= N.
- So EXP-arith(i) is a spectral-gap / Vinh-type incidence bound for points of height <= S against lines of height
  ≈ N in P^2(Q), after removing the archimedean (Funk-transform) part. Uniform over arbitrary subsets of points:
  an "adelic Vinh bound".
- Per modulus g, P^2(Z/g) has Vinh-type incidence bounds (finite projective planes are expanders). The
  combined adelic/archimedean statement with heights was NOT found (searched: rich lines among rational points of
  bounded height, Szemerédi–Trotter over Q with heights, cross-product gcd distributions).
- Nearby but different: counting rational points on lines and ruled varieties (McKinnon), the determinant method
  (Heath-Brown, Salberger), projective Schwartz–Zippel 2602.23942. These count points on GIVEN lines or
  varieties, not incidence energy for arbitrary sets.
Assessment:
- (ii) (one cross pair between two dense joint classes) is a positive-density statement. One-point
  equidistribution (Horesh–Karasik) does NOT give it directly: two dense sets could a priori use disjoint pencil
  sets. But it is the kind of statement mixing/equidistribution of the SL3 action might give (a "dense sets see
  each other" statement).
- (i) is new territory: an L^2 incidence bound for P^2(Q) with heights. If true with a power saving at these
  scales (S vs N ≈ S^(5/4)), it gives 25/18 for two-prime designs (D40).
(D42) Attacking (ii): "two dense joint classes must have a cross conflict". Simplifications, reductions, and why
it is still hard.
Setting: Q = q1 q2 ≍ S, joint classes z ≠ z' (differing in both coordinates), B ⊂ class z and B' ⊂ class z'
with |B|, |B'| >= εV_Q, where V_Q = S^3/Q^2 ≍ S.
[PROOF] (a) Removing the archimedean part.
- Put G := 2S^2/N (≍ S^(3/4)). If b ∥ b' mod a prime g >= G, then g | b × b', so
  |prim(b × b')| <= |b × b'|/g <= 2S^2/G = N. That is a conflict, whatever the angle.
- So (ii) follows from (ii'): there are b ∈ B, b' ∈ B' and a prime g ∈ [G, 2G] with b ≡ λb' (mod g).
- (ii') has no angular condition, so the Funk-kernel issue disappears.
- Each pair has at most 2 such primes, since |b × b'| <= 2S^2 < G^3.
- Expected number of such pairs: |B||B'| Σ_g g^(-2) ≍ ε^2 S^2/(G log G) ≍ ε^2 S^(5/4)/log S >> 1.
[PROOF] (b) The standard large sieve fails for (ii') by a power.
- CS reduces (ii') to the projective-class variances Σ_{g~G} Σ_c (|B_c| - |B|/g^2)^2.
- The 3-D large sieve bounds these by ≍ G^4|B| (affine (√S + G)^6, then ×g for projective classes). We need
  this below |B||B'|/(G log G), i.e. |B| >~ G^5 = S^(15/4). But |B| <= S.
- The obstruction is the sparseness of B in the ball (size S among S^3 lattice points), not the modulus range
  alone.
[PROOF] (c) The planar analogue IS provable (sanity check that the approach is not vacuous).
- If B, B' lie in one plane w^⊥, then b × b' = det(b, b')·w. For B ⊂ {(1, y)}, B' ⊂ {(x', 1)}, the condition
  is g | 1 - x'y, i.e. x' ≡ y^(-1) mod g.
- Avoiding this for all primes g ∈ [G, 2G] forces X mod g and Y^(-1) mod g to be disjoint, so one of them
  misses >= half of the residues mod every such g.
- The 1-D large sieve (N = S, Q = 2G) gives |X| <= (S + 4G^2)/(cG/log G) ≍ G log G = S^(3/4) log S < εS.
  Contradiction.
- So in a pencil, (ii') holds by the 1-D large sieve. Here the sets are large relative to G.
[PROOF-sketch] (d) Structure of a joint class. class z ∩ B(S) = the primitive points of L_z := Z z~ + Q Z^3
  (index Q^2) in B(S).
- If L_z is well-rounded (λ_i ≍ S^(2/3)), class z is a 3-D lattice box of side M ≍ S^(1/3) in L_z-coordinates,
  and B is a DENSE subset of it.
- But the moduli G ≍ S^(3/4) satisfy G >> M^2 = S^(2/3): even "beyond the range" in the intrinsic coordinates.
- Degenerate z (z ⊥ w mod Q with |w| = O(1), i.e. a short dual vector of L_z) puts essentially the whole class
  in one low-height plane w^⊥.
  - CORRECTED (D43): this is easy only when z and z' share the plane. Then every cross pair conflicts, because
    prim(b × b') = ±w.
  - For different planes w ≠ w' nothing is gained.
  - (c) is only a 1-parameter toy. The honest 2-D version (sparse sets of size S in a planar box of side S) also
    fails the 2-D large sieve: it needs |B| > G^3.
- [Plan] Split each class by the shape of L_z into a planar part (handled by the 1-D large sieve, (c)) and a
  generic part. The generic part needs an equidistribution of "b ∥ b' mod g" for b, b' in two different
  well-rounded lattices of covolume S^2 with g ≍ S^(3/4): the residues of L_z ∩ B(S) in P^2(F_g).
- Heuristic: L_z ∩ B(S) has S points spread over g^2 ≍ S^(3/2) classes, i.e. a sparse "generic" set in
  P^2(F_g). A Weil/Deligne-type bound for the incidence of two such lattice images might be accessible (the
  image of a lattice box mod g is a "box" in a twisted coordinate system, and collisions between two such boxes
  are counted by a Kloosterman-like sum). [INSTINCT]
Status:
- (ii) reduces to (ii'), with no archimedean part.
- (ii') is proven in the planar case and open in the generic case. The generic case is a collision problem
  between two lattice boxes mod primes g ≍ S^(3/4), which suggests exponential-sum methods (Kloosterman /
  incomplete sums over boxes mod g) rather than the large sieve.
- Even full (ii) only supplies half of the D40 argument. Part (i) (the upper bound) remains the deeper missing
  input.
(D43) CORRECTION to D39/D40: the cross-class step needs a sparse-graph statement, and EXP-arith(S^(-2/5)) is
IMPOSSIBLE at modulus Q. The corrected theorem needs only a power saving θ > 0.
[PROOF] (a) Degrees.
- a ∈ class x mod q. Its scale-N neighbours: NS in total, D = NS/q inside its own class, and only D' ≍ NS/q^2
  into any other fixed class x'. The pencils w must satisfy w ≡ x × x' mod q (fraction 1/q), and each pencil
  holds a 1/q fraction of class x' members.
- So in EXP-arith the cross error must be measured against D', not D. Against D the zero-cross-pair threshold
  would be √(ρρ') <= qε, which is useless at q = S^(2/5), ε = S^(-2/5).
- D39 (one prime, pure): D' = NS/q^2 = S^(29/20). Alon–Boppana allows ε >= D'^(-1/2) = S^(-29/40) << S^(-2/5).
  OK; D39(c) stands, read with cross error ε D' √(|B||B'|).
- D40 (two primes): joint classes mod Q ≍ S. The cross degree between joint classes differing in both coordinates
  is d := NS/Q^2 ≍ S^(1/4).
  - Alon–Boppana: for ANY bi-regular bipartite graph of degree d on S + S vertices, the second singular value is
    >= (2 - o(1))√(d - 1). Some test functions then have discrepancy >= c√d √(|B||B'|).
  - So "EXP-arith(ε) at modulus Q" with ε = S^(-2/5) < d^(-1/2) = S^(-1/8) is FALSE as a spectral statement.
  - Even read only as a bi-hole statement, random-like graphs of degree d have bi-holes (B, B' with
    e(B, B') = 0) of density ≍ (log d)/d = S^(-1/4) log S >> S^(-2/5).
  - => D40(a) AS STATED rests on an (almost certainly) false hypothesis. [The typo "(q2+1)" in D40(a) should
    read q2^2 + q2 + 1, giving ρ(R_x) <= Cε. Harmless.]
[CONDITIONAL PROOF] (b) Decoupled hypotheses. For θ ∈ (0, 1):
- (i_θ) Within rows and columns (moduli q_i): e(B) <= C D_i |B| (√ρ(B) + S^(-θ/2)) for all B in one class.
  - D_i = NS/q_i is huge, so spectrally this is not excluded.
- (ii_θ) Bi-hole bound at modulus Q: for joint classes z, z' differing in both coordinates, and B ⊂ z, B' ⊂ z'
  with NO cross conflict at scale N, √(ρ(B)ρ(B')) <= S^(-θ).
- Rerun D40(a) with dense threshold τ = S^(-θ): dense joint classes lie in one row or column (Lemma R/C), so
  ρ(R_x) <= τ + 1/q2^2 off the special row, and
    |A| <= C (S^3/q^(3/2) + S^(3 - θ/2)/q + S^3/Q + NS).
- Optimize (Q = S, I/n = |A|/Q, D37 cap I/n <= qS):
  - q = S^(1/2 - θ/4) gives I/n <= S^e, with e := 3/2 - θ/4.
  - With I/n <= K^2/S: S = K^(2/(1+e)), so I/n <= K^(2e/(1+e)).
  - With K = n^(1/3) (as in D39):
      I <= C n^(1 + 2e/(3(1+e))),   e = 3/2 - θ/4.
  - θ -> 0 recovers 7/5. EVERY θ > 0 gives an exponent < 7/5.
- Values:
  - θ = 2/5 (old): 25/18 ≈ 1.3889, now unreachable.
  - θ = 1/4 (random-graph limit for (ii)): 163/117 ≈ 1.3932.
  - θ = 1/8 (spectral/expander-mixing limit): 331/237 ≈ 1.3966.
- Checks: S^3/q^(3/2) term <= the S^(3-θ/2)/q term at the optimum. NS = S^(9/4) << |A| ≍ S^(5/2 - θ/4).
  Class cap S^2/(qN) >= 1.
[PROOF] (c) What (ii_θ) really is, and the obstruction.
- Universe: d-regular bipartite "conflict graph" between two lattice boxes L_z ∩ B(S), L_z' ∩ B(S) (S points
  each, d ≍ S^(1/4)).
- Degree of b, structurally: admissible pencils = primitive points of the 2-D lattice
    L_b = {c ⊥ b : c ≡ λ(z × z') mod Q}   (covolume ≍ S·Q = S^2),
  with |c| <= N, so ≍ S^(1/2) of them. Each plane c^⊥ meets L_z' ∩ B(S) in a 2-D lattice of covolume ≍ N·Q =
  S^(9/4), giving S^(-1/4) points on average. So the degree is a sum of S^(1/2) rare events.
  - Even REGULARITY of the degree is a shape-equidistribution statement for the 2-D lattices c^⊥ ∩ L_z', i.e.
    Schmidt / Horesh–Karasik type (averaged; plausibly provable from the literature).
- Vertex-expansion route [PROOF]: by CS,
    |N(B)| >= (|B| d)^2 / Σ_v |N(v) ∩ B|^2.
  If Σ_{b1≠b2∈B} codeg(b1, b2) <= (1+η)|B|^2 d^2/V, then |N(B)| >= V(1 - η - V/(|B| d)). This misses B' as soon as
  ρ(B') > η + 1/(τd), i.e. it reaches the random threshold τ ≈ S^(-1/4).
  - But the codegree hypothesis is again an L^2 statement uniform over B (it is ⟨1_B, AA^T 1_B⟩), so it is
    equivalent to a spectral bound on AA^T. No free lunch.
- Trace method: λ^(2k) <= Tr(A^(2k)) needs closed-walk counts up to length ≈ log S, i.e. counts of conflict
  polygons (b0, ..., b_(2k-1)) with every consecutive span of height <= N. For k = 2 (C4 counts) it gives only
  λ <= (V d^2)^(1/4) = S^(3/8) > d. Useless.
Status:
- The honest conditional statement is (b): two-prime residue designs drop below 7/5 given ANY power-saving
  pseudo-randomness of the sparse (degree S^(1/4)) conflict graph between joint classes, plus a within-row L^2
  bound.
- The previously claimed 25/18 is not attainable this way. The best possible output of this method is about
  n^1.393.
- The missing input is a spectral gap for an arithmetic graph of degree S^(1/4) on S vertices. Its edges are
  defined by "the gcd of the cross product exceeds S^2/N". Proving this needs either a trace-method count of
  conflict polygons, or homogeneous dynamics. Neither is available.
(D44) BREAKTHROUGH (in the grid model): CAP CLIQUES. Unconditional bounds for residue designs below 7/5:
  two primes <= n^(15/11), any bounded number of primes <= n^(18/13) [corrected in D45(a); the 29/21 originally
  written here was wrong]. This supersedes the conditional
  D39/D40/D43.
Setting: D37 (grid [K]^3, n = K^3, N = K/4, normals |a| <= S, offsets = residue classes mod squarefree Q >= S,
labels t_q).
- Exponents: K = S^κ, q1 = S^α <= q2 = S^β. The relevant range is κ ∈ [1, 3/2].
[PROOF] (a) Cap-clique lemma.
- Normals a, a' of height <= 2S' with angle <= 2δ', where δ' := N/(16 S'^2), satisfy
  |prim(a × a')| <= |a × a'| <= N. So they CONFLICT.
- Hence for any cap of angular radius δ', A ∩ cap (at height level [S', 2S']) is a clique of the conflict
  graph: every pair must be handled.
- The sphere is covered by <= C S'^4/N^2 such caps.
[PROOF] (b) Clique structure (any number of primes).
- If C is a clique and a0 ∈ C, every b ∈ C shares a class with a0 mod some prime q. So
  C ⊂ ∪_q class_q(a0).
- Refine by labels. Let g(m) := the max size of a sub-clique lying in one class mod m with all m-labels equal.
  Pairs inside it must be handled by primes q ∤ m. So
    g(m) <= Σ_{q ∤ m} min(M_{mq}, q·g(mq)),   g(Q) = 1,
  where M_m := max over caps and classes of #(cap ∩ class mod m ∩ A_nd).
[PROOF] (c) Geometric count M_m. Nondegenerate members: A_nd := {a : λ1(a^⊥) >= T}.
- Fix b0 ∈ cap ∩ class mod m ∩ A_nd. For another such b, b ≡ λ b0 mod m, so m | b × b0, i.e. b × b0 = m w with
  w ∈ b0^⊥ ∩ Z^3 and |w| <= N/m.
- w determines b up to b + j b0, and |j| = O(1) by height.
- 2-D lattice count in b0^⊥ (covolume |b0| ≍ S'):
    M_m <= C (1 + N^2/(m^2 S') + N/(m T)).
[PROOF] (d) Degenerate members.
- a with λ1(a^⊥) <= T lies in a pencil u^⊥ with |u| <= T. Pencils are cliques too, since every pair in u^⊥
  has prim = ±u. The same recursion with Lemma PC counts M^p_m = C(S^2/(m|u|) + 1).
- Two primes: D37's per-pencil cap C(S^2/(q2|u|) + q1). Summing over |u| <= T:
    |A_d| <= C (S^2 T^2/q2 + q1 T^3).
[PROOF] (e) TWO PRIMES.
- Per cap: g(1) <= min(M_q1, q1 J) + min(M_q2, q2 J), with J := M_Q = O(1) once T >= N/Q (N^2/(Q^2 S) <= 1 for
  κ <= 3/2).
- Take T = N/Q = S^(κ-1). Then N/(q2 T) = q1, and N^2/(q2^2 S) <= q1 iff α <= 3 - 2κ. So the column term is
  <= C q1, and per cap <= C q1.
- Hence |A_nd| <= C (S^4/N^2) q1, i.e. I/n = |A|/Q <= C S^(3 - 2κ + α), plus |A_d|/Q, which is smaller.
- The row term can be < q1 only via M_q1, i.e. N^2/(q1^2 S) < q1, i.e. α > (2κ - 1)/3. In that region, choosing
  T to balance the D-term against degenerates gives W <= (8 - 4κ)/3 (checked for κ <= 5/4). So in all cases
    I/n <= C S^V,   V(κ) = min(2κ - 1, (8 - 4κ)/3)   [the 2κ - 1 is I <= nK^2/S].
- The maximum of 1 + V/(3κ) is at κ = 11/10 (q1 = S^(2/5), q2 = S^(3/5)): V = 6/5, so
    I <= C n^(1 + 4/11) = C n^(15/11) ≈ n^1.3636.
- κ ∉ [1, 5/4] is checked separately (gives <= 4/3-ish).
- D37's equality regime (q1 = q2 = √S, S = K^(4/5)) is now IMPOSSIBLE. There the cap count is <= C√S per cap,
  so |A| <= C S^2 instead of S^(5/2).
- Mechanism: at q1 = q2 = √S, a saturated short pencil puts ≍ S^(1/4) members into each cap it crosses. About
  S^(3/4) short pencils cross each cap, but a cap can hold only one class mod q1 (≈ √S normals).
[PROOF, constants depend on r] (f) r PRIMES (any bounded r). Unfold the recursion along chains q_(i1), q_(i2), ...
- Candidate bounds along a chain: m_(k-1)·M_(m_k), where m_k = q_(i1)⋯q_(ik).
- Stop at the first k with m_k >= P0 := N/√S. Then m_(k-1) < P0 and
    m_(k-1) M_(m_k) <= C (m_(k-1) + N^2/(m_k q_(ik) S) + N/(q_(ik) T)) <= C (2P0 + N/T + 1).
  (If Q < P0, the bound is Q.) The number of truncated chains is <= r!. So per cap
    <= C r! (N/√S + N/T + 1).
- [WRONG, corrected in D45(a)] "Degenerates via pencils, same crossing rule: per pencil <= C r! (S/√|u| + 1)".
  This used m^2 in place of m: a class mod m has index m (not m^2) inside a 2-D pencil lattice. So the
  "29/21 at κ = 7/6" conclusion is wrong. The CORRECT r-prime bound is n^(18/13) (D45(a)).
- Caveat: the r! factor. For primes all >= S^c, r <= 1/c and the bound is uniform. Designs with ≍ log S tiny
  primes are NOT covered: the truncation depth is ≍ log S, so r^(depth) is superpolynomial. Open.
Status / honesty:
- All of (a)-(f) are elementary (geometry of numbers in 2-D lattices plus the handled/conflict combinatorics of
  D34/D37). Constants are not tracked. Bulk/boundary effects are ignored, as throughout the grid model (D32).
- What it says: the residue-design ansatz for doubly-spread K22-free point-plane CANNOT reach 7/5 with boundedly
  many primes (two primes <= 15/11, in general <= 29/21). The D34/D38 "borderline feasible" point q1 = q2 = √S is
  killed by archimedean cap cliques, which pencil counting never saw.
- This is evidence (not proof) for P_sp* < 7/5. The full P_sp needs (1) unboundedly many tiny primes and (2)
  NON-residue offset sets.
- [INSTINCT] (2) may also yield to caps. Within a cap all pairs conflict, so the offset sets of a cap's normals
  must be pairwise "line-avoiding". That is a K22-free problem for ≍ |cap| near-parallel plane families, which
  should be much more rigid than the general one.
(D45) Caps beyond two primes; correction; and extending caps to NON-residue designs (the general grid P_sp).
[PROOF] (a) Correction for r primes.
- Pencil lattice: a class mod m inside v^⊥ ∩ Z^3 has index m, so M^p_m = C(S^2/(m|u|) + 1). The crossing
  trick fails there, because the chain term is m_(k-1) + S^2/(q_k|u|).
- Use instead the trivial clique bound: in a pencil (a clique) the t-vectors are distinct, so <= Q members.
- Split members by Λ := λ1(a^⊥) dyadically:
  - the cap bound with anchor λ1 >= Λ gives per cap <= C r!(N/√S + N/Λ);
  - pencils give |{λ1 <= Λ}| <= Λ^3 Q.
- So |A_Λ|/Q <= min(S^(3-2κ)(S^(κ-1/2) + S^κ/Λ), Λ^3). The worst Λ = S^((3-κ)/4) gives S^(3(3-κ)/4). Hence
    V = min(2κ - 1, 3(3 - κ)/4), maximized at κ = 13/11, V = 15/11:
    I <= C_r n^(18/13) ≈ n^1.3846 < n^(7/5)   (r primes, constants C r!).
- The two-prime bound 15/11 (D44(e)) is unaffected: its degenerate part used D37's correct pencil cap.
[PROOF modulo the close-pair caveat in (c)] (b) General reduction (non-residue designs, grid model).
- Each normal a has f_a <= AK planes, well spaced (gaps >= c), I_a ≈ f_a K^2/S.
- Take a cap U of radius δ = N/(16 S^2) and the line through the grid centre in the cap's direction e.
  Pigeonhole over unit cells of that line: some point y0 has >= Σ_{a∈U} f_a/(CK) members with a selected
  plane through the unit ball at y0 (the "location clique").
- Two such planes with angle θ >= C/K meet along a line through the bulk. Its direction v = prim(a × a') has
  |v| <= N. If it carries any lattice point it carries >= 2 grid points, which is a K22.
- So the location clique is a family of pairwise Z^3-DISJOINT planes (globally: (s, s') ∉ Λ_(aa')) through a
  unit ball, with normals in U. Writing L for its max size:
    Σ_{a∈U} f_a <= C K L   =>   I <= C n (S^3/N^2) L   (summing over caps and dyadic heights).
- Volume in a C√S-box around y0 gives L <= C S, which recovers exactly 7/5. Beating 7/5 ⟺ L <= S^(1-ε),
  modulo (c).
- For a single plane per member, Z^3-disjointness is: for each pair there is a prime power p^e || d_(aa') with
  a ≡ λa' mod p^e and the labels (normalized offsets) differing mod p^e. This is EXACTLY the residue-design
  "handled" relation, but with ARBITRARY prime powers per pair.
- So the D44 chain bound applies verbatim when only r prime powers occur: L <= C r! (N/√S + N/T + 1).
[PROOF, construction] 2-adic trees show the chain bound is sharp locally, L ≍ N/√S.
- Put the whole family in one class mod 2, split it by the label mod 2; put each half in one class mod 4,
  split by the label mod 4; and so on to depth k.
- The level-j group has 2^(k-j) members inside one class mod 2^(j+1). The cap∩class capacity
  N^2/(4^(j+1) S) allows 2^k ≍ N/√S.
[PROOF of mechanism, construction] (c) Close pairs: SPATIAL INTERLEAVING is a genuine non-residue mechanism.
- Pairs with θ < C/K need not meet inside the grid: their planes tilt by < C across it. So near-parallel
  families can avoid each other by interleaving positions, with no arithmetic.
- Zigzag construction: m normals on a strip of angular length 1/(4K) and width 1/(Km); member k's planes sit at
  positions j + φ_k with zigzag phases. All pairs are then spatially disjoint in the grid.
  - Needs S^3/(K^2 m) >= m normals in the strip, i.e. m <= S^(3/2)/K.
- Combining with a tree of depth D (clusters as leaves): a leaf cluster must sit in one class mod D. Strip
  capacity then gives m <= S^(3/2)/(KD), so P <= D·m <= S^(3/2)/K. Trees and interleaving do NOT multiply
  in this construction, and the best local value is max(N/√S, S^(3/2)/K) = N/√S for κ >= 1.
- But the reduction (b) cannot see this. Its pigeonhole only bounds P <= L × (cluster size), and naive cluster
  bounds re-allow S. So for general (non-residue) designs the honest status is:
  - REDUCED: P_sp (grid) < 7/5 ⟸ a "cap packing" bound: pairwise Z^3-disjoint plane families plus spatially
    interleaved clusters, with total <= S^(1-ε) per location.
  - SUPPORTED: every construction I can build (trees, interleaving, their combination) gives per-location
    <= C·N/√S. That would mean I <= n^(18/13)-ish for the general grid model.
  - OPEN: (i) unboundedly many prime powers (r! loss); (ii) a proof that interleaving and arithmetic cannot
    combine multiplicatively.
[INSTINCT] Conjecture CAP: per location, any K22-free selection has <= S^(o(1))·N/√S members (θ-clusters counted
with multiplicity). Combined with (b) and the degenerate/pencil bookkeeping, this would give P_sp (grid model)
<= n^(18/13+o(1)), possibly better. Then the "doubly-spread is strictly below 7/5" picture would hold in the
whole grid model, not just for residue designs.
(D46) Conjecture CAP: exact criterion, the single-prime case, and two "no-go" results on how CAP can (not) be proved.
Setting: D45(b) location clique. Origin at a lattice point z0 within 1 of y0. Member = primitive a (in the cap, height ≍ S)
with plane P_a = {a·z = ρ_a}, ρ_a ∈ Z, |ρ_a| <= 2|a|. A := N^2/S (cap size), so √A = N/√S = P0.
[PROOF] (a) Exact disjointness criterion. Let g := gcd(a × b) and V := ρ_b a − ρ_a b ∈ Z^3. Then
    P_a ∩ P_b ∩ Z^3 ≠ ∅   ⟺   g | V   (coordinatewise).
- (⇒) If a·z = ρ_a and b·z = ρ_b, then V = (b·z)a − (a·z)b = z × (a × b) = g (z × w), where a × b = g w.
- (⇐) V·w = 0. Since w is primitive, z ↦ z × w maps Z^3 ONTO w^⊥ ∩ Z^3. Write V = g u, take z0 with z0 × w = u.
  Then z0 × (a × b) = V gives (z0·b) a − (z0·a) b = ρ_b a − ρ_a b, so z0·a = ρ_a and z0·b = ρ_b.
- So the pair is disjoint ⟺ ∃ p: v_p(ρ_b a − ρ_a b) < v_p(a × b). This is the residue-design "handled" relation with
  arbitrary prime powers, now with no class representatives or labels to choose.
- Equivalent forms:
  - lift â := (a, ρ_a) ∈ Z^4: disjoint ⟺ content(â ∧ b̂) < content(a ∧ b);
  - mod p: a, b lie on one line through O = (0:0:0:1) in P^3(F_p) but are different points of it (handled at p);
  - neighbour form: if z ∈ P_a and z + f ∈ P_b (f ∈ Z^3), the planes are disjoint ⟺ gcd(a × b) ∤ a·f.
- Layer view (from a's side, z0 ∈ P_a): P_b meets the layer {a·z = j} in lattice points ⟺ j ≡ j_b (mod g_ab),
  where j_b ≢ 0 (mod g_ab) is fixed by b. Disjointness from P_a is exactly j_b ≢ 0.
[PROOF] (b) One prime: no r! loss. Suppose every pair is handled at a power of ONE prime p.
- Let h(e) := the largest valid sub-family inside one class mod p^e with all labels equal mod p^e.
- In such a family every pair has v_p(g) >= e and equal labels mod p^e. So it is handled only if v_p(g) >= e + 1,
  i.e. ALL pairs lie in one class mod p^(e+1). Hence the whole family lies in a single subclass, and its labels mod
  p^(e+1) take <= p values:
    h(e) <= p·h(e+1),   h(e) <= M_(p^e).
- So L = h(0) <= min_e p^e M_(p^e) <= C(√(pA) + N/T + 1). This is the tree bound, with no chain enumeration.
- Two primes are the same: two equivalence relations whose union is complete have one of them complete.
  (If x, y are in different E1-classes then x ~2 y; any two points in one E1-class are both ~2 to a point of
  another E1-class.)
- So the D44 loss comes only from >= 3 primes acting "at the same level".
[PROOF] (c) No-go 1: the abstract capacity recursion cannot prove CAP.
- The abstract capacity model is all D44(b)/(f) uses:
  - each prime gives a class map and a label map to F_q;
  - a joint class mod m holds <= M_m = C(1 + A/m^2 + N/(mT)) members;
  - every pair has a prime with equal class and different labels.
- AFFINE-PLANE NET.
  - Points X = F_B^2. Assign the B + 1 parallel classes of AG(2, B) to B + 1 distinct primes q ∈ [Q, 2Q].
  - The class at q_i is the line of parallel class i through the point. The label at q_i is a coordinate that is
    injective on those lines.
  - Every pair lies on exactly one line, with distinct labels there, so it is handled.
  - Joint classes over >= 2 primes have <= 1 point.
  - Constraints: B + 1 <= π(2Q) − π(Q) and B <= A/(4Q^2). Take Q ≍ (A log A)^(1/3), B ≍ Q/log Q:
      |X| = B^2 ≍ A^(2/3)/(log A)^(4/3) >> √A.
- So any proof of CAP must use more than capacities. Either the classes must be realizable by actual lattice points
  of the needle, or the one-integer label constraint (|ρ_a| <= 2S) must be used: by (a), every label of a comes from
  the single integer ρ_a.
- In the net each member needs prescribed residues mod ≍ Q/log Q primes, i.e. ρ_a mod Q^(Q/log Q) >> S. A random or
  greedy choice of ρ succeeds only if |X| <~ Q, which gives |X| <~ √A again. [the greedy part is a heuristic]
[PROOF] (d) No-go 2: the volume bound is the LP optimum.
- Fractional relaxation of the location packing: weight x_(a,ρ) on candidate planes (a in the cap, plane through the
  unit ball), with Σ_ρ x_(a,ρ) <= 1 per normal and Σ (planes through z) <= 1 per lattice point z.
- Uniform weights x = c'S/(A|a|) are feasible: through each z near y0 each normal has exactly one plane. This gives
  value ≍ S, and volume gives <= CS. So the fractional optimum is Θ(S).
- Beating 7/5 via the location reduction is therefore purely an INTEGRALITY phenomenon (as for Kakeya-type packings).
  Volume plus capacities, used separately, give min(S, [capacity optimum >= A^(2/3−o(1))]).
[PROOF, constructions] (e) What nets look like in the needle.
- Curves: a_t = v0 + t v1 + t^2 v2 with det(v0, v1, v2) = ±1 gives a_s × a_t = (t − s)(...), and the criterion (a)
  becomes "(t − s) ∤ (ρ_t − ρ_s)" (2-point interpolation by integer quadratics).
  - So T = evens, ρ_t = t/2 is fully valid, and ANY T with gaps >= 2 is a net (pairs handled by primes of t − s,
    non-nested).
  - But staying in the cap with |a_t| ≍ S forces |T| <~ √S (|v2| >= 1 and |v2|t^2 <~ S, or the perpendicular drift
    is too large). So curve nets are far below √A.
- Affine slices: on H = {a·w = 1}, gcd(a × b) = content(a − b) (Za + Zc' is saturated). The criterion becomes the
  2-D model "content(Δp) ∤ Δρ".
  - If H ⊃ the needle direction (e.g. w = e1), the members have λ1(a^⊥) <~ W = N/S, and pencils around lattice-free
    lines (e.g. planes z1 + y z3 = y/2, y ∈ [S, 2S], all containing {z1 = 0, z3 = 1/2}) give L ≍ S.
  - That is exactly the N/T term (degenerate members). Consistent with D45; no contradiction.
Status:
- CAP (nondegenerate part) is equivalent to an integrality statement that must use (i) lattice realizability of the
  class structure, or (ii) the single-integer labels ρ_a, jointly with the capacities.
- Known to hold: one prime (b), two primes (b) / D44, boundedly many large primes (D44(f)).
- The natural next test is the REALIZABILITY OF NETS: can X ⊂ needle (nondegenerate, |X| >> √A) have gcd(a × b) > 1
  for all pairs without being mostly inside one class mod one small prime?
  - In the slice model this is "P ⊂ Z^2 with no primitive difference": a 2-D analogue of the pairwise non-coprime
    problem (whose 1-D extremal set is the evens).
  - [INSTINCT] a stability theorem ("no primitive difference and |P| >> box^(1/2) ⇒ P is mostly in one coset of
    pZ^2, or on few lines") would make every large valid family nested, and nested families obey (b)'s
    tree bound.
[PROOF of the arithmetic; realizability OPEN] (f) THE NET THREAT: at the critical exponent nets saturate the volume
bound. This DOWNGRADES CAP.
- At κ = 5/4 (the D45(b) balance point of L <= S against I <= nK^2/S): A = N^2/S ≍ S^(3/2).
- The affine-plane net of (c) uses Q ≍ A^(1/3) ≍ √S and ≍ √S/log S primes q ∈ [√S, 2√S]. Blocks are full
  cap∩class_q (capacity A/q^2 ≍ √S), and |X| ≍ S/(log S)^2. That is the VOLUME BOUND up to logs.
- In general, inserting L <= A^(2/3) into I <= C n (S^3/N^2) L gives I/n <= S^((7 − 2κ)/3). This meets the 2κ − 1
  ceiling exactly at κ = 5/4. So "capacities only" reproduces 7/5 exactly; nothing to spare.
- Reading:
  - D44's two-prime kill of the D37 equality regime (q = √S) is NOT robust. With ≍ √S/log S primes of size ≍ √S
    arranged as an affine plane, a cap could hold ≍ S/log^2 members instead of ≍ √S.
  - The r! in D44(f) may be the truth rather than a technicality.
- Realizability in the needle (κ = 5/4: S × S^(1/4) × S^(1/4), A ≍ S^(3/2) points) requires:
  - X with |X| ≍ S/log^2 that is a CLIQUE of the graph "x ~ y ⟺ x × y has a prime factor in [√S, 2√S]". That graph
    has degree ≍ S/log S and edge density ≍ 1/(√S log S).
  - Equivalently: for two blocks of x at different primes, the ≍ S/log^2 cross pairs must ALL share a third prime.
    Generically each does with probability ≍ 1/(√S log S).
  - Joint classes mod q1 q2 are lattice cosets of covolume ≍ S^2 > vol(needle) ≍ S^(3/2). So the net needs almost
    every such coset (over all pairs in X and all prime pairs) to be "special" (λ1 relative to the needle <= 1),
    while Siegel-typical cosets are special with probability ≍ S^(-1/2).
  - Polynomial families give such identities only in 1-D (content(a_s × a_t) ⊇ (t − s)), and 1-D curves are
    capped at ≍ √S (e).
  - [INSTINCT] nets are NOT realizable. Proving it is a two-point equidistribution statement for needle points in
    P^2(F_q1) × P^2(F_q2) on SPARSE sets (|X| ≍ S of A ≍ S^(3/2)). This is the same kind of input as D42 (ii'):
    there with g ≍ S^(3/4), here with primes ≍ √S. The large sieve fails here too (error S^2|X| vs needed |X|^2).
- The one-integer label constraint (ρ_a) does not obviously kill nets either. Each member must avoid ≍ S/log^2
  forbidden APs of modulus ≍ √S. That is impossible for "independent" APs (total forbidden mass S^(3/2) >> S), but
  structured coincidences are not excluded. [heuristic]
Status update:
- Conjecture CAP (S^(o(1))·√A per location) is now DOUBTFUL as stated. The honest dichotomy for the general grid
  model is:
  - (N1) nets of ≍ √S primes are not realizable (two-point sparse equidistribution) ⇒ some saving below 7/5;
  - (N2) nets are realizable and label-consistent ⇒ the grid-model analysis cannot beat 7/5, even with arbitrary
    arithmetic.
- In either case the critical configuration for P_sp at the grid level is now IDENTIFIED: affine-plane nets of
  ≍ √S/log S primes of size ≍ √S, at S = K^(4/5).
(D47) Killing single-scale nets: anchor lemma, triangle lemma, large-prime theorem, cross-block sieve.
Setting as in D46. Write g_xy := gcd(x × y). For an anchor x, Γ_x := x^⊥ ∩ Z^3 has covolume |x| ≍ S; x is
NONDEGENERATE if λ1(Γ_x) >= T. Measure in Γ-units (spacing ≍ √S for nondegenerate x): v_y := y × x ∈ Γ_x has
|v_y| <= N, i.e. radius √A in Γ-units.
[PROOF] (a) Slab coordinates.
- Extend x to a basis (x, b1, b2) of Z^3 and write y = t x + m b1 + n b2. Then y × x ↔ (m, n), so g_xy = gcd(m, n).
- The cap becomes {(t, m, n): (m, n) in a disc of Γ-radius ≍ √A, t ∈ α1 m + α2 n + [1, 2]}, with α real: a thin
  sheared slab over a 2-D disc.
- y × y' = (m n' − n m', n t' − t n', t m' − m t').
[PROOF] (b) Anchor lemma. Let y × x = g w and y' × x = g' w', with w, w' ∈ Γ_x.
- If p | g_yy' and p ∤ g g', then p | det_Γ(w, w') := (w × w')·x/|x|^2, and |det_Γ(w, w')| <= |w||w'|/|x|.
- Proof: y' ≡ c y (mod p) gives g' w' ≡ c g w (mod p), so w × w' ≡ 0 (mod p). Use w × w' = det_Γ(w, w')·x
  (x primitive).
- Also: a prime dividing g_yy' divides both g, g' or neither (ultrametric: ~_p is an equivalence relation).
[PROOF] (c) Triangle lemma. Let x, y, z be cap members that are NOT coplanar. Then
    g_xy · g_yz · g_xz <= (A/8) · gcd(g_xy, g_yz, g_xz).
- |det(x, y, z)| = |x·(y × z)| <= |y × z| · |x| · angle(x, span(y, z)) <= (N/2)(4Sδ) = N^2/(8S).
- For each p, the three valuations are (m, m, M) with M >= m (ultrametric). Write x ≡ λ y mod p^m and y ≡ ν z mod
  p^M. Then det(x, y, z) = det(x − λy, y − νz, z), which is divisible by p^(m+M).
- So Π_p p^(m_p + M_p) <= |det| <= A/8, and Π p^(m_p) = gcd(g_xy, g_yz, g_xz).
[PROOF] (d) Theorem L (large primes are harmless).
- Hypotheses: every pair of a valid nondegenerate family X is handled at a prime > P0 := (A/8)^(1/3), and
  T > N/P0^2, so joint classes mod pq with p, q > P0 are trivial.
- Conclusion: |X| <= A^(1/3) + N/(P0 T) + 1, or X lies in one pencil.
- Proof.
  - Anchor x: each y has a unique handler p_y with y ~ x, since joint classes are trivial.
  - For non-coplanar y, y' with p_y ≠ p_y': the handler of (y, y') is a third prime (it cannot be p_y, by the
    joint-class argument). Each of the three primes appears with (m, M) = (0, >= 1) in exactly one content. So
    (c) gives P0^3 < A/8. Contradiction.
  - So p_y = p(x) for all y (off a single pencil through x), and by symmetry one prime p handles every pair.
  - v_p(g) = 1, since p^4 > A. So labels are distinct mod p, and |X| <= min(p, M_p).
- Compare: trees give √A. So only primes <= A^(1/3) can build anything large.
[PROOF modulo the standard 2-D arithmetic large sieve] (e) Cross-block sieve.
- Setup: x nondegenerate; B_i ⊂ X ∩ class_(q_i)(x) (i = 1, 2, q1 ≠ q2). Their w's lie in Γ-discs of radius
  r_i = √A/q_i, and |det_Γ(w, w')| <= r1 r2.
- Hypothesis: every non-coplanar cross pair is handled at a prime >= P.
- Then D = det_Γ = p k with |k| <= r1 r2/P. So every prime ℓ ∈ (r1 r2/P, P) satisfies ℓ ∤ D: the direction sets of
  B1 and B2 in P^1(F_ℓ) are DISJOINT and avoid 0, and one of them misses >= (ℓ + 1)/2 classes (ω(ℓ) >= ℓ^2/2).
- The 2-D large sieve with L = √r (r = max r_i, needing P >= 2 r^(3/2)) gives
    min(|B1|, |B2|) <= C r^(3/2) log r.
- Corollary [PROOF]: SINGLE-SCALE NETS ARE NOT REALIZABLE.
  - In the D46(c)/(f) net all handlers lie in [Q, 2Q], Q = A^(1/3)/C (Q > A^(1/3)/2 is already excluded by (d)).
  - Then r ≍ C^(3/2)√Q, r1 r2/P <= C^3, and the sieve gives blocks <= C^(9/4) Q^(3/4) log Q, while the net needs
    blocks ≍ Q/log Q.
  - So the "7/5 up to logs" threat of D46(f) needs a genuinely MULTI-SCALE structure.
- What (b)–(e) say together:
  - Cross pairs between two blocks of an anchor can only be handled at primes dividing det_Γ <= r1 r2.
  - If the blocks are big (>> r^(3/2)), the cross handlers must be < 2 r^(3/2).
  - So relative to any anchor, the handler scale must DROP from block level to cross level. This is a
    hierarchical, tree-like structure, but forced by the sieve rather than assumed.
[INSTINCT] Scale induction.
- Iterating (e) should show that a large valid family has a nested scale hierarchy q_1 > q_2 > ... in which each
  level's blocks are <= r^(3/2) unless the next level's primes are smaller. The chain product is bounded by
  capacity as in D46(b).
- Plausible outcome: L <= S^(o(1)) · max(√A, A^(3/8)-type terms). That would restore a CAP-type bound below S at
  κ = 5/4, i.e. P_sp (grid) < 7/5.
- To be attempted next. The dangerous case is many SMALL primes (<= S^ε) at the bottom of the hierarchy, where the
  sieve range (r1 r2/P, P) is empty.
[PROOF-sketch] (f) All handlers >= P0 ≍ A^(3/10) ⇒ |X| <= A^(0.65 + o(1)).
- (e) applies to every pair of anchor blocks when P0^(5/2) > 2A^(3/4). Hence all blocks but one are
  <= β(q) = C(√A/q)^(3/2) log. Summing with the capacities A/q^2:
    |X| <= A/P0^2 + A^(7/8) P0^(-3/4) + A^(3/4) P0^(-1/2)   (times S^ε)   =   A^(0.65+o(1)) at P0 = A^(3/10).
- At κ = 5/4 this is S^0.975 < S: a (tiny) power saving for designs without small primes.
- Caveat 1: "coplanar with x" cross pairs (shared direction lines through 0 in Γ_x, i.e. pencils through x) must be
  removed before sieving. Each such line carries <= √A members; many shared lines are not yet controlled.
- Caveat 2: Γ_x is assumed well-rounded (λ1 >= S^(1/2−ε)). Below that, the D45 pencil accounting gives N/λ1 <=
  √A S^ε anyway.
- So the open core of CAP is now: SMALL primes (< A^(3/10)) mixed with larger ones, plus the pencil caveat.
(D48) Scale induction, round 1: a gap in D47(e) found and repaired, the exact profile F(A, P), and why the medium window
is the entire problem.
Notation:
- F(A, P) := max size of a valid nondegenerate location family in which every pair has SOME handler prime >= P.
- Q0(P) := √A (2/P)^(2/3), so that blocks at primes q >= Q0 have Γ-radius r = √A/q with 2 r^(3/2) <= P (the D47(e)
  sieve threshold).
- Anchor x; y × x = g w and y' × x = g' w' with w, w' primitive in Γ_x; h := g_yy'.
[PROOF] (a) Strict-max anchor lemma, and shallow handling.
- det(x, y, y') = ± g g' det_Γ(w, w'), from (y × x) × (y' × x) = ±det(x, y, y')·x with x primitive.
- At each p the valuations of (g, g', h) are (m, m, M) in some order, M >= m, and p^(m+M) | det(x, y, y') (D47(c)).
- Strict max: if v_p(g) = v_p(g') = m < M = v_p(h), then p^(M−m) | det_Γ(w, w'). D47(b) is the case m = 0.
- Shallow handling: suppose (y, y') is handled at p but v_p(h) is NOT the strict maximum. Then v_p(h) = m >= 1, so p
  divides all three contents, AND p also handles (x, y) or (x, y').
  - Proof: x, y, y' lie in one class mod p^m. Write y ≡ c_y x (mod p^m) and set the label λ_y := ρ_y/c_y mod p^m.
  - Then ρ_y' y − ρ_y y' ≡ c_y c_y' (λ_y' − λ_y) x (mod p^m), with x primitive, so (y, y') is handled at p ⟺
    λ_y ≢ λ_y' (mod p^m).
  - Then λ_y or λ_y' differs from λ_x mod p^m, say λ_y. The same congruence for (x, y) gives v_p(V_xy) < m <= v_p(g),
    i.e. (x, y) is handled at p.
[PROOF] (b) A GAP in D47(e), and its repair.
- Gap: D47(e) wrote "D = det_Γ = p k" for the handler p of a cross pair. By (a) this holds only if the handling is
  strict-max (e.g. p ∤ g g'). A shallow handler p | g, g' gives no divisibility of det_Γ.
- Count lemma [PROOF]: for nondegenerate x, #{y : g_xy >= G} <= C (A/G + (N/T) log N).
  - v_y = g w determines y up to O(1): y + t x stays in the cap for O(1) values of t.
  - Count the w ∈ Γ_x with |w| <= N/g, summed over g >= G.
- Exceptional set E := {y : g_xy has a prime q >= Q0 AND another prime >= P}. Then
    |E| <= C (A/(Q0 P) + (N/T) log N) = C (√A P^(−1/3) + (N/T) log N).
- Repair: take y ∈ B_q1 and y' ∈ B_q2, with q1 ≠ q2 >= Q0, both outside E. The only prime >= P dividing g is q1, and
  the only one dividing g' is q2.
  - A shallow handler p >= P would divide both g and g', and no such prime exists.
  - Since every pair has a handler >= P (hypothesis), the cross pair has a strict-max handler p >= P, and p | det_Γ(w, w').
    This is exactly what D47(e) needs.
- D47(e)'s conclusion and D47(f)'s A^(0.65) survive: |E| <= A^(0.4) at P = A^(3/10). The pencil caveat (shared axes)
  is still open.
[PROOF modulo the pencil caveat and the 2-D large sieve] (c) The profile of F(A, P).
- Decomposition: every y ≠ x lies in some block B_q with q >= P a handler of (x, y), and
  |B_q| <= cap(q) = C(1 + A/q^2 + N/(qT)).
- Big blocks (q >= Q0' := max(Q0, P)). Let q* be the largest block. For q ≠ q*, (b) + D47(e) give
  |B_q| <= min(β(min(q, q*)), cap(q)), with β(q) = C (√A/q)^(3/2) log.
  - Summing: big total <= C (A^(3/4) Q0'^(−1/2) + A^(7/8) Q0'^(−3/4) + A/Q0'^2) S^ε.
- Medium blocks (P <= q < Q0): only capacity is available, Σ A/q^2 ≍ A/(P log P).
- Result:
    F(A, P) <= S^ε · ( A^(7/8) P^(−3/4) )             if P >= A^(3/10)   [no medium window];
    F(A, P) <= S^ε · ( A/P + √A P^(1/2) )            if P <  A^(3/10);
  plus N/T and |E| in both cases.
- Against the volume target A^(2/3) (κ = 5/4):
  - the first branch is below it for every P >= A^(3/10) (this is D47(f));
  - the second is below it only for P > A^(1/3), i.e. never inside its own range.
- So the open core is EXACTLY the medium window: anchors whose blocks sit at primes P <= q < Q0(P) ≍ √A P^(−2/3).
  Here the cross determinants det_Γ ≍ r1 r2 > P^2, and "det has a prime factor >= P" is no longer sieveable.
[PROOF] (d) Why the naive scale induction fails, precisely.
- A medium block B_q is a family inside one class mod q. It inherits the triangle lemma, the count lemma, the sieve and
  the capacities with A replaced by A/q^2: contents are divisible by q, and det(x', y, y') by q^2.
- EXCEPT: pairs inside B_q may be handled SHALLOWLY at q (labels differ mod q), and by (a) these carry no determinant
  information. Removing them needs label-fixed sub-instances, i.e. points of P^3(Z/q) on the line through O; there are
  up to q of them.
- So the honest recursion is F(A) <= Σ_{medium q} q·F*(A/q^2), where F* is the label-fixed version. With F ≍ A^α,
  Σ_q q^(1−2α) converges only for α > 1.
- For ONE prime per level it is exactly the tree identity q·(A/q^2)^(1/2) = √A (critical). So no slack is lost per level,
  but no summation over several medium primes at one level is affordable.
- Hence an induction must prove that at each anchor only S^(o(1)) medium primes are "active". This is a many-prime,
  geometric version of D46(b) ("two equivalence relations covering all pairs ⇒ one does"), which is false
  combinatorially for >= 3 relations (D46(c) nets). So it must again use the sieve or the triangle lemma.
[PROOF that the tool fails; not a construction] (e) Multi-scale nets are not killed by (b)–(c) as they stand.
- In an AG(2, B) net with b parallel classes on small primes (< the sieve threshold), the best complete bipartite
  "all-large-handler" sub-blocks Y × Z of two lines have, from the counting alone, min(|Y|, |Z|) ≍ B/(2b).
- The sieve then only forces B <~ b·r^(3/2). With b ≍ A^(3/10) small-prime classes this allows B ≍ A^(1/3), i.e.
  |X| ≍ A^(2/3) = the volume bound.
- So a "small-prime-contaminated" affine-plane net is the surviving threat. Killing it needs either sub-block extraction
  beyond counting (additive or multiplicative structure of the bad-slope set) or a sieve that tolerates a small
  intersection of residue images.
[INSTINCT] Next target (Conjecture M): for each anchor x and each dyadic range [Q, 2Q] of medium primes, the blocks in
that range carry <= S^(o(1))·max_q |B_q| members outside a set of size A^(2/3−ε).
- Feed (c)/(d) with this and the recursion closes below A^(2/3).
- The natural attack is a sieve on the PAIRS (block, block) of one anchor. Cross handlers p >= P must divide
  det_Γ(w, w'), which has size <= r1 r2 = A/(q1 q2). (The triangle lemma's bound p <= A/(8 q1 q2) is the SAME
  information, nothing extra.)
- So the condition is only "every cross det_Γ has a prime factor >= P", with cofactor up to r1 r2/P >> 1. That is a
  rough-divisor condition on a bilinear form, much weaker than D47(e)'s "det/p is tiny".
- A bilinear (Bombieri–Iwaniec / Duke–Friedlander–Iwaniec type) sieve might still exploit it: a random integer of size
  D has no prime factor >= P with probability ρ(log D/log P) > 0. So a positive proportion of cross pairs SHOULD fail,
  unless the w's are arithmetically special. [INSTINCT: this is the D46(f) sparse two-point equidistribution input
  again, now with the moduli inside det_Γ.]
(D49) Robust cross-block sieve: pencil caveat removed, ALL affine-plane nets killed, and the residual reduced to
medium-prime concentration.
Setting: anchor x, nondegenerate, Γ_x well-rounded (D47(f) caveat 2 still assumed). Blocks Y ⊂ B_q1, Z ⊂ B_q2, q1 ≠ q2.
Write r := √A/min(q1, q2) (Γ-units), P := 2 r^(3/2), L := √r. For y write y × x = g_y w_y, w_y ∈ Γ_x primitive,
|w_y| <= r.
Call a cross pair (y, z) GOOD if it has a strict-max handler p >= P (D48(a)). Then p | det_Γ(w_y, w_z) ≠ 0, so no prime
ℓ ∈ [L/2, L] divides det_Γ (|det_Γ| <= r^2, and r^2/P < L/2). Call it BAD otherwise. Split the bad pairs into β_cop
(coplanar: w_y = ±w_z) and β_nc (the rest).
[PROOF modulo the standard 2-D large sieve] (a) Theorem R (robust sieve).
    |Y||Z| <= C ( r^3 log^2 r + β_nc log r + √r·β_cop log r ).
- Proof.
  - For a prime ℓ let Y_c (c ∈ P^1(F_ℓ)) count y with w_y ≡ c, and let V_ℓ(Y) := Σ_c (Y_c − |Y|/(ℓ+1))^2.
  - Coarsening F_ℓ^2 \ 0 to P^1 (Cauchy–Schwarz over the ℓ − 1 points of a class) plus the 2-D large sieve on a box of
    side 2r with moduli <= L give Σ_(ℓ <= L) ℓ V_ℓ(Y) <= C (√r + L)^4 |Y| = C r^2 |Y|.
  - A good pair never has ℓ | det_Γ, so Σ_c Y_c Z_c = β_ℓ := #{bad pairs with ℓ | det_Γ}.
    Also Σ_c Y_c Z_c >= |Y||Z|/(ℓ+1) − √(V_ℓ(Y) V_ℓ(Z)).
  - Multiply by ℓ, sum over primes ℓ ∈ [L/2, L], and apply Cauchy–Schwarz:
      (L/log L)|Y||Z| <= C r^2 √(|Y||Z|) + C Σ ℓ β_ℓ.
  - A non-coplanar pair has det_Γ ≠ 0 with O(1) prime factors in [L/2, L]. A coplanar one is divisible by all of them.
    So Σ ℓ β_ℓ <= C(L β_nc + L^2 β_cop/log L). Rearranging gives the claim.
- D47(e) is the case β = 0. The new point is TOLERANCE: a bad fraction up to ≍ 1/log r costs nothing.
[PROOF] (b) The pencil caveat (D47(f) caveat 1) is REMOVED.
- Coplanar cross pairs have w_z = ±w_y. For fixed y the z on that pencil have z × x ∈ Z w_y, so there are <= C r/|w_y|_Γ
  <= C r of them (well-rounded Γ_x). Hence β_cop <= C r min(|Y|, |Z|).
- Plugging into (a): the √r β_cop term forces only max(|Y|, |Z|) <~ r^(3/2) log. This is the same order as the main term.
- So D47(e)/(f) and D48(c) hold with no pencil assumption. Only the well-roundedness caveat (handled by D45's N/λ1
  accounting) remains.
[PROOF] (c) Per-block exceptional sets (sharper than D48(b)).
- Shallow handling at a prime p > r between the two blocks needs p | g_y with p ≠ q1.
- #{y ∈ B_q1 : g_y/q1 has a factor >= h} <= C Σ_(k >= h) (r1^2/k^2 + r1/k) <= C (r1^2/h + r1 log r1).
- With h = r this is <= C r log r per block. Removing these points costs <= r log r << r^(3/2). Shallow pairs at
  primes <= r are simply counted as bad.
[PROOF modulo the 2-D large sieve; nondegenerate, well-rounded anchor] (d) Theorem N: AFFINE-PLANE NETS ARE NOT
REALIZABLE. Let X be an AG(2, B) design: the B + 1 parallel classes are assigned distinct primes, and every pair is
handled at the prime of the line joining it. Then |X| = B^2 <= A^(3/5 + o(1)).
- Proof.
  - Take the two lines through x whose classes carry the two LARGEST primes. Then min(q_i, q_j) >= p_B ≍ B log B,
    so r <= √A/(B log B).
  - Remove the (c)-exceptional points.
  - Cross pairs on a line of a class with prime < P are bad. There are b <= π(P) such classes, each a perfect matching
    between the two lines, so β_nc <= bB <= C r^(3/2) B/log r. All other cross pairs are good: their handler is >= P > r,
    and shallow handling there was removed in (c).
  - (a) + (b) give B <= C r^(3/2) log r. Hence B^(5/2) <= C A^(3/4) polylog, i.e. B <= A^(3/10+o(1)).
- This covers EVERY prime assignment: single-scale nets (D47(e)), multi-scale nets, and the "small-prime-contaminated"
  nets of D48(e), which are now dead.
- At κ = 5/4: A^(3/5) = S^(9/10) < S. The D46(f) threat is fully removed for net-shaped designs.
[PROOF] (e) Threshold-free form, and what remains. No hypothesis on handler sizes is needed.
- A pair handled only at primes p ∈ (r, P): y ≢ x (mod p) (else shallow, removed in (c)), so z lies in the joint
  class {≡ x mod q2, ≡ y mod p}. That is a class mod p q2 of capacity <= C(1 + A/(p q2)^2 + N/(p q2 T)) <= C S^ε.
  - So these pairs number <= C S^ε π(P) min(|Y|, |Z|), and in (a) they only force min(|Y|, |Z|) <= S^ε r^(3/2).
- Hence, for ANY valid family, ANY such anchor and ANY two of its blocks:
    min(|Y|, |Z|) <= S^ε r^(3/2) log r   unless   β_small(Y, Z) >= c |Y||Z|/log r,
  where β_small counts cross pairs y ∼_p z for some prime p <= r.
  [Pairs with y ∼_p z at p ∈ (r, P) are already absorbed. "Handled at p" implies ∼_p.]
- The residual is therefore MEDIUM-PRIME CONCENTRATION: Y and Z sparse (≍ r^(3/2+δ) points in discs of radius r)
  that share classes mod primes p ∈ (p0, r] far more often than at random.
  - For tiny primes p <= p0 = O(1), restrict Y and Z to DIFFERENT classes mod each p <= p0. This costs only a factor
    C(p0), and those primes then cannot handle cross pairs. [PROOF]
  - Random sparse sets share a class mod p with probability ≍ 1/p^2, so Σ_(p > p0) 1/p^2 ≍ 1/p0 < c/log r FAILS
    for p0 = O(1). So "equidistributed" is NOT enough for the crude criterion.
  - Here the refined criterion (Σ_ℓ ℓβ_ℓ <= θ(L/log L)|Y||Z| with θ < 1) is what is needed. It asks for independence
    of "∼_p" and "ℓ | det_Γ" at moduli pℓ <= r^(3/2): one step beyond the large sieve range.
  - Seen from another anchor y, a concentrated pair of blocks is a block of y at the medium prime p containing much of
    B_q1 ∪ B_q2, i.e. a NESTED (tree-like) level, which D46(b) handles losslessly when it is the only prime at that
    level.
[INSTINCT] So Conjecture M (D48) is now equivalent in spirit to "concentration at a medium prime ⇒ nesting". The next
attempt is a double-anchor argument: run (e) from x, and for concentrated pairs switch the anchor to the concentrating
class and recurse, charging the loss to the tree identity q·(A/q^2)^(1/2) = √A.
(D50) Double-anchor recursion, round 1: a robust "two equivalence relations" lemma, the one-small-prime model, and the
exact obstruction (two-part doubling).
[PROOF] (a) Reformulation of concentration: it is a BEATTY phenomenon.
- In the anchor basis (x, b1, b2), y = (t, m, n) with (m, n) = g_y w_y and t = α·(m, n) + O(1) (D47(a)).
- For p ∤ g_y g_z, y ∼_p z ⟺ (t, m, n) ∝ (t', m', n') (mod p). That is: p | det_Γ(w_y, w_z) (directions agree mod p)
  AND the Beatty values t, t' agree with the ratio.
- So strict-max small-prime concentration needs coherence of ⌊α·(m, n)⌋ mod p on sparse adversarial sets. Lattice
  sieves (which see only (m, n)) cannot bound it: for random directions Σ_(p <= r) Pr[p | det] ≍ log log r >> 1.
  This is why D49(e)'s residual is beyond the large sieve.
[PROOF modulo the 2-D large sieve, nondegenerate well-rounded anchors] (b) Cross-free lemma (robust D46(b)). Inside a
node N (scale A_e), take an anchor x and a partition of N into "parts" such that pairs in DIFFERENT parts are never
handled at primes <= r. Form cells (q, c) := B_q(x) ∩ part c, for blocks at q >= P > A_e^(1/4) (so r < P for every
block).
- Two cells (q1, c1), (q2, c2) with q1 ≠ q2 and c1 ≠ c2 satisfy min <= S^ε (√A_e/min(q1, q2))^(3/2) (D49(a), (e)).
- Hence the big cells lie in ONE row or ONE column.
- The non-star cells total E_e <= C S^ε (p A_e^(7/8) P^(−3/4) + √A_e + (N/T) log). Here a row has <= p^2 + p + 1
  parts (in (c) the parts are P^2-subclasses), and Σ_q min(cap(q), p^2 β) ≍ √(A_e p^2 β) = p √(A_e β).
- This is D46(b) ("two equivalence relations covering all pairs ⇒ one is complete"), made robust: blocks of an anchor
  play one relation and parts the other.
[PROOF modulo (b)] (c) Theorem T (one small prime + large primes). Suppose every pair is handled either at one fixed
prime p or at primes >= P, with P > A^(1/4). Then
    |X| <= C S^ε ( √A + A/P + p A^(7/8) P^(−3/4) ).
- Nodes: N at level e is a point of P^3(Z/p^e), scale A_e = A/p^(2e). Parts: its P^2(Z/p^(e+1))-classes. Pairs in
  different parts have v_p(g) = e <= v_p(V), so they are NOT p-handled, i.e. they are large-handled.
- Each part has <= p label groups, so |part| <= p G(e+1).
- >= 3 parts: anchor x in the SMALLEST part, then (b). Either all parts but c_x and c* are <= E (so c_x <= E as well),
  or the star is a row (everything <= A_e/P^2 + E). So |N| <= |c_max| + 2E + 2A_e/P^2.
- 2 parts: |N| <= |c_max| + min-part, and min-part <= #{z : g_yz >= p^e P} <= C(A_e/P + (N/T) log) (count lemma
  from an anchor in the other part).
- Recursion G(e) <= p G(e+1) + C(E_e + A_e/P); unrolling gives the claim (Σ_j p^j A_j^γ is geometric for γ > 1/2,
  and the √A_j terms add up to √A·log).
- For P >= A^(1/3+δ): |X| <= A^(2/3−δ) + A^(5/8+ε). So "p-adic tree + arbitrary large-prime structure" cannot reach
  the volume bound. Theorem L needed NO small prime; here one is allowed at all depths.
[PROOF] (d) The obstruction is the TWO-PART DOUBLING. The A/P term comes only from nodes with exactly two big parts
c1, c2, all of whose cross pairs are large-handled.
- Applying (b) with an anchor y ∈ c1 (columns {c1, c2}) shows: either |c2| <= E + A_e/P^2, or c1 \ D_y is <= E, where
  D_y := {members handled with y ONLY at p}.
- So the bad case is: both parts are "almost purely p-handled internally" (each member is p-only with all but E of its
  part), yet every cross pair is handled at large primes.
- Without further input: G(e) <= 2p G(e+1) at the top log(A/P^2)/(2 log p) levels, i.e. G <~ A/P. Exactly the
  doubling, and for p = 2 it costs √(A/P^2).
- Killing it needs a robust one-prime lemma: if each member is p-only with all but E others, then |part| <=
  S^ε·√(A_e/p)·poly(E/|part|). With that, (c) would give S^ε(√A + p A^(7/8) P^(−3/4)), i.e. below the volume bound for
  P >= A^(5/18+δ) WITH a small prime. [OPEN; the greedy independent-set reduction loses a factor E.]
[INSTINCT] Several small primes p1, ..., pk break (b)–(c) structurally: "different parts" must mean not handled at ANY
small prime, and the transitive closure of ∪ ∼_(p_i) is typically everything (two equivalence relations already
generate large components). This is the same wall as D44(f)'s r! loss, now isolated: everything else in the grid
model is under control.
(D51) The two-part doubling is killed by an ANCESTOR ANCHOR. No robust one-prime lemma is needed.
Setting: D50(c), the one-small-prime model (handlers are p or primes >= P, with P > A^(1/4)). Nodes are points of
P^3(Z/p^e), and a SPLIT node is one with >= 2 parts (P^2(Z/p^(e+1))-classes). Pairs in different parts of any node
are large-handled and never p-handled (D50(c)).
[PROOF modulo the 2-D large sieve, nondegenerate well-rounded anchors] (a) Ancestor-anchor lemma. Let N (level e) be a
split node with exactly two parts c1, c2. Let N* (level e* = e − k) be a split ancestor, with N ⊂ part c* of N*, and
take x ∈ N* \ c*.
- Then (x, z) is large-handled for EVERY z ∈ N. Put z in a row = a block of x at a prime q >= P; the Γ_x-radius is
  √A_(e*)/q.
- Columns {c1, c2}: every pair in c1 × c2 is large-handled. With P > r the pairs at primes in (r, 2r^(3/2)) are harmless
  (D49(e)), shallow pairs are removed by per-block exceptional sets (D49(c)), and coplanar pairs by D49(b).
- So D49(a) applies to cells (q1, c1), (q2, c2) with q1 ≠ q2, and the big cells lie in one row or one column (D50(b)).
- Row case: N ⊂ B_q*(x) ∪ small cells, and B_q*(x) ∩ N lies in a class mod q* p^e, so
  |N| <= A_e/P^2 + Small.
- Column case: min(|c1|, |c2|) <= Small.
- Small <= C S^ε ( √A_(e+1) (√A_(e*)/P)^(3/4) + p^k √A_e ).
  - The first term is Σ_q min(A_(e+1)/q^2, β), with β = (√A_(e*)/P)^(3/2).
  - The second counts rows q <= C√A_(e*) (well-roundedness forces radius >~ 1), each holding <= 1 + S^ε members.
- Contrast with D50(d): there the anchor was INSIDE c1, where the c1-pairs are p-handled (bad). An anchor in a
  different part of an ancestor sees c1 × c2 as cross-BLOCK pairs, which are good.
[PROOF modulo (a)] (b) Theorem T' (one fixed small prime, no doubling). Under D50(c)'s hypotheses, for every k0 >= 1,
    |X| <= C_(p,k0) S^ε A^(log 2/(2 k0 log p)) ( √A + p A^(7/8) P^(−3/4) + A/P^2 ).
- Recursion G(e) <= p G(e+1) + extra(e), with extra(e) := the size of the smaller part at a two-part split.
  (>= 3 parts are handled as in D50(c), with E_e terms.)
- A split whose nearest split ancestor is <= k0 levels up: extra <= A_e/P^2 + Small with p^k <= p^(k0). Multiplied by
  p^e and summed over e:
  - Σ p^e √A_(e+1)(√A_(e*)/P)^(3/4) <= depth·A^(7/8) P^(−3/4)/√p;
  - Σ p^e A_e/P^2 <= 2A/P^2;
  - Σ p^e p^(k0) √A_e <= depth·p^(k0)·√A.
- Other splits (the first split on a branch, or a split whose ancestor gap is > k0): accept the factor 2. Along any
  branch there are <= 1 + depth/k0 of them, with depth = log √A/log p. Total loss 2^(1 + depth/k0)
  = 2 A^(log 2/(2 k0 log p)).
- So the A/P term of D50(c) is GONE. For P >= A^(5/18+δ) (and k0 large enough for δ):
    |X| <= A^(2/3 − δ')   [vs the volume A^(2/3)];
  at P >= A^(1/3) it is <= A^(5/8+ε).
- Meaning: a p-adic tree of ANY depth, interleaved with arbitrary large-prime (>= A^(5/18+δ)) structure, cannot reach
  7/5 in the grid model. This is the first result that handles unboundedly many tree levels together with a
  non-nested large-prime structure.
[PROOF] (c) What does NOT extend to several small primes p1, ..., pm.
- The proof needs, for each split node, an anchor x that is large-handled with ALL of N. With one small prime, any x in
  a different part of a split ancestor works, since part membership at p is the only way to be p-handled.
- With two small primes, x in a different p1-part may still be p2-handled with part of N. Rows then miss those members,
  and they form a third "column" whose cross pairs are not good.
- Iterating over primes gives a loss of m (the number of small primes) per level, i.e. m^depth: D44(f)'s r! wall
  again, in its mildest form.
- For m bounded and all p_i fixed, this gives C_m S^ε A^(O(log m / log p_min)/k0)-type losses ... [NOT checked:
  whether the three-column version of D50(b) holds. That is the next thing to try.]
(D52) Several small primes: the cell lemma, losses per level, and the real core (unboundedly many tiny primes).
Model: handlers are small primes p1, ..., pm, or primes >= P > A^(1/4).
- Node = a point of P^3(Z/M), with M = Π p_i^(e_i).
- Cells of N = joint classes (P^2(Z/p_i^(e_i+1)))_i, i.e. points of a product grid G = Π_i P^2(F_(p_i))-ish.
- Two cells are INDEPENDENT if they differ in every coordinate. Then their cross pairs are not handled at any p_i
  (v_(p_i)(g) = e_i <= v_(p_i)(V)), so they are large-handled.
- A GOOD anchor for N is an x handled with no member of N at any p_i.
[PROOF modulo the 2-D large sieve] (a) Cell lemma. With a good anchor, the cells of size > A_e/P^2 + 2·Small are
pairwise DEPENDENT (they agree in some coordinate).
- This is D50(b) applied to two independent cells: row case gives <= A_e/P^2 + 2 Small total, column case gives one
  of them <= Small.
- With an INTERNAL anchor x in cell K0 (good for the cells independent of K0 only), the big cells lie in
  D(K0) ∪ I, where D(K0) = the m "hyperplanes" through K0 and I is a pairwise-dependent family.
[PROOF] (b) Combinatorics of the big-cell family.
- m = 2: pairwise dependent ⟺ contained in one line, i.e. one p_i-class. Then |N| <= p_i G(N refined at p_i) + small
  cells: NO multiplicative loss. With an internal anchor, <= 3 lines, i.e. loss factor 3.
- m >= 3: a pairwise-dependent family can need ⌈m/2⌉ hyperplanes to cover it. Example: the cells agreeing with a fixed
  c in a majority of coordinates. So the loss is <= m/2 per level with a good anchor, and <= 3m/2 without.
- Small cells: Σ over them <= √(#cells·A_e·β) (as in D50(b)). With #cells ≍ Π p_i^2, this needs Π p_i <= A^ε to stay
  lower order.
[PROOF-sketch modulo (a), (b)] (c) Theorem T_m (crude). If all small primes are >= p0 and Π p_i <= A^ε, then
    |X| <= C S^ε A^(log(2m)/(2 log p0)) ( √A + A^(7/8+ε) P^(−3/4) + A^(1+ε)/P^2 ).
- Each refinement step shrinks the scale by p^2 >= p0^2, and costs a factor <= 2m at worst (3m/2 rounded up).
- Covered example: m ≍ ε log A/log p0 primes of size ≍ p0 = (log A)^(C/ε). So some unbounded families of small primes
  are fine.
- m = 2 should give T' exactly (no A^(small) loss beyond the k0 trick), but the bookkeeping of WHICH descendants have
  good anchors is not done. With an internal anchor only a 2×2 grid of big cells survives, and its complete
  large-handled diagonals give the count-lemma bound min <= A_(e+1)/P. This is the D50(d) doubling again, which
  ancestor anchors should kill. [Not written out.]
[PROOF of the failure] (d) Why this cannot reach the true core.
- The true residual is ALL primes up to A^ε acting at once (m ≍ A^ε/log). There the per-level loss m and the cell count
  Π p_i ≍ e^(A^ε) are hopeless.
- So the geometric (sieve) arguments are now essentially complete for "few small primes". What is missing is a purely
  COMBINATORIAL lemma for the small primes.
[CONJECTURE, abstract] Conjecture S.
- Statement: in the abstract capacity model (D46(c): handled at p ⟺ same class mod p^v, labels differ; a joint class
  mod m holds <= C(1 + A/m^2)), a family whose handlers are all <= Q has |X| <= A^(o(1)) (√A + Q^2).
- Evidence [PROOF for each example]:
  - trees with arbitrary prime choices per node give <= √A;
  - products of trees are trees;
  - nets on primes ≍ Q give <= Q^2/log^2;
  - "all labels distinct mod m = Π p" gives <= A^(1/3);
  - nets cannot be refined (a fiber lies in a joint class mod Q^(B+1), which collapses);
  - trees-of-nets lose: p^k (A/p^(2k))^(2/3) decreases in k. [CORRECTED in D56(h,i): measured against √A, they
    WIN by √Q, which refutes S for Q = A^Θ(1). The corrected form is S'.]
- Failed proof: the heavy-class pigeonhole (Σ_(p <= Q) Σ_c |X_c|^2 >= |X|^2, so some class has >= |X|/π(Q)) loses
  π(Q) per level, which is exactly the r! wall.
- If true, Conjecture S removes D44(f)'s r! loss, and combined with T'/T_m it is the natural route to the whole grid
  model.
(D53) Conjecture S, round 1: a clean digit model, what √A looks like without trees, and why moment/entropy relaxations
fail.
[PROOF] (a) Digit model.
- For each prime p, a member y has an infinite word over alternating alphabets
    c_1, λ_1, c_2, λ_2, ...,   c_k ∈ [p^2] (refining the P^2-class from p^(k−1) to p^k),   λ_k ∈ [p] (the next p-adic
    digit of the label in an affine chart of the fibre line through O).
- (y, z) is handled at p ⟺ ν̂_p < ν_p ⟺ the FIRST difference of their p-words is a LABEL digit.
  - Reason: if j0 is the first label difference and k0 the first class difference, then handled ⟺ j0 <= ν_p = k0 − 1.
- Validity: every pair has a prime at which its first difference is a label digit.
- Capacity: the members whose class digits up to depth k_p agree at every p number <= C(1 + A/Π p^(2k_p)).
  Labels are free.
- Single prime: all members share c_1, split by λ_1 (<= p ways), each part shares c_2, and so on. Capacity at depth k
  gives |X| <= p^k·A/p^(2k), i.e. √A. This is D46(b) in one line.
- Conjecture S lives entirely in this model.
[PROOF] (b) Graph-entropy bound (true but too weak).
- Let G_p be the "handled at p" graph. In the p-trie, class branchings are disjoint unions and label branchings are
  complete joins.
- By the substitution formula for Körner graph entropy (uniform measure),
    H(G_p) = Σ_k H(λ_k | c_(<=k), λ_(<k))   (label entropy given the class path).
- Subadditivity over K_n = ∪_p G_p gives
    log |X| <= Σ_(p <= Q) H(G_p).
  This is tight for trees.
- But each term can be ≍ log p with only per-prime capacity being used, so it allows Π_p p. Subadditivity forgets the
  JOINT capacity. Useless alone.
[heuristic construction (alteration method not written out)] (c) √A WITHOUT trees: random depth-1 families.
- Take r ≍ Q/log Q primes q ∈ [Q, 2Q]. Give each member, at each q, a uniform class among k ≍ Q/log^2 Q classes (only
  depth 1) and a uniform label.
- Coverage: a pair is uncovered with probability ≍ e^(−r/k) <= n^(−2).
- Capacity: a joint class over t primes has ≍ n/k^t members and must be <= max(1, A/Q^(2t)). The binding t is
  Q^(2t) = A, giving
    n ≍ k^(t*) = √A·A^(−O(log log Q/log Q)).
- So √A^(1−o(1)) is reachable with MANY primes, no nesting and essentially random structure.
- Reading: "many small primes" is NOT intrinsically more powerful than a tree. The r! in D44(f) looks like an artifact.
  This is consistent with S, and suggests S's exponent 1/2 is the truth for small primes.
[PROOF, explicit feasible point] (d) The natural moment relaxation is TOO WEAK.
- Setup: μ(T) := Pr[pair collides in class at all p ∈ T] (Y, Z independent uniform) and π(T) := Π_T p.
- Valid inequalities:
  - capacity: μ(T) <= (1 + A/π(T)^2)/n;
  - covering: μ(T)/π(T) <= Pr[same class and label on T] <= 1/n + Σ_(q ∉ T) μ(T ∪ q)
    (Cauchy–Schwarz on label cells; pairs equal on T must be handled elsewhere).
- Feasible point: B = small primes with Π_B p = W ≍ Q; set μ(S ∪ T') = x^|T'| for S ⊂ B and T' among r ≍ Q/log Q
  primes near Q, with x = 1/(rW) and A = W^2 Q^4. All constraints hold (checked on every type of T), with
    n ≍ Q^2 W^2/log^2 Q ≍ A^(2/3)/log^2.
- Why it is not realizable: it needs each λ_B-group to be covered by the q's (conditional collision ≍ 1/r), but then
  joint q-classes INSIDE a group have size ≍ Q while the MAX capacity there is A/(W^2 Q^4) = 1. The relaxation only
  sees average collisions.
- So any proof of S must apply MAX capacity to structured sub-families (label groups), i.e. a genuine recursion on the
  digit tries. Pair-collision LPs and entropy cannot see it.
[PROOF] (e) The two extreme regimes of the depth-1 model are both fine. Depth-1 model: handled at p ⟺ c_1 equal and
λ_1 different, with primes in [Q, 2Q], r ≍ Q/log Q of them.
- Linear-space regime (every pair agrees in class at EXACTLY one prime): the classes form a linear space whose blocks
  have pairwise distinct labels, so blocks are <= 2Q. Counting from y: n − 1 <= r(2Q − 1), i.e. n <~ Q^2/log Q. This is
  precisely the net term of S.
- Deep-agreement regime (pairs agree at >= t* := log A/(2 log Q) primes): t*-fold joint classes hold <= C members, and
  Σ_z C(|Agr(y, z)|, t*) <= C·C(r, t*) gives n <= C·C(r, t*) <= C (eQ/(t* log Q))^(t*) <= C Q^(t*) = C√A.
- Hybrids tested: random cells with trees inside, and random-of-cells. Both stay <= √A, because the capacity at depth
  t* forces N_cells·|C| <= k^(t*).
- So S's difficulty is exactly the INTERMEDIATE agreement multiplicities 1 < |Agr| < t*, with labels doing the work.
(D54) Conjecture S, round 2: reduction to a one-level lemma, and the classes-versus-labels tradeoff. NO proof yet.
Homogeneous depth-1 model: primes in [Q, 2Q], r ≍ Q/log Q, t* := log A/(2 log Q).
[PROOF] (a) Reduction.
- If there is an absolute C with F(A) <= C Q F(A/Q^2) + C Q^2 for all A, then F(A) <= (CQ)^(t*) + ... = √A·C^(t*)
  <= A^(1/2 + log C/(2 log Q)).
  [CORRECTION, D56(i)] The recursion bottoms out at A ≍ Q^3, where F ≍ Q^2. The correct consequence is
  C^(t*)·√(A Q), and this is sharp, by the tree-of-nets.
- That is S (up to A^(o(1))) whenever Q → ∞. Bounded Q is covered by D44(f)'s C_r bound. (Mixing scales is a separate
  issue; see (d).)
[PROOF] (b) The two extremes realize the factor Q in OPPOSITE ways. Pick any prime p and write a member's p-data as
(class γ, label j).
- Tree: ONE class at p, and labels split it into p cells, each a family at capacity A/p^2. The factor Q comes from LABELS.
- Random (D53(c)): k ≍ Q/log^2 Q classes of size ≍ n/k ≍ F(A/Q^2). Labels split each class into cells of size
  n/(kQ) << F(A/Q^2): labels add nothing, and the factor comes from the NUMBER OF CLASSES.
- So the naive one-prime bound n <= (#classes)·p·max cell <= (#classes)·Q·F(A/Q^2) is off by exactly the effective
  number of classes in tree-like nodes, or by the label factor in random-like nodes.
[PROOF, why single-anchor counting fails] (c) n <= Σ_p |N_p(y)| (every z agrees with y somewhere), with
|N_p(y)| <= Q F(A/Q^2). This loses r: in random structures each z agrees with y at ≍ log n primes, and Σ_p |N_p(y)|
≍ n log n; in trees the classes are nested and Σ ≍ n. A proof must exploit "many agreements ⇒ deep joint capacity"
(D53(e)), not just coverage.
[CONJECTURE, precise] Tradeoff lemma.
- For a valid node W (capacity A_W), let κ_p := Σ_γ |W_γ|^2/|W|^2 (class concentration at p) and
  σ_p := Σ_(γ,j) |W_(γ,j)|^2/Σ_γ |W_γ|^2 (label concentration within classes).
- Validity gives Σ_p κ_p(1 − σ_p) >= 1 − 1/|W|, and capacity gives κ_p |W| <= A_W/p^2 (largest class).
- Conjecture: there is a p with |W| <= C Q·max_(γ,j) |W_(γ,j)|·(κ_p σ_p)^(−1/2)-type control. This would give (a)'s
  lemma by recursing into the largest cell and using that cells have capacity A_W/p^2.
- Status: the identities are proved. The lemma itself is OPEN. The obstacle is again intermediate agreement
  multiplicity (D53(e)).
[PROOF] (d) Mixed scales. If primes of all sizes up to A^ε occur, (a) must be run dyadically. Primes in different
dyadic ranges interact like the small/large split of D50–D52. Even a full proof of homogeneous S would leave a
D52-type cell bookkeeping across scales, with a loss of (number of active scales) per level. That is <= log A per
level, so it is affordable only if the number of levels is <~ log A/log log A.
(D55) Conjecture S, round 3: hybrid tests (all <= √A), the "independent" half proved, and what an anchor sees in a tree.
Homogeneous depth-1 model as in D54.
[PROOF] (a) Hybrid "random groups × inner structure".
- Give each GROUP a shared random class at each of τ top primes, and use top-prime labels or a tree inside groups.
- Members of a group share all τ top classes, so the group size is <= C(1 + A/Q^(2τ)). Group collisions need
  τ/k >~ log M (M groups, k classes), and the depth-τ capacity gives M <= k^τ.
- Total n <= A (k/Q^2)^τ with k <= τ/log M. This is far below √A for every τ, and k = 1 degenerates to D53's A^(1/3)
  design.
- Tree on top, random inside: Q^(t1)·√(A/Q^(2 t1)) = √A, no gain.
[PROOF] (b) The "approximately independent" half of S.
- Suppose the collisions factorize up to K^|T|: μ(T) <= K^|T| Π_(p∈T) κ_p, with the reverse inequality as well.
- Capacity gives Σ_(|T| = t*) μ(T) <= C·C(r, t*)/n, while validity gives Σ_p κ_p =: s >= 1.
- FLAT κ (every κ_p within a factor K of s/r): e_(t*)(κ) >= C(r, t*) (s/(Kr))^(t*). Hence
  n <= C (K^2 r/s)^(t*) <= A^(1/2 + O(log K/log Q)).
- Non-flat κ, e.g. one κ_p >= 1/2: half the pairs collide at p, capacity gives n <= 2A/p^2, and recursing into p's
  classes and labels is the tree step.
- But "two primes at 1/2 each" (or any few heavy primes plus a flat tail) is neither case.
- So S reduces to the MIXED case: collisions concentrated at a few primes at some levels and flat at others, with
  correlated (non-factorizing) joint collisions.
[PROOF] (c) The anchor view of a tree. In a depth-d tree on q_1, ..., q_d, a member z split from y at level j has
Agr(y, z) = {q_1, ..., q_j}.
- Hence a fraction 1 − 1/q_1 of members agree with y at EXACTLY ONE prime. Trees look design-like from any anchor;
  their large size comes from ONE class (N_(q_1)(y) = X) holding everything, with labels doing the separating.
- So "agreement multiplicity" alone cannot separate trees from nets. The distinguishing quantity is the SIZE of the
  single-agreement classes: in nets these are <= 2Q (distinct labels); in trees they are the whole family.
- Unifying target: for each y, Σ_p |{z : Agr(y, z) = {p}}| <= C Q·F(A/Q^2) + C Q^2, with multiple-agreement members
  handled by deep capacity. Members agreeing only at p with y lie in N_p(y), each label cell of which is a family at
  capacity A/p^2. The OPEN point is summing over p without the factor r: one needs that at most O(1) primes p can
  have |N_p(y)| >> Q·(cell size), i.e. a "one fat class per anchor" lemma.
[PROOF] (d) Two-class bound (weak form). Let O_p(y) := {z : Agr(y, z) = {p}} and take z ∈ O_p(y), z' ∈ O_q(y),
p ≠ q.
- z and z' differ in class at p and at q (else one of them would agree with y at two primes). So they agree at some
  s ∉ {p, q}.
- Hence O_q(y) ⊂ ∪_s (N_s(z) ∩ N_q(y)), with each piece a joint class at {q, s}, so
    |O_q(y)| <= r·C(1 + A/Q^4)   whenever O_p(y) ≠ ∅ for some p ≠ q.
- This is too weak at the top level (A/Q^3 >> √A once A >> Q^6). It needs the second-anchor recursion inside
  N_q(y), with the label factor controlled, which is the same open point as above.
[INSTINCT] The "one fat class" lemma looks like a genuine combinatorial theorem, maybe provable by a second anchor:
two fat classes N_p(y), N_q(y) force all cross pairs to agree at third primes, and summing over the cross pairs'
agreements should violate depth-2 capacity A/Q^4 when both classes are >> Q·√(A)/Q^2.
(D56) Conjecture S, round 4: a genuine single-scale theorem (Q >= A^(1/6+ε)), linear and coordinate models proved,
and the generalized two-class lemma.
Homogeneous depth-1 abstract model: primes in [Q, 2Q], r ≍ Q/log Q, cap(t) := C0(1 + A/Q^(2t)). For anchor y write
Agr(y, z), O_T(y) := {z : Agr(y, z) = T}, N_p(y) := class of y at p, J_T(y) := joint class.
[PROOF] (a) Generalized two-class lemma. If O_T(y) ≠ ∅ and T ∩ T' = ∅, then |O_(T')(y)| <= r·cap(|T'| + 1).
- Take x ∈ O_T(y). Every v ∈ O_(T')(y) differs from x in class on T' (x does not agree with y there) and on T.
- So v agrees with x at some s ∉ T ∪ T', and v ∈ N_s(x) ∩ J_(T')(y), a joint class at |T'| + 1 primes.
- Corollary: call T FAT if |O_T| > r·cap(|T| + 1). Every fat T meets every nonempty agreement set. If a singleton {p}
  is fat, every z agrees with y at p, so X ⊂ N_p(y): the lossless tree step.
[PROOF] (b) THEOREM (single scale, homogeneous, depth 1): |X| <= C (A/Q^2 + Q^2/log^2 Q).
- Members with |Agr| >= 2: <= C(r, 2)·cap(2).
- Members with |Agr| = 1: if two singleton sets O_p, O_q are nonempty, (a) bounds EVERY O_q by r·cap(2), so
  m_1 <= r^2 cap(2). Otherwise m_1 <= cap(1).
- Total <= cap(1) + 2 r^2 cap(2) <= C(A/Q^2 + Q^2/log^2 Q).
- This beats the trivial anchor bound r·A/Q^2 by the factor r. The Q^2 term is the affine-net term, and it is TIGHT for
  AG(2, B) nets.
- Consequence for the 7/5 goal: a single-scale small-prime design with A^(1/6+ε) <= Q <= A^(1/3−ε) has
  |X| <= A^(2/3−2ε): BELOW the volume bound at κ = 5/4.
  - Combined with Theorem L (Q > A^(1/3)), every single dyadic scale Q >= A^(1/6+ε) is now fine in the abstract
    depth-1 model.
  - Open: Q < A^(1/6), depths >= 2, and mixing of scales.
[PROOF] (c) Linear designs satisfy S.
- Model: members = F_B^d (B <= 2Q); classes at prime i = cosets of a subspace K_i of codim c_i ∈ {0, 1, 2} (codim <= 2
  because there are <= p^2 + p + 1 classes); labels = linear functionals ℓ_i. Valid ⟺ every u ≠ 0 lies in some
  K_i \ ker ℓ_i.
- Codim-0 prime present: restricting to ker ℓ_i is the tree step, F(A) <= B·F(A/Q^2).
- Otherwise covering forces n_1 B^(−1) + n_2 B^(−2) >= 1/2, where n_j counts primes of codim j:
  - n_1 >= t*: capacity on t* codim-1 primes gives B^(d−t*) <= C, so n <= C B^(t*) <= C 2^(t*) √A;
  - n_2 >= B^2/4: B <= 2√r, and capacity on t* codim-2 primes gives n <= C B^(2t*) <= C 4^(t*) √A;
  - mixed small cases: the same with T = (all codim-1 primes) ∪ (enough codim-2 primes), using B < 4t* <= √Q when
    Q >= (log A)^3.
- So |X| <= A^(1/2 + O(1/log Q)) for linear designs.
[PROOF] (d) Coordinate designs.
- Model: members = [B]^d, the class at prime i is the restriction to a coordinate set S_i, and the label is a coordinate
  L_i ∉ S_i.
- Validity for D = [d], [d] \ {L_1}, ... forces a chain i_1, i_2, ... with |S_(i_j)| <= j − 1. Capacity on the chain
  prefix gives d <= (log_Q A − 1)/2, i.e. n <= √(A/Q). Trees are optimal here.
[PROOF of the obstruction] (e) Where the per-anchor recursion still loses.
- Non-fat sets are cheap: Σ_(|T| = j) r·cap(j + 1) <= r^(j+1) A/Q^(2j+2), geometric in j since r/Q^2 < 1.
- The two losses are:
  - (i) m_1 <= r^2 cap(2), i.e. the A/Q^2 term. To beat it one must bound the level-2 pieces O_q(y) ∩ N_s(x) better
    than by capacity. A recursive bound needs a label split Q^(|S|+1) and reproduces the factor r.
  - (ii) Blocking agreement sets of size >= 2 (intersecting families of transversals), with a multiplicity <= the
    size of the smallest agreement set.
[PROOF] (f) Multi-scale version of (b).
- Statement: if all handler primes lie in [Q0, Q1] (any sizes; cap(T) = C0(1 + A/π(T)^2)), then
    |X| <= C (A/(Q0 log Q0)^2 + A/Q0^2 + π(Q1)^2).
- Proof: as in (b), with Σ_(p<q) cap({p, q}) <= C(π(Q1)^2 + A (Σ_(p >= Q0) p^(−2))^2) and
  Σ_q Σ_s cap({q, s}) <= C(π(Q1)^2 + A/(Q0 log Q0)^2).
- So ANY abstract depth-1 design whose handlers all lie in [A^(1/6+ε), A^(1/3−ε)] has |X| <= A^(2/3−2ε). That is
  below the volume bound at κ = 5/4.
- Recursing the fat case gains only logs: F <= C(A/(Q0 log Q0)^2 + Q1^3). The non-fat case (no anchor has a fat
  singleton) is the bottleneck at A/Q0^2.
- Transfer caveat (real grid model): the "+1" capacity terms summed over ALL large primes must be replaced by the
  count lemma (D48(b)). Restricted to a class mod q this has density only 1/q (a line condition on w), not 1/q^2. So
  the real-model analogue of (a) is |O_q(y)| <~ A/(q^2 Q0) + √A·(log), and the √A pieces need the D49 sieve. Not
  written out.
- Super-prime remark: if every pair agrees at >= 2 primes, then pairs of primes behave like primes of size Q^2 with
  r' = C(r, 2) < Q'^1, the same problem. But joint capacities of overlapping super-primes are weaker, so this does not
  close the induction directly.
[PROOF] (g) (b) does not depend on depth, and it is the LABEL-FREE optimum.
- The proofs of (a) and (b) use only "every pair agrees in c_1 at some prime" plus capacity of joint c_1-classes.
  Being handled at p at ANY depth implies agreement in c_1 at p. So (a) and (b) hold verbatim in the full digit model
  (all depths).
- Conversely, without labels, one class at one prime already reaches cap(1) ≍ A/Q^2. So any improvement over A/Q^2 must
  use labels.
[PROOF] (h) COUNTEREXAMPLE: Conjecture S (D52) is FALSE as stated for Q = A^(Θ(1)). Tree-of-nets construction (k = 1,
deterministic).
- Setup: a prime p ∈ [Q, 2Q]; primes q_0, ..., q_b ∈ [Q, 2Q] \ {p}, where b is a prime power with b + 1 <= r − 1, so
  b ≍ Q/log Q. Members (u, P), with u ∈ [p] (a leaf) and P ∈ AG(2, b). So n = p b^2.
- Words:
  - At p: c_1 = 0 and λ_1 = u (all later digits distinct per member).
  - At q_i: c_1 = (u, ℓ), where ℓ is the index of the line of parallel class i through P. This is injective in (u, ℓ),
    with p·b <= q_i^2 classes. λ_1 = position of P on that line (b <= q_i values).
- Validity:
  - u ≠ u' is handled at p.
  - Same u with P ≠ P': the unique line through P, P' (in parallel class i) gives the same c_1 at q_i and different λ_1.
- Capacity, with A := 4 p^2 b Q^2:
  - p-class: n = p b^2 <= A/p^2;
  - a q_i-class or a {p, q_i}-class is one line of one leaf: b <= A/(p^2 q_i^2);
  - any joint class at two q's (with or without p) has <= 1 member.
- Result: n ≍ Q^3/log^2 Q while A ≍ Q^5/log Q, i.e. n ≍ A^(3/5)/log^(7/5). But √A + Q^2 ≍ A^(1/2). Also: (b)'s bound A/Q^2 is
  TIGHT up to logs at Q ≍ A^(1/5).
[PROOF-sketch] (i) General depth k (tree prime p at depths 1..k, with trie nodes as classes).
- Leaves u ∈ [p]^k; at q_i use c_1 = (h_i(u), ℓ), where h(u) = (h_i(u))_i is a Reed–Solomon codeword over F_Q of
  dimension k + 1 (two leaves agree in <= k coordinates).
- Joint classes at T ⊂ {q_i} with |T| >= 2 force P = P' and h agreement on T: <= p^k Q^(−|T|) members, and <= 1 once
  |T| > k. This is far below A Q^(−2|T|).
- The {node, q_i} classes hold ~ one line. So A ≍ p^(2k) b Q^2 works, and
    n = p^k b^2 ≍ √(A Q)/log^(3/2) Q.
- CORRECTED CONJECTURE S': handlers <= Q ⇒ |X| <= A^(o(1)) (√(A Q) + Q^2).
  - For the core (Q <= A^(o(1))) this is the same as S.
  - For 7/5 it suffices for all Q <= A^(1/3 − 2ε): √(AQ), Q^2 <= A^(2/3 − ε).
  - D54(a)'s recursion F(A) <= CQ F(A/Q^2) + CQ^2 bottoms out at A ≍ Q^3, giving C^(t*)·√(AQ), not √A. The
    statement there is corrected accordingly; no other D52–D55 conclusion changes.
  - D52's "trees-of-nets lose" compared against A^(2/3) (fixed A, growing k), not against √A. That remark was misleading.
[PROOF] (j) Status of S' in the homogeneous model. Primes in [Q, 2Q]; the bound is ≍ (b).
- Proved: F_hom(A) <= C(A/Q^2 + Q^2) for all A, depths and labels. This equals S' (up to logs) for A <= Q^5, and gives
  A^(2/3−2ε) for Q >= A^(1/6+ε).
- Open: A >= Q^6. The first test case is A = Q^6: (b) gives Q^4, and S' predicts Q^(3.5).
- Fat dichotomy (from (a)), from any anchor y:
  - either some agreement set T with |T| < t* is fat, so X ⊂ ∪_(p∈T) N_p(y) and |X| <= |T|·2Q·F(A/Q^2): a one-level
    step with loss t*;
  - or no set is fat, and |X| <= C r^2 cap(2) + (lower order).
- Saturation structure of the non-fat extremal case [PROOF of the identities]. Let M = ∪_p O_p(y), m = |M|.
  - Every cross pair (z ∈ O_q, x ∈ O_p, p ≠ q) agrees at a prime s ∉ {p, q}.
  - For γ ≠ γ_s(y), M ∩ X_(s,γ) is a union over p of pieces in joint {p, s} classes, each <= G2 := min(cap(2),
    Q^2 F(A/Q^4)).
  - Hence m^2 <~ Σ_(s,γ) |M ∩ X_(s,γ)|^2 <= r^2 G2·m.
  - Near-equality (m ≍ r^2 G2) forces: every class X_(s,γ) meets every O_p(y) in a FULL piece; cross pairs agree at
    essentially one prime; and each label cell C_(p,j) of O_p(y) is a family at capacity A/Q^2 all of whose classes
    are label-saturated pieces of size ≍ Q F(A/Q^4).
  - [INSTINCT] Such "everywhere label-saturated" families should not exist, since they look like the same extremal
    object one level down. Averaging alone transfers only a 1/r fraction of the saturation, which is not enough.
- Linear test at A = Q^6: codim-1 classes with functional labels need r >= Q primes to cover F_Q^4 \ 0. r ≍ Q/log Q
  just fails, and depth-3 capacity fails anyway (consistent with (c)).
(D57) BREAKTHROUGH on Conjecture S': the weighted box inequality. S' is PROVED in the abstract digit model for all
handler primes >= (log A)^C (power loss A^(O(1/C))). Homogeneous scales are essentially sharp.
[PROOF] (a) Box inequality (pure combinatorics). Setup:
- X is finite with n = |X|; for each p in a finite index set P, a partition {X_(p,γ)} of X; N_p(y) := the part
  containing y; v_p(y) := |N_p(y)|/n.
- C_T := max size of a joint part ∩_(p∈T) X_(p,γ_p).
(1) For every T ⊂ P:  Σ_y Π_(p∈T) v_p(y) <= C_T.
  Proof: Σ_y Π_(p∈T) |N_p(y)| = Σ_((γ_p)) |∩_p X_(p,γ_p)|·Π_p |X_(p,γ_p)| <= C_T Π_(p∈T) (Σ_γ |X_(p,γ)|) = C_T n^|T|.
(2) If every pair of distinct elements shares a part at some p, then Σ_p v_p(y) >= 1 for every y.
(3) If v_p(y) <= 1/λ for all p, y, and Σ_p v_p(y) >= s, then e_t(v(y)) >= C(⌊λ s⌋, t)/λ^t. In particular
    e_t(v(y)) >= (s/2)^t/t! once λ s >= 2t.
  Proof: e_t is multilinear and, for fixed w_i + w_j, affine in w_i w_j with a nonnegative coefficient. So under
  0 <= w <= 1/λ, the minimum is at a vertex with at most one fractional coordinate.
COROLLARY (box lemma). With M := max part size and λ = n/M: for every t >= 1,
    n <= max( 2t·M ,  2^t Σ_(|T|=t) t!·C_T ) <= max( 2t M , (2|P|)^t max_(|T|=t) C_T ).
  Proof: sum (3) over y against (1): n (1/2)^t/t! <= Σ_(|T|=t) C_T.
- Checks:
  - affine plane AG(2, b): n <= max(4b, 4(b+1)^2), tight;
  - trees: M = n, so it is vacuous, which is correct;
  - random families: the deep term ≍ capacity, tight.
[PROOF] (b) The recursion. In the digit model (any depths), apply (a) to the depth-1 classes c_1 at each handler prime:
- Validity ⇒ (2) (being handled at p at any depth implies the same c_1).
- C_T <= C0(1 + A/Π_T p^2) (capacity).
- M_p <= p·F(A/p^2): split a c_1-class by λ_1 into <= p cells, each a valid instance at capacity A/p^2 with p's later
  digits as a fresh prime (checked in D56(g)).
- Hence, for every integer t >= 1:
    F(A) <= max( 2t·max_p p F(A/p^2) ,  2^t t! Σ_(|T|=t) C0 (1 + A/Π_T p^2) ).          (★)
[PROOF] (c) THEOREM H (homogeneous). Handlers in [Q, 2Q], r <= 2Q/log Q, t* := log A/(2 log Q).
- Taking t := the integer nearest t*, (★) gives
    F(A) <= max( 4(t*+1) Q F(A/Q^2) ,  C ρ^t √(A Q) ),   ρ := 2r/Q <= 4/log Q.
  Unrolling down to A ≍ Q^2, where F <= C Q:
    F(A) <= C (4t* + 4)^(t*+1) √(A Q).
- Consequences:
  - for Q = A^c this is C_c √(AQ), MATCHING the tree-of-nets lower bound D56(i) up to C_c·log^(3/2);
  - for Q >= (log A)^(ω(1)) the loss is A^(o(1)). So S' holds in the homogeneous model.
- Fine structure (upper bounds from (★) with the integer t; lower bounds from tree-of-nets):
  - A ∈ [Q^(2k+3), Q^(2k+4)]: F ≍_k Q^(k+2), sharp;
  - A ∈ [Q^(2k+4), Q^(2k+5)]: upper Q^(k+1+θ) (A = Q^(2k+3+θ)), lower Q^(k+2).
  - Example A = Q^6: F <= CQ^3, using (★) with t = 3 and (b) for F(Q^4) <= CQ^2. This answers D56(j)'s test case:
    the "saturated non-fat" structure does not exist.
[PROOF] (d) THEOREM M (mixed scales). Handlers in [Q0, Q], with m <= log_2 Q dyadic scales D_i = [Q_i, 2Q_i).
- Induction hypothesis F(A') <= K(A')√(A'Q). Then M_p <= p F(A/p^2) <= K(A/Q0^2)√(AQ) =: M, uniformly in p.
- For each y choose the scale i(y) carrying >= 1/m of its coverage; some class X_i := {i(y) = i} has |X_i| >= n/m.
- Apply (1) and (3) on D_i with s = 1/m, summing only over y ∈ X_i:
    either n <= 2tm·M, or n <= m·2^t m^t t! Σ_(T⊂D_i, |T|=t) C_T <= 2mC0 (8m/log Q_i)^t (Q_i^t + A/Q_i^t),
  with t := the integer nearest t_i* = log A/(2 log Q_i). So Q_i^t + A/Q_i^t <= 2√(A Q_i) <= 2√(AQ).
- Hence K(A) <= max( 2tm·K(A/Q0^2) , 2mC0 (12 log Q/log Q0)^(t+1) ), with at most log A/(2 log Q0) levels.
- RESULT: F(A) <= A^(η)·√(AQ) with η = O(log log A/log Q0).
  - For Q0 = (log A)^C: η <= 3/(2C) + o(1).
  - For log Q0/log log A → ∞: S' with A^(o(1)) loss.
- Consequence for the 7/5 target (abstract model): handlers in [(log A)^C, A^(1/3−ε)] with C > 3/ε give
  |X| <= A^(2/3 − ε/2 + 3/(2C)) < A^(2/3) (BELOW volume).
[PROOF of the limitation] (e) What is left: TINY primes p < (log A)^C.
- The method pays a threshold factor 2t·m per recursion level (λ s >= 2t is necessary for (3)). For tiny p a level
  shrinks A only by p^2, so ≍ log A levels cost t^(log A). Shallow tiny digits (moduli p^j < Q0) also cannot be
  pigeonholed away: Π_(p<Q0) p^(j0(p)) ≍ e^(Q0).
- So the remaining abstract problem is S' for handlers mixing TINY primes (< (log A)^C) with the rest. A LOSSLESS
  one-level lemma is needed exactly at tiny primes (pure tiny trees are lossless; mixtures are the issue).
- Possible bridge: pigeonholing on all classes mod W = Π_(p<Q1) p^(j(p)) costs A^(o(1)) only for
  Q1 <= log A/(log log A)^2. That leaves the window [log A/(loglog A)^2, (log A)^C] [INSTINCT].
[CAVEAT] (f) Transfer to the real grid model.
- Joint capacity: in the grid, a joint class mod m holds <= C(1 + √A/m + A/m^2) (lattice points in a region of area
  A). The box lemma uses T with Π_T p ∈ [√A, √(AQ)], where this is <= 3C. So capacity transfers.
- The label recursion M_p <= p F(A/p^2) is the D46/D53 trie structure.
- Still, the abstract model omits the real model's non-residue (spatial interleaving) mechanisms (D45) and the
  large-prime count lemma. So this is [PROOF in the abstract model], to be combined with D47–D52 for the grid model.
  NOT yet a grid-model theorem.
- Correction to the caveat: D46(a) is an EXACT pairwise criterion, so the digit model is exact for pairs, and only the
  capacity constants come from geometry. The D45 "interleaving" is presumably already encoded via the offset labels.
  [To re-check against D45/D46 before any posting.]
- Write-up: notes/L-erdos-p1085/writeup-box-lemma-S.md.
(g) Attempts on tiny primes and on integration (all fall short; logged so they are not repeated).
[PROOF of the computation] (g1) W-trick.
- Pigeonhole all shallow tiny data (class AND label digits down to p^(j(p)) ≈ Q1, for every p < Q1) costs a factor
  <= W^3 in |X| and W^2 in A, with W = Π_(p<Q1) p^(j(p)) ≍ e^(Q1). Then |X| <= W^2·A^(o(1))·√(AQ) if the restricted
  problem obeys S'.
- In the restricted family every tiny p becomes ONE virtual prime of size P_p = p^(j(p)) ∈ [Q1, pQ1). Coverage holds
  (a pair handled at p at depth >= j(p) shares the depth-j(p) class digits), and the cell bound is
  M <= p·F(A/P_p^2). That has only p labels: better than a true prime of size P_p.
- But W = A^(o(1)) needs Q1 = o(log A), while Theorem M needs Q0 >= (log A)^C. With Q1 ≍ log A, M's per-level loss
  exponent log(2tm)/(2 log Q0) is ≍ 1. Gap: primes in [log A/ω, (log A)^C].
- Near miss: the virtual cell bound has a factor p/P_p. If P_p >= p·(threshold ≈ log A loglog A) for all tiny p, the
  threshold branch would be LOSSLESS at virtual steps. But then W is too large.
[PROOF] (g2) Weighted-scale variant. Replacing the scale pigeonhole by weights w_i = 2t_i/λ + c Q_i^(−2η) gives a
per-level threshold of ≍ log A·loglog A (instead of 2tm ≍ log^2 A) and a deep-term loss A^η. This does not change
the (log A)^C cutoff.
[PROOF] (g3) Why local arguments cannot kill tiny doubling.
- Box inequalities with repeated indices, (Σ v)^t power sums, the fat-set lemma, and cross-coverage boxes all need
  capacity "bite" from joint classes. For tiny primes, depth-1 joint classes have capacity A/(tiny)^2, and the label
  recursion makes every joint class ≍ M under the √-hypothesis.
- So only trie DEPTH gives capacity, and the argument must be trie-global (cf. D51's ancestor anchor, which needed
  large primes for its rows).
[PROOF] (g4) Every explicit doubling construction pays at least its gain.
- Doubling via a prime q at depth j costs q^2 in the joint capacity per level, for a factor 2 <= q.
- Via distinct primes per level, the product of the first k primes is e^(k log k).
- Via 2 it IS a tree level.
- So S' for tiny primes is plausible. [INSTINCT]
[PROOF of the obstruction] (g5) Integration with large primes in the grid.
- Coverage split: if most of y's coverage is large-prime, the count lemma gives n <~ A/P. That is below volume only for
  P >= A^(1/3+δ).
- Theorem M up to A^(1/3+δ) gives √(A·A^(1/3+δ)) > A^(2/3).
- At the scale A^(1/3) the box lemma gives exactly A^(2/3) (both t = 1 and t = 2), which is D46's net obstruction. So
  the window [A^(1/3−δ), A^(1/3+δ)] must come from the 2-D large sieve (Theorem N/R, D49), and the combination with
  medium primes needs the cell/row-column machinery, not a coverage split. [OPEN]
[PROOF] (h) THEOREM T1/T2 (one or two tiny primes, ANY depth, plus medium primes in [Q0, Q]): F(A) <= A^(O(log log
A/log Q0))·√(AQ). This is the abstract analogue of D51's T', WITHOUT the A^(log 2/(2 k0 log p)) loss.
- One tiny prime p. Let ε := 1/log A and δ := 1/3, and split X:
  - Y_conc := {y : v_p(y) >= 1 − δ}, which lies in ONE p-class B (|B| >= 2n/3);
  - Y_med := the rest, with medium coverage >= δ.
- Case |Y_med| <= εn: n <= |B|/(1 − ε) <= p F(A/p^2)/(1 − ε). This is LOSSLESS up to (1 − ε)^(−1).
- Case |Y_med| > εn: run the box lemma over y ∈ Y_med on medium partitions (scale pigeonhole, s = δ/m).
  - Either n <= (2tm/δ)·max_(q med) q F(A/q^2), a medium step;
  - or n <= (m/ε)(2m/δ)^t (2π_i)^t C0 (1 + A/Q_i^(2t)) = A^(O(loglog A/log Q0)) √(AQ).
- Recursion: K(A) <= max( K(A/p^2)/(1−ε), 6tm K(A/Q0^2), A^(O(...)) ).
  - Tiny steps: <= log A/(2 log 2) of them, costing (1 − 1/log A)^(−log A) = O(1) in total.
  - Medium steps: <= log A/(2 log Q0) of them. Done.
- Two tiny primes p, q. Add Y_spread := tiny coverage >= 1 − δ/2 but both tiny classes <= 1 − δ.
  - For y ∈ Y_spread: |P(y) \ Q(y)| and |Q(y) \ P(y)| are both >= δn/2.
  - The cross pairs between them can be handled ONLY at medium primes, so P(y) \ Q(y) ⊂ Y_med with medium coverage
    >= δ/2. So Y_spread ≠ ∅ ⇒ |Y_med| >= δn/2 ⇒ box branch.
  - Otherwise X ⊂ B_p ∪ B_q ∪ Y_med. The same cross-pair argument gives min(|B_p \ B_q|, |B_q \ B_p|) <= εn, so
    n <= max|B|/(1 − 2ε). Lossless.
[PROOF of the obstruction] (i) Three or more tiny primes.
- Cross pairs of a spread member can be handled at a THIRD tiny prime. So spread members need not be medium-covered.
- Example: a tiny net AG(2, b) (b <= p_min) at the top level spreads every member over b + 1 tiny classes.
- The recursion "M <= p F(A/p^2)" then loses λ = b per net level. The bound ignores that a net point's sub-family
  shares classes at ALL b + 1 net primes, i.e. has capacity A/Π_i p_i^2. In the actual construction that makes
  mid-level nets very costly (n = b^2 F(A/Π p_i^2) << √A).
- Needed: a recursion into FULL joint classes (the "kernel" of agreement at >= 2 tiny primes) whenever coverage is
  spread among tiny classes. With k tiny primes the concentration lemma would read: "tiny-dominated ⇒ one class
  >= (1 − O(kε))n, or a kernel structure of capacity <= A/Π_(>=2 primes) p^2". [OPEN]
- Mid-level tiny nets cost Π_i p_i, bottom-level nets gain √b once, and doublings are neutral (g4). So S' for tiny
  primes is very plausible, but the proof needs this kernel recursion.
[PROOF] (j) Label-budget (Kraft) lemma: the right currency for tiny primes.
- Setting: X is partitioned into pieces Π_i. Each piece is a joint class at a prime set S_i, with label sets
  L_(i,p) ⊂ [p] (p ∈ S_i). For i ≠ j, every cross pair is depth-1 handled at some p ∈ S_i ∩ S_j, with
  L_(i,p) ∩ L_(j,p) = ∅.
- Then the label cylinders Cyl_i := {ℓ ∈ Π_p [p] : ℓ_p ∈ L_(i,p) for all p ∈ S_i} are pairwise DISJOINT, so
    Σ_i Π_(p∈S_i) α_(i,p) <= 1,   α_(i,p) := |L_(i,p)|/p.
- Each piece splits into Π_(S_i) |L_(i,p)| label cells, each an instance at capacity A/Π_(S_i) p^2. So under
  F(A') <= K√(A'Q):
    n <= Σ_i Π |L_(i,p)| F(A/Π_(S_i) p^2) <= K√(AQ) Σ_i Π α_(i,p) <= K√(AQ).   LOSSLESS.
- Worked check (the "triangle" that defeated the naive recursion in (i)):
  - X = J_pq ∪ D_p ∪ D_q, with D_p ∪ D_q in one s-class.
  - The bound is K√(AQ)[α_p α_q + (1 − α_p)β + (1 − α_q)(1 − β)] <= K√(AQ). This is multilinear, so its max is at
    vertices, where it equals 1. The naive recursion would have lost a factor 2–3.
- Nets are the opposite extreme: every member's cylinder must fix labels at all b + 1 primes, so the Kraft sum is
  b^2/Π p_i << 1, and they are controlled by capacity, which gives the bottom-level √Q.
- OPEN: show that every tiny-dominated family admits, up to a (1 − O(ε)) fraction, a decomposition that is either
  Kraft-type (as above, recursing into the pieces) or capacity-type (bottom nets). Candidate pieces: maximal sets
  that are not depth-1 tiny-handled among themselves. The difficulty is cross pairs handled DEEPER (same class and
  label at p, a later difference), which break cylinder disjointness at depth 1. They suggest using virtual-prime
  cylinders (label prefixes) per prime. [INSTINCT]
[PROOF] (k) Exact all-depth Kraft inequality (pure tiny model, i.e. every handler is in the tiny set).
- Let d_p(y) := the largest depth at which y is p-handled with some member (0 if never), D(y) := Π_p p^(d_p(y)), and
  Cyl(y) := {label sequences agreeing with y's label prefix of length d_p(y) at every p}.
- A pair handled at p at depth j has j <= d_p of both members and different λ_j, so the cylinders are pairwise
  disjoint. Hence
    Σ_y 1/D(y) <= 1,   and so #{y : D(y) <= X} <= X.
- Isolation: the joint (class AND label) node of y at depths d(y) is {y} (a second member would be handled deeper
  than d_p(y) somewhere). By capacity, the class-digit joint class J(y) at depths d(y) has <= C0(1 + A/D(y)^2)
  members.
- Consequence: n <= √A·L + #{y : D(y) > √A L}, and the second set consists of members whose class-digit prefixes
  are essentially unique (|J(y)| <= 2C0).
  - Trees: all D(y) ≍ √A, so Kraft alone is sharp.
  - Nets: all D(y) = Π p_i >> √A, so capacity must do the work.
- OPEN: bound the "isolated" (large-D) members by a capacity/box argument that loses only A^(o(1)). The tree-of-nets
  shows they can number ≍ √(AQ) when the bottom nets sit at scale Q.
(D58) GRID THEOREM G: if every pair has a handler prime >= (log A)^C, the location family has |X| <= K A^(0.66). At
κ = 5/4 that is S^(0.99) < S, i.e. BELOW 7/5.
[PROOF modulo: the standard 2-D large sieve, nondegenerate well-rounded anchors (D47(f) caveat 2 / D45 accounting),
the N/T terms, and node instances being grid instances at scale A/p^2 (as used in D50/D51)]
Key observation: for the 7/5 target only α := 2/3 − c is needed, NOT S'. A recursion step through a class at prime p
can then lose any factor λ <= p^(2α−1) = p^(1/3−2c). For p >= (log A)^C that absorbs every polylog loss of the box
lemma.
Setup:
- Low := [Q0, 2A^(3/10)) with Q0 = (log A)^C; High := [2A^(3/10), ∞); θ := 1/log^2 A.
- s_Low(y) := Σ_(p∈Low) |N_p(y)|/n.
- Y_L := {s_Low >= θ}, Y_H := X \ Y_L. Induction hypothesis: F(A') <= K A'^α for A' < A.
(1) Case |Y_L| >= n/2: the box lemma over y ∈ Y_L on the Low partitions, with s = θ and scale pigeonhole (D57(d)).
- Threshold branch: n < (2tm/θ)·max_(p∈Low) p F(A/p^2) <= K A^α·(2 log^4 A)·p^(1−2α) <= K A^α, once
  p^(1/3−2c) >= 2 log^4 A. This holds for p >= (log A)^13 when c is small.
- Deep branch: n <= 2m (2mπ_i/θ)^t C(1 + A/Q_i^(2t) + √A/Q_i^t) <= 3√(A Q_i)·(4 log^3 A)^t
  <= A^(0.65 + 3/(2C) + o(1)), since Q_i <= 2A^(3/10) and t <= log A/(2 log Q0) + 1.
  - Capacity in the grid is C(1 + A/m^2 + √A/m), which costs only the extra √A term.
(2) Case |Y_H| >= n/2.
- Take a nondegenerate anchor x ∈ Y_H and work inside Y_H. Then:
  - every z ∈ Y_H \ {x} is in some High block B_q(x), except for <= θn low-partners;
  - each z lies in O(1) High blocks (Π of High primes dividing g <= N).
- Let B* := the largest block, at q*. For q ≠ q*, apply D49(a) to (B*, B_q ∩ Y_H), after removing D48(b)'s anchor
  exceptional set E (|E| <~ √A P^(−1/3) ≈ A^(0.4)). Every r = √A/min(q, q*) <= A^(1/5), so P = 2r^(3/2) <= 2A^(3/10):
  - a non-strict-max cross pair handled at >= P is shallow, hence in E;
  - a pair handled only below P agrees at a Low prime (EVERY handler is >= Q0 by hypothesis), and each z ∈ Y_H has
    <= θn such partners;
  - coplanar pairs are handled by D49(b): β_cop <= C r·min.
- Hence |B_q ∩ Y_H| <= min(cap(q), C r^(3/2) log^2) + C log r·β_q/|B*|, with Σ_q β_q <= C θ n |B*|.
- Summing (as in D48(c)):
    Σ_(q<=q*) (√A/q)^(3/2) <~ A^(3/4 − 3/20) = A^(0.6);   Σ_(q>q*) min(A/q^2, (√A/q*)^(3/2)) <~ A^(7/8) q*^(−3/4) <= A^(0.65).
- Finally |B*| <= cap(q*) <= C A^(0.4) (q* is High: no recursion is even needed). So
    n <= 2|Y_H| <= C(A^(0.4) + S^ε A^(0.65) + n/log A + θ n),   i.e.   n <= C' S^ε A^(0.65).
(3) Conclusion. F(A) <= max(K A^α, C A^(0.65 + 3/(2C) + o(1)), C' S^ε A^(0.65)) <= K A^(0.66) for C >= 300 (with
α = 0.66). [C = 150 is borderline, because 3/(2C) = 0.01 is eaten by the o(1); use C = 300 throughout.]
(D59) Tiny primes under the RELAXED target α = 2/3 − c (abstract digit model).
[PROOF] (a) Star steps now GAIN.
- If all members share the depth-1 class at p, then n <= p F(A/p^2) <= K A^α p^(1−2α), and p^(1−2α) <= 2^(−1/3+2c)
  ≈ 0.79.
- Hence any per-level loss factor λ_p < p^(1/3−2c) is affordable at a star step: 1.26 (p=2), 1.44 (p=3), 1.71 (p=5).
[PROOF of the computation] (b) Naive non-star bounds for three primes p, q, r fail by a constant.
- Triangle family (a,b,*) ∪ (a,*,c) ∪ (*,b,c), recursing into the 2-prime joint classes: Σ (pair)^(−1/3) = 1.41 for
  {2,3,5}.
- "p-star part + (q,r)-group": p^(−1/3) + (qr)^(−1/3) >= 1.13 for every assignment of {2,3,5}.
- Kraft (D57(j)) makes the triangle lossless iff the cross pairs are depth-1 handled. So the deficit is again ONLY the
  cross pairs handled DEEPER at a shared prime (same class AND label at depth 1).
- Their sub-family is a single p-cell (an instance at A/p^2 with only p advanced). [OPEN: a mixed recursion "p-cells
  for the deeper-handled cross pairs, Kraft for the rest". It must lose < 1/0.79 per level.]
[PROOF] (c) Three primes: structure of the depth-1 class vectors.
- The class-vector set W ⊂ [p^2]×[q^2]×[r^2] is pairwise intersecting. Then W is one of:
  - a STAR;
  - inside a TRIANGLE (a,b,*) ∪ (a,*,c) ∪ (*,b,c);
  - BOUNDED: |W| <= 27, every word a minimal transversal.
- Proof:
  - A size-2 transversal {(1,a),(2,b)} gives W ⊂ (a,*,*) ∪ (*,b,*).
  - If both U := (a,≠b,*) and V := (≠a,b,*) are nonempty, every u ∈ U meets every v ∈ V only in coordinate 3. So all
    their third coordinates are one c, which is a triangle. If one of them is empty, W is a star.
  - With no transversal of size <= 2, every word (size 3) is itself a minimal transversal, and there are <= 3^3 of
    these (Erdős–Lovász branching).
[PROOF] (d) Relaxed-Kraft criterion: a POINTWISE condition.
- Let γ(S) := Π_(p∈S) p^(1−2α) (<= 2^(−|S|/3+...)). Suppose X is covered by blocks B_i, each a joint class at prime
  set S_i with label sets L_(i,p) (p ∈ S_i), and let Cyl_i ⊂ Π_p [p] be their depth-1 label cylinders.
- If for EVERY label vector ℓ:   Σ_(i : ℓ ∈ Cyl_i) γ(S_i) <= 1,
  then n <= K A^α, and the induction closes.
  - Proof: |B_i| <= Π|L_(i,p)| K (A/Π_(S_i) p^2)^α = K A^α μ(Cyl_i) γ(S_i). Sum, then swap Σ_i and ∫dℓ.
- Kraft (D57(j)) is the case of multiplicity 1 with γ <= 1. The relaxed target allows overlapping multiplicity up to
  1/γ(S) ≈ 2^(|S|/3) at points covered by blocks with many primes.
[PROOF] (e) The obstruction in this language: the fixed-label sub-family.
- For a fixed full label vector ℓ, the members X_ℓ with depth-1 labels ℓ have pairwise intersecting class vectors.
  Every agreement is a same-CELL agreement, so all handling inside X_ℓ is at depth >= 2.
- Dropping the (constant) depth-1 labels, X_ℓ is an instance whose first level at each p is a class digit mod p^2
  (p^4 values, capacity A/p^4) with NO label, followed by the usual levels.
- So the pointwise condition at ℓ is a statement about these "label-free first level" instances. Whether
  max|X_ℓ| <= K A^α·(some γ-budget) holds is exactly the open core. [OPEN]
- Note: the label-free-first-level instances are CHEAPER, since their star step costs p F(A/p^4) = K A^α p^(1−4α)
  ≈ p^(−5/3). So the blocks in (d) may be such deferred instances, with much smaller weights.
[PROOF of the computation] (f) Triangle, worked with (d).
- Blocks G1 = (a,b,¬c) at {p,q}, G2 = (a,¬b,c) at {p,r}, G3 = (¬a,b,c) at {q,r}, G0 = centre at {p,q,r}. Per p-label λ
  we may also replace G1^λ ∪ G2^λ ∪ G0^λ by the p-cell block (a,λ).
- Cylinder overlaps arise exactly from deeper-handled cross pairs. Examples:
  - L_(1p) ∩ L_(2p) ≠ ∅ (G1–G2 cross pairs in one p-cell);
  - L_(1q) ∩ L_(3q) ≠ ∅;
  - L_(2r) ∩ L_(3r) ≠ ∅.
- Disjoint at q and r ⇒ the pointwise sum is <= max(γ(qr) + γ(pqr), min(γ(p), γ(pq) + γ(pr)) + γ(pqr)) < 1.
- Overlaps at all three primes ⇒ the crude pointwise sum is min(γ(p), γ(pq) + γ(pr)) + γ(qr) >= 1.13 for {2,3,5}. The
  induction then only closes at α' ≈ 0.705 > 2/3.
- To close at α < 2/3 one must exploit that the overlap sub-families (G1^λ ∪ G2^λ inside one p-cell, etc.) are
  themselves constrained. Inside the p-cell (a,λ), G1^λ and G2^λ again differ at q and r, so the p-cell instance is
  again triangle-like one level down. That suggests a potential argument over the whole tree, rather than a one-level
  pointwise sum. [OPEN, next]
[PROOF] (g) FORCING LEMMA. Let G, H ⊂ X with all cross pairs handled at ONE prime p only (they disagree in depth-1 class
at every other prime, so they can never be handled there).
- In any p-cell (class + label at depth 1) where both G^λ and H^λ are nonempty, every cross pair is handled at p at
  depth >= 2, hence agrees in c_2^p. So G^λ ∪ H^λ lies in ONE depth-2 p-class.
- This iterates: a shared depth-2 label forces c_3^p, and so on.
- Effect on weights: a block of G at prime set S ∋ p, restricted to a p-label λ that H also uses, lies in a depth-2
  p-class. Its per-point weight drops from γ(S) to γ(S)·γ(p).
[PROOF] (h) Corollary: the CENTRE-FREE triangle closes with GAIN.
- X = G1 ∪ G2 ∪ G3 with G1 = (a,b,¬c), G2 = (a,¬b,c), G3 = (¬a,b,c). Then G1–G2 cross pairs are handled only at p,
  G1–G3 only at q, G2–G3 only at r.
- Blocks: G1^(ℓp,ℓq) etc. At a point ℓ, a present block is forced at each of its primes where the partner group uses
  the same label (in particular whenever the partner block is also present at ℓ).
- Pointwise sums for distinct primes (worst assignment, α = 2/3):
  - three present: Σ γ(pair)^2 <= 6^(−2/3) + 10^(−2/3) + 15^(−2/3) = 0.67;
  - two present: γ(p)^2 (γ(q) + γ(r)) <= 2^(−2/3)(3^(−1/3) + 5^(−1/3)) = 0.81;
  - one present: <= 0.55.
- All are < 1, with slack, so this survives α = 2/3 − c for small c.
- So triangles in which no member sits at the centre (a,b,c) are lossless-with-gain at every level, for ANY three
  tiny primes.
[PROOF of the computation] (i) The centre G0 = (a,b,c) is where it is tight.
- Adding the centre block (weight γ(pqr) <= 0.32, never forced: it shares two primes with each side) gives:
  - all four present and fully forced: 0.303 + 0.215 + 0.164 + 0.322 = 1.0045 (just above 1);
  - G0, G1, G2 present, G3 absent: up to 1.128.
- Cell blocks help case by case: the r-cell (c,ℓr) ⊃ G0 ∪ G2 ∪ G3 gives 0.585 + (forced G1) 0.303 = 0.888 in the
  all-present case. But a GLOBAL choice of cell blocks vs separate blocks fails at mixed points (computed: 1.02–1.2).
- Unexploited: the forcing chain continues at depth 2, 3, ... (every further shared label multiplies by another γ(p)).
  So the one-level pointwise criterion is not the end. Next: run (d) in the full-depth label space, where the weight of
  a block is γ along its whole forced chain. [OPEN]
[CORRECTION to (c)] The "bounded" case was mis-derived: a size-2 transversal may use TWO VALUES OF ONE COORDINATE (e.g.
the K4 family {000, 011, 101, 110} is covered by p-classes 0 and 1). The correct classification:
[PROOF, elementary] (c') An intersecting W ⊂ [p^2]×[q^2]×[r^2] is contained in a STAR, a TRIANGLE, or a K4
configuration:
    A = (a,x1,y1), B = (a,x2,y2), C = (a',x1,y2), D = (a',x2,y1)
(four full joint classes; each of the six pairs agrees in EXACTLY one coordinate).
- Proof: let S_a ⊂ [q^2]×[r^2] be the (q,r)-projection of p-class a. Distinct p-classes give pairwise
  cross-intersecting S_a.
- (i) If some S_i holds two words (x1,y1), (x2,y2) on no common line, every other S_j ⊂ {(x1,y2), (x2,y1)}.
  - With >= 2 other classes, those are all one word w, and S_i ⊂ lines through w: a TRIANGLE.
  - With one other class: if S_j has 2 words it is K4, else a triangle.
- (ii) Otherwise every S_i is in a line. A "fat" row (>= 2 words with distinct r) forces every S_j into that row: a
  q-STAR (columns likewise).
- (iii) Otherwise all S_i are single points, pairwise intersecting, hence in one row or one column: a STAR.
- (Consistent with Aharoni's theorem τ <= 2ν for 3-partite 3-graphs. [LIT, not needed])
[PROOF] (j) THEOREM T3 (pure three-prime model). Let X be any instance where every pair is handled (at any depth) at one of
three fixed distinct primes p, q, r. Then
    |X| <= K A^(0.66)   (in fact <= K A^α for every α >= 0.656 or so, for every prime triple; the worst is {2,3,5}).
Induction on A over pure 3-prime instances (cells are again such instances). Write γ(x) = x^(1−2α); at α = 0.66,
γ(2) = 0.801, γ(3) = 0.703, γ(5) = 0.598. Cases by (c'):
- STAR at p: n <= p F(A/p^2) <= γ(p) K A^α <= 0.801 K A^α.
- K4: all six cross relations are single-prime, so the forcing lemma (g) applies to every present pair. At a label
  point with k present blocks (each a full 3-prime cell, weight γ(pqr) <= 30^(−0.32) = 0.337), each block is forced at
  its k − 1 partners' distinct primes:
    Σ <= max_k k·0.337·0.801^(k−1) = 4·0.337·0.514 = 0.69 (k = 4) < 1.
- TRIANGLE (centre G0, sides G1, G2, G3 as in (h)):
  - DOUBLE COUNT: every member lies in >= 2 of the three stars (a,*,*), (*,b,*), (*,*,c), and the centre in 3. So
    2n + |G0| <= Σ_(stars) |star| <= (γ(p) + γ(q) + γ(r)) K A^α <= 2.102 K A^α.
  - FORCED POINTWISE on the centre-free part (h): |G1 ∪ G2 ∪ G3| <= max(γ(p)^2 (γ(q) + γ(r)), Σ γ(pair)^2,
    γ(pq)) K A^α <= 0.835 K A^α. So n <= 0.835 K A^α + |G0|.
  - With x := |G0|/(K A^α): n/(K A^α) <= min(0.835 + x, 1.051 − x/2) <= 0.979.
- All three cases are < 1, so the induction closes. ∎
- At α = 0.65 the {2,3,5} triangle gives 1.009 (fails). So this argument's threshold for three primes is α_3 ≈ 0.655,
  still below 2/3.
Meaning: the r!-wall (D44(f)) is broken for THREE tiny primes acting jointly at all depths, with the relaxed target
α < 2/3. The ingredients are (1) classification of the intersecting class-vector family, (2) forcing at
single-prime agreements, and (3) double counting with star bounds for multi-prime (centre) agreements.
[INSTINCT] General k: same three ingredients.
- Intersecting k-partite families → covered by few stars (fractional τ*) plus "single-agreement" parts, which force.
- The danger is τ* ≍ k/2 (majority families), where star double-counting gives (k/2)^(-1)·Σγ. But majority families
  have MANY single-coordinate agreements, hence lots of forcing.
- A clean general statement would be a weighted inequality mixing τ* and forcing. Test next on k = 4 majority-type
  families.
[PROOF of the computations; roadmap is INSTINCT] (k) General-k landscape at α = 0.66.
- STAR-LIKE families are cheap by fractional star covers, cost Σ y_(p,c) γ(p).
  - k = 4 majority (>= 3 of 4 agree with a centre): y = 1/3 on the centre stars gives (γ2 + γ3 + γ5 + γ7)/3 = 0.88.
  - Majority over k primes, all >= T0: cost ≈ 2γ(T0) < 1 once T0 >= 9. Majorities over primes like {2,3,5,7,11}
    (>= 3 of 5) give 1.03: these need forcing too (pairs agreeing in exactly one centre coordinate are single-prime).
- DESIGN-LIKE families: K4 is the truncated projective plane PG(2,2) minus a point/line, and Füredi's τ* <= k − 1 for
  k-partite intersecting families [LIT] is attained by truncated planes. These have boundedly many words, each a full
  k-prime cell of weight γ(Π p) (tiny), and pairs that are mostly single-agreement, so forcing handles them.
- MIXED families (the triangle was the k = 3 instance) need the min(double count, forced + centre) trade-off.
- A general proof would need a structure theorem: "intersecting k-partite = fractional-star part + single-agreement
  part, with interaction controlled". [OPEN] With unboundedly many primes the γ-sums must converge, e.g.
  [CORRECTED] γ(p)^2 = p^(−0.64), so even Σ_p γ(p)^2 diverges. Only Σ_p γ(p)^4 = Σ p^(−1.28) ≈ 1.26 converges, and
  the p-cell weights give Σ_p γ(p)/p = Σ p^(−1.32) ≈ 1.2. So the argument must never pay a bare γ(p) (or γ(p)^2) per
  prime, summed over all primes.
[PROOF] (n) Forcing with TWO common primes (Lemma F2).
- Let G, H have all cross pairs agreeing at depth 1 exactly at {p,q}, and take a common label pair (λp, λq).
- Inside the cell, the cross pairs are handled at depth >= 2 at p or q. So the depth-2 (c_2^p, c_2^q)-points of G'
  and H' form CROSS-intersecting 2-word families.
- Structure (as in Lemma C's proof):
  - (α) both lie on one common row or column: everything is forced at that prime (× γ);
  - (β) one side is a single point (forced at both primes), and the other lies on its row ∪ column: split into a
    p-forced part and a q-forced part;
  - (γ) a 2×2 swap: four pieces, each forced at one prime.
- So every member is forced at >= 1 of p, q. But in (β) the far side costs γ(p) + γ(q) (> 1 for {2,3}) relative to
  the cell, so F2 gives only partial gain. Multi-agreement overlaps must therefore be paid by STAR double counting, not
  by forcing. That is consistent with T3 (centre handled by double counting).
[INSTINCT → next test] The borderline family for general k is "≥ 3 of 5 agree with a centre" over {2,3,5,7,11}.
- Stars give 1.034. A pointwise forced bound on the triple-groups alone can reach about 1.12, when the four triples
  inside {2,3,5,7} are present unforced.
- The combination min(0.776 + x3/4, ...) is not yet below 1. One needs to use that the "four triples in a 4-set"
  configuration is itself star-cheap over the 4-set (cost 0.88). The star weights are GLOBAL, so this needs a
  label-dependent split of which star covers which triple-group. [OPEN]
[LIT-connection] (o) The tiny-prime problem is a LABELLED, RECURSIVE analogue of Erdős's pairwise-non-coprime problem.
- Centred families (members' class at p equal to a centre class ⟺ "p | n") with intersecting agreement sets are exactly
  sets of integers with pairwise common prime divisors.
- Ahlswede–Khachatrian, "Sets of integers and quasi-integers with pairwise common divisor", Acta Arith. 74 (1996)
  141–153 (https://pub.uni-bielefeld.de/record/1639674), together with their 1994 Erdős-coprime papers, study the
  extremal families. The natural candidates are E_i = {>= i+1 of the first 2i+1 primes}. [LIT, recalled; the exact
  extremal statement there is NOT verified by me]
- Our borderline families are exactly E_1 = triangle on {2,3,5} and E_2 = ≥3 of {2,3,5,7,11}. With γ(p) = p^(−1/3)
  (α → 2/3) instead of densities 1/p, the star-cover values are:
  - E_1: 1.036;
  - E_2: Σγ/3 = 3.045/3 = 1.015;
  - E_3 (≥4 of the first 7 primes): (3.045 + 0.425 + 0.389)/4 = 0.965;
  - E_i, i >= 3: < 1 and decreasing.
  So with the weights γ ≈ p^(−1/3), only E_1 and E_2 need forcing, and E_1 is done (T3).
- STRATEGY [INSTINCT]: an AK-type comparison/shifting theorem for the forced LP would say "the worst intersecting
  family is a star or some E_i". Then general k reduces to E_2 (finite) + T3.
  - Shifting toward a centre turns single agreements into multi-agreements (less forcing). So monotonicity of the
    forced LP under shifting is NOT clear. This is the key thing to check.
[NUMERICS by hand, partial; α → 2/3] (p) E_2 with forcing. Write U_x := {2,3,5,7} \ {x}, T_ab := {11,a,b}.
- Partner (single-agreement) pairs:
  - T_ab–U_b at a, T_ab–U_a at b;
  - T_23–T_57, T_25–T_37, T_27–T_35 at 11.
- Pure star double count: n <= 0.761 + n3/4, where n3 is the mass of the triple-groups. So it suffices that n3 <= 0.956.
- Explored vertex choices (each partner pair: one side exclusive, or both forced):
  - no T alive: n3 <= 0.865 (stars on {2,3,5,7});
  - all forced: n3 <= Σγ(T)^2 ≈ 0.51;
  - T_23, T_25, T_27 forced at small primes, exclusive at 11: n3 <= 0.839 (star 2 binds);
  - T_23, T_37, T_35: n3 <= 0.75;
  - T's exclusive at small primes kill U's: <= 0.8.
- Worst found ≈ 0.87 < 0.956, which would give n <= 0.98. Not a proof: the vertex space is 3^15, and the bound must be
  organised (e.g. an LP per vertex class). [OPEN but looks true with ~10% slack]
[PROOF of the computation] (q) Case "U_2 dead" of E_2 (U_2 killed by T_23 exclusive at 3), as a sample.
- n <= min(γ2, caps(U_3, U_5, U_7) + T_23) + T_35 + T_37 + q_(3,5,7,11).
- Taking the forcing caps through every alive partner gives <= 0.972. Sub-cases computed: 0.963, 0.972, 0.775,
  0.889. All < 1.
- So E_2 looks true with slack ≈ 3%, but a full case split is needed. [PARTIAL]
[PROOF] (r) Relaxed kernel bound (Erdős–Lovász), with γ = p^(1−2α).
- If no single (p,c) is a transversal, X is covered by the minimal transversals K (each of size >= 2). There are
  <= k^s of size s.
- Cost <= Σ_(s>=2) (k γmax)^s <= (kγmax)^2/(1 − kγmax) <= 1/2 when kγmax <= 1/2, i.e. all k primes >= (2k)^(1/(2α−1))
  ≈ (2k)^3.
- So T_k holds (one-level, without forcing) whenever all k primes are >= (2k)^3. Useless for the polylog range, where
  k ≍ (log A)^300/log, but it shows that bounded k with "large" tiny primes is easy.
[PROOF only up to isolated blocks; see the CORRECTION after (w)] (s) CENTRED families without deeper handling are
lossless, for ANY number of primes.
- "Centred": at each prime, every member's depth-1 class is either the centre class c_p or a class used by no other
  member. Let T(y) := {p : class = c_p}. Agreement sets are then T(y) ∩ T(y'), and validity needs these pairwise
  nonempty.
- If every pair is handled at DEPTH 1, then the cylinders Cyl(y) = {ℓ : ℓ_p = λ_1^p(y) ∀p ∈ T(y)} are pairwise
  disjoint. By the Kraft lemma (D57(j)), grouping members by (T, ℓ_T):
    n <= Σ_(T, ℓ_T used) F(A/Π_T p^2) <= K A^α Σ (Π_T 1/p)·γ(T) <= K A^α·max_T γ(T) <= γ(2)·K A^α.
- So in the AK-analogue, EVERY loss comes from DEEPER handling (shared labels at all common primes). This is exactly
  where forcing and double counting were needed in T3 and E_2.
- At a label point ℓ where several groups overlap, the present members must agree in a DEPTH-2 class at a common
  prime. That is an intersecting problem with supports T(y), but no longer centred. So the general structure
  re-appears one level down, and an induction must handle "intersecting with supports" families.
[PROOF of the bounds; the case split is incomplete] (t) More on E_2 (α → 2/3, γ_p = p^(−1/3)).
- Three valid upper bounds:
  - (D) double count: n <= 0.865 + n_T/3;
  - (V_p) avoidance: n <= γ(p) + mass(groups avoiding p), since star p holds everything else;
  - caps through the forcing region at each partner pair. At 11, 2γ(11) < 1, so e_X + e_Y <= 1 there: forcing never
    pays at 11.
- n_T <= Σ over 11-pairs of max(γ(X) e_X^small, γ(Y) e_Y^small).
- Case n_T <= 0.40: (D) gives n <= 0.998 (thin!).
- Case n_T > 0.40: needs some T exclusive at a small prime (forced-at-both gives at most 0.311), which kills a U.
  Sampled configurations then give:
  - all T forced (T_23, T_25, T_27 alive): n <= 0.934 via (V_2) (star 2 binds);
  - T_23 exclusive + others forced: n <= 0.82;
  - U_2-heavy configurations: n <= 0.7–0.9.
- So E_2 looks TRUE for the one-level forced LP, but the margin in the clean case is only 0.2%. A complete proof
  needs either a full case split or a slightly larger slack (e.g. exploiting quads/full exactly). [OPEN, low priority]
[PROOF-sketch] (u) T3 + medium primes (abstract model): if every pair is handled at one of three fixed tiny primes or at
a prime >= Q0 = (log A)^300, then F <= K A^(0.66).
- Coverage split with θ = 1/log^2 A.
  - Y_M := {medium coverage >= θ}. If |Y_M| >= n/2, the box lemma runs on the medium partitions exactly as in D58(1).
    Medium recursion steps lose <= p^(1/3); the deep term is <= A^(0.655).
  - Otherwise Y' := X \ Y_M has |Y'| >= n/2, and every y ∈ Y' agrees in tiny classes with all but 2θ|Y'| members of
    Y'.
- ROBUST FORCING. Let G, H be such that cross pairs agree at depth 1 only at the tiny prime p (the others may be
  medium-handled, at most θn per member). If |G^λ|, |H^λ| > 4θn, then all but 2θn members of each lie in ONE depth-2
  p-class (majority argument).
- ROBUST CLASSIFICATION. Heavy words (mass > 2θ) are pairwise intersecting (a disjoint pair would put > 2θ of
  non-agreeing partners on each).
  [GAP CLOSED] There are at most Π p^2 <= (pqr)^2 depth-1 class vectors (900 for {2,3,5}). So the light words total
  <= 2θ(pqr)^2 = O(1/log^2 A) of the mass, which is negligible. Blocks with |G^λ| <= 4θn likewise total O(θ)n.
- Avoid the factor-2 loss as in T1: put ε := 1/log A.
  - If |Y_M| > εn: box on Y_M. The threshold branch has no ε (n <= (2tm/θ)·max_q q F(A/q^2) <= K A^α). The deep
    branch pays 1/ε, which is harmless against A^(0.655).
  - If |Y_M| <= εn: n <= |Y'|/(1 − ε), and |Y'| <= (0.979 + O(θ)) K A^α by robust T3.
- Per level the factor is (1 + O(θ)) or (1 − ε)^(−1), but these appear only at the T3 steps, whose own factor is
  <= 0.98. So there is no accumulation.
- STATUS: [PROOF-sketch, no known gap] Abstract Theorem T3+M.
[PROOF only up to isolated blocks; see the CORRECTION below] (w) ANY family in which every pair is handled at DEPTH 1 (at some prime) has n <= γ(2)·K A^α. No centring
needed, and any number of primes.
- Let S(y) := the primes at which y is depth-1-handled with someone. A Kraft block is the set of members with the
  same S, the same classes on S and the same labels on S. Cylinders of distinct blocks are disjoint: a depth-1
  handling at p ∈ S ∩ S' with different labels separates them.
- Hence Σ_blocks Π_S (1/p) <= 1. Each block is <= Π_S (1/p)·γ(S)·K A^α (a single cell at S). So
  n <= max_S γ(S)·K A^α <= γ(2) K A^α.
- COROLLARY: every loss in the tiny-prime problem comes from pairs handled ONLY DEEPER (they share the depth-1 CELL
  at every prime where they share the class). At a label point ℓ, the blocks whose cylinders contain ℓ form a family
  whose cross pairs are all deeper-handled. This is an "intersecting-with-supports" family at depth 2, the
  self-similar core. T3's forcing is its single-agreement case.
[CORRECTION to (s) and (w)] Both proofs apply F(A') <= K A'^α at scales A' = A/Π_S p^2 < 1, where it is FALSE
(a nonempty block has >= 1 member; the true floor is F(A') <= C0(1 + A')).
- Correct statement:
    n <= γ(2) K A^α + 2 C0 · N_iso,   N_iso := #{Kraft blocks with Π_S p > √A}   ("isolated" blocks, D57(k)).
  Proof: as before for the blocks with Π_S p <= √A, using Σ E^(−2α) <= Σ E^(−1)·max E^(1−2α). Isolated blocks have
  size <= 2C0 by capacity.
- So (s)/(w) do NOT prove losslessness for depth-1-handled families. They reduce it to bounding isolated blocks: the
  D57(k) problem, now for depth-1-handled families.
- T3 is unaffected: with three primes there are O(1) cells per level and the floor is O(1), absorbed for A >= A0.
  The D59(l) framework already had the floor term c0 A^(−α).
- Examples for N_iso (depth-1-handled, all primes <= Q):
  - Higher-dimensional net (members = F_b^d; primes = directions of PG(d−1, b); class = line; label = position):
    needs ≍ b^(d−1) distinct primes >= b, so b^(d−1) <~ Q and n = b^d <= Q^(d/(d−1)) <= Q^2.
  - One shared class vector at all k primes: n <= min(Π p, C0(1 + A/Π p^2)) <= √A·O(1).
  - [CONJECTURE] For depth-1-handled families over primes <= Q, N_iso <= C √A·Q^(O(1)). This would restore (s)/(w)
    for the target. Not proved: the natural truncated-cylinder argument is D59(m)'s stalled truncated Kraft.
[PROOF] (y) ANCHOR LEMMA (abstract digit model, ANY primes, any depths). For every member y0,
    n <= K A^α · Σ_(p ∈ supp(y0)) g(p) + 2 C0 |supp(y0)| + 1,   g(p) := (p − 1)/(p^(2α) − 1),
where supp(y0) := the primes at which y0 is handled with someone.
- Proof.
  - Every z ≠ y0 is handled with y0 at some (p, j), with j <= d_p(y0). So z lies in the ROW (p, j): it shares y0's
    prefix c_1 λ_1 ... c_j at p, and λ_j(z) ≠ λ_j(y0).
  - Row (p, j) is a union of p − 1 label cells, each a valid sub-instance at scale A/p^(2j). So
    |row| <= (p − 1) K A^α p^(−2jα) while p^(2j) <= A.
  - Rows with p^(2j) > A all lie inside y0's class-prefix cell at depth ⌈log_p √A⌉, which has <= 2C0 members.
  - Summing the geometric series over j gives g(p).
- Values at α → 2/3:
  - g(2) = 0.658, g(3) = 0.601, g(5) = 0.530, g(7) = 0.484, g(11) = 0.427, g(29) = 0.318;
  - for large p, g(p) ≈ p^(−1/3).
- COROLLARY. If some member has a LIGHT support (Σ_supp g <= 1 − δ), the induction closes at that level. This holds
  for any single-prime support, or {2, p} with p >= 29.
  - The core is therefore HEAVY-SUPPORT families, where every member is handled at a set of primes with Σ g > 1:
    e.g. >= 2 primes <= 23, or >= p*^(1/3) primes >= p*.
- The lemma is weaker than star covers for AK-type families (E_2: lightest support {5, 7, 11} gives 1.44, versus
  the star cover 1.015).
  - It is a general-k tool with no classification needed. With forcing and Kraft it is one of the three LP
    ingredients (star / anchor rows / Kraft).
- Note on self-similar constructions [PROOF]. If every cell of a one-level structure is a full copy and the cells
  are pairwise handled within their descriptors, then Kraft (Σ E_C^(−1) <= 1) and the Moran equation
  Σ E_C^(−2β) = 1 force β <= 1/2.
  - So exponents > 1/2 in the abstract model come ONLY from the capacity floor (isolated members; e.g. the tree of nets
    gives √(AQ)).
  - Every loss in the induction is a covering inefficiency for isolated members, i.e. D57(k) is THE core.
[CHECK] (x) Consistency of Theorem G with notes 7361/7363 (K22-free point–plane incidences are Θ(n^(7/5))).
- 7363's construction:
  - |A| ≍ S^(3/2) normals with pairwise |prim(a × a')| >= N ≍ S^(5/4);
  - points Z^3 ∩ [0, N/2)^3;
  - for EACH normal, all planes a·z = e through lattice points, i.e. ≍ S planes per normal through any unit ball,
    spacing 1/S.
- The grid model (D45(b)) assumes each normal's planes are well spaced (gaps >= c). That is the "doubly-spread"
  hypothesis inherited from the fixed-radius reduction. So a location clique has O(1) planes per normal, and 7363's
  configuration is NOT a grid-model configuration.
- In 7363 the pairs within a cap have |prim| >= N, so caps hold O(1) normals. Its 7/5 comes entirely from many
  parallel planes per normal.
- Hence no contradiction: G concerns the doubly-spread regime only. This matches 7363's own conclusion that a proof
  must use the fixed radius (here: the spacing of a normal's planes).
[INSTINCT, with a concrete route] (v) GRID version of T3 + G (handlers in {p,q,r} ∪ [(log A)^300, ∞)).
- Low-covered members: box, as in D58(1).
- Members with High coverage >= 1 − θ': the D49 sieve with tiny-agreeing pairs as bad pairs, as in D58(2). This gives
  A^(0.65); the factor 2 from restricting is harmless here.
- Mixed members (tiny coverage >= θ'): use D52's CELL LEMMA. With a good anchor, big cells (tiny joint classes ×
  High blocks) are pairwise DEPENDENT, i.e. they form an intersecting 3-partite family of cells.
  - D52(b) paid "m/2 per level" for such families. Lemma C plus the T3 bounds (star 0.80 / triangle 0.98 / K4 0.69)
    should replace that loss by a GAIN.
  - The forcing lemma needs the depth-2 tiny class of cells. In the grid, "handled deeper at p" means p^2 | g, so
    forcing is the same statement. [plausible]
- The remaining caveats are D52's: small cells total <= √(#cells·A_e·β), fine for (pqr)^2 = O(1); good anchors exist.
- If this works it extends D51 (one small prime) and D52 (crude T_m) to an honest "three small primes beat 7/5" in the
  grid model.
[PROOF-sketch of the case analysis; bookkeeping open] (z) Grid T3 via ancestor anchors (refines (v)).
Model: D52 with three fixed tiny primes {p, q, r} plus handlers >= P > A^(1/4). Node N = a joint point of
P^3(Z/p^e q^f r^g); cells = joint P^2-classes (<= 7·13·31 for {2,3,5}).
- GOOD-ANCHOR CRITERION [PROOF].
  - Let N* be an ancestor of N, with N inside cell K* of N*, and let x ∈ N* lie in a cell independent of K*.
  - Then x is handled with NO member of N at a tiny prime. x and N share all prefixes up to N*'s level and differ in
    class there at every tiny prime, so no tiny handling is possible at any depth.
  - So x is a good anchor for N. (For one prime this is D51(a)'s ancestor anchor.)
- Dichotomy at a node N with a good anchor: by D52(a) the big cells are pairwise DEPENDENT.
  - By Lemma C they form a star, a triangle or a K4 configuration (+ small cells).
  - So the abstract T3 bounds apply (star 0.80 / K4 0.69 / triangle 0.98), PROVIDED the forcing lemma holds in the
    grid. Forcing needs only "handled at p deeper ⟺ same depth-2 p-class and different depth-2 label", which is the
    node/part structure. [plausible, not checked against D50(c)'s exact parts]
- ANCHORLESS nodes: N's lineage cell at EVERY ancestor meets every nonempty cell there (a transversal).
  - If N itself has two independent nonempty cells K1, K2, then every descendant inside K1 (resp. K2) has a good anchor
    from K2 (resp. K1) FOREVER.
  - So an anchorless chain must pass through cells that meet both K1 and K2: lines (two coordinates fixed). That cuts
    the scale by (pq)^2 instead of p^2.
- Accounting (as in D51(b)): anchorless doubling nodes cost a factor <= ~5, but each is followed by a 2-prime drop. So
  along any branch they should cost at most A^(O(1)/log(min pq))... [NOT done]. The k0 trick of D51(b) would make it
  A^(small).
- If completed: "three small primes + large primes (> A^(5/18+δ)) beat 7/5 in the grid model". This is the first
  multi-small-prime grid result without D52's (3m/2)^depth loss.
- [PROOF of the obstruction] Follow-up: the anchorless INTERSECTING chain is a real obstacle.
  - At an anchorless node whose nonempty cells are pairwise dependent (a triangle, say), FORCING FAILS in the grid.
    Two triangle groups sharing a q-label but lying in different depth-2 q-classes may have all cross pairs
    LARGE-handled, and no anchor is available to forbid it.
    - Internal anchors share a class with the whole node at some tiny prime, so they are tiny-handled with the node
      at that depth. (Checked for all three group types.)
  - Without forcing, the triangle costs 1.051 per level (D59(b) double count). Over <= log_4 A levels that is
    A^(0.66 + log 1.051/log 4) = A^(0.696) > A^(2/3). INSUFFICIENT.
- So the grid version needs either (i) forcing without anchors, i.e. a sieve statement "two sub-instances sharing a
  tiny label with all cross pairs large-handled are lopsided", or (ii) a proof that anchorless triangle chains are
  short. Neither is in hand. [OPEN; same wall as D51(c)]
[PROOF-sketch modulo D50(c)'s count lemma] (z') Anchor-FREE version for P >= A^(1/3+δ): THEOREM T3-grid. If every pair
is handled at one of three fixed tiny primes or at a prime >= P >= A^(1/3+δ), then
    |X| <= K A^(0.66) + C A/P + Small <= A^(2/3 − δ').
- Key point: D50(c)'s count lemma needs only a nondegenerate y, not a good anchor. If all cross pairs between U and V
  are large-handled at node N (modulus M), then for y ∈ U every z ∈ V has g_yz >= M·P. So
    min(|U|, |V|) <= C(A_N/P + (N/T) log).
- Classification without anchors: two independent cells have all cross pairs large-handled, so cells of size
  > C A_N/P are pairwise dependent, and Lemma C applies.
- Forcing without anchors (fixing (z)'s obstruction):
  - Let G^λ, H^λ be triangle groups sharing a q-label, with their non-centre parts in depth-2 q-classes d ≠ d'. Their
    cross pairs are not tiny-handled (they differ at p and r and are in different depth-2 q-classes), hence
    large-handled.
  - So min(|G^λ_d|, |H^λ_(d')|) <= C A_N/P. With <= q^2 + q + 1 depth-2 classes, all but O(q^2 A_N/P) of
    G^λ ∪ H^λ lies in ONE depth-2 class.
- So T3's bounds (0.80 / 0.69 / 0.98) hold at every node with an additive defect O((pqr)^2 A_N/P).
- Summed over the recursion tree:
  - each level multiplies the node count by <= (labels) and divides the scale by >= p^2;
  - so Σ_nodes A_N/P is geometric, giving O(A/P).
- MEANING:
  - For P >= A^(1/3+δ), the grid problem reduces to the ABSTRACT problem, with defects. The transfer works for any
    bounded tiny-prime set (cells <= Π p^2 <= A^ε) whose abstract proof is robust to O(A_N/P) defects in
    "independent cells are small" and forcing.
  - For P in (A^(1/4), A^(1/3)] the sieve and good anchors are needed, i.e. D51's ancestor-anchor regime, and (z)'s
    anchorless-chain obstruction applies there.
- Compared with D52(c) (crude T_m), the (3m/2)^depth loss is gone for m = 3 in the P >= A^(1/3+δ) regime.
- [PROOF-sketch] Combination with Theorem G's Low range. Allow handlers in
    {p, q, r} ∪ [Q0, 2A^(3/10)) ∪ [A^(1/3+δ), ∞).
  - At each node, redo the coverage split relative to the node (as in D59(u), with ε = 1/log A).
  - Low-covered members: box lemma (deep term A^(0.655)).
  - The rest: T3-grid with defects. Count lemma with <= θ|N| Low partners per member gives
    min <= C A_N/P + θ|N|, absorbed as in (u).
  - The ONLY excluded window is [2A^(3/10), A^(1/3+δ)). There the count lemma is too weak and the sieve needs good
    anchors (z). So "three tiny primes + everything else except that window" beats 7/5 in the grid model.
[PROOF of the computations] (aa) Designs and the centred LP.
- CENTRED LP. Setting: centred model, with non-centre classes pairwise distinct. Groups G_T (support T) and a uniform
  label point ℓ. Densities d_T(ℓ) := |G_T ∩ cell(ℓ|_T)|·Π_T p/(K A^α), so n = K A^α E_ℓ Σ_T d_T(ℓ). Constraints:
  1. d_T <= γ(T) (joint cap);
  2. FORCING: if T, T' are both present at ℓ with T ∩ T' = {p}, then d_T(ℓ) <= γ(T)γ_p;
  3. STAR: E[Σ_(T∋p) d_T | ℓ_p] <= γ_p;
  4. d_T depends only on ℓ|_T.
  The conjecture (centred case) is that the max is <= 1 − δ.
- Without forcing (constraints 1 + 3 only), the value Λ can exceed 1 well beyond E_1.
  - FANO plane on the primes {2, 3, 5, 7, 11, 13, 17}, lines {2,3,7}, {3,5,11}, {5,7,13}, {7,11,17}, {11,13,2},
    {13,17,3}, {17,2,5}.
  - g_T = γ(T) for every line is star-feasible. Star loads:
    | prime    | 2     | 3     | 5     | 7     | 11    | 13    | 17    |
    |----------|-------|-------|-------|-------|-------|-------|-------|
    | load     | 0.620 | 0.585 | 0.493 | 0.509 | 0.426 | 0.397 | 0.387 |
    | γ (cap)  | 0.794 | 0.693 | 0.585 | 0.523 | 0.450 | 0.425 | 0.389 |
  - Total Λ >= 1.139 > 1.
- With forcing: any two lines meet in exactly ONE point. So at any ℓ with >= 2 lines present, every present line is
  forced, and pointwise Σ <= 0.794·Σ γ(T) = 0.905. With one line present, pointwise Σ <= max γ(T) = 0.288. So the Fano
  family is <= 0.905 K A^α.
- Moral: star covers alone fail for designs (PG(2, q) gives τ*·γ ≈ q^(1/3) → ∞), but designs are single-agreement,
  where forcing is strongest. Their joint caps γ(T) also decay fast with |T|.
  - The danger is confined to small supports on primes with γ_p > 1/2, i.e. {2, 3, 5, 7}.
  - Consistent with p-biased EKR: for weights < 1/2, stars are optimal (Ahlswede–Khachatrian, p-biased version) [LIT,
    recalled]. γ_p > 1/2 exactly for p <= 7.
- [INSTINCT] Route to a general centred theorem:
  (i) pointwise, every present T is forced unless all its partners meet it in >= 2 primes;
  (ii) 2-agreeing structures on primes >= 11 are handled by star covers (all weights < 1/2, p-biased EKR heuristic);
  (iii) 2-agreeing structures touching {2, 3, 5, 7} form a finite case analysis (E_1, E_2 and relatives).
[PROOF] (bb) BIASED-MEASURE LEMMA. Let μ := the product measure on sets R of primes with Pr[p ∈ R] = γ_p =
p^(1−2α), α ∈ [0.65, 2/3]. Then every intersecting up-set 𝓤 has μ(𝓤) <= 0.802 (= γ_2 + O(10^(−3))).
- Step 1 (coupling, primes >= 11, where γ_p <= 0.47 < 1/2). Let R be μ-random, and let R' ⊂ R^c include each
  p ∉ R independently with probability γ_p/(1 − γ_p). Then R' is also μ-distributed and disjoint from R. So for
  CROSS-intersecting up-sets 𝓐, 𝓑 on primes >= 11: μ(𝓐) + μ(𝓑) <= 1 + Pr[R ∈ 𝓐, R' ∈ 𝓑] = 1.
- Step 2 (the four small primes). Write μ(𝓤) = Σ_(S⊂{2,3,5,7}) w(S) a_S, where:
  - w(S) := Π_(S) γ Π_(S^c)(1 − γ);
  - a_S := μ'(𝓤_S), with 𝓤_S := {R' on primes >= 11 : S ∪ R' ∈ 𝓤}.
  For S ∩ S' = ∅ the families 𝓤_S and 𝓤_(S') cross-intersect, so a_S + a_(S') <= 1.
  Pairing each S with its complement in {2,3,5,7}: μ(𝓤) <= Σ_pairs max(w(S), w(S^c)).
- Odds o_p := γ_p/(1 − γ_p).
  - At α → 2/3: o = (3.854, 2.257, 1.410, 1.096). Every S ∋ 2 beats its complement (worst case: {2} = 3.854 >
    {3,5,7} = 3.488). So the bound is Σ_(S∋2) w(S) = γ_2 = 0.794.
  - At α = 0.66: {3,5,7} beats {2} narrowly. The bound becomes γ_2 − w({2}) + w({3,5,7}) = 0.801 + 0.0006.
- [CONJECTURE: "labelled EKR"] In the centred model (non-centre classes distinct), n <= K A^α · μ(𝓤(X)), where
  𝓤(X) := the up-closure of the supports.
  - Combined with (bb) this gives n <= 0.802 K A^α: STARS EXTREMAL. That would close the centred case for every
    number of primes.
  - Evidence:
    - stars are tight (μ = γ_p);
    - the best triangle constructions found are <= 0.51, e.g. G_23 on 2-label 0 plus G_25 on 2-label 1 gives 0.507,
      versus μ(Up{2,3} ∪ Up{2,5}) = 0.693;
    - the full joint class G_23 forces G_25 = G_35 = ∅ by forcing.
  - So T3's 0.979 is probably far from tight (truth ≈ 0.794).
  - Difficulty: the naive induction on the prime 2 needs μ(𝓐_λ) + μ(𝓑) <= μ(𝓐 ∪ 𝓑) for cross-intersecting pieces,
    which is false in general. A correct recursive potential is not yet found.
- [PROOF that these routes fail] Attempts at the potential.
  (1) Naive induction on the prime 2 (X = X_2^0 ∪ X_2^1 ∪ X_¬2).
      - Triangle with G_35 full: the induction estimates γ_2·0.693 + 0.405 = 0.955, versus the conjectured 0.776.
      - The slack lost is LABEL USAGE: G_35 consumes 3- and 5-labels that G_23 and G_25 then cannot use without
        being forced. So any potential must track labels.
  (2) Label-aware measure: random (R, ℓ), with R ⊂ {(p, j)} (each included with probability γ_p) and ℓ uniform labels.
      - A cell C (support T, labels ℓ_T) covers (R, ℓ) with probability ν(C) = Π_T γ_p/p, and |C| <= K A^α ν(C).
      - The conjecture follows if every point is covered by cells whose forcing-weighted sum is <= 1.
      - At depth 1 this FAILS: triangle cells at a common ℓ are each forced at two primes, and Σ γ_pγ_q = 1.42.
      - Refining to all depths makes cylinders disjoint, but then members are the cells, and ν(Cyl(y)) = D(y)^(−2α)
        relates to counts only for D(y) <= √A. Isolated members again.
  CONCLUSION: labelled EKR = "count <= K A^α × measure of a suitably COARSENED cover". Choosing the coarsening (which
  sub-instances to treat as cells) is exactly the isolated-member problem. All three formulations (the one-level LP,
  N_iso, measure coarsening) are the same core.
[PROOF] (cc) TYPE RECURSION: forcing recursively gives exact values far below the star bound.
- Type S2: all members in the centre class at 2; supports exactly {2,3} (group G_23) or {2,5} (group G_25); centre
  classes at 3 and 5 with distinct non-centre classes.
- Claim: n <= γ_2 γ_3 K A^α = 0.550 K A^α. (Compare: star bound γ_2 = 0.794, μ(Up{2,3} ∪ Up{2,5}) = 0.693, and the
  pointwise forced bound 0.805.)
- Proof (induction on A; floor O(1) as usual). Split by the 2-label λ.
  - Only G_23^λ nonempty: it lies in the joint {2,3} class with label λ, so <= 3F(A/36) = γ_3·K(A/4)^α.
  - Only G_25^λ: <= γ_5 K(A/4)^α.
  - Both nonempty: cross pairs agree only at 2 and share the label there, so by forcing the union lies in ONE depth-2
    class at 2. It is again of type S2 at scale A/4, so <= V·K(A/4)^α.
  - Hence V <= γ_2·max(γ_3, γ_5, V), and V = γ_2γ_3 is consistent (γ_2 V < V).
- Lesson: pointwise forcing bounds (cap × γ_p, inner value 1) are loose by up to 50%. The forced union is a sub-instance
  of the SAME restricted type, so its inner value is the recursive V, not 1.
- PROGRAM (finite, for k = 3 and then for {2, 3, 5, 7}): types = intersecting support families on the primes, with
  depth renaming. Write V(type) <= max over label-sharing patterns of the expected sum of cap × V(sub-type), and solve
  the finite system by value iteration.
  - Expected outcome: V(any type) <= γ_2 (STARS EXTREMAL for k = 3), sharpening T3's 0.979.
  - Not done by hand: the triangle has 30 label patterns with sub-types. [OPEN, mechanical, needs a script]
[PROOF] (dd) Slice double counting with type values: a sharper triangle.
- Centre-free triangle on {2,3,5} (groups G_23, G_25, G_35). Each group lies in exactly two stars, so
  2n = Σ_p |star_p|.
- star_p splits by the p-label λ into slices at scale A/p^2. A slice holding only one group lies in that group's joint
  class, with value γ_other. A slice holding both groups is FORCED into one depth-2 class at p, hence of type S_p
  (value V(S_p) = γ_p·max of the other γ's, by (cc)).
- Hence:
  - |star_2| <= γ_2 max(γ_3, γ_5, V(S_2)) = 0.550;
  - |star_3| <= γ_3 max(γ_2, γ_5, V(S_3)) = 0.550;
  - |star_5| <= γ_5 max(γ_2, γ_3, V(S_5)) = 0.464.
  So the centre-free triangle has n <= 0.782 K A^α < γ_2 = 0.794. STARS BEAT TRIANGLES.
- With a centre G_235 of mass x:
  - n <= 0.782 + x (the non-centre part is itself a valid triangle family);
  - n <= (Σ γ_p − x)/2 = 1.036 − x/2 (crude slices <= 1);
  - so n <= 0.951 (at x = 0.169). This improves T3's 0.979 to 0.951 and lowers the threshold α3 slightly.
  - A sharper centre analysis (F2 inside slices) should reach about γ_2.
- PLAN for E_2 (>= 3 of {2,3,5,7,11}): 3n_3 + 4n_4 + 5n_5 = Σ_p |star_p| and |star_p| <= γ_p·(slice value). A slice
  is a pair-family on the other four primes, with disjoint pairs forced into one depth-2 class at p.
  - If every slice is <= v* < 0.985, then n <= v*·Σγ/3 < 1, and E_2 closes rigorously.
  - Intersecting slices are stars (<= γ_3) or triangles (<= 0.782 by the above). Slices with disjoint pairs need a
    finite forced analysis. [OPEN, finite]
[PROOF] (ee) LABELLED EKR FOR GRAPH SUPPORTS (any number of primes). Setting: centred families (non-centre classes
pairwise distinct) in which every support has size <= 2. Then n <= γ_2 K A^α + O(1): STARS ARE EXTREMAL.
- Supports pairwise intersect, so they form a star (all contain p, including possibly {p} itself) or a triangle
  {pq, pr, qr}. A singleton {p} must meet everything, which forces a star.
- STAR at p (groups G_p, G_pq for any set of q's). Split by the p-label λ.
  - A slice with ONE group: G_pq^λ lies in the joint {p,q} class, so its value is γ_q < 1. G_p^λ alone has value <= 1.
  - A slice with >= 2 groups: every cross pair agrees only at p with the same label, so by pairwise forcing all
    present groups lie in ONE depth-2 class at p. That is again a star of the same type at scale A/p^2, with value V.
  - Hence V <= γ_p·max(1, V), so V <= γ_p <= γ_2. Only p slices per level, so the floor is O(1).
- TRIANGLE {p, q, r}: (dd) gives <= (1/2)(γ_p max(γ_q, γ_r) + γ_q max(γ_p, γ_r) + γ_r max(γ_p, γ_q)). The worst case
  is {2,3,5}: 0.782 < γ_2.
- So for graph supports the conjectured bound of (bb) (with μ replaced by its upper bound γ_2) HOLDS.
- What remains for labelled EKR (centred):
  - supports of size >= 3 with multi-agreement (F2 regime; the centre of the triangle is the first case);
  - beyond that, non-centred coincidences and isolated members.
[PROOF of the reduction; see the CORRECTION below] (ff) E_2 (supports = 3-subsets of P = {2,3,5,7,11}, supersets
allowed) is REDUCED to one 4-prime slice bound (W_2 < 0.944).
- Double count: every support has size >= 3, so 3n <= Σ_p |star_p| <= Σ_p γ_p W_p, where W_p := the max slice value.
- A slice at p (fixed p-label) is a family on the other four primes, with relative supports of size >= 2. Two groups
  with DISJOINT relative supports agree only at p (same label), so they are FULLY forced into a common depth-2
  p-class.
- Intersecting slices:
  - star at q: value <= γ_q (the (ee) star recursion; it works for relative supports of any size);
  - triangle on three of the four primes: <= (dd)-type values, e.g. 0.586 for {3,5,7}. [WITHDRAWN in (gg): inside a
    slice the forcing is two-coloured, so (dd) values do not transfer; valid bound (γa+γb+γc)/2 <= 0.9005]
  So W_p^int <= γ_(smallest prime other than p): W_2 <= γ_3 = 0.693, and W_p <= γ_2 = 0.794 for p ≠ 2.
- Non-intersecting slices: the disjointness graph on the present groups splits into components. Each component lies
  in one depth-2 class, with value <= γ_p·max_e γ(e) (matching type, recursion as in (cc)).
  - For p = 2: 0.794·0.405 = 0.322 per component.
  - Groups meeting all present supports form an intersecting set of cross edges, i.e. a star of 2 edges:
    <= γ_q γ_r <= 0.405.
  - With two matching components: <= 0.644 + label-splitting losses. With three: each vertex's labels are split among
    three edges, so even smaller.
  - [CHECK LEFT: a careful bound for the 3-perfect-matching slice, including relative supports of size 3, which is
    believed <= 0.75.]
- [CORRECTION, same session] The claim W_p^int <= γ_(smallest other prime) is WRONG.
  - Intersecting slices may be triangles WITH a centre. The (dd) bound for those is ~0.80 in the slice at 2
    ({3,5,7}) and ~0.86 in the slices at 3, 5, ... .
  - Other intersecting 4-point families (e.g. star_q ∪ Up{r,s}) have no clean bound yet.
- What IS proved [PROOF]: using the trivial W_p <= 1 for p ≠ 2,
    3n <= 0.794·W_2 + (0.693 + 0.585 + 0.523 + 0.450) = 0.794 W_2 + 2.251,
  so E_2 closes (n < K A^α) as soon as W_2 < 0.944.
- So E_2 is REDUCED to one 4-prime slice bound: families on {3,5,7,11} with relative supports of size >= 2, where
  disjoint supports are fully forced at 2, have value <= 0.944.
- Evidence for that slice bound:
  - star <= 0.693;
  - triangle {3,5,7} with centre <= 0.796 [WITHDRAWN in (gg); valid: <= 0.9005];
  - all-3-subsets <= 0.75;
  - matching components <= 0.322 each.
  - The open sub-case is star_q ∪ Up{r,s}-type, whose crude bound is 0.999. [OPEN, finite]
    → (gg): NOT finite at the level of caps. The cap LP reaches 0.960 in that sub-case and 1 (trivial) when all three
      matchings are blocks; closing needs (2,q)-cell bounds with label competition.
[PROOF of the LP values; CORRECTION to (ff)'s evidence] (gg) The 4-prime slice check, pushed: what caps prove, and why
they cannot finish.
- Setting: the 2-slice Y of E_2, groups G_T for T ⊂ Q = {3,5,7,B} (B := 11), |T| >= 2. The six pair groups fall into
  three perfect matchings M1 = {35 | 7B}, M2 = {37 | 5B}, M3 = {3B | 57}. Two relative supports are disjoint iff they
  are the two sides of one matching.
- CORRECTION. Inside the slice every member has the same 2-label. Two groups meeting (in Q) only at q can therefore be
  handled deeper at q OR deeper at 2: the forcing is TWO-coloured, and the (dd) triangle values do not transfer.
  - Withdrawn: "triangle {3,5,7} <= 0.586 / with centre <= 0.796" in the slice. Valid: star count, <= 0.9005.
  - Still valid: one-colour forcing at 2 for DISJOINT relative supports (they share nothing in Q), hence the block caps.
- CAP LP (all valid): stars s_q <= γ_q; joint g_T + (supersets of T) <= γ(T); BLOCK: if both sides of M_i are present
  they lie in one 2'-class (depth-2 class at 2), so g_e + g_ē <= b_i := γ2·max γ(e) = (0.322, 0.288, 0.248) and each
  side <= γ2γ(e) (e.g. g35 <= 0.322, g7B <= 0.187).
- [PROOF] Let F := the set of matchings with both sides present.
  - F = ∅: the pair supports pairwise meet, so they lie in a star or a triangle of K4.
    - Star at q: everything except the one triple avoiding q is in star_q, so <= γ_q + γ(Q∖q) <= 0.831.
    - Triangle {a,b,c}: every support contains >= 2 of a, b, c, so <= (γa+γb+γc)/2 <= 0.9005.
    So W <= 0.9005 when F = ∅.
  - PAIRS-ONLY slices (no triples, no Q) are <= 0.941.
    - |F| = 1, with the other edges f, h through a common vertex q: star_q holds f, h and one block side, so
      P <= γ_q + γ2γ(block side avoiding q). The max over the 12 cases is 0.936 (M3 with 35, 37).
    - |F| = 2: P <= b_i + b_j + γ(f) <= 0.941 (M2 + M3 + 35).
    - |F| = 3: P <= 0.858.
- [PROOF of the LP values] The cap LP CANNOT give W_2 < 0.944. Feasible points:
  (1) M3 block + edges 35, 37 + triple 57B: g35 = .318, g37 = .256, g3B = .119, g57 = .129, g57B = .138. Stars 3, 5, 7
      are tight, the block cap is tight, every joint cap holds. Total 0.960.
      - Closed form for this configuration: with N := g57 + g57B, total <= min(s3 + N, 1.494 − 2N), so the max is
        (2 s3 + 1.494)/3 where s3 is the cap on star_3.
      - Reaching 0.944 needs s3 <= 0.669, i.e. a (2,3)-cell value z3 <= 0.965.
  (2) All three blocks: pairs (35, 7B, 37, 5B, 3B, 57) = (.237, .085, .189, .099, .133, .115) and all four triples at
      .044. All four stars are tight and all caps hold. Total 1.034 > 1, so here the cap LP gives nothing beyond the
      trivial W <= 1.
- What must replace the star caps: (2,q)-CELL values z_q. In a (2,q)-cell the labels at 2 and q are fixed, the relative
  supports S ⊂ Q∖q have |S| >= 1, and two parts with disjoint S must share the 2'-class or the q'-class.
- [PROOF] TWO-COLOUR CLASSIFICATION. In a cell with labels fixed at p and q, let G, H be groups such that every cross
  pair shares its p'-class a or its q'-class b. Let TG, TH be their sets of types (a, b). Then one of:
  (i) all types lie in one row (one p'-class);
  (ii) all lie in one column;
  (iii) one side is a single type (a, b), and the other lies in the cross row a ∪ column b;
  (iv) SWAP: TG = {(a1,b1), (a2,b2)}, TH ⊂ {(a1,b2), (a2,b1)}.
  - Proof. Take two types of G. If they share a row, every type of H shares that row (it cannot share both columns).
    With >= 2 types of H in that row, every type of G is in it too, which is (i). If the two G-types share neither a
    row nor a column, every type of H is one of the two "corners", which is (iv) or (iii).
  - Crude V2 bound (scale-free group caps v):
      |G ∪ H| <= max(v_G + γpγq v_H, γpγq v_G + v_H, 2γpγq max(v_G, v_H)).
    Rows and columns recurse with factor γ_p or γ_q < 1, so they never bind.
  - [PROOF] Singleton-only (2,3)-cells in configuration (1): parts {5}, {7}, {B}, with the {B}-part inside the block's
    2'-class. These are <= 0.873 (= γ5 + γ2γ3γ7).
    - With all three groups present, (i)–(iv) force everything into the block's row (<= γ2) or into one column
      (<= γ3), or two groups are single types (<= 0.857).
    - With two groups present, use V2.
  - The LP point (1) survives even the extra cap Σ_(e∋3) g_e <= γ3·0.873: it moves 0.088 of star_3 onto the triples
    35B and 37B (g35 = .270, g37 = .216, g35B = .048, g37B = .040) and stays at 0.960. So MIXED cells (singleton parts
    together with pair parts) are needed.
- [PROOF of a limitation] Crude V2 plus class caps cannot show z < 1 for three singleton groups. NESTED CROSS pattern:
  - H5 spread over the cross of (a, b) at value 0.585;
  - H7 ∪ H11 single-typed at (a, b), with V2 again inside: γ2γ3·V2(0.523, 0.450) = 0.424;
  - row a <= γ2 and column b <= γ3 both hold (H5 ∩ row a <= .37, H5 ∩ col b <= .27).
  Total 1.009 > 1. Hence any proof of z < 1 must use LABEL COMPETITION inside rows and columns. In row a, the two
  2'-labels are shared by the (a,b)-part and H5 ∩ row a, and same-label cross pairs that differ at 3' are one-colour
  forced deeper at 2. This is the (cc) mechanism, now inside a cell.
- ASSESSMENT.
  - The "finite 4-prime check" is not finite at the level of caps. It is a T3-type cell problem with mixed coordinates
    (2', q' and the centres of the remaining primes), whose forcing gets weaker at every level.
  - E_2 stays [OPEN]. Its truth is predicted far below 1: labelled EKR predicts μ(>= 3 of 5) = 0.704.
  - Natural tool: the (cc) type-recursion PROGRAM, extended with label-competition inequalities for rows and columns.
    It needs a script (no shell here).
  - Margins are thin everywhere: pairs-only 0.941 vs 0.944, the cell threshold 0.965. So hand case analysis is
    error-prone; do not trust any further hand-only closure without a check.
  - [UPDATE 2026-12-27, see (hh)] "Not finite at cap level" is true only for the ONE-SLICE reduction (uniform weights,
    W_p <= 1 trivially for p ≠ 2). Coupling all five slices with a non-uniform weighted double count closes E_2 at cap
    level for α ∈ [0.663, 2/3] (certified 0.9788 at α = 2/3, 0.9988 at α = 0.663). It does NOT reach α = 0.66 (LP value
    1.0100).
[PROOF, computer-assisted LP with exact dual certificate] (hh) E_2 CLOSES at the cap level once all five slices are
coupled (2026-12-27; script e2_global_lp.py, weights e2_weights_alpha0.6667.txt, e2_weights_alpha0.6630.txt).
- Setting as in (ff)/(gg): centred family, supports T ⊂ P = {2,3,5,7,11}, |T| >= 3 (16 supports). x_T := |G_T|/(K A^α).
- (1) WEIGHTED DOUBLE COUNT. For any w_(p,T) >= 0 with Σ_(p∈T) w_(p,T) = 1:
      n = Σ_T x_T = Σ_p Σ_(T∋p) w_(p,T) γ_p E_λ g^(p,λ)_T <= Σ_p γ_p · max_λ <w_p, g^(p,λ)>,
  where g^(p,λ) is the slice at p with p-label λ (slice units; x_T = γ_p E_λ g_T as in (ff)).
- (2) STATES. For each of the three perfect matchings {e|ē} of Q_p = P∖p, a slice has either both sides present
  (BLOCK: one depth-2 p-class by one-colour forcing) or one side absent. So g^(p,λ) ∈ P_s for one of 27 states s, with
  the (gg) caps only: total <= 1; star_q <= γ_q; joint Σ_(S⊇R) g_S <= γ(R) (|R| >= 2); BLOCK g_e + g_ē <=
  γ_p max(γ(e), γ(ē)), g_e <= γ_p γ(e), g_ē <= γ_p γ(ē). (All [PROOF] in (cc)/(gg); nothing new is assumed.)
- (3) Hence n <= f(w) := Σ_p γ_p max_s max_(P_s) <w_p, ·> for EVERY admissible w. By LP duality, min_w f(w) equals the
  "global" cap LP: max Σ x_T subject to x|_(T∋p)/γ_p ∈ conv(∪_s P_s) for all five p simultaneously.
- RESULTS [NUMERICS for the minimisation; PROOF for the certified values]:
  | α        | f(uniform w = 1/|T|) | min_w f (global coupled LP) | certified f(w*)            |
  |----------|----------------------|-----------------------------|----------------------------|
  | 2/3      | 1.0020               | 0.9788                      | 0.978836                   |
  | 0.663    | —                    | in [0.9958, 0.9988] (14 it.) | 0.998790 (< 1)             |
  | 0.66     | 1.0276               | 1.0100                      | 1.009976 (> 1: fails)      |
  - Certification: w* rationalised (denominators ~1e9, renormalised per T); every cap rounded UP to a rational; for
    each (p, s) the DUAL LP (min b·y, Aᵀy >= w_p, y >= 0) is solved in floats, y rounded up, and Aᵀy >= w_p checked in
    EXACT rational arithmetic. So f(w*) <= Σ_p γ_p^up max_s b^up·y is rigorous and independent of the simplex code.
    (Also cross-checked by exact rational primal simplex: same 0.978836.)
  - Worst states at α = 2/3: slice 2 all three blocks (bound .3206), slice 3 all blocks (.3408), slices 5, 7, 11 two
    blocks + one side absent (.314, .316, .310). Binding multipliers are almost only "total <= 1" and the block caps;
    the joint caps hardly matter.
  - Shape of w*: quadruples and the full set put weight only ≈ 0.127 on the prime 2 (vs 1/4); triples are near 1/3
    with ±0.07 shifts. Uniform weights (the (ff) count) give 1.002 > 1, so the non-uniform weights are essential.
- CONSEQUENCE [PROOF, given the cap lemmas]: E_2-type families (supports >= 3 of {2,3,5,7,11}) satisfy
  n <= 0.979 K A^α + O(1) at α = 2/3, and n <= 0.9988 K A^α + O(1) at α = 0.663; since every cap γ(·) decreases in
  α, the α = 0.663 certificate is valid on all of [0.663, 2/3]. The exact LP threshold α* lies in (0.66, 0.663)
  (≈ 0.6623 by interpolation; Kelley stalls in the master LP near it, pure-Python simplex). With E_1 (T3) and E_i, i >= 3 (star cover < 1), every Ahlswede–Khachatrian candidate
  family now closes near α = 2/3, with c ≈ 0.004 for E_2.
- WHY (gg) MISSED IT: (gg)/(ff) bounded the slices at 3, 5, 7, 11 by the trivial W_p <= 1 and looked for a better W_2.
  In the global LP no slice is individually below the threshold; the saving comes from CONSISTENCY: the same x_T must
  be realisable in every slice containing T, and the block-heavy slice-2 optimum (1.034 in (gg)) is incompatible with
  the slice-3/5 optima. The weights w* are the dual certificate of that incompatibility.
- LIMITS:
  - Does NOT reach α = 0.66 (Theorem G's exponent): the final exponent of a combined argument would be max(0.66,
    α*) ≈ 0.6623, still < 2/3 (enough for "beats 7/5", with a smaller c).
  - Only E_2 (and its subfamilies, since absent groups are allowed). General intersecting support families, more than
    five primes, non-centred coincidences and N_iso (P1) are untouched.
- NEXT (natural generalisation, [OPEN, mechanical]): the same coupled LP over all 81 maximal intersecting families on
  {2,3,5,7,11} (self-dual monotone functions on 5 variables); slices then have general disjointness graphs, whose
  components are forced into one depth-2 class (component caps instead of matching blocks).
[CAVEAT on (o)'s strategy] EKR-type shifting (moving a group's p-class to the centre) keeps the class family
intersecting. But it can break VALIDITY: a pair previously handled only at p may now agree elsewhere only with EQUAL
labels, hence not be handled. And shifted groups may violate the recursive caps. So the AK reduction is not available
off the shelf; it would need a label-aware compression. [OPEN]
[PROOF, framework] (l) The ONE-LEVEL LP (what any induction of T3's type can prove).
- A cell C is a fixed (class + label) prefix at depth vector e ≠ 0, with E(C) := Π p^(e_p). It is a sub-instance at
  scale A/E^2.
- If X has a fractional cover by cells (Σ_(C ∋ x) y_C >= 1 for all x) with
      Σ_C y_C max(E(C)^(−2α), c0 A^(−α)) <= 1   (c0 = C0/K, accounting for cells at scale < 1),
  then n <= K A^α.
- Stars, joint classes, forced blocks and double counting are all special cases, so T3 is exactly this LP.
- LP dual: for every z >= 0 on X with z(C) <= max(E^(−2α), c0 A^(−α)) for all cells, show Σ z <= 1.
- Kraft is the cover by the cells at depth d(x). It costs Σ_x D(x)^(−2α) <= 1, plus c0 A^(−α) for each member with
  D(x) > √A. The isolated members are exactly those whose Kraft cell has scale < 1.
[PROOF of the computation] (m) Truncated-Kraft attempt and why it stalls.
- Truncate each isolated member's Kraft depth to e(x) <= d(x) with E(x) ∈ (√A/Q0, √A] (all primes < Q0). Its cell
  weight is E^(1−2α) ≈ A^(−0.16), so at every label point a multiplicity up to ≍ A^(0.16) would be affordable.
- At a label point ℓ, the cells containing ℓ have pairwise intersecting class-prefix vectors (two of them can only be
  handled beyond the truncation).
- If e(x) is spread over k primes (net-like members), a star among them at p is bounded only by the class capacity
  A/p^(2e_p) ≍ A^(1 − 1/k). Then the multiplicity is NOT bounded, and one must merge such stars into the coarser
  p-cell. That is the same star/forcing/cover structure as before, at depth e. So no free lunch: the general-k
  problem is a genuine extremal problem about intersecting families with labels.
[CHECK of the node-instance caveat against D50(b)/(c)] The induction in Theorem G runs over NODE instances (a point of
P^3(Z/M), scale A_e = A/M^2), exactly the objects of D50(c)/D52.
- "Class at p → p label cells, each at scale A/p^2" is D50(c)'s |part| <= p G(e+1).
- D49/D50(b) are stated inside nodes (radius √A_e/q).
- Low/High must be defined RELATIVE to the current scale: Low = [Q0, 2A_e^(3/10)), with Q0 = (log A_top)^C fixed.
  The hypothesis "every handler >= Q0" is inherited by nodes.
- Primes p | M acting again at deeper levels are classes of the node with relative capacity A_e/p^2, so they fit the
  same scheme.
- The O(1)-blocks-per-member claim uses g_xz <= N = A^(O(1)).
So Theorem G needs nothing beyond what D50/D51 already assume (2-D LS, nondegenerate well-rounded anchors, N/T
terms).
[PROOF, minor — logged so it is not repeated] Kernel (Erdős–Lovász) step for k fixed tiny primes.
- View the depth-1 classes as k-sets of (prime, class) pairs. They are pairwise intersecting, so every member
  contains one of <= k^k minimal transversals of size <= k (branching bound).
- Size-1 transversal ⇒ X lies in one p-class ⇒ n <= p F(A/p^2). This is lossless for α > 1/2.
- Otherwise X is covered by <= k^k joint classes at >= 2 primes, giving F(A) <= k^k max pq F(A/(pq)^2).
- So F <= C A^(1/2 + k log k/(4 log P_min)). This is useless for genuinely tiny primes (2, 3, 5: exponent > 1). The
  k^k must be replaced by Kraft weights (D57(j)). The K4-design family {000, 011, 101, 110} is the basic non-star,
  non-triangle example to test any Kraft-type kernel lemma on.
Meaning: in the grid model, the ONLY way to reach the volume bound (7/5) is through pairs handled exclusively at primes
< (log A)^150.
- Compare the earlier frontiers: all handlers >= A^(3/10) (D47(f)); one small prime plus handlers >= A^(5/18+δ) (D51 T').
- The whole medium range, which was "the entire problem" in D48(c), is now covered.
[PROOF, abstract; grid version not written] (4) Extensions.
- T1/T2-type concentration should allow one or two tiny primes in Theorem G. In the grid, the High branch needs cells
  (blocks × p-classes) as in D52(a), because p-handled cross pairs are bad for the sieve.
- What is left is ≥ 3 primes below (log A)^150 acting jointly, i.e. the abstract tiny-prime problem of D57(i)–(k).
  But the target is now only α < 2/3: a step through a tiny class may lose up to p^(1/3−2c) (e.g. 1.26 at p = 2,
  1.7 at p = 5). That is much more room than S' allowed.
[CORRECTION — (5) below is WRONG as a reduction; kept only for the record.]
- The box step is fine at the top level. But recursing into a virtual-prime cell (shared prefix to depth j_p at p)
  gives an instance in whose RELATIVE frame p acts again from depth 1, i.e. as a small prime. Capacities are
  relative (A/Π p^(2·shared depth)).
- So the class of instances "every pair handled at an absolute modulus >= R" is NOT closed under the recursion.
- Genuine primes >= R stay large at every depth, so Theorem G as stated (handler PRIMES >= (log A)^150) is unaffected.
- The W-trick (pigeonhole the shallow data of boundedly many small primes) fails for the same reason: it only shifts
  the frame.
- Residual: pairs handled only at primes < (log A)^150 (any depth). For one or two such primes, the abstract T1/T2
  concentration should transfer via D52 cells (blocks × p-classes, cross-free lemma D50(b)). [INSTINCT, not written]
[WITHDRAWN] (5) Reduction of "tiny primes" to SMALL-MODULUS handling (virtual primes).
- For a tiny p, take j_p minimal with p^(j_p) >= Q1 := (log A)^150. Use the c-prefix partition at depth j_p as a
  "virtual prime" of size P_p = p^(j_p) ∈ [Q1, p Q1).
  - Coverage: every pair handled at p at depth >= j_p shares this prefix.
  - Label recursion: the label prefix of length j_p gives P_p cells, each an instance at A/P_p^2. Exactly like a genuine
    prime of size P_p.
  - Joint capacities multiply as for genuine primes. Deeper handling at p is inside the cells.
- So Theorem G runs verbatim with virtual primes in Low/High. The only pairs not covered are those handled ONLY at
  moduli p^j < Q1 = polylog(A) (shallow levels of primes < Q1).
- Sanity check: such pairs alone can build anything up to √A (products of shallow tries over the π(Q1) small primes
  already exceed √A). So the residual is not trivially small. But it is now a "bounded modulus per prime, many primes"
  problem.
[PROOF of the computation] (6) Where the box lemma stops for small moduli.
- With a CONSTANT coverage threshold θ, the deep term at position scale P costs A^(O(log log log A/log P)). That is
  fine down to P ≈ (log log A)^K.
- But the threshold branch loses ≍ t m/θ ≍ log A·log log A/log P per recursion step, which is <= P^(1/3−2c) only
  for P >= (log A)^(3+).
- So positions in [2, (log A)^3] must be handled by concentration (T1/T2, lossless) or Kraft (D57(j)). Random
  restriction to a (class, label) cell mod m kills all handling at p | m up to v_p(m), but costs m^(5/3)·A^0 in the
  bound. That is affordable only for m = A^(o(1)), i.e. for a handful of prime powers, not all of them.
[INSTINCT] Next: a Kraft-type potential on the forest of p-tries.
- Candidate: Σ_y Π_p p^(−k_p(y)) <= A^(o(1)) √A/|X|-type inequality, with k_p(y) = y's label depth at p.
- Or a direct recursion: the root's c_1-vector set must be pairwise intersecting (D52(a) in abstract form), and
  max-capacity applies to each intersecting "star".
[PROOF-sketch, under D21's spread hypotheses] (D25) Two-sided cubes: the 7/5 structure is a union of near-perfect
matchings, i.e. locally tree-like.
- Setup: cut B AND C into ρ-cubes, ρ = n^(-1/5). A pair (Q, Q') (Q ⊂ B-side, Q' ⊂ C-side) interacts if
  dist(Q, Q') ∈ 1 ± 2ρ. There are about ρ^(-6)·ρ = n such pairs, each with n ρ^3 = n^(2/5) points per side.
- Inside an interacting pair: each c ∈ Q' has |N(c) ∩ Q| = O(1), since N(c) is a ρ-net of S(c) (D22) and
  S(c) ∩ Q is a cap of area ρ^2. Symmetrically for b.
- So a 7/5 configuration restricted to (Q, Q') is a near-perfect MATCHING between n^(2/5)-sets, for a positive
  fraction of interacting pairs. Globally it is a "union of n matchings", with no dense pieces.
- Locally, the matched differences w = c - b satisfy one quadratic equation (w ∈ S^2). Any matching with
  differences on that cap is allowed, so no local constraint exists (again).
- Consequence: the Pach–Raz–Solymosi rigidity strategy (find many small DENSE unit-distance subgraphs, take rigid
  parts, then use Milnor + pigeonhole) has nothing to grab at the critical scale. Dense pieces appear only at
  coarser scales ρh (edge density h^2), and PRS-type arguments there would give at best log-power savings.
[INSTINCT, precise analogy] (D24) How hard is the node? The exact 3-D analogue of improving Spencer–Szemerédi–Trotter.
- Plane:
  - straightenable family (lines, or circles through a point) gives n^(4/3), sharp;
  - unit circles ("2 points ⇒ 2 curves") are <= n^(4/3), the same bound. No improvement in 40+ years; PRS
    (2025) reduce one to a rigidity conjecture; the truth is >= n^(1+δ) (2026).
- Space, K22-free:
  - straightenable family (planes; Möbius-linear spheres; paraboloid caps) gives n^(7/5), sharp (Z5, Theorem A);
  - unit spheres ("3 points ⇒ 2 surfaces") are <= n^(7/5), the same bound. No improvement known; the truth is
    >= n^(4/3).
- In both, the best upper bound for the non-straightenable family EQUALS the sharp bound for the straightenable
  family. Beating it requires using exact non-straightenability globally.
- D18/D21/D22/D25 show precisely why: at the critical scale the non-straightenable family is locally
  indistinguishable from the straightenable one, and the extremal structure is locally tree-like.
- So any improvement of 7/5 for the node is the 3-D analogue of the first improvement of SST for planar unit
  distances. Reaching 4/3 is far beyond that. [Not a formal implication. It is the same structural obstruction:
  every known tool (cuttings, crossing lemma, polynomial partitioning, correlation counts) sees only the
  straightenable information.]

--- 2026-12-24: POSTED Z4 as note 7361, and Z5+Z6 as note 7363 (proof_idea, balanced node). No Lean submission. ---

--- 2026-12-23: the user said "formalize and submit".
- Posted 7351 (K3, K1', C5, R1, H1), 7352 (CY3) and 7353 (7/5 barrier) on this node, and 7354 (link
  lemma W1/W2) on link_and_hexagon_core.
- Lean: jhw_link_no_K22 passed (draft vj_9c7a8b95282280b163a5910c07e2d332). It is saved in the
  hexagon-core checkpoint, epoch 1, released. ---

## Assessment
- The node is exactly the K22-free case of the 3-D conjecture. Proved here: the bounded-degree
  surface case (K1', cutting proof; K1's crossing proof works only for the full unit graph).
- Sharpness: K3 shows Θ(n^(4/3)) is attained by K22-free configurations. The node is tight up to
  loglog.
- Hard regime: R1 reduces to R-degrees in [n^(1/3), n^(4/9)], where the core is "2-step graph
  <~ n^(5/3) L^2" (R2).
- Easy general bound: n^(7/5) (C5, via cuttings). It is a fixed point of partitioning (C1), so 4/3 needs a
  power-saving cell bound, which would be a new incidence theorem. Research-level; not closable by
  me in a lease.
- Partition induction cannot reach 4/3 (3a + b > 3 is needed). The 7/5 comes from KST in cells.
- [INSTINCT] A proof needs a genuinely 3-D incidence theorem for unit spheres with no 2-rich
  circles. No such theorem is known.

--- 2026-12-27: POSTED with user approval as note 8232 (proof_idea) on p1085_private_marked_rectangle_collision: Theorem G, T3+forcing, graph-support EKR, D59(hh) E_2 closure, open items. Parent node p1085_balanced_above_five_sixth_from_reiman no longer open (decomposition unconfirmed via tools). ---
