# K_{2,2}-free point–plane incidences in R^3 are Θ(n^{7/5}) — self-contained write-up (draft, 2026-12-24)
Status: [PROOF]. The only part cited is the standard cutting upper bound (§4). Posted in short form as ProofMesh
notes 7361/7363. Novelty: a literature check (MST 2401.06670, Sudakov–Tomon 2207.13077, FPSSZ, the 2410.03702
survey) found no K_{2,2} construction for d = 3; not exhaustive.

Notation:
- |·| is the Euclidean norm.
- For w ∈ Z^3 \ {0}, prim(w) = w / gcd(w).
- For a prime p and ℓ ∈ F_p^3 \ {0}:
  - Λ0(ℓ) = {a ∈ Z^3 : ℓ·a ≡ 0 (mod p)} (index p);
  - L(ℓ) = Z ℓ~ + p Z^3 (index p^2), where ℓ~ is any integer lift.
- For x ∈ P^2(F_p): L_x = Z x~ + p Z^3 (index p^2).

## 1. The packing problem
α(S, N) := max |A| over sets A ⊂ Z^3 of pairwise non-proportional primitive vectors with |a| <= S and
|prim(a × a')| >= N for all a ≠ a'.

Theorem 1. α(S, N) ≍ min(S^{3/2}, S^4/N^2) for C√S <= N <= S^2/C.
(The lower bound is proved in full at N ≍ S^{5/4}, which is all that §3 uses. The range N >= S^{5/4}
is a sketch in §2.3.)

### 1.1 Upper bounds
(U1) Clique bound, for N > C√S.
- Γ_a := a^⊥ ∩ Z^3 has covolume |a| <= S. By Minkowski it contains v ≠ 0 with |v| <= C√S.
- If a, a' ∈ A both lie on v^⊥, then a × a' ∥ v, so |prim(a × a')| = |prim(v)| <= C√S < N.
  Contradiction.
- So each plane v^⊥ with |v| <= C√S holds <= 1 point of A. Hence |A| <= #{v : |v| <= C√S} <= C' S^{3/2}.
(U2) Cap bound.
- Let G := 2S^2/N >= 1 and take a prime q ∈ (G, 2G].
- For a ≠ a' ∈ A: gcd(a × a') <= |a × a'|/N <= S^2/N < q, and a × a' ≠ 0. So a, a' are not
  proportional mod q.
- A therefore injects into P^2(F_q): |A| <= q^2 + q + 1 <= 5G^2 = 20 S^4/N^2.

### 1.2 Lower bound at N ≍ S^{5/4} (the key construction)
Theorem 2. There is an absolute c1 > 0 such that for every large prime p there is A as above with:
- |A| >= 0.9 p;
- S = 2 p^{2/3};
- N = c1 p^{5/6}.
So |A| ≍ S^{3/2} and N ≍ S^{5/4}.

Lemma 2.1 (choice of ℓ*). There is ℓ* ∈ P^2(F_p) with λ1(L(ℓ*)) >= p^{2/3}/4 and λ1(Λ0(ℓ*)) >= p^{1/3}/4.
- A nonzero c ∈ L with |c| < p^{2/3}/4 < p is not in pZ^3, so it determines ℓ* = [c]. This excludes
  <= (p^{2/3}/2 + 1)^3 <= p^2/7 choices.
- A nonzero v ∈ Λ0 with |v| < p^{1/3}/4 satisfies ℓ*·v ≡ 0 with v ≢ 0. Each v excludes the p + 1
  points of the line v^⊥. That is <= (p^{1/3}/2 + 1)^3 (p + 1) <= p^2/7 choices.
- Since 2p^2/7 < p^2 + p + 1, some ℓ* survives.
Fix ℓ*. Write L = L(ℓ*), Λ0 = Λ0(ℓ*), and ℓ0 = {x ∈ P^2(F_p) : ℓ*·x = 0} (p + 1 points).

Lemma 2.2 (cross products land in L). Let a, a' ∈ Λ0 be independent mod p, and c := prim(a × a').
- Then c is primitive and c ∈ L. Every x ∈ Z^3 with x ⊥ c lies in Λ0.
- Proof:
  - mod p, a × a' is a nonzero vector orthogonal to the plane span(a, a') = ℓ*^⊥, so it equals λℓ*
    with λ ≠ 0;
  - p ∤ gcd(a × a'), so c ≡ λ' ℓ* with λ' ≠ 0, i.e. c ∈ L;
  - if x·c = 0 then λ' ℓ*·x ≡ 0, so x ∈ Λ0.

Definition. Call a ∈ Λ0 ∩ B(S) BAD if a ⊥ c for some primitive c ∈ L with |c| < N; otherwise GOOD.
Corollary 2.3. If a, a' ∈ Λ0 are independent mod p and a is GOOD, then |prim(a × a')| >= N
(by Lemma 2.2, applied with c = prim(a × a')).

Lemma 2.4. #BAD <= p/10 for c1 small and p large.
Lattice counting fact (Henk): #(Γ ∩ B(R)) <= 2^{k-1} Π_{i<=k} (2R/λ_i + 1) for a rank-k lattice Γ.
1. For primitive c ∈ L, Γ_c := c^⊥ ∩ Z^3 has rank 2 and covolume |c|.
   - By Lemma 2.2, Γ_c ⊂ Λ0, so λ1(Γ_c) >= p^{1/3}/4. Also λ1 λ2 >= |c|.
   - Hence #(Γ_c ∩ B(S)) <= 2 + 8S/λ1 + 8S^2/|c| <= 2 + 64 p^{1/3} + 32 p^{4/3}/|c|.
2. L has λ_i >= p^{2/3}/4, so #{c ∈ L : 0 < |c| < R} <= 4(8R/p^{2/3} + 1)^3, and this is 0 for
   R <= p^{2/3}/4.
   - At R = N: <= C c1^3 p^{1/2}.
   - Dyadic summation: Σ_{c∈L, 0<|c|<N} 1/|c| <= C N^2/p^2 = C c1^2 p^{-1/3}.
3. #BAD <= Σ_c #(Γ_c ∩ B(S)) <= C c1^3 p^{1/2} (2 + 64 p^{1/3}) + 32 p^{4/3} · C c1^2 p^{-1/3}
   = O(p^{5/6}) + 32 C c1^2 p.
4. Choose c1 with 32 C c1^2 <= 1/20. ∎

Lemma 2.5 (short representatives). Every x ∈ ℓ0 has a primitive a ∈ Z^3 with a ≡ λ x~
(λ ∈ F_p^*) and |a| <= 1.25 p^{2/3} <= S.
- Minkowski: covol(L_x) = p^2, so L_x has v ≠ 0 with |v| <= (6p^2/π)^{1/3} < 1.25 p^{2/3} < p.
- So v ∉ pZ^3, i.e. v ≡ λ x~ with λ ≠ 0. Also p ∤ gcd(v), so a := v/gcd(v) is in the class of x.

Proof of Theorem 2.
- The classes x ∈ ℓ0 are pairwise disjoint sets of points.
- By Lemma 2.5 each class contains a point of B(S). A class with no GOOD point contains a BAD one,
  so there are <= p/10 such classes (Lemma 2.4).
- Pick one GOOD point in each of the remaining >= 0.9p classes.
- Points from distinct classes are independent mod p, so Corollary 2.3 gives |prim(a × a')| >= N.
  They are non-proportional over Q, being in distinct classes. ∎

### 2.3 Sketch for N >= S^{5/4} (cap bound tight)
- Take p ≍ N^2/S. Then S <= p^{2/3}, so most classes have <= 1 point of B(S).
- Same-class pairs a ≡ λa' satisfy a × a' ∈ pZ^3 \ {0}; there are <~ (S^2/p)^3 << S^3/p of them (as
  in P5).
- Bad points: by the same computation <~ S^2 N^2/p^2, which is a small fraction of S^3/p when
  p >= C N^2/S.
- Keep the good points of Λ0 ∩ B(S) and delete one point of each same-class pair. This gives
  >~ S^3/p ≍ S^4/N^2 points.

## 3. K_{2,2}-free point–plane incidences
Theorem 3. For infinitely many M there are M points and <= M planes in R^3 whose incidence graph is K_{2,2}-free
and has >= c M^{7/5} incidences. By padding, the same holds for all large M.

Construction.
- A from Theorem 2. Let K := ⌊N/2⌋ and P := Z^3 ∩ [0, K)^3.
- Planes: H := {π_{a,e} = {z : a·z = e} : a ∈ A, e ∈ a·P}.
Counts.
- m = K^3 and I = |A| K^3 (each z lies on exactly one plane per normal).
- n <= Σ_a (|a|_1 K + 1) <= |A| (2√3 S K + 1).
- With |A| ≍ p, S ≍ p^{2/3}, K ≍ p^{5/6}: m ≍ p^{5/2}, n <~ p^{5/2}, I ≍ p^{7/2} = (p^{5/2})^{7/5}.
K_{2,2}-free.
- Planes with the same normal are parallel.
- If z ≠ z' ∈ P lie on π_{a,e} ∩ π_{a',e'} with a ≠ a', then z' - z ⊥ a, a', so
  z' - z ∈ Z prim(a × a') \ {0} and |z' - z| >= N.
- But diam P = √3(K - 1) < N. ∎

## 4. Matching upper bound [PROOF-sketch, standard]
- A (1/r)-cutting of the n planes gives O(r^3) simplices, each crossed by <= n/r planes.
- KST inside cells: I <= m (n/r)^{1/2} + n r^2.
- Points lying on cutting planes reduce to point–line incidences inside a plane (Szemerédi–Trotter).
- Total I <~ m^{4/5} n^{3/5} + m + n (plus the dual term). At m = n this is n^{7/5}.
- Compare FPSSZ (JEMS 2017), Theorem 1.2 with d = 3, t = 2.
So max I = Θ(n^{7/5}) for balanced K_{2,2}-free point–plane configurations in R^3.

## 5. Corollaries
- (Inversion) Invert at a point O off all planes. This gives K_{2,2}-free points vs spheres through O with
  Θ(n^{7/5}) incidences.
- More generally, every Möbius-linear 3-parameter sphere family reaches Θ(n^{7/5}). These are spheres through a
  point, orthogonal to a real sphere (e.g. centred on a plane, via (x, y, z) ↦ (x, y, x^2 + y^2 + z^2)),
  or cutting a fixed sphere in great circles.
- In contrast, UNIT spheres centred on a plane give Θ((mn)^{2/3}): K1' for the upper bound, and an ST grid on a
  radius-1/2 hemisphere, where the sections are vertical planes, for the lower bound.
- For Erdős #1085: the K22-free unit-sphere bound m^{4/3} loglog, if true, must use the fixed radius. The
  cutting + KST bound n^{7/5} is sharp for every Möbius-linear sphere family.
