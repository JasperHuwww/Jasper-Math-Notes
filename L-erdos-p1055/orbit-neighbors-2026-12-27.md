# Neighboring powers of two and a uniform factor of three

Local pointwise result for `p1055_orbit_product_cover` v1. This strengthens
[the two-sided tests](orbit-window-2026-12-27.md) by using both sides of
the nearest powers of two. It does not involve averaging over paths.

## Main statement

For a missed orbit write b−1=2^v w, with w odd, and let L be the length
of the final run of multiplier 2 in descending order. Then

    L ≥ 2048,    2m ≤ ⌊L/64⌋ L    imply    w > 3L+1.

In particular for a pure doubling word at **every** fixed K, the
condition s≥max(2048,512K) suffices for w>3s+1. The coefficient is
independent of K. These are `cover_triple` and `pure_triple` in
[OrbitNeighbors.lean](code/OrbitNeighbors.lean), stated as implications
to the original covering congruence when w is too small. The assumptions
on the orbit omit the sum and projection conditions.

## More information below a threshold close to four

Assume L≥35 and take any integer E such that

    64E ≤ L,       8L ≤ 2^E,       2m ≤ EL.

When w+64E≤4L+1 a miss requires **all** the following conditions.

* w ≡ 5 mod 16 and 7 divides w.
* The quotient ⌊v / ⌊w/2⌋⌋ is odd.
* For every 2^n≤2(L+2), one has 2^(n+1)+L+2<w.
* For every i≥3 with 2^i≤3L both w+2^i and |w−2^i| are prime,
  and |w−2^i|>L+2.

This is `screen_of_run` in [OrbitCompanions.lean](code/OrbitCompanions.lean).
The theorem `cover_screen` returns the required covering congruence if
any of the tests fails. In particular, if some power of two lies in
[3L/2,2(L+2)], the third test contradicts w+64E≤4L+1. At all such
lengths, including powers of two, necessarily w>4L+1−64E.
For a pure word take E=max(8K,⌊log₂ L⌋+4) once 64E≤L.
This gives 4L−O_K(log L) on the indicated scales. No uniform coefficient
four is claimed.

## Proof

A missed terminal run supplies primes 1+2^(v+j)w for 0≤j≤L, with
2L≤m and 2^m<b<2^(2m). In particular b>8L under the E conditions.
Use the earlier [backward test](orbit-backward-2026-12-27.md) and
the Euler sign tests from [OrbitSigns.lean](code/OrbitSigns.lean).
Write Plus for membership in the residue classes 1 and 7 modulo 8.

### A distance restriction

For any i≥3, if |w−2^i|≤L+2, every prime factor p of the difference
has Plus. Otherwise 2^((p−1)/2)≡−1 mod p, and a choice of j with
v+j+i≡(p−1)/2 mod (p−1) makes 1+2^(v+j)w divisible by p. Since
the difference is odd and nonzero, its factors imply Plus for the
difference itself, including when it equals 1. Negation preserves Plus,
so w has Plus.

Consequently, when w does not have Plus and P≤w<2P are the neighboring
powers of two, one has

    P+L+2 < w < 2P−L−2.

The earlier bound w≥2L+5 makes P≥8. Subtraction gives P>2(L+2)
and therefore w>3(L+2). Also P≥2^(n+1) for every n as in the third test.
The distance argument alone works with L≥35 and b>L+2.

### Excluding Plus

Suppose w+64E≤4L+1. Put w=2u+1, so L<u≤2L−32E. We now use the
wider range u<2L in the earlier residue argument. The earlier names
and narrower versions are preserved. Each odd prime divisor of u+1
is >L+2, and u+1 cannot be a power of two by the one-block test.
Thus u+1 is prime and the exponent window avoids multiples of u.

Write v=tu+r. We have 1≤t≤E and 0<r<u−L. Indeed w≤2^E implies
v≥m−E≥u, and v<2m≤EL. Choose a power x=2^k with

    r+16E ≤ tx < 2(r+16E).

Here k≥4 and k+1≤E. Since r+32E≤L, we have
v+k+1≤t(u+x)≤v+L+k+1. The positive-shift test forces t odd and
w outside Plus. Since u+1 is odd, this leaves w ≡ 5 mod 8. In fact
w ≡ 13 mod 16 is impossible, for then u+1 ≡ 7 mod 8 and
2^⌊(u+1)/2⌋ ≡ 1 mod (u+1). The period is at most L,
contradicting the backward test at the divisor u+1 of w+1.

For the factor-three theorem choose E=⌊L/64⌋. Now 64E≤L and
8L≤2^E by E≥32 and the elementary inequality 8192E²≤2^E.
If w≤3L+1 the smallness condition holds and the distance restriction
contradicts w≤3L+1.

### The two companion primes

For the given i, w+2^i≤7L+1<(L+2)² is prime by the backward test.
The integer q=|w−2^i| is odd, outside Plus and ≤7(L+2). Some prime
factor p of q must lie outside Plus, whence p>L+2 by the same sign
argument used above. So q/p<7. A cofactor 3 or 5 would also violate
the sign test. The cofactor must be 1. Finally, at i=3,4,5 the two
signs cover every nonzero residue modulo 7, while the companion
primes exceed 7. Hence 7 divides w.

## Verification and remaining gap

The new results and the widened input lemmas in OrbitSigns and OrbitWindow
compiled in Lean 4.36.0. All 28 modules imported jointly. The axiom reports
showed only propext, Classical.choice and Quot.sound. No Host check.
The node still allows terminal odd parts exponentially large in m,
and does not guarantee a long terminal doubling run. The new tests
do not resolve those cases.

## Follow-up

The [strict gain over three](orbit-margin-2026-12-27.md) completes the
remainder and dyadic shift argument in Lean, including the t=25 case.
