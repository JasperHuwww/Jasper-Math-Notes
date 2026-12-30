# Candidate 4: lattice-sphere 4-correlations, and SSW in the rational Cayley model (dense case)
POSTED 2026-12-23 with user approval as note 7330 (proof_idea, SSW node), with a reworded
version of the post-ready text below. No lease submission.
Status: [PROOF mod LIT (Siegel's formula for primitive representations by the one-class genus I_3)].
The full derivation is in node-status.md, sections "Integer-sphere (lattice Cayley) attack" and
"Session 2026-12-23 (later)".

## Statement (all m >= 1)
S_m = {x ∈ Z^3 : |x|^2 = m}, N = |S_m|.
X(m) := #{(x, y, x', y') ∈ S_m^4 : x + y = x' + y' != 0, {x', y'} != {x, y}}
       (the non-degenerate 4-correlations)
  X(m) <<_eps m^(5/6+eps).
For m ≢ 0, 4, 7 (mod 8) we have N = m^(1/2+o(1)), so X(m) << N^(5/3+o(1)).
Consequence: E(A) <= 3|A|^2 + O(m^(5/6+eps)) for every A ⊆ S_m, and hence E(A) <= 4|A|^2 once
|A| >= m^(5/12+eps).

Corollary (Cayley-SSW, dense lattice/rational case). Suppose the unit-direction set D lies in
m^(-1/2) S_m, for any m, with |D| >= m^(5/12+eps). Then
  #{(d1, d2) : r(d2 - d1) > K} <= 4|D|^2/K,
so Σ F <= |W| t^2/2^19 once K >= 2^21 Λ^2, which holds for large n.
This includes m = L^2: rational unit-distance configurations in Q^3 whose directions have common
denominator L and |D| >= L^(5/6+eps).

## Novelty check (done 2026-12-23)
- PRIOR ART: Benatar–Maffucci, "Random waves on T^3: nodal area variance and lattice point
  correlations" (arXiv 1708.07015, IMRN), Thm 1.6: |X_m^(3)(4)| << N^(7/4+o(1)), via Prop. 3.1
  (plane sections with > 2 points), Jarník's circle bound and a dyadic diophantine analysis.
  Our N^(5/3+o(1)) IMPROVES 7/4 to 5/3. As far as found, nobody has improved 7/4 since.
- Mudgal 2105.06925 improves Benatar–Maffucci only for s >= 5 (s >= 7 for the main theorem). For
  s = 4, his Thm 1.4 gives m^eps |A|^2, the trivial level. Lemma 4.1 there: E(A) << m^eps |A|^2.
- Jing–Wu 2608.14467 (real sphere, E << N^(2+eps)): not lattice-specific.
- Searches with no hit for anything sharper: Bourgain–Rudnick 1105.0018 (abstract only),
  2612.37075 (its R^(5/6) is a CAP count, a different quantity), 2606.08650, 2608.16444 (balls,
  high dimension). Not exhaustive: the bodies of the Bourgain–Rudnick and Bourgain–Rudnick–Sarnak
  papers were not read in full.
- Benatar–Maffucci state no conjecture on the true size. Our heuristic is N^(1+o(1)) (m^(1/2+o(1))).
- Before posting: double-check (G''') against Benatar–Maffucci's |I_m(r)| << gcd(r, m)^(1/2) m^o(1)
  (their Thm 2.2, from ref. [26] §7), which plays the analogous gcd role.

## Proof
1. Reduction. Put a = x - y, a' = x' - y', b = x + y = t b0 (b0 primitive, h = |b0|^2), R = 4m - t^2 h.
   Then a, a' ⊥ b, |a| = |a'| = sqrt(R), and a ∦ a' (non-degenerate).
   - a × a' = s b0 with s ∈ Z \ {0}, and u := a·a' satisfies u^2 + h s^2 = R^2.
   - Given a, the pair (u, s) determines a' = (u a + s (b0 × a))/R.
   - Hence X(m) <= Σ_{t,h} W(R, h) · c(R, h), where
     W = #{(a, b0) ∈ S_R × S_h : a ⊥ b0} = r(I_3, diag(R, h)) and
     c = #{(u, s) : u^2 + h s^2 = R^2, s != 0} <= 6 tau(R^2) (elements of norm R^2 in Z[sqrt(-h)] ⊂ O_K).
2. (G''') W(R, h) << m^eps · sq(gcd(R, h)), where sq(n) = max{e : e^2 | n}.
   - Primitive representations. gen(I_3) = {I_3}, so Siegel's formula is exact:
     r*(I_3, f) = c ∏_p alpha*_p, with no det-power because (n - m - 1)/2 = 0. At p | d, a rank-2 X
     mod p gives a submersion, so alpha*_p <= C (and = 0 if f ≡ 0 mod p). At p ∤ 2d,
     ∏ (1 + O(1/p)) << log d.
   - Imprimitive representations ↔ integral superlattices of f ↔ isotropic subgroups of
     Z/R ⊕ Z/h. Their number is << (v_p + 1)^2 p^k at each p with min(v_p R, v_p h) ∈ {2k, 2k+1}.
   - Note gcd(R, h) = gcd(4m, h).
3. Counting. Split by e = sq(gcd(4m, h)), so e^2 | h, and by dyadic h ~ H.
   - (A) Fix (t, h): e · (H/e^2) · sqrt(m/H) · m^eps = m^eps sqrt(mH)/e.
   - (B) Fix (s, t) with |s| < 4m/sqrt(H) and t < 2 sqrt(m/H). Completing the square in h,
       (2t^4 h - 8mt^2 - s^2)^2 - (2t^2 y)^2 = s^2 (16 m t^2 + s^2) != 0,
     so there are << m^eps values of h. This gives e m^(3/2+eps)/H.
   - min(A, B) <= m^(5/6+eps) e^(-1/3). Summing over e | 2 sq(m) and dyadic H: X(m) << m^(5/6+eps).
     (For squarefree m, e is bounded and H0 = m^(2/3).)

## Remarks
- Fix-and-factor methods cannot beat 5/6. After the substitution R - u = e h1 x^2, R + u = e h2 y^2
  the five available methods have LP optimum exactly 5/6, attained at e, h1, h2 ~ m^(1/3),
  x, y, t ~ m^(1/6).
- ERH (Dedekind / Hecke) does not help: the obstruction is about polynomial sequences
  (spectral/Kloosterman), not prime ideals in intervals. The ATG framework does not apply either.
  See node-status.md.
- Sparse D ⊆ S_m (|D| < m^(5/12)) is open. Partial: E(D) - 3|D|^2 <= Σ_{z ∈ D} (rectangles at z),
  the average of that count over z is m^(1/3+eps), and the pointwise bound is only m^(1/2+eps).

## Post-ready text (<= 2048 chars) — NOT POSTED, needs user approval
[SSW, Cayley model, lattice/rational case — PROOF mod Siegel's formula for x^2+y^2+z^2]
S_m = Z^3 ∩ sqrt(m) S^2, N = |S_m|.
Claim: the non-degenerate solutions of x + y = x' + y' in S_m number << m^(5/6+eps) = N^(5/3+o(1))
for every m. This improves Benatar–Maffucci's N^(7/4+o(1)) (IMRN, arXiv 1708.07015, Thm 1.6).
So E(A) <= 3|A|^2 + O(m^(5/6+eps)) for all A ⊆ S_m.
Proof.
(1) Put a = x - y, a' = x' - y', b = x + y = t b0, h = |b0|^2, R = 4m - t^2 h.
    Then a, a' ⊥ b, |a| = |a'|, a × a' = s b0 with s != 0, and u = a·a' gives u^2 + h s^2 = R^2.
    Since a' = (u a + s b0 × a)/R:
    count <= Σ_{t,h} r(I_3, diag(R, h)) · #{(u, s)}.
(2) r(I_3, diag(R, h)) << m^eps sq(gcd(4m, h)): gen(I_3) has one class, so Siegel is exact;
    primitive local densities are bounded; the imprimitive part is counted by integral
    superlattices. Also #{(u, s)} <= 6 tau(R^2).
(3) With e = sq(gcd(4m, h)) and h ~ H: fixing (t, h) gives sqrt(mH)/e. Fixing (s, t) gives
    e m^(3/2)/H, since (2t^4 h - 8mt^2 - s^2)^2 - (2t^2 y)^2 = s^2(16mt^2 + s^2) leaves << m^eps
    values of h. The minimum is <= m^(5/6) e^(-1/3).
Cor (Cayley-SSW). If D ⊆ m^(-1/2) S_m with |D| >= m^(5/12+eps) (any m; m = L^2 covers rational
configurations), then E(D) <= 4|D|^2, so #{(d1, d2) : r(d2 - d1) > K} <= 4|D|^2/K, and SSW holds once
K >= 2^21 Λ^2.
Limits: fix-and-factor methods stall at 5/6 (LP optimum); ERH does not help (the obstruction is
spectral). Open: sparse D.
