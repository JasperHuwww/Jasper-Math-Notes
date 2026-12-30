# Power saving for the aggregate at every fixed cost

Local paper proof for `p1055_orbit_product_cover` v1. All logs are
natural. This removes the additional moment hypothesis from
[the earlier block estimate](orbit-blocks-2026-12-27.md). It uses
the [stationary reduction](orbit-stationary-2026-12-27.md), whose
needed direction is recalled below. This is a counting result.
The pointwise ProofMesh node remains open.

**Follow-up.** A [finite proof](orbit-finite-costs-2026-12-27.md)
uses §4 below and elementary weighted counts to recover the result
and extend it to slowly growing costs. The independent stationary
argument below also establishes nonexistence of a finite-cost law.

## Statement

Fix C>0. For M≥2 and n≥1 consider paths of prime integers

    M < u_i < M²,      u_i+1 = a_i u_{i+1}     (0≤i<n),
    a_i even ≥2,       D = ∏ a_i ≤ min(M, exp(Cn)).

There are constants A<∞ and c>0 depending only on C for which the
number of paths is at most A M² exp(−cn). In particular, with M=2^m,
for every fixed K the set of **all distinct normalized tops** of
misses at that m has size O_K(M^(2−ε_K)) for some ε_K>0. Indeed
the normalized top is (Db−A)/gcd(D,A) in the original orbit notation.
By `OrbitChain.chain_of_miss_ratios` the path product is less than
M/2^s. Use C=(4K−1)log 2 and sum for n=s≥m/(4K). The exceptional set
is common to all the original orbit parameters. No assertion is
made about the number of different orbit descriptions of one path.

We prove that the stationary law below cannot have finite cost.
The three ingredients are a sharper entropy estimate for multiplier
words, a way to forget initial labels at primes used by the word,
and a sieve for the sum of two independent offsets. The use of two
offsets allows a loss exp(o(t)) in their individual point probabilities
even though the final saving at block length t is much smaller.

## 1. Reduction to a stationary law

Use X=∏_p (ℤ/pℤ)^× over all primes. A prime is active at x if
x_p=−1. When the active set S(x) is finite the transition is as follows.

* Independently at p in S choose e_p≥1 with probabilities (p−1)/p^e_p.
  Set a=∏_{p in S} p^e_p.
* Refresh y_p independently and uniformly on the units for active p.
  Otherwise set y_p=(x_p+1)/a in the field.

Assume a stationary probability μ on X, supported almost surely on states
with finite active sets. Its cost is

    L = E log a = ∑_p α_p p log p/(p−1),     α_p = Pr(p active).

We will contradict L<∞. Here is why the result follows. For an integer
Y≥2 let R be the product of primes through Y. On the finite set of
units modulo R put weight a^(−1−δ) on each edge (x,a,y) satisfying
x+1≡ay mod R, a even ≥2, with δ>0. Sum parallel weights to form T.
The sum of a row is

    Z(x)=H ∏_{p active, p≤Y} (p−1)/(p^(1+δ)−1),
    H=∑_{g≥1, gcd(g,R)=1} g^(−1−δ) ≤ 1+Y^(−δ)/δ.

This is CRT and geometric summation. The primes through Y in a are
exactly the active ones, with p−1 choices for their refreshed labels.
The remaining factor g is coprime to R. All sums are convergent.

It suffices to have some Y,δ,k with exp(Cδk) max_x (T^k 1)(x)<1.
Submultiplicativity then gives exponential decay after multiplication by
exp(Cδn). For M≥R and a fixed labeled word, u₀=D u_n−B with 0≤B<D.
There are ≤M²/(DR)+2≤3M²/(DR) terminal choices in the required residue
class, and each determines the path. Use 1/D≤exp(Cδn)D^(−1−δ) and sum
over ≤R roots. When M<R, n≤log₂ R and the finitely bounded range is
absorbed in A.

If every test fails, take δ→0, Y→∞ with log H=o(δ), and n→∞.
Start at a root whose length-n mass W is ≥exp(−Cδn), and normalize
these length-n path weights to a probability Q. Let P start at the
same root and use the individually normalized rows. Writing KL for
relative entropy, the likelihood ratio gives exactly

    KL(Q||P) + ∑_{i<n} E_Q ∑_{p active at i, p≤Y}
                      log((p^(1+δ)−1)/(p−1)) = n log H − log W.

Thus at a uniform step the expected conditional divergence from a
fresh P row is at most Cδ+log H. By Pinsker and averaging, the law
of the sampled edge differs in total variation by o(1) from sampling
its input and using a fresh row. Input and output marginals differ
by at most 1/n. Pad missing coordinates by 1. By compactness, pass
to a limit of the input laws on all finite cylinders. For each fixed
prime the penalty divided by δ tends to p log p/(p−1). Truncation
first to finitely many primes shows that the limit has L≤C.

For clarity, the penalty is at least δ log p. The probability of
any active prime above a fixed B is therefore ≤(C+o(1))/log B at
the sampled input. In the limit it is ≤C/log B. A fresh row has
g≠1 with probability ≤H−1. After discarding these events the update
on any cylinder below B agrees with the update ignoring primes above
B and setting g=1. The geometric exponent laws on the finitely many
remaining primes converge in total variation. Sending B to infinity
after the cylinder limit gives stationarity for the stated transition.
No assumption on uniform integrability of the original path costs
is required.

## 2. Word entropy with a loss smaller than the sieve saving

Suppose now that μ is stationary with L finite. Write W_t for a
t-letter multiplier word sampled in stationarity, D_t for its
product and B_t for its offset. Set

    V(t)=t log log t / log t.

For a word w=(a₀,...,a_{t−1}) set D_j=∏_{i<j} a_i and B_j=∑_{i<j} D_i.
Then B_t<D_t and x₀+B_j=D_j x_j in every prime coordinate. At every
p|D_t this forces p∤B_t. The same holds for suffixes, so the pair
(D_t,B_t) recovers the word. Indeed the first letter is gcd(D_t,B_t−1)
by B_t=1+a₀ B_tail. Iterate after removing that letter. This is also
the [local Lean decoding lemma](code/OrbitCode.lean).

Every allowed edge including the refresh labels has conditional
probability exactly 1/a. For a fixed input and word the number of
possible refresh records is at most ∏_{p|D_t}(p−1). At each p all
refreshes except the last are forced by the next activation, by
inverting the affine updates between the two activations. Hence

    Pr(W_t=w) ≤ rad(D_t)/D_t,
    H(W_t) ≥ tL − E log rad(D_t) = tL−o(t).

Here rad(D) is the product of its distinct prime divisors. Primes
up to a fixed cutoff contribute O(1) to log rad. Above that cutoff
use the sum of the individual log costs and then let the cutoff grow.
The single-letter entropy is finite by comparison with weights a^(−2).

We need the sharper upper bound

    H(W_t) ≤ tL + o(V(t)).                                      (1)

Take Y=⌊√t⌋ and δ=6 log log t/log t. Change the finite edge weights
in §1 to a^(−1) g^(−δ), where g is just the part of a supported above
Y. Every row now sums to H exactly. Every word under μ has at least one
such lift. Summing weights over distinct words gives at most R H^t.
The entropy inequality for a weighted sum yields

    H(W_t) ≤ tL + δt E log g + log R + t log H.

Here E log g=o(1) by finite cost, log R≤Y log Y=o(V), and
log H≤Y^(−δ)/δ=o(V/t). This proves (1).

Consequently the entropy rate is L. In particular for every finite
past word F immediately preceding a length-n word W,

    H(W | F) ≥ nL.                                              (2)

Indeed the single-letter entropies conditional on successively longer
pasts decrease by stationarity and their Cesàro limit is L.

We also need H(D_t)=o(t). For a fixed cutoff B record the total
exponent at each p≤B. Each has mean O(t) and entropy O(log(t+1))
by comparison with a geometric distribution of that mean. For each
step record its part above B, of entropy tending to zero as B→∞.
The latter follows by recording the full letter only if a>B and a
single symbol otherwise, using H(a)<∞. These data determine D_t.
Take t to infinity first and then B to infinity.

## 3. Revealing only the initial labels that matter

Fix a large t. Let P be the primes in [t³,t⁴]. Let F be a past
multiplier word of some finite length T, followed by W of length 3t.
Choose T so that with probability ≥0.99 every p in P occurred as
a factor of some letter of F. Call such F good.

To justify this choice, use a stationary two-sided extension. At almost
every state there is a positive probability to activate a given p
within p steps. Until activation choose all active exponents equal to
p−1. Fermat gives a≡1 mod p, so the coordinate advances by one.
All active sets along these finitely many positive-probability choices
are finite almost surely by stationarity. The event that there was no
activation in the entire past has the same probability if the past
is extended by p further steps, and the latter event is contained in
the former. A positive probability of no past activation would thus
contradict the conditional positive probability of a future activation.
Now use that P is finite.

Given a good F, the initial labels of W at primes p in P are independent
uniform choices on nonempty sets S_p(F). At the last occurrence in F
the output at p was refreshed uniformly. Subsequent inactive steps are
bijections on surviving values, discarding the value −1 at each input.
More formally, condition first on the state at the beginning of F.
For a fixed word all feasible refresh records have the same weight
1/product, and their constraints factor by prime. At a refreshed p the
choices after the last occurrence depend only on the remaining letters.
The resulting uniform law does not depend on the conditioned starting
state. This proves the assertion after averaging. The argument applies
also after appending any prefix of W.

Create an auxiliary vector Z indexed by P. At each p not dividing
the product of W, retain the actual initial label. At every prime of P
dividing the product, redraw independently and uniformly from S_p(F).
This is solely a construction of a comparison law. No surviving label
is needed at a prime used by W. If F is bad just put Z identically 1.
Let ν_F be the product of the uniform laws on S_p(F) for good F and
the point mass at that dummy vector for bad F.

For good F and fixed W the retained initial labels are independent
uniform on the subsets of S_p(F) surviving W. This follows by the same
factorization for the concatenated word, pulled back to the initial
time of W. Thus the divergence of the conditional Z law from ν_F is
the sum over p not used of log(initial set size / final set size).
It is zero on bad histories.

This sum has a useful bound in expectation. At one step before the
first occurrence of p in W, condition on F and the letters so far.
If the current set of size h omits −1 there is no change. Otherwise
activation has probability 1/h. On a nonactivation the set decreases
by one. The expected increment of the log ratio, charged only at
nonactivation, is

    (1−1/h) log(h/(h−1)) ≤ 1/h

for h≥2, and is zero for h=1. Stop charging at activation. The
increments already charged to a prime later used can only overcount,
since its label is redrawn. In particular

    E KL(Law(Z|F,W) || ν_F) ≤ 3t ∑_{p in P} α_p
                            ≤ t L / log t = o(V).                (3)

Define a reference probability by drawing F with its original law,
then Z from ν_F, and independently of both drawing **three independent**
words W₁,W₂,W₃ each with the stationary length-t marginal. In the actual
law the three words are the successive thirds of W, and Z is the
modified vector. By the chain rule, (1), (2) and (3),

    KL(actual || reference)
       = 3H(W_t) − H(W | F) + E KL(Law(Z|F,W) || ν_F)
       = o(V).                                                  (4)

The order of conditioning here is F, then W, then Z. In particular
one never assumes independence of a future word from the actual
initial labels.

## 4. A sieve for two independent summands

Here is the quantitative estimate used against the reference law.
Use ε=1/1000. Suppose U₁,U₂ are independent and supported respectively
in integer intervals [0,D₁), [0,D₂) with D_i≥2^t and

    max_a Pr(U_i=a) ≤ exp(2εt)/D_i.

Take any subset P' of the band [t³,t⁴] of primes, with
∑_{p in P'} 1/p ≥ c₀>0 and p∤D₁. For each p let Ω_p consist of
exactly t residues. Then uniformly in these choices, for large t,

    Pr(U₁+D₁ U₂ avoids Ω_p for every p in P') ≤ exp(−c₁ V(t))   (5)

for an absolute c₁>0, with the threshold allowed to depend on c₀.
There is no uniformity requirement on the summands modulo the primes.

### A signed sieve polynomial with a controlled negative part

Write w_p=t/p and λ=∑ w_p≥c₀t. Put

    g_p(n)=w_p−[n mod p in Ω_p],
    k=2⌊t/(64 log t)⌋,
    G(n)=∑_{J⊆P', |J|=k} ∏_{p in J} g_p(n).

On avoidance k! G≥(λ/2)^k, by summing over ordered choices, using
w_p≤1 and λ≥2k. For all n we have

    k! G(n) ≥ −(19 k √(λ/k))^k.                                (6)

Here is a real-variable proof. Normalize the entries by R=√(λ/k)≥1,
writing h_p=g_p(n)/R. Put S=∑h_p and H₂=∑h_p². We have |h_p|≤1 and
H₂≤2k+|S|. Indeed before normalization each square is at most w_p
plus the corresponding indicator. Write e_j for the elementary
symmetric sums of the h_p and F_j=∑_{i<j}|e_i|. Then

    |(j+1)e_{j+1} − S e_j| ≤ H₂ F_j.

To verify this let e_j(p) omit the entry at p. The left expression
before absolute values equals ∑ h_p(e_j(p)−e_j) by counting the
distinguished index in each product. At j=0 the error vanishes.
Otherwise e_j−e_j(p)=h_p e_{j−1}(p). Iterating the same identity
gives |e_{j−1}(p)|≤F_j.

For |S|≤16k we have H₂≤18k. For j+1≤k it follows that

    (j+1)|e_{j+1}| ≤ 16k |e_j| + 18k F_j ≤ 18k F_{j+1},
    (j+1) F_{j+2} ≤ 19k F_{j+1}.

Thus k! |e_k|≤k! F_{k+1}≤(19k)^k since F₁=1.
In the other case flip all signs if necessary, which preserves e_k
as k is even. Now S>16k and H₂≤2S. Inductively e_j≥0 and
S F_j≤4k e_j for j≤k, starting at j=0. The error is at most
2S F_j≤8k e_j≤S e_j/2, so (j+1)e_{j+1}≥S e_j/2. Then
S F_{j+1}≤(4k+S)e_j≤4(j+1)e_{j+1} for j+1≤k. This proves positivity
in the second case. In both cases G(n)=R^k e_k proves (6).

[OrbitSignedSieve.lean](code/OrbitSignedSieve.lean) checks the finite
sum argument, including `error`, `negative_part`, `scaled_negative` and
`avoid_value`.

### A small signed expectation

Write e(x)=exp(2πix). With Fourier coefficients normalized by 1/p,
the constant coefficient of g_p is zero and every other coefficient
has modulus ≤t/p≤t^(−2). Thus G is a sum of distinct frequencies
θ modulo one, of reduced denominator q=∏_{p in J}p≤Q=t^(4k),
each with coefficient of modulus at most t^(−2k). Indeed every
frequency component at p is nonzero and the CRT distinguishes the
tuples. Multiplying the frequencies by D₁ modulo one also leaves
them distinct with the same reduced denominators.

For any set Θ of distinct fractions modulo one of denominator ≤Q,
any complex coefficients a_j supported on 0≤j<N satisfy

    ∑_{θ in Θ} |∑_j a_j e(jθ)|² ≤ (N+Q⁴) ∑_j |a_j|².

For completeness the Fourier matrix times its adjoint has diagonal
N and off-diagonal entries of modulus at most Q² by the geometric
sum and separation ≥1/Q². There are at most Q² fractions for Q≥2.
The row-sum bound, or 2|uv|≤|u|²+|v|² in the quadratic form, proves
the estimate. Here Q⁴≤exp(t/2)<2^t.

Apply this inequality to the probability masses of U₁ and U₂ with
frequencies θ and D₁θ respectively. Each sum of squared Fourier
transforms is at most 2 exp(2εt), since the sum of squared masses
is at most the maximum mass. Independence and Cauchy–Schwarz give

    |E G(U₁+D₁ U₂)| ≤ 2 exp(2εt) t^(−2k) ≤ exp(−0.05t)

for large t. Multiply the expectation by k!, use (6) and the value
on avoidance, then divide by (λ/2)^k. Since k!≤k^k≤(λ/2)^k,
the avoidance probability is at most

    exp(−0.05t) + (38 √(k/λ))^k.

Here log(λ/k)≥log log t + O_{c₀}(1) and k∼t/(32 log t).
This proves (5), for example with c₁=1/200 eventually. Bounding the
negative part was necessary because the first-moment Fourier estimate
alone does not control an avoidance event.

## 5. The contradiction

For a t-letter word let π_t(d)=Pr(D_t=d). Call d typical if

    2^t ≤ d ≤ exp(C₀ t),       rad(d) ≤ exp(εt),
    π_t(d) ≥ exp(−εt),        C₀=100(L+1).

The three products of the successive thirds of W are all typical
with probability at least 0.95 for large t. Use Markov on log D_t
of mean tL, on log rad(D_t) of mean o(t), and on −log π_t(D_t)
of mean o(t), then a union bound. Under the reference law, conditional
on a typical product d, the offset of one word has maximum atom
≤exp(2εt)/d. This follows from decoding and the atom bound in §2.
Different words are independent under the reference after separately
conditioning on their products.

Write D₁,D₂,D₃ now for the three block products, B₁,B₂ for the first
two block offsets, and U_j for the j-letter prefix offset of block
three, 0≤j<t. Consider the event E that F is good, all three products
are typical, and for every p in P not dividing D₁D₂D₃ and every j<t,

    Z_p+B₁+D₁B₂+D₁D₂ U_j ≠ 0 mod p.                            (7)

Under the actual law the last condition always holds on good F by the
affine path equations. At these primes the starting label was retained,
and every intermediate label and prefix product is nonzero modulo p.
Thus the actual probability of E is ≥0.9.

Under the reference law fix F,Z, the three typical products and the
third word. Remove from P the primes dividing the products or a nonzero
difference U_j−U_l, j≠l. The U_j are strictly increasing in [0,D₃).
The total number removed is O_{C₀}(t³/log t), since each difference
and each product has log size O_{C₀}(t). Their reciprocal weight is
O_{C₀}(1/log t). The reciprocal weight of the entire band is bounded
below by an absolute positive constant. For an elementary proof use
two-sided Chebyshev bounds and sum over a positive multiple of log t
disjoint intervals (v,Av] in the band, with A a sufficiently large
fixed constant. Each contributes ≫1/log t. The binomial coefficient
proof of those bounds is recalled in
[the multiscale note](orbit-multiscale-2026-12-27.md).

At each remaining p the forbidden set for B₁+D₁B₂ in (7) has exactly
t elements. Apply (5) with U₁,U₂ there equal to B₁,B₂ here. It follows
after averaging that the reference probability of E is ≤exp(−c₁V).
Data processing to the two outcomes E and its complement now gives

    KL(actual || reference) ≥ 0.9 c₁ V − log 2,

contrary to (4). This excludes every stationary law of finite cost and
proves the stated aggregate bound by §1.

## Scope of verification

The [signed polynomial](code/OrbitSignedSieve.lean) and
[first moment](code/OrbitAvoid.lean) modules prove the bound on the
negative part, the value on avoidance and the finite signed probability
inequality. In `signed_mass` take R=√(λ/k), so k R²=λ, and take
the probability space to be the finite product of the two offset
spaces. The same file checks `redraw_increment` for h>1.
[OrbitBilinear.lean](code/OrbitBilinear.lean) proves the finite matrix
estimate from diagonal and off-diagonal Gram bounds, its consequence
for maximum atoms, the bilinear summation and preservation of distinct
frequencies under multiplication by a unit. One common denominator
for the latter assertion is the product of the primes in P'.

These are local Lean 4.36.0 proofs. All 44 orbit modules were imported
together and all 97 checked results used only the permitted axioms.
The stationary reduction, entropy argument, conditional probability
identities, Fourier expansion, geometric sum bounds and asymptotic
estimates are on paper. There has been no Host verification.

### Independent finite check of the conditional labels

[orbit_redraw_check.py](code/orbit_redraw_check.py) exhausts a version
with primes 2,3,5, starting from a common refresh and using the coordinates
3,5 for the comparison. It sums the full geometric exponent tails by
classes mod 4, then groups letters acting identically on inactive
coordinates. These letters retain the active set. The posterior laws
and density ratios are checked by rational arithmetic. Only the final
logarithms and the numerical comparison of expectations use floating
point. The cost on the right charges first occurrences only.

| Past length | Histories | History and four-step continuation pairs | Mean KL | Mean first hits |
|---:|---:|---:|---:|---:|
| 1 | 1 | 4317 | 0.37612964 | 1.61372419 |
| 2 | 11 | 29158 | 0.30079912 | 1.61212899 |
| 3 | 84 | 193739 | 0.26380702 | 1.61372061 |

This tests the finite conditional calculation only. The model omits
all other primes and no stationary initial law is needed in this check.

### Remaining gap

The estimate does not force the exceptional set to be empty. It
permits even one long prime chain of doublings at every scale. The
constants in the power saving are existential and depend on C.
