# Capped products, omissions and the Artin interface

Local follow-up to [finite prime products](orbit-density-2026-12-28.md),
2026-12-28. All theorems below live under OrbitChain.Spacing.Density,
apart from the signature check at the root.

## External input

The collaborating window supplied the first seven OrbitArtin modules
through Signature. The definition Artin.Source is the exact type in the public
[ArtinConstantNonpower entry](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/MathEncyclopedia/ArtinConstantNonpower.lean).
I compared both Source and the input to orbit_artin_signature against
the public declaration text. The 1694-byte source used for this check
has SHA-256 76a5ec4d3367e86664e23f1fe454081d3df743375e873591f9a8ab816ad48b02.

The local theorem takes a proof of Source as an explicit argument.
The Goldbach proof object is absent from the local Lean search path.
The independent direct import probe with the Goldbach build directory
on LEAN_PATH reported

    object file '/Users/jasperhu/Goldbach/goldbach-work/lean/.lake/build/lib/lean/Conjectures/MathEncyclopedia/ArtinConstantNonpower.olean' of module Conjectures.MathEncyclopedia.ArtinConstantNonpower does not exist

The type itself has no additional ERH premise. There is no reason to
rederive ERH or Hooley's theorem for this interface. The locally
checked implications still require the external proof. Task-specific
permission for that import and Host verification are unconfirmed.

## From the source to a finite product

For a=u=2 and b=1 in Source, [counts](code/OrbitArtinRate.lean) gives
the ratio of primes with order p−1 for 2 among primes at most n, by
using n+1 in the strict-cutoff theorem. For any subset S of the primes
through n, its logarithmic deficit satisfies

    0 ≤ |S| ln n − ln(∏ S) ≤ π(n) ln n − θ(n).

The right side is o(n) by Mathlib. Thus the log product divided by n
has the same limit as the counting ratio. This is
[log_limit](code/OrbitArtinCount.lean). The finite prefix through 500
and a tail estimate over odd integers give A≥0.3736 for Artin's product
in [artin_lower](code/OrbitArtinConstant.lean). The resulting Rate q
is valid from Source whenever ln 2 < qA and q>0. The independent
[integer check](code/OrbitArtinInteger.lean) and
[prefix comparison](code/OrbitArtinPrefix.lean) use kernel arithmetic.

## General exponents

For 1≤q≤2, u<v and (2+q)^u≤2^v, the finite extraction from
[OrbitDensityIntervals](code/OrbitDensityIntervals.lean) works at
scale C=(3(D+2))^u·2^v. Namely C W^v<d^u, d≥1 implies T(W)<d
in the notation of the previous note. With Rate q, this yields

    Powers.Gain u v ↔ ∀ k≥4, ∀ C, Balance.Growth k C.

Gain u v asks for (floor(log₂ P)−s)^v > B s^u on potential misses
for every fixed K≥1, B≥0 and all sufficiently large m, under the
original size restrictions. See [OrbitDensityPowers](code/OrbitDensityPowers.lean).

A convenient rational choice is q=18553191/10000000. Exact arithmetic
gives q·0.3736>0.693147181>ln 2 and

    38553191^508 ≤ 2^989 · 10000000^508.

Consequently [Artin.refined](code/OrbitArtinPowers.lean) derives from
Source both the preceding equivalence with u=508, v=989 and a constant
C>0 such that for every class-r prime p with r≥2,

    r^508 ≤ C (floor(log₂ p)−r)^989.

This uses [the parametric class bound](code/OrbitArtinScale.lean).
The exponent 508/989 exceeds 19/37 by 5/(989·37). The class bound
and the equivalence have different conclusions. No pure growth
statement follows merely from the class estimate.

## Large individual jumps

[OrbitTruncated](code/OrbitTruncated.lean) uses real upward paths
x ↦ 2dx−1 of s edges with 2^m < x_start and x_end < 2^(2m).
Fix K≥1 and B≥0. Require s≥2 and m≤4Ks. The product is over
the half multipliers d, including d=1. There are two stronger tests.

* Robust u v uses c=∏min(d,2^T) for every integer T with s^u≤T^v.
  It requires (floor(log₂ c))^v > B s^u for all sufficiently large m.
* Stable u v permits any fixed J≥0. Omit at most J chosen factors
  from the product to obtain f. The path itself stays unchanged.
  It requires (floor(log₂ f))^v > B s^u uniformly in the chosen
  positions for all sufficiently large m, with threshold depending
  on J as well.

Suppose 1≤q≤2, u<v, (2+q)^u≤2^v and Rate q holds. Then both tests
are equivalent to the pure growth family. The hard direction takes
a=4^u C B+B+1 and d₀=floor(s/(2a)), with C as above. Write
w=floor(log₂ c), W=floor(w/a). A violation gives w^v≤B s^u.
As a>B, W<T. Some block of length 2d₀ has capped product <2^(W+1).
No factor there reaches the cap. The true product is identical and
the finite extraction gives a pure run of length d₀ in the same window,
contradicting pure growth at a fixed enlarged parameter.

For omissions choose the least T with s^u≤T^v. Then T^v≤2^v s^u
and c≤2^(TJ) f. If the bound on f fails then floor(log₂ f)<(B+1)T.
This contradicts Robust at constant (B+1+J)^v·2^v. Conversely
taking J=0 gives the original Gain estimate using 2^s·e≤P
for the true excess product e. This direction requires no Rate.

[Artin.stable508](code/OrbitArtinStable.lean) packages the two
equivalences and the class bound with the single input Source.
The [root-level signature test](code/OrbitArtinSignature.lean) independently
checks the public type. The finite arithmetic replay in
[orbit_artin_truncated.py](code/orbit_artin_truncated.py) includes 307328
comparisons over four-edge products.

Finally, Truncated.orbit_cover_iff_stable proves unconditionally
for every v>0 and every u that OrbitCover ↔ Stable u v ∧ Plans.Mixed.
The forward implication uses eventual absence of paths. The actual
pointwise estimates on long pure and mixed paths remain open.
