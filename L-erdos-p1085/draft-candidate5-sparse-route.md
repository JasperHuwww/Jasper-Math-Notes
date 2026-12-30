# Draft candidate 5: lattice Cayley-SSW below the density threshold. Structure and limits.

Status: POSTED 2026-12-23 with user approval as note 7339 (proof_idea, SSW node), in a slightly
condensed version of the text below. Node: p1085_pm63_shared_sphere_witness_flags.
Follows note 7330. All items are [PROOF] unless tagged otherwise.

Setting. S_m = Z^3 ∩ sqrt(m) S^2, N = |S_m| = m^(1/2+o(1)).
- X(A) = #{proper quadruples x + y = x' + y' != 0 in A}.
- T'_z(A) = the number of those with a vertex at z.
- Note 7330 gives X(S_m) << m^(5/6+eps), hence lattice Cayley-SSW whenever |D| >= m^(5/12+eps).
- Open: sparse D. For rational configurations (m = L^2) this is the general case.

## 1. Boxes and frame lattices
- A proper rectangle in S_m together with its antipodal image is an inscribed box with vertices
  (±e1 ± e2 ± e3)/2, where (e1, e2, e3) is an orthogonal integer frame with Σ|e_i|^2 = 4m.
- The 6 faces are the proper rectangles. The 6 diagonal rectangles have sum 0 and are excluded.
- The box at z with primitive orthogonal directions F = (f1, f2, f3) is the orbit of z under the
  reflections in the planes f_i^⊥. Hence:
    a box at z with frame F exists  <=>  2z ∈ L_F = Z f1 + Z f2 + Z f3 with all coefficients nonzero.
  The coefficients are a_i = 2z·f_i/|f_i|^2.
- Only two divisibilities need checking. If h1 | 2z·f1 and h2 | 2z·f2, then
  2z - a1 f1 - a2 f2 = a3 f3 is integral, and f3 is primitive, so a3 ∈ Z.
- Frame arithmetic. Let g, g', g'' be the contents of f1×f2, f2×f3, f1×f3. Then
    |f1|^2 = g g'',  |f2|^2 = g g',  |f3|^2 = g' g'',  [Z^3 : L_F] = g g' g''.
  Proof: h1 h2 = g^2 h3 and its cyclic analogues; multiply them in pairs.
  Example: F = ((1,1,1), (1,-1,0), (1,1,-2)) gives (g, g', g'') = (1, 2, 3).
- So X(m) ≍ Σ_F r_{L_F}(4m), and T'_z ≍ #{F : 2z ∈ L_F}.

## 2. Pointed lower bound
Claim: for m = d^4 with d odd, z = d^2 e1 has T'_z(S_m) >= m^(1/4 - o(1)), whereas N = m^(1/2 ± o(1)).
- Proof. Take F = d·O, where O ∈ SO(3, Q) has denominator exactly d. These come from primitive
  quaternions of norm d, and there are >> d of them.
- Then a_i = 2 f_{i1} ∈ Z, and the vertices Σ ±f_{i1} f_i = d^2 O^T S O e1 lie in S_m
  (S a sign matrix).
- The box is nondegenerate when column 1 of O has no zero entry, which holds for all but
  O(d^eps) of the O. Each box is counted by at most 24 of the O.
- Consequences:
  (a) Pointwise, T'_z is NOT m^(o(1)); it is m^(o(1)) only on average.
  (b) Any argument "T'(D) <= |D| max_z T'_z" has floor |D| >= m^(1/4). The best possible gain from
      that route is 5/12 -> 1/4.
  (c) m = d^4 is a perfect square, and z = d^2 e1 is an axis direction. So this case occurs among
      rational configurations.

## 3. Constants
- Take D = C+ ∪ C-, two antipodal horizontal lattice circles in S_m, each with k points.
- Then E(D) = 18k^2 - 18k ≈ 4.5|D|^2. The mixed block alone gives 12k^2 - 12k.
- So "E(D) <= 4|D|^2" is not universal. This is harmless: SSW tolerates any fixed C0, because
  K -> infinity with c.

## 4. Planar model: the involution is essential
- Invert at z. Rectangles at z become the triples on lines l_w, where l_w is the line through
  o_w ∈ B perpendicular to o_w - z_P, and q, q' ∈ B are swapped by the involution
  α_q α_q' = -d_w^2.
- Dropping the involution leaves the pinned right-angle count #{(o, q) : ∠(z_P, o, q) = 90°}.
  This can be ≍ |B|^(4/3).
- Construction: the map p ↦ {x : (x - p)·p = 0} is a bijection onto the lines missing 0. So take
  any Szemerédi–Trotter-extremal (points, lines) and add the feet of the perpendiculars from 0.
- So Szemerédi–Trotter-type input alone caps at X(A) << |A|^(7/3). Any proof must use the
  involution.

## 5. The 5/6 barrier is intrinsic
- At (t, h), with R = 4m - t^2 h, a face carries a rectangle iff R^2 = u^2 + h s^2 with s != 0.
- Equivalently, R has a divisor r > 1 represented primitively by an AMBIGUOUS form of
  discriminant -4h (a class of order <= 2).
- This gives back exactly N(4m) = #{a c t^2 + a k x^2 + c k y^2 = 4m}.
- [LIT: Waibel 2012.04311 Lemma 14, after Blomer] The uniform ternary bound
  |r(Q,n) - r(spn Q,n)| << (sqrt N/(det Q)^(1/6)) (n^(13/28)/N^(1/7) + ...) does not help here.
  - For Q = diag(ac, ak, ck) in the bad box (level about m, det about m^2), the error is about
    m^(41/84).
  - The trivial bound there is m^(1/6).
- So a gain needs cancellation on average over this family of weight-3/2 theta series.

## Post-ready text (<= 2048 chars)

[SSW, lattice Cayley model below the 7330 threshold: structure and limits. PROOF unless marked]
Setting: D ⊆ S_m = Z^3 ∩ sqrt(m)S^2, |D| < m^(5/12). Rational configurations (m = L^2) make this the general case.
(1) Boxes. A proper rectangle plus its antipode is an inscribed box. A box at z with primitive orthogonal directions f1,f2,f3 exists iff 2z ∈ L_F = Zf1+Zf2+Zf3 with nonzero coefficients; two divisibilities |f_i|^2 | 2z·f_i suffice. With g,g',g'' the contents of f1×f2, f2×f3, f1×f3: |f1|^2=gg'', |f2|^2=gg', |f3|^2=g'g'', and [Z^3:L_F]=gg'g''.
(2) Pointed counts are large. For m=d^4 (d odd) and z=d^2 e1, every rotation d^(-1)F with denominator d (from quaternions of norm d) gives a box at z. So T'_z >= m^(1/4-o(1)), while N = m^(1/2+o(1)). Hence "T'(D) <= |D| max_z T'_z" can at best give |D| >= m^(1/4).
(3) Two antipodal lattice circles give E(D) ≈ 4.5|D|^2. Harmless, since SSW tolerates any fixed constant.
(4) After inversion at z, rectangles at z are triples on lines l_w with an involution. Without the involution, pinned right angles reach |B|^(4/3): add the feet of the perpendiculars to any Szemerédi–Trotter-extremal configuration. So incidence bounds alone stop at X(A) << |A|^(7/3).
(5) The 5/6 barrier is intrinsic. A face at (t,h) carries a rectangle iff 4m - t^2 h has a divisor > 1 represented by an ambiguous form of discriminant -4h, which gives exactly #{ac t^2 + ak x^2 + ck y^2 = 4m}. Blomer/Waibel's uniform ternary bound (2012.04311, Lemma 14) gives about m^(41/84) per form in the bad box, worse than the trivial m^(1/6).
Needed: cancellation on average over the family diag(ac,ak,ck), or a structural argument across all vertices at once for sparse D.
