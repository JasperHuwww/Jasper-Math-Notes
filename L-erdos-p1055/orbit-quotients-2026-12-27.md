# Comparing several small quotients on one doubling run

Local Lean result for P1055 v1, following
[the common exponent argument](orbit-margin-2026-12-27.md).
See [OrbitQuotients.lean](code/OrbitQuotients.lean) in namespace
`OrbitChain.Window`.

## Bound

Suppose an orbit misses. At any vertex i in the descending word, let
L be the number of consecutive twos immediately before i. Write
B = U_i and B−1 = 2^v w with w odd. If L ≥ 4096 and m ≤ 8L then

    17w + 58E > 58L,       E = ⌊log₂ L⌋ + 7.

In particular w > (58/17)(L−E). This holds for the whole word if
all ratios are 2, m ≤ 4Ks, K ≤ 2 and s ≥ 4096, with L=s and B=b.
In the mixed case the segment ending at i can start anywhere. On
a miss the remaining multipliers determine B exactly by B + C = P b
with P,C as in [the section identity](orbit-period-2026-12-27.md).
The covering implications `cover_58` and `pure_58` return the required
congruence if the bound fails. They use no projection hypothesis.

## Proof

Use `slack_ok` to get E ≥ 16, 128E ≤ L and 64L ≤ 2^E. A miss
supplies 2L ≤ m, 2^m < B < 2^(2m) and primes 1+2^(v+j)w for
0 ≤ j ≤ L. Suppose 17w + 58E ≤ 58L. Then w + 64E ≤ 4L+1.
By `near_four`, `odd_part_lower` and `remainder_wide`,

    w = 2u+1 ≥ 2L+5,   w = 5 mod 8,
    t = ⌊v/u⌋ odd,     tu < v,          v+L < (t+1)u,
    2^i + L+2 < w,     w + L+2 < 2^(i+1)

where i now denotes an exponent. The size bounds give 2L ≤ v+E and
v < 16L. We have 6 ≤ i ≤ E−4. Write 2^i = 8y. Subtracting the last
two inequalities gives 2^i > 2(L+2), hence w > 3(L+2).
It follows that t is one of 1,3,5,7,9.

For h among i−2, i−1, i, i+1, the numbers p=w+2^h and q=|w−2^h|
are prime by the [companion tests](orbit-neighbors-2026-12-27.md).
Indeed 2^h ≤ 8L, p ≤ (L+2)², q ≤ 7(L+2), both are below B and
q is 3 or 5 mod 8. Therefore the following positions are forbidden
in the closed interval [v+h,v+h+L].

* An even multiple of ⌊p/2⌋. At that position Fermat gives a divisor p.
* An odd multiple of ⌊q/2⌋. At that position Euler's criterion gives
  a divisor q since 2 is a quadratic nonresidue modulo q.

These are `power_tests`. The finite linear comparison
`small_quotients` uses just the following seven families.

| Symbol | Half rounded down | h | Multiplier |
|---|---|---|---|
| a | u−4y | i | odd |
| b | 8y−u−1 | i+1 | odd |
| c | u−2y | i−1 | odd |
| d | u−y | i−2 | odd |
| e | u+4y | i | even |
| f | u+2y | i−1 | even |
| g | u+y | i−2 | even |

For each row below, each indicated multiple must be strictly below
the left endpoint or strictly above the right endpoint of its own
interval. The integer inequalities imply 29L < 17u + 29E in every
case. Lean's `omega` checks the disjunctions with their endpoint
shifts, using the same u,y,v,i,L,E throughout.

| t | Multiples tested |
|---:|---|
| 1 | 5a, 5b |
| 3 | 2e, 13b, 11a, 9b |
| 5 | 4f, 7d |
| 7 | 9d, 27a |
| 9 | 8g, 27a, 6e, 31b, 29a, 15c |

Since w = 2u+1 this contradicts the smallness assumption.
The coefficient comes from the t=3 comparison. Ignoring additive
shifts, take 11(u−4y) = 9(8y−u) = v and v+L = 4u. This gives
(u,4y,v) = (29,20,99)L/17. An earlier tentative 24/7 estimate
missed this boundary. The limiting calculation motivates the
constant only. It does not assert sharpness or produce a prime path.

The result gives a linear lower bound only, while w could be
exponential in m. For other values of m/L the earlier bounds remain
available under their own hypotheses. No Host verification.
