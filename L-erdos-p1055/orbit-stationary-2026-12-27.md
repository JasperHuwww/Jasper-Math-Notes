# A stationary process obstruction for all fixed K

Local paper argument on `p1055_orbit_product_cover` v1, following
[the aggregate count](orbit-aggregate-2026-12-27.md) and
[the block estimate](orbit-blocks-2026-12-27.md). No Host or Lean
verification of this argument. All logs are natural.

## The reduction

Use the compact state space X = ∏_p (Z/pZ)^×, with one coordinate for
each prime. At x let S(x) consist of those p where x_p = −1, including 2.
On states with S finite use this stochastic rule P.

1. For each p in S independently pick e_p ≥ 1 with probability
   (p−1)/p^e_p and put a = ∏ p^e_p.
2. Independently refresh every y_p for p in S uniformly on the units.
   For p outside S put y_p = (x_p+1)/a in the field.

Call a probability distribution μ on X stationary if S is finite almost
surely and the new state y has law μ. Its cost is

    L(μ) = E log a = ∑_p μ(p in S) p log p / (p−1).

**Necessary condition for failure of an aggregate power saving.**
Fix C>0. Count paths of length n with prime vertices M < u_i < M² and
u_i+1 = a_i u_{i+1}, with even a_i ≥ 2 and D = ∏ a_i ≤ min(M,exp(Cn)).
If there is no stationary μ of cost ≤ C, then for some c>0 and A<∞
the count is ≤ A M² exp(−cn), uniformly in n and M.
In particular C = (4K−1)log 2 suffices for all original misses at fixed K.
Summing n ≥ m/(4K) then gives a common exceptional set of tops of size
O_K(M^(2−ε)). This does not exclude one exceptional path.

### Finite operators and path count

For Y≥2 let R be the product of primes through Y. Work on X_Y, the
units modulo R. Give each transition (a,y) out of x with a even,
a y ≡ x+1 mod R weight a^(−1−δ), δ>0. Let T be the resulting matrix,
summing parallel edges. Its row sum is

    Z(x) = H ∏_{p in S_Y(x)} (p−1)/(p^(1+δ)−1),
    H = ∑_{g≥1, gcd(g,R)=1} g^(−1−δ) ≤ 1 + Y^(−δ)/δ.

Here Y is integral. S_Y is the active set restricted to primes ≤Y.
Conditional on the row, the prime exponents have independent laws
(p^(1+δ)−1)p^(−(1+δ)e), e≥1. There is also an independent rough
factor g with the normalized H law. The refreshes are uniform as above.
These facts follow by CRT and geometric summation.

If for some Y, δ and k one has

    exp(Cδk) max_x (T^k 1)(x) < 1,                              (1)

submultiplication gives exponential decay of exp(Cδn) max T^n 1.
For M≥R each fixed residue path and word allows at most 3M²/(DR)
possible terminal integers by u₀ = D u_n − B, 0≤B<D. Each terminal
determines the path. Since D^δ ≤ exp(Cδn), summing over at most R
starting residues gives the claim. For M<R, n ≤ log₂ M by D≤M,
so increasing the constant covers the remaining finite cases.

### What follows if every finite test fails

Take δ_j ↓ 0 and integers Y_j → ∞ so fast that log H_j = o(δ_j).
Take n_j → ∞. Failure of (1) supplies a starting state for which the
total weight W of paths of length n_j is ≥ exp(−Cδ_j n_j). Normalize
these path weights by W to a probability Q. Let P_j be the row-normalized
chain with the same initial state. The log likelihood ratio is exactly
∑ log Z(x_i) − log W. In particular

    KL(Q || P_j) + δ_j ∑_i E_Q ∑_{p in S_Y(x_i)} log p
        ≤ n_j (Cδ_j + log H_j),                                (2)

since (p^(1+δ)−1)/(p−1) ≥ p^δ. All row normalizers for each fixed j
are bounded above and bounded away from zero.

Pick i uniformly from 0,...,n_j−1. By the chain rule for relative
entropy and Pinsker's inequality, the joint law of (x_i,a_i,x_{i+1})
is within o(1) in total variation of sampling x_i with its Q marginal
and taking a fresh P_j row. Indeed the average conditional divergence
given the past is ≤ Cδ_j + log H_j. The first and last state marginals
of the sampled edge differ by at most 1/n_j in total variation.

Pad all absent coordinates by 1. Pass to a subsequence of the marginal
laws on X converging on every finite cylinder. For the limit μ, (2)
gives E_μ ∑_{p in S} log p ≤ C by finite truncation, so S is finite a.s.
For the sharper bound, replace log p in (2) by

    f_δ(p) = log((p^(1+δ)−1)/(p−1)) / δ.

This follows from the same likelihood identity before the inequality.
At each fixed p this tends to p log p/(p−1). Truncating to finitely many
p first gives L(μ) ≤ C. No uniform integrability of the original path
costs has been assumed.

To check stationarity on any fixed cylinder choose B above its primes.
In a fresh row the probability g ≠ 1 is ≤ H_j−1. The probability under
the input marginal of any active p > B is ≤ (C+o(1))/log B, by (2).
For μ it is ≤ C/log B. On discarding these events the update can be
replaced by the rule ignoring primes above B, with error bounded by the
discarded probability. For fixed B this modified update depends only on
the input through B and the finite set of geometric laws converges in
total variation. Take j → ∞ then B → ∞. This proves stationarity with
the exact rule P, including the dependence of every inactive coordinate
on the entire multiplier.

## Converse for the finite tests

If μ is stationary with L=L(μ)<∞, let A_n be its length n multiplier
word and X₀ the initial state. Given the full current state, every possible
edge (a,y) has probability exactly 1/a. Only finitely many coordinates
are refreshed. Conditional on X₀, a complete lifted path therefore has
probability 1/D. Its entropy averaged over X₀ is nL. One can code the
random outcomes with a countable alphabet of multipliers and refreshed
residues, so no differential entropy occurs.

Given X₀ and the word, at most ∏_{p|D}(p−1) lifted paths are possible.
At each p never dividing a multiplier the evolution is deterministic.
At a prime that is refreshed, all refreshes except the last are forced
by the next occurrence of p. Indeed the state immediately before the next
refresh is −1 and every intervening affine update is invertible modulo p.
Thus

    nL − E ∑_{p|D} log p ≤ H(A_n | X₀) ≤ H(A_n).

The loss is o(n). For fixed B the primes through B contribute O_B(1).
The remainder costs at most n E ∑_{p in S, p>B} log p, which divided
by n tends to zero as B → ∞. In fact H(A_n)/n → L. To see the upper
bound, given D the offset B' ∈ [0,D) determines the word by the
[decoding lemma](orbit-blocks-2026-12-27.md), applied with a modulus
including all primes of D. The entropy of D is o(n). For the primes
through a fixed cutoff, the summed exponents have means O(n), hence
entropies O(log(n+1)) each by the geometric entropy bound. The rough
part is encoded by the n individual rough parts g_i. Their entropy per
letter tends to zero since H(a) ≤ 2 E log a + log ζ(2) < ∞ and the
map a ↦ g_i is constant on a growing initial segment. More explicitly
encode the exact a when above the cutoff and a single symbol otherwise.
This gives H(A_n) ≤ H(D)+E log D = nL+o(n).

For **any fixed** Y,δ, every word in this law has a realization mod R.
Consequently by the entropy bound for a weighted sum,

    log (∑_{x in X_Y} (T^n 1)(x)) ≥ H(A_n) − (1+δ)nL ≥ −δnL−o(n).

If L ≤ C this contradicts (1) by taking n to be arbitrarily large
multiples of k. Thus (1) for some Y,δ,k is **equivalent** to nonexistence
of a stationary law of cost ≤ C. This converse concerns the finite tests
only. A realization by compatible residues supplies no actual prime path.

## Large prime factors are necessary at every sufficiently large scale

There is a pathwise restriction, using the uniform good-block contraction
in [the block argument](orbit-blocks-2026-12-27.md). Fix an integer
C₀ ≥ 2. In the first 2t steps put V = t log log t / log t and let
D_{>} be the part of D supported on primes above √t with multiplicity.
For every initial state from which the process is defined almost surely,

    Pr(log D ≤ C₀t and log D_{>} ≤ .01 V | X₀) ≤ exp(−.04 V)

for all sufficiently large t depending on C₀. Indeed, take Y ≥ exp(C₀t).
Every multiplier in the event is Y-smooth. Given X₀ the projection
retaining the word and states through Y loses no possible refresh
choices on the event. All higher coordinates evolve deterministically.
Thus each contributing projected path has probability 1/D and the
finite estimate applies directly.

The right side is summable in t. Under a stationary law of finite cost
the time average of log a has an almost surely finite limit by the
ergodic theorem, with no ergodicity assumption. Apply Borel–Cantelli
for every integer C₀ and choose C₀ large enough for each trajectory.
Almost surely, for **every** sufficiently large integer t,

    log D_{>} > .01 t log log t / log t.

Fatou's lemma and stationarity now imply

    liminf (log t / log log t) ∑_{p>√t} μ(p in S) p log p/(p−1) ≥ .005.

This rules out a finite second log moment and also the weaker weighted
moment of the block argument by the same dyadic summation. The lower
bound still tends to zero before rescaling and permits finite first cost.

## Return times and a universal bound on each activation probability

Write A_p for the event x_p = −1 and α_p for its stationary probability.
For every stationary law as defined above, even before imposing finite cost,

    0 < α_p ≤ 2/p.

First, almost every starting state has only finite active sets on all
finite positive-probability continuations. This follows by stationarity
at countably many times and the countability of choices at each good
state. Until p is active, take every active exponent equal to p−1.
This is a positive-probability choice at each such step. Fermat's
theorem gives a ≡ 1 mod p, so x_p advances by 1. In at most p−2 steps
one reaches −1 from any unit. Integration and stationarity imply
α_p > 0. This argument also applies to every stationary component.

Condition on A_p at time zero. Let τ be the first return time, starting
at 1. Just after the transition, the refreshed coordinate is uniform on
the p−1 units, independently of the remaining coordinates. Run the other
coordinates using the same random choices for every possible refreshed
value, as long as that value has had no return. Until return the other
updates do not depend on this coordinate. On the surviving values the
map from the refreshed value to the current p-coordinate is affine with
nonzero slope. Thus at most one new value returns at each time. This
coupling can stop when no survivors remain, so no evolution on an
undefined infinite active set is needed. It gives

    Pr(τ > k | A_p) ≥ 1 − k/(p−1)     for 0 ≤ k ≤ p−2.

By summation E(τ | A_p) ≥ p/2. The events that the most recent hit
up to time N was at time N−k, for k=0,...,N, are disjoint and have
probabilities α_p Pr(τ > k | A_p). Hence α_p E(τ | A_p) ≤ 1 and
the claimed upper bound follows. For p=2 both inequalities are equalities.

The sign matters. This controls returns that are too fast, while a
contradiction to finite cost would require ruling out very slow returns
for sufficiently many p. The translation choices above have no useful
uniform probability as p increases.

[The activation argument](orbit-activation-2026-12-27.md) gives an explicit
lower bound α_p ≥ exp(−exp(O((log log p)²))) by using smaller primes as
well as the coordinate at p. The bound does not force infinite cost.

## Next question

**Follow-up.** The [three-block comparison](orbit-all-costs-2026-12-27.md)
answers the finite-cost question below negatively on paper. The question
describes the gap at the time of this reduction.

Can a stationary law of finite cost exist at all? The law would have
finite average log multiplier but its word entropy rate would equal
that average exactly. The geometric exponents and uniform refreshes
cannot be replaced by adversarial choices such as following the
all-doubling word forever. The unresolved step is to force enough
activations at large primes under this one stationary law. Even a
negative answer would settle the aggregate question only. Pointwise
exclusion, including the pure doubling case, would still be needed.
