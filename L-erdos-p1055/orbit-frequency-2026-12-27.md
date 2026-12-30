# Frequency and order of powers of two in a missed orbit

Local work on `p1055_orbit_product_cover` v1. A section is read from larger
to smaller primes. Write

    u_i + 1 = a_i u_{i+1},    0 ≤ i < s,    u_s = b.

In the original orbit a_i is the consecutive gcd ratio. By
[the reduction](orbit-chain-reduction-2026-12-27.md) a miss with M≥7
gives primes u_i>7, even ratios a_i≥2 and 2^s ∏a_i < M.

## 1. Two frequency estimates [local Lean]

Let n count occurrences of 2 and d count adjacent pairs (2,2), with
overlaps. Let r count ratios below 16384 that are not powers of two.
Under ∏a_i < 8^s, in particular whenever M≤16^s, a miss requires

    4s ≤ 10n + 31r + 24,          s ≤ 8d + 20r + 16.

These simultaneous bounds hold without periodicity, any restriction on
the large ratios, or any assumption on their relative order. In particular
if r=o(s), at least (2/5−o(1))s doublings and (1/8−o(1))s pairs are needed.
The bounds do not force a run of length tending to infinity.

[OrbitFrequency.lean](code/OrbitFrequency.lean) checks two potentials on
units modulo 105. Write k=⌊log₂a⌋ and let e indicate a contribution to r.
For x+1=ay modulo 105, c a bit recording whether the previous ratio was 2,
and c'=[a=2], the inequalities are

    13 + F(x)   ≤ 3k + 10c'  + 31e + F(y),
     7 + G(c,x) ≤ 2k + 8cc'  + 20e + G(c',y).

To find the weights start at 1 on units and 0 elsewhere. For each
1≤k≤13 and y with both y and x=2^k y−1 units, raise the right potential
to at least the left side minus the other terms on the right, for
each value of c. Repeat to stability. The resulting tables are packed
as base-32 integers. The kernel checks the actual inequalities at
powers through 2^13 and the additional case a=6. The ranges
1≤F≤28 and 1≤G≤19 settle k≥14 as well as k≥3 with e=1.
Sum with initial c=0. The product bound gives ∑k≤3s−1, proving the
displayed estimates. See `telescope`, `frequency`, `cover_frequency`.
The last theorem concludes the original covering congruence if either
test fails.

## 2. A one-way transition [local Lean]

Suppose every a_i modulo 15 lies in H={1,2,4,8}, as happens for all
powers of two. Each nonterminal vertex then has residue 1,7 or 13.
Both u_i and u_i+1 must be units mod 15. For i+1<s the full table is

| u_i | a_i | u_{i+1} |
|---:|---:|---:|
| 13 | 8 | 13 |
| 13 | 2 | 7 |
| 7 | 8 | 1 |
| 1 | 2 | 1 |

If a_i≡2, then u_j≡1 for i+2≤j<s and a_j≡2 for i+2≤j<s−1.
No product budget is needed. The immediate successor can be 8.
If a_i=2^k this gives odd k except possibly on the final edge.
Before that edge, the word consists of exponents 3 mod 4, at most
two transitions, then exponents 1 mod 4. All three portions can
be empty individually.

For any j<s with n+j>s+1, an actual 2 must occur by j−2, so u_j≡1.
Under the preceding product bound it suffices to have

    10(s−j+1) + 31r + 24 < 4s.

If 44+31r<4s then a_{s−1}b≡2 and b mod 15 lies in H.
For a word of powers of two this applies for s≥12. The additional
hypothesis on H is essential when r counts other ratios.
See [OrbitPhases.lean](code/OrbitPhases.lean), especially `two_phase`,
`suffix_budget`, `terminal` and `cover_phases`. These two modules
were built and imported together with all earlier modules in Lean 4.36.0.
Only propext, Classical.choice and Quot.sound appeared in the checks.
No Host verification.

## 3. Exact local maximum for {8,128} [finite computation outside Lean]

Start at D₀=1, C₀=0 with D_{i+1}=D_i a_i and C_{i+1}=C_i+D_i.
Then u₀+C_i=D_i u_i. For a word of powers of two, an odd prime p
admits nonzero labels exactly when the offsets C₀,...,C_s omit some
residue mod p. All labels can be 1 mod 2. Testing primes separately
is sufficient for simultaneous labels at each finite set by CRT.
Primes larger than s+1 cannot obstruct. Actual prime paths only
have to pass primes smaller than their least vertex.

For the alphabet {8,128}, the maximum length passing every such test
is **13128**. For the upper bound it suffices to test primes through
8191. This gives no claim about existence of prime paths at the maximum.

* [Windows](code/power_windows.cpp) exhausts all length-172 words, writing
  each multiplier by its exponent 3 or 7. Modulo 3 the constant label 1
  works and modulo 5 the constant label 3 works. For 7 through 53 track
  offset masks, keeping products and offsets modulo the product of those
  primes. This is less than 2^60. At length 172 try all nonzero terminal
  residues backwards at every remaining prime through 173. The unsharded
  run visited 3,989,243 nodes, retained 58 candidates, and returned 30.
  A run split by the first four letters returned the same words.
* [Extension](code/power_extend.cpp) checks that each triple starting at
  positions 7 through 168 inclusive, indexed from zero, contains exactly
  one 7 in every returned window. Overlap the windows of any longer word.
  Every triple starting at 7 through s−4 has the same property. Thus
  the portion from index 7 through s−2 is periodic of period three.
  There are only 15 possible length-10 prefixes. The last letter cannot
  affect any offset. Extend each prefix periodically from position 7
  and find the first filled mask by scanning odd primes. The chosen cap
  13136 is a search bound, with explicit failure if any prefix reaches it.
  Once an obstruction gives a length bound B, only primes ≤B+1 can
  lower B. Each prefix fails by 13129 letters at 7607 or 8191.
  The prefix 3773373373 attains length 13128 before failing at 8191.
  Its shorter prefixes pass as well.

## 4. An internal run for {2,32} [finite computation outside Lean]

[Anchored search](code/power_anchor.cpp) starts inside a maximal run
of at least L doublings. For each side retain the L adjacent doublings,
force 32 immediately outside them if the side is nonempty, and extend
using both letters. Each side is tested separately, a relaxation.
For right extensions add the old product to the current offset.
For left extensions use −C/D at a fixed lower endpoint. Prepending
a letter a replaces (C,D) by (1+aC,aD), so subtract 1/(aD).
The masks need only the primes 7 through 61.

| L | Before the run | After the run | Nodes before | Nodes after |
|---:|---:|---:|---:|---:|
| 28 | ≤268 | ≤254 | 11,989,030 | 8,225,706 |
| 52 | ≤208 | ≤195 | 188,741 | 162,272 |

Each search finished below its depth and node caps. The maxima here
are upper bounds for prime paths. No assertion is made that the two
sides can coexist or survive larger primes. An unrestricted length-400
search was stopped without a conclusion.

Together with §2 and §3, suppose the multipliers are powers of two
at most 256 and all vertices exceed 8191. The initial 3 mod 4 segment
has length at most 13128. After at most two transitions, the remaining
nonfinal letters are in {2,32}. If the entire word has 31 consecutive
doublings, at least 28 of these survive inside this last segment.
Some contiguous doubling run therefore has length at least

    s − (13128 + 2 + 268 + 254 + 1) = s − 13653.

This implication is independent of K. It leaves both paths without
such a run and the all-doubling obstruction unresolved.
The [two-sided refinement](orbit-dichotomy-2026-12-27.md) reduces
31 to 28 and 13653 to 534, or to 46 at sufficiently large s.
It also gives a product bound in the absence of such a run.

### Reproduction of the finite checks

From the code directory with a fresh temporary output directory.

```bash
set -e
out=$(mktemp -d)
for f in power_windows power_extend power_anchor
do
  clang++ -O3 -std=c++17 -Wall -Wextra "$f.cpp" -o "$out/$f"
done
"$out/power_windows" > "$out/words"
"$out/power_extend" < "$out/words"
for L in 28 52
do
  for side in 0 1
  do
    "$out/power_anchor" "$side" "$L" 18000000
  done
done
```
