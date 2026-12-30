# An additive cost and a single divisor iteration for P1055

Local research for `L-erdos-p1055`, node `p1055_orbit_product_cover` v1.
[OrbitTree.lean](code/OrbitTree.lean) and [OrbitDivisor.lean](code/OrbitDivisor.lean)
prove all three equivalences below against `OrbitChain.OrbitCover` in
[OrbitChain.lean](code/OrbitChain.lean). The pointwise estimates are open.

## 1. A completely additive function

Write ℓ(n) = ⌊log₂ n⌋. Define A on positive integers by

    A(1) = A(2) = 0,       A(mn) = A(m) + A(n),
    A(p) = ℓ(p) + A((p+1)/2)     for odd primes p.

The recursion terminates since the prime factors on the right are
smaller than p. Multiplicities count. In particular A(p+1) = A((p+1)/2).
The local theorem `OrbitChain.Tree.orbit_cover_iff_subquadratic` says

    OrbitCover  ↔  max_{1 ≤ n < 2^m} A(n) = o(m²).                 (1)

The unconditional bound `universal` is 2A(n) ≤ ℓ(n)(ℓ(n)+1).
Use induction. At a prime either (p+1)/2 is a power of two with
zero cost, or its binary log is at most ℓ(p)−1. For products use
ℓ(a)+ℓ(b) ≤ ℓ(ab) and superadditivity of t(t+1).

Recall [growth without windows](orbit-growth-2026-12-27.md).
A descent of length s consists of primes u₀,…,u_s with uᵢ₊₁ a proper
divisor of uᵢ+1, at most (uᵢ+1)/2. Two quantitative estimates suffice.

* If A(n) > sℓ(n), one prime factor p of n has A(p) > sℓ(p).
  For s>0 this transfers at level s−1 to (p+1)/2. Repeating extracts
  a descent of length s with u₀ ≤ n (`upper_chain`).
* Conversely, along any such descent, A(uᵢ) ≥ ℓ(uᵢ)+A(uᵢ₊₁)
  for i<s and uᵢ ≥ 1+2^(s−i). Thus 2A(u₀) ≥ s(s+1) (`lower_chain`).

For each fixed K≥1, use growth at 2K with s=⌊m/K⌋ to bound K A(n)
by m². Conversely apply (1) with coefficient 2K² at m=Ks to rule out
a descent with u₀ < 2^(Ks) for all large s.

## 2. Arbitrary moves

A move from x=dp replaces a prime factor p by p+1, sending x to x+d.
For p>2 the cost drops by exactly ℓ(p) (`attained`). The theorem
`OrbitChain.Tree.orbit_cover_iff_fast` gives the equivalent assertion

    For each K≥1 and all sufficiently large s, every sequence of s
    moves using primes >2^s has starting value ≥2^(Ks).             (2)

The choices can depend on previous moves. The total drop is at least s².
Use (1) with coefficient K²+1. Conversely take d=⌊s/2⌋ steps from any
length-s descent. The selected primes are >2^d and the previous cofactors
are retained. Apply (2) at 3K to recover growth.

## 3. A deterministic divisor test

For x≥1 put

    d(x) = max {d : d divides x, d² ≤ x},    F(x) = x + d(x),
    Δ(x,s) = F^[s](x) − x.

The two factors d and x/d of x are the closest pair, with the smaller
one taken first. The theorem `OrbitChain.Divisor.orbit_cover_iff_escape`
gives the equivalent assertion

    For each K≥1, for all sufficiently large s and every
    1 ≤ x < 2^(Ks), one has Δ(x,s)^3 ≥ x.                         (3)

Equivalently the first time the total increase reaches the cube root
is o(log x) as x tends to infinity. The iteration has no primality
predicate, initial factorization or auxiliary parameter.

**From slow motion to moves.** If d=d(y) satisfies d³<y then y=dp
with p>d² prime. Otherwise p=ab with 2≤a≤b and b>d. Both da and b
would exceed d, contradicting maximality. Strictness matters at prime
cubes. Conversely d(dp)=d whenever p is prime and 1≤d<p.

If Δ³<x and s≥4, then x>s³ and every increment satisfies d³<x.
At y=F^[i](x), i<s, we have (2d)²≤y, separating d≤3 if necessary.
The prime p=y/d is odd, so 2d divides y+d and d(y+d)≥2d.
Hence Δ≥2^(s−1) and x>2^(3(s−1)) (`slow_lower`). Every such p
satisfies p²>y≥x>2^(2s), giving (2) as an obstruction. The unconditional
bound here is logarithmic. The remaining step is little-oh.

**From missed paths to slow motion.** For a length-s prime path above
M write uᵢ+1=aᵢuᵢ₊₁ with aᵢ≥2, and Pᵢ=∏_{j<i} aⱼ. If P_s³<M,
induction gives F^[i](u₀)=Pᵢuᵢ and Δ(u₀,i)<Pᵢ since Pᵢ<uᵢ
and Pᵢ₊₁≥2Pᵢ (`follows`). To apply this to the unrestricted node,
use [the center criterion](orbit-centers-2026-12-27.md). For fixed K
a center at bit length n supplies an incoming path above M=2^n,
of length d=⌊n/(48K)⌋, with u₀<2^(2n) and P_d<2^(8Kd+1).
For large n, 3(8Kd+1)≤n and n≤96Kd. Thus u₀<2^(192Kd) but
Δ(u₀,d)³<u₀. Applying (3) at 192K excludes all sufficiently large
centers, which implies the sparse criterion.

## 4. A power saving for the exceptional starting integers

This section is a paper consequence of [(1) in the finite-cost note](orbit-finite-costs-2026-12-27.md),
suggested by the independent audit. For fixed ε>0 and X=2^m,

    #{1 ≤ x ≤ X : A(x)>εm²} ≪_ε X^(1−δ) for some δ=δ(ε)>0.       (4)

Indeed take s=⌊εm⌋. A high-cost x has a prime divisor p starting
a descent of length s. Keep h=⌊s/2⌋ edges. Every retained prime
is above 2^(s−h), so the word of even ratios is admissible through
the finite cutoff for any fixed C>2 log(2)/ε once m is large.
With D the product and B the offset, p=Dv−B with 0≤B<D, v≥2,
so D≤p≤X and log D≤Ch. For a fixed word, count all multiples by

    ∑_{2≤v≤X+1} X/(Dv−B) ≤ X(1+log X)/D.

The exponential saving in the sum of 1/D absorbs this logarithm.
For X=2^(Ks), starts of s moves at threshold 2^s and starts with
Δ(x,s)³<x both have A(x)≥s², so (4) applies at ε=1/(2K²).
Dyadic summation also gives convergence of the sum of x^(−1+δ′)
over A(x)>ε(log₂ x)² for some δ′>0, by first reducing ε by a
fixed factor. These estimates allow exceptional starts at every scale.

## 5. A finite miss at m=86

[OrbitEightySix.lean](code/OrbitEightySix.lean) verifies
`OrbitChain.Witness.instance86`, `miss86` and `threshold_ge_87`.

    K = 1,   m = 86,   s = 22
    b = 79910197721667870187016101
    D = 574268213978726400
    A = 574266025109765689
    D b − A = 45889886524309099331229908133037083164000711

Here A denotes the orbit offset. The initial prime and 18 upward
doubling steps come from Chermoni and Wroblewski's CC19 of the second
kind dated 2014-03-23 in [Cunningham Chain records](https://primerecords.dk/Cunningham_Chain_records.htm).
The independent audit extended it by four further upward maps
x ↦ ax−1 with a=1224,2670,3990,168 in that order. These four steps
are separate from the record. The local proof uses 86 explicit Lucas
certificates and `exact_of_rough` for the whole predicate, including
the quantified projections. An independent integer replay checked all
23 vertices, the prime certificates, gcd orbit, size, sum and 253
nested pairs. The projections are covered by Lean.

Since 86≤4·22, any K=1 threshold in the stated miss exclusion must
be at least 87. This finite example is compatible with OrbitCover.
