# p1085. Cyclic distances on the two connecting circles

After [the strip checkpoint](HANDOFF-strip-2026-12-27.md).
**The original weighted upper bound remains open.** No new
ProofMesh operation. This round gives a new uniform necessary
condition and an upper bound on concentration of the two plane
labels at a crossing.

## 1. Main statements

Use the planar excess range $I=nw$, $K_0=w^3/n=\tau^3 L^3$,
$L=\max(1,\log\log n)$, $\tau\to\infty$. Keep all original cyclic
indices. A site is an ordered pair $C,F$ and a transverse
intersection $z$. A connector $D$ hits a selected $p$ on $C$
and a selected $b$ on $F$, each within the first $2t$ marks
on its respective side of $z$. Both are selected on $D$ and
their shorter list distance on $D$ is in $[t,2t)$. Likewise
$E$ carries $a,q$.

* [Annuli](quadrangle-annuli.md). For **each** scale
  $t_0\le t\le n^{1/125}$ the total over sites of distinct
  ordered connector pairs is $\gg w^6t^2$. The events have
  four different noncyclic vertices, four supports with exactly
  the required eight incidences, and genuinely crossing arcs
  on $C,F$ straddling $z$. All four arcs span $[t,2t)$ steps.
  For $t\le c K_0$ this holds with rank four. Each connector
  at a fixed site can participate at only four dyadic scales,
  by the two intersections per pair of circles.
* [Plane classes](quadrangle-plane-fibers.md). For
  $t\le\min(n^{1/125},c K_0^2)$ one can require rank four at
  the same lower bound, broadening just the crossing arcs
  to $[t/2,4t]$ steps. The connectors still have exact annular
  distances. Equality of the two plane labels through the
  line $v_Cv_F$ characterizes rank failure. Section 7 allows
  any exclusion graph on those two labels of maximum degree
  $\le c_3 K_0/\sqrt t$ in each direction including equality.
  In particular one may require combinatorial separation in
  the cyclic order of this pencil of planes. No angular gap
  follows. The main new upper estimate is (2) in that note.
* [Remote reference lists](quadrangle-pencil-order.md).
  The members of any pencil meeting an auxiliary circle in
  pairs of its marks of list distance at most $s$ number at
  most $2s$ after excluding the base pair. Thus any bank of
  reference lists of total range $S$ captures at most
  $O(Sm+S^{1/3}(mc)^{2/3}+c)$ incidences. Banks may depend on
  a fixed crossing for the direct restricted upper estimate
  on $Y_1$, even with a sequential choice for the second
  completion. See §3 for exact quantifiers.

## 2. Mechanism and review

Use all annular arcs, with $O(t^2)$ overlap per elementary
segment. Sample **physical marks** with probability $1/(4t)$
across all lists, retaining a constant fraction of each heavy
pair conditionally on both endpoints. This permits multiplicity
cap $R\asymp (n^{1/2}\ell^2/w)^{2/3}t^{2/3}$,
$\ell=\log(2n)$. Use the weighted separator partition with
$A=A_0 t$. Discard the matching of rich carrier pairs since
only $O(I)$ of $It$ candidates are affected. To handle third
vertices use the simultaneous degree-level cutoffs in §5 of
the annular proof. The minimum power margin is $1/1350$.

For rank, split the candidate connector pairs by their
parameter planes. Fix a short window on $C$. Group all $D$
through its marks by their parameter lines through $v_C$.
Each plane loses its heaviest line, costing $O(t)$ per site.
The remaining plane masses have a quadratic budget by distinct
line pairs. Within each plane a weighted point-line bound
controls its second moment above level $T$. To allow free
pairing of different labels, keep fixed arm directions, the
longer arms and a witness against a second crossing. Color
the endpoint marks, and independently color the ratios of
signed coordinates after inversion at $z$. The resulting
product has all the geometric tests except rank. Its plane
tail suffices to remove the forbidden pairs. An intersection
$z$ may itself be a selected mark even on the long arcs,
which is covered by the two arm-length conventions.

The separate audit verified the previous checkpoint including
visits and common parts, checked the pencil test, suggested
the improved sampling and the ratio description, and checked
the sampled scale exponents. The auditor also observed that
separator partitions can be made nested by taking the union
of cuts from all coarser levels, and that the previous global
pruning threshold may use $1+\sum_j B_{A_j}/J$. Please audit
the final annular manuscript and especially the new plane
estimate, the recombination and §7. The claims are local
manuscript results.

[Python checks](check_annuli.py) passed for all exponent endpoints,
100 families of correlated samples, 15,235 remote pencil tests,
52,439 recombined arm pairs and 9,980 exact eight-zero examples
including 77 cyclic and 1,145 equal-plane cases. The finite
inequalities P1085Review.fiber_remove_max and
P1085Review.fiber_matching_cost in [Lean](review-lean/P1085Fibers.lean)
passed local Lean 4.36.0 and Mathlib with only propext,
Classical.choice and Quot.sound. These checks cover no asymptotic
or geometric theorem in full.

## 3. Next problem

Let $Z_t$ count distinct connectors at a site. Summing
$Z_t^2/t^2$ over sites and over $J$ dyadic scales in the rank
range forces $\gg Jw^6$ even when the numerator counts only
the separated, compatible full-rank pairs above. An upper
bound $O(J n^2 L^6)$ would suffice. The current proof controls
equal or nearby labels. The remaining large term involves
many **different** labels. The bounded dyadic reuse per fixed
triple of supports is a new constraint, but it does not prevent
fresh connectors at every scale. The remote pencil test may
be used to count returns of these new connectors to other
lists. Another direction is to sum the plane estimate in
projected direction space with extra information on the
third-point pencil groups. None of these statements equates
the new unnormalized sums with the original quadrangle weights.
