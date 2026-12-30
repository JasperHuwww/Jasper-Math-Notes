# Why the fixed radius matters: straightening, non-straightenability, and the K22-free barrier (draft, 2026-12-24)
Status: [PROOF] for Theorems A–F below. They come from balanced-k22-node.md, items D1, D8, D10, D13, D15 and D27.
UNPOSTED; for the user to decide.

Context:
- The node asks whether K22-free unit-distance relations R ⊆ B × C in R^3 satisfy |R| = O(n^(4/3) loglog n).
- writeup-k22-point-plane.md proves that K22-free point–plane incidences in R^3 are Θ(n^(7/5)) (Z5).
- The results below say exactly which surface families inherit that 7/5, and why unit spheres do not by any
  "change of coordinates" argument.
- Credit: the metric in Theorem D is Zahl's (arXiv 1706.05118, Example 1.1). Only its K22-free consequence is new.

Notation:
- An incidence configuration (P, F) is K22-free if no two points lie on two common surfaces.
- I(P, F) = #{(p, S) : p ∈ S}.
- Z5 means the configuration (P5, Π5) of writeup-k22-point-plane.md: n points, n planes, K22-free,
  I >= c n^(7/5).

## Theorem A (affine placement and transfer)
Lemma A1. Let Ω' ⊂ R^3 be open and U an open set of planes (in the natural topology of the affine Grassmannian),
and suppose some π0 ∈ U meets Ω'. Then for every finite configuration (P, Π) of points and planes there is an
affine bijection T of R^3 with T(P) ⊂ Ω' and T(Π) ⊂ U.

Proof.
1. Choose x0 ∈ π0 ∩ Ω'. Choose coordinates with x0 = 0 and π0 = {z3 = 0}.
2. Rotate (P, Π) so that every plane a·z = e of Π has a3 ≠ 0. This excludes finitely many great circles of
   normals.
3. Let T_{λ,μ}(z) = λ·diag(1, 1, μ)·z with λ, μ > 0. It maps a·z = e to the plane {(a1, a2, a3/μ)·y = λe},
   since z = (y1/λ, y2/λ, y3/(λμ)).
4. As μ → 0 the unit normal tends to ±e3. As λ → 0, for fixed μ, the plane passes within O(λ) of 0 and the points
   T(P) tend to 0.
5. First choose μ, then λ, both small enough. Since Π is finite, U is open and Ω' ∋ 0 is open, we get
   T(P) ⊂ Ω' and T(Π) ⊂ U. ∎

Theorem A (transfer). Let F be a family of surfaces in R^3, Ω ⊂ R^3 open, and φ: Ω → R^3 continuous and
injective. Suppose there is an open set U of planes meeting φ(Ω) and an injective assignment π ↦ S_π ∈ F (π ∈ U)
with φ(S_π ∩ Ω) = π ∩ φ(Ω). Then for every n there is a K22-free configuration of <= n points and <= n surfaces of
F with >= c n^(7/5) incidences.

Proof.
1. By invariance of domain, φ(Ω) is open.
2. Apply Lemma A1 to Z5 with Ω' = φ(Ω), obtaining (T P5, T Π5).
3. Take points φ^(-1)(T p) and surfaces S_{Tπ}. Since φ is injective and φ(S_π ∩ Ω) = π ∩ φ(Ω), we have
   φ^(-1)(z) ∈ S_π ⟺ z ∈ π for z ∈ φ(Ω).
4. So the incidence structure is isomorphic to Z5's (π ↦ S_π is injective). Isomorphism preserves both the count
   and K22-freeness. ∎

Instances (all [PROOF], explicit φ):
- spheres through a fixed point O: inversion at O;
- spheres orthogonal to a fixed sphere or plane: a Möbius map, then the paraboloid lift (x, y, z) ↦
  (x, y, x^2 + y^2 + z^2) on z > 0;
- spheres meeting a fixed sphere in great circles: stereographic projection to S^3, then central projection;
- the translates of a paraboloid cap: φ(w, z) = (w, z - |w|^2).
For sphere families the matching upper bound O(n^(7/5)) is the cutting + KST argument (C5), so these are
Θ(n^(7/5)).
Remark: the three sphere instances are exactly the Möbius-LINEAR 3-parameter families {σ : <σ, V> = 0} in the
Möbius model R^(1,4) (V null, spacelike, timelike).

## Theorem B (unit spheres cannot be straightened, even locally and topologically)
Theorem B. Let Ω ⊂ R^3 be open and φ: Ω → R^3 continuous and injective. Then it is impossible that for every unit
sphere S meeting Ω the image φ(S ∩ Ω) lies in a plane P_S, with S ≠ S' ⇒ P_S ≠ P_S'.

More generally: let F be a family of surfaces. Suppose there are p ≠ q in Ω and a non-empty open W ⊂ Ω such that
for each x ∈ W some two distinct members of F contain p, q and x. Then no such φ straightens F.

Proof (general form).
1. For x ∈ W let S1 ≠ S2 be members through p, q, x. Then φ(p), φ(q) and φ(x) lie on P_{S1} ≠ P_{S2}.
2. Since φ(p) ≠ φ(q) (injectivity), P_{S1} ∩ P_{S2} is the line L through φ(p) and φ(q). This line does not
   depend on x. So φ(W) ⊂ L.
3. Take an open ball W0 ⊂ W. Then φ(W0) is a connected subset of L ≅ R with more than one point, hence an
   interval with non-empty interior. Pick x0 ∈ W0 with φ(x0) in that interior.
4. Then W0 \ {x0} is connected, but φ(W0 \ {x0}) = φ(W0) \ {φ(x0)} is disconnected. This contradicts
   continuity. ∎

Unit spheres satisfy the hypothesis.
1. Take a ball B ⊂ Ω of diameter δ < 1/2 and p ≠ q in B. Let W = {x ∈ B : dist(x, line pq) > δ^2/2}. This is
   non-empty and open, because B has radius δ/2 > δ^2/2.
2. For x ∈ W the circumradius is R(p, q, x) = |qx||xp| / (2 dist(x, pq)) < δ^2/δ^2 = 1.
3. So exactly two unit spheres pass through p, q, x: their centres lie on the axis of the circumcircle at
   ±sqrt(1 - R^2) ≠ 0. ∎
Contrast: planes, and every family in Theorem A, have exactly ONE member through three generic points.

## Theorem C (dichotomy for one-equation sphere families)
Setup. A 3-parameter family of spheres/planes is cut out of Möbius sphere space P^4 by one homogeneous equation.
For three non-collinear points, the spheres through them form a pencil {σ0 + t σ1} (all spheres through their
circumcircle).
- (Linear.) <σ, V> = 0: one linear condition on the pencil, hence 1 member generically. These families are
  straightenable (Theorem A instances) and Θ(n^(7/5)).
- (Fixed-angle quadratic.) <σ, P>^2 = c<σ, σ>: a quadratic condition on the pencil, hence <= 2 members, and
  EXACTLY 2 distinct ones on an open set of triples. So by Theorem B these are not straightenable on any open set.
  - Unit radius (P = ∞): see Theorem B.
  - Fixed angle with the plane z = 0, cos θ = κ ∈ (0, 1], including horospheres (κ = 1):
    - Take a VERTICAL circle in the plane x = 0, centre (0, 0, h), radius ρ < h/κ.
    - The spheres through it have centre (s, 0, h) and radius R = sqrt(ρ^2 + s^2). The condition h/R = κ gives
      s = ±sqrt(h^2/κ^2 - ρ^2): two members, both correctly oriented.
    - Distinct real roots form an open condition.
    - (A horizontal circle gives only one correctly oriented member. This is why the example must be tilted.)
  - Fixed radius in H^3 or S^3: same computation in the respective model.
Summary: among these families, straightenable ⟺ linear ⟺ "3 generic points lie on exactly 1 member". The Z5
mechanism transfers exactly to these.

## Theorem D (a strictly convex norm with K22-free unit-distance relations of size Θ(n^(7/5)))
Metric: Zahl, 1706.05118, Example 1.1 (there used to show Ω(n^(3/2)) full unit distances).
- Lens: K = {(w, z) ∈ R^2 × R : -1 + |w|^2 <= z <= 1 - |w|^2}. It is compact, convex, centrally symmetric and
  strictly convex (its boundary is two paraboloid caps meeting at the ridge |w| = 1, and it contains no segment).
  Write ||·||_K for its norm.
- Fact: if Δ = (Δw, Δz) with |Δw| < 1 and Δz = -1 + |Δw|^2, then Δ ∈ ∂K, so ||Δ||_K = 1.

Theorem D. For every n there are B, C ⊂ R^3 with |B|, |C| <= n and a K22-free R ⊆ {(b, c) : ||c - b||_K = 1} with
|R| >= c n^(7/5). Also |R| = O(n^(7/5)) for any K22-free such relation, by cutting + KST for translates of a
fixed semi-algebraic surface.

Proof.
1. Bijection with point–plane incidences. For c = (w_c, z_c) and b = (w_b, z_b):
     z_c - z_b = -1 + |w_c - w_b|^2  ⟺  z_c - |w_c|^2 = -2 w_b·w_c + (z_b + |w_b|^2 - 1).
   So with c ↦ (w_c, t_c := z_c - |w_c|^2) and b ↦ the plane {t = -2 w_b·w + e_b}, e_b := z_b + |w_b|^2 - 1, the
   relation "c - b lies on the lower paraboloid" becomes point–plane incidence.
2. The map is invertible. A non-vertical plane t = α·w + β comes from b = (-α/2, β - |α|^2/4 + 1), and a point
   (w, t) comes from c = (w, t + |w|^2).
3. Take Z5, rotated so that no plane is vertical (finitely many conditions). Apply the affine bijection
   A_λ(w, t) = (λw, λ^2 t). It maps the plane t = α·w + β to t = λα·w + λ^2 β and preserves incidences and
   K22-freeness.
4. For an incident pair, |w'_c - w'_b| = λ |w_c + α/2|. This is < 1 for all of the finitely many incident pairs
   once λ is small. So every transported incidence is a genuine unit pair (Fact).
5. Let R := the transported incidences. It is isomorphic to Z5, so K22-free with >= c n^(7/5) pairs. ∎

Remark: K can be smoothed near the ridge while keeping the caps over |w| <= 1/2, which gives a smooth, positively
curved strictly convex norm. Then use λ with |w'_c - w'_b| < 1/2. [standard; sketch]
Consequence: the node's 4/3 (if true) cannot follow from strict convexity, curvature or translation-invariance.
It needs the Euclidean "two spheres through three points" (Theorem B), which is also the property Zahl isolates.

## Theorem E (in the plane, K22-freeness costs a factor 4)
Theorem E. Every set R of unit pairs (b, c) ∈ B × C in R^2 contains a K22-free subset of size >= |R|/2. Hence
the maximum K22-free planar unit-distance relation on n + n points is >= u(n)/4, where u(n) is the planar
unit-distance maximum. (Split a point set randomly into B ⊔ C.)

Proof.
1. U' := {e^(iθ) : 0 <= θ < π}. Keep R+ := {(b, c) ∈ R : c - b ∈ U'} or R-, whichever is larger.
2. In a K22 inside R+, let u1 = c1 - b1, u2 = c1 - b2, u3 = c2 - b2, u4 = c2 - b1. Then s := u1 + u3 = u2 + u4.
3. If s = 0 then u3 = -u1 ∉ U'.
4. If s ≠ 0, then S^1 ∩ (s + S^1) has <= 2 points and contains u1, u3, u2, u4. So either u2 = u1 (b1 = b2), or
   u2 = u3 (c1 = c2), or u1 = u3 = s/2 = u2 (b1 = b2). Each is a contradiction. ∎
Corollary. Since u(n) >= n^(1+δ) (2026 disproof, arXiv 2605.20695), the planar analogue of the node is FALSE.
In R^3 the same computation shows that the K22s of an oriented relation are skew rhombi whose four edge vectors lie
on one circle {u : u·s = |s|^2/2} of S^2. So in 3-D, K22-freeness is a genuine restriction (Sidon-type on S^2).

## Theorem F (C4-free line–line intersections in R^3 reach Θ(n^(7/5)))
Theorem F. For every n there are sets A, B of n lines each in R^3 such that:
- the full bipartite intersection graph {(a, b) : a ∩ b ≠ ∅} is C4-free (K22-free);
- it has >= c n^(7/5) edges.

Proof.
1. Dictionary:
   - a point (m, h, s) ↦ A-line {(λ, λm, h + λs) : λ ∈ R};
   - a plane {h + αs + βm = e} with α ≠ 0 ↦ B-line {(α, t, e - (β/α)t) : t ∈ R}.
2. The lines meet iff λ = α, t = αm and h + αs = e - βm, i.e. iff the point lies on the plane. Their directions
   (1, m, s) and (0, 1, -β/α) are never parallel. Both maps are injective.
3. Apply this to Z5, rotated so that every plane has nonzero h- and s-coefficients. The intersection graph is
   then isomorphic to Z5's incidence graph. ∎

Remarks:
- Geometrically, A consists of lines meeting the z-axis, and B of lines in the planes x = const, i.e. lines
  meeting the line at infinity of those planes. These two special linear complexes have meeting axes, so the
  pencil is totally null in the Klein quadric: the "linear" type.
- So "orthogonality on a quadric" does not by itself force small exponents. What matters is whether the two FIXED
  families form a linear-type pencil. The node's families (points, unit spheres) are fixed and their Lie pencil is
  not of linear type (Theorems B, C).

## Theorem G (translates of a quadric: straightenable ⟺ paraboloid)
Setup. Let Q = {x : x^T A x + ℓ·x = k} ⊂ R^3 be a quadric surface with a smooth real point, and F_Q = {v + Q : v ∈ R^3}.
- Lemma G0. v ↦ v + Q is injective (F_Q is genuinely 3-parameter) ⟺ Q is invariant under no translation ⟺ either
  rank A = 3 (central quadric: ellipsoid, hyperboloid of one or two sheets, cone), or rank A = 2 with ℓ ∉ row(A)
  (elliptic or hyperbolic paraboloid).
- Proof. If rank A <= 1, or rank A = 2 with ℓ ∈ row(A), there is d ≠ 0 with Ad = 0 and ℓ·d = 0 (for rank 1, take
  d in ker A ∩ ℓ^⊥, which has dimension >= 1). Then Q + d = Q. Conversely, Q + d = Q forces A d = 0 and ℓ·d = 0,
  by comparing the quadratic and linear parts of the defining polynomials. [Real points: Q is a smooth real
  quadric surface, so its defining polynomial is determined up to scalar.]
Theorem G. Suppose F_Q is 3-parameter.
(a) If Q is a paraboloid, F_Q is straightened by an explicit polynomial bijection. Hence K22-free incidences for
    translates of Q are Θ(n^(7/5)) (Theorem A, plus the cutting upper bound).
(b) If Q is central (rank A = 3), F_Q satisfies the hypothesis of Theorem B. Hence no continuous injective φ on any
    open set maps the members of F_Q to distinct planes.

Proof of (a).
- Choose linear coordinates x = (w, z) with w ∈ R^2 and A = diag(A', 0), and absorb linear terms so that
  Q = {z = w^T A' w}. Here A' is nondegenerate, of signature (2,0) or (1,1).
- x ∈ v + Q ⟺ z - z_v = (w - w_v)^T A' (w - w_v) ⟺ z - w^T A' w = -2 w_v^T A' w + (w_v^T A' w_v + z_v).
- So φ(w, z) := (w, z - w^T A' w) maps every translate to a non-vertical plane. The correspondence is
  bijective onto non-vertical planes, since A' is invertible.
- Theorem A applies with Ω = R^3. (Theorem D is the elliptic case; the hyperbolic paraboloid is new but
  identical.)

Proof of (b).
- After a linear change of coordinates and a translation, Q = {q(x) = κ} with q ∈ {x^2+y^2+z^2, x^2+y^2-z^2} and
  κ ∈ {1, 0, -1}. Linear maps preserve the hypothesis of Theorem B, so it suffices to treat:
  - sphere: q = x^2+y^2+z^2, κ = 1 (Theorem B);
  - cone: q = x^2+y^2-z^2, κ = 0 (Wolff / oriented circle tangency);
  - one-sheet hyperboloid: same q, κ = 1;
  - two-sheet hyperboloid: same q, κ = -1.
- Fix p = (c1, 1) and q0 = (c2, 1) with c1 ≠ c2 ∈ R^2. Let x = (c3, 1) with c1, c2, c3 non-collinear and
  circumradius R. A vertex v = (c, ρ) has p, q0, x ∈ v + Q ⟺ |c - c_i|^2 - (ρ - 1)^2 = κ for i = 1, 2, 3
  ⟺ c is the circumcentre and (ρ - 1)^2 = R^2 - κ.
- So there are two distinct real solutions ρ = 1 ± sqrt(R^2 - κ) whenever R^2 > κ. This always holds for
  κ ∈ {0, -1}; for κ = 1, take R > 1.
- Openness for general x near x0 = (c3, 1):
  - Subtracting pairs of the three equations q(x_i - v) = κ gives two linear equations in v:
    2 B(v, x_j - x_i) = q(x_j) - q(x_i), where B is the polar form of q. Since B is nondegenerate and x_j - x_i
    are independent, the solutions form a line v0 + t d depending continuously on x.
  - The remaining equation is quadratic in t with leading coefficient q(d). At x0, d = e3 and q(d) = -1 ≠ 0.
  - Its discriminant is > 0 at x0, so both stay true on a neighbourhood W of x0. There the two real roots stay
    distinct: two distinct members through p, q0, x.
- Theorem B's general form applies. ∎

Remarks:
- D19's "translates of a quadric" dictionary is now a theorem. The paraboloids (rank 2) are the linear,
  straightenable type and reach 7/5. Every central quadric (sphere = the node, cone = Wolff, hyperboloids) is
  "3 points ⇒ 2 members" and admits no straightening. Pattern D26 predicts 4/3 for all central ones. For the
  hyperboloids the integer lattice gives ~n^(4/3) full pairs (an indefinite ternary form represents a fixed
  value about N times in [-N, N]^3) [INSTINCT about K22-free subsets].
- The cutting + KST upper bound n^(7/5) holds for all of them. So in this class the question "4/3 vs 7/5" is
  exactly the question of whether "3 ⇒ 2" can be exploited.

## Theorem H (sphere tangency: null slices are linear; the lift lemma)
Setting. Oriented spheres in R^3 are points (x, r) of R^(3,1). Two of them are tangent iff |x - y| = |r - s|.
H1. Let 𝒜 be the oriented spheres tangent to the plane z = 0 and 𝒞 those tangent to z = h (h ≠ 0), oriented so
    that both families are null hyperplanes {v = 0}, {v = v0} in coordinates q = x1^2 + x2^2 + 2uv. Then
    K22-free tangencies between N spheres of 𝒜 and N of 𝒞 reach Θ(N^(7/5)).
    Proof. For a ∈ {v = 0} and c ∈ {v = v0}, q(a - c) = 0 ⟺
      u_a - |a'|^2/(2v0) = -(a'·c')/v0 + u_c + |c'|^2/(2v0).
    This is point–plane incidence after a polynomial bijection, onto all non-vertical planes. Apply Z5 (Theorem A
    mechanism). The upper bound is cutting + KST. ∎
H2 (lift). If R ⊆ B × C is a K22-free unit-distance relation and T ⊂ R is finite, then
    {((b, t), (c, t + 1)) : (b, c) ∈ R, t ∈ T}
    is a K22-free tangency relation of size |T||R|.
    Proof. Tangency holds since |b - c| = 1 = |t - (t + 1)|. A K22 forces equal t's, hence a K22 in R. ∎
Consequences [PROOF]:
- If B, C are n^(-1/3)-spread, then T = n^(-1/3) Z ∩ [0, 1) makes the lifted families well-spaced (Ñ = n^(4/3),
  spacing Ñ^(-1/4) in R^4).
- So a well-spaced bound Ñ^(α0) for K22-free sphere tangency gives |R| <= n^((4α0 - 1)/3) for the spread node.
  This beats 7/5 iff α0 < 13/10.
- Conversely, lifting H1 shows α0 >= (3γ_sp + 1)/4, where γ_sp is the exponent of doubly-spread (points and
  planes) K22-free point–plane incidences. So the route needs γ_sp < 7/5 first.
- Lattice constructions are never doubly spread: at most S^(3/2) normals by the clique bound U1.

## Literature caveat for Z5 (checked 2026-12-24) [LIT]
- For K_{s,s}-free point–plane incidences in R^3 with s = s(d, ε) LARGE, lower bounds Ω((mn)^(7/10 - ε)) or
  better are known (Brass–Knauer 2003; Balko–Cibulka–Valtr 1703.04767; Sudakov–Tomon 2207.13077; quoted in
  Milojević–Sudakov–Tomon 2401.06670). The general K_{s,s} upper bound is (mn)^(3/4) (Apfelbaum–Sharir).
- Z5's contribution is therefore s = 2 with no ε. Since the K_{2,2}-free upper bound is (mn)^(7/10) (FPSSZ,
  t = 2), this gives exact tightness for K_{2,2}. Any posted claim must be phrased that way, never as "first
  n^(7/5)". [Not checked: whether Brass–Knauer's d = 3 construction happens to be K_{2,2}-free. I could not read
  the 2003 paper.]

## What this says about the node
- Any proof of 4/3 must use the Euclidean fixed-radius structure (Theorems A, C, D). Planes, paraboloid caps and
  all Möbius-linear sphere families reach 7/5.
- No change-of-variables reduction to point–plane incidences exists (Theorem B), not even a topological one.
- In 2-D the K22-free condition is harmless (Theorem E). In 3-D it is the S^2 additive-quadruple obstruction.
  So the node is a genuinely 3-dimensional statement, consistent with Sawin's ternary obstruction.
