# Many bit lengths from a single failure

Local research on `L-erdos-p1055`, node `p1055_orbit_product_cover` v1.
All main implications in §§1–4 have local Lean 4.36.0 proofs. They use no
external search or graph enumeration. The density estimate required in
§1 is open. The [finite example](#5-finite-example) improves the lower
bound on the original K=1 threshold.

## 1. An equivalent test using only adjacent steps

Use L for the desired density denominator, k for a selectable length
parameter and r for the size restriction. These are positive integers.
For a bit index n put

    M = 2^n,    d = ⌊n/(16kr)⌋.

Count the index n just once if **any** D,A,b pass the following test.

1. gcd(D,A)=1, A<D, 2^d D<M and D^r<M.
2. b is a prime with M<b<2M.
3. Starting at X₀=A, put h_i=gcd(D,X_i), X_(i+1)=X_i−h_i.
   Require X_d=0 and, for i<d, X_i>0 and 2h_i dividing h_(i+1).
4. For every i<d there is no prime p≤M satisfying both

       p^(2r) < 2^r M^(r+1),      Db ≡ X_i mod p h_i.

This is `OrbitChain.Centers.Scan k r n` in [OrbitScan.lean](code/OrbitScan.lean).
The test has no all-moduli projections, orbit sum, all-pairs comparisons,
D-dependent interval for b or search over lengths. For fixed r its prime
cutoff is at most √2 M^(1/2+1/(2r)). Only large n are relevant.

**Theorem.** The node statement as recorded in [OrbitChain.lean](code/OrbitChain.lean)
is equivalent to the following assertion, `ScanSparse`.

For each L≥1 there exist k≥L, r≥1 and N such that for every m≥N,

    2L · #{ n in [m,2m) passing the test } ≤ m.                   (1)

The theorem is `OrbitChain.Centers.orbit_cover_iff_scan`. Its statement
bounds the cardinality of every finite subset of passing indices. This is
equivalent since the entire range is finite. The threshold N may depend
on the selected parameters. One may also prescribe k=L and any fixed
r≥1 for every L. Indeed the node would eventually give no passing
indices for any fixed pair, while this more specific density estimate
implies (1). Failure of the node forces a fixed L such that for every
k≥L and r≥1, (1) fails for arbitrarily large m.

This changes the target from an estimate for the **number of exceptional
primes** to an estimate for the **number of bit lengths with even one
exception**. The earlier [aggregate estimate](orbit-finite-costs-2026-12-27.md)
can allow one chain in every band, so it does not establish (1).

## 2. Selecting many simultaneous centers

Use the [sublinear criterion](orbit-chain-reduction-2026-12-27.md).
Take primes u₀,…,u_s in (2^m,2^(2m)) with u_(i+1) dividing u_i+1,
where m≥1 and m≤Ls. A miss for the original parameter K supplies this
input with L=4K. Let k≥L. Write f_i=⌊log₂ u_i⌋ and B=8k. All primes
are odd and strictly above 2^(f_i). The ratios (u_i+1)/u_(i+1) are even. Thus
2u_(i+1)≤u_i+1 gives f_(i+1)<f_i. All indices f_i are in [m,2m).

Call i good on the left if f_j−f_i ≤ B(i−j) for every j≤i and good
on the right if f_i−f_j ≤ B(j−i) for every j≥i through s.

For a descending f the number of left exceptions times B is at most
f₀−f_s. Induct on the length s. For a good endpoint s apply the
previous result at s−1. Otherwise choose a violated inequality at
t<s, set aside every index in (t,s], and use the result through t.
Their cost B(s−t) is covered by f_t−f_s. For the other side apply
the same argument to g_j=f₀−f_(s−j).

As f₀−f_s<m≤ks, each side loses fewer than s/8 positions. Remove
also the first and last ⌊s/8⌋ positions. More than s/2 positions remain
good simultaneously. Their bit indices n=f_i are distinct. Hence they
supply a set T satisfying

    s < 2|T|,       m < 2L|T|,       T ⊆ [m,2m).                 (2)

For any surviving i put b=u_i and R=⌊n/(16k)⌋. Then R≤⌊s/8⌋.
Both directions exist out to R steps. For every 0≤j≤R,

    u_(i−j) < 2^(n+8kj+1),        2^n < 2^(8kj) u_(i+j).

Moreover u_(i+j) is the j-fold iterate from b of the greatest prime
factor of x+1. The original size window makes that prime unique at
each step. This is the predicate `Center k n b`. The construction
uses arbitrary ratios. See `left_bound`, `right_bound`, `many`,
`rank_step`, `at_center` and `bands` in
[OrbitCenters.lean](code/OrbitCenters.lean).

## 3. A whole family at each selected index

Fix any r≥1. At each n in T the **same b** gives genuine misses at
scale 2^n for every length d≥1 with 16krd≤n. Read the d incoming
edges in descending order and write D for their multiplier product.
For each step x+1=ay one has a(y−1)≤x−1. Therefore

    D·2^n ≤ D(b−1) ≤ u_(i−d)−1 < 2^(n+8kd+1).

It follows that D<2^(8kd+1), hence 2^d D<2^n and D^r<2^n. The incoming
primes all lie in (2^n,2^(2n)). The canonical orbit has A=Db−u_(i−d)
and gcd(D,A)=1. The proof of `exact_of_rough` in OrbitChain exposes
the actual D and A, including their gcd, while preserving the previous
`cutMiss_of_rough` interface.

Theorems `incoming`, `product_control`, `short_miss` and `families`
prove this construction. The node is equivalent to the density assertion
using these two-sided families by `orbit_cover_iff_sparse`. It is also
equivalent to checking just one length d=⌊n/(16kr)⌋ with the original
projection tests, by `orbit_cover_iff_single`. For n≥16kr this d satisfies
n≤32krd. The sublinear criterion consequently excludes such misses for
large n if the node holds. Conversely a violation of the sublinear
criterion produces (2) with the full family, contradicting (1).

## 4. Why the short test recovers the original orbit

Suppose d≥1. The simple conditions give Db<M² by 2D≤2^d D<M and
b<2M. With g=h_i put v=(Db−X_i)/g. This is integral by the gcd
definition. Since X_i≤A<D and b>M, one has M<v<M². If v is composite,
its least prime factor p satisfies

    p² ≤ v ≤ Db,     p < M,     p^(2r) ≤ D^r b^r < M(2M)^r.

It gives the forbidden congruence at the same X_i. All v are prime,
including the last one b. Telescoping the adjacent ratios a_i=h_(i+1)/h_i
gives product D, since h₀=1 and h_d=D. Apply `exact_of_rough` to these
same normalized values. It reconstructs the original D,A and **all**
the conditions of `Uncovered`, including both projection inequalities.
In the reverse direction cardinality forces no early zero, nesting
implies the adjacent condition, and the full no-hit condition excludes
every small hit. See `small_factor`, `of_simple`, `to_simple` and
`scan_iff`. The length restriction matters here. For n<16kr, rounding
can produce d=0 and the equivalence only uses scales beyond this range.

## 5. Finite example

[OrbitExtension.lean](code/OrbitExtension.lean) certifies the following
miss of the **original** statement at K=1.

    m = 44,   s = 11,   M = 17592186044416
    D = 3322675200,   A = 1793072861,   b = 48378512609107
    2^s D = 6804838809600
    upward multipliers = 2,20,2,6,52,2,8,2,8,26,20

Remove the lowest vertex of the [m=40 chain](code/OrbitWitness.lean),
then prepend two new larger primes in descending order. They are

    160746084059165329973539 = 20·8037304202958266498677−1,
    8037304202958266498677   = 26·309127084729164096103−1.

The discovery step tried even multipliers using a probable-prime
filter. The proof uses explicit Lucas certificates for both primes
and their required auxiliary primes. It reuses `primes40` for the
other ten primes. `instance44` checks the indicated D,A,b with
all original orbit conditions. `miss44` and `threshold_ge_45` show
that a valid K=1 threshold must be at least 45.

The example above has b>2M and therefore does not itself meet the
new single-band test at n=44. For a separate conversion check keep
all thirteen vertices, including the old endpoint. Their subchains
give eleven distinct indices passing Scan(1,2,n) in [40,80).

    n = 40,45,46,50,51,54,60,61,64,65,68.

For example at n=68 the two incoming steps have D=520 and A=21.
The Lean theorem `sample_scans` verifies the entire list. Here d=1
or 2 depending on the index. The test allows d=1 at small scales,
whereas the original node requires s≥2. These finite examples give
no lower density as m tends to infinity.
