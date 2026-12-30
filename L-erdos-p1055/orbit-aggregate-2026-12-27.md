# Aggregate saving for P1055 at K = 1

Local research for `p1055_orbit_product_cover` v1. The target is still open.
This counts normalized tops, with no multiplicity from the scale of (D,A).
Compare [the per-orbit estimates](orbit-sieve-bounds-2026-12-27.md).

## Claim and scope [paper proof]

Take Y = 2^640, R the product of primes through Y, M = 2^m ≥ R.
For s ≥ 1 count paths of primes M < u_i < M² with

    u_i + 1 = a_i u_{i+1},   a_i even ≥ 2,    D = ∏ a_i ≤ min(M,8^s).

The count is at most 4 M² (999/1000)^s. For **distinct normalized tops**
across *all* legal misses with K = 1, use s₀ = ⌈m/4⌉. Every such path has
a prefix of length s₀, with product ≤ D < M/2^s ≤ 8^s₀. Thus at most
4 M^(2−ε) distinct tops occur, ε = −log₂(999/1000)/4 > 0.
Summing instead over full path lengths costs a factor of at most 1000.
M ≥ R is an enormous asymptotic threshold. The bound allows exceptional
paths and says nothing about eliminating one particular Cunningham chain.

## Sieve transition

The residue transfer is inspired by the opposite-sign chain count in Ford,
Konyagin and Luca, [Prime Chains and Pratt Trees, §2](https://arxiv.org/pdf/0904.0473).
Here a y ≡ x + 1, and the potential below is chosen for the budget 8^s.

Put σ = 33/32, δ = σ−1, β = 8^δ. Work on units mod R. For a nonnegative f,

    T f(x) = ∑_{a≥2 even} a^(−σ) ∑_{y unit, a y ≡ x+1 mod R} f(y).

For d = gcd(x+1,R), the small primes dividing a must be exactly the primes
in d, including 2. At each p | d there are p−1 free choices for y mod p,
and at other small primes the residue is forced and nonzero. CRT therefore
gives

    T 1(x) = H ∏_{p|d} F(p),      F(p) = (p−1)/(p^σ−1) ≤ 1,
    H = ∑_{g≥1, gcd(g,R)=1} g^(−σ) ≤ 1 + ∫_Y^∞ t^(−σ) dt
      = 1 + 32/2^20 < 1.00005.

Here the exponent at each active prime runs independently from 1 upwards.
The free components are uniform on nonzero residues, with identical mass
for each assignment. The sums converge absolutely (at most R choices per a).

Write i = [3 | x+1], j = [5 | x+1], w(x) = 1 − .0597 i − .0686 j.
Then .87 ≤ w ≤ 1. If p = 3 or 5 divides d, the probability of y ≡ −1
mod p under this row normalized by T 1 is 1/(p−1). Otherwise fix the odd
part of a and group the exponent of 2 in successive blocks of four. Inside
each block the relative masses are h³,h²,h,1 with h = 2^σ. Exactly one
parity gives y ≡ −1 mod 3 and exactly one position gives y ≡ −1 mod 5
when the respective prime is inactive. Thus the two lower bounds are

    (h²+1)/(h³+h²+h+1) = 1/(h+1) ≥ .3285,
    1/(h³+h²+h+1) ≥ .0634.

Linearity needs no independence between these two events. Consequently

    T w(x) ≤ H F(2) F(3)^i F(5)^j L(i,j),
    L(i,j) = 1 − .0597 (if i then .5 else .3285)
               − .0686 (if j then .25 else .0634).
    β T w(x) ≤ .999 w(x).

The last numerical step is checked in [OrbitWeights.lean](code/OrbitWeights.lean).
Truncating to a ≤ M preserves the **unnormalized** inequality by positivity.
One must not assume a final partial block has the same normalized bound.

## Counting without endpoint independence

Iterate the positive operator to obtain β^s T^s w ≤ .999^s w.
For a fixed residue path and word, u₀ = D b − C, b = u_s, with
0 ≤ C ≤ D−1 by induction using a_i ≥ 2. Hence 1 ≤ b < M²/D + 1.
For the prescribed residue of b there are at most M²/(DR) + 2 ≤ 3 M²/(DR)
choices since D ≤ M and R ≤ M. Each choice reconstructs at most one path.
Use 1/D = D^δ D^(−σ) ≤ β^s D^(−σ) and 1 ≤ w(b)/.87. Extend the
nonnegative sum to all words, sum over ≤ R starting residues, and use
w ≤ 1. This gives (3/.87) M² .999^s ≤ 4 M² .999^s.

The argument bounds an aggregate directly. A bound for the union obtained
by multiplying a worst-case bound for one orbit by the number of orbits
would lose the gains from varying the 2-adic exponent.

## Lean status

The aggregate assertion for **distinct tops** is now proved locally in
Lean 4.36. The separate statement counting paths with multiplicity above
remains a paper argument. No Host verification or project import permission
is implied.

* [OrbitChain.lean](code/OrbitChain.lean) preserves the old interface and
  exposes the starting point in `chain_of_miss_at`.
* [OrbitWeights.lean](code/OrbitWeights.lean) checks the fractional powers
  by raising to the 32nd power. It proves all four numerical comparisons.
* [OrbitAggregate.lean](code/OrbitAggregate.lean) proves `aggregate_k1`
  assuming finite transition coverage and a row inequality. Its recursion
  takes unions of predecessor images, starting at an upper bound for
  terminal quotients. The invariant is d(u−1) < M² at prefix product d,
  which is preserved since a(v−1) = u+1−a ≤ u−1. At the leaf d ≤ H
  with H = min(M,8^n) for the full selected prefix of length n. The count
  is at most ⌊M²/(dR)⌋+2 per residue, with dR ≤ M².
* [OrbitMass.lean](code/OrbitMass.lean) removes a prime p from an allowed
  multiplier a. Its quotient a/p either has the same small prime support
  or loses p, giving a finite Euler bound by induction on the support.
* [OrbitTail.lean](code/OrbitTail.lean) replaces the integral by a dyadic
  induction. The tail through N plus 50 N/N^σ decreases under doubling
  for N ≥ Y, and 50/2^20 ≤ .00005.
* [OrbitBlock.lean](code/OrbitBlock.lean) handles incomplete final blocks
  without extending the sum. Let c(a) be the conditional mean cost at a.
  The nonnegative carry
  Q(a) = (h³c(2a)+h²c(4a)+hc(8a)+c(16a))/(h⁴−1)
  satisfies hQ(a) = c(2a)+Q(2a) by periodicity. Apply prime removal
  at 2 to c+Q. The carries over even multipliers cancel and the odd
  remainder is bounded by Q(a) ≤ F(2)L(i,j).
* [OrbitResidue.lean](code/OrbitResidue.lean) injects each fiber into a
  unit residue at the product of active primes other than 2,3,5 and
  two explicit coordinates at 3 and 5. Only an upper bound is needed.
* [OrbitRow.lean](code/OrbitRow.lean) proves `row_bound`, `power_saving`,
  and `OrbitChain.Aggregate.almost_cover` with no row hypothesis left.
  For every m with 2^m ≥ threshold = R, there is a *single* finite S
  of size ≤ 4 (2^m)² .999^⌈m/4⌉. For every tuple obeying the original
  conditions with m ≤ 4s and (Db−A)/gcd(D,A) outside S, the original
  `Covered D M b R_orbit` holds. Even just the divisibility part of
  nesting suffices, without the sum or projection constraints.
  The finite graph deliberately uses a ≤ M² for easy inclusion.
  All three top-level counting results use only propext, Classical.choice
  and Quot.sound.

No numerical optimization of the cutoff was attempted. This argument
does not extend directly to arbitrary K, because D may then be as large as
(2^(4K−1))^s and the Rankin factor would overwhelm the contraction.
