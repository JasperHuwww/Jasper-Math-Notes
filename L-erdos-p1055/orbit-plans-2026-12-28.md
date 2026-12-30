# From a mixed miss to a pure miss at the same scale

Local Lean 4.36.0 results on `p1055_orbit_product_cover` v1.
See [OrbitPlans.lean](code/OrbitPlans.lean) and
[OrbitProfile.lean](code/OrbitProfile.lean). The namespace is
`OrbitChain.Spacing.ReturnCost.Flank.Plans`. No Host verification.
Both parts of the new equivalence remain open.

## 1. What a small product gives at a fixed m

Use M=2^m and m≥2. Write Miss(s,b,D,A) for the full
`Uncovered M M s b D A` of [OrbitChain](code/OrbitChain.lean).
For integers d,q≥0 the following implications hold.

    Miss(s,b,D,A),  q(d+62) ≤ s,      D < 2^(s+16q)
        ⇒ ∃ v A', Miss(d,v,2^d,A')                                 (1)

    Miss(s,b,D,A),  q(d+186357) ≤ s,  D < 2^(s+648q)
        ⇒ ∃ v A', Miss(d,v,2^d,A')                                 (2)

These are `block16` and `block648`. In particular (2) allows arbitrarily
many blocks. The witnesses keep exactly the same m, sieve cutoff M,
and all projection constraints. The new terminal prime v can change.
The node separately requires d≥2 and m≤4Kd to use this as a miss for
the same K. The hypotheses on s alone do not ensure either condition.

More generally for every 0≤w≤647 put λ(w)=w+I(w)+H(w), using the
[endpoint window certificate](orbit-spacing-2026-12-27.md) in §10.
Here are some measured lengths and gains, in bits over the compulsory
factor two per edge.

| w | λ(w) | Extra bits per interval of length d+λ(w) |
|---:|---:|---:|
| 0 | 0 | 1 |
| 2 | 3 | 3 |
| 7 | 19 | 8 |
| 15 | 62 | 16 |
| 255 | 30241 | 256 |
| 344 | 51876 | 345 |
| 599 | 176961 | 600 |
| 647 | 186357 | 648 |

The old single-run losses at weights 255 and 344 were 60408 and
63232. The new bounds are 30241 and 51876, and keep the original
open interval (M,M²).

For a list of weights w₁,…,w_q write

    a = Σ (d+λ(wᵢ)),       W = Σ (wᵢ+1).

The Lean predicate `Plan d a W` records precisely such a construction.
The general statement `same_scale` assumes a≤s, D<2^(s+W), and a
miss. It gives the same conclusion as (1). Equivalently, if there
is no pure miss of length d at m, every miss at m must satisfy
D≥2^(s+W) for every plan fitting into s edges (`charge`). For d≥1
this yields simultaneously for all w,

    D ≥ 2^(s+(w+1)⌊s/(d+λ(w))⌋).                                 (3)

In particular D≥2^(s+⌊s/d⌋) even without the numerical spacing
improvements. In the formal statement with d=0 use natural division.

### Proof

Read the prime path upwards from its smallest vertex x to its top y.
Each edge has the form z ↦ 2jz−1, j≥1. Its excess factor is j. If
their product is e then 2^s e≤D. Indeed 2^s e(b−1)≤y−1<Db,
and if 2^s e≥D+1 then (D+1)(b−1)≥Db since b>D.

For one segment with product less than 2^(w+1), the number of
non-doubling edges is at most w. The spacing bound
`Flank.all_but_one` bounds the total length of all pure runs outside
one by I(w)+H(w). Hence a segment of length d+λ(w) contains a pure
run of length at least d. The lemma `pack_range` keeps both endpoints
of each run in the actual interval [x,y]. The proof follows the
induction on edges, maintaining the first run when j=1 and inserting a
zero-length run when j≥2. In particular it avoids rounding an upper
bound on the top to a larger power of two.

Split off the listed segments successively by `split_at`. If all
segments cost at least their assigned factors, the total is at least
2^W. Otherwise `extract` gives a pure run at the original scale.
The inequality 2d<m follows from 2s<m, itself a consequence of the
two original product inequalities. Apply `Spacing.pure_exact` to
rebuild an orbit including both projection conditions.

### A terminal prime that must change

[OrbitPlanExample.lean](code/OrbitPlanExample.lean) checks a genuine
instance at m=12, K=1. Read the vertices upwards.

    11093 → 44371 → 88741 → 177481 → 354961 → 709921.

The multipliers are 4,2,2,2,2, with one subtracted at each step.
The theorem `mixed12` gives Miss(5,11093,64,31). With d=4 and one
weight w=1, λ(1)=1 and 64<2^(5+2). The theorem `via_plan` supplies
a pure miss at the same m by the general argument. The explicit
choice in `pure12` is Miss(4,44371,16,15). Both lengths meet the
original K=1 inequalities.

The stronger assertion keeping b=11093 fails for **every** A'.
With D'=16 and d=4 the five distinct iterates force A'=15. Every
smaller nonnegative start reaches zero by the third step. The third
iterate of 15 is 8, and 16·11093≡8 mod 24 gives a hit at p=3 since
gcd(16,8)=8. The theorem `cannot_keep` checks the universal negation.
All six vertex primality proofs use explicit Lucas certificates.

## 2. A qualitative equivalence without a finite limit on the excess

`Escape` states that for every fixed K≥1 and every fixed q, for all
sufficiently large m, every miss with s≥2 and m≤4Ks satisfies
D≥2^(s+q). Thus D/2^s must tend to infinity uniformly whenever
misses exist. The theorem `escape_iff` proves

    Escape ↔ ∀ k≥4, ∀ C≥0, Balance.Growth k C.                    (4)

The right side is the [pure ladder growth problem](orbit-growth-2026-12-27.md).
The forward implication already follows from the case q=145 via
`Spacing.bounded_iff_pure`. For the reverse implication set Q=q+1,
d=⌊s/Q⌋, k=4KQ. If D<2^(s+q), take Q intervals of length d and
weight zero. This gives a pure run in the same window and
m≤k(d+1). Its base minus one is smaller than
2^((2k−1)d+2(k+1)), contradicting growth as d tends to infinity.
This argument uses only weight zero in the new table.

## 3. Every subinterval of a surviving path

Write u₀,…,u_s in descending order. Assume 2d<m and no pure ladder
of length d in (M,M²). For any i,t with i+t≤s and any
`Plan d a W` with a≤t, the path must satisfy

    uᵢ−1 ≥ 2^(t+W) (u_(i+t)−1).                                  (5)

Indeed apply `extract` to this interval alone. The local excess
product must be at least 2^W. Use the exact inequality
2j(z−1)≤(2jz−1)−1 at every edge. No disjointness between different
tested intervals is required. The predicate `Profile d s u` imposes
all of (5). In particular `profile_at` permits replacing W by
(w+1)⌊t/(d+λ(w))⌋ for any w≤647.

`Mixed` asks that for each K≥1 one can choose an integer H≥4 such
that for all sufficiently large m, every prime path inside (M,M²)
satisfying `Profile (m/H) s u` has Ks<m. Here m/H is rounded down.
The theorem `orbit_cover_iff_profile` proves

    OrbitCover ↔ Escape ∧ Mixed.                                  (6)

For the forward implication use the existing global sublinear path
criterion and necessity of pure growth. Conversely choose H from
Mixed and put d=⌊m/H⌋. By (4) and the pure window equivalence with
k=C=H, no pure ladder of length d survives for large m because
m≤Hd+H and 2d<m. Every path then satisfies (5), so Mixed gives the
sublinear criterion.

The added test is useful for eliminating prefixes or intervals with
small excess, but its strength has a clear limit. For fixed H and
large m the number of intervals in a plan of total length at most m
is bounded in terms of H. Thus the guaranteed extra exponent from
(5) at this scale is bounded. A proof still needs both uniform growth
for the pure case and an obstruction to long paths with larger excess.
