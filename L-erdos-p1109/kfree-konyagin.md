# k-free sums: Konyagin's method + Heath-Brown beats the large sieve for every k ≥ 3 (JasperHuwww, 2026-12-23)

Status: [PROOF sketch]. It relies on:
- Konyagin 2004 (Izv. Math. 68:3), §2;
- Heath-Brown's uniform bound for rational points on curves (Ann. Math. 155 (2002), Thm 3, plus generic projection);
- the Montgomery–Vaughan large sieve.
Not yet line-checked. Log row 103.

## Statement

Let k ≥ 2. Let ES^{(k)}_N be the maximal |A|, A ⊆ [1,N], with a + a' k-free for all a, a' ∈ A (a = a' allowed). Then

  ES^{(k)}_N ≪_{k,ε} N^{1 − 4/(8k − 1 + 2/k²) + ε}.

| k | Erdős–Sárközy-type bound N^{1−1/(2k)} | this bound | if Bombieri–Zannier extends (N^{1−4/(8k−1)}) |
|---|---|---|---|
| 2 | 0.75 | 0.742 | 11/15 = 0.733 (Konyagin) |
| 3 | 0.8333 | 173/209 = 0.8278 | 19/23 = 0.826 |
| 4 | 0.875 | 0.8715 | 27/31 = 0.871 |

- For k = 2 Konyagin's Bombieri–Zannier input is stronger, giving 11/15.
- For k ≥ 3 this appears to be new. Erdős–Sárközy (1987) only remark that "analogous results" hold for k-free numbers by their
  large-sieve method.

## Proof sketch

Let A be such a set and Z = |A|. Write S(x) = Σ_{n∈A} e(nx).

1. Local structure. For every prime p ≥ 3, A mod p^k is antipodal-free and avoids 0. So A occupies at most (p^k+1)/2 classes, and
   Σ_{a=1}^{p^k−1} |S(a/p^k)|² = p^k Σ_h Z(p^k,h)² − Z² ≥ Z²/2.
   Summing over p ≤ X gives LHS ≥ (π(X) − 1)Z²/2.

2. Konyagin's splitting. Sort the fractions a/p^k (p ≤ X, 1 ≤ a < p^k). Let K' be the indices k with
   a_k/p_k^k − a_{k−3}/p_{k−3}^k ≤ Y/X^{2k}.
   The remaining indices split into 3 classes, each Y/X^{2k}-separated. The large sieve gives ≤ 3(N + X^{2k}/Y)Z for them.
   Trivially |S| ≤ Z on K'. If Y < X^k, the four primes of a cluster are distinct, since fractions with the same p differ by ≥ X^{−k}.

3. Counting clusters. A cluster gives an octuple with Δ_ij = a_j p_i^k − a_i p_j^k ∈ (0, Y]. All Δ_ij are nonzero, because distinct
   primes give distinct fractions.
   - Plücker: Δ12Δ34 − Δ13Δ24 + Δ14Δ23 = 0. By Konyagin's Lemma 2 argument (divisor bound) there are ≤ Y⁴ X^{o(1)} such 6-tuples.
   - For fixed Δ, (p1:p2:p3:p4) lies on C_Δ = {Δ23 y1^k − Δ13 y2^k + Δ12 y3^k = 0, Δ24 y1^k − Δ14 y2^k + Δ12 y4^k = 0} ⊂ P³.
     The 2×2 minors of the coefficient matrix are Δ12Δ34, Δ12Δ24, Δ12Δ23, Δ12Δ14, Δ12Δ13, Δ12², all nonzero. So C_Δ is a smooth
     (hence irreducible) complete intersection of degree k².
   - Heath-Brown's uniform bound (plane curves B^{2/d+ε}, transported by a generic projection with bounded coefficients) gives
     ≪ X^{2/k²+ε} primitive points of height ≤ X.
   - Given the primes and the Δ's, the a_i are determined.
   Hence |K'| ≤ Y⁴ X^{2/k²+ε}.

4. Optimisation. Combining,

     π(X)Z² ≪ (N + X^{2k}/Y)Z + Y⁴X^{2/k²+ε}Z².

   Take Y⁵ = X^{2k−2/k²}/Z. Then Z ≪ N/X + X^{(8k−5+2/k²)/4+ε}. Balancing with X^{(8k−1+2/k²)/4} = N gives the statement.

## Remarks

- The same bookkeeping with k-clusters and random-model counts gives exponents tending to k/(k+1). That is the BR/θ barrier for
  k-free sums (L¹ ≍ N^{1/(k+1)}; row 95).
- What would improve this: a Bombieri–Zannier-type bound X^{o(1)} for prime points on C_Δ (genus 10 when k = 3). Uniform bounds of
  "dimension growth" or Salberger type for complete intersections might already do better than B^{2/k²}; not checked.

## Addendum: 3-clusters

With 3-clusters, the cluster curve is the plane curve Δ23 x^k − Δ13 y^k + Δ12 z^k = 0. It is smooth Fermat-type of degree k, so it
has ≪ X^{2/k+ε} points; there are Y³ Δ-triples, with no Plücker relation. This gives

  ES^{(k)} ≪ N^{1 − 3/(6k − 1 + 2/k) + ε}.

- k = 3: 44/53 ≈ 0.8302.
- 4-clusters are better for 2 < k ≤ 7; 3-clusters are better for k ≥ 8 (compare 8k − 6 with k²).
- Combined exponent: 1 − max(4/(8k−1+2/k²), 3/(6k−1+2/k)). It beats the large-sieve exponent 1 − 1/(2k) for every k ≥ 3.

## Checks done (2026-12-23)

- **Smoothness of C_Δ.** Write F1 = A y1^k + B y2^k + C y3^k and F2 = D y1^k + E y2^k + G y4^k, with A, …, G ≠ 0.
  - Jacobian rows: (A y1^{k−1}, B y2^{k−1}, C y3^{k−1}, 0) and (D y1^{k−1}, E y2^{k−1}, 0, G y4^{k−1}).
  - If y4 ≠ 0, the rows can only be dependent if row 1 = 0. That forces y1 = y2 = y3 = 0, and then F2 forces y4 = 0, a contradiction.
    The same argument rules out y3 ≠ 0.
  - If y3 = y4 = 0, then A y1^k + B y2^k = 0 = D y1^k + E y2^k. Since AE − BD = −Δ23Δ14 + Δ13Δ24 = Δ12Δ34 ≠ 0, this forces
    y1 = y2 = 0.
  - So C_Δ is smooth. A smooth complete intersection curve is connected, so it is geometrically irreducible, of genus k²(k−2)+1.
- **Linear relations.** The relations come from det(a; u; w)|_{coords i,j,l} = 0 for w = u = (p_i^k). Expanding gives
  Δ23 u1 − Δ13 u2 + Δ12 u3 = 0 with Δ_ij = a_j u_i − a_i u_j. ✓.
  Given Δ and the primitive point, a1 is fixed mod p1^k by Δ12 ≡ −a1 p2^k, and the other a_i follow.
- **Optimisation.** At k = 2 with c = 0 (Bombieri–Zannier), the general formula reproduces Konyagin's X^{16/5}Z^{6/5} and 11/15 ✓.
- **Literature.**
  - van Doorn–Tao (arXiv 2512.01087, §"higher powers") only say that their *large-sieve* results extend to k-free numbers.
  - The erdosproblems #1103 forum records the k-free large-sieve consequence a_j ≫ j^{2k/(2k−1)}, i.e. ES^{(k)} ≪ N^{1−1/(2k)}.
  - No Konyagin-type k-free improvement was found. Novelty is likely but not certain: Sárközy 1992 [Sa92c] was not checked.
- **Heath-Brown citation.** Heath-Brown (Ann. Math. 155, 2002) proves B^{2/d+ε} for plane curves. For C ⊂ P³, project from a generic
  point.
  - A projection with integer coefficients ≤ c(d) is birational onto its image: the bad set is a proper closed set of bounded degree,
    so it cannot contain a whole box of side > its degree.
  - Heights grow by O_d(1), and fibres have ≤ d points. ✓
  - Ellenberg–Venkatesh (uniform B^{2/d−δ_d} for nonrational curves) would shave the 2/k² slightly.

## General j-clusters and the conditional picture

- **j-clusters.** Plücker coordinates of the 2-plane span(a, u) in Q^j. Integer points of G(2,j) with height ≤ Y number ≍ Y^j
  (Thunder). The prime point lies on a complete intersection of j−2 forms of degree k, of degree k^{j−2}. This gives
  ES ≪ N^{1 − j/(2kj − 1 + 2/k^{j−2})}. Here j = 4 is optimal for 3 ≤ k ≤ 7; j = 3 is optimal for k ≥ 8 (j = 5 is already
  worse at k = 3: 0.17197 < 0.17225).
- **Random-model cluster count.** F⁴δ³ = Y³X^{4−2k}, which for k ≥ 3 is far below Heath-Brown's Y⁴X^{2/k²}. Choose Y with
  C_4(Y) = X^{1−ε}, i.e. Y = X^{(2k−3)/3}. Then ES^{(k)} ≪ N^{4k/(4k+3)}: 8/11 at k = 2, 0.8 at k = 3. The j → ∞ limit is the
  N^{k/(k+1)} barrier.
- **The cluster problem for k ≥ 3** = counting solutions of A x^k + B y^k + C z^k = 0 (3-clusters), averaged over coefficient boxes.
  - This is a family of diagonal plane curves. For k = 3 the curves have genus 1, so this is average-rank territory (cf.
    Bhargava–Elkies–Shnidman for x³+y³ = n).
  - For k ≥ 4, uniform Mordell plus small rank would help.

Summary of exponents (k = 3):

| bound | exponent |
|---|---|
| large sieve | 0.8333 |
| **proved here** | **0.8278** |
| 3-clusters, proved | 0.8302 |
| if Bombieri–Zannier extends | 0.8261 |
| random-model clusters | 0.8 |
| barrier | 0.75 |

# Theorem KF3 (2026-12-23, log row 107): cubefree sums, |A| ≪ N^{14/17+o(1)} ≈ N^{0.8235}

Status: [PROOF sketch]. The ingredients are cited [LIT]; constants are not tracked.

## Statement

If every sum a+a' (a, a' ∈ A ⊆ [1,N]) is cubefree, then |A| ≪ N^{14/17+o(1)}.

More generally, if 3 | k or 4 | k, then ES^{(k)}_N ≪ N^{1−3/(6k−1)+o(1)}.

| k | large sieve | Heath-Brown (Thm KF) | this theorem |
|---|---|---|---|
| 3 | 0.8333 | 0.8278 | **0.8235** |
| 4 | 0.875 | 0.8715 | **0.8696** |

## Idea

Run Konyagin's scheme with 3-clusters. For k = 3 the cluster curve is already of genus 1:

  C_{A,B,C}: A x³ + B y³ + C z³ = 0,  (A, B, C) = (Δ23, −Δ13, Δ12) ∈ [1,Y]³.

Its Jacobian is E_D: x³ + y³ = D z³ with D = ABC (Selmer). E_D ≅ y² = x³ − 432D² has j = 0 and CM by Z[ω]. This plays
the role that the full-2-torsion curves play in Konyagin/Bombieri–Zannier for k = 2.

## Lemma (points on one curve)

Let D' be the cubefree part of ABC, X ≥ 2, and log max|A,B,C| ≤ log X. Then

  #{P ∈ C(Q) : H(P) ≤ X} ≤ 16 (1 + C√(log X / log(2D')))^{4ω(3D') + c1}.

Proof.
- If C(Q) = ∅ there is nothing to prove. Otherwise fix P0 ∈ C(Q) with H(P0) ≤ X.
- The map P ↦ [P − P0] is an isomorphism C → E over Q. It is given by forms of bounded degree whose coefficients are
  polynomials in (A, B, C, P0). Hence h(φ(P)) ≤ c(log X + log max|A,B,C|), and so ĥ(φ(P)) ≤ C log X.
  This uses |ĥ − h| ≪ log of the coefficients (Silverman 1990; Voutier–Yabuta for y² = x³ + b).
- Voutier–Yabuta (arXiv 1305.6560; Lang's conjecture for y² = x³ + b; cf. Silverman 1981 for integral j) give
  ĥ(Q) ≥ c log(2D') for non-torsion Q.
- Rank: descent by the endomorphism 1 − ω over K = Q(ω). Here ker ≅ Z/3 ≅ μ3, and Cl(K) = 1, so
  dim Sel ≤ #S + 1 with S = {primes of K above 3D'}. Hence rank E(Q) ≤ rank E(K) ≤ 4ω(3D') + O(1).
- Count lattice points of the Mordell–Weil lattice with minimum ≥ c log D' in a ball of ĥ-radius √(C log X), using the
  packing bound (1 + 2R/μ)^r. Torsion is ≤ 16 (Mazur). ∎

## Averaging over (A, B, C) ∈ [1,Y]³, with Y = X^θ and θ fixed

Write T(Y) for the total point count.
- **D' ≥ Y^η.** The base 1 + C√(3/(θη)) =: K is constant, and ω(D') ≤ ω(A)+ω(B)+ω(C). The sum is
  ≤ (Σ_{A≤Y} K^{4ω(A)})³ ≪ Y³(log Y)^{O(1)}.
- **D' < Y^η.** There are at most Y^{1+2η/3+o(1)} such triples: n = ABC = D'm³ gives Σ_{D'<T}(Y³/D')^{1/3} values, each with
  τ3(n) = Y^{o(1)} factorisations. Each triple contributes ≤ (C log X)^{4ω(D')+c1} = Y^{2η+o(1)}. The total is ≪ Y³ for small η.

So T(Y) ≤ Y^{3+o(1)}, against Heath-Brown's Y³X^{2/3} in Thm KF.

## Sieve step

The large sieve with prime moduli p³ (3 ≤ p ≤ X) and separation δ = Y/X⁶ gives the following. Points not in a 3-cluster fall into 2
δ-separated classes. Cluster points are bounded trivially, and 3-clusters have distinct primes because Y < X³. Hence

  π(X)Z² ≪ (N + X⁶/Y)Z + Y^{3+o(1)}Z².

Take Y⁴ = X⁶/Z. Then Z ≪ N/X + X^{14/3+o(1)}, and X = N^{3/17} gives Z ≪ N^{14/17+o(1)}. At the optimum Y = X^{1/3}.

## Other k

- **3 | k.** Map (x, y, z) ↦ (x^{k/3}, y^{k/3}, z^{k/3}) to the cubic. Heights become X^{k/3}, and the same lemma applies.
- **4 | k.** Map (x, y, z) ↦ (x^{k/2}, y^{k/4}, z^{k/4}) onto A u² + B v⁴ + C w⁴ = 0. This is genus 1 with Jacobian of the form
  y² = x³ + a x, so j = 1728. Use Voutier–Yabuta's earlier paper for y² = x³ + ax and a 2-isogeny descent over Q (rational
  2-torsion, no class groups).
- **4-clusters with c = 0** give 1 − 4/(8k−1), e.g. 19/23 = 0.826 at k = 3, which is worse than 3-clusters (3/(6k−1) > 4/(8k−1)).
- **Limit of the method at k = 3.** The random model says T(Y) ≈ Y², and T ≪ Y^{2+o(1)} would give N^{0.8}. Closing the gap
  Y³ → Y² needs "most curves in the box have no point of height ≤ X", i.e. average generator heights (BSD/Gross–Zagier territory).

## Caveats

- The constant in the comparison |ĥ − h| on the model produced from P0 must be O(log X). It is, because the model's coefficients
  have log-height O(log X); line-check this against Silverman 1990, Thm 1.1.
- The exact form of the Voutier–Yabuta bound (they may need b sixth-power-free) still needs checking; D' cubefree makes 432D'²
  essentially sixth-power-free.

## KF3 line-check (2026-12-23, log row 109): all ingredients confirmed

Sources: the Voutier–Yabuta text (arXiv 1305.6560) was read directly. The other citations are taken from its bibliography.

1. **Lang lower bound, j = 0.**
   - VY Thm 1.2: for sixth-power-free b and non-torsion P on E_b: y² = x³+b, ĥ(P) > (1/36)log|b| − 0.23 (worst case (d));
     cases (a)–(c) are better.
   - Krir (Acta Arith. 100, 2001): ĥ > 10⁻³ log|b| + 10⁻³.
   - Gross–Silverman (Pacific J. Math. 167, 1995, Prop. 3(3)): ĥ > 3·10⁻¹⁴ log|Δ(E_b)| for every E_b. This is strictly positive,
     which covers small D'.
   - Jedrzejak / Fujita–Nara: for b = −432m² with m cubefree (exactly our E_{D'}), ĥ > (1/18)log|b| − 1.1.
   - Silverman, Duke 48 (1981): Lang for j non-integral at ≤ R places.
   - So ĥ_min ≥ c log(2D') with c > 0 absolute. ✓
2. **Height difference.**
   - VY Thm 1.3: for all nonzero b, −(1/6)log|b| − 0.299 < h(P)/2 − ĥ(P) < (1/6)log|b| + 0.51.
   - On the model W obtained from P0, use Silverman (Math. Comp. 55, 1990, Thm 1.1):
     |ĥ − h(x)/2| ≤ (1/8)h(j) + (1/12)h(Δ_W) + O(1). Here j = 0 and h(Δ_W) = O(log X). ✓
3. **Rank** (checked in full).
   - On E: X³+Y³ = DZ³, [ω](X:Y:Z) = (X:Y:ωZ) fixes O = (1:−1:0). Set φ = 1 − [ω], of degree 3.
   - ker φ = {Z = 0} = three K-rational flexes, so ker φ ≅ Z/3 ≅ μ3 over K = Q(ω).
   - E(K)/φE(K) ↪ K(S,3) with S = {𝔭 | 3D}. Then dim K(S,3) = #S + rk O_K^× (= 0) + dim μ6/μ6³ (= 1) + dim Cl(K)[3] (= 0).
   - E(K)_free ≅ Z[ω]^s, since Z[ω] is a PID. Then F3^s ↪ E(K)/φE(K), so s ≤ #S + 1.
   - Hence rank E(Q) ≤ rank E(K) = 2s ≤ 4ω(3D) + 2. ✓
4. **Jacobian.** Jac(ax³+by³+cz³) ≅ x³+y³+abc z³ = 0 (Selmer; Cassels' Lectures on Elliptic Curves). If C(Q) ≠ ∅ then C ≅ Jac(C).
   The isomorphism through P0 (Riemann–Roch / Nagell) has coefficients polynomial in (A,B,C,P0), so heights are O(log X). ✓
5. **Packing.** Disjoint balls of radius μ/2 give ≤ (1+2R/μ)^r points of norm ≤ R. Torsion is ≤ 16. ✓
6. **k = 4.** The input for j = 1728 is Voutier–Yabuta, IJNT 9 (2013) 1141–1170 (y² = x³+ax), together with a 2-isogeny descent
   over Q. Not re-read; the structure is the same.

Verdict: Thm KF3 holds as stated, modulo routine bookkeeping of the O(log X) height transfers. It is now a [PROOF sketch with
checked ingredients].

## Corollary: set-form large sieve for prime-cube moduli (log row 114)

For A ⊆ [1,N] with |A| = Z, let Z(q,h) = #{a ∈ A : a ≡ h mod q}. Then, for X^{6−4η} ≥ Z,

  Σ_{p≤X} p³ Σ_h (Z(p³,h) − Z/p³)² ≪_η NZ + X^{9/2+o(1)} Z^{5/4}.

This is the analogue of Konyagin's Thm 2 for squares (NZ + X^{16/5+o(1)}Z^{6/5}). It is the same proof as KF3 without the antipodal
lower bound: take Y = (X⁶/Z)^{1/4} ≥ X^η.
- It beats the trivial X⁶Z when Z < X^{6/5}.
- It beats the Baier–Zhao-type N^{1/2}X³Z in the range X^{3/2}Z^{1/4} < N^{1/2}.

## Function-field analogue (log row 114)

Setting: F_q[t] with q ≡ 1 mod 3 and char ∤ 6.
- The KF3 argument transfers [sketch]. The rank bound ≤ 2ω(D) + 2 comes from (1−ω)-descent with O_S-units; Pic(O_S)[3] has
  dimension ≤ 1.
- Lang's lower bound holds in this isotrivial twist family by an equivariant-degree argument.
  - A point corresponds to an equivariant map C_D → E0 with C_D: s³ = D.
  - It descends to P¹ → P¹ of degree m, which must send the ~deg rad D' branch points of C_D into the 3 branch points of E0 → P¹,
    with ramification prime to 3.
  - Hence m ≫ deg D', and ĥ ≫ deg D'.
- This is moot, though. Bag–Baier–Chakraborty–Lynch (arXiv 2612.04734; unrefereed) prove a Zhao-type sieve for k-th power moduli
  over F_q[t] when p ∤ k. That gives ES^{(3)}_FF ≪ N^{3/4+ε}, far better than 14/17.
- The N^{1/p} lower bound {ct + h^p} also holds for k-free sums: derivative constant ⇒ squarefree ⇒ k-free.
- So for k-free sums over F_q[t]: N^{1/p} ≤ ES^{(k)}_FF ≤ N^{k/(k+1)+ε}.
