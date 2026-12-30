# Growth tests without dyadic windows

Local research for `L-erdos-p1055`, node `p1055_orbit_product_cover` v1.
The equivalences in §§1–2 are local Lean proofs. They use no graph
enumerations. The growth assertions themselves are open.

## 1. Arbitrary descending chains

[OrbitGlobal.lean](code/OrbitGlobal.lean), theorem
`OrbitChain.Global.orbit_cover_iff_growth`, gives the following
equivalent statement of the [node as recorded locally](code/OrbitChain.lean).

For every integer k ≥ 1 and every sufficiently large s, every sequence
of s+1 primes with u_(i+1) dividing u_i+1 and 2u_(i+1) ≤ u_i+1 satisfies

    u₀ ≥ 2^(ks).                                                 (G)

There is no lower cutoff on the last prime, common dyadic window, or
product restriction. Equivalently consider strictly decreasing prime
chains with the divisibility condition, since a proper divisor is at
most half. The large-s threshold may depend on k. This asks for
superexponential growth in the length, uniformly over chains.

**Localization.** Suppose u₀ < 2^(ks), s ≥ 32k. Write t_j = ⌊log₂ u_j⌋
and minimize t_j + 2kj over 0 ≤ j ≤ s. At a minimizer i put t=t_i.
The inequality u_j−1 ≥ 2(u_(j+1)−1) gives t ≥ s−i. Also
t+2ki < ks, so i < s/2. Set

    m = ⌊t/2⌋ + 1,      d = ⌊t/(8k)⌋.

Then i+d ≤ s, s ≤ 4m and m ≤ 8kd. For 0 ≤ j ≤ d, minimality gives
t_(i+j) ≥ t−2kj ≥ 3t/4 > m as t ≥ 16. The primes are decreasing
and u_i < 2^(t+1) ≤ 2^(2m). Thus this interval is a Path at 2^m
with d edges, contradicting the [sublinear criterion](orbit-chain-reduction-2026-12-27.md)
at parameter 8k once s is sufficiently large. This proves necessity.

Conversely, a missed orbit for parameter K gives a descent of length
s with u₀ < 2^(2m) ≤ 2^(8Ks). Use (G) with k=8K, since s ≥ m/(4K).
This proves sufficiency. Both directions use the actual quantified
statements without assuming any growth estimate.

## 2. Pure doubling chains

[OrbitGrowth.lean](code/OrbitGrowth.lean), theorem
`OrbitChain.Balance.noPure_iff_growth`, treats each k ≥ 4 and C ≥ 0
separately. A ladder of length L and base n means that 1+2^j n
is prime for every 0 ≤ j ≤ L. The following two conditions are equivalent.

* For all sufficiently large m, there is no ladder lying in
  (2^m,2^(2m)) with 2L < m ≤ kL+C.
* For all sufficiently large L, every ladder satisfies

      n ≥ 2^((2k−1)L+2C).                                        (P)

For the easy direction the largest term of an offending ladder gives
2^L n < 2^(2m). Cancel 2^L. Conversely suppose L ≥ 8 and n violates
(P). Let t=⌊log₂(2^L n)⌋, so L ≤ t < 2(kL+C). Choose

    m = ⌊t/2⌋+1,    r = min(L,⌊(m−1)/2⌋),    w = 2^(L−r)n.

Then L < 2m, 2r < m and m ≤ kr+C. For r < L use 4r ≥ m, since
m ≥ 5. We have m+r ≤ t, so 2^r w ≥ 2^(m+r). The top
1+2^L n is strictly below 2^(t+1) by parity, hence below 2^(2m).
The final r+1 terms give a ladder with base w in the required open
interval. In particular m tends to infinity with L. This proves the
quantified converse without assuming that the original ladder's
smallest term is in the window. By `pure_miss` a ladder in this
window with 2r < m produces a genuine missed orbit.

The full node requires (P) for every fixed k,C by
`OrbitChain.Balance.necessary`. The proof uses the freedom to enlarge
K in the full statement. At the single parameter K=1, C=0 and k=4,
the pure obstruction corresponds exactly to the exponent 7L.

## 3. Application with a restricted alphabet

The [finite path bound](orbit-balance-2026-12-27.md) restricts K=1
misses with power-of-two ratios up to 256 to a run containing all but
46 steps, for s ≥ 59273. Taking k=4, C=184 in §2 would ask for
7L+368. The actual preceding edges allow a smaller sufficient exponent.
Write t=i−L and z=s−i, where i is the lower endpoint index and
L is the run ending there. Then t,z ≤ 23. Put n=u_i−1. We have

    2^i n ≤ u₀−1 < 2^(2m),    2m ≤ 8(L+t+z).

If t ≥ 3 the three edges directly before the run have product ≥128.
Indeed the last is a nonfinal non-two, so it is 8, 32 or 128.
If it is 32 the product is at least 2·2·32. Otherwise the first of
the three cannot have residue 2 mod 15 by the one-way transition,
so the product is at least 8·2·8. The inequality u_j−1 ≥ a_j(u_(j+1)−1)
therefore saves four more bits when t ≥ 3. In both cases

    n < 2^(7L+341).

The theorem `OrbitChain.Balance.obstruction` in
[OrbitBoundary.lean](code/OrbitBoundary.lean) checks this argument.
Its companion `cover341` applies a lower bound 2^(7L+341) to the
original orbit, needing it only for L in [s−46,s]. It assumes the
explicit finite dichotomy `Tested`. The conditional statement does
not supply that growth bound or exclude general mixed ratios.
