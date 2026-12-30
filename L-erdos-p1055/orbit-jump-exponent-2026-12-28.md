# Variable jump exponents in P1055

Local Lean 4.36.0. The finite conclusions and the exact product identity
are unconditional. Each asymptotic power bound takes an explicit input
described in [the Artin interface](orbit-artin-truncated-2026-12-28.md).
The full orbit-cover statement remains open.

## A finite interval with a sharp lower endpoint for the cutoff-2 variant

An upward edge sends x to 2dx−1. Consider a pure run of a edges with
d=1, one jump with d=2^z, z≥1, and another pure run of c edges. The
normalized orbit has

    s = c+1+a
    D = scale a c z = 2^(s+z)
    A = center a c z − 1 = 2^(c+1) + 2^(c+1+z)(2^a−1) − 1.

For a=c=l let H(l)=2^(4(2l+1)). The theorem
[balanced_all_cutoffs](code/OrbitJumpExponent.lean) excludes
Uncovered L M s b D A for every L, every M≤H(l) and every b when

    9 ≤ l ≤ 4977875882163681631320848768000369474.

This includes the original L=M and the K=1 height bound. The shape
of A matters. Knowing only that D is a power of two does not identify
this path.

The budget 2^s D < M forces z≤4l+1. By
[projects_iff](code/OrbitJumpProjection.lean), at each prime p≤M a
seed t must avoid zero in both lists

    1+2^j t                         for 0≤j≤a
    1+2^j (2^(z+1)(1+2^a t)−2)     for 0≤j≤c.

For p>a+c+2 every forbidden equality removes at most one residue, so
a seed exists. Since M already exceeds a+c+2, CRT extends successful
tests through H(l). Bertrand's theorem and
[miss_of_projects](code/OrbitJumpMiss.lean) would then give Example l z
with hit cutoff 2. This implication is used only for the exclusion.

At every odd full-order prime p≤l+2 the two lists force p−1 ∣ z.
The following periods are least common multiples of the indicated p−1.

| l | Primes | Period | Additional test |
|---|---|---:|---|
| 9–10 | 5, 11 | 20 | p=13 excludes (9,20), (10,20), (10,40) |
| 11–16 | 11, 13 | 60 | p=19 excludes (15,60), (16,60) |
| 17–26 | 11, 13, 19 | 180 | Already exceeds 4l+1 |
| 27–50 | 11, 19, 29 | 1260 | Already exceeds 4l+1 |
| 51–464 | 11, 19, 29, 53 | 16380 | Already exceeds 4l+1 |
| 465 through the stated endpoint | 20 primes in largeSet through 467 | 19911503528654726525283395072001477900 | Already exceeds 4l+1 |

In contrast, eight_window proves success for l=8, z=20 through every
finite projection cutoff. The residue 504240 works for all primes
through 18. The theorem eight_example gives an actual Uncovered with
L=2 and M=2^68. It makes no claim for L=M.
The independent [arithmetic check](code/orbit_jump_exponent.py) also
finds no other admissible positive z at l=8 within this budget.

## A uniform power bound with a density input

In the namespace OrbitChain.Contact.SingleJump,
[projected_powers](code/OrbitJumpPowers.lean) takes Rate (13/7).
For each fixed natural k, for all sufficiently large l, if
a,c≥l and Y≥l+1 then Projects Y a c z with z≥1 implies l^k < z.
The threshold is uniform in the exponent, both run lengths and Y.

Take S from Rate through l+1. All p−1 for p in S divide z, including
the trivial divisor for p=2. They are distinct. Hence |S|≤τ(z) and
each p≤z+1. Taking logarithms gives projected_tau,

    l ≤ 2 (1+floor(log₂(z+1))) τ(z).

For each k the elementary bound τ(z)^k ≤ C_k z follows by multiplying
the prime-power factors. At p≥2^k use (e+1)^k≤2^(ek)≤p^e. At smaller
primes use (e+1)^k≤B_k 2^e, with B_k from exponential domination.
The log factor satisfies the same type of bound. Applying both with
exponent 2(k+1) gives l^(2(k+1))≤C z², which rules out z≤l^k once
l²>C. This proof includes the small positive values of z.

The [square bound](code/OrbitJumpExponent.lean) gives an alternative
explicit finite test l²≤16z(1+floor(log₂(l+1)))² once a suitable S
is exhibited. The [typed consequences](code/OrbitArtinJump.lean)
include no_variable_jump_of_source and returns_of_source for arbitrary
internal journeys and any cofinal sieve cutoff. For a normalized miss
of any hit cutoff and M=2^m, miss_powers_of_source gives
min(a,c)^k < m for all sufficiently large m. The power bound for the
exponent z itself needs min(a,c) sufficiently large.

## All genuine misses, including mixed words

[JumpProfile.pack](code/OrbitJumpProfile.lean) uses the original
hit cutoff M=2^m, m≥2. Write P for the original D, g=gcd(P,A).
There is a path starting at b with n jumps separated by n+1 pure runs
L₀,…,Lₙ. Let dᵢ≥2 be the half multiplier on jump i and E their product.
Even zero-length runs are included. Then

    s = n + sum Lᵢ
    P = g · 2^s · E.

Indeed the top y satisfies gy=Pb−A. Also
2^s E(b−1)≤y−1 and y≤2^s E b. Since A<P<b, an integer discrepancy
of one in either direction between P and g·2^s E is impossible.
The exact equality keeps track of the otherwise discarded common factor.

Put lᵢ=min(Lᵢ,Lᵢ₊₁). Charge only jumps for which dᵢ=2^z. For each such
jump the full-order test through lᵢ+1 applies to the actual primes.
Fermat gives x>L+1 at the start of a pure run of length L, so no tested
prime can equal that starting vertex. Both endpoints are 1 modulo
every sweep prime in range, forcing p∣2^z−1 for the odd ones.

The following choices of f give charges f(lᵢ)≤z.

* Unconditionally, finite_valid gives 1 below 466 and largePeriod
  from 466 onwards.
* Given Rate (13/7), powers_valid gives, for each fixed k, a threshold
  N and the charge 1 below N, then lᵢ^k+1.

For the total charge B, JumpProfile.miss proves simultaneously for
all valid f that g·2^(s+B) divides P and 2s+B<m. Thus even a mixed
path has to pay for every such jump. When P=2^u every jump qualifies,
and dyadic_miss gives s+sum f(lᵢ)≤u. The typed corollary
moments_of_source uses the public statement as a hypothesis.

These estimates allow isolated large runs, jumps with non-dyadic half
multipliers, and pure paths with no jumps at all. The original upper
bound on path length still needs a pointwise argument.
