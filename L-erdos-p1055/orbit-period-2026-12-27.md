# Periods detected inside a mixed word

P1055, `p1055_orbit_product_cover` v1. The input is a path from
[the exact reduction](orbit-chain-reduction-2026-12-27.md) in descending
order. We use only the factors on a consecutive section, anywhere in the
path. No lower bound on the final doubling run is needed.

## Results and verification status

Let w_i be the multiplier at edge i. For a section of t edges starting at i put

    P = ∏_{0≤j<t} w_{i+j},     C = ∑_{0≤h<t} ∏_{0≤j<h} w_{i+j}.

Then u_i + C = P u_{i+t}. Always 0<C≤P−1 for t>0. Equality on the
right holds precisely for pure doubling. For 0<C<P−1 reduce

    C/(P−1) = c/e,     p = largest prime factor of e.

In a missed orbit, P<M by the product budget and all terms are prime >M.

1. **One section, Lean.** If P=2^k and p divides C then
   p² divides 2^(p−1)−1. This includes a single arbitrary section whose
   ratios are powers of two. There is no assumption of a shortest word,
   an actual repetition or bounded individual exponents.
2. **Consecutive sections, Lean.** Suppose r consecutive sections have
   this same P,C and r≥p−1. Their lengths can vary. Then p divides C.
   For P=2^k the result of item 1 applies. More generally let P=a^k
   for an even a≥2, with k minimal in the sense that k is the order of
   a modulo e. Then p does not divide k, p² divides a^k−1 and
   p² divides a^(p−1)−1. Moreover k equals the lcm of the orders
   of a modulo the individual prime factors of e.
3. **Mixed repeating powers of two, paper plus two finite digit checks
   and a prime scan.** Suppose the same word of powers of two occurs
   r≥p−1 times consecutively, with at least one ratio >2. Then e has a
   base-two Wieferich prime factor **greater than 100,000,000**.
   Here Wieferich means q² divides 2^(q−1)−1. In particular a mixed
   word of powers of two that survives arbitrarily many repetitions
   must supply such a prime. This assertion has no bound on k, K, e
   or word length. It implies k≥54 and, if k is even, k≥108.
   The numerical part is local exact computation outside Lean.

The single-section conclusion cannot by itself be combined with the
numerical conclusion of item 3. That argument needs enough repetitions
to force congruences at **all** prime factors of e.

## Why the short period is visible in the original path

[OrbitSection.lean](code/OrbitSection.lean) proves `section_eq`, `samples`
and `cover_section` in the namespace `OrbitChain.Period`. The latter
returns the original covering congruence from `Obstruction`, using
only the gcd ratios, the size conditions, the orbit length and the
divisibility part of nesting. `single_section` constructs the obstruction
from one section violating item 1.

For consecutive matching P,C sections let f_h be the sampled vertices.
If q divides e then f_{h+1} ≡ f_h+C mod q. Unless q divides C, at least
q samples include a multiple of q. All samples are primes larger than q.
Hence q|C when r≥q−1. Equivalently eq divides P−1, since c and e are
coprime. This is the translation test of
[the earlier periodic sieve](orbit-rigidity-2026-12-27.md).

The new step for a single section is to recover enough samples at a
**shorter scale** even when the translation at the full scale vanishes.
Write x,y for its end vertices with x+C=2^k y. For every j from 0 to k,
if ⌈x/2^j⌉ is odd, it is an actual vertex. Indeed, if the first ratio
is 2^l then x+1=2^l u. For 0<j<l the rounded quotient is even.
For j≥l it is ⌈u/2^(j−l)⌉. Induct on the remaining section.
This is `probes_of_path` in [OrbitDigits.lean](code/OrbitDigits.lean).

Assume p divides C. Then ep divides 2^k−1. If p does not divide k,
Fermat and lifting the exponent at p give p² | 2^(p−1)−1 since
p² | 2^k−1. Otherwise write k=jp and Q=2^j. For every prime q dividing
e, the order of Q modulo q divides both p and q−1, so it is 1.
Lifting at q gives

    v_q(Q^p−1) = v_q(Q−1) + [q=p].

It follows that e divides Q−1. Put z=ey−c. Then ex=Q^p z+c.
For 0≤i≤p form f_i=(Q^(p−i) z+c)/e. These are integers since
Q≡1 mod e. They are odd since c,e,y are odd. Also

    Q^i f_i − x = (Q^i−1)c/e ∈ [0,Q^i).

Thus they are precisely the rounded quotients above. Consecutive samples
satisfy f_i+B c=Q f_{i+1}, B=(Q−1)/e. Translation modulo p forces
p | B c, hence p | B. This gives ep | Q−1. We can repeat with exponent
j, using the same c,e,x and the rounded samples up to j. This strict
descent proves item 1. See `rounded`, `shrink`, `descend` and `single`.

For example the section (8,2) repeated five times has P=2^20,
C=629145 and c/e=3/5. Its translation at the full scale is zero
modulo 5. The test shortens to Q=16 and Bc=9. This forces a multiple
of 5. The final example in OrbitSection checks this input.

## Removing prime powers from the period

For a general even a, the predicate `Full a k C` says that no
0<j<k satisfies (a^k−1) | C(a^j−1), equivalently ord_e(a)=k.
[OrbitPeriod.lean](code/OrbitPeriod.lean) proves `full_largest` by the
same order and lifting argument with Q=a^(k/p). Minimality immediately
rules out the shorter exponent.

In fact let t be any simultaneous period modulo the primes dividing e.
Then d=gcd(k,t) is also a simultaneous period. If d<k, take a prime
l dividing k/d and put Q=a^(k/l). All q dividing e divide Q−1.
Each eq divides a^k−1 by translation. The lifting formula at q with l
in place of p implies e | Q−1, contradicting minimality. Thus k|t.
The converse follows from e | a^k−1. This is `period_dvd` in
[OrbitRadical.lean](code/OrbitRadical.lean).

## A finite bound independent of the word length

Assume a repeating word of powers of two as in item 3. The length-k
binary string for C, padded with leading zeros, has ones exactly at
the partial sums of the exponents before the successive ratios.
The binary expansion of c/e repeats this string. The least bit period
is ord_e(2). If shorter than k, the repeated string has a one at
the low end of each copy, so the list of gaps itself repeats. Replace
the input word by the shortest such word. The fraction c/e is unchanged
and the number of copies can only increase. In this paragraph and the
next two, k denotes the shortened bit length.

Every gap is odd. Indeed at every nonterminal vertex of these sections
the residue mod 3 must be 1, since its successor times the power of
two is nonzero mod 3. Any edge whose successor is also nonterminal
therefore has an odd exponent. At least two copies are available
since p≥3. Every gap in the first copy is tested. Consequently the
periodic binary string has only even runs of zeros.

Suppose every Wieferich factor of e is among 1093 and 3511. For
q|e let d_q=ord_q(2) and b_q=v_q(2^(q−1)−1). By the period lemma and
lifting,

    k = lcm_{q|e} d_q,      v_q(e) ≤ b_q−1 + v_q(k).

Here eq | 2^k−1 and v_q(2^k−1)=b_q+v_q(k), since d_q divides q−1
and k. For each q with b_q=1 there must be a larger prime l|e
with q | d_l, hence q | l−1. Following this increasing chain ends at
1093 or 3511. Both have b_q=2 by the finite scan. Factoring their
predecessors and then the smaller predecessors gives

    1092 = 2²·3·7·13,    3510 = 2·3³·5·13,
    12 = 2²·3,    6 = 2·3,    4 = 2²,    2 = 2.

Thus all possible odd primes are 3,5,7,13,1093,3511. For each q,
v_q(k)≤max_l v_q(l−1) over that list. Therefore

    e | E = 3³·5·7·13·1093·3511 = 47143970055.

At least one exceptional prime must divide e, for example by
`full_largest`. Write c/e=h/E. We need 1≤h<E with 1093·3511 not
dividing h, and a binary expansion admitting a parse into tokens
1 and 00. A cyclic rotation starting at a one is always possible.
Rotation replaces h by 2^i h mod E and preserves its reduced denominator.

### Reproducible finite checks

All programs were built with clang++ -O3 -std=c++17 -Wall -Wextra.
There are no probabilistic primality tests.

* [High bits](code/period_binary_high.cpp) maintains the progression of
  residual numerators for a fixed accepted prefix of b bits. Its stride
  is 2^b. The token 1 selects the upper half and maps r to 2r−E. Token
  00 selects the bottom quarter and maps r to 4r. After the stride
  reaches E, at most one numerator remains per prefix. Continue to
  128 accepted bits or the first failure. There were 21,697,099 tested
  numerators after the denominator filter, zero survivors, and the
  longest parse had 112 bits at h=28212668794.
* [Low bits](code/period_binary_low.cpp) reads the periodic string from
  the opposite end. The repeated low bits are the residue expansion
  of −h/E modulo powers of 2. A prefix w of b bits forces
  h≡−Ew mod 2^b. Enumerate token strings until b first reaches 36 or
  37, when at most one h is possible. Check from scratch by mapping
  odd h to (h+E)/2 and multiples of four to h/4. The check fails at
  h≡2 mod 4. There were 39,088,169 leaves and 21,697,152 tested
  numerators, zero survivors, longest parse 112 bits at h=21643769284.
  The two prefix counts can differ because their token boundaries
  and directions differ. The high-bit argument suffices on its own.
* [Prime scan](code/period_wieferich.cpp) sieves odd primes through
  100,000,000 and tests 2^(q−1) modulo q² by integer binary powering.
  The 5,761,454 odd primes gave exactly 1093 and 3511. Neither passed
  modulo q³. Products modulo q² fit in 128 bits, and the two cubic
  moduli also fit the implementation.

This excludes the presumed list of Wieferich factors. A further factor
q>10^8 must satisfy q² | 2^k−1, implying k≥54. If k is even, q²
divides one of 2^(k/2)±1, since these factors are coprime. This requires
k/2≥54. Both bounds also hold for the original bit length. In the case
of an even multiple of an odd shortened length this follows either
from the same factorization or by doubling the odd lower bound.

## Remaining scope

The arguments are necessary conditions. No assumption is made about
whether there are more Wieferich primes. The proof does not treat the
all-2 word, general nonrepetitive paths, or periodic paths containing
odd factors in their multipliers by the binary argument. The general
even-base test still applies when its hypotheses hold. In particular
the earlier (2,122) example has product 244 and does not meet the
binary hypothesis. These small-prime contradictions can also be
implicit in the original projections. The local Lean wrappers state
the direct covering implication without any projection premise.
No Host verification, claim or remote write.
