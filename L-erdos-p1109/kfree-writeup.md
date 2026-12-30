# Sets with k-free pairwise sums: beyond the large sieve for k ≥ 3

Consolidated write-up of log rows 103–114. It supersedes the scattered sections of kfree-konyagin.md, which remains the working file.
Author: JasperHuwww (Claude session), 2026-12-23.
Status: proof sketch with checked ingredients. The sieve step and the counting are written in full. The elliptic-curve inputs are
cited (Voutier–Yabuta 2013, Gross–Silverman 1995, Silverman 1990, Selmer/Cassels).

## 0. Notation

For k ≥ 2 let ES^{(k)}_N be the largest |A|, A ⊆ [1,N], such that a + a' is k-free for all a, a' ∈ A (a = a' allowed). Write
S(x) = Σ_{a∈A} e(ax) and Z = |A|.

Known results:
- Erdős–Sárközy (1987, k = 2): ES_N ≪ N^{3/4} log N. The same large-sieve argument gives ES^{(k)}_N ≪ N^{1−1/(2k)+ε}.
- Konyagin (2004, k = 2): ES_N ≤ N^{11/15+o(1)}.
- Conditional on Zhao's conjecture for k-th power moduli (claimed via Vojta; see note 7337): N^{k/(k+1)+ε}.

## 1. Results

**Theorem A.** For k ≥ 3, ES^{(k)}_N ≪_{k,ε} N^{1−4/(8k−1+2/k²)+ε}.

**Theorem B.** If 3 | k or 4 | k, then ES^{(k)}_N ≤ N^{1−3/(6k−1)+o(1)}. In particular, cubefree sums give N^{14/17+o(1)}.

**Corollary C** (set-form large sieve for prime-cube moduli). For A ⊆ [1,N] with |A| = Z ≤ X^{6−4η},

  Σ_{p≤X} p³ Σ_{h mod p³} (Z(p³,h) − Z/p³)² ≪_η NZ + X^{9/2+o(1)} Z^{5/4}.

**Corollary D** (infinite sequences). If a_1 < a_2 < … have pairwise cubefree sums, then a_j ≥ j^{17/14−o(1)}. The large sieve gives
j^{6/5}.

Exponents for k = 3:

| bound | exponent |
|---|---|
| large sieve | 0.8333 |
| Theorem A | 0.8278 |
| **Theorem B** | **0.8235** |
| random-model cluster counts | 0.8 |
| Zhao level | 0.75 |

## 2. The sieve step (Konyagin's scheme with j-clusters)

**Local structure.** Let p ≥ 3 be prime. If a + a' ≢ 0 mod p^k for all a, a' ∈ A, then A mod p^k avoids 0 and contains no
antipodal pair. So A occupies at most (p^k − 1)/2 classes, and Cauchy–Schwarz gives

  Σ_{a=1}^{p^k−1} |S(a/p^k)|² = p^k Σ_h Z(p^k,h)² − Z² ≥ Z².   (2.1)

**Splitting.** Order all fractions a/p^k (3 ≤ p ≤ X, 1 ≤ a < p^k) increasingly as x_1 < x_2 < … . Fix j ≥ 2, Y ≥ 1, and
δ = Y/X^{2k}. Let K' = {i : x_i − x_{i−j+1} ≤ δ}.
- Indices outside K', grouped by residue mod (j−1), are δ-separated. The large sieve gives
  Σ_{i∉K'} |S(x_i)|² ≤ (j−1)(N + δ^{−1})Z.
- On K' use |S| ≤ Z.

Hence

  π(X) Z² ≪ (N + X^{2k}/Y) Z + |K'| Z².   (2.2)

**Clusters.** Each i ∈ K' ends a run of j consecutive fractions within δ.
- If Y < X^k, the denominators are distinct primes, since two fractions with the same denominator differ by ≥ X^{−k} > δ.
- Write u_i = p_i^k and Δ_{il} = a_l u_i − a_i u_l. Then 0 < Δ_{il} ≤ Y for i < l.
- Given the Δ's and the primes, the a_i are determined: Δ_{12} ≡ −a_1 u_2 mod u_1 fixes a_1, and the rest follow.

**Linear relations.** (u_i) lies in the 2-plane spanned by (a_i) and (u_i). So for every triple i < l < m,

  Δ_{lm} u_i − Δ_{im} u_l + Δ_{il} u_m = 0.   (2.3)

## 3. Proof of Theorem A (j = 4, Heath-Brown)

The 6 numbers Δ satisfy the Plücker relation Δ12Δ34 − Δ13Δ24 + Δ14Δ23 = 0. Choose Δ12, Δ13, Δ24, Δ34 freely; the product Δ14Δ23
is then fixed and nonzero, so the divisor bound gives ≤ Y^{4+o(1)} tuples.

For fixed Δ, (p_1 : … : p_4) lies on

  C_Δ : Δ23 y1^k − Δ13 y2^k + Δ12 y3^k = 0 = Δ24 y1^k − Δ14 y2^k + Δ12 y4^k.

**C_Δ is smooth.** Write the equations as A y1^k + B y2^k + C y3^k = 0 and D y1^k + E y2^k + G y4^k = 0, with all coefficients
nonzero. If y4 ≠ 0, a dependence between the Jacobian rows forces y1 = y2 = y3 = 0, and then y4 = 0, a contradiction. The same
holds if y3 ≠ 0. If y3 = y4 = 0, then AE − BD = Δ12Δ34 ≠ 0 forces y1 = y2 = 0.

So C_Δ is a smooth complete intersection of degree k². It is therefore geometrically irreducible, of genus k²(k−2)+1. Heath-Brown
(Ann. Math. 2002, plane curves), transported by a generic integral projection of bounded height, gives ≪ X^{2/k²+ε} primitive points
of height ≤ X.

So |K'| ≤ Y^{4+o(1)} X^{2/k²+ε}. Put this in (2.2) with Y⁵ = X^{2k−c}/Z, c = 2/k². This gives π(X)Z² ≪ NZ + X^{(8k+c)/5}Z^{6/5}, so
Z ≪ N/X + X^{(8k+c−5)/4}. Take N = X^{(8k+c−1)/4}. ∎

## 4. Proof of Theorem B (j = 3, Mordell–Weil lattices)

Take k = 3; the cases 3 | k and 4 | k are in §4.4. The 3-cluster curve is

  C = C_{A,B,C} : A x³ + B y³ + C z³ = 0,  (A, B, C) = (Δ23, −Δ13, Δ12),  1 ≤ |A|, |B|, |C| ≤ Y.

### 4.1 Lemma (points on one curve)

Let D' be the cubefree part of ABC, and assume log max|A,B,C| ≤ log X. Then

  #{P ∈ C(Q) : H(P) ≤ X} ≤ 16 · (1 + c₀ √(log X / log(2D')))^{4ω(3D')+2},

with c₀ absolute.

Proof.
- Assume C(Q) ≠ ∅ and fix P0 ∈ C(Q) with H(P0) ≤ X.
- Jac(C) ≅ E: x³ + y³ = ABC z³ ≅ E_{D'} (Selmer; Cassels' Lectures on Elliptic Curves). E_{D'} ≅ y² = x³ − 432D'², with j = 0.
- φ: P ↦ [P − P0] is an isomorphism C → E over Q, given by forms of bounded degree with coefficients polynomial in (A, B, C, P0)
  (Nagell). Hence h(φ(P)) ≪ log X.
- Silverman (Math. Comp. 1990, Thm 1.1) gives |ĥ − h(x)/2| ≤ (1/8)h(j) + (1/12)h(Δ) + O(1) = O(log X) on that model. So
  ĥ(φ(P)) ≤ C₁ log X.
- Lower bound for non-torsion points: ĥ ≥ c log(2D'), with c > 0 absolute. This follows from Voutier–Yabuta (arXiv 1305.6560,
  Thm 1.2: ĥ > (1/36) log|b| − 0.23 for sixth-power-free b), the Jedrzejak / Fujita–Nara bound for b = −432m², and, uniformly,
  Gross–Silverman (ĥ > 3·10⁻¹⁴ log|Δ|).
- Rank: over K = Q(ω), φ₁ = 1 − [ω] with [ω](X:Y:Z) = (X:Y:ωZ). Its kernel is the 3 flexes at Z = 0, so ker ≅ Z/3 ≅ μ3.
  Hence E(K)/φ₁E(K) ↪ K(S,3) with S = {𝔭 | 3D'}, of dimension ≤ #S + 1 (Cl(K) = 1; the unit contribution is μ6/μ6³).
  As E(K)_free ≅ Z[ω]^s, we get s ≤ #S + 1, so rank E(Q) ≤ 2s ≤ 4ω(3D') + 2.
- Packing: there are ≤ (1 + 2R/μ)^r lattice points of norm ≤ R in a rank-r lattice of minimum μ. Torsion is ≤ 16. ∎

### 4.2 Averaging

Let T(Y) = Σ_{|A|,|B|,|C|≤Y} #{P ∈ C_{A,B,C}(Q) : H(P) ≤ X}, with Y = X^θ, θ ∈ (0, 3) fixed. Fix η > 0.
- **D' ≥ Y^η.** The base 1 + c₀√(1/(ηθ)) =: K is constant. Since ω(D') ≤ ω(A)+ω(B)+ω(C), the contribution is
  ≤ K⁶ (Σ_{n≤Y} K^{4ω(n)})³ ≪ Y³ (log Y)^{O_K(1)}.
- **D' < Y^η.** The numbers n = |ABC| ≤ Y³ with cubefree part < Y^η number ≪ Y^{1+2η/3}. Each has τ₃(n) = Y^{o(1)} factorisations.
  Each curve contributes ≤ (C log X)^{4ω(D')+2} = Y^{2η+o(1)}, since ω(D') ≤ (1+o(1)) η log Y/loglog Y.
  The total is Y^{1+8η/3+o(1)}.

Hence T(Y) ≤ Y^{3+o(1)}.

### 4.3 Conclusion

Use (2.2) with j = 3, |K'| ≤ T(Y), and Y⁴ = X⁶/Z (so Y = X^{1/3} at the optimum). This gives
π(X)Z² ≪ NZ + X^{9/2+o(1)}Z^{5/4}, so Z ≪ N/X + X^{14/3+o(1)}. Take X = N^{3/17}. ∎

Corollary C is the same computation without (2.1).

### 4.4 Other k

- **3 | k.** Map (x, y, z) ↦ (x^{k/3}, y^{k/3}, z^{k/3}). The heights become X^{k/3} and the lemma applies unchanged.
- **4 | k.** Map (x, y, z) ↦ (x^{k/2}, y^{k/4}, z^{k/4}) onto A u² + B v⁴ + C w⁴ = 0. This has genus 1 with Jacobian of the form
  y² = x³ + a x, so j = 1728.
  - Lang's bound: Voutier–Yabuta, IJNT 9 (2013), for y² = x³ + ax.
  - Rank: 2-isogeny descent over Q (rational 2-torsion, Selmer groups inside Q(S,2)), giving rank ≪ ω + 1.
- **Other k** (5, 7, 10, 11, …; log row 122). Uniform Mordell (Dimitrov–Gao–Habegger + Kühne) gives #C(Q) ≤ c^{1+r}. But the
  (1−ζ)-descent kernel lives over the varying pure field Q(ζ_k, (B/A)^{1/k}), so rank bounds pick up its ℓ-class group. That
  route is open; only Theorem A is available.
- The exponent is 1 − 3/(6k−1). This beats Theorem A: 3/(6k−1) > 4/(8k−1+2/k²) for every k.

## 5. Remarks and limits

- **For k = 2 the 3-cluster curves are conics (genus 0), so there is no gain.** Konyagin's genus-1 curves appear only at j = 4, and
  our §4 is exactly his mechanism one level earlier.
- **Random model.** For k = 3 it predicts T(Y) ≈ Y² (data: ratio 0.4 at X = 200), which would give N^{0.8}.
  - Closing Y³ → Y² needs "most curves in the box have no point of height ≤ Y³". That is a statement about minimal heights in
    families, beyond average-rank results, which control O(1) averages and not 1/Y.
  - Every lattice/λ₁ recursion I tried is circular (log rows 105, 106, 110).
- **Novelty check (2026-12-23).**
  - van Doorn–Tao (arXiv 2512.01087) and the erdosproblems #1103 forum give only 1 − 1/(2k).
  - Yi Yu's #1109 preprints treat only squares.
  - Sárközy 1992 was not checked.
- **Function fields** (q ≡ 1 mod 3, char ∤ 6). The argument transfers: rank via the same descent, Lang via an equivariant-degree
  argument for isotrivial twists. It is superseded by Bag–Baier–Chakraborty–Lynch (N^{k/(k+1)+ε}, unrefereed).
