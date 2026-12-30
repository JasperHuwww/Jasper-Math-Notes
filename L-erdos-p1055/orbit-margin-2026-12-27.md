# A strict gain over three from a common exponent

Local Lean result for `p1055_orbit_product_cover` v1, following
[the neighboring powers test](orbit-neighbors-2026-12-27.md).
Write b−1=2^v w with w odd. Let L count the consecutive multipliers
equal to 2 at the end of the descending word, with L=s for a pure word.

## Necessary conditions for a miss

| Hypotheses in addition to the orbit bounds | Conclusion |
|---|---|
| L≥35, 2m≤TL, T≤E, 1024TE≤L, 32L≤2^E | w>3L+E |
| T≥4, 2m≤TL, L≥8192T² | w>(3+1/(1024T))L |
| Pure word, K≥1, m≤4Ks, s≥524288K² | w>(3+1/(8192K))s |

The original congruence follows if the corresponding bound on w fails.
See [OrbitMargin.lean](code/OrbitMargin.lean), especially `above_three`,
`margin`, `cover_margin` and `pure_margin`. For shorter lengths
the earlier uniform bound w>3L+1 has a lower threshold.

Take E=⌊L/(1024T)⌋ for row two. Then E≥8T≥32, so
32L<32768T(E+1)≤8192E²≤2^E. Row three takes T=8K.

## 1. Pinning the remainder

A miss supplies primes 1+2^(v+j)w for 0≤j≤L with 2L≤m and
2^m<b<2^(2m). Assume w≤3L+E under row one. Put w=2u+1.
By `near_four` and `remainder_wide`,

    w ≡ 5 mod 8,   v=tu+r,   t odd,   0<r<u−L,
    2x+L+2<w<4x−L−2

for a power x of two. In particular L≤x≤L+E, |δ|≤3E for
δ=2u−3x, t≤T, and 2r≤L+E. Also m−E≤v<2m.

For δ≤0 use q=w−2x. For δ≥0 use q=4x−w. These are primes by
`difference_prime`. They are odd, outside ±1 mod 8, at most 7(L+2),
and w≡2^i mod q for 2^i respectively 2x or 4x. Here i≤E.
By Euler's criterion the odd multiplier 3t+2 makes
(3t+2)⌊q/2⌋ forbidden in [v+i,v+L+i]. Subtracting tu from this
exponent gives, respectively,

    x+(t+1)δ,                x−(2t+1)δ−(3t+2).

Each chosen expression is at most x and at least r+i, since
1024tE≤L and 2r≤L+E. Avoidance forces r+L+i<x, so r≤E.
Now t=1 is impossible by v≥2L−E. This is `pin_remainder`
and the last step of `above_three`.

## 2. Selecting a shift for every odd t≥3

[OrbitChoice.lean](code/OrbitChoice.lean) proves `choices`. There
are a coefficient a and d=2^j with d≤32t, d|a−t|≤32t (ordinary
multiplication by the absolute difference), and

    Y=8/d,    F=3(a−t)/2 ± aY,    0<F<1.

Use + for a even and − for a odd. In the latter case Y≤1/2.
The construction is elementary. For t=3,5 take (a,d)=(5,16),(4,16).
Otherwise choose n=2^k with 3n/2≤t−1<3n, so 4 divides n.

* For 3n/2<t−1<5n/2 use a=t−1 and Y=1/n.
* For 5n/2≤t−1 and t+2<3n use a=t+2 and Y=1/n.
* At the upper edge the only remaining t is 3n−1, hence t≡3 mod 4.
  For any such t use a=(3t+1)/2 and Y=1/2, giving F=1/2.
* The lower equality has t=3N+1 for N=n/2=2^h. For h=1 the
  previous residue rule works. At t=13 and 25 use (a,Y)=(10,1/2)
  and (4,8) respectively. Both give F=1/2.
* If h≥4 is even take D=2^(h/2+1), Y=2/D and a=t+D+2.
  This gives F=1−6/D. For h≥5 odd take D=2^((h+1)/2), Y=1/D
  and a=t+1−D. This gives F=1/2+2/D. In both cases D≥8.

## 3. Returning to integer exponents

Since d≤32t≤x, y=xY is a power of two with y≥8. Write 2y=2^i.
Then i≤E since 16x≤32L≤2^E. Integrality gives
1/(2d)≤F≤1−1/(2d). The exact displacement is

    a(u±y)−tu = xF+(a−t)δ/2.

Multiplying by 2d gives a margin of at least x at either end of
[0,2dx]. The absolute error is at most 96tE. The bounds r≤E,
x≤L+E and 1024tE≤x leave enough room to conclude

    v+E ≤ a(u±y) ≤ v+L.

This is `effective_slot`. For the positive sign, the odd integer
p=w+2y is at most 21L, below b and at most (L+2)². The backward
test makes p prime. Since a is even, Fermat forces p to divide a
term of the chain. For the negative sign q=w−2y is positive, outside
±1 mod 8 and at most 7(L+2). The same difference test as in §1
applies with the odd coefficient a. Both cases contradict primality
of a chain term exceeding the proposed divisor. See `choice_contra`.

## Verification and scope

The two new modules compiled with Lean 4.36.0. All 30 Orbit modules
imported jointly, with only propext, Classical.choice and Quot.sound
reported for the checked results. No Host verification. The argument
applies to individual paths and does not rely on any distributional
assumption. The unrestricted node allows w far larger than L and
allows mixed words with very short terminal runs.
