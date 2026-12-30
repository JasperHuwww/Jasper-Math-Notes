# Displacement and the first composite cofactor

Local work on p1055_orbit_product_cover, 2026-12-28. All theorem names below
are in OrbitChain.Divisor in [OrbitDisplacement.lean](code/OrbitDisplacement.lean).
The starting equivalence is in [OrbitDivisor.lean](code/OrbitDivisor.lean).

## Deterministic iteration

For positive x let d(x) be the largest divisor at most √x and c(x)=x/d(x).
Write F(x)=x+d(x), yᵢ=Fⁱ(x), dᵢ=d(yᵢ), cᵢ=c(yᵢ). Put
G=F^(s+1)(x)−x. The predicate Slow x (s+1) means 2G²<x.

For 0≤i≤s, one has yᵢ>2dᵢ². No divisor of yᵢ lies in (dᵢ,2dᵢ],
because its complement would also exceed dᵢ. Thus cᵢ is odd, and
yᵢ₊₁=dᵢ(cᵢ+1) is divisible by 2dᵢ. Inductively 2ⁱ divides dᵢ.
For i<s the complement of 2dᵢ in yᵢ₊₁ exceeds G, so dᵢ₊₁≥2dᵢ.
These are Slow.factor and Slow.twice.

## Composite cost

If a is a proper factor of cᵢ, its complementary divisor in yᵢ
exceeds dᵢ. Thus a≤dᵢ. Successive doubling keeps the divisor below
or equal to dᵢ until 2ⁱa≤dᵢ, by the empty interval above. For a
nontrivial factorization cᵢ=ab apply this to both a and b. It follows
that

    4ⁱ yᵢ ≤ dᵢ³,              2^(3s) x ≤ 2ⁱ G³.

The second inequality uses 2^(s−i)dᵢ≤dₛ≤G. These are prime_or_cube
and Slow.price. Equality in the first is possible even for a positive
index. At x=2651, y₁=2662=22·121, d₁=22, and 4·2662=22³.

If t≤s and 2ᵗG³<2^(3s)x, all c₀,…,cₜ are prime. Each cᵢ₊₁ is
larger than dᵢ and divides dᵢ(cᵢ+1), so it divides cᵢ+1. The
quotient is even. This gives a Global.Descent of length t
(Slow.prefix). In particular G³<4ˢx suffices for t=s, as does
x≤2^(4s+3) under Slow (Slow.whole and Slow.fourth).

For any t≤s the inequality 2^(3s)x≤2ᵗG³ forces x>2^(2(3s−t)+3)
under Slow (Slow.size). Indeed G>2^(3s−t+1) by cancellation.
If every prime divisor p of x satisfies p²≤x, then c₀ cannot be
prime under Slow. Taking t=0 proves the unconditional bound

    x ≤ 2^(6s+3)  implies  x ≤ 2G²

for this family (balanced_sixth).

## Exact equivalence

Boost asks for every fixed K,J≥1 and all sufficiently large s, uniformly
in x<2^(Ks) with 2G²<x, that

    2^(3s) x ≤ 2^floor(s/J) G³.

Theorem orbit_cover_iff_boost proves that Boost is equivalent to the
original OrbitCover. A violation forces a descent of length t=floor(s/J)
from c₀≤x. The global growth formulation of OrbitCover at parameter
2KJ contradicts x<2^(Ks) once t is large. Conversely a violation of the
older cubic escape bound at time n implies Slow x n for large n, since
the displacement is at least n for positive x. Apply Boost with s=n−1,
parameter 2K and J=1.

Consequently, under OrbitCover, x≤2^(2(3s−floor(s/J))+3) implies
x≤2G² for each fixed J≥1 and all large s (sixth_of_cover).
Only Boost has been shown equivalent here. This leaves long consecutive
prime cofactors as the pointwise difficulty.

## Reproduction

[The finite check](code/orbit_displacement_check.py) tabulates divisors
and tests every initial value from 1 through 400000 until Slow fails.
There were 379627 slow prefixes, 28180 composite endpoints, 2546 first
composites following a nonempty prime prefix and 80415 checked links
ending in a prime. The local Lean proofs do not depend on these counts.
