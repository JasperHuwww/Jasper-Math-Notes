# Finite prime products and real intervals of the orbit

Local P1055 handoff, 2026-12-28. All Lean results here are in
OrbitChain.Spacing.Density. The [Artin interface](orbit-artin-truncated-2026-12-28.md)
derives Rate (13/7) from the exact external source type. The proof
object for that type is unavailable locally.

## Input and previous class bound

The collaborating window supplied the six local modules
[Curve](code/OrbitDensityCurve.lean), [Stock](code/OrbitDensityStock.lean),
[Path](code/OrbitDensityPath.lean), [Gain](code/OrbitDensityGain.lean),
[Rate](code/OrbitDensityRate.lean) and [Sample](code/OrbitDensitySample.lean).
They were rebuilt locally. For each ℓ≤H, Stock q D H requires some set S
of primes p≤ℓ+1 satisfying Sweep p and

    ℓ ≤ q (floor(log₂ ∏_{p∈S} p) + D).

For odd primes Sweep means that the powers of two exhaust the nonzero
residues. The prime 2 also passes the definition. Rate q asks for this
with D=0 at every sufficiently large ℓ. For q≥1 it gives one fixed D≥2
valid at all heights. The finite theorem demo proves Stock (13/7) 2 250.
Theorem uniform derives from Rate (13/7) a constant C>0 such that any
class-r prime p with r≥2 satisfies

    r^20 ≤ C (floor(log₂ p)−r)^39.

The numerical exponents use (2+13/7)^20 ≤ 2^39. The finite prime
condition needed for a single class is explicit in class_power.

The public source of
[ArtinConstantNonpower](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/lean/Conjectures/MathEncyclopedia/ArtinConstantNonpower.lean)
states a limiting ratio using primes strictly below N and the order in
ZMod p. The intended specialization is a=u=2, b=1. The odd prime
identification is already available in
[SingleJump.sweep_iff_order](code/OrbitSingleJump.lean).
Artin.rate_of_source now supplies the counting-to-product estimate
and the constant comparison. No ProofMesh import permission or local
build of the external module has been established.

## Retaining actual endpoints

[OrbitDensityIntervals.lean](code/OrbitDensityIntervals.lean) extends
the argument to the product in Uncovered. Let f be the linear
interpolation through (0,0) and (2^a,(2+q)^a) for a≥0, and put
T(w)=(1+q)(D+2)f(w). The variables are q≥0 and D≥2.
In an upward prime path x ↦ 2jx−1, call the j=1 runs Lᵢ. For an
interval [i,j] of runs use w=floor(log₂ Eᵢⱼ), where Eᵢⱼ is the
product of the intervening half-multipliers. Let I denote the sum of
the strictly interior run lengths.

For i<j, w≤W, Stock q D r and T(W)<r, one_longest gives

    I + 2w + D + Lᵢ + Lⱼ ≤ T(w) + max_{i≤k≤j} Lₖ.

If the interior runs are all bounded by both endpoints, inside bounds
the score I+2w+D, and terminal bounds the shorter endpoint. Otherwise
split at a longest interior run k. The two child maxima sum to at most
Lₖ plus the global maximum. Superadditivity of T and score_split finish
the induction. This works on the interval of real runs alone. Marking
the starting vertex for the proof contributes no bit charge.

Thus a path of length ≥d+r with excess product <2^(W+1) contains a
run of length d. This applies when the vertices lie in (2^m,2^(2m))
and 2d<m, retaining all original size and primality tests.
By splitting at d+r repeatedly, curve_exact gives the following rule
for m≥2 and positive a under the same finite stock and T(W)<r.

    Uncovered (2^m) (2^m) s b P A
    (d+r)a ≤ s,    P < 2^(s+(W+1)a)
    ⇒ ∃ v A', Uncovered (2^m) (2^m) d v (2^d) A'.

The witness retains m. Its terminal v may change, and the conclusion
does not impose the old lower bound on d relative to m. Unlike the
fixed tables this rule permits any W when the finite hypothesis holds.

## Uniform consequence

Write w=floor(log₂ P)−s. PowerEscape requires, for every K≥1 and B≥0,
that all sufficiently large m and every miss with s≥2 and m≤4Ks satisfy

    B s^20 < w^39.

With Rate (13/7), power_iff identifies this exactly with the existing
pure growth family ∀ k≥4, ∀ C, Balance.Growth k C. For the hard
direction take a common defect D from stock_of_rate, C=(12(D+2))^20
and a=4^20 C B+1. If w^39≤B s^20 and s≥2a, use d=r=floor(s/(2a))
and W=floor(w/a). Then s≤4ad and

    a^39 C W^39 ≤ C w^39 ≤ C B (4ad)^20 < a^39 d^20.

This forces T(W)<d by power_ceiling, including W=0. As w+1≤(W+1)a,
curve_miss yields a pure ladder at m≤16Ka d, excluded by pure growth
for all large m. The converse needs no Rate. PowerEscape already forces
arbitrarily many fixed extra bits, which gives pure growth by
[Plans.escape_iff](code/OrbitPlans.lean).

The unconditional theorem orbit_cover_iff_power gives

    OrbitCover ↔ PowerEscape ∧ Plans.Mixed.

The forward direction is vacuous on eventual misses. The reverse uses
only simple_of_power and [the profile reduction](code/OrbitProfile.lean).
Neither pure growth nor Mixed has been proved here. Even the conditional
power law is sublinear in the number of excess bits required to rule out
all linear-length mixed paths.
