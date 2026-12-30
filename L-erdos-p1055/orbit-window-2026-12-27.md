# Two-sided shifts raise the lower bound for the odd part

Local pointwise result for `p1055_orbit_product_cover` v1. This follows
[the backward test](orbit-backward-2026-12-27.md). It uses Euler's
criterion at divisors chosen from the individual terminal.

## What is excluded

Let L be the length of the last doubling run. A missed orbit gives

    P_j = 1+2^(v+j) w prime for 0≤j≤L,   b−1=2^v w,   w odd,
    2L ≤ m,   2^m < b < 2^(2m).

For every integer T in either row, a miss forces the stated strict bound.

| Hypotheses | Necessary bound |
|---|---|
| T≥2, 2m≤TL, L≥65536 T² | w > (2+1/(32T))L |
| T≥16, 2m≤T²L, L≥512 T³ | w > (2+1/(256T))L |

The corresponding Lean implications `cover_window` and `cover_quadratic`
prove the original congruence when the bound fails. They use the actual
terminal run of the gcd ratios, and allow arbitrary earlier multipliers.

For a pure doubling word, L=s and m≤4Ks. The first row with T=8K gives
w > (2+1/(256K))s for s≥4194304 K². For the second row take
T=max(16,⌈√(8K)⌉). This applies to every fixed K after a finite threshold,
and the gain over 2 is of order 1/√K. Either bound may be used when its
length hypothesis holds. Both leave the general case of larger w open.

## A short interval for the exponent

Use an integer slack E with 128E≤L and 8L≤2^E. In the first row take
E=⌊L/(64T)⌋, in the second E=⌊L/(512T)⌋. The thresholds ensure the
two conditions as well as E≥T in the first case and E≥T² in the second.

Suppose w≤2(L+E)+1 and put w=2u+1. The earlier bound gives L<u≤L+E.
Since w≤2^E, v≥m−E≥L+2E. Also v<2m. The integer u+1 is prime.
Indeed, each odd prime factor of u+1 divides w+1 and must exceed L+2
by the backward test. Since u+1<2(L+2), the only alternative to
primality is a power of two. This would give w=2^k−1 with 2^k≤3L+2,
contradicting 315(L+1)<2k from the previous note.

Write v=tu+r with 0≤r<u. No multiple of u lies in [v,v+L], since
w≡−1 mod (u+1) and Fermat would make P_j divisible by u+1. Thus
0<r<u−L≤E and 2≤t≤E. More precisely t≤T or t≤T² respectively.

## Two signs

For i=k+1≥3, put x=2^k. Consider the two candidate divisors

    q₊=w+2x=2(u+x)+1,     q₋=w−2x=2(u−x)+1.

Both have w's residue modulo 8. Write Plus when this is 1 or 7.
All tests below have 8L<b. At q₊ we take x≤2L. It is prime because
it is odd, at most (L+2)², and has no prime divisor ≤L+2 by the
backward test. If a is even or Plus holds, then

    v+i ≤ a(u+x) ≤ v+L+i

is impossible. Indeed this gives 2^(v+j+i)≡1 mod q₊ for some j in
the run by Euler's criterion, and w≡−2^i forces q₊ | P_j.

For q₋ take x≤L and assume Plus fails. It is >2 and ≤3(L+2).
If it were composite every prime factor p would be ≤L+2, since
the complementary factor is odd and at least 3. Each such p must
be 1 or 7 mod 8. Otherwise Euler gives 2^((p−1)/2)≡−1 mod p, and
v+j+i can be made congruent to (p−1)/2 mod (p−1). As w≡2^i mod p
this forces p | P_j. But a product of residues ±1 mod 8 is ±1,
a contradiction. Thus q₋ is prime. For odd a the interval

    v+i ≤ a(u−x) ≤ v+L+i

is now impossible by Euler's criterion with the negative sign.

## The only remaining jump

If t is even or Plus holds, take a=t and choose a power x=2^k with
16E≤tx<32E. The positive test applies, since k≥4 and i≤E.
Otherwise t≥3 is odd. Take a=t−1 and choose k so that

    L+4E ≤ (t−1)2^k < 2(L+4E).

Again k≥4 and i≤E. If the middle value is <2L the positive test
applies. Thus with x=2^(k−1) we must have

    L ≤ (t−1)x < L+4E.                                        (1)

For 64tE≤L use the negative test with a=t+2. Take its shift to be x
if t≥5 and x/2 if t=3. In both cases the product of a with that shift
is in [L+2E,2L−2E], which puts the exponent inside the forbidden
interval. This proves the first row and handles t≤128 in the second.

## A second positive shift for large t

For the second row, assume t>128. Choose D a power of two with
8D²≤t−1<32D². Then 4≤D≤T. Instead of the adjacent shift in (1),
take the shift Dx and the even coefficient a=t+1−D. The identity

    a(u+Dx)−v = u−r + D((t−1)x−u) − (D−2)Dx

contains a negative term proportional to D²x. From (1) and
512DE≤L, one gets Dx≤L and

    8DE ≤ (D−2)Dx ≤ L/4.

The two inequalities put a(u+Dx) in the positive test interval
with i=1+log₂(Dx)≤E. This excludes the jump uniformly for t≤T².
Finally w>2(L+E)+1 and integrality absorb the floor in E in both rows.

## Local verification

* [OrbitSigns.lean](code/OrbitSigns.lean) proves both prime tests, the
  sign rules and the remainder restriction using Mathlib's quadratic
  reciprocity module.
* [OrbitWindow.lean](code/OrbitWindow.lean) proves the necessary jump,
  the negative shift at bounded t, the first row and `pure_bound`.
* [OrbitQuadratic.lean](code/OrbitQuadratic.lean) proves the large-t
  shift, the second row and `pure_quadratic` directly for the orbit.

All 26 local modules imported together in Lean 4.36.0. Axiom checks on
the new results use only propext, Classical.choice and Quot.sound.
No Host check or remote write.
