# What the two projection inequalities detect

Local Lean 4.36.0 results on `p1055_orbit_product_cover` v1. The
full node is open. The first result applies to **any** finite set
of nonnegative integers R, with no orbit or multiplicity assumptions.
The last result uses exactly the iterated-gcd orbit and a prime
terminal at K=1. It changes the last hit cutoff to two.

## 1. One test per small prime

Fix D>0 and let M be the projection cutoff. Write h(x)=gcd(D,x).
In [OrbitProjection.lean](code/OrbitProjection.lean) the predicate
`OrbitChain.Projection.Tests D M R` contains both original inequalities
for every q supported on primes up to M, every I ⊆ R and every j.
The following conditions are equivalent.

* Both inequalities hold.
* For every prime p≤min(M,|R|), write D=t d where t=p^e and p∤d.
  The set of residues

      { x mod (tp) : x∈R, t | x }

  has fewer than p elements. This is `tests_iff_small`.
* There exist arbitrarily large common integers b such that for every
  x∈R there is an integer u≥0 with h(x)u+x=Db and no prime ≤M
  dividing u. This is `tests_iff_seed`. These auxiliary b need
  satisfy neither the size window nor primality.

For necessity take q=tp and I={x∈R : t|x}. The allowed residues on
the right of the first projection inequality are nonzero multiples
of t. Their number is at most p−1. For p>|R| the test is automatic.
This proves in particular that the projection predicate stabilizes
as soon as M reaches |R|.

For sufficiency, multiplication by D maps one period modulo p
injectively to the multiples of t modulo tp. Choose b mod p so
Db misses the indicated set. If Db ≡ x mod p h(x), then p cannot
divide D/h(x), since otherwise p h(x) divides both D and x.
Thus t|h(x), so t|x and Db ≡ x mod tp, a contradiction.
Combine the choices by CRT and increase b by full periods.
Then the u above exist. The earlier theorem `projection_rough`
applied to every subset proves both inequalities. The proof
includes p dividing D, R empty, x=0 and q=1.

### Consequence for the actual terminal

If b>M is prime, x≤Db for x∈R, and no hit occurs at any nonzero
point up to min(M,|R|), this same b is an auxiliary seed at that
smaller cutoff. The missing point x=0 would require p|b.
Stabilization restores the full projection inequalities.
Thus `cover_of_failure` produces a small hit from **any** failed
projection, regardless of the size of the modulus of that failure.

In particular `drop_tests` removes the entire projection predicate
from `Uncovered L M s b D A` whenever L≥min(M,s+1), retaining all
other hypotheses verbatim. This includes L=M. The result also
explains why arbitrarily large composite moduli do not compensate
for a small final cutoff in the [weighted sieve](orbit-weighted-2026-12-27.md).

Independent check of the thin criterion against an exhaustive search
for b modulo the primorial, with D=1,…,20, M=2,3,5,7 and every subset
of {0,…,7}, gave 5,731 successes in 20,480 cases and no discrepancies.

## 2. Two doubling runs with a single jump

Read the chain upwards, using x ↦ 2x−1 for a doubling. Starting at
1+t, perform a doublings, then x ↦ 2d x−1, then c doublings. The
two starting offsets from 1 are t and

    J = 2d(1+2^a t)−2.

For each odd prime p let a clear residue r mean that 1+2^i r is
nonzero for every i≥0. In [OrbitSingleJump.lean](code/OrbitSingleJump.lean),
`OrbitChain.Contact.SingleJump.criterion` states that for d≥1
there is a t with t and J both clear modulo p exactly when

    p ∤ d   and   (ord_p(2)=p−1 implies p | d−1).                (1)

If p|d then J=−2 mod p fails. If the order is full, zero is the
only clear offset. Otherwise choose a nonzero clear residue r.
Multiplication by −r sends every bad offset into the nonzero clear
offsets. If no pair worked, the affine map t ↦ J, followed by
multiplication by −r, would inject the finite set of clear offsets
into itself and miss zero. This proves sufficiency without any
distribution estimate. The prime 2 allows t=0. CRT synchronizes the
choices. The infinite tests are exact for both finite runs whenever
p≤min(a,c)+2.

### Back to the actual iterated-gcd orbit

Set d=2^z, F=2^(c+1)d, s=c+1+a and

    D=F·2^a,     A=2^(c+1)+F(2^a−1)−1.

The orbit from A under x ↦ x−gcd(D,x) consists precisely of

    A+1−2^j        (0≤j≤c),
    D−F·2^i        (0≤i≤a),

with gcd labels 2^j and F·2^i respectively. For b=t+1 the normalized
values (Db−x)/h(x) in the two rows are 1+2^(c−j)J and 1+2^(a−i)t.
Thus the common-seed equivalence gives an exact characterization of
all projections by these two finite runs. See `orbit`, `projects_iff`
and `finite_test` in [OrbitJumpProjection.lean](code/OrbitJumpProjection.lean).
For a projection cutoff Y≤min(a,c)+2 the only constraints are
p | 2^z−1 for every odd full-order prime p≤Y. For arbitrary Y the
finite-run characterization still holds.

Independent checks tested (1) on 97,160 triples (p,d,a) with odd
prime p≤251, 1≤d≤2p, 0≤a<min(8,p−1). A separate reconstruction
of the orbit for 0≤a,c≤12 and 1≤z≤9 compared its thin test with
direct searches for t at each prime through the orbit cardinality.
All 8,838 local comparisons agreed.

## 3. An exact boundary involving the base-two primitive root conjecture

In [OrbitJumpMiss.lean](code/OrbitJumpMiss.lean) set a=c=l,
s=2l+1, m=4s, M=2^m. Use the D,A above, so D=2^(s+z).
Let `Example l z` mean there is a prime M<b≤2M satisfying
`Uncovered 2 M s b D A`. This includes the upper bounds on Db and
Db−A, the cardinality, sum and nesting tests and **all** projections
at M. The final hit cutoff alone is two.

The local theorem `balanced_iff` proves the equivalence

    (∀ z≥1, ∃ N, ∀ l≥N, ¬ Example l z)
        ↔ (∀ n, ∃ prime p>n with ord_p(2)=p−1).

Indeed for z≤l the size budget holds. Given the projections, choose
a prime by Bertrand's postulate. Every path value is odd.
The common auxiliary seed at M and `exact_of_rough` recover all
the remaining conditions. Conversely, every example supplies the
projections. If the full-order primes are unbounded, a single one
above 2^z suffices to rule out the projections once both runs
are long enough. If they are bounded by n, take z=n!. Then (1)
holds at every prime for d=2^z, for arbitrarily large a,c,Y.
This is a logical equivalence. Neither side has been proved here.
In particular it gives no implication from the original L=M goal
to the primitive root conjecture.

A paper extension allows any **fixed** last cutoff L≥2 in this
equivalence. In the bounded-full-order direction choose t for the
primes through L by (1) and CRT, possibly depending on l. Then
1+t is a unit modulo the fixed primorial. By the fixed-field
[Chebotarev theorem](https://arxiv.org/pdf/1803.02823#page=1) in the
cyclotomic field, every unit class has a prime in (M,2M] for all
large M, uniformly over these finitely many classes. Use this b
for the actual terms and the same independent projection seed as
before. The reverse implication already uses only the projections.
No effective threshold uniform in L follows from this argument.

## 4. Arbitrary words and the scope of the obstruction

The independent audit supplied two complementary modules, rebuilt locally.
[OrbitReturnGrowth.lean](code/OrbitReturnGrowth.lean) gives a lifting
rule for the least product of nontrivial returns through units, using
a splitting argument at a long internal run. For nested positive moduli
with finite sweeping lengths, unbounded return costs are equivalent
to unbounded moduli.

[OrbitReturnWindow.lean](code/OrbitReturnWindow.lean) proves
`OrbitChain.Spacing.ReturnWindow.window_iff`. Let Y(l) tend to infinity,
Q be the primorial of Y(l), and W(l) be arbitrary. Take starts 1+n with
W(l)≤n<W(l)+Q. Require l doublings, a nonempty intermediate word
of x ↦ 2j x−1 starting and ending with j≥2, then l more doublings,
with all vertices units modulo Q. Uniform divergence of the product
of the intermediate j's is equivalent to unbounded full-order primes.
The necessary direction uses just one jump. The sufficient direction
allows unrestricted starts. This statement gives neither actual
primality of every vertex nor control in much shorter intervals.
