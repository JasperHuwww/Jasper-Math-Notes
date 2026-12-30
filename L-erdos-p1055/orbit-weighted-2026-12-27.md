# A superlinear prime cutoff still misses some orbits

Local work on `p1055_orbit_product_cover` v1, following the
[linear construction](orbit-bridge-2026-12-27.md). The asymptotic argument
in this note is a paper proof. The finite orbit implication and the
small example have separate Lean proofs. The original node remains open.

## Statement

Write log for the natural logarithm, and let

    A₂ = ∏ over primes ℓ of (1 − 1/(ℓ(ℓ−1))).

Fix an integer K ≥ 1 and a real a satisfying

    0 < a < ((4K−2) log 2 − A₂)/(2 log 2).                    (1)

For all sufficiently large integers s put m = 4Ks, M = 2^m and
L = ⌊s (log s)^a⌋. For **every** prime b in (M, 2^s M] we have
`CutMiss L M s b`. In particular one may take a = 0.7 at K = 1.
For this numerical choice the first four factors of the product
at ℓ = 2,3,5,7 already suffice. The result rules out every fixed
linear cutoff by monotonicity. It leaves a large gap to L = M.

Even without the estimate for A₂ one can replace A₂ in (1) by 1
by fixing every prime up to (1+η)s in the progression below.
This still gives a positive exponent at K = 1.

## 1. The finite test

Use the multiplier 2k at the small end and doublings elsewhere. Put

    1 ≤ k < 2^(m−2s),   D = 2^s k,   A = 2^s−1,
    u₀ = b,   uⱼ = 1 + 2^j(kb−1)   (1 ≤ j ≤ s).

Let Xₚ(k) be the indicator that p divides at least one of u₁,…,uₛ.
Let B be the primes p > L dividing at least one 2^j−1 for 1 ≤ j ≤ s.
For a nonempty finite set S of permitted k and nonnegative rational
weights W, it suffices to show

    ∑_{k∈S} W(k) [∑_{p≤L} Xₚ(k) + ∑_{p∈B} 1_{p|k}] < ∑_{k∈S} W(k).    (2)

Indeed some k then has both sums zero. If p≤L divides k and 2^j−1
it would divide uⱼ, so all primes dividing k pass the safety test.
Thus every uⱼ is coprime to D. The auxiliary terminal from the earlier
construction still certifies every projection up to M. For each p≤M
it uses kz ≡ 1 if p∤k, and z ≡ 1 otherwise. Only the actual uⱼ
need to pass the final tests up to L.

See `OrbitChain.Bridge.rough_bridge` in [OrbitBridge.lean](code/OrbitBridge.lean)
and `weighted` in [OrbitWeighted.lean](code/OrbitWeighted.lean), after
clearing denominators in (2). The same module checks m=28, s=7,
b=268435459 and k=4864. Every term avoids all primes through 1320.
The next prime, 1321, divides u₃ = 10445360580601.

## 2. Fixing the small primes

Put H = (4K−2) log 2, λ = log s, and τ = log λ. Choose fixed constants

    a < a₁,   2a₁ log 2 < γ₀ < γ < H − (1+η) A₂

with η > 0 sufficiently small. Let Q be the product of primes p ≤ s/λ
and also of odd primes p ≤ (1+η)s for which 2 has order p−1, counting
each prime once. The set S consists of the permitted k with kb ≡ 1 mod Q.
This arithmetic progression has length T ≥ exp((γ+ε)s) for some ε>0
and all large s. Its terms pass every test at p | Q.

Here is the only density input beyond the prime number theorem.
The limsup of the sum of log p for full-order primes p≤x, divided
by x, is at most A₂. Fix finitely many prime indices ℓ. For 2 to have
full order, p cannot split completely in any of the fields
ℚ(ζ_ℓ, 2^(1/ℓ)), ignoring finitely many ramified primes. For a subset
with squarefree product d, simultaneous splitting is complete splitting
in ℚ(ζ_d, 2^(1/d)). This follows by Bézout on the exponents. The field
has degree d φ(d) since 2 is unramified in the cyclotomic field
(remove a factor 2 from d if needed) and X^d−2 is Eisenstein at a
prime above 2. The splitting test and degree also follow from §3 and
(3.4) of [Fan and Pollack](https://arxiv.org/pdf/2505.05601).
Apply the ordinary fixed-field [Chebotarev density theorem](https://arxiv.org/pdf/1803.02823#page=1)
and partial summation to each field. Inclusion-exclusion bounds the
limsup by the finite product. Now enlarge the finite set of indices.
No uniform error in d, GRH or lower bound for full-order primes is used.
Thus log Q ≤ ((1+η)A₂+o(1))s, as claimed.

Write P for the primes p≤L outside Q. For p in P the forbidden set
in the k-coordinate is

    { b⁻¹(1−2^(−j)) mod p : 1 ≤ j ≤ s }.

Its density is βₚ = min(s, ordₚ(2))/p. Uniformly, 1−βₚ ≥ δ for a
constant δ>0 depending on η. Indeed, any proper order is at most
(p−1)/2. Full orders in P have p>(1+η)s. We will use

    μ = ∑_{p∈P} βₚ ≤ (a+o(1)) s τ/λ,    |P| = O(s λ^(a−1)).          (3)

The primes up to s contribute O(s/λ). The rest contribute at most
s times the prime reciprocal sum from s to L, which is
s log(1+aτ/λ) + O(s/λ²), up to rounding. These prime estimates and
the ones below follow from [Dusart, Theorems 5.2 and 6.10](https://arxiv.org/pdf/1002.0442).

## 3. Cancellation for centered products

Let hₚ = Xₚ − βₚ. We prove that for some constants c>0 and θ<1,

    |average_{i∈I} ∏_{p∈U} hₚ(v+wi)| ≤ exp(−c s/λ^θ)                 (4)

uniformly for nonempty U ⊆ P with |U| ≤ 2d+1, d = ⌈a₁ s τ/λ⌉,
any integer interval I of length N ≥ exp(γs), and step w coprime
to all primes in U. The starting integer v is arbitrary. In particular
this also covers the subprogressions used for the tail in (2).

### Local correlation

In the affine coordinate y = 1−bk, the forbidden set consists of the
first min(s,r) powers of 2⁻¹, r = ordₚ(2). On the nonzero field elements,
the sum of absolute values of its normalized multiplicative Fourier
coefficients is O(log p). Indeed, each character of the cyclic subgroup
of order r has (p−1)/r extensions and the normalized coefficients for
each extension acquire a factor r/(p−1). On that subgroup the nonzero
frequencies t have coefficient at most 1/(2 min(t,r−t)) by the geometric
sum formula, and the zero frequency is bounded by 1.

Extend all characters by zero at y=0. After centering and removing the
principal character the pointwise remainder is bounded by 1/(p−1)
off zero and by 1 at zero. In a product of J shifted copies of hₚ,
replacing every factor by its nonprincipal part costs O(J/p) in the
complete average. Both the original and the replacement are bounded
by 1, since the replacement on the units subtracts the mean on the
units. For pairwise distinct shifts mod p, each resulting character
product is a primitive multiplicative character evaluated on a
polynomial with J distinct roots and multiplicities in [1,p−2].
Here “primitive” means a generator of the character group. This
polynomial cannot be a (p−1)-st power. The [Weil bound in Chang,
Theorem 1.5](https://math.ucr.edu/~mcc/paper/DubProc.pdf#page=2)
therefore gives an absolute normalized bound

    O(J/p) + J (C log p)^J / √p.                                   (5)

The number of distinct roots, rather than total polynomial degree,
is important. This estimate is p^(−1/2+o(1)) uniformly for
J ≤ λ^θ with θ<1 because log p ∼ λ throughout P.

### Removing blocks by shifts

Put D′ = ∏_{p∈U} p. Then log D′ ≤ (2a₁+o(1))s τ. Choose ξ>0
with γ₀+2ξ<γ and ξ<γ₀. If D′<exp(ξs), the complete average is zero
by CRT and centering, so the error is at most D′/N. Otherwise
multiply primes until the first product q₀≥exp(ξs), so
log q₀ ≤ ξs + O(λ). Group the rest greedily into q₁,…,qᵣ of log
size ≤γ₀s, filling each except the last to at least γ₀s − O(λ).
Thus

    r ≤ (2a₁/γ₀ + o(1))τ + 1,      J = 2^r ≤ λ^θ

for some fixed θ strictly between 2a₁(log 2)/γ₀ and 1.

The product as a function of i consists of bounded real factors
of periods q₀,…,qᵣ. At step t average translations by qₜ z for
0 ≤ z < q₀. The change in an interval mean is at most
2qₜ q₀/N = O(exp(−c₀s)) for some c₀>0. The period-qₜ factor is
unchanged. Cauchy-Schwarz in i removes it. More explicitly, writing
that factor as F and the rest as G, one has

    |Eᵢ F(i)G(i)|² ≤ E_{z,z′} |Eᵢ G(i+qₜz)G(i+qₜz′)| + O(exp(−c₀s)).

We keep the same interval I throughout. The new factors are products
of two translates, still bounded by 1. Iteration and Jensen give
the initial absolute mean raised to J at most the average absolute
last correlation plus O(J exp(−c₀s)). At each iteration the previous
error at most doubles, by squaring bounds truncated at 1.

Only the q₀ block remains. Replace the interval by a complete mean
with error ≤2q₀/N. Its J shifts are sums of one of each pair
qₜ zₜ, qₜ z′ₜ. Modulo any p | q₀, two different choices coincide
with probability 1/p, since some independent variable occurs with
unit coefficient. The step w and the affine change of coordinates
also have unit slopes. Thus the local absolute mean, averaged over
the shifts, is at most (5) plus J²/p. It is ≤ p^(−1/3) for all large s.
The absolute complete mean factors over p | q₀, and the residues of
all independent uniform variables zₜ,z′ₜ mod q₀ are independent across
these primes. Hence the average of the absolute complete mean is
≤ q₀^(−1/3). This includes r=0, when centering suffices. Taking the
J-th root proves (4).

## 4. A square weight of degree 2d

First use the product model of independent Bernoulli Xₚ with means βₚ.
Put

    ψₚ = (βₚ−Xₚ)/(1−βₚ),     wₚ = βₚ/(1−βₚ),
    G = ∑_{V⊆P, |V|≤d} ∏_{p∈V} ψₚ,     W = G²,
    Zⱼ = ∑_{|V|=j} ∏_{p∈V} wₚ,       Z = ∑_{j≤d} Zⱼ.

Since ψₚ has mean zero and second moment wₚ, orthogonality gives
E W = Z ≥ 1. Given Xₚ=1, ψₚ=−1, so the summands in G indexed by V
and V ∪ {p} cancel whenever p∉V and |V|<d. Only the degree-d
terms omitting p survive. Consequently

    E [W ∑ Xₚ] = ∑ βₚ ∑_{|V|=d, p∉V} ∏_{q∈V} w_q ≤ μ Z_d = o(Z).

Indeed Z_d / Z is at most Pr(∑ Xₚ ≥ d) / Pr(∑ Xₚ ≤ d) since
Zⱼ = Pr(∑ Xₚ=j) / ∏(1−βₚ). By (3), d exceeds μ by a fixed fraction
of d for large s. The numerator is exponentially small in d by
applying Markov to exp(t∑ Xₚ) for a sufficiently small fixed t>0
and using E exp(t∑ Xₚ) ≤ exp((exp(t)−1)μ).

Now evaluate W and the Xₚ on a progression as in (4) whose step
is coprime to every p in P. Both means differ from their product
models by o(1) **in absolute value**, uniformly. To see this,
expand the square and the possible extra factor ∑ Xₚ. Each term
involves at most 2d+1 distinct primes. Replace repeated powers
using Xₚ²=Xₚ, then write Xₚ = βₚ+hₚ. The coefficient sum in
absolute value per term is at most C_δ^(2d+1). The total number of
terms before this replacement is at most

    (1+|P|) (∑_{j≤d} binom(|P|,j))² ≤ exp(O(s τ²/λ)).

For |P|≤2d use 2^|P|, and otherwise use (e|P|/d)^d for the partial
sum and (3). The total cost is absorbed by (4) since θ<1.
The constant terms are precisely the independent-model expectations.
It follows that the actual means are Z+o(1) and o(Z) respectively.

## 5. The remaining projection tests

For p in B with p ≤ exp(εs/2), the k divisible by p in S form a
subprogression of length T/p + O(1) ≥ exp(γs) and step pQ coprime
to P. Hence the mean of W on it is again Z+o(1). There are only
O(s²/log s) primes in B by the size of ∏_{1≤j≤s}(2^j−1).
All larger p together contribute o(T) to the weighted sum since
W ≤ exp(O(s τ²/λ)) pointwise and each has ≤T/p+1 multiples in S.
Finally,

    ∑_{p∈B} 1/p ≤ ∑_{L<p≤s²} 1/p + |B|/s² ≤ log 2 + o(1),

where the middle sum runs over primes. This is strictly below 1
for large s. The left side of (2) is therefore at most
(log 2 + o(1))TZ, and its right side is (1+o(1))TZ. This proves
the stated existence, uniformly in b. In fact at least T exp(−o(s))
different k survive, by the pointwise upper bound on W.

## 6. Relative count within the one-jump construction

The independent audit suggested the following strengthening of the
same paper argument. Let N=2^(m−2s)−1. The number of integers
1≤k≤N passing both the hit and conflict tests in §1 is

    (1+o(1)) N ∏_{odd p≤L} (1−min(s,ordₚ(2))/p) ∏_{p∈B} (1−1/p).     (6)

The error is uniform over the indicated terminal primes. This counts
the constructed family only. Here are details of the relative error.

Run §§3–4 in each **allowed** residue class modulo Q. We previously
used only kb ≡ 1. The prime 2 imposes no condition. All classes have
length N/Q + O(1), so the lower bound on T and all error estimates
are uniform. Put A₀=1_{all Xₚ=0 on P}. Since G has value Z there,

    W(1−∑_{P} Xₚ)/Z² ≤ A₀ ≤ W/Z².

Thus the mean of A₀ is (1+o(1))/Z on the class and on each admissible
subprogression from §3. Also Z ∏_{P}(1−βₚ) = Pr_model(∑ Xₚ≤d) = 1−o(1).

For any fixed r, imposing divisibility of k by any r distinct primes
of B below exp(√s) reduces this unnormalized count by the factor
(1+o(1))/∏p, uniformly. The new progression is long enough by the
fixed exponential margin. Apply the two Bonferroni bounds to these
divisibility events, conditional on A₀=1. The sums of order r in the
independent model are at most (log 2+o(1))^r/r!, so first letting s
and then the truncation order grow gives the product of (1−1/p)
up to o(1). The primes between exp(√s) and exp(εs/2) cost o(1) by
the single-prime progression estimate and the polynomial bound on
|B|. Beyond exp(εs/2) use the trivial count and Z≤exp(o(s)).
The omitted product factors also have total reciprocal mass o(1).
The product over all B is at least 1/2−o(1) by §5 and
∑_{p∈B} 1/p²=o(1), so the error is relative. Summing over the
allowed classes gives (6) by CRT.

## Limits

The proof constructs witnesses for a smaller final cutoff. Their
prime terminal and all projection conditions are genuine. The other
terms are only known to avoid small primes. Nothing proved here
forces a single one of these witnesses to evade the full cutoff M.
