# Forced residues and local valuations for paths at any fixed K

Local paper proof for `p1055_orbit_product_cover` v1. This is a new
exceptional-set estimate using [the transfer operator](orbit-stationary-2026-12-27.md).
It does not require the existence or nonexistence of a stationary law.
The one-step inequality is in [OrbitActivation.lean](code/OrbitActivation.lean).

## Result for actual prime paths

Fix C>0 and an integer z≥2. Write Q=∏_{p≤z} p. Take any unit x* mod Q
and any prescribed nonnegative integer vector (d_p)_{p≤z} satisfying

    d_p > 0 iff x* ≡ −1 mod p.

In particular d₂≥1. For some ρ,c>0 and A<∞ depending only on these
fixed choices, the following holds for all n≥1, M≥2. Consider prime
paths in (M,M²) with u_i+1 = a_i u_{i+1}, even a_i≥2 and

    D = ∏ a_i ≤ min(M,exp(Cn)).

At most A M² exp(−cn) paths have fewer than ρn indices i<n satisfying

    u_i ≡ x* mod Q,       v_p(a_i) = d_p for every p≤z.

In fact the exceptional count allows the added requirement that at each
of these indices the previous term u_{i−1} was −1 mod Q. Use only i≥1.
For M≥z the same d_p are the valuations of u_i+1. A fixed finite list
of such tests can be required simultaneously by a union bound.

For the original node take C=(4K−1)log 2 and n=s. All misses have
2^s D<M and m≤4Ks. After summing over s≥m/(4K), all distinct normalized
tops of misses failing any fixed test lie in one set of size O(M^(2−ε)).
This includes, for instance, all cases with v_p(D) < ρs for any one
specified prime p, using a test with d_p=1. The original, unnormalized
orbit parameter is a multiple of the path product, so the implication
also holds if its valuation is used instead. No log moment or smoothness
assumption is needed. The conclusion bounds a count and does not
eliminate even one particular exceptional path.

## Normalized finite rows

Use the primes through Y≥z and R=∏_{p≤Y}p. A state x is a unit modulo R.
Call q active if q | x+1. For 1<σ=1+δ≤2 each allowed edge (a,y) with
ay ≡ x+1 mod R has weight a^(−σ). Normalize by the row sum Z(x).
Recall Z(x)≤H=1+Y^(−δ)/δ from [the row estimate](orbit-stationary-2026-12-27.md).
The small prime support of a is exactly the active set. Each active
q has an independent exponent with probability (q^σ−1)q^(−σe) for e≥1.
Its output coordinate y_q is independently uniform on the units. At
inactive primes y_q=(x_q+1)/a. The rough factor of a can be arbitrary.

### Forcing one additional prime

Let p≤z be inactive, with every prime below p active. Let w(a) be the
normalized marginal on the multiplier. For every integer 1≤g<p,

    w(a) ≤ (p−1)² w(ag).

Indeed if w(a)>0 every prime of g was already active. The number of
lifts is unchanged and the exact ratio is g^σ. This argument uses full
rows before truncation. For each nonzero residue r and each nonzero
residue b, choose g<p with bg≡r mod p. The map a ↦ ag is injective
on the b class. Summing the inequality first over that class and
then over b gives

    Pr(a ≡ r mod p | x) ≥ (p−1)^(−3).

Put r=−(x+1) mod p. All these multipliers give y_p=−1. For already
active p the refresh probability 1/(p−1) is at least as large. At p=2
activation is automatic. This estimate is uniform over the other
coordinates, including every prime above z.

Lean 4.36.0 verified `OrbitChain.Activation.shift`, `target`,
`new_active`, `mass_bound` and `activation_bound`. The latter handles
the countably infinite multiplier sum with general distortion bound H'
and proves 1 ≤ (p−1) H' Pr(p | x+1+a) from the distribution hypotheses.
Only propext, Classical.choice and Quot.sound appeared. Constructing the
normalized law and the rest of the estimate are paper arguments.

## A uniform block and the exponential saving

List the primes through z as p₁=2,...,p_k. Starting at any state force
p₂,...,p_k in order, preserving earlier activations at each step.
The preservation probability is independent of the multiplier because
the earlier coordinates are refreshed. After k−1 steps all k primes
are active with probability at least

    b = ∏_{j=2}^k [(p_j−1)^(−3) ∏_{h<j} (p_h−1)^(−1)].

One more step produces x* on these coordinates with probability
1/φ(Q). On the following edge prescribe the exponent vector. Its
conditional probability is at least ∏_{d_p>0} (p−1)p^(−2d_p).
Thus every block of length l=k+1, from every starting state, succeeds
at the designated last edge with probability at least

    β = b / φ(Q) · ∏_{d_p>0} (p−1)p^(−2d_p) > 0.

This concerns only the normalized rows. No independence across blocks
is assumed. Let B=⌊n/l⌋ and J count successful full blocks. Iterating
conditional expectations gives E[2^(−J)]≤(1−β/2)^B. If fewer than
ρn indices pass the test, J<ρn. With ρ=β/(8l) we obtain

    Pr(failure) ≤ 2^(ρn) (1−β/2)^B ≤ exp(β/2 − βn/(4l)).

Finally choose 0<δ≤1 so that Cδ≤β/(16l), then Y so large that
log H≤β/(16l). For a path in the count, 1/D≤exp(Cδn)D^(−σ).
The unnormalized path mass is the normalized probability times a
product of row sums bounded by H^n. For M≥R each fixed residue path
and word permits at most 3M²/(DR) terminal integers, by the usual
offset bound. Summing over the at most R starting states gives

    3 exp(β/2) M² exp(−βn/(8l)).

The finitely many integer M<R are absorbed by the prefactor, since
2^n ≤ D ≤ M. All choices of parameters precede the limit in M.

## A cheaper way to force one prime

For an odd prime p we can force p to be active without first forcing
every smaller prime. Both the number of steps and the negative log
probability are at most exp(O((log log p)²)), hence p^o(1). The bound is
uniform for finite normalized rows through Y≥p with 1<σ≤2 and for the
stationary rule at σ=1 whenever defined. Here are the details.

### Small factors for a complete set of shifts

Let B=⌊√p⌋. In the group of nonzero residues modulo p up to sign, take
a maximal sequence h₁,...,h_k whose 2^k subset products are distinct.
The empty sequence is allowed. If their set is S then S/S is the whole
group, since any h outside S/S would have hS disjoint from S. Thus
k≤log₂((p−1)/2) and every element is a product of the h_i with exponents
in {−1,0,1}.

Each h_i can be represented up to sign by u_i/v_i with 1≤u_i,v_i≤B.
Indeed the B+1 distinct points 0,h_i,...,Bh_i on the circle of length p
have two cyclic neighbors at distance ≤⌊p/(B+1)⌋≤B. Their index
difference gives v_i and the smaller gap gives u_i. Choose any signed
representative for applying this argument.

For each i take one of v_i², u_i v_i, u_i². The products so formed
represent every residue up to sign, because they implement the exponents
−1,0,1 with a common shift ∏ u_i v_i. Multiply also by either B² or
p−B², which differ by sign mod p and are nonzero. We have represented
every unit by a positive integer ≤ p^(k+1), using only primes from

    T(p) = prime factors of B (p−B²) ∏ u_i v_i.

Every such prime is ≤2B<p, and |T(p)|≤(k+2)log₂ p by the product
bound. No primitive root conjecture or distribution of primes is used.

As a finite check, for all 167 odd primes through 997, a local enumeration
greedily added h in increasing order when hS was disjoint from S up to
sign. It took the first v with min(hv mod p, −hv mod p)≤B, set u to that
minimum, and formed the three choices per pair and the two sign choices.
The output sets were exactly the p−1 units in every case. The general
argument does not depend on this check.

### Activation tree

When all primes of T(p) are active but p is not, the class injection
above works with multiplier shifts g≤p^(k+1) supported on T(p).
Each nonzero output class then has probability at least
1/((p−1)p^(2k+2)). The probability of refreshing p to −1 when already
active is at least this large as well.

Recursively adjoin T(q) for every newly requested odd prime q, starting
at p, and include 2. Remove duplicates. Put m=⌈log₂ p⌉, d=⌈log₂ m⌉
and L=(m+2)m. After j levels any remaining prime is ≤4p^(1/2^j)
by iterating q ↦ 2√q. At depth d only primes ≤8 can remain. Thus
the number N of primes needed is at most 4+(d+1)L^d, including p.
Order them increasingly. In N−1 transitions force all of them, adding
one prime at a time and refreshing all earlier ones to −1. Conditional
on the state, the refresh choices for earlier primes remain uniform
and independent of the new test. A lower bound for success is

    b_p = p^(−N(2m+3+N)).

In particular −log b_p and N are exp(O((log log p)²)) or smaller.
For every stationary μ, stationarity gives α_p≥b_p. For small p this
coarse rate can be replaced by the direct finite product above. If 2
is a primitive root mod p, conditioning on the odd part in the stationary
rule gives the sharper one-step inequality

    α_p ≥ α_p/(p−1) + (1−α_p)/(2^(p−1)−1).

Indeed a prescribed residue of the exponent of 2 modulo p−1 has
probability at least 1/(2^(p−1)−1). This gives α₃≥2/5 and α₅≥4/49.
For large p neither lower bound establishes divergence of the expected
log multiplier. The explicit estimates allow very slow recurrences.

## A growing set of primes in the original problem

Here m again denotes the original exponent, M=2^m. For large m put

    z(m) = exp(exp(√(log log log m)/4)),   γ(m) = exp(−√(log log m)).

Fix K. Except for at most M² exp(−c_K m γ(m)) distinct normalized
tops of missed paths, **every** prime p≤z(m) divides at least γ(m)s
of the multipliers. Consequently the path product is divisible by

    (∏_{p≤z(m)} p)^⌈γ(m)s⌉.

This is a simultaneous bound on an exceptional set, with no assertion
that the complement contains a miss.

To verify uniformity, the preceding tree gives, as p increases,

    log N ≤ (2/log 2 + o(1))(log log p)²,
    log log(N/b_p) ≤ (4/log 2 + o(1))(log log p)².

Indeed log L = 2 log log p + O(1) and d = log log p / log 2 + O(1).
Since 4/(16 log 2)<0.4, for all sufficiently large m and every odd
p≤z(m) one has log(N/b_p) ≤ (log log m)^0.4. The finitely many
small primes also satisfy this eventually. Thus b_p/N ≥ 8γ(m).

Use blocks of length N, designating the last multiplier. The first
N−1 updates make p active with probability at least b_p, which is
enough for divisibility on the last edge. The earlier conditional
estimate bounds the failure probability by exp(1/2−2γ(m)s). At p=2
divisibility is automatic. Take C=(4K−1)log 2, Y=⌊√m⌋, δ=γ(m)/(2C).
Then Y≥z(m), log R≤Y log Y=o(m), and log H≤Y^(−δ)/δ=o(γ(m))
because δ log Y grows faster than log(1/γ(m)). The cost of the tilt
and normalizations therefore leaves a bound O(M² exp(−γ(m)s)).
Summing over p≤z(m) and m/(4K)≤s≤m gives the claim, since
log(m z(m))=o(m γ(m)).
