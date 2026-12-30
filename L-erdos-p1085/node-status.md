# L-erdos-p1085: node status (triage 2026-12-22, JasperHuwww second window)

Task = Erdős #1085, 3-D unit distances. Sources read: list_work open_nodes (7), inspect_task
failures (16), task_notes (19).

Labels: [PROOF] = complete argument written out below. [LIT] = cited result, not re-checked here.
[INSTINCT] = unproved impression; never send these to the planner as they stand.

Already verified upstream (per node status/notes): K33-freeness of the R^3 unit graph + cubic KST
cut bound (MINELLO6); unbalanced regime via C4-free KST (xiexiahai).

## Open nodes (v1)

| node | tier | verdict |
|---|---|---|
| micro_7332..._1, micro_d4b4..._1 | normal | identical statements [checked: same text]; equivalent to the global bound G [PROOF 1] |
| micro_3a24..._2 | normal | true only if its hypotheses are inconsistent [PROOF 2] |
| p1085_balanced_above_five_sixth_from_reiman | hard, min S | open-looking [INSTINCT]: KST/Reiman give n^(3/2); I did not check what FPSSZ gives for K22-free |
| p1085_pm63_recurring_circles, p1085_pm63_shared_sphere_witness_flags, p1085_link_and_hexagon_core | hard, S | steps of one contradiction route; not audited |

## Definitions

deg_W(x) = #{y in W : dist x y = 1}; x itself is never counted since dist x x = 0.
u(W) = number of unordered unit pairs in W, so sum_{x in W} deg_W(x) = 2 u(W).
Lean conventions: Real.log 0 = 0, so loglog 1 = 0; for n >= 1 the cast gives
(n:R)^(4/3) / n = n^(1/3).

S (node statement): there exist C > 0 and M0 such that every finite W in R^3 with |W| >= M0
has an x in W with deg_W(x) <= C * |n^(4/3) * loglog n| / n = C n^(1/3) |loglog n|, where n = |W|.

G (global bound): there exist c and N0 such that every P in R^3 with |P| = n >= N0 has
u(P) <= c n^(4/3) loglog n.

## PROOF 1: S <=> G

Lemma A. If n >= 16 and 1 <= k <= n, then |loglog k| <= loglog n.
- k = 1: loglog 1 = 0.
- 2 <= k <= 15: log k lies in [log 2, log 15], which is about [0.693, 2.708], so loglog k lies in
  about [-0.367, 0.996] and |loglog k| <= 1.
- k >= 16: 0 < loglog k <= loglog n, since loglog is increasing on (1, inf).
- In every case the bound is <= loglog n, because loglog 16 is about 1.0197 >= 1.

S => G. Fix C, M0 from S. M0 >= 1, since W = empty would otherwise need a point in an empty set.
Let P have n >= max(16, M0^2) points.
- Set W_n = P. While k >= M0, take x_k in W_k from S with deg_{W_k}(x_k) <= C k^(1/3)|loglog k|,
  and set W_{k-1} = W_k \ {x_k}. This stops at |W| = M0 - 1.
- Deleting x_k removes exactly deg_{W_k}(x_k) unit pairs. Hence
  u(P) = u(W_{M0-1}) + sum_{k=M0}^{n} deg_{W_k}(x_k)
       <= M0^2 + sum_{k<=n} C k^(1/3) |loglog k|
       <= M0^2 + C n * n^(1/3) loglog n          (Lemma A, k^(1/3) <= n^(1/3)).
- Also M0^2 <= n <= n^(4/3) loglog n, because loglog n >= 1.
- So u(P) <= (C+1) n^(4/3) loglog n, which is G with c = C+1 and N0 = max(16, M0^2).

G => S. Fix c, N0 from G. Take M0 = max(N0, 16) and C = 2|c| + 1 > 0.
- If |W| = n >= M0, then sum_x deg_W(x) = 2u(W) <= 2c n^(4/3) loglog n.
- So the minimum degree is at most the average, 2c n^(1/3) loglog n <= C n^(1/3) |loglog n|.

Context [LIT]: G is not known. Zahl (IMRN 2019, arXiv:1706.05118) proves
u = O(n^(295/197+eps)), and 295/197 is about 1.497 > 4/3. Erdős's lattice gives
u = Omega(n^(4/3) loglog n), so G would be sharp, and no known construction refutes S.
Conclusion: micro_7332 / micro_d4b4 are exactly as hard as proving G; they are not "normal" leaves.

## PROOF 2: micro_3a24_2 forces inconsistent hypotheses

Hypotheses used (all appear verbatim in the node):
- (shape) every q in F is {(a,x),(a,y),(b,x),(b,y)} with a,b in B, x,y not in B, a != b, x != y.
- (in-U) every vertex of every q in F is in U.
- K ⊆ H ⊆ G ⊆ F, |G| <= 2|H|, |H| <= 2|K|.
- (Gdeg) for v in U touched by G: t/2 <= #{q in G : v in q}.
- (Klayer) for q in K and z in q: t^2/128 <= |Good q z|.

Goal: sum_{q in K} sum_{z in q} |Good q z| < |U_G| t^3 / 1024, where U_G = {v in U : some q in G touches v}.

Steps:
1. |q| = 4 for q in F. The pairs (a,x),(a,y) differ because x != y; (a,.) and (b,.) differ because
   a != b. Each q touches at most 4 vertices {a,b,x,y}.
2. Count pairs (v,q) with v in U_G, q in G, q touching v:
   |U_G| * t/2 <= (number of pairs) <= 4|G|. So |G| >= |U_G| t / 8.
3. |K| >= |H|/2 >= |G|/4 >= |U_G| t / 32.
4. sum Good >= sum_{q in K} 4 * t^2/128 = |K| t^2/32 >= (|U_G| t/32)(t^2/32) = |U_G| t^3/1024.
   This uses t^2 >= 0 and step 3.
5. So sum Good >= RHS whenever the hypotheses hold, and the strict goal "<" is false.
   The node is therefore provable iff, for eventual c and n, no configuration satisfies all its
   hypotheses. The G-layer and H-layer lower bounds were not needed.
   This agrees with harry-hq note 6768. It does NOT show the node is false: the hypotheses might
   really be inconsistent. That inconsistency is the real content, and nobody has proved it.

## Attempt on micro_3a24_2 (2026-12-22, no claim taken)

What the objects mean (B-side = first coordinate, other side = second coordinate):
- z is a unit edge (z1 in B, z2 not in B) of a quad q.
- W G q z p says p1 ~ z2 and z1 ~ p2 through G-edges of quads other than q. So p1 - z2 - z1 - p2
  is a unit 3-path, with z as its middle edge.
- E z p is the set of other middle edges w (p1 ~ w2 ~ w1 ~ p2) inside U, avoiding z's and p's
  coordinates.
- Fan(E z p) means more than h vertex-disjoint such 3-paths, where h = sqrt(t^3/(256n)), of order
  c^(3/2) (loglog n)^(3/2).
- D > t^3/(128n) says the pair p is "rich" in 3-paths.

[PROOF] PROOF 2 above: the node is equivalent to "the hypotheses are inconsistent".

[PROOF] Small modifications don't matter: nu(E z p) >= nu(E_p) - 4, where E_p is the set of all
middle edges for p and nu is the maximum matching size. Removing the 4 vertices z1, z2, p1, p2
lowers a matching by at most 4. So Good is essentially "p1 - z - p2 is a G-path and the pair
(p1,p2) has fan-matching number > h (+ rich)".

[PROOF] Kőnig's theorem: if nu(E_p) <= h, then all middle edges for p are covered by <= h vertices
(a "vertex fan"). The verified sibling p1085_pm63_cover_bicharge takes exactly this cover (size
<= h+1) as input. So the route splits into two cases:
- non-fan pairs: handled by the verified cover/charging lemmas;
- fan pairs (nu > h): micro_3a24_2 must show they carry fewer than |U_G| t^3/1024 of the K-paths.

[INSTINCT] Richness is nearly free. Pairs with <= T = t^3/(128n) paths hold at most n^2 T =
n t^3/128 paths in total, a small fraction if degrees are about t. So the whole content is "fan
pairs are rare". In the Erdős lattice (the extremal example), typical pairs have about L^3
disjoint 3-paths, far more than h (L = loglog n). So a proof must use that c is large, i.e. that
degrees exceed the lattice's by a big factor. That is the quantitative strength of the 3-D
conjecture itself. I found no geometric mechanism for it. The pointwise route is closed: note
3943 gives a C4-free unit graph with k disjoint 3-paths between two points for every k.

[FACT] micro_3a24_2 has depends_on = [] and has no K33 or cubic premise (also noted by harry-hq
in 6768). The open pm63 siblings (shared_sphere_witness_flags, recurring_circles) are where fan
geometry seems to live, and _2 cannot cite them. Any proof must re-derive that geometry inline.

Status: no proof. Not claimed. Posted note 7255 (audit + routing request), user-approved.

## Deeper dive on the "fan case is generic" instinct (2026-12-22)

Notation: T = t^3/(64n), h = sqrt(T/4) = sqrt(T)/2. Every v in U_G has at least t/2 G-quads,
hence at least t G-edges (2 per quad; disjoint quads give distinct edges).

[PROOF] (A) Richness is automatic for most paths; no geometry is used.
- Fix p1 in B ∩ U_G. There are at least t choices of z2 (G-edges at p1). For each, at least t-2
  choices of a G-edge z = (z1,z2) in a quad other than the one holding (p1,z2). For each, at least
  t-2 choices of p2 with (z1,p2) in a quad other than q.
- So at least t(t-2)^2 pairs (z,p) satisfy W G q z p, and p2 ranges over U, so at most n
  endpoints.
- |L G p| >= N(p)/4, where N(p) counts (q,z) with W, because each quad has 4 pairs. So
  endpoints with |L G p| <= T absorb at most n*4T = t^3/16 paths.
- Hence at least t(t-2)^2 - t^3/16 of p1's paths go to rich endpoints. This matches the fact that
  the verified p1085_pack_walk_peel_pm63 is stated for an abstract type V.

[PROOF] (B) Fan fails only at rich circles. Assume |D G z p| > T/2 and not Fan(E z p).
- Every q' in D has a w in q' with W G q' w p and w avoiding z's coordinates. Then w is in E z p:
  w1 != p1 because (p1,w2) lies in r != q' and the quads are disjoint; similarly w2 != p2; the
  unit distances come from the quad pairs. Distinct quads give distinct w, so |E z p| > T/2.
- Take a maximal matching S of E z p; |S| <= h. Its at most 2h endpoints cover every edge.
  So some vertex covers more than T/(4h) = h edges.
- If that vertex is w2: the w1's are distinct common neighbours of w2 and p2, so
  codeg(w2,p2) > h, with w2 ~ p1.
- If it is w1: codeg(p1,w1) > h, with w1 ~ p2.
- (A maximal matching is used instead of König's theorem, which may be missing from Mathlib.)

[PROOF] (C) _2 contains its own low-codegree case. Suppose every pair of distinct points has
codeg_U <= h, and all of _2's hypotheses hold except the K-layer. Then by (B) every p in the
H-layer set is Good, so K := H satisfies the K-layer (t^2/64 >= t^2/128, and |H| <= 2|H|).
So _2 implies: no configuration with all codegrees <= h satisfies the remaining hypotheses.
Note h is about c^1.5 (loglog n)^1.5 / 16, whereas the codegree hypothesis only gives about
n^(2/3)/(cL).

[LIT] Fox–Pach–Sheffer–Suk–Zahl (JEMS 2017): K_{k,k}-free semialgebraic graphs in R^3 have
O(n^(3(k-1)/(3k-1)+eps) n^(2k/(3k-1))) edges. For k=2 (codegree <= 1) that is n^(7/5+eps).
So standard tools stop at n^(7/5) even for codegree 1, while the target scale is n^(4/3).

[INSTINCT] The Erdős lattice has codegrees n^(o(1)), typically O(1), so it lives in exactly
this low-codegree regime. The low-codegree case of _2 resembles the open sibling
p1085_balanced_above_five_sixth_from_reiman (C4-free = codegree <= 1). Reductions between them
have not been checked.

## Attack on the low-codegree case (2026-12-22)

Setting: U in R^3 with |U| <= n, every v in U in more than t disjoint quads, and codeg_U(x,y) <= s
for all x != y. Here s = h = sqrt(t^3/(256n)) and t = c n^(1/3) L. Goal: a contradiction for
large c.

[PROOF] (D) Degree. Each quad at v contributes 2 unit-neighbours of v, and disjoint quads
contribute distinct ones, so deg_U(v) > 2t.

[PROOF] (E) Elementary size bound (KST cherry count).
- sum_v C(deg v, 2) = sum over pairs {x,y} of codeg(x,y) <= s C(|U|,2).
- With deg > 2t this gives |U| >= 2t(2t-1)/s, about 4t^2/h = 64 sqrt(t n) =
  64 c^(1/2) L^(1/2) n^(2/3).
- So low-codegree configurations must have |U| >~ n^(2/3).

[SKETCH+LIT] (F) Polynomial partitioning (degree D, R^3).
- Each cell has |U|/D^3 points and each unit sphere meets O(D^2) cells.
- In a cell use KST in the form "two points lie on at most s common spheres":
  I_cell <~ sqrt(s) m' sqrt(n') + n'.
- Summing gives sqrt(s)|U|^(3/2) D^(-1/2) + |U| D^2. With D^(5/2) = sqrt(s)|U|^(1/2), the total
  is E(U) <~ s^(2/5) |U|^(7/5), the same exponent as FPSSZ k=2.
- Incidences on the zero set Z(f) are NOT checked here; that is the usual technical part.
- Combined with E(U) >= |U| t, this gives |U| >~ (t/s^(2/5))^(5/2) = t^(5/2)/s, of order t sqrt(n),
  i.e. c n^(5/6) L.

The wall: for c n^(5/6) L <~ |U| <= n, a contradiction needs E(U) = o(|U| t), i.e. an n^(4/3)-type
bound for low-codegree unit graphs. At |U| about n this is exactly the R^3 unit-distance
conjecture restricted to configurations with no h-rich bisector circles.

[INSTINCT] That restricted problem is still sharp. Lattice circles carry n^(o(1)) points, rich
ones are rare, and pruning them should keep most edges. So the low-codegree case is the
conjecture on lattice-like sets, its hardest regime.
- The quads hypothesis gives nothing extra: lattice vertices also lie in about deg/2 disjoint
  quads.
- Local analysis on one sphere S(x) gives nothing beyond (E): it is points vs circles on a
  2-sphere, where Szemerédi–Trotter-type bounds lose to the "+ #circles" term.
- I see no route; no claim made.

## Checking the "low-codegree case is still sharp" instinct (2026-12-22)

Setup: Erdős lattice. Points {0..m-1}^3 scaled by 1/sqrt(k), n = m^3, sqrt(k) <= m/4.
Directions S_k = {u in Z^3 : |u|^2 = k}, N = |S_k|. For v != 0,
rho(v) = #{u in S_k : u - v in S_k} = number of lattice points on the plane section
u.v = |v|^2/2 of the sphere. The codegree of x and y is at most rho(y-x).

[LIT] (G1) For suitable k (e.g. squarefree k = 1, 2, 3, 5, 6 mod 8), N = k^(1/2+o(1)).
[LIT] (G2) M := max_{v != 0} rho(v) <= 6 d(m') for some m' <= 4k (points of a plane section are
representations by a binary quadratic form), so M <= exp(O(log k / loglog k)) = n^(o(1)).

[PROOF modulo G1, G2] (H) Low-codegree configurations reach exponent 4/3.
1. Keep each ±pair of directions independently with probability p.
2. For each v, the codegree is at most |C_v ∩ S''|. The expected number of pairs (v, A) with
   A ⊆ C_v, |A| = s+1, A ⊆ S'' is at most
   sum_v C(rho(v), s+1) p^(s+1) <= M^s N^2 p^(s+1)/(s+1)!,
   using sum_v rho(v)^(s+1) <= M^s sum_v rho(v) <= M^s N^2.
3. Delete one ±pair per such (v, A). Afterwards every codegree is <= s.
4. Choose p = ((s+1)!/(4 M^s N))^(1/s), about s/(e M N^(1/s)). Then the expected number of
   surviving directions is >= pN/2, of order s N^(1-1/s)/M.
5. The points in the central subcube [m/4, 3m/4)^3 keep their full degree. So the edge count is
   >= (n/16) |S'''|, of order n^(4/3 - 1/(3s) - o(1)).
6. For s >= loglog n (the node's h is about c^1.5 L^1.5/16 >= L), this is n^(4/3 - o(1)).
Consequence: the low-codegree class has edge exponent exactly between 4/3 (this construction)
and 7/5 (partition sketch F). The 4/3 barrier really does sit in this case.

[RETRACTED] The constant-level part of the old instinct ("pruning rich circles keeps most edges",
i.e. n^(4/3) L with only constant loss). Not shown, and probably false as stated: every direction
u lies on about N = n^(1/3) circles C_{u-u'}. Unless rich sections have probability << n^(-1/3)
(which I can't justify; representation counts are rich with only polylog-small probability), almost
every direction lies on SOME rich circle. Then enforcing codeg <= h everywhere may cost more than a
constant. The construction above loses n^(O(1/loglog n)). [heuristic]

## Lean status: PROOF 1 (2026-12-23)

[LEAN] Both directions of S <=> G compile, stated for any symmetric irreflexive relation. G is
phrased as: sum of degrees <= c n^(4/3) loglog n (ordered pairs).
- jhw_G_imp_S: C = |c|+1, M0 = max N0 1.
- jhw_S_imp_G: c = 2C+1, N0 = max(M1^2, 27), M1 = max M0 3. Induction removes a low-degree point
  and uses jhw_e_erase (deleting x removes 2 deg(x) from the degree sum).
- Draft vj_83f8656e54d56a755dbc72fef5ea646d passed on the first try. Saved in the checkpoint of
  micro_7332_1 (lease epoch 6, released).
- DONE: jhw_node_iff_G, the node's exact statement (letI Classical.propDecidable, dist = 1 on
  EuclideanSpace R (Fin 3)) iff G. Draft vj_7aaa133ad71489ba8ec0a27abbeb9f27 passed. Saved in
  the checkpoint of micro_7332_1 (epoch 7, released). Instance mismatches closed by `convert`.

Posted as note 7261 (proof_idea, node micro_7332_1), user-approved 2026-12-23.

## PROOF 3: G implies every other open node (paper only, 2026-12-23)

Fix c0, N0 from G (degree-sum form: sum_x deg_W(x) <= c0 m^(4/3) loglog m for |W| = m >= N0).
WLOG c0 >= 1. N1 := max(N0, 16). For m >= 16, m^(1/3) loglog m is increasing, and t = c n^(1/3) loglog n.

Key fact (K): for c > 2 c0 and n large, there is no nonempty W in R^3 with |W| <= n and
deg_W(x) >= t/2 for all x in W.
- If |W| >= N1: t|W|/2 <= sum deg <= c0 |W| |W|^(1/3) loglog|W| <= c0 |W| n^(1/3) loglog n,
  so c/2 <= c0, contradicting c > 2 c0.
- If |W| < N1: deg < N1 <= t/2 once n is large (t grows with n).

Degree in quad nodes: if quads in F are pairwise disjoint and each touches only U-vertices, a vertex v
touched by k quads has deg_U(v) >= k. Each quad touching v contains a pair with v in it (always (v,w) if
v in B, always (w,v) if not); disjoint quads give distinct pairs, hence distinct unit neighbours w in U.
So "t < #quads at v for all v in U" gives min degree > t in U.

Per node (c large, n large, all eventually-quantifiers satisfied):
- p1085_pm63_recurring_circles and micro_3a24_2: U nonempty with min degree > t; contradicts (K).
  Hypotheses inconsistent, node holds. (recurring_circles also asks 4 <= t: true for n large.)
- p1085_pm63_shared_sphere_witness_flags: (K) forces W empty; then the sum is over the empty set,
  0 <= 0.
- p1085_link_and_hexagon_core: (K) forces W empty; then the hypothesis
  |W| t^5 < 2^30 n * (sum over W) reads 0 < 0. Vacuous.
- p1085_balanced_above_five_sixth_from_reiman: R is a set of unit pairs between disjoint B and P\B, so
  |R| <= u(P) <= c0 n^(4/3) loglog n directly.

Converse [INSTINCT, not proved]: none of these four is known to imply G by itself. The balanced node is
the only candidate that might be strictly easier: it is the K22-free case. EHP (sphere radius 1/sqrt 2,
antipodes removed: orthogonality graph, which is K22-free) gives Theta(n^(4/3)) [LIT], so the exponent
4/3 would be sharp. Best upper bound I have for K22-free is the n^(7/5) sketch (F), zero set unchecked.

## Balanced node attempt (2026-12-23)

Node p1085_balanced_above_five_sixth_from_reiman: no failures, no notes on record.

[PROOF] Why "above 5/6" is the split. Reiman (H1) in the orientation |R|^2 <= |C|(|R| + |B|^2) gives
|R| <= |C|^(1/2)|B| + |C| <= n^(1/2) |B| + n. This is at most about n^(4/3) iff |B| <= n^(5/6) (up to
loglog). So small B is the Reiman-easy case and this node is exactly the remaining hard case.

[PROOF] The balance hypothesis is no restriction (padding). Let K be the claim: there is c with
|R| <= c m^(4/3) loglog m for every K22-free set R of unit pairs between disjoint B0, C0 in R^3 with
|B0| + |C0| = m (m large).
- K implies the node: the node's R is such a set with m = n.
- Node implies K: add m - |B0| dummy points to the B side and m - |C0| to the C side, placed far from
  everything and from each other (e.g. spaced 10 apart on a far ray). This adds no unit pairs and keeps R
  unchanged, unit, and K22-free. Now n = 2m and |B| = |P \ B| = n/2, and (n/2)^6 > n^5 (loglog n)^6 for
  n large. The node gives |R| <= c (2m)^(4/3) loglog(2m).
- The node's hypotheses H1 (Reiman, a true combinatorial fact) and H2 (K33-free plus cubic cut,
  verified upstream per note 2160; exact match of forms not re-checked) are true, so node iff K.
So the node is the K22-free version of Erdős's 3-D unit distance conjecture.

[LIT] State of K:
- Lower bound Omega(n^(4/3)): EHP orthogonality graph on the sphere of radius 1/sqrt 2 (one point per
  antipodal pair) is K22-free (x, y both orthogonal to span(a, b) forces x = +-y). A random bipartition
  keeps half the edges.
- Upper bound: FPSSZ (semi-algebraic Zarankiewicz, points vs bounded-degree varieties in R^3,
  K22-free): m^(3/5+eps) n^(4/5) + m + n, so n^(7/5+eps). The general unit-distance bound
  n^(295/197+eps) (Zahl) also applies.
- Web search (3 queries, 2026-12-23) found no n^(4/3) bound under K22-freeness in R^3.

[PROOF, sketch level] Why plain partitioning stalls at 7/5: the cell bound from KST(K22) is
m_i n_i^(1/2) + n_i. Summing over D^3 cells and optimising gives m^(4/5) n^(3/5). An inductive bound of
the form m^a n^b with a + b = 4/3 needs 3a + b > 3 to close the partition induction. The natural target
a = b = 2/3 has 3a + b = 8/3 < 3, so it cannot close.

[INSTINCT] Layered constant-inner-product configurations (B on spheres of radii r_i about 0, C on radii
r'_j) give k^2 Szemerédi–Trotter-type problems. This is the mechanism behind the lattice's loglog
factor. A K22-free version would need pruning C4s inside each layer pair; I don't know whether that is
possible. Not pursued.

## Overnight log 2026-12-23: p1085_pm63_shared_sphere_witness_flags (SSW)

MORNING SUMMARY
- NEW (best result of the night): SSW is the "few rich planes" half of the planner's case split.
  With the H_S alternative of link_and_hexagon_core added as a hypothesis, SSW is proved in Lean
  (jhw_ssw_fixed, draft vj_7f3fc1cd9596af78a28e7cda9ea52881, saved in the SSW checkpoint, epoch 2).
  Unconditional SSW contains the whole NOT H_S (lattice-like) regime. See the section "KEY STRUCTURAL
  FINDING" and DRAFT planner note #2 (not posted).
- Also new: T1 (low-degree-surface case), T2 (few radii plus regular degrees, via Pach–Sharir), and a
  planar-grid LOCAL OBSTRUCTION showing that no single-sphere incidence argument can prove SSW. The
  circle-ST hypothesis of T-cond is false with an absolute constant, so T-cond is withdrawn.
- Done in Lean: G implies SSW (jhw_ssw_of_G, vj_b9cac35fb35e754d9d1e0fc449926017), saved in the SSW
  checkpoint.
- Done on paper: reductions R1 (SSW), R_RC (recurring_circles) and L_J (link core). Each reduces to a
  sharp incidence bound at the n^(4/3) polylog scale: rich 2-paths, and a C6 count for tiny clusters.
  Also proved the pencil lemma and the best unconditional SSW bound, which falls short by a factor of
  about n^(1/3).
- No proof and no refutation of any pm63 node. Every one needs geometry beyond known incidence
  theorems. Refutation is impossible because the hypotheses need a dense set that would beat the
  lattice by an arbitrary constant.
- Draft planner note (NOT posted; needs approval):
  "pm63 route audit: SSW, recurring_circles and link_and_hexagon_core each reduce, by short counting
  arguments, to a sharp incidence statement: SSW and recurring_circles to rich-2-path / K23 bounds
  (only an n^(-1/3) polylog fraction of 2-paths may end at 3-rich pairs), link_core to a C6 upper bound
  giving J(A,B) <= c^2 (loglog n)^2 |Y|^(4/3)/(2^28.67 M). None of the antecedents supplies these upper
  bounds. G implies SSW is compiler-checked (vj_b9cac35fb35e754d9d1e0fc449926017), so the nodes are
  consistent with p1085, but they are research-level, not glue."

Claimed at lease epoch 1. No failures and no notes on record for this node.

[LEAN] G implies SSW: jhw_ssw_of_G compiles (draft vj_b9cac35fb35e754d9d1e0fc449926017, first try).
G is stated exactly like the right side of jhw_node_iff_G, so micro_7332 implies SSW by composition.
- Generic core jhw_no_dense: under G, a nonempty W with |W| <= n and min degree >= s has
  s <= max(max(N0, 3), |c0| n^(1/3) loglog n).
- Node part: c >= 2|c0| + 2 max(N0, 3) + 1 and n >= 27 force W to be empty; then the sum is over the
  empty set.
- Proof tricks: dsimp only zeta-reduces the node's lets; Filter.eventually_atTop.mpr handles the
  eventually-quantifiers; `convert` closes the decidability-instance mismatches.
- Saved in the SSW checkpoint (epoch 1, released).

### SSW maths (paper)

Notation: N(v) = unit neighbours. m(y,v) = |L(y) ∩ N(v)|. k = t^3/(256 n). mu = 2 + 128t/k.
light(y,v) means 3 <= m(y,v) <= mu. good(y,x,b) means b != x and
w(y,x,b) := #{v in U : v~x, v~b, light(y,v)} > k/4. Eventually t = c n^(1/3) loglog n, so k is
polylog, k <= t, and t^2 <= 256 n.

[PROOF] Reduction R1.
- Sum F = sum over y in W of G(y), where G(y) = #{(x,b) in L(y)^2 : good(y,x,b)}. A pair z = (x,y)
  contributes only when x is in L(y), and L(y) is a subset of W.
- (k/4) G(y) <= sum over good (x,b) of w(y,x,b) <= sum over v light for y of m(m-1).
- m(m-1) <= (mu - 1) m <= (129 t/k) m.
- So Sum F <= (516 t/k^2) |Gamma3|, where Gamma3 = {(y,a,v) : y in W, a in L(y), v in U, a~v,
  m(y,v) >= 3} counts 3-rich 2-paths.
- Hence SSW follows from R_SSW: |Gamma3| <= 2^-29 k^2 t |W|.

[PROOF] Pencil lemma (K33 only). Fix y and x != b in L(y). Take two distinct light v, v', both != y and
both adjacent to x and b. If some a in L(y) \ {x,b} were adjacent to both, then S = {x,b,a} and
T = {y,v,v'} would be all-unit with |T| = 3, contradicting K33. So the sets (L(y) ∩ N(v)) \ {x,b}
are pairwise disjoint, and w(y,x,b) <= |L(y)| - 1 (the -1 allows for v = y).

[PROOF] Best unconditional bound from K33 plus counting. A triple of points has at most one common
neighbour v != y besides y, so sum over v of m(m-1)(m-2) <= |L(y)|^3. This gives
Sum F <= (4/k) * 4096 t^3 |W| = 2^24 n |W|. The target is t^2 |W| / 2^19, so the gap is a factor
2^43 n / t^2, about n^(1/3)/polylog. The codegree hypothesis (codeg <= n/(t-1)) and light's upper
bound do not close it either: both lose powers of n.

[INSTINCT, lattice heuristic, not checked numerically] Scaled Z^3 (norm K, about n^(2/3)). The
common neighbours of y and v = y+u+w on S(y) form the plane section <a, u+w> = |u+w|^2/2. Generically
this holds only u and w, so m = 2. A third point appears with probability about r3(K)/(|v| sqrt K),
about n^(-1/3) polylog. That is exactly the saving R_SSW needs. So SSW is a sharp, rich-circle
(K_{2,3}-count) statement, not a slack one.

[PROOF] Same reduction for p1085_pm63_recurring_circles (RC). In Case, each a in D(z1,z2) gives an
ordered Q-path (z1,z2,a) with codeg_Q(z1,a) > theta := sqrt(k)/256. This is injective: Q-pairs are
(B-vertex, non-B-vertex), so (p,q) and (q,p) are never both in Q. Also |J| >= |G|/16 and
|G| >= |U_G| t/8. So Case implies
  Pi_theta := #{Q-2-paths p~q~r, p != r, codeg_Q(p,r) > theta} >= |U_G| t^3 / (2^25 n^(2/3)).
Hence RC follows from R_RC: Pi_theta < |U_G| t^3 / (2^25 n^(2/3)), i.e. about a (c^2 loglog^2)/(2^25 t)
fraction of the roughly |U_G| t^2 two-paths.

Conclusion so far: SSW and RC both reduce to rich-2-path bounds of the same shape. Only about an
n^(-1/3) polylog fraction of 2-paths may end at pairs with >= 3 (SSW) or >= theta (RC) common
neighbours. Known rich-circle bounds in R^3 (Sharir–Sheffer–Zahl type, N^3/r^(11/2) + N^2/r^3 [LIT,
from memory, not re-checked]) give nothing at polylog richness.

[PROOF] Second reduction for SSW (via richness instead of light). good(y,x,b) gives more than k/4
points of U on the circle gamma_xb = S(x) ∩ S(b), and y lies on that circle. So
Sum F <= #{(x,y,b) : x,b in L(y), codeg_U(x,b) > k/4}, a rich-2-path count with threshold k/4.

[PROOF] Rich circles on S(x) through y. Fix x and y. The circles gamma_xb (b in L(y)) lie on S(x),
pass through y, and pairwise share at most one other point (two distinct circles on a sphere meet in
at most 2 points). If s of them each hold at least r points of U, Bonferroni gives
deg_U(x) >= min(s, r-1)(r-1)/2. This bounds the number of rich b per (x,y) only through deg_U(x), and
the node has no upper bound on degrees. Dead end without a degree cap.

Attempts that fail, each by a power of n:
- Degree cap Delta: SSW would need Delta <= k^2/2^32, far below t.
- Planar circle incidences on S(x) (Marcus–Tardos / ANPPSS type,
  m^(2/3)M^(2/3) + m^(6/11)M^(9/11) + m + M [LIT]): the m^3/r^(11/2) rich-circle term gives about
  t^3/polylog per x, too big. The conjectured m^2/r^3 + m/r would be enough only with a degree cap.
- C4 count: rich 2-paths <= #C4, but #C4 can be about n^2 (one circle with n points and its two poles).

Verdict on SSW [assessment]: an unconditional proof needs a sharp rich-2-path bound (about
n^(4/3) polylog incidences between points and their pole-realised 3-rich circles). I know of no such
theorem; Sharir–Sheffer–Zahl (arXiv 1208.0053) and Zahl (1706.05118) are the closest [LIT], and they
lose powers of n here. No refutation is possible either: the hypotheses need W with min degree
>= (c/2) n^(1/3) loglog n for arbitrarily large c, and no such configuration is known.

[PROOF] Cleanest reduction R2: SSW follows from a K_{2,3} count. Let
  T2 := #{3-subsets S of W : S has exactly 2 common unit neighbours in U}
(by K33, never more than 2).
- Fix y and a good pair (x,b). Witnesses v != y number at least k/4 - 1 (at most one witness is y).
  Each has m(y,v) >= 3, so it has some a in L(y) ∩ N(v) \ {x,b}. This gives a flag (y,x,b,v,a).
- A flag maps to ({x,b,a}, (y,v)), where {x,b,a} is a 3-subset of W whose common neighbours include
  y and v. A given ({x,b,a}, (y,v)) comes from at most 6 flags (choose a, order x,b). Each 3-set has
  at most 2 ordered pairs (y,v) (K33). So #flags <= 12 T2.
- Hence Sum F <= 48 T2 / (k - 4) when k > 4, and SSW follows from
  T2 <= (k-4) |W| t^2 / (48 * 2^19), i.e. roughly T2 <= 2^-33 t^5 |W| / n.
- The light upper bound m <= mu is NOT used. So the planner's 128t threshold is slack for this route,
  or their intended proof went another way.
Natural scale [INSTINCT]: unconditionally T2 <= sum over y of C(deg_W(y), 3), about |W| t^3 if
degrees are about t. The needed saving is a factor t^2/n, about n^(-1/3) polylog. The lattice heuristic
above predicts that saving.
Candidate replan: replace SSW by the clean statement "T2 <= 2^-33 t^5 |W| / n" in the same context.
Not proposed; needs user approval and is itself open.
CAVEAT [INSTINCT, recorded the same night]: R2 drops light's cap m <= mu, and that makes the T2 target
lossy.
- A single circle with r points of W and both poles in U gives T2 >= C(r,3). The codegree hypothesis
  allows r up to about n^(2/3)/polylog, which is far above the t^(5/3) where C(r,3) breaks the T2
  target.
- Yet such a circle adds little to Sum F: the pole pair has m > mu, so it is not light.
So the T2 child would plausibly be harder than SSW. A sound replan must keep the light cap, e.g.
  T2_mu := #{(y,v,triple) : triple in L(y) ∩ N(v), 3 <= m(y,v) <= mu}.
Do NOT propose the plain-T2 replan.

### SSW attempt 2 (after the user asked to keep going; 2026-12-23)

[LIT check] Sharir–Solomon (arXiv 1604.01502) point–sphere incidences need the points' surface to have
NO spherical components. Points on S(x) are excluded, so it does not apply.

[PROOF, uses Szemerédi–Trotter for lines (LIT: I <= 2.5 m^(2/3) n^(2/3) + m + n)] Reduction R3:
inversion at y.
- Fix y in W and x in L(y). Let Z_{x,y} = {v in U : v~x, light(y,v)} and Z = |Z_{x,y}|.
- If good(y,x,b), then b is in L(y) and sigma_b := S(x) ∩ S(b) is a circle on S(x) through y
  (y~x and y~b). It holds more than k/4 - 1 witnesses v != y, all in Z_{x,y}. (If |x-b| >= 2 the
  intersection is at most one point, so good forces a genuine circle.)
- Stereographic projection of S(x) from y sends circles through y to lines. Distinct b give distinct
  circles, since a circle of radius < 1 on S(x) determines its other pole, hence distinct lines.
  So s_{x,y} := #{b : good(y,x,b)} is at most the number of lines, out of at most |L(y)| <= 16t, that
  contain more than k/4 - 1 of the at most Z projected points.
- By Szemerédi–Trotter: (k/4 - 1) s_{x,y} <= 2.5 Z^(2/3) (16t)^(2/3) + Z + 16t.
- Sum over the at most 16t|W| pairs (y,x) and apply Hölder (sum Z^(2/3) <= N^(1/3) (sum Z)^(2/3)).
  With Gamma := sum of Z_{x,y} = #{(y,x,v) : x in L(y), v~x, light(y,v)}:
    Sum F <= (40 t |W|^(1/3) Gamma^(2/3) + Gamma + 256 t^2 |W|) / (k/4 - 1).
- So if k >= 2^33 (true for c large) and Gamma <= (k/2^28)^(3/2) t^(3/2) |W|, then
  Sum F <= |W| t^2 / 2^19, which is SSW. Check: the 256 t^2 term needs only k/4 - 1 >= 2^28; the
  Hölder term needs Gamma^(2/3) <= (k/4 - 1) t |W|^(2/3) / (40 * 2^20).
- R3 is weaker than R1 (Gamma3 <= 2^-29 k^2 t |W|) by a factor of about (t/k)^(1/2), about
  n^(1/6)/polylog. It still never uses light's upper cap.
- The trivial bound is Gamma <= sum over (y,x) of deg_U(x), about 16 t^2 |W| if degrees are O(t).
  The remaining gap is a factor of about t^(1/2)/k^(3/2), about n^(1/6). So we still need: only about
  an n^(-1/6) fraction of 2-paths y-x-v (x in L(y)) are 3-rich for y. The lattice heuristic says
  about n^(-1/3), so R3's requirement sits halfway between trivial and the truth.
- Dual form (same route, ST dual for rich points): s_{x,y} <= C(Z^2/K^3 + Z/K). This gives the
  second-moment sufficient condition sum of Z^2 <~ K^3 t^2 |W|. The crossover between the two forms is
  at Z about K^(3/2) t^(1/2), so no further gain.

Attempts to bound Gamma (all failed):
- Gamma = sum over y of I(L(y), light circles on S(y)). Planar circle incidences (Marcus–Tardos)
  give nothing for 3-rich circles: the count M can be as large as t^3.
- Fix (x,v): the y with m(y,v) >= 3 are 2-rich points of a line arrangement (after inverting S(x)
  at v). 2-rich points get no saving from ST.
- Fix x: pairs (y,v) on S(x) with codeg >= 3 are pairwise intersections of circles sigma_a. Each
  pair of circles gives at most one such pair, so the count is at most C(#circles, 2) with #circles
  about t^2. No saving.
- No degree cap: the trivial bound needs deg_U(x) = O(t), and even then it misses by n^(1/6).

### SSW toy models / special cases (2026-12-23)

[PROOF] Toy 0: U inside one sphere or one plane. Two points x != b have at most 2 common neighbours
inside a sphere or plane (line ∩ sphere, or two circles). So with k/4 >= 2 nothing is good and
Sum F = 0. Same for EHP-type configurations.

[PROOF] Theorem T1 (surface case). Suppose every witness lies on Z(f), with f != 0 of degree <= D, and
k/4 - 1 >= 2D + 2 and t >= 40 * 2^19 * D. Then the SSW conclusion holds. This uses no K33, no
codegree, no light cap and no density of W.
1. Circle lemma. A circle with >= 2D+2 distinct points on Z(f) lies inside Z(f). A rational degree-2
   parametrisation misses at most one point of the circle, and f composed with it has numerator degree
   <= 2D, so it vanishes identically.
2. A good (y,x,b) has more than k/4 - 1 >= 2D+2 witnesses v != y on gamma_xb, all on Z(f). So
   gamma_xb ⊆ Z(f) ∩ S(x), and gamma_xb passes through y.
3. Case S(x) not inside Z(f). Stereographic projection psi from a point q of S(x). The polynomial
   g = f∘psi times its denominator^D is nonzero of degree <= 2D. Each circle in Z(f) ∩ S(x) maps to an
   irreducible conic or a line with infinitely many real points, so its polynomial divides g.
   Distinct circles give non-associate factors, so there are at most 2D circles. Each circle
   determines its pole b. Hence s_{x,y} <= 2D.
4. Case S(x) inside Z(f). Then (|p-x|^2 - 1) divides f, by the same real-irreducible argument, so at
   most D/2 such x exist. For them s_{x,y} <= |L(y)| <= 16t, and there are at most |W| such y.
5. Total: Sum F <= 2D * 16t|W| + (D/2) * 16t|W| = 40 D t |W|, which is <= t^2|W|/2^19 when
   t >= 40 * 2^19 * D.
Consequences: SSW holds whenever the witnesses sit on a surface of degree up to about
min(k/8, t/2^25); polylog degree is fine. Unions of M spheres or planes are the case D = 2M.

[PROOF modulo the circle Szemerédi–Trotter conjecture, BUT SEE CORRECTION BELOW: CST with an absolute
constant is false (grid); T-cond is vacuous] Theorem T-cond (general position plus regular degrees).
- Hypothesis (CST): incidences between points and circles on a sphere satisfy
  I <= C(m^(2/3) N^(2/3) + m + N). This is OPEN. The known bound has an extra m^(6/11) N^(9/11) term
  [LIT].
- Consequence: for r >= 3C, the number of r-rich circles among D points on a sphere is at most
  27 C^3 D^2/r^3 + 3C D/r.
- Fix x, and let D_x = |N_U(x)| on S(x). Every good (y,x,b) is an incidence of y with a K-rich
  circle sigma_b, where K = k/4 - 1. Summing dyadically over richness 2^j K:
  I(N_U(x), rich circles) <~ D_x^2/K^2 + D_x log D_x.
- So Sum F <= C'' * sum over x in W of (D_x^2/K^2 + D_x log D_x). If deg_U(x) <= Lambda t (or the same
  in second moment), this is <= t^2 |W| / 2^19 for c large.
- So SSW follows from CST plus degree regularity. Fixing x and using circles on S(x) for all y at once
  saves the factor t that the per-(x,y) line version (R3) loses.
- With the KNOWN circle bounds, the rich-circle count is about D^3/K^(11/2), which gives about
  |W| t^3/K^(4.5). That misses by a factor t/K^4.5, worse than R3.

[PROOF] Regular toy (Reg_Lambda: deg_U(v) <= Lambda t for every v in U). This sharpens T-cond.
- Fix x. Let P_x = {y : x in L(y)}, so |P_x| <= Lambda t, and R_x = {b in W : codeg_U(x,b) > K} with
  K = k/4 - 1. Then Sum F <= sum over x of I_x, where I_x = I(P_x, {sigma_b : b in R_x}) is a
  point–circle incidence count on S(x).
- Local count, no averaging needed: K |R_x| <= sum over b of codeg(x,b)
  = sum over v in N_U(x) of (deg_W(v) - 1) <= Lambda^2 t^2. So |R_x| <= Lambda^2 t^2 / K.
- Any circle incidence bound I <= C(m^a N^b + m + N) with a + 2b <= 2 and b > 0 then gives
  I_x <= C(Lambda^(a+2b) t^2 / K^b + Lambda t + Lambda^2 t^2 / K), and SSW for c large.
  CST (a = b = 2/3) is exactly borderline: a + 2b = 2, with the saving coming from K^(2/3).
- The known pair (6/11, 9/11) has a + 2b = 24/11 > 2, which is worse than the trivial 256 t^2.
- There is also a necessary condition inside this approach. If P_x is most of N_U(x), then
  I_x >= K |R_x|. So we need |R_x| <= eps D^2/K (D = |N_U(x)|): a "K-rich circles on a sphere" bound
  N_K(D) <= eps(K) D^2/K. Elementary triple counting gives (D/K)^3, and the known
  D^3/K^(11/2) + D^2/K^3 is still far off when D is about t and K is polylog.
=> In the regular regime, SSW is essentially the K-rich-circle problem on spheres at density D^2/K.
   This is a well-known open-type statement: the planar circle Szemerédi–Trotter gap.

[PROOF of failure] Generalising T1 by one level of polynomial partitioning fails.
- Partition U with degree D <= K/16. A good circle not inside Z(f) has at most 2D witnesses on Z(f),
  so some cell contains at least K/(2D) - 1 witnesses. Then apply line-ST per (y,x) inside cells.
- The linear term Z_Omega/r sums to about 16 t^2 |W| (2D/K), which needs D <= K/2^25.
- The quadratic term sums to about t^3 D |W| / K^3, even when N_U(x) spreads evenly over the about
  D^2 cells met by S(x). This needs t D <= K^3/2^27, which is false.
- Iterating levels lowers the richness threshold by 2D each level, so it cannot recurse.

[INSTINCT, from memory, unverified] Lattice toy. On the scaled Z^3 lattice, m(y,v) <= r(s), the number of
lattice points on a plane section of the norm-K sphere, which is K^(o(1)). Then Gamma_y is at most
K^eps times the non-trivial additive energy of the sphere's lattice points. Bourgain–Rudnick-type
energy bounds (about N^(7/4+eps)?) would give Gamma_y <~ t^(7/4), still above R3's t^(3/2). This is
lattice-specific, so it was not pursued.

[PROOF, uses Pach–Sharir 1998 (LIT)] Theorem T2 (few radii plus regular degrees).
- Assume deg_U(x) <= Lambda t for x in W, and that for each x the distances {|x-b| : b in R_x} take at
  most R values. Then Sum F <= C_PS |W| (R Lambda^2 t^2/K^2 + R Lambda^(4/3) t^(4/3)/K^(2/3) + R Lambda t),
  which is <= |W| t^2/2^19 once K^2 >= C R Lambda^2 2^21 and n is large.
- Proof. A fixed |x-b| = d means fixed radius sqrt(1-d^2/4) for sigma_b. Circles of one fixed radius
  on a sphere form a family with 2 degrees of freedom, multiplicity 2: two points lie on at most 2 of
  them (the centres lie on the bisecting great circle ∩ a fixed-radius circle), and two circles meet
  in at most 2 points. Pach–Sharir gives I <= C(m^(2/3) N^(2/3) + m + N) per radius class, and Hölder
  over R classes gives C(R^(1/3) m^(2/3) N^(2/3) + R m + N).
- First apply it to (N_U(x), R_x) with K-richness, which gives |R_x| <~ R D^2/K^3 + R D/K. Then apply it
  to (P_x, R_x) with |P_x| <= D <= Lambda t. QED.
- In particular, if every good pair (x,b) has |x-b| in a fixed set of R = O(1) values, SSW holds under
  regular degrees.

[PROOF modulo standard analytic number theory] CORRECTION: CST with an absolute constant is FALSE
(planar grid), so T-cond above is vacuous.
- Take the sqrt(D) x sqrt(D) grid G. For circles centred at points of G with radius^2 = R <= D/16,
  the incidences are about D * Σ_{R <= D/16} r_2(R), roughly πD^2/16.
- Only N = O(D^2/sqrt(log D)) of these circles are non-empty (Landau). So
  I / (m^(2/3) N^(2/3)) is about (log D)^(1/3), which tends to infinity.
- Moreover, for fixed K, the circles with r_2(R) < K carry o(D^2) of the incidences. Integers R with
  a bounded number of prime factors that are 1 mod 4 have density o(1/sqrt(log)); the normal order of
  r_2 on sums of two squares is about (log R)^((log 2)/2).
- With the log factor put back into CST, T-cond needs K^(2/3) >> (log t)^(1/3). That is FALSE, since
  K is only about (loglog n)^3.

[PROOF modulo the same ANT facts] LOCAL OBSTRUCTION. No argument that looks at one sphere at a time
can prove SSW.
(a) Per-x picture. Inverse stereographic projection puts the grid G (D = Lambda t points, say
    Lambda = 16) onto S(x) as N_U(x) = P_x. Every circle on S(x) of radius < 1 is sigma_b for a
    unique b != x (namely b = x + 2h n). Take R_x to be the poles of the grid circles with r_2 > 4k.
    - |R_x| is about D^2/sqrt(log D) <= Lambda^2 t^2/K, since sqrt(log n) >> K.
    - Each y is on about πD/16 of these circles, which is at most 16t.
    - Witnesses v on sigma_b have m(y,v) = 1 + #(grid circles through y and v among L(y)), which is
      between 3 and about sqrt(D) << mu. So they are light.
    - Result: the local count at x is about a constant times 16t|P_x|, not 2^-27 times it.
(b) Per-y picture. The same grid as L(y) on S(y), with the light circles tau_v: every pair (x,b) in
    L(y) lies on about sqrt(D) grid circles centred on the bisector, each light. So every pair is good.
Hence any SSW proof must couple different spheres: the 3-D realisability of having this at every x
at once. The single-sphere routes (R3, R4 below, T-cond, Regular toy) are all provably insufficient.

[PROOF] R4 (2nd moment form) and its split.
- Sum F <= Q/(k/4), where Q := Σ over light pairs (y,v) of m(y,v)^2. This is the old R1 with the
  square kept.
- Small m costs nothing: Σ_{(y,v): m in [3, M0]} m^2 <= M0 Σ_y Σ_{x in L(y)} deg_U(x)
  <= 16 M0 Lambda t^2 |W|. This is fine while M0 <= k/(2^26 Lambda).
- Large m: for r >= R1 = (2^22 t/k)^(2/7), the known circle bound (#r-rich <~ t^3/r^5.5 + t^2/r^3)
  is enough.
- Gap: the middle range m in [k/2^26, t^(2/7)]. What would close it is
  Γ_{>=r} <~ (k/r) t^2 |W|, i.e. the fraction of 2-paths y-x-v with m(y,v) >= r decays like 1/r.
  By (b) this needs global input.

[PROOF-sketch] T2' generalisation. If R_x lies on at most R algebraic surfaces of degree <= Delta,
none of which contains x, then each family {sigma_b} has 2 degrees of freedom with multiplicity
2 Delta. Two points y1,y2 lie on sigma_b iff b is in S(y1) ∩ S(y2), which is a circle THROUGH x, and
a circle through x cannot lie on a surface missing x. So Pach–Sharir applies and T2 holds with
constants depending on Delta.

[PROOF] Lattice sanity check. In Z^3 (scaled), x,b in N(y) gives y' = x + b - y in N(x) ∩ N(b) (a
parallelogram). So codeg >= 2 always, but this is harmless for K >= 3.
[INSTINCT] Further common neighbours need a binary form of discriminant about |x-b|^2 (class number
about sqrt(M)) to represent the same number again. Heuristically this is rare, so the lattice should
satisfy the SSW-type bound for arithmetic reasons. The planar grid has many rich circles because of
the Gaussian integers' multiplicative structure, and a sphere's lattice points do not inherit it.
I first guessed the opposite (that lattice codegrees grow like (log)^delta) and discarded it after
the class-number check. It is NOT logged as a claim.

### KEY STRUCTURAL FINDING: SSW is the "few rich planes" half of the planner's case split [PROOF]

The node p1085_link_and_hexagon_core has the hypothesis NOT(H_S), where
  H_S := there is S : V -> Finset(Finset V) such that, for every y in W and every d != 0 with
         r < |U ∩ {v : <d, v - y> = 0}|, that set is in S y; and
         Σ_{y in W} |L y| * |S y| <= |W| t^2 / 524288.
Here r = t^3/(64n)/4/4 = k/4, exactly SSW's goodness threshold, and 524288 = 2^19 is SSW's constant.

Lemma (SSW under H_S). Assume K33, k/4 >= 2 and H_S. Then the SSW conclusion holds.
1. Fix y in W, x in L(y), and good b in L(y), so b != x. Put d = b - x != 0 and
   T_b := U ∩ {v : <d, v - y> = 0}.
2. Each witness v (v~x, v~b) satisfies <d, v - y> = 0. Indeed |v-x| = |v-b| gives
   2<v, d> = |b|^2 - |x|^2, and |y-x| = |y-b| = 1 gives the same for y. So T_b contains all the
   witnesses, |T_b| > k/4 = r, and T_b is in S y.
3. Injectivity via K33, with no affine-span argument. Suppose b != b' are both good and T_b = T_b'.
   Every witness v of b lies in T_b'. So <b' - x, v - y> = 0, hence |v - b'| = |v - x| = 1.
   Then {x, b, b'} (3 distinct points) has more than k/4 >= 2 common unit neighbours,
   contradicting K33.
4. So F(x,y) <= |S y|, and Σ_z F(z) = Σ_y Σ_{x in L y} F(x,y) <= Σ_y |L y| |S y|
   <= |W| t^2 / 2^19. QED.
(The light condition and the codegree hypothesis are NOT used.)

Consequence: SSW unconditional = [H_S case: the trivial Lemma] + [NOT H_S case: exactly the regime the
hexagon core node assumes]. As stated, SSW has no H_S hypothesis. So SSW carries the whole
"many rich planes" difficulty, which the planner apparently meant to route through
link_and_hexagon_core. This explains why every route above needed a sharp incidence bound.
Suggested replan (needs user approval): SSW_fixed := SSW plus hypothesis H_S, which is provable as
above.
[LEAN] jhw_plane, jhw_plane2 and jhw_ssw_HS (the generic Lemma, with k >= 8) compile: draft
vj_21cdbc9960563a8db1cd7814dd190230, passed first try, SSW lease epoch 2.
Full node-shaped statement jhw_ssw_fixed (the node statement with H_S inserted after the L
hypotheses, H_S copied verbatim from the hexagon node): draft vj_7f3fc1cd9596af78a28e7cda9ea52881
PASSED on the first try. Eventually-thresholds c >= 13 and n >= 27 give k >= 8. The final instance
mismatch is closed by `convert`.
Saved to the SSW checkpoint (lease epoch 2, released). Its helpers are jhw_log3 ... jhw_no_dense plus
jhw_plane, jhw_plane2, jhw_ssw_HS and jhw_ssw_fixed. jhw_ssw_of_G is no longer in the checkpoint
text; it is still verified in vj_b9cac35f and its code is in the epoch-1 checkpoint history.

[PROOF] Per-point form of the H_S branch. Let R(y) = #planes through y with more than k/4 points of
U. Then F(y) := Σ_{x in L(y)} F(x,y) <= 16t * min(R(y), 16t). Splitting at R(y) = t/2^24 gives:
SSW follows from (RP), "#{y in W : R(y) > t/2^24} <= 2^-28 |W|". (RP) involves no unit distances
beyond W itself.
CAVEAT [PROOF-level count]: H_S and (RP) FAIL massively for lattice-like U. Every lattice point lies
on about (N/sqrt K)^3 >> t lattice planes, each with about N^2 >> K points. So the H_S branch is the
"non-lattice" regime, and the believed-extremal lattice regime sits entirely in NOT H_S, i.e. in
link_and_hexagon_core. SSW_fixed is easy because it excludes the hard regime.

[INSTINCT, arithmetic heuristic, not checked numerically] Why the lattice still satisfies SSW.
- For x in N(y), the partner b with the bisector normal w is the reflection of x in the plane through
  y perpendicular to w. That partner is a lattice point for all x when w is e_i or e_i +- e_j (9
  directions), and for about a 1/|w|^2 fraction of x otherwise.
- The circle then carries r_Q(.) points, where Q has discriminant about |w|^2 and class number about
  |w|. So it is rich with probability about 1/|w| (plus Gaussian-type richness for the 9 special
  directions).
- Summing over w gives s_{x,y} = O(log n). So Sum F = O(t |W| log n), far below t^2 |W| / 2^19.
- The obstruction in the lattice is arithmetic (class numbers). The planar-grid local model shows
  that local geometry alone cannot see it.

[PROOF, modulo a standard genericity choice] H_S IS NOT A VIABLE TARGET (padding argument).
- Take any configuration satisfying SSW's hypotheses with |U| <= n/2. Add a far-away planar
  "generic grid" G = A x A in a far plane, with A generic and |G| = m <= n/2.
- No new unit distances to W, so W, its degrees, L, light (m(y,v) = 0 for v in G), good and F are
  all unchanged. |U'| <= n still holds.
- The codegree hypothesis survives. For generic A no circle contains 4 grid points, so codeg goes
  up by at most 3, and |U| grows by m >= 3(t-1).
- But every y now lies on at least 2 sqrt(m) planes with more than k/4 points (y joined to each row
  and each column of G). So Σ_y |L y| R(y) >= 2 sqrt(m) Σ_y |L y|, which exceeds |W| t^2/2^19 as soon
  as Σ|L y| > |W| t^2/(2^20 sqrt m), i.e. whenever L is non-trivial.
- So SSW's hypotheses can never imply H_S (except vacuously, by forbidding the configuration, which
  is G-hard). H_S is sensitive to irrelevant far points. The case split is degenerate: NOT H_S is
  almost free information, so the hexagon branch has to handle essentially everything.
  (Exact transfer to the hexagon node is not checked: its conclusion contains U.card, which padding
  multiplies by at most 2.)
- A localised H_S (planes rich in U ∩ B(y,2)) survives padding, but still fails for lattice-like
  sets. The only padding- and lattice-robust split is by rich CIRCLES with poles, and that is SSW
  itself.
Replan status (2026-12-23): user approved proposing "SSW plus H_S". Not submitted, because (i) a
node's statement cannot gain a hypothesis through replan_node (the glue must prove the original
SSW); the honest version is a case split, SSW = [H_S: proved] + [NOT H_S child], with glue by
by_cases; (ii) by the padding argument the NOT H_S child is essentially as hard as SSW; (iii) the
glue's child-reference convention is unknown. Asking the user.

### Option 2 session (user asleep; instructions: stay on SSW, post nothing, log everything)

Padding-argument note: NOT posted. The user said not to post anything until they wake.

[PROOF, uses Marcus–Tardos/ANPPSS rich-circle bound (LIT): #r-rich circles among m points
<~ m^3/r^(11/2) + m^2/r^3 + m/r] Theorem T3 (degree cap; best exponent from known tools).
- Assume deg_U(x) <= Lambda t for x in W. Then
    Sum F <= (C/k) |W| (Lambda^(7/9) t^(20/9) + t^2 + t mu).
- Proof:
  - Sum F <= (4/k) Σ_y Q_y, where Q_y = Σ over light v of m(y,v)^2 (from R1).
  - Small m: Σ_{m <= r0} m^2 <= r0 Σ_v m(y,v) <= 16 Lambda t^2 r0.
  - Large m: v -> tau_v (circle on S(y), poles y and v) is injective, so #{v : m(y,v) >= r} <= the
    number of r-rich circles among L(y) (16t points), via stereographic projection. Dyadic
    summation gives <~ t^3/r0^3.5 + t^2/r0 + t mu.
  - Take r0 = (t/Lambda)^(2/9).
- Consequences:
  - SSW-shape holds whenever k >~ Lambda^(7/9) t^(2/9), i.e. t >~ n^(9/25) (with k = t^3/(256n)).
    R1 needed n^(2/5).
  - At the node's t = c n^(1/3) loglog n, the miss is a factor t^(2/9)/k, about n^(2/27)/polylog.
  - Gap history: R1 n^(1/3) -> R3 n^(1/6) -> R4 n^(1/9) -> T3 n^(2/27).
- Even near-CST (r-rich <~ L_c t^2/r^3 with L_c = (log t)^(1/3), the grid loss) would only give
  Q_y <~ sqrt(Lambda L_c) t^2, which needs k >~ (log t)^(1/6). That is false for k about
  (loglog n)^3. Consistent with the local obstruction: per-y tools cap out.
- The degree cap is only used for m <= r0. Without it, small m costs Σ_{m>=3} m <= 3 C(16t,3).

[PROOF] Reformulation (codegree concentration). If Sum F > |W| t^2/2^19 and degrees are <= Lambda t,
then, from Sum F <= (4/k) Q and Q <= r0 Gamma + (large-m part), for typical y a positive fraction of
the 2-paths y-a-v (a in L(y)) have m(y,v) >= K' := c' k/Lambda. Equivalently, a positive fraction of
all 2-paths end at pairs with >= K' common neighbours: "C4-saturation".
So SSW <=> (roughly) "dense unit-distance graphs in R^3 are not C4-saturated at polyloglog
threshold". Lattice: codeg(p,q) given >= 1 is typically 2 (a and p+q-a, a parallelogram), so the
lattice is far from saturated. The planar-grid-on-a-sphere is saturated locally.
Complementary node: K_{2,K}-free dense sets have Sum F = 0 trivially. Those are the balanced/K22-free
node's business, so SSW cannot imply G without that node.

[LIT, abstracts only] Frankl–Woodruff, "On some non-rigid unit distance patterns" (arXiv 2202.02919,
DCG): unit 4-cycles in R^3 are O~(n^(12/5)), with lower bound Omega(n^2) from a circle plus its two
poles (K_{2,n}). Irrelevant for SSW as is: the K_{2,n} examples are exactly what light's cap and
the pencil lemma neutralise. Zahl 1706.05118 (n^(295/197+eps)) cuts circles into pseudo-segments;
it says nothing on rich circles with poles at polyloglog richness. An inverse-theorem search found
only a finite-field point–sphere result (2602.10123) and Szemerédi–Trotter inverse work
(2510.09769); nothing real for circles. An OpenAI unit-distance PDF exists, but its text was not
readable (no pdftotext), so it was skipped.

[PROOF] All routes converge on one count. Via x: Σ_y s_{x,y} <= Σ_{b in R_x} codeg_W(x,b)
<= (1/K) Σ_b codeg_U(x,b)^2. Via y: Sum F <= (4/k) Q. Both are 4-cycle counts with the light cap.
SSW follows from "#light C4 <~ K t^2 |W|", i.e. the 2-path-weighted average light codegree is
O(K). Lattice: about 2 (parallelogram), rigorous given the non-trivial C4 count is O(D^2).

[PROOF-sketch] The degree cap in T3 can be weakened to Σ_x |P_x| deg_U(x) <= Lambda t^2 |W|.
- Heavy circles (K_{2,n}) do not hurt: by the pencil lemma at most 16t of their points are light
  for a given y.
- Without any cap, the per-(y,x) Szemerédi–Trotter count only gives Γ3(y) <~ t^3.
- Zahl gives e(W,U) <= n^(1.4975) on average, but L may concentrate on high-degree x. So
  degree control is a genuine extra input and is not available from the node.

[PROOF, modulo boundary effects] HOMOGENEOUS TOY: SSW is an additive-energy statement on the sphere.
- Suppose near y every relevant point p has N(p) = p + S for one fixed S ⊂ unit sphere
  (translation-invariant, lattice-like). Then codeg(x,b) = |S ∩ (S + b - x)| = r_{S-S}(b - x).
- So G(y) <= #{(s1,s2) : r_{S-S}(s2 - s1) > K} <= E(S)/K, where E(S) is the additive energy.
- SSW at such y follows from E(S) <= K |S|^2 / 2^19 (with |S| about 16t).
- Geometry: r(u) = |S ∩ (u - S)| counts antipodal pairs on the circle C_u = S^2 ∩ (u - S^2) (centre
  u/2). So E(S) = 2|S|^2 + O(#rectangles inscribed in S). SSW in this toy is "N points on a sphere
  span O(K N^2) inscribed rectangles".
[LIT] Mudgal, "Additive energies on spheres" (arXiv 2105.06925):
- Real sphere (Thm 1.5, s=2): E(A) <<_eps |A|^(2 + 2/9 + eps), via point–circle incidences. This is
  EXACTLY the T3 exponent t^(20/9). T3 is the state of the art in disguise.
- Lattice sphere S_{3,m}: E(A) <<_eps m^eps |A|^2 (Lemma 4.1). The m^eps loss is far bigger than
  K = polyloglog, so even the lattice-like case is not rigorously within reach at SSW's precision.
- No real-sphere conjecture is stated. The natural conjecture would be E(A) <~ |A|^2 polylog.
=> Any proof of SSW that uses only the local structure around y (not the global density c) must in
   particular handle the homogeneous model, i.e. prove a sharp additive-energy bound on the
   2-sphere at polyloglog precision. That is open and beyond the known 2 + 2/9.
   CAVEAT: this is "morally" and not a formal implication. Genuinely homogeneous finite sets cannot
   satisfy SSW's density hypotheses (c large), so the energy bound is not a formal consequence of
   SSW.

[INSTINCT, heuristic only] Lattice-sphere energy. For S = S_{3,m}, E = Σ_u r(u)^2 with r(u) even.
Splitting by the direction u0 (|u0|^2 = q): the planes z·u0 = h with h ≡ 0 mod q/2 carry about
(2/q) N tau(q), where tau(q) is about 2 + O(q^(-1/2) m^o(1)). Summing gives E about
(2 + o(1)) N^2 plus small-q terms of order N sqrt(Q0) (log)^delta, which are << N^2. So the lattice
sphere should satisfy E <~ 2 N^2, consistent with the parallelogram picture. Antipodally symmetric
sets give about 2.25 N^2. Plausible conjecture: E(A) <= C N^2 polylog N for A on S^2. Open; the known
bound is N^(2+2/9+eps).

[PROOF] CAYLEY MODEL (rigorous special case, no boundary issue).
- Assume every unit vector from a point of W to a point of U lies in a set D ⊂ S^2 (e.g. W, U subsets
  of a lattice, with D = the lattice's unit vectors). Then
    Sum F <= |W| * #{(d1,d2) in D^2 : r(d2 - d1) > K} <= |W| E(D)/K,
  where r(w) = |D ∩ (D + w)| and E(D) is the additive energy.
- Proof: x = y + d1, b = y + d2. A common neighbour v = x + e1 = b + e2 gives (e1,e2) in D^2 with
  e1 - e2 = d2 - d1, injectively (v determines e1). So codeg_U(x,b) <= r(d2 - d1). The map
  (x,b) -> (d1,d2) is injective, and Markov finishes. Light is not needed.
- So in the Cayley model SSW follows from E(D) <= K t^2 / 2^19. With |D| about t, this is the
  RECTANGLE CONJECTURE on S^2: N points on the unit sphere span O(N^2) inscribed rectangles,
  i.e. E(D) = O(|D|^2) up to a polyloglog factor. Note that polylog is NOT enough: K is only
  about (loglog n)^3.
- Evidence for the conjecture [INSTINCT]: lattice spheres give about 2N^2; antipodally symmetric sets
  about 2.25N^2; latitude-longitude grids give O(N^2). I found no construction with E/N^2 tending to
  infinity. Known: N^(2+2/9+eps) [Mudgal], or N^(7/3) via right-angle counting.
- In the general (non-Cayley) model the direction sets D_p = N_U(p) - p vary with p, and codeg is a
  "bipartite energy" between different spheres. The per-y planar grid obstruction lives there.
  So general SSW is strictly harder than the rectangle conjecture, as far as I can see.

[PROOF] Precise tolerance. Since K = c^3 (loglog n)^3/1024 and c can be taken as large as we like
(before n), it is enough to have E(D) <= C0 |D|^2 (loglog|D|)^3 for ONE fixed C0 (take c^3 >> C0).
So the Cayley model needs the rectangle bound only up to an (loglog)^3 factor. Still open.
[LIT, from memory, unverified] Bourgain–Demeter l^2 decoupling for S^2 ⊂ R^3 at the critical exponent
p = 4 gives E <~ delta^(-eps) N^2 only for well-separated frequency sets (and the lattice version
m^eps N^2). Our D has no separation, and eps-losses dwarf (loglog)^3. So decoupling does not reach
SSW's precision either.

[LIT check] My remembered "Bourgain–Rudnick non-trivial energy N^(7/4)" for S_{3,m} could NOT be
confirmed. Mudgal's survey lists Benatar–Maffucci bounds only for s >= 5 correlations; for s = 2 it
has only m^eps |A|^2. So even the lattice Cayley model is not rigorously within SSW's (loglog)^3
precision with what I can find. Treat the memory as unreliable.

[PROOF] Lattice rectangles parametrisation (for the record). Inscribed rectangles of S_{3,m} correspond
to (z1, a, b) with a ⊥ b and 2 z1·a = |a|^2, 2 z1·b = |b|^2; equivalently to inscribed right
triangles (Thales). Heuristic density count [INSTINCT]: about N non-trivial rectangles in total, so
E(S_{3,m}) = 3N^2 + o(N^2) (u = 0 gives N^2 from antipodes). Not proved.
[PROOF] Rich-lens view. Good pairs (x,b) for y are "K-pencils": more than K light circles through
both x and b. Two distinct pencils share at most 1 circle (3 points fix a circle), which gives
G(y) <= C(#light circles, 2)/C(K,2), about t^4/K^2. The rich-lenses bound (arXiv 2012.04204,
n^(3/2)/k^(5/2) for non-overlapping k-rich lenses; tight example = pencils) gives t^3/K^2.5. Both are
useless at #circles about t^2. The right-angle/rectangle route reproduces Mudgal's 2 + 2/9 and nothing
better.

[INSTINCT plus PROOF of the small-d remark] The natural c-free conjecture behind SSW:
(C4S) For U ⊂ R^3 finite, W ⊆ U with min W-degree d, and L(y) ⊆ N_W(y),
      Σ_y #{(x,b) in L(y)^2 : more than K light common neighbours} <= eps(K, d) |W| d^2,
      with eps -> 0 as K, d -> infinity.
- [PROOF] d must go to infinity. Take a circle C with N >> K points and its two poles x, b,
  W = C ∪ {x,b}. Then every y in C has degree <= 4 and one good pair (x,b). So the ratio is
  Theta(1) for d = 4 and any K < N.
- For large d, a counterexample needs the planar-grid pattern on S(y) for typical y, AND (since the
  witnesses need degree too, if W = U) the same pattern on their spheres, recursively. That is the
  "grid on every sphere" consistency problem. No known configuration (lattice, EHP sphere,
  coaxial-circle families, surfaces by T1) comes close: in all of them the fraction of rich pairs
  -> 0.
- SSW follows from (C4S) with d = t/2 (only needs eps(K, d) <= 2^-27 for K, d large). If (C4S) is
  true, SSW is c-independent, and the large-c density hypothesis is a red herring for this node.

[PROOF-sketch] Where exactly SSW's threshold sits. Per y, saturation (Θ(1) fraction of good pairs)
needs about Lambda d^2/mbar circles of richness mbar (about eps K/Lambda) on S(y).
- CST with an absolute constant would force mbar^2 <= 1/Lambda, a contradiction.
- CST with the grid's (log d)^(1/3) loss allows mbar up to about (log d)^(1/6).
- The planar grid realises K-rich circles carrying about d^2 incidences for every
  K <= (log d)^(0.35) (normal order of r_2). SSW's K is about c^3 (loglog n)^3, which sits inside this
  window. So the local obstruction is genuine at SSW's threshold.
- With K >= (log n)^A for large A, the grid obstruction would vanish locally, but even then one
  would need CST with a log loss, which is open (Marcus–Tardos has the m^(6/11) n^(9/11) term).
- The planner's polyloglog K is forced by the n^(4/3) loglog target (k = t^3/(256 n)). So SSW
  cannot be made locally provable by retuning constants.

### Direction 3 session (user decision 2026-12-23: keep candidates 2 and 3, drop padding, "try 3")
Goal: push the Cayley-model reduction (SSW <= sphere energy) as far as possible. Nothing posted.

Notation. A ⊂ S^2 finite, N = |A|. For s in R^3 let r(s) = #{(a,c) in A^2 : a + c = s}, so
E(A) = Σ_s r(s)^2. For a small circle C ⊂ S^2 (plane section, not a great circle, not a point) let
a(C) = #unordered pairs of A that are antipodal on C. J'_k = #{C : a(C) >= k}, J_k = #{C : |A ∩ C| >= k}.

[PROOF] Lemma 3.1 (energy = antipodal circle count).
- s = 0: r(0) = #{a : -a in A} <= N.
- |s| = 2: then a = c = s/2, so r(s) <= 1, and there are at most N such s.
- 0 < |s| < 2: a + c = s with |a| = |c| = 1 forces a, c onto the plane x·s = |s|^2/2 (expand
  |s - a|^2 = 1), i.e. onto the small circle C_s with centre s/2, and c = s - a is the antipode of a
  on C_s. So r(s) = 2 a(C_s). Distinct s give distinct circles (the circle determines its centre).
  Hence E(A) <= N^2 + N + 4 Σ_C a(C)^2, and Σ_C a(C) <= N^2/2 (each unordered pair is antipodal on
  exactly one circle).
- Also: the antipodal map on C_s is the restriction of the half-turn about the axis R·s, which is a
  global isometry of S^2. So r(s) = #{a in A : a·ŝ = |s|/2, R_ŝ(a) in A}.

[PROOF] Lemma 3.2 (rich-circle form). For any k0 >= 1,
  E(A) <= N^2 + N + 2 k0 N^2 + 4 Σ_{j : 2^j >= k0} 4^(j+1) J'_(2^j),
by splitting circles into a(C) <= k0 (bounded by k0 Σ a(C)) and dyadic blocks a(C) in [2^j, 2^(j+1)).
Since a(C) >= k implies |A ∩ C| >= 2k, we have J'_k <= J_(2k).
Corollaries:
(a) [PROOF] If J_k <= C1 (N^2 L(k)/k^3 + N/k) for all k, with Σ_j L(2^j) 2^-j < inf (for example
    any polylog loss L(k) = (log k)^B), then E(A) <= C(C1, L) N^2. It even suffices that
    J'_k <= C1 (N^2/k^(2+delta) + N/k) for one delta > 0. So "Szemerédi–Trotter for circles up to
    any polylog loss" implies the rectangle conjecture, and therefore SSW in the Cayley model.
(b) Contrast [PROOF-sketch, from the earlier local obstruction]. In the GENERAL model, CST with the
    planar grid's (log)^(1/3) loss does NOT give SSW: per-y grid configurations saturate at
    K <= (log d)^0.35. The Cayley structure helps because there the bound is a weighted sum
    Σ a(C)^2, where dyadic losses are summable, and Markov at threshold K is applied only once at the
    end. In the general model each pair (x,b) has its own circle family and no such summation exists.
(c) [PROOF] What the known bounds give. Circle incidences (Aronov–Sharir / Marcus–Tardos [LIT]):
    J_k <~ N^3/k^(11/2) + N^2/k^3 + N/k.
    - Circles with a(C) >= N^(2/7) contribute O(N^2) in total.
    - Circles with a(C) <= k0 contribute <= 2 k0 N^2, which is allowed for k0 = C0 (loglog)^3.
    - The entire difficulty is circles with a(C) in [ (loglog N)^3, N^(2/7) ]. With the trivial
      J'_k <= N^2/(2k) the worst block is k about N^(2/9), which gives Mudgal's N^(2+2/9).

[PROOF] Lemma 3.3 (structured D: unconditional cases of Cayley-SSW).
(i) A on M circles C_1..C_M. If C_s is not one of them, it meets each C_i in at most 2 points, so
    r(s) <= 2M. There are at most M values of s with C_s = C_i, each with r(s) <= N. So
    E(A) <= N^2 + N + 2M N^2 + M N^2 <= (3M + 2) N^2.
(ii) A on an algebraic space curve of degree g with no circle component. A plane not containing a
    component meets it in at most g points, so r(s) <= g for s != 0, and E(A) <= (g + 2) N^2.
(iii) Every circle contains at most k1 points of A: E(A) <= (k1 + 2) N^2.
(iv) Mixtures. E(A ∪ B)^(1/4) <= E(A)^(1/4) + E(B)^(1/4). Proof: with f_XY = 1_X * 1_Y,
    ||f_AA||_2^2 = E(A), ||f_AB||_2^2 = E(A,B) = Σ_u r_{A-A}(u) r_{B-B}(u) <= sqrt(E(A) E(B)) by
    Cauchy–Schwarz, and Minkowski on f = f_AA + 2 f_AB + f_BB (disjoint A, B) gives
    E^(1/2) <= (E(A)^(1/4) + E(B)^(1/4))^2.
    So A = (part on M circles) ∪ (part with at most k1 per circle) has E <= 16 (3M + k1 + 4) N^2.
=> Cayley-SSW holds unconditionally whenever D splits as (at most M circles) ∪ (at most k1 points on
   every circle), with |D| <= Lambda t and 16 (3M + k1 + 4) Lambda^2 <= K/2^19, where
   K = t^3/(1024 n) is about c^3 (loglog n)^3/1024. Since c is arbitrary, M and k1 may be as large as
   a small constant times (loglog n)^3/Lambda^2.

[PROOF] Remark 3.4 (Markov-level target, weaker than energy). Cayley-SSW actually needs only
  (P_K) #{(d1,d2) in D^2 : r_{D-D}(d2 - d1) > K} <= eps |D|^2, with eps = 2^-19/Lambda^2.
  - r_{D-D}(w) = #{e in D on C_w : w - e in -D}: antipodal pairs on C_w with one end in D and the
    other in -D.
  - So (P_K) says that only an eps-fraction of pairs sit antipodally on circles carrying more than K
    such mixed pairs ("popular sums are rare").
  - Known incidence bounds give (P_K) only for K >= N^(2/9) (in the k·J'_k form).
  - CST with summable loss gives it for K >= C eps^(-1/2).

[PROOF, negative] Half-turn trapezoid count is not a usable proxy. T = Σ_axes |A_ω|^2 (pairs of
chords with parallel sums) satisfies E <= T <= 2N^3. But A on one great circle (regular N-gon) has
T about N^3/2 while E <= 3N^2. Drop it.

[PROOF, partial] Lattice Cayley case (D = lattice points on a sphere, the extremal family).
- r(s) <= m^o(1) (lattice points on a circle in a 2-D lattice; divisor bound).
- Directions with primitive normal of squared length q <= Q0 contribute at most
  Q0^(3/2) · N · m^o(1). That is O(N^2) once Q0 <= m^(1/3 - eps).
- Long normals need equidistribution of lattice points among the plane sections (Duke/Linnik type),
  which is not available at (loglog)^3 precision with tools I can verify.
So even the extremal lattice family is only conditionally handled. [INSTINCT] E(S_m) is about 3N^2.

[REMARK] Every special case of SSW is formally vacuous if the main theorem (G) is true, because
SSW's hypotheses (density c large) then cannot be met. The value of Lemmas 3.1–3.3 is that they
show which arguments a proof of SSW may use. They are not evidence that SSW is easy.

[LIT, IMPORTANT, preprint; abstract plus HTML summary read, proof NOT checked] Jing–Wu, "Near diagonal
additive energy bound for points on algebraic surfaces", arXiv 2608.14467 (Aug 2026).
- Thm 1.1: F irreducible on R^3, deg >= 2, X ⊂ Z(F) finite. Then
  E(X) <= C_{eps, deg F} Lambda_F(X) (#X)^(2+eps), where Lambda_F(X) is the maximum number of points
  of X on a line contained in Z(F).
- For the unit sphere, Lambda = 1, so E(X) <<_eps N^(2+eps). This answers a Bourgain–Demeter question
  and SUPERSEDES Mudgal's N^(2+2/9+eps). Corollary: lattice spheres too, uniformly in the radius.
- Method: Guth–Katz planar partitioning of the projection, lifted to the surface. Two "crossing"
  steps: a difference curve Z(F(x), F(x - t)) meets at most CD cells. Bézout on the wall. Recursion
  (3.10): E(Y) <= C Lambda D^2 N^2 + C D^2 Σ_i E(X_i), then induction.
- The paraboloid's N^2 log N (Pach–Sharir) is cited. No sphere analogue is discussed, and there is no
  lower-bound example on the sphere.
Consequences for SSW:
(a) [PROOF modulo this LIT] Cayley-SSW holds unconditionally once t >= C_eps n^(1/3 + eps).
    Proof: Sum F <= |W| E(D)/K <= |W| C_eps (Lambda t)^(2+eps) / K, and K = t^3/(1024 n).
    So it suffices that C_eps Lambda^(2+eps) 2^29 t^eps n <= t^3, which holds for
    t >= C' n^(1/3 + eps). In the Cayley model the gap to SSW's t (n^(1/3) loglog n) is therefore
    only n^eps, compared with n^(2/27) in the general model (T3).
(b) CORRECTION to candidate 2. "T3 matches the state of the art (Mudgal)" is OUTDATED for the
    homogeneous/Cayley case: the energy is now N^(2+eps). T3's exponent is what point–circle
    incidences give; the general model is still stuck at T3.
    Why Jing–Wu does not transfer to the general model [PROOF-sketch]: their second crossing uses the
    identity Σ_{i,j} Σ_t d_ij(t)^2 = Σ_u (Σ_i d_i(u))^2, i.e. translation invariance of additive
    quadruples on ONE surface. For light 4-cycles across different spheres, the bipartite counts
    C4(P_i, P_j) have no such identity, so the recursion does not close.
(c) [PROOF-sketch] Why the method cannot reach (loglog)^3. Per level the recursion loses a factor
    C·alpha that does not depend on D (from C D^2 Σ_i E(X_i) <= C alpha A N^2 when E(X_i) <= A|X_i|^2).
    The wall term costs D^2 N^2. Over log N/(2 log D) levels this is N^eps, and a single big level
    (D = N^delta) costs N^(2 delta). A Markov-level (popular sums) version of the recursion loses the
    same factor C D per level in the threshold. So Jing–Wu gives N^eps but not polyloglog. SSW's
    precision would need a crossing constant essentially 1, or a different (arithmetic or
    rigidity) idea.

[PROOF] Prop 3.5 (density forces large 3-fold energy, Cayley model).
Let E_3(D) = #{d1+d2+d3 = d1'+d2'+d3'}. In the Cayley model every w in W has >= t/2 neighbours in W,
all in directions from D, so there are >= (t/2)^3 three-step walks from w, all ending in W.
- The pair (w, D-sequence) determines the walk, so pairs of walks from w with the same endpoint inject
  into the solutions counted by E_3(D).
- Cauchy–Schwarz over endpoints (|W| <= n) gives E_3(D) >= (t/2)^6/n = t^6/(64 n).
- With |D| <= Lambda t: E_3(D) >= (t^3/(64 n Lambda^3)) |D|^3 = (c^3 (loglog n)^3/(64 Lambda^3)) |D|^3.
- So in the Cayley model the density hypothesis says exactly that D has 3-fold energy at least
  c^3 (loglog)^3 times the trivial |D|^3.
- [LIT: Gauss–Siegel, r_3(m) about sqrt(m) L(1,chi_{-m}), with L(1,chi) <~ loglog m under GRH]
  The lattice sphere S_m has E_3 about N^3 L(1,chi)^3: its triple sums fill about m^(3/2) lattice
  points. The Erdős construction's loglog is exactly this L(1,chi), and SSW's (loglog)^3 precision is
  its cube.

[PROOF] Prop 3.6 (E_2 <= sqrt(N E_3), via Bohr means).
- Let f(xi) = Σ_{a in A} e(a·xi) on R^3, and let M be the mean over the cube [-T,T]^3 as T -> inf.
  Then M(|f|^(2j)) = E_j(A) exactly, because non-zero frequencies average out.
- Cauchy–Schwarz for the positive functional M: M(|f|^4) <= M(|f|^2)^(1/2) M(|f|^6)^(1/2).
- Hence E_2(A) <= (N E_3(A))^(1/2).
Consequences:
- A sharp 3-fold bound E_3(A) <= C N^3 (loglog N)^3 for all A ⊂ S^2 would give BOTH
  (i) the Cayley case of the main theorem directly, since by 3.5 it is impossible for large c, and
  (ii) E_2 <= C^(1/2) N^2 (loglog)^(3/2), hence Cayley-SSW.
- So in the Cayley model SSW is a consequence of what a direct proof would need anyway.
- The SSW route needs only the L^4 (E_2) statement, which has slack: its conjectured truth is O(N^2),
  with no arithmetic loglog. The direct route needs the L^6 (E_3) statement, which is arithmetically
  sharp (the lattice attains (loglog)^3). This is a structural reason the planner's split is sensible:
  SSW moves the problem from the arithmetic-sharp L^6 level to the slack L^4 level.
- The two directions of Prop 3.5 point opposite ways: density gives a LOWER bound on E_3, while SSW
  needs an UPPER bound on E_2. Together with Young's inequality (E_3 <= N^2 E_2) this yields no
  contradiction, as the lattice shows.

[PROOF, partial; negative] Latitude–longitude product sets A = {p(h_i, theta_j)}, with L heights and M
angles (N = LM).
- Height patterns with {h_a,h_c} = {h_b,h_d}: a given chord vector fixes the other chord up to 2
  choices, so these contribute O(N^2).
- Non-trivial height quadruples (at most E(H) <= L^3): two circles meet in at most 2 points, giving
  at most 2 M^2 each, i.e. a total of 2 N^2 L.
- Fixing the angles instead: the solution curve meets H^4 in at most C L points, giving C N^2 M^2/L.
- The minimum is N^(5/2) for L = M. Not good enough. For regular (AP) grids the linear independence
  of the sqrt(1 - h^2) over cyclotomic fields suggests O(N^2), but I did not complete this.

--- Posted 2026-12-23 (user approved): note 7316 = L1–L5 above. More attempts follow. ---

[FAILED, caught on self-check] Hemisphere-chart idea. For A in the upper hemisphere with planar
projection X, I first claimed that sphere rectangles correspond to planar rectangles in X that have a
side parallel to the line from 0 to the centre, which would give N^2 log N via Pach–Sharir. WRONG: the
projection of a sphere rectangle is only a parallelogram. Its two projected diagonals need not be
equal, because the z-differences differ. The condition is one equation
f(|m+u|^2) + f(|m-u|^2) = f(|m+v|^2) + f(|m-v|^2) with f(r) = sqrt(1 - r), not two. For the
paraboloid (f linear) it does become "rectangle", which is why the paraboloid has N^2 log N and the
sphere does not reduce to it.

[PROOF modulo Jing–Wu's lemmas] Scale-dependent partition degree gives a subpolynomial loss.
- Jing–Wu's recursion (3.12) reads E(X) <= C Lambda D^2 N^2 + C alpha D^4 sup_{|X'| <= alpha N/D^2} E(X'),
  with C and alpha independent of D (crossing numbers <= C D; Guth–Katz cells: <= alpha D^2 cells
  of <= alpha N/D^2 points).
- Put A(N) = sup_{|X| <= N} E(X)/N^2. Then A(N) <= C D^2 + kappa A(alpha N/D^2) with
  kappa = C alpha^3, for any admissible D.
- Choose D^2 = exp(sqrt(log N_j)) at each step. log N drops by about sqrt(log N) per step, so there
  are about 2 sqrt(log N) steps, and A(N) <= C kappa^(2 sqrt(log N)) e^(sqrt(log N)).
- So E(A) <= N^2 exp(C' sqrt(log N)) on S^2.
- Consequence: Cayley-SSW holds once K >= 2^19 Lambda^2 exp(C' sqrt(log n)), i.e. for
  t >= n^(1/3) exp(C'' sqrt(log n)). This improves L3's n^eps.
- Limit of the method: since kappa > 1 does not depend on D, the output is at least
  min_D D^2 kappa^(log N/log D^2) = exp(2 sqrt(log kappa · log N)). This route can never reach
  polylog, let alone (loglog)^3. A sharp bound needs a non-inductive (Szemerédi–Trotter-type)
  argument, and for circles that is exactly the missing incidence bound.
- The Markov-level (popular differences) version does not help: Jing–Wu's second crossing uses the
  swap identity Σ_{i,j} Σ_t d_ij(t)^2 = Σ_u (Σ_i d_i(u))^2, which has no analogue for threshold counts.

[LIT] Bourgain–Rudnick–Sarnak, "Spatial statistics for lattice points on the sphere I"
(arXiv 1606.05880), ar5iv text checked: it has NO additive-energy statement. Nearest result: Prop 2.3,
A(n,t) = #{(x,y) in S_n^2 : x·y = t} <<_eps gcd(n,t)^(1/2) n^eps (unconditional). This does not give
(loglog)^3 precision for E(S_n) either.

[PROOF] Stereographic form of the rectangles through a fixed diagonal. Project from a ∈ A to the
plane (a -> infinity), with P = A* and p = a'*.
- The half-turn about the axis a + a' becomes the Möbius involution M(z) = p + kappa/(z - p), with
  kappa = (1 + |p|^2) p^2/|p|^2. Computation: its fixed points are w and -1/conj(w), the images of the
  axis ends. Then p = (|w|^2 - 1)/(2 conj w), and |kappa| - |p|^2 = 1.
- M preserves exactly one line through p: l_p, the line through p perpendicular to Op.
- So #rectangles with diagonal {a, a'} = #{(q, q') in (P ∩ l_p)^2 on opposite sides of p with
  |pq|·|pq'| = 1 + |p|^2}. In words: q and q' are swapped by a fixed anti-inversion on l_p.
- Summing over p: rectangles at a <= I(P, {l_p}) <= N^(4/3) (Szemerédi–Trotter), so E <~ N^(7/3).
  This is the right-angle bound again; I see no way to use the involution to beat Szemerédi–Trotter.
  Recorded as a clean planar model of the problem: points P, one line l_p per point, and a fixed
  involution on each line.

--- Candidate 2 reattempt (2026-12-23) --- See draft-candidate2-T3.md.
- T3 re-verified line by line.
- Partitioning per y LOSES D^(1/2) [PROOF-sketch].
- The global Sharir–Sheffer–Zahl 3-D bound needs r >~ n^(4/15), worse than T3.
- No point–circle improvement beyond Marcus–Tardos found (search 2026-12-23).
- Conclusion: T3 is the per-sphere limit. Post-ready text is in the draft; NOT posted yet.

--- Choice 2026-12-23: candidate 3 over 2 (user asked which, then "don't stop, don't give up") ---
Reason: candidate 2 is provably at the per-sphere limit. The only way forward is cross-sphere structure,
and the Cayley model is the cleanest such structure (one D shared by all spheres). Its gap is
subpolynomial: exp(C sqrt(log n)) against n^(2/27).

[PROOF] Lemma 3.7 (coaxial-circle sets: energy controlled by the heights).
Let A ⊂ S^2 lie on circles with a common axis omega, at heights h in H with n_h points at height h,
and N = Σ n_h. Then
  E(A) <= 2N^2 + 2 E_w(H; sqrt n),  where E_w(H; g) = Σ_{h1 - h2 = h3 - h4} g(h1) g(h2) g(h3) g(h4).
Proof. Use the difference form E = Σ_w r(w)^2, with w_z = Delta.
- r(w) = Σ_{p in P_Delta} r_p(w), where P_Delta = {(h,h') : h - h' = Delta} and
  r_p(w) = #{(x,y) in A_h × A_h' : x - y = w}.
- For p, q in P_Delta and a pair (x,y) in p, the matching (x',y') in q with x' - y' = x - y has x' on
  circle_g ∩ (circle_g' + w). These are two coplanar circles, so there are at most 2 choices, unless
  the circles coincide.
- Coincidence needs rho_g = rho_g' and w horizontal-free (w = (0,0,2g)), which forces p = q = (g,-g).
  Those vertical w contribute at most Σ n_g^2 <= N^2.
- Hence Σ_w r_p r_q <= 2 min(|p|,|q|) <= 2 sqrt(|p||q|), with |p| = n_h n_h'.
- w = 0 contributes N^2. Summing,
  E <= 2N^2 + 2 Σ_Delta (Σ_{h-h'=Delta} sqrt(n_h n_h'))^2 = 2N^2 + 2 E_w. QED.
Corollaries:
- Sidon heights (all differences distinct): E_w <= 2N^2, so E(A) <= 6N^2 for ANY number of circles
  and ANY angular sets.
- In general E_w <= N (Σ_h sqrt n_h)^2 <= L N^2. This recovers the few-circles bound.
- Moral: on coaxial sets, large sphere energy needs additively structured heights. The lattice
  sphere has AP heights in every rational direction, so the lemma is lossy there (it gives about
  N^3/L(1,chi)).
- Across latitude pairs with equal Delta, matching chords means solving the four-bar-linkage
  relation rho1 e^{i a} - rho2 e^{i b} = rho3 e^{i c} - rho4 e^{i d}, whose configuration space mod
  rotation is an elliptic curve. An Elekes–Szabó-type statement for it would bound the cross terms.
  [INSTINCT, not pursued yet.]

[PROOF] Remark 3.8 (SSW failure in the Cayley model pushes E_3 up by a further square).
By Hölder on Bohr means, E_2^2 <= N E_3. If Cayley-SSW fails then E_2(D) >= eps K N^2 with
K about c^3 (loglog)^3/1024, so E_3(D) >= eps^2 K^2 N^3, i.e. order c^6 (loglog)^6 N^3. That is far
above the lattice value N^3 L(1,chi)^3 <= N^3 (C loglog)^3 (GRH). So "the lattice sphere is
3-energy-extremal" would refute SSW failure. (Same content as Prop 3.6, in quantitative form.)

[PROOF modulo LIT: uniform bound for torsion points on curves, Beukers–Smyth 2002 (a plane curve of
degree d not containing a torsion coset has <= 22 d^2 torsion points); equivalently Lang /
Ihara–Serre–Tate with uniformity]
Lemma 3.9 (coaxial sets with rational-rotation angles). Let A be coaxial as in 3.7. Assume that on
each latitude the angular positions lie in one coset phi_h + 2 pi Q. Rotations may differ between
latitudes, and the denominators are arbitrary.
Then E(A) <= C N^2 + C E_w(H; n^(1/4)). For n_h = M on every latitude this is E(A) <= C N^2 (1 + L/M).
Proof.
- As in 3.7 we need, for latitude pairs p = (h,h'), q = (g,g') with the same Delta, the number of
  (x,y,x',y') with x - y = x' - y'. The z-parts match automatically. The xy-parts give
    rho_h e^{i a} - rho_h' e^{i b} = rho_g e^{i c} - rho_g' e^{i d}.
- Divide by e^{i a} and put X = e^{i(b-a)}, Y = e^{i(c-a)}, Z = e^{i(d-a)}. These are torsion points
  times fixed unit constants. Together with the complex-conjugate equation (|X| = 1 means
  conj X = 1/X), (X,Y,Z) lies on a curve V of bounded degree in G_m^3. Eliminating Z gives a plane
  curve of degree <= 4.
- Torsion cosets in V: substituting (zeta_1 t^a, zeta_2 t^b, zeta_3 t^c) into the linear relation
  forces the four terms to cancel in pairs with equal moduli, i.e. equal radii, i.e. heights equal
  up to sign. With h - h' = g - g' this happens only for q = p, q = (-h', -h) (central-mirror
  partner), or sporadic cases with a zero height: O(1) special partners per p, each costing at most
  2 min(|p|,|q|). Total O(N^2).
- Otherwise V has at most C torsion points (uniform). So each quadruple is fixed by x (or by any one
  of its points) up to C choices, giving <= C min(n_h, n_h', n_g, n_g') <= C (n_h n_h' n_g n_g')^(1/4).
  Summing over p, q in P_Delta gives C E_w(H; n^(1/4)). QED.
Comparison:
- Lemma 3.7 has E_w(H; n^(1/2)) and needs no arithmetic.
- Lemma 3.9 gains a factor M per pair of latitude pairs. "Spherical roots-of-unity grids" with
  arbitrary heights and L <= M latitudes have E = O(N^2).
Limits:
- The lattice sphere's latitudes carry Gaussian-integer angles, which are NOT rational rotations.
  The analogue there (Evertse–Schlickewei–Schmidt for finite-rank groups) has bounds exponential in
  the rank, which is about omega(m) here, so it is no better than the divisor bound. The lattice
  stays out of reach at (loglog)^3.
- Cayley-SSW corollary: if D is a rational-rotation coaxial set with L <= C0 (loglog)^3 M latitudes,
  then SSW holds.

### Integer-sphere (lattice Cayley) attack, 2026-12-23 (user: "try further, don't stop")
S_m = {x in Z^3 : |x|^2 = m}, N = |S_m|, m admissible. Goal: E(S_m) <= C N^2 (loglog m)^3, or better.

[PROOF] (I1) Exact decomposition.
- For s != 0, r(s) = |S_m ∩ C_s| and r(s) is even (x <-> s - x stays in Z^3).
- E(S_m) = N^2 (s = 0) + Σ_{s != 0} r(s) + Σ_{s != 0} r(s)(r(s) - 1). The last sum counts z = y
  (giving N^2) plus T'.
- So E(S_m) = 3N^2 + T' + O(N), where T' = #{(x,y,z) ∈ S_m^3 distinct : (z - x)·(z - y) = 0,
  x + y != 0}, i.e. non-degenerate right angles, i.e. 4 × the proper rectangles.

[PROOF] (I2) Rectangles as representations of ternary forms (Gram / Siegel form). Write the
rectangle as z, z + a, z + a + b, z + b with a ⊥ b.
- Then |a|^2 = 2A, |b|^2 = 2B, a·z = -A, b·z = -B, |z|^2 = m.
- So the 3x3 matrix M = [a b z] in M_3(Z) has M^T M = G_{A,B} = [[2A,0,-A],[0,2B,-B],[-A,-B,m]],
  with det G = 2AB(2m - A - B) = D^2. The degenerate case det = 0 is exactly the great-circle case
  s = 0, excluded.
- Hence T' = Σ_{(A,B,C) ∈ Sq(2m)} r(I_3, G_{A,B}), where
  Sq(M) = {(A,B,C) ∈ Z_{>0}^3 : A + B + C = M, 2ABC is a square}.
- I_3 has class number one, so Siegel's formula is EXACT:
  r(I_3, G) = c ∏_p alpha_p(I_3, G)/sqrt(det G), which is <= C^(omega(D)) (a bounded local factor at
  each p | 2D).
- So T' <~ Σ_{Sq(2m)} C^(omega(D)), and everything hinges on #Sq(2m).

[INSTINCT, three independent heuristics that agree] T' is about m^(1/2 + o(1)), i.e.
E(S_m) = 3N^2 + O(N^(1+o(1))).
(a) Random model on (z, a, b): Σ over orthogonal pairs (u, v) of 2/(|u||v| sqrt(m)), which is
    about C sqrt(m).
(b) Circle-method count for the variety {|z|^2 = m, |a|^2 + 2a·z = 0, |b|^2 + 2b·z = 0, a·b = 0}:
    9 variables, 4 quadrics, height sqrt(m), giving m^(9/2)/m^4 = m^(1/2).
(c) #Sq(M) is about sqrt(M) log M: for A = a1 alpha^2 the conic in B carries about 1/sqrt(a1)
    points on average.
Consequence (still a heuristic): for D ⊆ S_m of positive density (|D| >= delta N),
P_K(D) <= T'/(K - 2) + N = o(N^2). So the lattice Cayley case satisfies SSW for EVERY K >= 3, with
a margin of N^(1 - o(1)). The (loglog)^3 precision is irrelevant here: rich circles of S_m are
simply rare.

[PROOF of the barrier] What elementary bounds give, and why they stall at m^(1+eps), i.e. no better
than Mudgal's Lemma 4.1:
- Fix A: B must satisfy 2D^2 + A y^2 = A (2m - A)^2 (y = 2B - M'), a conic, so <= C tau(·) points.
  Summing over A gives #Sq <~ m^(1+eps).
- The kappa-parametrisation A = e2 e3 u^2, B = e1 e3 v^2, C = e1 e2 w^2 (pairwise coprime squarefree
  e_i) turns the count into Σ_e r_{T_e}(2m) for the ternary forms
  T_e = e2 e3 X^2 + e1 e3 Y^2 + e1 e2 Z^2.
  - Fixing a variable and using congruences leaves Σ_{(e1,e2,w)} Σ_{e3 | n} r_{e2 X^2 + e1 Y^2}(n/e3)
    with n = 2m - e1 e2 w^2.
  - The candidate tuples already number about m log m. The saving must come from the binary forms
    representing n/e3 with "probability" about 1/sqrt(e1 e2).
  - Pointwise divisor bounds cannot see this.
- What is NEEDED (precise analytic input) is either of:
  (N1) Σ_{e3 | n, (e1,e2,w)} r_{e2 X^2 + e1 Y^2}(n/e3) <~ m^(1 - delta); or
  (N2) a uniform ternary bound r_T(M) <~ M^(1/2+eps)/sqrt(det T) + (a term summable over the
       family), uniform in det T up to about M^2.
  Siegel's main term has exactly the right size. The obstacle is the cusp-form / non-principal
  class-character part, uniformly in the discriminant (Duke–Schulze-Pillot-type bounds carry
  det^C). GRH (available in the cluster) controls class-group L-functions on intervals, but here
  the arguments run over polynomial and divisor sequences, so it does not apply directly.
- So the integer-sphere case is "true with a power to spare, but needs a uniform-in-discriminant
  average of binary or ternary representation numbers".

[REMARK] Even a full proof here covers only D of positive density in S_m. Sparse D ⊆ S_m (|D| = o(N))
can concentrate on the rare rich circles, and E(D)/|D|^2 for such D is controlled only by the max
circle count (about m^(o(1))). Whether lattice-Cayley configurations with large c could use sparse D
is tied to the main problem for lattice sets, which is open.

[CORRECTION to (I2)] The claim "r(I_3, G) <= C^(omega(D))" is FALSE in general.
- Counterexample: G = p^2 I_3 (D = p^3) has r(I_3, G) of about p, i.e. D^(1/3) (orthogonal frames
  of norm-p^2 vectors).
- So route (I2) as written is unreliable. It is superseded by (I3) below, which uses binary (not
  ternary) representation numbers.

=== (I3) Theorem [PROOF mod LIT (G')] ===
For squarefree m: T'_prop(S_m) <<_eps m^(5/6+eps). Hence, for every A ⊆ S_m,
  E(A) <= 3|A|^2 + O_eps(m^(5/6+eps)),
so E(A) <= 4|A|^2 whenever |A| >= m^(5/12+eps) (N = |S_m| = m^(1/2+o(1))).

Setup. Proper quadruples x + y = x' + y' = b != 0 in S_m with {x',y'} != {x,y}.
- Put a = x - y, a' = x' - y'. Then a, a' ⊥ b, |a|^2 = |a'|^2 = R := 4m - |b|^2, and a' != ±a.
- Write b = t b0 with b0 primitive, h := |b0|^2, so R = 4m - t^2 h.
- Then T'_prop <= #{(a, a', b) : a, a' ∈ b^⊥ ∩ S_R, a ∦ a'}. (Here a ∦ a' since a' != ±a and
  |a| = |a'|.)

Step 1 [PROOF] Pair injection. For a ∦ a' in b^⊥ with |a| = |a'| = sqrt(R):
- a × a' = s b0 with s ∈ Z \ {0}; put u = a·a'. Then u^2 + h s^2 = R^2.
- Given a, the pair (u, s) determines a' = (u/R) a + (s/R)(b0 × a).
  [Check: a × (b0 × a) = R b0 - (a·b0) a = R b0.]
- Hence T'_prop <= #{(a, b0, t, u, s) : a ∈ S_R ∩ b0^⊥, b0 ∈ S_h primitive, t >= 1,
  R = 4m - t^2 h >= 1, s != 0, u^2 + h s^2 = R^2}.

Step 2 [PROOF] Elementary counts.
- (i) For fixed (R, h): #{(u, s) : u^2 + h s^2 = R^2} <= 6 tau(R^2) << m^eps.
  [Elements of norm R^2 in Z[sqrt(-h)] ⊂ O_K; there are <= tau(n) ideals of norm n.]
- (ii) For fixed (s, t) with s != 0: #{h >= 1 : (4m - t^2 h)^2 - h s^2 = square} << m^eps.
  [Complete the square: (2t^4 h - 8mt^2 - s^2)^2 - (2t^2 y)^2 = s^2 (16 m t^2 + s^2) != 0, then use
  the divisor bound.]

Step 3 (G') [PROOF mod LIT] For R, h >= 1 with gcd(R, h) of bounded square part:
  #{(a, b0) ∈ S_R × S_h : a·b0 = 0} = r(I_3, diag(R, h)) <<_eps (Rh)^eps.
- Proof sketch.
  - Reduce imprimitive representations to integral superlattices of diag(R, h). When gcd(R, h) has
    bounded square part there are <= tau(Rh)^O(1) of these (unique superlattice per p-level when
    p ∤ gcd).
  - For primitive representations: I_3 is alone in its genus, so by Siegel r*(I_3, f) is a genus
    invariant. Summing over the genus gives r*(I_3, f) · #classes(genus) <= r_3(Rh)·O(1), and
    #classes = h(-4d)/2^(t-1) >>_eps d^(1/2 - eps) 2^(-omega(d)) (Siegel). This is equivalent to
    Gauss–Venkov: c ↦ [c^⊥] is equidistributed on a genus.
- Not usable without the gcd hypothesis: for R = h = p^(2k) the count is about p^k.
- In our sum, gcd(R, h) = gcd(4m, h), which has bounded square part when m is squarefree.

Step 4 [PROOF given (G')] Split at h = H0.
- Small h (h <= H0): fix (t, h). By (i) and (G') each pair contributes << m^(2 eps).
  #{(t, h)} <= Σ_(h <= H0) 2 sqrt(m/h) <= 4 sqrt(m H0). Contribution << m^(1/2+eps) H0^(1/2).
- Large h (h > H0): |s| <= R/sqrt(h) < 4m/sqrt(H0) and t < 2 sqrt(m/H0). Fix (s, t): by (ii) there
  are << m^eps values of h, then u = ±y, then (G') gives << m^eps pairs (a, b0).
  Contribution << m^(3/2+eps)/H0.
- Choose H0 = m^(2/3): T'_prop << m^(5/6+eps). QED.
- Sanity: heuristic truth is m^(1/2+o(1)) (three independent heuristics above). Per dyadic h-range
  the expected count is about sqrt(m), and the bound loses the averaging in two variables.

Consequences.
(a) LATTICE CAYLEY SSW [PROOF mod (G')]. Let D ⊆ m^(-1/2) S_m, m squarefree, |D| >= m^(5/12+eps).
    - Then E(D) <= 4|D|^2, so #{(d1, d2) : r(d2 - d1) > K} <= 4|D|^2/K.
    - So Σ F <= |W| 4 Λ^2 t^2/K <= |W| t^2/2^19 as soon as K = c^3 (loglog n)^3/1024 >= 2^21 Λ^2,
      true for large n.
    - Equivalently, SSW holds in every lattice Cayley configuration with m <= |D|^(12/5 - eps).
    - The (loglog)^3 margin is not needed: rich circles of S_m are a power-sparse set of pairs.
(b) Not covered: sparse D ⊆ S_m (m > |D|^(12/5)). These are as general as arbitrary sphere sets of
    rational points.
(c) Improving 5/6 needs averaging, over t (or h), of "R_t^2 has a nontrivial representation by
    x^2 + h y^2", i.e. class-group equidistribution of ideals of norm R_t^2 in Cl(-4h). Duke /
    sub-convexity (or GRH, available in the cluster) are the natural tools. This would push the
    density threshold from m^(-1/12) toward m^(-1/4).
(d) Literature check (search 2026-12-23) found no stated asymptotic E(S_m) = 3N^2 + o(N^2). Mudgal
    only states << m^eps N^2. The earlier vague "Bourgain–Rudnick N^(7/4)" memory is still
    unconfirmed. The (I3) bound N^(5/3+eps) may be new or may be folklore — CHECK before claiming
    novelty.

[(G') re-proof, cleaner and EFFECTIVE; replaces the class-number sketch above, which was lossy by
the factor gcd(R,h)]
- Primitive representations. X ∈ M_{3x2}(Z) with X^T X = f and X Z^2 primitive.
  - gen(I_3) = {I_3}, so Siegel's formula for primitive representations is exact:
    r*(I_3, f) = c ∏_p alpha*_p(I_3, f), with no det-power since (n - m - 1)/2 = 0.
  - Good primes p ∤ 2d: alpha*_p = 1 + O(1/p) with a character sign, so the product is << log d.
  - Primes p | d, p odd: primitive X mod p has rank 2. Then dX ↦ X^T dX + dX^T X is onto Sym_2(F_p),
    so Hensel gives alpha*_p = #{X mod p : rank 2, X^T X = f mod p}/p^3 <= C.
  - If f ≡ 0 mod p, then alpha*_p = 0: a nondegenerate ternary over F_p has no isotropic 2-plane.
  - p = 2: bounded likewise.
  - Hence r*(I_3, f) << C^(omega(d)) log d << d^eps for ALL binary f.
- Imprimitive representations ↔ integral superlattices f' ⊃ f, i.e. subgroups of f^#/Z^2 that are
  isotropic for the discriminant form, counted with r*(I_3, f').
  - If gcd(R, h) has bounded square part, each p contributes <= C (v_p(d) + 1)^2 such lattices.
    (For p ∥ gcd: at most 2 isotropic lines. For p ∤ gcd: a chain.)
  - For R = h = p^(2k) there are about p^k, matching the counterexample.
- So (G') holds with an effective constant. No Siegel class-number lower bound is needed.
- Status: [PROOF mod LIT: Siegel's mass formula (primitive version) for the one-class genus I_3].

[FAILED improvement of (I3): 5/6 -> 7/10]
- By the genus argument, T' <<_eps m^eps Q(m), where
  Q(m) := #{(t, h, u, s) : t, h >= 1, s != 0, u^2 + h s^2 = (4m - t^2 h)^2}.
- Rational parametrisation: u = lam (p^2 - h q^2), s = 2 lam p q, R = lam (p^2 + h q^2). This gives
  lam p^2 + h t^2 + lam h q^2 = 4m and the identity (lam q^2 + t^2)(h q^2 + p^2) = 4m q^2 + p^2 t^2.
- With lam an INTEGER, fixing (lam, p) costs sqrt(m A) per box (A ~ lam), fixing (p, q, t) costs
  m^(3/2)/(A B), and the two give Q << m^(7/10+eps).
- BUT lam = g^2/(2 beta) (beta = R + u, g = gcd(beta, s)) is only RATIONAL, with denominator
  nu | 2 gcd(p^2, h). In the variables (g, p, q, h, t, nu) the available "fix variables, then use the
  divisor bound" methods are (h,t), (p,q,t), (s,t), beta, (mu, p), (mu, h'', t, q). They all have
  cost >= m^(5/6) on the box
    g = m^(1/3), p = m^(2/3), q = m^(1/3), h = m^(2/3), t = m^(1/6), nu = m^(1/2).
- So 5/6 is the natural barrier of elementary fix-and-factor counting (LP check done by hand).
- Beating it needs averaging of "R_t^2 has a nontrivial principal ideal of norm R_t^2 in Z[sqrt(-h)]"
  over t or h, i.e. class-group equidistribution across discriminants.

[FAILED second improvement attempt] Count by the content t of b = x + y.
- A generalised (G''): r(I_3, f) << m^eps for every binary f whose content has bounded square part.
  A primitive Gram matrix has cyclic discriminant group, so there are <= tau(d) superlattices.
- This gives #{(x, y) ∈ S_m^2 : t | x + y != 0} << m^(1+eps)/t^2 (sum over c0 ∈ S_h and j;
  Σ_(h <= 4m/t^2) sqrt(m/h)/t << m/t^2).
- But per dyadic block t ~ T that is m/T, the same as method A (#(t,h) = T · m/T^2). The
  pair count really is m/T, and the gain must come from k - 2 = 0 for most pairs.
- So we are stuck at 5/6 again.
- What is needed in the box (T, H) = (m^(1/6), m^(2/3)): on average over s <= m^(2/3), divisors of
  s^2(s^2 + 16 m t^2) near the square root, lying in a fixed class mod 2t^4 (about m^(2/3)).
  This is beyond Hooley-type ranges.

[REMARK, general m = f^2 m1 with m1 squarefree]
- (G') loses the factor g2(h) <= 2f from p^2 | gcd(4m, h).
- The small-h part is still << tau(f) sqrt(m H0). The large-h part is << f m^(3/2+eps)/H0.
- So T' << f^(1/3) m^(5/6+eps): useful only while f <= m^(1/2 - delta).
- Perfect-square m (rational points with denominator sqrt(m)) need a separate treatment, e.g.
  splitting S_m = ∪_(e | f) e S^prim_(m/e^2).

=== Session 2026-12-23 (later): ERH / ATG question from the user, plus the open items ===

[ANALYSIS] Would ERH for Dedekind zeta functions break the 5/6 barrier? Verdict: NO, not directly.
- First, the barrier is not an artefact of the parametrisation. Write R - u = e h1 x^2,
  R + u = e h2 y^2, h = h1 h2 (bounded multiplicity). Then
    Q(m) ≈ #{e h1 x^2 + e h2 y^2 + 2 h1 h2 t^2 = 8m}, with the identity
    (2 h1 t^2 + e y^2)(2 h2 t^2 + e x^2) = 16 m t^2 + s^2.
  Five fix-and-factor methods are available: (h1,h2,t), (e,h1,x), (e,h2,y), (e,x,y,t), (s,t).
- The LP optimum of these methods is EXACTLY 5/6 (hand check: c <= (1+σ)/2 and c <= 3/2 - σ force
  c <= 5/6). It is attained at the fully symmetric box
    e, h1, h2 ~ m^(1/3),   x, y, t ~ m^(1/6).
  This is the same bad box as before, in new coordinates. Expected count there is about m^(1/2);
  every method pays about m^(5/6).
- In that box the needed input is any one of:
  (a) cancellation of class-group (Hecke) characters psi of Q(sqrt(-h)) at the SPARSE polynomial
      sequence of norms (4m - t^2 h)^2, t ≲ (level)^(1/4);
  (b) divisors of s^2(s^2 + 16 m t^2) in a fixed class mod 2t^2, on average over s ≲ q^2;
  (c) equidistribution of points of the ternary quadric q_{XYZ}(A,B,C) = 8m in a box of side about
      N^(1/3), on average over the family (X, Y, Z).
- ERH (Dedekind / Hecke, via the explicit formula) gives cancellation over PRIME IDEALS in norm
  intervals longer than (log disc)^(2+eps) (Lagarias–Odlyzko Chebotarev, or the short-interval
  Chebotarev in the ERH preprint's Appendix). Inputs (a)–(c) are about polynomial sequences and
  roots of quadratic congruences. Those are spectral / Kloosterman problems
  (Duke–Friedlander–Iwaniec, Kuznetsov, delta method). GRH/ERH neither implies nor replaces them.
  The bad box also has no prime variable at all.
- Partial uses that DO work, though they are not needed: ERH makes the constants effective
  (Siegel → GRH), and makes "primes of the form X^2 + h Y^2 up to x >= h^(1+eps) are
  equidistributed in Cl(-4h)" true, which only matters if R_t ranged over an interval of primes.

[ANALYSIS] Can the ATG framework (tensor geometry / Stepanov over Z) help? Verdict: NO, for the
listed reasons (see notes/arithmetic-tensor-geometry/insights.md §2 checklist).
- Item 1: a uniform Frobenius congruence over the counted primes. We count integer points on a
  variety, not primes.
  - The Z-analogue of Stepanov for integer points is the determinant method (Bombieri–Pila /
    Heath-Brown p-adic). Its "one determinant at all primes + product formula" is exactly ATG §3.
  - But determinant methods give dimension-growth bounds (about volume/side^2). In our very
    lopsided box (volume m^(3/2), expected m^(1/2)) that is about m^(7/6), worse than 5/6.
- Item 2: a sharp main term and an explicit formula to convert failure into an excess. There is
  no explicit formula for Q(m).
- Items 3–4 (an auxiliary prime with free digits, planar placement): nothing to attach them to.
- [INSTINCT, not pursued] The one ATG idea that could matter is the "tensor product formula
  detects congruences between rows". The superlattice / imprimitivity counting in (G') IS such a
  row-congruence phenomenon, but the classical Smith-normal-form count already handles it.

[PROOF mod (G''')] Squarefree hypothesis REMOVED: T'_prop(S_m) <<_eps m^(5/6+eps) for ALL m.
- (G''') r(I_3, diag(R, h)) << m^eps · sq(gcd(R, h)), where sq(n) = max{e : e^2 | n}.
  - Primitive part << m^eps as before.
  - Integral superlattices ↔ isotropic subgroups of Z/R ⊕ Z/h. At p with
    min(v_p R, v_p h) = 2k (or 2k + 1) they number << (v+1)^2 p^k: the subgroups of the
    p^k-torsion of a (Z/p^(2k))^2 piece, plus O(k) isotropic cyclic ones.
    Sanity check: R = h = p^(2k) gives about p^k, matching the earlier counterexample.
- Classify h by e := sq(gcd(4m, h)), so e^2 | h (recall gcd(R, h) = gcd(4m, h)).
  - Method A on h ~ H with e^2 | h: e · (H/e^2) · sqrt(m/H) = sqrt(m H)/e.
  - Method B (fix (s, t)): e · m^(3/2)/H.
  - min over the two is <= m^(5/6) e^(-1/3) (balance at H = e^(4/3) m^(2/3)).
  - Summing over e | 2f and dyadic H: T' << tau(m) m^(5/6+eps).
- Consequence: lattice Cayley SSW for ANY m, including perfect squares m = L^2, i.e. RATIONAL
  unit-distance configurations in Q^3. Rational D with common denominator L and
  |D| >= L^(5/6+eps) (|S_(L^2)| = L^(1+o(1))) satisfies E(D) <= 4|D|^2, so SSW holds.

[PARTIAL, sparse D ⊆ S_m (|D| < m^(5/12))]
- [PROOF] E(D) - 3|D|^2 <= T'(D) <= Σ_(z ∈ D) T'_z(D), where
  T'_z(D) = #{(x, y) ∈ D^2 : (x - z)·(y - z) = 0, nondegenerate}, the rectangles with vertex z.
- [PROOF] Σ_(z ∈ S_m) T'_z(S_m) ≈ T'(S_m) << m^(5/6+eps), so the AVERAGE over z of T'_z(S_m) is
  << m^(1/3+eps).
- The trivial pointwise bound is T'_z <= N m^eps = m^(1/2+eps): fix x, then y lies on a plane
  section.
- Conditional upgrade: if max_z T'_z(S_m) << m^(1/3+eps) (a "pointed" rectangle bound), then
  T'(D) <= |D| m^(1/3+eps), and E(D) <= 4|D|^2 for |D| >= m^(1/3+eps). The threshold would
  improve from 5/12 to 1/3.
- Obstacle: different z ∈ S_m are related only by Hecke / quaternion rotations, not by
  automorphisms of Z^3, so we cannot average for fixed z. Pointwise T'_z needs equidistribution
  around a fixed point (Linnik-type, small caps) — again spectral.
- Below about m^(1/3), D can sit on few rich circles. Lemma 3.3 (few circles: E <= (3M+2)|D|^2)
  then handles the extreme case. The intermediate case is the general problem for rational points.

[LIT] NOVELTY CHECK DONE (2026-12-23). Prior art: Benatar–Maffucci, arXiv 1708.07015 (IMRN).
- Their Thm 1.6 is non-degenerate 4-correlations << N^(7/4+o(1)), via Prop. 3.1:
  |T| << N^(7/4) for sections with > 2 points.
- Their method is the SAME skeleton as ours. Their (r, s) = our (s, t). Their identity (3.5),
  (2 s^2 n + r^2)^2 - (2 s^2 C·D)^2 = 16 m r^2 s^2 + r^4, is our completed square.
- Their Lemma 3.2 bounds:
  - m/S + N  = our method A summed over h;
  - S m^2/R^2 + N  (from (3.4));
  - N R^(1/2) S^(1/2)  = their version of method B.
- The difference is the per-norm count #{tau : |tau|^2 = n}. They use
  |I_m(r)| << gcd(r, m)^(1/2) m^o(1) (Thm 2.2, from ref. [26] §7), which forces the averaged
  N sqrt(RS). We use (G''') W << m^eps sq(gcd), giving RS m^o(1).
  - Sanity check: m = p, r = 0 gives gcd^(1/2) = sqrt(p), but the true count is 48 for p = 5, 13.
    Their bound is lossy there; ours is O(1).
- With RS in place of N sqrt(RS), their own balancing gives m^(5/6) = N^(5/3) — consistent with
  our result.
- Mudgal 2105.06925 improves Benatar–Maffucci only for s >= 5. No later 3-D 4-correlation
  improvement was found.
- VERDICT: our N^(5/3+o(1)) appears to be a genuine improvement over the published N^(7/4).
  It stands or falls with (G''') (Siegel's formula exact for I_3 + superlattice count).

--- 2026-12-23: candidate 4 POSTED (user approved) as note 7330. No lease submission (user's
choice). ---

[PROOF] Frame reformulation (symmetric; new).
- For an ordered non-degenerate quadruple x + y = x' + y' in S_m, put b = x + y, d = x - x',
  d' = x - y'. Then
    x = (b + d + d')/2,  x' = (b - d + d')/2,  y' = (b + d - d')/2,  y = (b - d - d')/2,
  and all four lie on S_m iff b, d, d' are PAIRWISE ORTHOGONAL and |b|^2 + |d|^2 + |d'|^2 = 4m.
  (Expanding the four sign patterns gives the three orthogonality relations.)
- Hence
    X(m) = #{(b, d, d') ∈ (Z^3 \ 0)^3 : pairwise ⊥, |b|^2 + |d|^2 + |d'|^2 = 4m, b ≡ d ≡ d' (mod 2)},
  i.e. integer matrices M with orthogonal nonzero columns and Frobenius norm^2 = 4m.
  - The S_3 symmetry permutes the roles; b = 0, d = 0, d' = 0 are the degenerate cases.
  - det M^2 = B D D', so the norms satisfy B D D' = square. Parametrising B = ab u^2,
    D = ac v^2, D' = bc w^2 recovers exactly the bad-box equation:
      N(M) := #{ab u^2 + ac v^2 + bc w^2 = M},  M = 4m,
    which is σ2(a/w^2, b/v^2, c/u^2) = M/(uvw)^2.
  - Improving 5/6 ⇔ N(4m) (weighted by r(I_3, diag(B, D, D'))) << m^(5/6-δ).
- Heuristic: frames form a 6-dim cone V = {M : M^T M diagonal} ⊂ R^9 cut out by 3 quadrics. There
  are about X^3 integer points with ||M|| <= X, hence about m^(1/2) per shell — consistent.
  - The circle method is out of range (Birch needs > 24 variables for 3 quadrics; we have 9).
  - [INSTINCT] The natural tool is equidistribution of (x, shape of x^⊥) for x ∈ S_B
    (Aka–Einsiedler–Shapira, Invent. 2016, under Linnik-type congruence conditions). But the
    frame count is an arithmetic, not continuous, function of the shape, so this does not apply
    as is. Not pursued.

[SPARSE D, more]
- Rectangle-rich sparse subsets would need about K|D|^2/m^eps diagonal pairs completing to
  rectangles inside D.
- Checked natural candidates; all have T'(D) = o(|D|^2) heuristically or provably:
  - congruence-class subsets (scaled spheres, by (I3) at the smaller m);
  - latitude unions (reduces to additive energy across circles in Z^2, which is rare);
  - great circles (degenerate only);
  - caps.
- No construction found. The sparse case remains open and is as hard as the general rational
  problem.

=== Session 2026-12-23 (continued after user's "Go for it"): sparse D / pointed bound ===

[PROOF] (P1) Box picture and frame-lattice criterion.
- A proper rectangle in S_m together with its antipodal image is an inscribed BOX: the 8 points
  (±e1 ± e2 ± e3)/2 for an orthogonal frame (e1, e2, e3) (this is the frame reformulation, with
  e1 = b, e2 = d, e3 = d'). Its 6 faces are the proper rectangles. The 6 diagonal rectangles have
  sum 0 and are excluded.
- The box with vertex z and edge directions F = (f1, f2, f3) (primitive, pairwise orthogonal,
  h_i = |f_i|^2) is the orbit of z under the three reflections in f_i^⊥. Hence:
    a box at z with frame F exists  <=>  2z ∈ L_F := Z f1 + Z f2 + Z f3, all coefficients nonzero.
  (The coefficients are a_i = 2z·f_i/h_i.) Only TWO conditions are needed: h1 | 2z·f1 and
  h2 | 2z·f2 already force a3 ∈ Z, since 2z - a1 f1 - a2 f2 = a3 f3 is integral and f3 is primitive.
- Arithmetic of frames. Let g, g', g'' be the contents of f1×f2, f2×f3, f1×f3. Then
    h1 = g g'',  h2 = g g',  h3 = g' g'',  [Z^3 : L_F] = |det F| = g g' g''.
  Proof: h1 h2 = g^2 h3 and the two cyclic analogues; multiply them pairwise.
  Check: F = ((1,1,1), (1,-1,0), (1,1,-2)) gives (g, g', g'') = (1, 2, 3) and h = (3, 2, 6).
  Hence X(m) ≍ Σ_F r_{L_F}(4m) with L_F ≅ diag(g g'', g g', g' g''). This is the N(M) equation again.
- So T'_z ≍ #{frames F : 2z ∈ L_F, nondegenerate}: the pointed count is "how many frame lattices
  contain 2z".

[PROOF] (P2) LOWER BOUND for the pointed count: max_z T'_z(S_m) >= m^(1/4 - o(1)) for m = d^4, d odd.
- Take z = d^2 e1. Let F = d·O for a rational rotation O with denominator exactly d. Such O come
  from primitive quaternions of norm d; there are >> d of them (8 d Π_{p|d}(1 + 1/p) Lipschitz
  quaternions, modulo units).
- All h_i = d^2, and a_i = 2 z·f_i / d^2 = 2 f_{i1} ∈ Z. The box vertices are
  Σ ±f_{i1} f_i = d^2 O^T S O e1 ∈ S_m (S a sign matrix). The box is nondegenerate when column 1 of
  O has no zero entry, which holds for all but O(d^eps) of the O.
- Each frame is hit by at most 24 rotations. So T'_z >= c d^(1-o(1)) = m^(1/4-o(1)), while
  N = r_3(d^4) = d^(2±o(1)) = m^(1/2±o(1)).
- Consequences:
  - The heuristic "T'_z = m^(o(1))" is FALSE pointwise. It holds only on average:
    Σ_z T'_z = X(m).
  - Any argument of the form T'(D) <= |D| max_z T'_z can give at best the threshold
    |D| >= m^(1/4). The conditional 1/3 in [PARTIAL, sparse D] is consistent with this; 1/4 is the
    floor of that route.
  - Relevant to SSW: m = d^4 is a perfect square (L = d^2), i.e. a rational configuration, and
    z = d^2 e1 is an axis direction.
- [INSTINCT] max_z T'_z ≈ m^(1/4+o(1)) in general. The cube frames (g = g' = g'' = e, e^2 | 2z-content)
  look like the only source of large pointed counts. Not proved: the per-(h, a1) count is m^eps,
  and about N pairs (h, a1) are nonempty, so pointed methods A and B do not beat N.

[PROOF] (P3) The constant 4 in "E(D) <= 4|D|^2" is not universal. This is harmless.
- Take C+ = {(u, h) : u ∈ Z^2, |u|^2 = m - h^2} (k points, centrally symmetric), C- = {(u, -h)},
  and D = C+ ∪ C- ⊆ S_m, so |D| = 2k.
- Count: two same-circle blocks of 3k^2 - 3k each, plus a mixed block Σ r^2 = 12k^2 - 12k.
  The mixed block has r(w, 0) = 4 for w = u + v with u ≠ ±v, r = 2 for w = 2u, and r(0) = 2k.
- So E(D) = 18k^2 - 18k ≈ 4.5|D|^2.
- The SSW tolerance is any fixed C0 (the "Precise tolerance" remark: K → ∞ with c). So only
  BOUNDEDNESS of E(D)/|D|^2 matters, and the posted 7330 corollary (|D| >= m^(5/12+eps)) is
  unaffected.

[PROOF] (P4) Pinned right angles alone cannot work; the involution is essential.
- In the inversion model (stereographic form above), T'_z(A) <= I(B, {l_w}), where l_w is the line
  through o_w ∈ B perpendicular to o_w - z_P. So it is bounded by the pinned-leg right angles
  #{(o, q) ∈ B^2 : ∠(z_P, o, q) = 90°}.
- This pinned count can be ≍ |B|^(4/3). The map p ↦ {x : (x - p)·p = 0} (z_P = 0) is a bijection
  from R^2 \ 0 onto the lines missing 0. So take any Szemerédi–Trotter-extremal (points P, lines L)
  and set B = P ∪ {feet of the perpendiculars from 0 onto L}.
- Hence any proof of T'_z(A) << |A| must use the extra condition: the involution
  q ↦ q' with α_q α_q' = -d^2 on each l_w must also map B into B. ST-type bounds alone cap at
  X(A) << |A|^(7/3).
- [INSTINCT] AP ∩ (-d^2/AP) is small, so grid-type ST configurations fail the involution. Only
  multiplicative (GP) structure survives it. An Elekes–Rónyai-style "AP vs its image under a
  Möbius involution" lemma might bound the planar model. Not attempted.

[PROOF] (P5) Class-group form of "a face carries a rectangle" (this re-derives N(M)).
- At (t, h), with R = 4m - t^2 h, a nontrivial rectangle exists iff R^2 = u^2 + h s^2 with s != 0.
- Write a solution as c·β with β primitive. Then (β) = 𝔠^2 with N𝔠 = R/c > 1 and [𝔠]^2 = 1 in
  Cl(-4h). So 𝔠 lies in an AMBIGUOUS class, and r = R/c is primitively represented by an
  ambiguous form, e.g. a x^2 + c' y^2 with a c' = h.
- So X(m) ≍ (weights) × #{(t, a, c', k, x, y) : a c' t^2 + a k x^2 + c' k y^2 = 4m}, which is exactly
  N(4m) with (a, c', k) as the three g's. So the barrier equation is intrinsic: it is the
  2-torsion of the class group seen through the frame picture.

[LIT + PROOF] (P6) Uniform ternary bounds do NOT reach the bad box.
- Waibel (arXiv 2012.04311, Lemma 14, building on Blomer 2004/2008). For a positive ternary Q of
  level N,
    |r(Q,n) - r(spn Q,n)| << (sqrt N/(det Q)^(1/6)) (n^(13/28)/N^(1/7) + n^(7/16)/N^(1/16) + ...) (nN)^eps.
  The genus term is r(gen Q,n) << n^(1/2) (n,N)^(1/2)/sqrt(det Q).
- Apply this to Q = diag(ac', ak, c'k) and n = 4m in the bad box (all g's ~ m^(1/3)): N ~ m and
  det Q ~ m^2.
  - Error term: m^(1/2 - 1/3) · m^(13/28 - 4/28) = m^(41/84), about m^0.49.
  - Trivial bound: fix t <~ m^(1/6), then use a binary form, giving m^(1/6+eps).
  - So the uniform bound is far worse than trivial here: in this family the level is as large as n.
- Breaking 5/6 therefore needs cancellation ON AVERAGE over the family of forms (a large sieve for
  weight-3/2 theta series of the diag(ac', ak, c'k)), not a pointwise uniform bound. I know of no
  such result. [assessment]

--- Write-up: draft-candidate5-sparse-route.md (NOT posted). Retry of the route follows. ---

[PROOF] (P7) Pointed count as an orthogonal decomposition.
  T'_z = #{(e1, e2, e3) ∈ (Z^3 \ 0)^3 pairwise orthogonal : e1 + e2 + e3 = 2z}.
- Each e_i lies on the sphere Σ_u = {e : |e|^2 = e·u} (u = 2z), and Σ_u ∩ Z^3 = z + S_m.
- Given the norms n_i = |e_i|^2 (with n1 + n2 + n3 = 4m and n1 n2 n3 = det^2 a square):
  - e1 lies on a plane section of S_{n1}, so there are << m^eps choices;
  - then e2 lies on a circle, again << m^eps.
  Hence T'_z << m^eps · #Sq(4m), where Sq(M) = {n1 + n2 + n3 = M : n1 n2 n3 = □}.
- Globally, X(m) = Σ_{Sq(4m)} ν'(n1, n2, n3), where ν' = r(I_3, diag(n_i)) is the number of frames.
  ν' is m^(o(1)) except at cube-like triples. So the WHOLE problem is the elementary count #Sq(M).
  - Heuristic: #Sq(M) ≍ M^(1/2) log^2.
  - Proved: #Sq(M) << M^(5/6+eps), which is the same bad box as N(M).
- #Sq(M) counts integral points on the 3-nodal cubic surface y^2 = x w (M - x - w). Its torsor is
  exactly n_i = g g'' s^2, etc. Search (2026-12-23, 1 query): no literature bound found.

[PROOF] (P8) Planar form of the pointed problem (inversion at z, with z at height h above the plane
P and foot z_P = 0).
- Let B = ι(A) ⊂ P. Then
    T'_z(A) = #{(q, q') ∈ B^2 : (q - z)·(q' - z) = 0 and foot(z_P, line qq') ∈ B}.
- In coordinates: q = o(1 + iμ) and q' = o(1 + iμ') with μ μ' = -(1 + h^2/|o|^2), where o is the
  foot.
- Far-field limit (|o| >> h): this becomes "right angles q 0 q' at 0 whose altitude foot lies in B".
- Without the foot condition, the count can be |B|^(4/3) (P4).
- Each line ℓ = l_o is used for at most one o (its own foot). A single line can still carry
  t(ℓ) ≍ |B ∩ ℓ| involution pairs: take B ∩ ℓ to be a geometric progression ±sqrt(c) r^k about o.
  So a counterexample to T'_z << |A| would need an ST-rich line family whose lines carry GP
  structure centred at their feet. That is a sum–product-type obstruction:
  - grids (AP lines) fail the involution;
  - multiplicative grids fail to be collinear-rich.
- Symmetric test families are all linear:
  - concentric regular polygons (torsion points on tan θ tan θ' = -c; there are infinitely many
    only at c = 1, i.e. h = 0, which is degenerate);
  - multiplicative groups (an S-unit equation on Re x = 1).
- [CONJECTURE, evidence only] PRC (pinned rectangle conjecture on S^2): for finite A ⊂ S^2 and z ∈ A,
  T'_z(A) <= C |A|.
  - It implies the rectangle conjecture, X(A) <= C|A|^2, hence Cayley-SSW for EVERY D (real, not
    only lattice).
  - Lattice data are consistent with it: T'_z(S_m) <= ~m^(1/4) = N^(1/2), by (P2) and the cube
    heuristic.
  - Planar warning: at the CENTRE of an n × n grid, the planar pinned rectangles number about
    N log N (Σ_v n gcd(v)/|v|). So the planar analogue fails by a log.
  - On S^2 the grid has no exact analogue (lattice spheres have few rectangles), but a log loss in
    PRC would only give X(A) << |A|^2 log|A|, which is NOT enough for SSW ((loglog)^3 tolerance).
    In that case one would need PRC on average over z ∈ A rather than pointwise.

--- 2026-12-23: candidate 5 POSTED (user approved) as note 7339. The user then said to turn to
other aspects of SSW. ---

[PROOF, minor] Toy 0': W in one sphere or plane (U arbitrary) gives Sum F = 0.
- L(y) lies in the circle C_y = Σ ∩ S(y). If m(y,v) >= 3, then C_y ⊆ S(v), so S(v) ∩ S(y) = C_y,
  so v is the other pole of C_y (in the plane case, v = y). So there are at most 2 light witnesses
  per y, nothing is good once k/4 >= 2, and Sum F = 0.
- This is vacuous anyway: unit distances on a sphere are O(n^(4/3)), so the density hypothesis
  already fails.
- For W on M spheres the argument needs a degree cap again: Σ_v m_v^2 <= 2M Σ_v m_v + M mu^2, and
  Σ_v m_v <= Σ_{a ∈ L(y)} deg_U(a).

[assessment] The other aspects of SSW I re-examined all reduce to the same core:
- general model;
- removing the degree cap from T3 (rich-point bounds give Σ deg^2 ~ n^3/t^2 >> target);
- W on surfaces;
- the rich circle family Γ_K with poles in W.
That core is: only an ε-fraction of the codegree mass may sit on K-rich pole pairs
(C4-saturation at polyloglog K).

### More attempts at the core (user: "make some more attempts at this core")
Core: only an ε-fraction of the 2-paths x - v - b (x, b ∈ W) may end at K-rich pole pairs, where
K ≈ c^3 (loglog n)^3 / 1024.

[PROOF] (Q1) Locally-Cayley extension of the Cayley model.
- Hypothesis: there is τ : U -> [M] and sets D_1, ..., D_M ⊂ S^2 with |D_i| <= Λ t such that
  N_U(p) - p ⊆ D_{τ(p)} for every p.
- Then codeg_U(x, b) <= r_{D_τ(x), D_τ(b)}(b - x) := #{(e1, e2) ∈ D_τ(x) × D_τ(b) : e1 - e2 = b - x}.
- For y of type s, Markov and Cauchy–Schwarz give
    #{(d1, d2) ∈ D_s^2 : r_{ij}(d2 - d1) > K} <= ⟨r_{D_s - D_s}, r_{D_j - D_i}⟩/K
                                              <= E(D_s)^(1/2) (E(D_i) E(D_j))^(1/4)/K.
- Summing over the at most M^2 type pairs: Sum F <= |W| M^2 max_i E(D_i)/K.
- So, if E(D_i) <= C0 |D_i|^2, SSW holds whenever M^2 C0 Λ^2 2^19 <= K, i.e. for up to
  M ≈ c^1.5 (loglog n)^1.5/(2^15 Λ sqrt(C0)) direction types.
- Unconditional instance: every D_i is a dense subset of a lattice sphere
  (|D_i| >= m_i^(5/12+eps), by note 7330). This covers mixtures of boundedly many differently
  scaled or rotated lattices.

[FAILED] (Q2) Rich circles through a point. Saturation means a typical v lies on about ε t^2 rich
circles γ ∈ Γ_K (each pair (x, b) of rich poles at v is a distinct circle through v).
- Feeding this into the known point–circle bounds in R^3 gives nothing:
  - Sharir–Sheffer–Zahl type |P|^(3/7) |C|^(6/7), or |P|^(3/4) |C|^(3/4);
  - with |C| <= I/K they only give I <~ n^3/K^6 or n^3/K^3, far above n t^2 ~ n^(5/3).
- Poles add rigidity, but I found no way to feed it in.

[FAILED] (Q3) Density increment. Restricting to poles and points on rich circles, Bonferroni on S(x)
gives deg(x) >~ K^2/2 only, far below t. No increment.

[FAILED] (Q4) Stereographic projection from x on S(y) (the dual ST form).
- This gives G(y, x) <~ Z_{x,y}^2/K^3 + Z_{x,y}/K with Z_{x,y} = #{v ∈ N(x) : light(y, v)}.
- So SSW <= Σ_{(y,x)} Z_{x,y}^2 <~ K^3 t^2 |W|. The trivial bound misses by t/K^3, which is R3
  again.
- In the lattice Z is about polylog, so the statement is true there, but Σ Z^2 is a pair-of-3-rich-
  pairs count with no known bound.

[FAILED] (Q5) Few directions.
- If the configuration uses only |∪_p D_p| <= Λ' t distinct unit vectors, the Cayley model applies,
  but it needs E <= C|D|^2 at constant level.
- Jing–Wu's N^(2+eps) needs |D|^(2+eps) <= K t^2, which is incompatible with |D| >= t/2.
- [LIT search 2026-12-23] Nothing found on counting K_{2,r} or rich pole-circles in R^3 unit-distance
  graphs. Closest: 2202.02919 (Frankl–Woodruff, K_{2,t} on spheres), 2601.18831 (preprint on
  common-neighbour collapse, not checked).

--- 2026-12-23, user approved "post all 3":
- note 7340 = candidate 2 (T3 + why per-sphere methods stop);
- note 7341 = Q1 (locally-Cayley extension);
- note 7342 = replan proposal (question): SSW_C4 child "Σ_y Σ_{light v} m^2 <= k|W|t^2/2^21" plus
  pure-counting glue; asks for the child-reference convention.
  Remark: SSW_C4 ⇒ SSW alone; the by_cases H_S in the note is optional.
Then switched to the K22-free balanced node. ---

Status after this session: no new upper bound for sparse D.
- New rigorous facts: the frame-lattice criterion (P1), the pointed lower bound m^(1/4) (P2), the
  constant 4.5 example (P3), and the pinned-count obstruction (P4).
- Also: the class-group form (P5) and the failure of uniform ternary bounds (P6).
- Retry: the reduction of X and T'_z to the elementary count #Sq(M) (P7), and the planar
  altitude-foot model plus the conjecture PRC (P8).
- The route "pointed bound ⇒ sparse threshold" has floor m^(1/4). Below that, sparse D needs
  genuinely global (non-pointed) structure.

[LIT] earlier novelty search (2 queries, 2026-12-23): nothing beyond Mudgal. The (I3) asymptotic is not
found stated; treat it as "possibly folklore" until checked with an expert or a literature tool.

[LIT] Mudgal 2105.06925 (ar5iv): Lemma 4.1 E(A) <<_eps m^eps |A|^2 for A ⊆ S_{3,m}, proved via plane
sections (Lemma 3.1, |H ∩ S_{3,m}| <<_eps m^eps). His conjectures keep the m^eps; no 3N^2
asymptotic is stated. Search found no lattice-sphere rectangle-count asymptotic. Leads only:
Humphries–Radziwiłł 1910.01360 (small-scale equidistribution), 2108.00726 (variance in Linnik's
problem), 2610.37423 (threefold energy on circles).

Status of direction 3: the reduction chain is now
  Cayley-SSW  <=  (P_K)  <=  E(D) <= C0 N^2 (loglog)^3  <=  rich-circle CST with summable loss,
with unconditional cases: few circles, low-degree curves, bounded circle richness, and mixtures.
The open core is circles carrying between (loglog N)^3 and N^(2/7) antipodal pairs.

### CONSOLIDATED ASSESSMENT OF SSW (after option 2, 2026-12-23)
1. Proved: the H_S case (Lean, jhw_ssw_fixed); T1 (low-degree surface); T2 (few radii plus regular
   degrees); T3 (degree cap: SSW-shape for t >~ n^(9/25), a gap of n^(2/27) at the node's t).
2. Proved obstructions:
   - single-sphere arguments fail (planar-grid local model, per x and per y);
   - H_S is not implied by SSW's hypotheses (far generic-grid padding);
   - CST with an absolute constant is false (grid, (log)^(1/3)).
3. What SSW really is: a bound on light 4-cycles. The 2-path-weighted average light codegree must
   be O(K), with K about (loglog n)^3.
   - Homogeneous model: the additive energy of a set on S^2 must be <~ K N^2. The best known is
     N^(2+2/9) (Mudgal), matching T3 exactly.
   - General model: the per-y grid obstruction is locally realisable, so a proof must use global 3-D
     consistency or arithmetic. No tool for this is known.
4. Verdict: unconditional SSW is research-level, at least as hard as a sharp sphere-energy/C4
   statement. It is the "rich circle" half of the problem, complementary to the K22-free balanced
   node.
5. Possible planner actions (for the morning, NOT posted):
   (a) post the padding argument (H_S split is degenerate);
   (b) post T3 plus the Mudgal match (quantifies the gap at n^(2/27));
   (c) suggest the planner replace "light C4 <~ K t^2 |W|" by a cleaner energy-type child, if they
       want a standalone open target.

DRAFT planner note #2 (POSTED as note 7272, proof_idea, node SSW, user-approved 2026-12-23):
"SSW is missing its case hypothesis. good(y,x,b) forces the bisector plane of x,b, which passes
through y, to contain more than k/4 = t^3/(64n)/16 points of U. The map b -> U ∩ plane is injective
by K33 (if b != b' gave the same set, {x,b,b'} would have more than 2 common unit neighbours). So
F(x,y) <= |S y| for any S covering the rich planes through y, and the SSW conclusion follows at once
from link_and_hexagon_core's H_S alternative (same threshold r = k/4, same constant 2^19). Lean:
jhw_ssw_fixed, i.e. SSW with H_S added, compiles (draft vj_7f3fc1cd9596af78a28e7cda9ea52881). Unconditional SSW therefore contains
the whole NOT H_S case, which the hexagon core node is meant to handle. Suggest replacing SSW by
SSW plus H_S, or having the parent do the case split. Without H_S, single-sphere incidence
arguments provably cannot work (planar-grid local model)."

[INSTINCT] Next: a global coupling. A good triple is a circle gamma_xb in R^3 with poles x,b in W,
y on it, and more than K points of U on it. y's own sphere S(y) carries x and b, and S(b) carries
gamma as sigma_x. The grid-on-every-sphere configuration would have to be realised in R^3 at all
x in W simultaneously. That is essentially the dense-K_{2,K} / rich-circle problem in R^3.

### p1085_link_and_hexagon_core (paper, same night)

[PROOF] The conclusion reduces to a cluster incidence bound.
- a = t/2^24 and r = t^3/(1024 n), so a^3 r = t^6/(2^82 n). Also |U| <= n, H ⊆ X, |X| <= 2|H|, and
  Y ⊆ X is nonempty, so H is nonempty.
- Hence the conclusion |U| (M J)^3 |X|^4 <= |H|^4 a^2 (r a) |Y|^4 follows from
  16 n M^3 J^3 <= t^6 |Y|^4 / (2^82 n), i.e. from
  L_J: J(A,B) <= |Y|^(4/3) t^2 / (2^(86/3) M n^(2/3)) = c^2 (loglog n)^2 |Y|^(4/3) / (2^28.67 M).
- So the node is a 4/3-exponent bound for unit pairs between two tiny clusters (polylog constant
  allowed). Its antecedents include 13824 |Y|^4 < J^3, i.e. J > 24 |Y|^(4/3).
- The given antecedents supply LOWER bounds only: the hexagon count H6 is about J^6/|Y|^6, and there
  are path counts and the R,Z core. Reiman is given only on the link pairs (P_i, Q_i).
- H6 = sum over (s,q) of e(s,q)^2 - diagonal, where e(s,q) = #3-paths s~i2~i1~q. So H6 is a C6 count.
- The 4/3 target needs H6 <= O(J^3/|Y|^2) (exponents a, b with 4a + 3b = 6 in H6 <= J^a |Y|^b).
  [sketch, not a full proof] Reiman on the links handles only the 2k * sum J(P_i,Q_i) term, giving at
  best J <= |Y|^1.4 when degrees are about k. It says nothing about H6 at non-edges (s,q).
- Verdict: not glue; the geometric C6 upper bound must be proved inside this node. Research-level.

Degree remark [PROOF sketch + LIT]: none of the route nodes caps degrees. The rich-sphere bound from
point–unit-sphere incidences, I <= (nM)^(3/4) + n + M (K33-free), gives #points of degree >= D
at most about n^3/D^4 + n/D. Points of degree >= D then carry about n^3/D^3 + n log n edges. That is
harmless only for D >= n^(2/3); at D about t = n^(1/3) it allows n^2 edges. So a cap at O(t) cannot
be derived from known bounds.

Route-level observation [assessment, mostly PROOF-backed]: SSW and RC both reduce (R1, R_RC above)
to rich-2-path bounds. micro_3a24_2 is the complementary "spread" (fan) case. The pm63 route has no
elementary leaf left; every open node needs the sharp incidence input.

## Lean status (2026-12-22)

[LEAN] jhw_matching_cover (the core of (B)) and jhw_cherry (the core of (E)) compile.
Draft vj_6ade4967ac6087ec6d6e9650d54614ef: ok, compiler_checked, node goal left as sorry.
Saved as a checkpoint on micro_3a24_2 (lease epoch 5, released).
Not formalised yet: (A), the S <=> G equivalence, and applying (B) to the node's E z p.
Posted these two open routine pieces with their proofs as note 7258 (2026-12-23). Constant check:
with K = floor(h) and h = sqrt(T)/2, 2 floor(h)^2 <= 2h^2 = T/2 < |E z p|.

## Second attempt at the exponent, low-codegree class (2026-12-22)

[LIT, fairly confident] Erdős–Hickerson–Pach (1989): on the sphere of radius 1/sqrt(2), unit
distance means x.y = 0, and n points can span Theta(n^(4/3)) such pairs.
[PROOF given EHP] Codegree there is <= 2. Common neighbours of x and y lie on the line
perpendicular to both, which meets the sphere twice. The exception is antipodal pairs y = -x,
whose common neighbours form a whole great circle. Keep one point of each antipodal pair at
random; each edge survives with probability >= 1/4.
=> Codegree <= 2 already allows Omega(n^(4/3)). This beats construction (H), with no n^(o(1)) loss.
So the low-codegree class sits in [n^(4/3), n^(7/5)].

Routes tried for a better upper bound (all stop at or above 7/5):
1. Inversion at a vertex a. The spheres S(x), x ~ a, pass through a and invert to planes.
   Σ_b codeg(a,b) ≈ d^2 becomes point–plane incidences. Collinear dual points mean neighbours of
   a on a line, so at most 2. Rudnev's point–plane bound then gives d <~ n^(2/3), or sqrt(sn) via
   KST. That is local only, no better than KST 3/2. [checked arithmetic]
2. Partition plus induction. With cells holding m/D^3 points and n/D spheres, a cell bound
   m^a n^b sums to m^a n^b D^(3-3a-b). This gains only if 3a + b > 3. The target a = b = 2/3 has
   3a + b = 8/3 < 3, so no induction scheme on this partition reaches 4/3. The KST base
   (a, b) = (1, 1/2) has 3.5 > 3 and balances to 7/5. This is a limit of the method, not a theorem.
3. Tiny clusters (as in p1085_link_and_hexagon_core). For A near 0 and B near (0,0,1),
   |a-b| = 1 becomes w + (x^2+y^2)/2 = alpha + a1 x + a2 y + O(quartic). That is near
   point–plane incidence in R^3, where n^(3/2) is sharp in general (grids). Low codegree bounds
   points per line, but Rudnev's m^(1/2) n + k n still gives n^(3/2) at m = n.
Verdict: no improvement found. Reaching 4/3 needs a genuinely new idea that uses fixed radius
globally (as EHP's sphere bound does in 2D). Literature check needed on whether FPSSZ's
m^(3/5) n^(4/5) is attained by any K22-free semialgebraic family in R^3.

## Second attempt at the contradiction (2026-12-22); posted note 7257 first (K33 already verified)

Three new angles, none closes:

1. [PROOF] The ambient codegree hypothesis is quantified over ALL a != b in R^3, not just in U.
   Every circle of radius r < 1 equals S(a) ∩ S(b) for suitable a, b (centres on its axis at
   distance sqrt(1-r^2)). So every circle of radius < 1 holds at most |U|/(t-1) points of U.
   That is about n^(2/3)/(cL), far above h, so it does not help.
2. [INSTINCT] Pure counting of 6-cycles cannot work. Fans give
   #C6 through K-edges >= h * sum Good >= h |U_G| t^3/1024, about c^4.5 L^4.5 n |U_G| / 16384.
   Lattice-like configurations have about c^6 n^2 L^6 six-cycles. So even the conjectured
   C6 = O(n^2 L^6) (sol, failure 3149) would not contradict this. Any proof must use the
   disjointness of the fan paths, not just their number.
3. [PROOF of arithmetic; method limit] Pair–edge incidences in R^6. Pairs p = (p1, p2) (n^2 of
   them) against unit edges (w2, w1) (about nt), with incidence when w2 ~ p1 and w1 ~ p2. For
   matched edges (distinct w's) the graph is K_{2, s^2+1}-free: p1 lies on circle C(w2, w2') and
   p2 on C(w1, w1'). KST gives t <= sqrt(s n). FPSSZ in d = 6, k = 2 gives
   I <~ (n^2)^(6/11) (nt)^(10/11), and with I about n t^3 this gives t <~ n^(11/23), about
   n^0.478. Both are worse than the R^3 partition (t <~ n^(2/5)).
Verdict: no progress on the contradiction. Same wall as before.

Takeaway: the rich-circle case is what the verified cover/charging lemmas handle. _2 is the
spread case, where the extremal example lives, and it needs a sharp spread-case incidence bound.

## Verdict

No cheap leaf. PROOF 1 and PROOF 2 are ready to raise. Before posting, ask the user, and
optionally Lean-check PROOF 1 as a helper via verify_draft.
