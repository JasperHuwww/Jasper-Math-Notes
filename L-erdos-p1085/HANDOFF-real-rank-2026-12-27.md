# p1085 real incidence cycle, 2026-12-27

Follow-up to [the node snapshot and starting reduction](next-dense-low-codegree.md).
The main target is still open. This cycle is local. No ProofMesh claims,
verification jobs, submissions or new posts. Research note #20077 was
for the preceding grid and digit work. No independent review of the
results in this file has been performed.

## What survives in the excess regime

1. [Rank-four quadrangles](rank-four-quadrangles.md) [LIT + PROOF].
   This is the main result of this cycle. Suppose $I=\tau n^{4/3}L$
   selected incidences on at most $n$ points and $n$ circles, with
   $\tau\to\infty$ and $L=\max(1,\log\log n)$. Put $w=I/n$.
   There are $\Omega(w^6)$ weighted cyclic quadruples of distinct
   points supported on four distinct circles. The four-by-four actual
   slack has rank four, with exactly the cyclic eight zeros. Each
   side is a short consecutive gap on its circle and has endpoint
   multiplicity between $\lceil\alpha w^3/n\rceil$ and
   $\lceil n^{1/8}\rceil$ after pruning. Each used diagonal in the
   two-path construction has $\gg\tau^4 n^{1/12}L^4$ different
   intermediates available. Each gap contributes at most $O(w^5/n)$
   mass. Deleting a small absolute fraction of the $I$ gaps cannot
   destroy the bound.
2. [Switching](rank-four-switching.md) [PROOF]. Edge-disjoint paths
   on the cyclic gap graph can switch at arbitrary marked points and
   still admit a drawing with $O(c^2)$ crossings for $c$ circles.
   This includes omitted points and arbitrary path lengths. Greedy
   packing plus the crossing inequality reduces the support at graph
   distance at most two to $O(n^2/w^2)$ ordered pairs after deleting
   a small fraction of the gaps. The upper multiplicity cutoff comes
   from [Ezra, Raz, Sharir and Zahl, Theorem 1](https://arxiv.org/pdf/2012.04204).
   Inverting at the first intermediate vertex and applying a weighted
   point-line estimate keeps a positive fraction of paths away from
   collinear and concyclic degeneracies. Check the power $R^8$ in
   §3 of the quadrangle note before changing the cutoff $R$.
3. [Stars and conditional minors](rank-five-star-selection.md)
   [LIT + PROOF]. If the largest circular subsets of stars on either
   shore carry positive total incidence fraction, apply
   [Sharir, Sheffer and Zahl, Theorem 1.1](https://arxiv.org/pdf/1208.0053)
   at $q=n^{3/4}$, assign points to the first carrier containing them,
   and assemble the disjoint surviving blocks in one plane. The density
   constant may deteriorate. Otherwise a subgraph carrying at least half
   the edges has vanishing maximum circular fraction in every surviving
   star. The table in §3 identifies the forced singular minors for
   independent arm choices about any prescribed lists of active
   anchors. The probability of any fixed non-forced minor vanishing
   is $o(1)$ uniformly in the anchors. This does not treat the
   conditional law after closing a cycle.

## Two obstructions outside the excess regime

* [Repeated chords](rank-four-repeated-chords.md) [PROOF].
  Balanced, rank four, both orientations satisfy the degree and
  codegree hypotheses. Even total arc length $O(e)$ measured in
  gaps and multiplicity $O(L^A)$ for fixed $A$ yield only $o(e)$
  single-circle arcs. Switching produces a simple graph with
  $(1/2-o(1))e$ edges on these same examples.
* [Lattice paths](rank-four-lattice-paths.md) [PROOF].
  Circle rows and a much smaller point shore can defeat even switched
  paths of bounded average length. The point count already puts this
  family in the elementary range of §4 of the switching note.

Both have $d=o(n^{1/3})$. Neither is a counterexample to the node.
The low-codegree condition alone gives no multiplicity bound in the
circle-row orientation. Any finite planar family of distinct circles
admits the unit lift with these rows.

## Checks

The scalar multilinear probability bound
[P1085Review.star_zero_bound](review-lean/P1085Star.lean) passed
local Lean 4.36.0 and Mathlib with only propext, Classical.choice
and Quot.sound. It assumes the bounds for nonzero linear forms and
an ambient witness. No other theorem in this cycle was kernel checked.

The exact finite [Python tests](check_rank_geometry.py) passed for
480 radii, 7,200 chord transfers, 576 signed-difference classes,
34,731 norm/modulus pairs, 180 conditional anchor patterns and all
251 nonempty square minors of one selected paired basis. These tests
sample identities and do not verify any asymptotic statement.

## Next investigation

Fix two opposite supporting circles $C,C'$ and sum the quadrangle
weights over their pairs of oriented gaps $(a,p)$ and $(b,q)$.
Call the resulting mass $X(C,C')$. Once those two gaps are fixed
the other circles belong to the pencils through $p,b$ and $q,a$.
Each side choice is a marked consecutive arc. Keep the actual weight
$U\gamma_p\gamma_q/W_{ab}$ from §4 and the restriction to eligible
first paths. Study the order of the connectors at both fixed circles
and the recurrence of one connector in other pairs of opposite
circles. The test is whether deleting $o(I)$ gap copies suffices to
bound $\sum_{C,C'}X(C,C')$ by $O(n^2L^6)$, or whether the mass
concentrates on a geometrically describable exceptional family.

This full upper bound would close the planar excess branch. Its
difficulty may be comparable to the planar target, since the total
weight is already $O(w^6)$ by the individual gap bound. Start instead
with the restricted case of opposite circles that are disjoint, and
separately the case where the two connector arcs intersect each other.
Check the effect of deleting gaps on the already certified weights,
without recomputing the normalizing denominators. A bound on raw
cycles without controlling concentration can fail even on four
pencils. No assertion that disjoint or intersecting cases carry
a fixed fraction has been proved.
