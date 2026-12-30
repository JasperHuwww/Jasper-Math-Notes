# p1085. Four weights, opposite tails and a cubic crossing inequality

After [the annular checkpoint](HANDOFF-annuli-2026-12-27.md).
**The original $O(n^2 L^6)$ weighted upper bound is open.**
All work here is local. No new ProofMesh operation. Distinguish
the old certified quadrangles, the weighted strip comparison,
the annular witnesses and the new three-column witnesses.

## 1. New upper bounds

* [The four-weight comparison](quadrangle-four-weights.md)
  uses reciprocal costs in the arrangement partition. For
  $I=nw$, $K_0=w^3/n$ it gives
  $Q^2\ll w^6(2Y'_1+o(n^2))$ for the original selected convex
  weight after deletions. The crossing sum $Y'_1$ uses all four
  endpoint factors $g'_x=\min(1,w/D_x)$, with $D_x$ frozen
  as in the original pruned gap graph. If **either** weighted
  completing multiplicity is at most $s$, the cost is
  $O(n^2 K_0 s)$. Thus both must be $\gg K_0$ in the remaining
  case. One can use $Y'_1\ll n^2K_0 R$ with cap $R$.
  There is no diagonal weight inserted into the signed squares.
* For annular arcs, use $g_x=\min(1,w/d_x)$ with original
  selected degrees. The weighted connector first moment is
  $O(n^2 K_0 t)$. The individual plane-label second moment is
  $O(n^2 K_0 t^{5/2})$. Any site-dependent forbidden
  plane relation of Euclidean operator norm $\le r$ contributes
  at most $O(r n^2 K_0 t^{5/2})$. The annular rank proof needs
  no recombination and keeps **all** four original distances
  in $[t,2t)$.
* [Cutting transfer](quadrangle-cutting-transfer.md), conditional
  on [Chan and Zheng, arXiv:2612.08300v1, Thm. 1.1](https://arxiv.org/pdf/2612.08300).
  The full proof of this preprint has not been independently
  checked here. From the cutting bound $O_\epsilon(N^{13/9+\epsilon})$
  derive the rich-lens degree tail
  $O_\epsilon(N+N^{13/9+\epsilon} k^{-4/3})$ by the
  [Ezra et al. cell argument](https://arxiv.org/pdf/2012.04204#page=8)
  and a direct derivative argument on the partition wall.
  The transfer gives $R=n^{1/3+\delta}w^{-3/4}$, and for
  lengths about $wX$, multiplicity in that class at most
  $R X^{-13/12}$ after small deletions.
* [Two-end tail](quadrangle-two-end-tail.md), same preprint
  input. After $o(I)$ gap deletions the **original** weight on
  ordered opposite pairs of total remaining weight at least
  $n^{607/1554+\eta}$ each is $o(n^2)$ for any fixed $\eta>0$.
  Applies to either opposite pair. Each second gap contributes
  at most $2R\min(Z(b),Z'(q))$, which permits the bipartite
  crossing bound integrated over thresholds. The independent
  audit found the last improvement in §5 by using that same
  bound within visits, conditioned on the degree at $a$.
  Use §5, which supersedes both $29/74$ and $420/1073$.

## 2. Annular ranges

[Extended scales](quadrangle-extended-scales.md). For every
$t_0\le t\le T$ the four-weight lower bound $\gg w^6t^2$
holds with noncyclic points, exact eight zeros and an actual
single transverse crossing. For $t\le cK_0^2$ additionally
require rank four and exclude relations as above with norm
$\le c'K_0/\sqrt t$. The two choices of $T$ are

* $n^{1/39-\epsilon}K_0^{43/39}$ with Ezra et al. alone,
  including $K_0^\beta$ for any fixed $\beta<18/13$
  and sufficiently small $\epsilon$.
* $n^{1/19-\epsilon}K_0^{59/57}$ with the new cutting input,
  including $K_0^\beta$ for any fixed $\beta<104/57$
  and sufficiently small $\epsilon$.

Count medium carriers directly by pairs. Use the different-label
argument only above the square root of the maximum part size,
up to slack. Remove all extra incidences including endpoint
contacts in one weighted point-line calculation after inversion
around the shared vertex. No full mark degree cutoff is needed.
The separate audit verified this extension and the two-end bound
through its original §4.

## 3. New three-column argument and review priority

[Three columns](quadrangle-three-columns.md). Please check
this latest step independently. Use the cutting input for the
application. Delete the entire rich-carrier matching at cost
$I/2$ on the **original gaps**. Enough survive even if no
occurrence has both neighboring gaps left. In an arbitrary
dense subfamily of these cleaned gaps, bipartition the marks
and discard small multiplicities. Write
$D_{ab}=\sum_p g_p m_{ap}m_{bp}$ for the new path count,
$H_*=\sum_{ab} g_a^2 g_b^2 D_{ab}^3$. For three fixed
columns sample three independent stars with masses $g_a^2$
per copy triple centered at $a$. Unless rows repeat, the
independent crossing parity of $K_{3,3}$ forces a charged
rectangle. After absolute errors, if $X^{(4)}_{ab}$ counts
full-rank crossed rectangles at these rows with column
weights $g_pg_q$, we obtain
$$
 \sum_{a,b} g_a^2g_b^2 D_{ab}X^{(4)}_{ab}
 \gg H_*\gg w^6 wK_0 .
$$
Squaring the row weights is deliberate. It permits the
maximum comparison after the absolute geometric errors are
paid using one power at each vertex. The weaker conclusion
$\sum g_ag_b X^{(4)}_{ab}\gg w^6 K_0/R$ loses a factor in
the large-codegree case. All witnesses here use actual
original gaps, unlike the short matching sublist proof.
This is a new necessary condition, not a transfer of the
old diagonal denominator.

## 4. Local checks and next problem

[Exact powers](check_four_weights.py) verifies the two scale
tables, all three tail thresholds and 600 finite samples.
[Parity tests](check_three_columns.py) gave 768,006 odd
straight-line drawings and 160 weighted cubic tests including
20 where the repeated-index allowance would not suffice.
The annular, visit and strip scripts also passed.
[Lean four weights](review-lean/P1085FourWeights.lean)
checks reciprocal_square, rectangular_relation and
cyclic_endpoint_charge. [Lean three stars](review-lean/P1085ThreeStars.lean)
checks three_star_averaging given the pointwise bad-pair cover.
Local Lean 4.36.0 and Mathlib reported only propext,
Classical.choice and Quot.sound. These checks do not formalize
the topological, incidence or asymptotic arguments.

**Main unresolved issue.** Bound the mass of dispersed
different plane labels at actual crossings. At scale one it
would suffice to show $Y'_1=o(w^6)$ after admissible deletions.
For the three-column route put $T_{ab}=g_ag_bD_{ab}$.
If $T_{ab}$ exceeds a large multiple of $wK_0$, the extra
factor in (5) could be important. Determine whether the
high pairs can pay a constant fraction of $H_*$ after every
dense restriction, simultaneously with the analogous condition
on the other shore. A covering bound forcing $\gg w^6$
crossed rectangles on arbitrary dense subgraphs would remove
the $K_0/R$ loss but would still require an upper estimate.
The underlying finite question is how much total rectangle
weight must hit all embedded $K_{3,3}$ copies. A direct use
of [Corsten and Tran, Theorem 3.1 and (3.1)](https://arxiv.org/pdf/1707.03788#page=14)
in the simple balanced case of density $d$ on sides of size
$s$ gives a subrectangle degree bound of order $s^2d^4$
for a family of order $s^6d^9$, hence only $s^4d^5$
covered rectangles. The desired scale here would be $s^4d^4$.
No stronger application of that theorem is claimed.
