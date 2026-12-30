# SSW in the Cayley model reduces to sphere energy
POSTED 2026-12-23 with user approval as note 7316 (proof_idea, SSW node), compressed to 2048 chars.

Node: p1085_pm63_shared_sphere_witness_flags (SSW). Status: draft for discussion with the user.
Labels: [PROOF] = full argument below. [LIT] = cited, not re-checked.

## Setting
SSW hypotheses as in the node. In particular t = c n^(1/3) loglog n, k = t^3/(256 n), and the good
threshold is K = k/4. good(y,x,b) means more than K light common neighbours, and
Sum F = Σ_y #{(x,b) in L(y)^2 : good(y,x,b)}.
Cayley hypothesis (extra): there is D ⊂ S^2 with |D| <= Lambda·t such that u - w is in D for every
w in W and u in U with dist w u = 1.

## Lemma 1 [PROOF]
Sum F <= |W| · #{(d1,d2) in D^2 : r(d2 - d1) > K} <= |W| E(D)/K,
where r(w) = |D ∩ (D + w)| and E(D) = #{d1 + d2 = d3 + d4}.
Proof:
- Write x = y + d1, b = y + d2. A common neighbour v = x + e1 = b + e2 gives e1, e2 in D with
  e1 - e2 = d2 - d1, and v determines e1. So codeg_U(x,b) <= r(d2 - d1).
- (x,b) -> (d1,d2) is injective for fixed y. Markov: Σ_w r(w)^2 = E(D).
- The light condition is not needed.

## Lemma 2 [PROOF]: energy on the sphere is a count of antipodal pairs on circles
- For 0 < |s| < 2, a + c = s with a, c on S^2 forces a, c onto the small circle C_s (the plane
  x·s = |s|^2/2), and c is the antipode of a on C_s. So r_{A+A}(s) = 2 a(C_s), where a(C) is the
  number of A-pairs antipodal on C.
- Hence E(A) <= N^2 + N + 4 Σ_C a(C)^2, with Σ_C a(C) <= N^2/2.
- For any k0: E(A) <= (2 k0 + 1) N^2 + N + 4 Σ_{2^j >= k0} 4^(j+1) #{C : a(C) >= 2^j}.

## Corollaries
1. [PROOF] Cayley-SSW holds whenever E(D) <= 2^-19 K t^2. Since c is free, E(D) <= C0 |D|^2 (loglog)^3
   for one fixed C0 suffices.
2. [PROOF] Unconditional structured cases.
   - D on M circles: E <= (3M + 2) N^2.
   - D on a degree-g curve with no circle components: E <= (g + 2) N^2.
   - At most k1 points of D on every circle: E <= (k1 + 2) N^2.
   - Unions: E(A ∪ B)^(1/4) <= E(A)^(1/4) + E(B)^(1/4).
   So Cayley-SSW holds if D = (M circles) ∪ (k1-sparse part) with
   16 (3M + k1 + 4) Lambda^2 <= 2^-19 K.
3. [PROOF of the implication] If k-rich circles on S^2 obey Szemerédi–Trotter up to a summable loss,
   J_k <= C (N^2 L(k)/k^3 + N/k) with Σ_j L(2^j)/2^j finite (e.g. polylog L), then E(D) = O(N^2)
   and Cayley-SSW follows.
   Contrast: in the general model the per-y planar-grid configuration defeats CST with a log loss.
   The Cayley structure is what makes the dyadic losses summable.
4. [PROOF modulo LIT] Jing–Wu (arXiv 2608.14467, 2026 preprint): E(X) <<_eps N^(2+eps) on S^2.
   Hence Cayley-SSW holds for t >= C_eps n^(1/3+eps). In the Cayley model the gap is n^eps, versus
   n^(2/27) for the general model (T3).

5. [PROOF] Density means 3-fold energy. In the Cayley model, counting 3-step walks in W (|W| <= n,
   min degree t/2) gives E_3(D) >= t^6/(64 n) >= (c^3 (loglog n)^3/(64 Lambda^3)) |D|^3. The lattice
   sphere has E_3 about N^3 L(1,chi)^3, which is the source of the Erdős loglog.
6. [PROOF] E_2(A) <= (N E_3(A))^(1/2), by Cauchy–Schwarz on Bohr means of |Σ e(a·xi)|^(2j).
   - A sharp E_3 bound on S^2 (C N^3 (loglog)^3) would settle the Cayley case of the main theorem
     directly, and would also imply Cayley-SSW.
   - SSW needs only the L^4 statement, which has slack (conjecturally O(N^2) with no arithmetic loss).
     The direct route needs the arithmetically sharp L^6 statement. This is a structural argument
     that the SSW split moves the difficulty to the easier exponent.

## What remains open
- Precision: SSW needs N^2 (loglog)^3, not N^(2+eps). Partitioning loses a constant factor per level,
  so the method's own N^eps is intrinsic.
- The open core is circles carrying between (loglog N)^3 and N^(2/7) antipodal pairs.
- Even the lattice-sphere family (the extremal one) would need equidistribution of lattice points
  over plane sections at that precision.
- Every special case of SSW is formally vacuous if the main theorem is true. These lemmas only show
  which tools a proof of SSW can use.
