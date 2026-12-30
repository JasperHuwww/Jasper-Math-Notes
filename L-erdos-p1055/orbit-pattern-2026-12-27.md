# P1055 — cyclic periods after changing a binary digit

Local results on `p1055_orbit_product_cover`, v1. The original covering
theorem remains open. The new tests use moduli that grow with the length
of a run and allow arbitrary binary weight. See [OrbitPattern.lean](code/OrbitPattern.lean)
and [OrbitPatternCount.lean](code/OrbitPatternCount.lean), namespace
`OrbitChain.Contact.Pattern`. The latter also imports Mathlib's
`Mathlib.NumberTheory.Chebyshev`. Host import permission is unconfirmed.

## What changes for a missed orbit

Use the [prime-path reduction](orbit-chain-reduction-2026-12-27.md).
At any vertex i, take the L consecutive ratios equal to 2 immediately
before i, and write n = uᵢ − 1. In terms of the original orbit,

    n = productAt w i (s−i) · b − offsetAt w i (s−i) − 1,

where w is the sequence of consecutive gcd ratios. A miss implies

    n > 2^(L+1),      1 + 2^j n prime for 0 ≤ j ≤ L.            (1)

Here 2s < m gives the strict lower bound. This is the `Ladder` predicate
in the new namespace. The theorem `cover` returns the required congruence
in the original notation whenever the bundle of tests `Passes n L` fails.
It does not use either projection inequality or the sum condition.

Fix a total width T. Say x has a proper cyclic period if for some
positive proper divisor h of T,

    2^T − 1 divides x(2^h − 1).                                (2)

The predicate is `Short x T`. For 0 ≤ x < 2^T this says the T-bit word
of x including leading zeros is a concatenation of copies of an h-bit
block. The equivalence follows from multiplication by 2 modulo 2^T−1
acting as cyclic rotation, with the two constant words handled separately.
The modular statements in Lean also work for larger x.

Three consequences of (1) are particularly useful.

* If T < (L+2)², at most **one** index a in [0,T) can make n+2^a
  have a proper cyclic period (`unique_shift`). If all prime powers
  dividing T are at most L+1 there are no such indices (`all_shifts`).
* For each fixed C, except at o(L) widths T ≤ C(L+1), all n satisfying
  (1) and all a ≥ 0 simultaneously avoid this period for n+2^a.
  At even T the same common exception set works for n−2^a ≥ 0 too.
  Either direction includes a genuine edit of one bit.
* Put D = 2C(2C+1) for C ≥ 1. If n < 2^M and M+2D ≤ C(L+1), then
  there is a width M < T ≤ M+2D where n itself and **every** one-bit
  edit have no proper cyclic period (`pad`). This gives bounded padding
  for any fixed linear upper bound on the bit length, taking C one
  unit larger and then L sufficiently large.

These conclusions are necessary conditions. High binary weight and
absence of periodicity are both possible in the remaining problem.

## 1. The missing prime power

The [backward test](orbit-backward-2026-12-27.md) gives, for 1 ≤ d ≤ L+1,

    gcd(n + 2^a, 2^d − 1) = 1.                                 (3)

Indeed any common divisor greater than 1 divides a ladder term at a
shift j with a+j divisible by d. The divisor is smaller than the term.
For either sign and 1 ≤ 2k ≤ L+1 the same argument gives

    gcd(n ± 2^a, 2^k + 1) = 1,                                 (4)

since 2^k is −1 modulo that modulus. For subtraction use a shift of
the exponent by k. In Lean `Flip n x` means n+2^a=x or x+2^a=n for some a.

Let x satisfy (2). For x=n+2^a every divisor d of T at most L+1
divides h. Cancel x using (3), then use the exact divisibility criterion
for 2^d−1 and 2^h−1. For either sign, any even divisor 2k of T at most
L+1 must divide h by (4). Indeed 2^k+1 divides 2^g−1 for g=gcd(2k,h),
forcing g>k and then g=2k. Thus when T is even, every divisor d of T
at most floor((L+1)/2) divides h, using 2d for odd d.

Call these implications `Retains B T h` with B respectively L+1 or
floor((L+1)/2). Write T=ht. For each prime p dividing t, let p^a be the
exact p-part of h. The power p^(a+1) divides T but does not divide h.
Hence

    p^(a+1) > B.                                               (5)

If T < (B+1)², two distinct such primes are impossible by coprimality.
For t>1 the precise restriction `PowerShape B h t` is therefore

    t = p^j,  j ≥ 1,   h = p^a u,  p ∤ u,
    B < p^(a+1),       (B+1)u p^(j−1) ≤ T.

In particular, at bounded T/(B+1), both u and t/p are bounded. This
argument allows h and t to share prime factors.

For `unique_shift`, two candidate proper periods h,k must be comparable
by divisibility. Otherwise their respective repetition counts would
use distinct prime bases, again contradicting (5). Enlarge both periods
to the larger one h. If shifts a<c<T work, subtraction and cancellation
of 2^a imply that 2^T−1 divides

    (2^h−1)(2^g−1),       g = gcd(T,c−a).

This follows by taking the gcd with (2^h−1)(2^T−1). Both h and g are
at most T/2. Their displayed product is positive and less than 2^T−1.

## 2. Arbitrarily many blocks

Let n be any sum of terms 2^sᵢ(2^wᵢ−1). Take k>0. If exactly one
designated width wᵣ is an odd multiple of k and every other width
is divisible by 2k, then

    n ≡ −2^(sᵣ+1) mod (2^k+1).

It follows that 2k>L+1 (`isolated_width`). In particular, if a unique
positive width has the smallest 2-adic valuation, its 2-part must exceed
(L+1)/2. Overlaps, carries, and arbitrary nonnegative starts are allowed.
The criterion also applies to the actual maximal runs of ones.
The high-valuation exception matters.

For a repeated pattern y let

    Copies y h t = y · sum_{i=0}^{t−1} 2^(hi).

The exact telescoping identity gives (2) with T=ht and no size condition
on y. Theorems `deletion` and `bit_flip` give the prime-power restrictions
above. If t is even, either edit requires `Deep L h` as in the
[signed test](orbit-signed-2026-12-27.md). Each expression h=dv with v
odd requires 2d>L+1. Otherwise 2d divides ht and would have to divide h.

### A bounded block and a genuine deletion

Suppose n+2^a=Copies y h t. Then y divides n+2^a, so by Fermat and
(3) it has no odd prime divisor ≤ L+2. The independent audit suggested
using this also in the coprime case. If h,t are coprime, t>1,
T=ht ≤ C(L+1), 0<y<2^h and 2^C ≤ L+3, then `bounded_coprime` gives

    t prime,   t>L+1,   h<C,   y=2^b with b<h.

Indeed each divisor d>1 of t is >L+1, while t<(L+2)² under these
hypotheses. Then h<C and the small block must be a power of two.

If the removed bit is the set bit in copy k, indexed from zero, then
a=b+hk and every common divisor d>1 of k+1 and t−k satisfies hd>L+1.
To see this, multiply n+2^(a+1) by 2^h−1. The result is

    2^b(2^(h(k+1))−1) + 2^(b+hk)(2^(h(t−k))−1).

Thus (2) holds for the new shift and width hd, impossible if hd≤L+1.
In particular k is even when t is odd and 2h≤L+1. See `gap` and
`even_index`.

## 3. Uniform control of exceptional widths

For 1≤B and X≥1, let P consist of the primes p≤X for which the largest
p-power ≤X exceeds B. Each T≤X divisible by a prime power exceeding B
is a multiple of p^(1+floor(logₚ B)) for some p in P. For each such p
put its multiples with cofactors 1 through floor(X/(B+1)) into Bad.
The set may include some integers larger than X. Its size satisfies

    |Bad| log(B+1) ≤ floor(X/(B+1)) · (log 4 + 4) X.

Here log denotes the natural logarithm. Indeed |P| log(B+1) is at most
the sum over p≤X of floor(logₚ X) log p, namely ψ(X). The upper bound
uses `Chebyshev.psi_le_const_mul_self` in Mathlib.
Theorems `smooth`, `seeds_log` and `bad_log` check this without a
prime distribution assumption.

Take X=C(L+1), B=floor((L+1)/2) and L≥1. For all T≤X outside this one
set, (5) is impossible for any n in (1) and any shift n+2^a. For even
T it is impossible for every edit of either sign. Theorems `uniform`,
`exceptions_log` and `sparse_exceptions` give the explicit bound and,
for any fixed natural A, A|Bad| ≤ L+1 eventually. The estimates concern
the widths of cyclic tests. They do not bound how many terminal primes
exist at those widths.

## 4. The unedited word and a bounded choice of padding

For any positive n there is **at most one** T with n<2^T and
`Short n T`, with no primality assumption. Suppose there are two,
T<S, with respective periods h,k. Form the two positive integers

    a = n(2^h−1)/(2^T−1),     b = n(2^k−1)/(2^S−1).

They satisfy a<2^h, b<2^k and n≡a mod 2^h, n≡b mod 2^k.
Cross multiplication gives

    (2^T−1)a(2^k−1) = (2^S−1)b(2^h−1).

If h+k≤T, reducing modulo 2^T gives equality of the two positive
products a(2^k−1) and b(2^h−1), a contradiction. Otherwise h<k
and T+k≤S+h since 2h≤T and 2k≤S. Thus b<2^h, using n≤2^T−1.
Now a=b by reduction modulo 2^h. The displayed equality modulo 2^T
forces 2^T to divide a·2^h·(2^(k−h)−1), hence a·2^h, again impossible.
This is `one_length`. For fixed n the theorem `many_robust` adds
at most this one further width to the common exceptional set of §3.

For the bounded padding claim choose the first two multiples of
D = 2C(2C+1) strictly above M. If T is one of them, T ≤ C(L+1).
Every prime power dividing T is coprime to one of 2C and 2C+1,
so is at most T/(2C) ≤ (L+1)/2. Also T is even. All edits avoid
short periods by §1. At least one choice avoids a short period for n
as well. Theorems `stride_good` and `pad` verify this construction.

## Checks and gap

The two modules have 41 new local Lean 4.36.0 theorem checks. The
64-module joint import with 621 distinct axiom queries found only
propext, Classical.choice and Quot.sound. No Host verification.

Independent integer checks covered all 120 pairs (n,L) satisfying (1)
with even 2≤n<32768 and 2≤L≤11. They used 2≤T<min(30,(L+2)²) and
checked retained divisors, uniqueness, prime-power counts, the signed
even-divisor test, and the isolated-width rule. Literal concatenation
through width 32 produced 133,171 distinct positive repeating integers,
with no integer at two different widths.

The exception in `unique_shift` is real. For n=18 and L=2 the primes
are 19,37,73. At T=9 the unique successful addition is 2^7. It gives
146, written 010010010 in nine bits, with h=t=3. This also illustrates
why one has to account for the exact p-part of h.

The missing implication is still substantial. The unrestricted endpoint
need not be close to a cyclic repetition. In fact (1) forces most edited
words away from these repetitions. This leaves both general pure ladders
and the problem of arbitrary mixed ratios open. An additional constraint
on the nonperiodic words, or a method that works directly on all of them,
is needed.
