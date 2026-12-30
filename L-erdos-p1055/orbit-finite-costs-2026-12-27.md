# A finite proof using sets of possible residues

Local research on `p1055_orbit_product_cover` v1. Paper proof, with
selected finite steps checked in Lean 4.36.0. No Host verification.
This gives a second proof of the [all-costs bound](orbit-all-costs-2026-12-27.md)
and a uniform version for slowly growing costs. The only analytic sieve
input used below is §4 of that note. This proof uses neither stationary
measures nor entropy. All logs are natural.

## Result on words

For a word w of n even integers a_i≥2 let D(w) be their product.
Call w admissible through Z if for every prime p≤Z there are nonzero
residues x₀,...,x_n modulo p with x_i + 1 = a_i x_{i+1} in the field.
Only existence at each prime is required. For each fixed C>0 there
are finite Z,A and c>0 depending on C such that

    ∑ 1/D(w) ≤ A exp(−cn),                                       (1)

summed over the admissible words of length n with log D(w)≤Cn.
The cutoff Z is independent of n. A quantitative version will allow
C up to 10^(−11) log* n, with log* counting the number of logarithms
needed to reach a value ≤1. We can then take Z≤n for large n.

For a prime path with M<u_i<M², u_i + 1 = a_i u_{i+1}, M an integer
at least Z, the word is admissible through Z. Put

    D_j = ∏_{i<j} a_i,     B_j = ∑_{i<j} D_i.

Then 0≤B_n<D_n and u₀=D_n u_n−B_n. Thus D_n<M and the terminal
integer has at most M²/D_n+1≤2M²/D_n choices. Each determines
the path. This proves the fixed-cost counting result. For M<Z use
2^n≤D_n<M and increase the constant. With M=2^m and fixed K≥1,
apply (1) at C=(4K−1)log 2 to the
[prime paths of misses](orbit-chain-reduction-2026-12-27.md) and sum
for n≥m/(4K). The number of distinct normalized tops of all misses
at this m is O_K(M^(2−ε_K)) for some ε_K>0.

## 1. One scale and two weights

Use η=10^(−6) and B=100(C+1). For a large integer t set

    X = log log t / log t,     V=tX,       Y=⌊√t⌋,     Z=exp(Bt),
    δ = 6X,                    γ=ηX/(C+1).

All estimates as t grows below are uniform for 0<C≤√(log log t).
Write d_m and d_l for the parts of an integer d on primes in (Y,Z]
and above Z respectively, retaining multiplicities. Use the multiplicative
weight

    ω(d) = d^(−1) d_m^(−δ) d_l^(−γ).

Write ω(w)=ω(D(w)). A bound for the sum of weights of possible factors
on primes above Y is

    H=(1+Y^(−δ)/δ)(1+⌊Z⌋^(−γ)/γ),     log H=o(X).

Indeed each nontrivial part exceeds the relevant cutoff, so the integral
test applies to each of the two sums separately.
Here δ log Y=(3+o(1))log log t and γ log Z=100ηV.

### The sets and the ordinary bound

At a tracked prime p keep the nonempty set S_p of all possible
current nonzero residues, starting with all p−1 units. After reading a
letter a the new set is determined.

* If p∤a, erase −1 from S_p and map each remaining x to (x+1)/a.
* If p|a, require −1 in S_p and replace S_p by all p−1 units.

Reject an empty set or a failed requirement. These updates are exact
by the field equation. With h=|S_p| and b the indicator of −1 in S_p,
the factor h'/h for a nonhit is r=1−b/h, since the map is injective.
For a hit of any positive exponent the factor is (p−1)/h. Multiplying
by the ordinary prime-power weights gives the row sum at most

    r + b (p−1)/h ∑_{e≥1} p^(−e) = r+b/h = 1.

Extra tilts only decrease a weight. Tracking the primes through Y
gives a row sum ≤H after multiplying ω(a) by the product of the
size ratios h'/h. The choices factor since the sizes only depend
on the hit indicators. The actual values of the next sets may depend
on the entire letter. The prime 2 guarantees that the letter is even.

The size ratios telescope and every final set has at least one member.
With R_Y the product of primes through Y this gives, for every l≥0,

    ∑_{w admissible through Y, length l} ω(w) ≤ R_Y H^l.         (2)

In particular this is exp(o(V)) for l≤3t since log R_Y≤Y log Y=o(V).

### A bound with a penalty for small surviving sets

Track in addition the band P of primes t³≤p≤t⁴. Put R equal to the
product of all tracked primes. For a legal word let J be the total
number of hits in P, counting each prime at each letter once, regardless
of exponent. Let L be the product of all ratios r on **nonhits in P**
along the word, even if the prime is hit later. Thus 0<L≤1.

At a band prime multiply the nonhit weight by 1/√r and the hit weight
by 1/2. When r=0 omit the impossible branch. The local sum, including
the size ratios as before, is at most

    √r + b/(2h) = √r + (1−r)/2 ≤ 1.

The remaining untracked part of a letter still costs at most H in
total. Iterating and dropping the telescoping ratios at cost R gives

    ∑ ω(w) 2^(−J) / √L ≤ R H^n.                                (3)

Here and below it is harmless to restrict a sum to fewer legal words.
For (3) the initial sets are all units. The update, the square root
inequality and the zero-survivor boundary are checked locally in
[OrbitSurvivor.lean](code/OrbitSurvivor.lean).

## 2. Three independent words with a common residue test

Call a triple of length-t words good if each is admissible through Z
and each product d satisfies

    log d ≤ Bt,       log d_m ≤ ηt.

Start with arbitrary nonempty band sets. For each triple legal starting
there let L_block be the nonhit product over its 3t steps. We claim,
uniformly over the incoming sets,

    ∑_{good legal triples} ω(w₁) ω(w₂) ω(w₃) L_block ≤ exp(−V/250). (4)

For each p in P draw z_p uniformly from the incoming set, independently.
When p divides none of the products, the fraction of initial choices
surviving the whole triple is exactly the product of r's at this prime.
The affine updates are injective. For a prime dividing a product impose
no condition on z_p, even on steps before the hit. Thus L_block is at
most the probability of survival at the unused primes.

We can consequently sum over the three words independently subject only
to their individual goodness and the unused-prime test, then average
over z. Fix z for now. Write d_i and b_i for the products and offsets of
the three words, and U_j for the prefix offsets of the third word, j<t.
A necessary test at every p in P not dividing d₁d₂d₃ is

    z_p + b₁ + d₁ b₂ + d₁ d₂ U_j ≠ 0 mod p      (0≤j<t).          (5)

This follows by iterating the equations up to the j-th state of the
last word.

### Mass within each product

There are ≤exp(ηt+o(t)) distinct good products, since d≤Z implies
d_l=1, there are ≤exp(ηt) choices for d_m and at most
(1+Bt/log 2)^Y choices for the small-prime exponents. At fixed d every
offset determines at most one good word. Indeed for any suffix its
product d' has no prime divisor above Z, and each p|d' has nonzero
initial label in that suffix. The affine equation implies its offset
is coprime to d'. Thus gcd(d,b−1) recovers the first letter from
b=1+a₀ b_tail. Iterate on the suffix as in the
[decoding lemma](code/OrbitCode.lean).

Give every good word weight ω(w). By (2) their total weight is
≤exp(o(V)). Discard triples for which the **total weight** at either
of the first two specific products is below exp(−t/1000). The discarded
mass is at most 2 exp(ηt+o(t)−t/1000+o(V)), negligible in (4).
No such condition on the third product is required.

Conditioning the remaining first and second weights separately on
their products gives independent offsets b₁,b₂ in [0,d₁), [0,d₂).
Each has largest atom ≤exp(t/1000)/d_i by decoding and ω(d_i)≤1/d_i.
Both d_i≥2^t.

### The sieve

Fix the two products and the third word. Remove from P all prime divisors
of the products and of nonzero differences of the t distinct U_j.
There are O(Bt³/log t) removed primes, since each number has log size
≤Bt. Their reciprocal sum is O(B/log t)=o(1). The entire band has
reciprocal sum bounded below by a positive constant, by the
[binomial coefficient bounds](orbit-multiscale-2026-12-27.md).
At each remaining prime (5) forbids exactly t residues of b₁+d₁ b₂.

Apply [the independent-summand sieve, §4](orbit-all-costs-2026-12-27.md#4-a-sieve-for-two-independent-summands).
It gives probability ≤exp(−V/200) uniformly in the fixed data.
Multiplying by the product of the three total masses costs exp(o(V)).
Adding the discarded mass and averaging over z proves (4). In particular
the three independent draws here only serve to estimate a weighted sum.
No independence along a given admissible word was assumed.

## 3. Concatenation and removal of both weights

Consider words of length n≥24t admissible through Z with

    log D ≤ Cn,          log D_m ≤ η n/100.                       (6)

Partition into q=⌊n/(3t)⌋ successive triples and a tail shorter than
3t. Admissibility is inherited by every subword. At most n/(100t)
triples can have a length-t part violating the product bound Bt, and
at most n/(100t) can violate the medium-prime bound ηt. Thus at least
n/(4t) triples are good.

Fix the set of good positions. Use (4) at good positions, uniformly in
the entering sets. At all other positions and for the tail use (2),
forgetting the entering sets and using only the necessary condition of
admissibility through Y and L_block≤1. This multiplication of row bounds
is valid by backward induction, because each bound is uniform in the
incoming sets. There are at most 2^q choices of positions. Since
(q+1)o(V)=o(nX) and q log 2=o(nX), the result is

    ∑ ω(w) L ≤ exp(−nX/1000+o(nX)) ≤ exp(−nX/1250).             (7)

Combine (3) and (7). The elementary finite inequality used is

    c² (∑ w_i)^3 ≤ (∑ w_i h_i / √r_i)^2 (∑ w_i r_i)

for w_i≥0, h_i≥c≥0 and r_i>0. This is Hölder, also checked directly as
`OrbitChain.Survivor.compensate` in [Lean](code/OrbitSurvivor.lean).
Here w_i=ω(w), r_i=L, h_i=2^(−J) and J≤Cn/(3 log t) since each
hit costs at least 3 log t. Hence we may take c=exp(−o(nX)), uniformly
since C/log log t tends to zero. Consequently

    ∑ ω(w) ≤ R^(2/3) exp(−nX/3750+o(nX)).

Finally (6) gives δ log D_m + γ log D_l ≤ (6η/100+η)nX. Removing
the tilts leaves, for all sufficiently large t,

    ∑_{(6), admissible through Z} 1/D(w) ≤ R^(2/3) exp(−nX/5000). (8)

The factor R depends on t alone, with log R=O(t⁴ log t). No assumption
on the largest individual letter was needed in (6) or (8).

## 4. Finding a cheap band for each word

Choose N=⌈100(C+1)/η⌉ scales starting at a sufficiently large integer t₁
and recursively put

    t_{j+1}=⌈exp(3Bt_j)⌉.

The intervals (Y_j,Z_j] are disjoint, since ⌊√t_{j+1}⌋>exp(Bt_j).
The sum of the N medium-prime costs of a given word is at most log D.
Some scale thus satisfies (6). Demand admissibility through Z_N and sum
(8) over scales. This proves (1) for n≥24t_N, taking c=min_j X_j/5000
and A at least the sum of R_j^(2/3). With C fixed there are finitely
many remaining lengths and finitely many words for each under log D≤Cn.
Enlarge A for these cases. No choice of scale or prime cutoff depends
on n in this fixed-C argument.

## 5. A uniform consequence

Write log^{(r)} for r iterated natural logarithms and L=log* n.
For each fixed integer r≥1, all sufficiently large n satisfy

    ∑_{admissible through n, log D ≤ κ n L} 1/D(w)
        ≤ exp(−n/(6000 log^{(r)} n)),       κ=10^(−11).           (9)

Indeed set C=κL and start at t₁=⌈exp(exp((C+1)²))⌉. It tends to
infinity and ensures C≤√(log log t_j). All the estimates above are
uniform in that range. Also log* t₁=o(L) and
t_{j+1}≤exp(exp(t_j)), so log* t_N≤log* t₁+2N≤L/2 eventually,
since N≤10^8(C+1)+1. Thus for every fixed h, t_N≤log^{(h)} n
eventually, by comparing log* on both sides. In particular n≥24t_N
and Z_N≤n. For the latter use t_N≤log log n and B=O(1+L).
The bound t_N≤log^{(r)} n implies X_j≥1/log^{(r)} n for all j
eventually. The logarithm of the prefactor ∑ R_j^(2/3) is
O(log N + t_N⁴ log t_N)=o(n/log^{(r)} n), using also t_N≤log n.
Now (8) gives (9).

For a concrete consequence let M be a large integer and set

    n=⌈(2/κ) log M / log* M⌉.

Then n≤M, log* n≥log* M−2 and log M≤κ n log* n for large M.
Indeed n≥log log M eventually. Any path in (M,M²) of length at
least n has a prefix of exactly length n admissible through n with
D<M. By (9), for each fixed r≥1, the number of possible tops is at most

    2 M² exp(−n/(6000 log^{(r)} n)).

The [seven-prefix argument](orbit-multiscale-2026-12-27.md) applies to
shorter paths as well and gives a different saving. For the present
length, taking r≥2 improves its saving for large M. For fixed linear
length in log M, (1) gives a genuine power saving in M.

## 6. Uniformity in the terminal and in short intervals

Here are two local consequences of (1). For length n let W be the
admissible words in (1) with the further bound D≤T, T real. Write
S=∑_{w in W} 1/D. The following two estimates hold for arbitrary W
with 1≤D≤T.

* At each fixed terminal integer b, there are at most T S possible
  tops. Indeed each word gives at most one top Db−B_n.
* For **all** terminals together, any interval [a,a+H) with a,H
  nonnegative integers contains at most (H+T) S possible tops. Each
  word puts the top in one class modulo D, giving at most H/D+1
  choices regardless of the terminal.

Both deductions are checked in [OrbitLocalCount.lean](code/OrbitLocalCount.lean)
as `fixed_terminal` and `interval`.

For the original misses write M=2^m and use

    T=M^(1−1/(4K)),     δ_K=c/(4K log 2),     C=(4K−1)log 2,

with c from (1). The normalized path product is <M/2^n≤T.
Summing the two bounds over n≥m/(4K) therefore gives, uniformly in
the other parameters as m tends to infinity,

    #distinct normalized tops at any fixed b
       ≪_K min(T, M²/(b−1)) M^(−δ_K),

    #distinct normalized tops in any interval [a,a+H)
       ≪_K (H+T) M^(−δ_K).

The first bound also uses D(b−1)<M². The second saves a factor
M^(δ_K/2) relative to H already for H≥T M^(−δ_K/2).

### A shorter interval without individual multiplier bounds

In fact for every fixed α>0, some ρ=ρ(K,α)>0 gives

    #distinct normalized tops in any interval [a,a+H)
       ≪_{K,α} H M^(−ρ)       if H≥M^(1−1/(2K)+α).              (10)

To see this take β=min(α/2,1/(8K)) and l=⌊βm⌋. This is a common
prefix length for all the misses. The remaining n−l multipliers
cost at least a factor 2^(n−l), so the prefix product satisfies

    2^(2n−l) D_l ≤ 2^n D_n < M,
    D_l < M^(1−1/(2K)+β) ≤ H.

Also log D_l≤m log 2≤(2 log 2/β)l for large m. Apply (1) at length
l with C=2 log 2/β to the set of possible prefixes. Each original top
lies in the class −B_l mod D_l of its prefix, independently of the
remainder. The interval bound with T=H gives ≤2HA exp(−cl), proving
(10) with ρ=cβ/log 2. There is no sum over n. The exact prefix
equation and product inequality are checked as `segment_top` and
`prefix_budget` in [OrbitLocalCount.lean](code/OrbitLocalCount.lean).

### Bounded initial multipliers

There is a shorter-interval version under a prefix cost bound. For
example fix R₀≥2 and consider paths whose first l=⌊log H/log R₀⌋
multipliers all exist and are ≤R₀. Take C=log R₀ in (1) and M≥Z(C).
The prefix product is at most H. Applying the interval estimate at
length l gives O_{R₀}(H^(1−c/log R₀)) possible tops in any interval
of H≥R₀ consecutive integers. For a miss with all multipliers ≤R₀
the prefix exists whenever H≤R₀^(m/(4K)). This assertion does not
cover unrestricted prefixes of large cost.

## 7. A short stationary argument and a finite lower bound

Here is a corollary of the finite word bound, on paper. Use the
refresh process in [the stationary argument](orbit-all-costs-2026-12-27.md),
§§1–2. The independent audit suggested applying the atom estimate
directly to (1). For a specified multiplier word of length n, the
probability of that word, conditional on any starting point, is at most

    rad(D)/D.

Indeed a specified sequence of edges with all refreshed labels has
probability 1/D. At a prime dividing D the next activation forces
every refresh except the last, by inverting the intervening inactive
steps. At most p−1 choices remain. The same proof applies to the
finite process tracking all primes through an integer Y≥2, choosing
the multiplier from the active primes only. Every word so generated
is admissible through Y.

For a putative stationary law of the infinite process with finite
mean log cost L, take C>2L and the constants in (1). Stationarity gives
E log D=nL and E log rad(D)=o(n). For the second estimate, primes up
to a fixed cutoff contribute a bounded amount. Above it, the expected
contribution per step is bounded by the tail of the summable mean
log cost. Now the event

    log D ≤ Cn,    log rad(D) ≤ cn/2

has probability at least 1−L/C−o(1) by Markov's inequality. All
words generated here are admissible through Z. Summing the atom
estimate and applying (1) bounds the same probability by
A exp(−cn/2), a contradiction. This deduction uses neither entropy
nor conditioning on the infinite past.

There is also a quantitative statement for the finite process. Let
n=Y² and κ=10^(−11). Uniformly in the initial state, for all large Y,

    Pr(log D ≤ κ n log* n) ≤ exp(−n/(12000 log n)).

In fact the proof of (9) with r=1 only uses admissibility through
Z_N. Here t_N≤log log n eventually and B=O(1+log* n), so
log Z_N=B t_N=o(log n) and Z_N≤Y. Hence (9) applies with this
smaller cutoff. Also log rad(D) ≤ Y log Y = o(n/log n), since
every multiplier is supported on the tracked primes. Multiply the
right side of (9) by exp(Y log Y) and use the atom bound.

Any stationary law of this finite process consequently has mean
one-step log cost at least

    κ log*(Y²) (1−exp(−Y²/(12000 log(Y²)))).

This follows by taking expectations over the n steps. No mixing
time or uniqueness assumption is needed. The probability bounds
are for the specified refresh rule. An individual trajectory can
still carry arbitrarily small probability, so this does not prove
a worst-case estimate for prime paths.

## Verification and limitations

Local Lean checks include the field update, its cardinality, the
square root row bound and cubic interpolation in
[OrbitSurvivor.lean](code/OrbitSurvivor.lean). Earlier finite checks
cover [decoding](code/OrbitCode.lean) and parts of the
[sieve proof](orbit-all-costs-2026-12-27.md#scope-of-verification).
All 46 orbit modules passed a joint import with 107 axiom queries using
only the permitted axioms. The weighted counts, complete sieve,
asymptotics and conclusions (1) and (9) remain paper proofs.

### Finite numerical check

[orbit_survivor_check.py](code/orbit_survivor_check.py) tests primes
2,3,5,7 and treats the last three as the band. It checks every local
residue word of lengths 1 through 4 at each prime, comparing the forward
set with the result of enumerating terminal residues and working backwards.
It then sums weights for all words on 54 letters of the form
2^e 3^f 5^g 7^h with e=1,2 and f,g,h=0,1,2. Histories with identical
current sets are grouped, retaining separate counts and exact rational
masses. No extra tilts are used.

For each nonhit with r>0 the charged sum uses (1+r)/(2r)≥1/√r.
With the size ratio included this contributes (1+r)/2, giving the
same row bound. The ordinary and charged sums both include the final
to initial size ratios. The retained column sums L/D without these
ratios. The second starting set at each p keeps odd representatives and
p−1. Only the displayed decimals are rounded.

| Starting sets | Depth | Final set tuples | Legal words | Ordinary | Charged | Retained |
|---|---:|---:|---:|---:|---:|---:|
| All units | 4 | 863 | 3237200 | 0.242420 | 0.167334 | 0.117279 |
| Restricted | 4 | 1005 | 2480112 | 0.242271 | 0.160381 | 0.088791 |

A separate full enumeration, without merging histories, checked each
legal word against the reversed equations and checked uniqueness of
(D,offset). The counts and the six displayed decimals of all three
mass columns agreed at every depth from 1 to 4. Among the depth-four
words the inequality L_block ≤ unused-prime survival probability was
strict in 3162910 and 2406362 cases respectively. The fast grouped
version is retained for reproduction. These tests cover the finite
dynamics and weights only.

### Pointwise gap

A single legal all-doubling word has weight 2^(−n). This is far below
the upper bounds and can satisfy every fixed finite admissibility test
by taking all labels equal to 1. The proof gives no pointwise exclusion
of such a prime path. The original node is still open.
