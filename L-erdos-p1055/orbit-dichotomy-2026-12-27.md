# Long doubling runs or a larger product

Local research on `p1055_orbit_product_cover` v1. This is a paper proof
with exhaustive finite computations outside Lean. The modulo-15 transition
and the primitive-root implication used below have local Lean proofs in
[OrbitPhases](code/OrbitPhases.lean) and [OrbitSweep](code/OrbitSweep.lean).
The original asymptotic goal is open.

The [positive-prefix argument](orbit-excursion-2026-12-27.md) improves
the coefficient for long paths without 28 consecutive twos and also
gives a density gap independent of K. It continues to use the second
branch of the dichotomy here.

## Dichotomy

Read s edges from larger to smaller primes, u_i+1=a_i u_{i+1}, and
assume each a_i is a power of two in [2,256]. Let B=∑log₂a_i. The
following alternatives hold when all vertices exceed 61.

* If the word contains no 28 consecutive doublings, then 7B≥15s−520.
* If it contains such a run, **every** maximal run of length at least
  28 has at most 279 edges before it and 255 after it. In particular
  one run contains at least s−534 edges. For s>534 there cannot be
  two such maximal runs. If s≥32817 and the vertices exceed 32770,
  the bounds improve to 23 before and 23 after, hence length ≥s−46.

For a missed orbit, 2^s ∏a_i < M=2^m, so m>s+B. In particular,

    7m ≤ 22s−520   implies a run of length ≥28 and ≥s−534.

For s≥32817 this gives ≥s−46 since m>2s already ensures the larger
vertex bound. The result also applies to a contiguous section with
the specified alphabet, using the local B and length in the dichotomy.

## 1. Cost in the absence of 28 consecutive doublings

By [the one-way transition](orbit-frequency-2026-12-27.md), apart from
the final edge the exponents 1,3,5,7 are the only possibilities.
There is an initial segment in {3,7}, then at most two edges, then a
segment in {1,5}. Explicitly take the first exponent 1 or 5 before
the final edge, set aside that edge and its immediate successor if
nonfinal, and apply `two_phase` to the rest. If no such exponent
occurs the initial segment accounts for every nonfinal edge.

Read the {1,5} segment **upwards**, with vertex map x ↦ a x−1.
Ignore an initial string of at most 27 twos, then partition into h
blocks, each a 32 followed by l in [0,27] twos. The vertices are
units modulo

    R = 7·11·13·17·19·29 = 9376367.

[power_cost.cpp](code/power_cost.cpp) constructs an integer potential
0≤F≤70 on these units. Every block from x to y satisfies

    2l + F(x) ≤ 5 + F(y).

Start all entries at zero, increasing F(y) whenever the inequality
fails. For each x, try a 32, then all lengths up to 27, stopping at
the first nonunit. The 27th sweep changed no values. The maximum
was 70. All 8,216,611 edges were checked again by starting from y,
undoing the twos, then undoing the 32. In both directions each
intermediate label is required to be a unit. The reverse enumeration
uses division by two modulo the odd modulus.

Audit correction. When y=R−1 the old reverse loop could map R to R
instead of zero and index past the end of the array. The corrected
halving function reduces the result modulo R and the array reads in
that loop use bounds checks. A fresh run with undefined behavior
sanitization reproduced the 27 rounds, maximum 70 and 8,216,611
edges in both directions. The original forward loop did not use
this halving function.

If the segment has length n, telescoping gives 2(n−h)≤5h+70+54,
or 2n≤7h+124. The cost in bits is n+4h, so

    7(n+4h) ≥ 15n−496.

Each initial exponent contributes at least 3. Each of the at most
three set-aside exponents contributes at least 1, losing at most
8 per edge after multiplying by 7. This proves 7B≥15s−520.
The calculation covers empty segments, including h=0.

## 2. A two-sided bound starting at 28 doublings

Fix a maximal run of at least L doublings. Retain the L doublings next
to the side being examined. At its left endpoint any first outside edge
must be 8, 32 or 128, and every edge further left has odd exponent.
The endpoint has residue 1 mod 15 by the run, for example by the
primitive-root tests at 3 and 5. Moving left uses x=2^k y−1 mod 15,
requiring x in {1,7,13}. On the right, omit the final edge of the
path if outside the run. All remaining extensions use only 2 and 32
by `two_phase`, starting with 32 when nonempty. If the run contains
the last edge, there is nothing to bound on the right.

[power_phases.cpp](code/power_phases.cpp) exhausts those extensions
using the offset masks for primes 7 through 61 described in
[the binary computation](orbit-frequency-2026-12-27.md). For right
extensions the new offset is C+D. For left extensions the quantity
tracked at a fixed lower endpoint is −C/D, which decreases by the
reciprocal of the new product. All denominators are invertible. A full
mask forbids extension. Any path surviving the original constraints
must survive the search for each side separately. The cap returns a
nonzero exit code if reached. None of the following runs reached it.

| L | Left nodes | Left bound | Right nodes | Right bound excluding the last edge |
|---:|---:|---:|---:|---:|
| 28 | 151084290 | 279 | 8225706 | 254 |
| 52 | 2296008 | 213 | 162272 | 195 |
| 60 | 244934 | 180 | 20604 | 142 |

Adding back one final edge gives 534 at L=28. If there were two
disjoint such maximal runs, the portion up to the end of the earlier
one has length ≤279 by the later one, and the rest has length ≤255
by the earlier one. This proves uniqueness when s>534.

## 3. A stronger bound for a long run

For each odd prime p≤L+2 with 2 primitive modulo p, every vertex on a
run of L doublings must be 1 mod p, provided those vertices exceed p.
Indeed if the lower endpoint is b, the labels 1+2^j(b−1) for
0≤j≤L otherwise hit zero. Let Q be the product of those primes.

[power_sweep.py](code/power_sweep.py) starts at the end of the run
with rational label 1. Moving left sends a numerator A to 2^k A−1,
with denominator always 1. Moving right sends (A,D) to (A+D,2^k D).
Reject a numerator sharing a factor with Q. In addition track sets of
possible nonzero labels for every prime from 7 to 61. This second
calculation propagates the actual labels, independently of the C++
offset representation. It uses only 60 steps of the initial run and
hence gives a necessary test at every listed length. The two tests
are applied separately, so a rejection by either suffices. For each
prime the order check tests the exponent (p−1)/q for every prime
divisor q of p−1, using a smallest-prime-factor sieve.

| L | Odd primes in Q | Left nodes | Left bound | Right nodes | Right bound excluding the last edge | Total outside bound |
|---:|---:|---:|---:|---:|---:|---:|
| 195 | 22 | 3565 | 57 | 584 | 46 | 104 |
| 1024 | 68 | 878 | 35 | 164 | 22 | 58 |
| 4096 | 220 | 379 | 27 | 162 | 22 | 50 |
| 8192 | 395 | 274 | 26 | 154 | 22 | 49 |
| 32768 | 1312 | 222 | 23 | 138 | 22 | 46 |

At s≥32817, begin with length ≥s−534 and apply the five rows in
sequence to the same run. In particular s−49≥32768 at the last
step. The table entries bound each side separately and do not claim
attainability. The right entries use the same last-edge convention
as in §2.

## 4. Recovering the two ends from residues

Assume s≥32817, all terms exceed 32770 and the run occurs. The
preceding computation gives a unique maximal run of length ≥s−46.
Let Q be the product at L=32768, with 1312 factors and bit length
17490. Let i and r count the letters before and after the run, and
let g=s−i−r. There are two small lists, printed by passing `--labels`
to the Python check. They give necessary tests on the actual endpoints.

* The 222 left states give 222 distinct positive integers A<2^91.
  For one of them the top satisfies

      u₀ ≡ A mod 2^(s−22) Q.

  Indeed the value A propagates the label 1 left from the top of
  the run. With P the product of the preceding i ratios,

      u₀ − A = P · 2^g · (u_{s−r}−1).

  Here 2^i divides P, u_{s−r}−1 is divisible by 2Q and r≤23.
  Even u₀ mod 2^91 recovers A. Repeatedly replace A>1 by the
  odd part of A+1, recording the exponent of two removed. This
  uniquely recovers the preceding multipliers, stopping at 1.
  Maximality excludes a doubling immediately before the run.
* The 138 right states give 552 distinct reduced rationals N/D
  after taking the possible final edge into account. Include 1 for
  no tail. At each state A/B with a possible final edge, the next
  label is (A+B)/(2^k B), k=1,...,8. Discard k=1 at the root and
  reject a numerator sharing a factor with Q or a step leaving no
  small-prime label. Testing the latter with k=1 suffices because
  division by any power of two preserves nonvanishing. The actual
  terminal must satisfy

      D b ≡ N mod Q,       N < 2^81,    D < 2^89,    D a power of two.

  Cross multiplication shows the 552 residues are distinct. For
  a nonempty tail with exponents k₀,...,k_{r−1} put e_j=∑_{t<j}k_t.
  The first exponent is at least 2 by maximality, and equals 5 if
  r≥2. Direct propagation from 1 gives

      N = 1 + ∑_{1≤j<r} 2^(e_j−1),       D = 2^(e_r−1).

  For r≥2 the numerator is odd, as it is for r=1. The set bits of
  N above bit zero give the partial sums through e_{r−1}, and D
  supplies e_r. Thus b mod Q uniquely fixes the tail whenever a
  miss is possible. Both lists were decoded and checked locally.

Consequently any fixed s in this range leaves at most 222·552
possible words containing the run, and at most 222 for a fixed b.
With the two residues and s the word is determined. This gives
exclusions for the original orbit since u₀=(Db−A)/gcd(D,A) in
the original notation, where D,A are the orbit parameters. The
finite candidate lists are only necessary. For example, the
pair of labels 1,1 still allows the all-doubling word.

## 5. A bounded number of exceptional ratios

Allow J arbitrary even ratios ≥2 outside the alphabet. Cut there to
obtain J+1 sections. In each section with a run of length at least
28, select one such maximal run. Let G be the sum of their lengths.
Each selected section of length n and run length g has cost ≥n,
so the shortfall from 15n in seven times its cost is at most
8g+8·534. In a section with no run the shortfall is at most 520.
The J other edges each lose at most 8. Therefore every miss satisfies

    7m > 22s − 8G − 4272(J+1) − 8J.

In particular for m≤3s and bounded J some single run has length
at least (s−4272(J+1)−8J)/(8(J+1)). For J=o(s) only a bound
on total length follows. This argument leaves unrestricted paths,
the full m≤4Ks regime and the pure doubling case unresolved.
The exploratory search with exponent 9 included exceeded its node
cap in both directions. No extension of the table to 512 is claimed.

## Reproduction

From the code directory with local C++17 and Python 3.

```bash
set -e
out=$(mktemp -d)
for f in power_cost power_phases
do
  clang++ -O3 -std=c++17 -Wall -Wextra "$f.cpp" -o "$out/$f"
done
"$out/power_cost"
for L in 28 52 60
do
  for side in 0 1
  do
    "$out/power_phases" "$side" "$L" 180000000
  done
done
python3 -B power_sweep.py 195 1024 4096 8192 32768
python3 -B power_sweep.py --labels 32768
```

All finite checks were local. No claim, remote write or Host verification.
