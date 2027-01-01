# Common roots, four projections and the linear coefficient

Local research guide to [the log](attack-log.md) §§12.879–893, 2027-01-01. Provisional hand arguments and local checks. General BES(7,4) remains unresolved here. The earlier finite-field route is summarized in [fixed exponents at three pivots](twisted-all-pivots.md). For the partial Latin formulation and (H) see [crossing results §1](crossing-results.md).

## 1. Statement closest to the original question

Take a positive-density partial Latin table $A$ on three $n$-sets. The full list of loose triangles can be written as a partial Latin cube on four coordinates. One triangle has cells $(a,b,z),(p,b,t),(p,s,z)$ with $a\ne p$ and is recorded as $(b,t,s,z)$. Any three coordinates suffice. Every link, obtained by freezing one coordinate, is a relabelled subtable of $A$.

[Triangle cubes](triangle-cubes.md) recovers a sublist of size at least the list size minus $\epsilon n^3$ for any fixed $\epsilon>0$. At each $b,z$ its partial matching from $t$ to $s$ is **exactly**
$$
                          L_{12} L_{13}^{-1} L_{23}.
$$
The three tables supplying these factors are disjoint partial Latin cubes outside the original. Each has all four triple projections inside the original ones with at most $\epsilon n^3$ missing per face. All links in all four directions of each factor have hereditary linear (H) at all pivots. These cubes are produced together from chains at genuine roots. The proof uses the fixed partite removal input in [five crosses §5](five-crosses.md), the fractional packing calculation, [catalogue rounding](crossing-catalogue.md) and [star integrals](crossing-integrals.md).

A single witness on a link of the recovered sublist would give one on $A$. Conversely a general existence theorem would apply to its dense links. Thus one may work on this synchronized composition problem. One cannot infer even qualitative (H) on a dense link of the composite from these properties. In [coverage loss §§1–4](triangle-cube-loss.md) the obstruction already occurs with no Pasches and subcubic counts. With three faces close to within $\epsilon n^3$ the linear coefficient itself can be forced to cost $\Omega(\epsilon^{-1/2})$. This strengthens the earlier [variance obstruction](crossing-variance.md), which used inputs with many witnesses.

## 2. Analytic improvement

[Linear cap](crossing-linear-cap.md) improves the fourth-power dependence on a comparison density cap $C\ge1$ to the sharp coefficient $C$ at integer caps. It retains two sparse slots, squares out the other two and bounds an averaged column Gram kernel. There is also a direct proof under just (H) and an upper box condition at $C>0$. It gives
$$
     \mathbb E_s b(g\overline{f_s})\le
                   \min(C,C^4)\min\{b(f),b(g)\}+o(1).
$$
Here $b$ itself is the alternating box fourth power. No quantitative speed in the error is inferred from qualitative (H). At any given proposed coefficient it suffices to check (H) and the bounded partition tests of §6 there.

## 3. Which points are synchronized

* [Opposite profiles](opposite-profiles.md), §§12.879–881. For two independent actual cells, requiring the six other pairs between different parts to be occupied is an off-diagonal problem. Two choices of conditioning let a single spectral bound control each replacement. Separated spectral scales in (5) give positive counts for every fixed number of roles, using the earlier [main term](six-at-density.md). A quadratic-sign example separates this sufficient test from two previous tests. General six-cross existence on distinct roles is left open.
* [Three root tests](three-root-tests.md), §§12.882–883. At each actual entry form three square boards of candidate pairs. Vanishing six-cross density would force nine negative residual correlations simultaneously at typical roots. Actual witnesses are counted on the diagonal of these same boards by (8), with weights 12 per Pasch and 2 per seven-point set. Subcubic witness counts do not imply vanishing six-cross density.
* [Rooted triangle chains](rooted-triangle-chains.md), §§12.884–885. From any list of $\Omega(n^3)$ flags obtain $\Omega(n^{h+2})$ chains at each fixed length $h$, retaining all $h^2$ indicated flags in the list. At subcubic witness count two reverse arm positions and the upper triangle of opposite positions can be required absent. The last row collision may be removed under the additional repeated-rectangle bound. The deduction of that bound for $O(n^2)$ witnesses depends separately on [ordinary scarcity](ordinary-scarcity.md) and its inputs.
* [Balanced packing](triangle-chain-packings.md), §12.886. Packing flags disjointly instead of having one capacity per position gives a different conclusion. Joint positions can be made asymptotically uniform against any prescribed $\exp(o(n^3))$ profiles in a fixed number of passes. In general even sixteen such scalar tests can preclude (H) on dense links, by [coverage loss §5](triangle-cube-loss.md).

## 4. Local checks and next test

* [Opposite profiles](code/check_codex_opposite_profiles.py) checked 4,260 conditionings, 120 direct integrals, 780 head bounds and 5,700 product tails numerically.
* [Chains](code/check_codex_triangle_chains.py) checked 45 boards, 52,892 literal four-sets, 333,837 face assignments, 11,520 chain descriptions and 196,952 ordered position loads, plus the sign identities.
* [Cubes](code/check_codex_triangle_cubes.py) checked 7,550 chains on eight small hosts, 159,336 forward and 79,668 reverse projected triples and 24,734 composed entries. Dropping the inverse in the control changed 6,933 matching comparisons. It also checks the moment estimates on three faces and a grid phase calculation. This uses toy greedy families, not a verification of asymptotic rounding.
* [Linear cap](code/check_codex_linear_cap.py) checked 150 mixed-slot and partition trials and 45 sharp label tests numerically.

One unresolved test is whether **exact** absence of every opposite hit at every root is compatible with the joint forward and reverse matching constraints. An estimate invariant under deleting $o(n^3)$ exceptional flags cannot on its own distinguish the circle examples from this zero hypothesis. The recovery identity retains the actual matching on its domain, but omitting even a very small fixed fraction can discard the only witness.
