# Recurring intervals of growth and a rational residue test

Local work on `p1055_orbit_product_cover` v1. The files
[OrbitFold.lean](code/OrbitFold.lean) and
[OrbitFoldRatio.lean](code/OrbitFoldRatio.lean) use namespace
`OrbitChain.Contact.Fold`. No Host verification. The original node is open.

## 1. Arbitrarily long intervals on the logarithmic scale

Suppose 1+2^j n is prime for 0≤j≤r. There is no lower bound on n here.
For every fixed C,H and every N there is a starting point T≥N such that

    T ≤ r < 2^H T,   ThreePowers n     ⇒     2^(Cr) ≤ n.          (1)

Here `ThreePowers n` allows positive integers represented by up to three
signed powers of two, including repeated exponents. This is
`long_intervals`, with `bands` giving a particular family of intervals.
The earlier [signed test](orbit-signed-2026-12-27.md) has a finite
coefficient range but works at all sufficiently large lengths in its
range. Both tests remain useful.

For the proof first use the stronger hypotheses

    2^(L+1) < n < 2^(2m),   m ≤ 4KL,   1+2^j n prime for 0≤j≤L.

Put t=⌊log₂(L+1)⌋, B=13611498349616877384675, J(t)=B·2^t and
R=⌊(16K+4)/B⌋. By [dyadic rigidity](orbit-dyadic-2026-12-27.md),
once L≥2129 the odd part w of such a signed n is in a finite list
S(K,t). For 1≤r'≤R and 0≤q≤R the three entries are

    2^(J(t)r')+1 − 2^(J(t)q+1),
    2^(J(t)q+1) − (2^(J(t)r')+1),
    2^(J(t)q−1) (2^(J(t)r')+1) − 1.

Use natural subtraction. The third entry for q=0 is even. To normalize
the signed representation, remove 2^min(u,z) from the absolute
difference of 2^u(2^d+1) and 2^z. The case u=z would give a single power
of two, impossible since 15 divides n. This justifies applying
`Dyadic.list_odd` to an odd representative.

Let N be at least 2129 and at least 4+max S(K,h), with max ∅=0. If

    1 ≤ h ≤ t,      t ≡ h mod N!,      N ≤ L,                    (2)

there is a contradiction. For a prime p≤N with p≡3 mod 4 write
p−1=2d, d odd. Since φ(d) divides N!, the powers 2^(t−1) and
2^(h−1) agree modulo d. Hence 2^(2^t) and 2^(2^h) agree modulo p.
The same is true after raising to B and then to any positive integer
power. Cancel a factor 2 for the exponent J(t)q−1 when q≥1. The order
of the terms of each difference is preserved as the step changes
from J(t) to J(h), since both steps are at least two.

Thus there is an odd y in S(K,h) agreeing with w at every one of
these primes. One of y+2 and y+4 is 3 modulo 4 and therefore has a
prime divisor p≡3 mod 4 with p≤N. Then p divides w+2^i for i=1 or 2.
Write n=2^v w and take 0≤j<p−1 with j+v+i divisible by p−1.
This would make 1+2^j n divisible by p and strictly greater than p.
See `at_level`.

For a common stride use N=max over 0≤h≤H of max(2129,4+max S(K,h))
and F(K,H)=N!. For every a≥1 the exclusion holds whenever

    a F(K,H) < ⌊log₂(L+1)⌋ ≤ a F(K,H)+H.                         (3)

Indeed take h=t−aF(K,H), and (3) also gives L≥N. For (1) use

    T = 2^(a F(C+1,H)+2),      L = ⌊r/2⌋−1.

Under a violation of (1), replace n by 2^(L+2)n. This keeps the signed
representation and the next L+1 prime values. With m=L+2+Cr and K=C+1
the two size bounds hold. Also ⌊log₂(L+1)⌋=⌊log₂ r⌋−1, so (3) applies.
The factorial is only a sufficient stride and can be enormous.

## 2. Positive rational residues, including common factors

Write `Match N a b` for agreement modulo every p^e≤N with e≥1 and
p prime, p≡3 mod 4. Suppose n=2^v w, n>2^(L+1), the L+1 ladder
terms are prime and N≤L. For any positive a,b,

    Match N (bw) a     ⇒     N < a+4b.                            (4)

For a proof write b=2^z b₀ with b₀ odd and put w₀=2^z w.
For odd b₀ write a=2^k u with u odd. One of u+2b₀ and u+4b₀
is 3 modulo 4. Its factor p≡3 mod 4 divides a+2^i b₀ with
i=k+1 or k+2. Assuming a+4b₀≤N gives p≤N. If p does not divide b₀,
obtain p | w₀+2^i. The same choice of a shift as above, now solving
j+v+i≡z mod p−1, contradicts primality.

If p divides b₀, it also divides a. Divide both by p and replace N by
⌊N/p⌋. At each other prime cancel p as a unit. At p itself use the
congruence one exponent higher before division. The size inequality
persists and N decreases strictly. This proves `descent` and `rational`.
For a first-power-only version of the cancellation step take N=9.
The numbers 3 and 24 agree at 3 and 7 but 1 and 8 disagree at 3.
They already differ before division modulo 9. This example concerns
the cancellation lemma alone.

## 3. Large radix strings and repeated blocks

Let F,G be strings of d digits, U,Z strings of j digits, all digits
in [0,y), evaluated as polynomials with the first digit least significant.
If x≥y>0 and `Match N x y`, then under the hypotheses of (4),

    U(x)>Z(x),   (U(x)−Z(x))w+G(x)=F(x)
       ⇒ N < y^d + 4y^j.                                         (5)

The highest differing digit preserves both strict comparisons at y.
Apply (4) to a=F(y)−G(y), b=U(y)−Z(y), using polynomial evaluation
modulo all tested powers. See `spread`. For t≥h with t≡h mod N!,
one may use (x,y)=(2^t,2^h) by Euler's theorem, or
(2^(2^t),2^(2^h)) for h≥1 by the argument of §1 with φ(p^e)/2
in place of d. These are `grids` and `dyadic_grids`.

A separate useful instance is `repeated_ratio`. If b w=a(x−1),
a,b>0, x≥1, y>1 and `Match N x y`, then N<a(y−1)+4b. For copies
of a width-d block of value a use b=2^d−1 and x=2^(d·copies).
The statement puts no limit on the binary weight of w.

## 4. Checks and scope

[orbit_fold_check.py](code/orbit_fold_check.py) independently checked all
1,200 positive pairs a+4b≤100. At the selected witness power there
were 1,364 roots, with 49 pairs requiring an extra power for that
witness and 371 pairs having even reduced denominator. The checks
also covered 174 pairs of ordinary and dyadic period identities and
156 positive odd forms in a toy grid with B=1.

For a missed orbit the [chain reduction](orbit-chain-reduction-2026-12-27.md)
supplies a ladder at any vertex i≤s. Its length L is the number of
consecutive doubling ratios immediately before i. Use

    n = productAt w i (s−i) b − offsetAt w i (s−i) − 1

with w now denoting the ratio word. The theorem `cover` returns the
original hit if (3), m≤4KL and the signed hypothesis hold. None of the
arguments shows that a general miss must contain such a vertex. The
intervals in (1) can have very large gaps. Control on those intervals
alone does not give eventual growth at every length.
