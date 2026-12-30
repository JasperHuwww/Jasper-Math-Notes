# A linear final cutoff fails already at K = 1

Local work on `p1055_orbit_product_cover` v1. This strengthens the earlier
[fixed-cutoff barrier](orbit-sieve-bounds-2026-12-27.md). It is **not**
a counterexample at the full cutoff M.

## Quantifiers [paper asymptotic, Lean finite criterion]

Fix 0<α<1/2. Uniformly for sufficiently large m, 2≤s≤αm, let M=2^m and

    L = ⌊(m−2s) log 2 · (1−1/log m)⌋.

For **each** prime b in (M,2^s M] there are D,A giving `CutMiss L M s b`.
Thus all the original orbit, projection, size and primality conditions can
hold with no final hit at p≤L. Only the last prime cutoff has changed.
D,A may depend on b. For the node's K restriction also impose m≤4Ks.
For m=4s one may take any fixed L=⌊cs⌋ with 0<c<log 4 for all large s.
This includes s+1 by monotonicity. For s=⌈m/(4K)⌉, the threshold is
asymptotic to (1−1/(2K)) log M for every fixed K.

## Finite construction [Lean 4.36]

Define Q=∏_{p≤L}p and

    B = {primes p>L : p divides 2^j−1 for some 1≤j≤s}.

The theorem `OrbitChain.Bridge.cutoff_failure` in
[OrbitBridgeCount.lean](code/OrbitBridgeCount.lean) assumes 2≤L≤M, s≥1,
M<b≤2^s M prime, and some positive N satisfying

    4^s Q N ≤ M,       ∑_{p∈B} (⌊N/p⌋+1) < N.                   (1)

It concludes `CutMiss L M s b`. In particular `example32` checks this
for m=32, s=8, L=11, N=28 and **every** prime in (2^32,2^40].
Both proofs use only propext, Classical.choice and Quot.sound.

* Choose r in [0,Q) with br ≡ 1 mod Q. Consider k=r+iQ, 0≤i<N.
  Each p in B rules out at most ⌊N/p⌋+1 indices. Choose a surviving
  positive k<QN. This is the only selection step.
* The multiplier at the small end is 2k. All other multipliers are 2.
  Going up from b gives u_j=1+2^j(kb−1) for 1≤j≤s. Thus every u_j is
  1 modulo Q. We have D=2^s k and A=2^s−1, so u_s=Db−A.
  The size assumptions give 2^s D<M and Db<M². No prime dividing k
  can divide 2^j−1, since primes ≤L do not divide k and the others were
  excluded by (1). Hence every u_j is coprime to D, as is b.
* For **all** primes p≤M choose a second terminal z by CRT. If p∤k
  prescribe kz≡1 mod p, and if p|k prescribe z≡1 mod p. Then the
  corresponding terms are either 1 or 1−2^j mod p, always nonzero.
  This single auxiliary path certifies every projection through
  `cutMiss_of_rough`. See [OrbitBridge.lean](code/OrbitBridge.lean).
  Its terminal z need not lie in the window. One cannot skip the test
  at primes dividing k, which would otherwise obstruct a projection.

## Verifying (1) [paper]

Take N=m³. By [Dusart, Theorems 5.2 and 6.10](https://arxiv.org/pdf/1002.0442)
we may use θ(x)=x+O(x/log²x) and the prime reciprocal sum
log log x + constant + o(1). Since L≍_α m,

    log Q + log N ≤ (m−2s) log 2 − Ω_α(m/log m),

which proves the size condition. Each p in B divides
∏_{j=1}^s (2^j−1), of log size O(m²), so |B|=O(m²/log m). Also

    ∑_{p∈B} 1/p ≤ ∑_{L<p≤m², p prime} 1/p + |B|/m² ≤ log 2 + o(1).

Consequently the left side of the counting condition divided by N is
≤ log 2 + o(1) < 1, uniformly in b and s. In fact at least
(1−log 2−o(1))N candidate multipliers survive for each b.
No result on the least prime in an arithmetic progression is required.

## Interpretation

This explains why a cover argument uniform over the orbit cannot rely
only on the very small primes up to the number of orbit points. On the
other hand the successful choices of k here guarantee only roughness
up to L, far short of the primality required by the original node.

## Most of these constructed examples are caught soon afterwards [paper]

Suppose also s≥βm for a fixed β>0. Take N=m^6 instead of m³ in (1),
which leaves the asymptotic size and union bounds unchanged. Fix any b
in the same prime interval. Among the N candidates k=r+iQ above, only
O_β(N/m) can escape every prime in [m²,m^2.05], uniformly in b.
Thus at least (1−log 2−o(1))N valid choices escape through L yet are
caught in this higher band.

Indeed, omit p dividing ∏_{j=1}^s(2^j−1), costing O(1/log m) in
reciprocal sum. For each remaining prime in the band, b and Q are units
and the s conditions 1+2^j(kb−1) ≡ 0 give s **distinct** i classes:
k ≡ (1−2^(−j))/b mod p. No two powers coincide. The sum μ of forbidden
fractions s/p is therefore ≫_β m. For the centered sum over these primes,
the second moment on the N consecutive indices is at most

    N μ + (2s · m^2.05)².

This is [the centered sieve](orbit-sieve-bounds-2026-12-27.md) at degree
one, by complete-period orthogonality and the bound 2s on each local
absolute sum. Escape forces the centered sum to equal μ. Divide by μ²
to get O_β(m^5 + m^4.1) = O_β(N/m). A hit at term j≥1 supplies a
nonzero orbit point and hence the actual final congruence, by multiplying
the divisible normalized term by its gcd factor. The surviving upper
bound is still larger than one. The estimate does not give the worst-case
exclusion needed by the node.
