# Signed binary expansions at any long doubling run

Local Lean results for `p1055_orbit_product_cover` v1. This extends
[the backward test](orbit-backward-2026-12-27.md) from a single block
of ones to every sum of at most three signed powers of two. It also
applies inside a mixed word with no restriction on the other ratios.

## Pointwise covering criterion

Use the original orbit X and its consecutive gcd ratios a. At any i≤s
let L be the length of the run of twos immediately **before** i in
the descending word. Write P,C for the product and offset of the
remaining s−i ratios, starting at P=1,C=0 and updating

    (P,C) ↦ (P a_j, C+P).

Put B=13611498349616877384675. Under the original size, primality
and nesting assumptions the following conditions imply the original
final covering congruence.

    L ≥ 2129,    4m ≤ B(L+1),
    P b − C − 1 is a sum of at most three signed powers of two.

This is `OrbitChain.Contact.cover_at_run` in
[OrbitThree.lean](code/OrbitThree.lean). The expression is an ordinary
natural subtraction in that statement. On a miss, the equations of
[the chain reduction](orbit-chain-reduction-2026-12-27.md) give the exact
identity u_i+C=P b. No trial factorization or guessed intermediate
vertex is needed. Failure of the test to apply does not certify a miss.

For a terminal run use i=s, P=1, C=0. For a pure word with m≤4Ks
it suffices that

    s ≥ 2129,    1 ≤ K ≤ 850718646851054836542.

Thus the test handles a contiguous block of ones in b−1, a block
with one missing bit, a block plus an isolated bit, any string with
at most three ones, and the other sign choices as well. In particular
a block of arbitrarily many ones can have signed weight two. For a
pure word the previous one-block result had the smaller K range
through 182004828146552348 and the lower threshold s≥195. It still
applies at shorter lengths.

## 1. Two tests with variable moduli

Use b here for the lower endpoint of the chosen run, which may be
an interior vertex of the original path. Write b−1=2^v w, allowing
v=0. A miss supplies

    1+2^j(b−1) prime for 0≤j≤L,     2^(L+1)+1 < b < 2^(2m).

Indeed 2s<m follows from 2^s≤D and 2^s D<2^m. The earlier theorem
`negative_shift` excludes every divisor q of w+2^i for which 1<q<b
and 2 has a positive period at most L+1 modulo q. The index i is
arbitrary. Use this at the following composite moduli.

* If 2^k−1 divides w+2^i, then every divisor d>1 of k exceeds L+1.
  Otherwise take q=2^d−1. For 1<k<(L+2)^2 this forces k prime.
* If 2^k+1 divides w+2^i and k>0, write k=t h with h odd.
  Then 2t>L+1. Otherwise take q=2^t+1 and use the period 2t.
  In particular this holds with t the largest power of two dividing k.

[OrbitShift.lean](code/OrbitShift.lean) names the conclusions `Clean`
and `Deep`. They do not require a fixed upper bound on K.
For w=2^k−1 the two shifts i=k and i=1 imply that k+1 is clean and
k is deep. For every fixed K, on a pure run with s≥8K, k+1 is
therefore prime, since k≤2m≤8Ks. For w=2^k−2^i−1 with 0<i and
i+1<k, the shifts i and 0 give the same clean condition on both
k and k−i. The shift i+k gives the deep condition on i, using

    w+2^(i+k) = (2^k−1)(2^i+1).

The Lean statements are `solid_exponents`, `clean_prime` and
`hole_primes`. The two clean differences for a hole are subject to
the square threshold on k for the primality conclusion.

## 2. A common form for the sign patterns

Define Signed(w,d,u,z) for d>0 by either equality

    w+2^z = 2^u(2^d+1),      w+2^u(2^d+1) = 2^z.

Here d is the difference of the exponents with equal signs. In the
first case the second test above applies at shift z. In the second
case use

    w+2^(d+z) = (2^d+1)(2^z−2^u).

In both cases d is deep. Also 2^d≤2w unless w=2^u. To see the bound
compare z with u+d. The closest power below 2^(u+d) is half as large
and the closest power above it is twice as large. Equality of the
exponents gives the exceptional power w=2^u.

At length 35 the earlier sweep test forces 15|w, excluding this
exception. Modulo 15 each power of two is 1,2,4 or 8. No sum of one,
two or three such residues is zero. Only mixed signs remain. A repeated
same-sign exponent combines into one power. A difference 2^a−2^c>0
has the first form with u=c, d=a−c, z=c+1. All other mixed triples
already have the displayed form after ordering the same-sign pair.
The reduction `three_sparse` takes the raw integer b−1 with v=0.
Alternatively `cover_sparse` and `pure_sparse` in
[OrbitSparse.lean](code/OrbitSparse.lean) work with an explicitly
given factorization b−1=2^v w.

## 3. Lifting the simultaneous exponent constraints

Put H=4B=54445993398467509538700. The main finite calculation proves

    H | d,      u+1 ≡ z mod H.

The primes used, in order, are

    3 5 13 19 61 67 101 131 163 211 419
    443 491 523 677 829 941 1291 1373 1427 1453 2131

At each of these primes p, 2 has order p−1 and p≤L+2<b.
Consequently p divides w. Both sign patterns imply the same relation

    2^d+1 ≡ 2^(x+1) mod p,      x=(H−1)(u+1)+z.

Indeed x+1+u=H(u+1)+z and p−1 divides H. Crucially x is the same
integer at every prime.

Suppose C divides both d and x, initially C=1. Put g=gcd(C,p−1)
and n=(p−1)/g. Restricting d,x modulo p−1 leaves at most n choices
for each. At each listed prime the only pair 0≤a,c<n satisfying

    2^(ga)+1 ≡ 2^(gc+1) mod p

is (0,0). Thus lcm(C,p−1) divides both d and x. Iterating gives H.
The successive n are

    2 2 3 3 5 11 5 13 9 7 19 17 7 29 13 23 47 43 7 31 11 71.

[OrbitExponentLift.lean](code/OrbitExponentLift.lean) checks the order
and pair comparisons with `decide +kernel`. See `lift_pair`, `advance`
and `force_signed`. An independent local calculation computed the
set T={2^(gj) mod p | 0≤j<n} and found T ∩ (2T−1)={1} at each step.
It also confirmed that H is the final lcm and B is odd.

## 4. Consequences for all K

Since d is deep and B is odd with B|d, apply the second test to
t=d/B. Then B(L+1)<2d. The size estimate 2^d≤2w<2^(2m+1) gives
d≤2m. Therefore B(L+1)<4m, contradicting the covering criterion.
The constants are independent of the total length outside the run.

Even without the inequality on m there is a restriction on d. For
m≤4KL let T=2^⌊log₂(L+1)⌋. The largest power of two dividing d is
at least T. Combining this with B|d gives

    d = T B r,      1 ≤ r,      B r < 16K.

Thus there are at most ⌊(16K−1)/B⌋ possible differences at a fixed
run length for K≥1. This is `signed_grid` in
[OrbitGrid.lean](code/OrbitGrid.lean). If the common power of two is
factored out so w is odd, at least one of u,z is zero. The congruence
in §3 then restricts the other exponent to one class modulo H.
These conditions leave candidates when K exceeds the finite threshold.

## Status

Five new modules compiled with Lean 4.36.0. All 41 orbit modules
imported jointly and all 83 inspected results used only the permitted
axioms. There was no Host verification, claim or remote write.
The argument supplies no bound on the signed binary weight from above.
A pure path can still have an arbitrary higher-weight endpoint, and
a general word need not have an adequately long doubling run.
