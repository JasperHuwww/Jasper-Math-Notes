# Positive binary sums on a doubling run

Local work on `L-erdos-p1055`, node `p1055_orbit_product_cover`, v1.
This supplements the [signed method](orbit-signed-2026-12-27.md).
All exponents below are nonnegative integers. Repetition is allowed.

## Result

The [extension below](#stronger-bound-and-repeated-blocks) reaches
nine powers or seven equal odd-width blocks at L ≥ 4619. The initial
bounds in this section keep the smaller lifting moduli for comparison.

Let n be a sum of exactly k powers of two. There exist an odd prime
p ≤ B and an integer 0 ≤ j ≤ J with p dividing 1 + 2^j n.

| k | B | J | Evidence |
|---:|---:|---:|---|
| 4 | 1451 | 1449 | Lean `OrbitChain.Contact.Four.small_divisor` |
| 5 | 1873 | 935 | Lean `OrbitChain.Contact.Five.small_divisor` |
| 6 | 47521 | 2639 | Two exact finite computations outside Lean |
| 7 | 47521 | 4619 | Same |
| 8 | 47521 | 7279 | Same |
| 9 | 47521 | 9899 | Same |

These are sufficient bounds. There is no claim of optimality. The
conclusion is divisibility. A number equal to p can still be prime.

In the [chain reduction](orbit-chain-reduction-2026-12-27.md) a miss
gives a descending prime path U. At any i ≤ s, let L count the twos
immediately before i and b' = U_i. Then

    U_(i-j) = 1 + 2^j (b'−1)     for 0 ≤ j ≤ L.

If b' > B and L ≥ J, the table excludes the indicated representation
of b'−1. For a missed orbit, 2L ≤ 2s < m and b' > 2^m, so the size
condition follows at all the indicated lengths. A positive integer n
with n ≥ k and at most k binary ones is a sum of exactly k powers.
Whenever there are fewer terms, at least one term exceeds 1 and can
be split into two equal halves. Consequently at L ≥ 935 the binary
weight of b'−1 is at least 6. At L ≥ 9899 it is at least 10. The
latter conclusion uses the computation. There is no hypothesis on K,
the total number of non-doubling steps, or where the run occurs.

For the Lean statements use `Five.no_light` and `Five.cover_light` in
[OrbitFive.lean](code/OrbitFive.lean). The predicate `Five.Light`
is the disjunction of the one through five term representations.
The Lean proof excludes one through three terms modulo 15 and splits
a four term representation into five. The covering implication uses
the original gcd ratios a and the exact expression

    b'−1 = productAt a i (s−i) · b − offsetAt a i (s−i) − 1

on a miss. It concludes the original covering congruence if this
expression satisfies the sparse condition. The binary weight
interpretation is an elementary corollary on paper.

## The prime tests

For an odd prime p write r = ord_p(2) and H_p = ⟨2⟩ in the nonzero
residues. If r ≤ J+1, the existence of a j in the stated range with
1 + 2^j n = 0 mod p is equivalent to −n belonging to H_p. This follows
by taking the inverse power of two. For r = p−1, avoiding this test
requires n = 0 mod p. All these conditions are invariant under
multiplication of n by a power of two and depend only on the exponent
residues modulo r.

### Four terms

[OrbitFour.lean](code/OrbitFour.lean) removes a common least power,
leaving 1 + 2^a + 2^b + 2^c. Avoidance forces divisibility by each
product below. The three exponents can be permuted in the first row.
They stay labelled after that.

| Modulus of exponents | Product of full-order primes | Forced residues |
|---:|---|---|
| 12 | 3 · 5 · 13, also use the test at 7 | (3,6,9) |
| 60 | 11 · 61 | (15,30,45) |
| 348 | 59 · 349 | (87,174,261) |

The last two rows combine to (435,870,1305) modulo 1740. Reducing
modulo 580 and testing 101 · 1451 gives (2175,1450,725) modulo
2900. This forces (75,50,25) modulo 100. All eight lifts modulo
200 fail at 17 or 401. The largest table of lifts has 29³ entries.

### Five terms

[OrbitFiveTable.lean](code/OrbitFiveTable.lean) and
[OrbitFiveResidue.lean](code/OrbitFiveResidue.lean) give the finite
checks and their assembly. Avoidance forces R | n, where

    R = 356430847981938430188345
      = 3 · 5 · 13 · 11 · 61 · 19 · 181 · 29 · 211 · 421 · 67 · 661 · 53 · 131.

It also requires that no prime among 7, 17, 353, 1009, 1873 divides
n + 2^i for any i. Periods 3, 8, 88, 504, 936 suffice respectively.
Call this conjunction `Clear n`. For Q = R · 7 · 17 · 353 · 1009 · 1873
and N = 360360 the kernel checks 2^N = 1 mod Q. Thus `Clear n`
implies `Clear m` whenever 2^t n = m mod Q. To move a chosen exponent
e to zero, take t = N e − e and replace 2^(Ne) by 1 modulo Q.

With one term now 1 the mod 195 and mod 7 tests leave exactly four
possible sorted lists of the other residues mod 12.

    (0,4,7,10)    (2,2,6,9)    (3,5,5,9)    (3,6,8,8)

A second rotation using a repeated residue, followed by permutation,
gives the single labelled row (0,4,10,7). Each subsequent lift is
forced. In particular the last four rows are lifted directly from
the mod 60 row, so no search over 180180⁴ possibilities is needed.

| Exponent modulus | Product tested | Residues of the other four terms |
|---:|---|---|
| 60 | 11 · 61 | (0,16,46,31) |
| 180 | 19 · 181 | (0,136,46,91) |
| 420 | 29 · 211 · 421 | (0,316,106,211) |
| 660 | 67 · 661 | (0,496,166,331) |
| 780 | 53 · 131 | (0,196,586,391) |

The simultaneous residues are (0,135136,45046,90091) modulo 180180,
hence (0,27028,9010,18019) modulo 36036. At modulus 72072 all 16
lifts fail one of the tests at 17, 353, 1009, 1873. The declaration
`end16` uses explicit witnesses to the forbidden shifts. All finite
tables use kernel reduction. The formal theorem `Five.small_divisor`
uses this contradiction after applying `to_clear` to the assumption
that all witnesses in the claimed bounds are absent.

## A multiplicative extension checked in Lean

[OrbitScaled.lean](code/OrbitScaled.lean) keeps the five-term bounds
B = 1873, J = 935 while allowing a wider set of residues. Use R, Q,
N and the five tail primes from the five-term proof above.

Call c admissible if gcd(c,R)=1 and at each tail prime p there exists
a t_p with c = 2^(t_p) mod p. The exponents need not be the same.
Such scalars are closed under products and nonnegative integer powers.
Now suppose

    n = c (2^a + 2^b + 2^d + 2^e + 2^f) mod Q

for an admissible c. Write w for the sum in parentheses. If the
claimed small divisor is absent, then `Clear n` follows as before.
Thus R | c w, hence R | w. A tail divisor p of w + 2^i would divide
n + 2^(i+t_p), a contradiction. This proves `Clear w`, already
excluded. The declaration `scaled_divisor` gives the witness and
`cover_scaled` applies the criterion at any vertex of a missed orbit.
The condition is the predicate `Five.ResidueLight`. On paper, fewer
than five positive terms work too. Replace any term 2^a by two copies
of 2^(a+N−1) modulo Q until there are five.

For odd h, `odd_coprime` proves gcd(2^h−1,R)=1. Indeed R divides
2^N−1 and gcd(h,N) divides 45045. The identity for the gcd of two
Mersenne numbers reduces the check to gcd(R,2^45045−1)=1.
For h = 175+72072k the shifts t_p can be chosen as follows.

| p | 7 | 17 | 353 | 1009 | 1873 |
|---|---:|---:|---:|---:|---:|
| t_p | 0 | 3 | 43 | 72 | 78 |

The kernel checks the exponents and the periods in `scalar_175`.
Thus for all k,d ≥ 0, the factor (2^(175+72072k)−1)^d is admissible.
The theorem `exclude_blocks` covers the associated congruence.
Taking d=1 gives shifted blocks of unbounded length. Products can
also combine different k by `Scalar.mul`.

As a count outside Lean, there are 334 admissible odd width classes
modulo 72072 by this test. For each of the five periods r above,
form the residues i mod r such that 2^i−1 belongs to the subgroup
generated by 2 modulo the corresponding p. Intersect the periodic
conditions on odd classes mod 72072. The successive counts are
12012, 6006, 1092, 650, 334. The explicit progression above needs
none of this enumeration. The seven-block argument below drops the
tail restrictions at the expense of a longer run and a finite
calculation outside Lean.

### Dropping the scalar constraint at 7

The independent audit proposed adding the full-order prime 37.
[OrbitScaled37.lean](code/OrbitScaled37.lean) proves this variant.
Use R' = 37R and Q' = 37Q. Require gcd(c,R')=1 and the local
power condition only for 17, 353, 1009 and 1873. The hypothesis on
n is now n = c w mod Q' with w a sum of five powers.

Avoidance forces R' | w. In particular 137085 = 3·5·13·19·37 divides
w. For **every** five-term w with this last property, 7 cannot divide
w+2^i for any i. To prove this, multiply by 2^(35e) to move a term
2^e to 1 modulo 7·137085, since 36 is a period. Sort the remaining
exponents modulo 12. The kernel checks the mod 195 condition first.
It then lifts the four positions independently to modulus 36, uses
the mod 703 condition and checks all three powers of two modulo 7.
The declarations `lift37`, `normalized_seven` and `seven_of_dvd`
prove exactly the implication needed here. The other four tail
tests descend by the scalar argument. This recovers `Clear w`.
The original covering implication is `cover_light37`.

For odd width h, the proof of coprimality still works with R'.
In particular h = 113+72072k gives the exponents 0, 4, 133, 808 at
the four remaining primes, respectively. Lean checks this in
`scalar_113` and gives the divisibility witness for any nonnegative
power of this factor in `exclude_113`. The width 113 does not pass
the earlier scalar test at 7. Repeating the separate odd-width
count with four primes gives 18018, 3276, 1820 and finally 992
classes modulo 72072. As above, these counts are outside Lean.
The changed modulus and coprimality hypothesis matter for arbitrary
scalars. Both versions remain useful.

## Computation for six through nine terms

Use all odd primes p ≤ 47521 for which r divides 32432400 and
r ≤ J+1 in the appropriate row. Generate them by trial division and
direct iteration of powers of two. The successive exponent moduli
are in the first column below. At a stage m, apply the tests with
r | m that were not yet applicable at the previous stage. Each
number in the table counts surviving multisets of k residues up to
a common translation. A dash follows an empty layer.

| m | k=6 | k=7 | k=8 | k=9 |
|---:|---:|---:|---:|---:|
| 12 | 4 | 7 | 19 | 38 |
| 60 | 8 | 42 | 270 | 1506 |
| 180 | 4 | 9 | 34 | 115 |
| 1260 | 3 | 6 | 27 | 68 |
| 13860 | 3 | 6 | 23 | 52 |
| 180180 | 3 | 6 | 38 | 90 |
| 360360 | 1 | 7 | 67 | 441 |
| 720720 | 0 | 2 | 16 | 174 |
| 2162160 | — | 2 | 9 | 84 |
| 6486480 | — | 1 | 2 | 33 |
| 32432400 | — | 0 | 0 | 0 |

**Completeness.** At modulus m any common translation multiplies the
sum by a power of two modulo every prime already tested. For the
lexicographically least sorted translate some term is zero. It suffices
to try translating each term to zero. At the next modulus tm, first
lift the permutation and translation which put the reduction at m
in canonical form. One designated term is now a multiple of m.
Subtract it from every exponent modulo tm. This preserves the
reduction, fixes that term at zero and leaves all tests at tm invariant.
The other k−1 positions can be lifted independently by adding
0,m,…,(t−1)m. This covers all orbits, including repeated exponents.
Every tuple of nonnegative exponents avoiding all primes would
therefore leave a representative at the last stage.

**Reproduction.** [The Python search](code/orbit_positive_check.py)
uses arbitrary precision integers and canonical representatives.
It indexes two halves of the lift by their sums modulo the product
of all new full-order primes, retaining every collision. The
[separate C++ check](code/orbit_positive_verify.cpp) fixes one
distinguished term at zero throughout, sorting only the remaining
coordinates. It never uses the translation quotient to prune any
stage. It tests forbidden residues via the inverse −(2^j)^(−1) and
uses a CRT index with at most three full-order primes, then applies
all new tests directly. The index product is at most 47521³ and
the partial sums fit in signed 64 bits. Both programs terminate
with an error if survivors remain at the final modulus. Python 3
and C++17 gave identical rotation counts in all 41 non-skipped
cells. At the last nonempty stages the distinguished counts were
6, 7, 16, 281 respectively. Neither calculation is a Lean certificate.

## Stronger bound and repeated blocks

The independent audit suggested two more lifting steps in each of two
searches. Both were reproduced locally with the same bound B=47521 and
the smaller common order limit 4620. These are **computational results
outside Lean**.

For 1 ≤ k ≤ 9 let A = ∑ 2^a over k nonnegative exponents. A witness
p ≤ 47521, 0 ≤ j ≤ 4619, p odd prime, p | 1 + 2^j n exists in each
of the following two cases.

1. n = A, for any such k.
2. n = (2^h−1) A, h an arbitrary positive odd integer, k ≤ 7.

In the second case the shifted copies of the same block of h ones may
overlap and can have carries. Even one copy has unbounded binary
weight. More generally if h = 2^d u with u odd, the same result holds
when 2^d k ≤ 7, by expanding a long block as 2^d copies of length u.
For example three equal blocks of width 2 mod 4 are covered.
For unrestricted widths no finite set of such primes can work, even
with one term. Take h divisible by all their orders to make n zero
at every tested prime.

It suffices to check exactly nine and exactly seven terms respectively.
If k is smaller, scale A by 16 and split terms until the desired count
is reached. A witness in the search for 16n uses a prime with order
r ≤ 4620. Reducing j+4 modulo r gives the witness for n. In particular
this argument works even when the unscaled A is small.

Use the same prime bound and order limit at each stage. The first
eleven moduli are shared. After that lift by 17 then 29 for powers,
and by 19 then 17 for blocks. For the latter search track h modulo m
as another coordinate, restricting to odd classes at m=12. All later
moduli are even. At a full-order prime the scalar 2^h−1 is nonzero
since p−1 is even and h odd. Hence the same full-order index on
the unscaled sum is valid. For every other prime, apply the test
to the scaled sum. A translation of the shifts leaves h unchanged.
All h lifts are tried, including those for which the scalar vanishes
at a prime of non-full order.

| Power modulus | Power orbits | Block modulus | (Shift orbit, width) pairs |
|---:|---:|---:|---:|
| 12 | 38 | 12 | 62 |
| 60 | 1506 | 60 | 1056 |
| 180 | 115 | 180 | 522 |
| 1260 | 68 | 1260 | 960 |
| 13860 | 52 | 13860 | 420 |
| 180180 | 90 | 180180 | 1452 |
| 360360 | 441 | 360360 | 2632 |
| 720720 | 837 | 720720 | 2150 |
| 2162160 | 361 | 2162160 | 305 |
| 6486480 | 217 | 6486480 | 219 |
| 32432400 | 18 | 32432400 | 23 |
| 551350800 | 2 | 616215600 | 2 |
| 15989173200 | 0 | 10475665200 | 0 |

The extra factors matter. With 19 then 17 for powers, two candidate
orbits survive. With 17 then 29 for blocks, ten pairs survive. These
are survivors of the particular finite tests only.

[The extended Python search](code/orbit_positive_extensions.py)
uses the same functions for orders, rotations and full-order indexing
as the original search. The [C++ checker](code/orbit_positive_verify.cpp)
covers both tables. It uses signed 64-bit exponent coordinates and
never forms the product of all full-order primes. That product can
exceed 64 bits. The C++ states keep the distinguished term fixed
as before. Their last three counts are 145,18,0 for powers and
149,14,0 for blocks. The rotation counts agree with the Python
calculation at all 26 extra stages, in addition to the earlier 41.

Thus on a miss every run of at least 4619 steps ends at a vertex
b' where b'−1 has at least ten binary ones and is outside the block
family above. These two criteria are pointwise and hold for all K.

## Limitation

Every finite set of these prime tests accepts the zero residue at
each tested prime. For example, take a large multiple of their product.
This observation alone does not produce a prime chain. The argument
uses the special representation of the integer to exclude that
possibility for a bounded number of powers or translated blocks. It gives no upper bound
on the binary weight of a general endpoint. It also leaves paths with
no sufficiently long run untreated. No Host verification or remote write.
