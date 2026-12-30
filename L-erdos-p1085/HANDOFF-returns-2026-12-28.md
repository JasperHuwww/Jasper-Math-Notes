# P1085. Returning to a common terminal circle

**The unrestricted weighted upper bound remains open.**
Continuation of [two orders](HANDOFF-two-orders-2026-12-27.md).
Local work only. Earlier ProofMesh #20077 concerns an older
model. No new remote action in this phase.

## 1. Read first

[Return bound](quadrangle-return-bound.md) gives the newest
upper reduction on the original certified measure, with **no
crossing assumption on the initial quadrangle**. Keep
$I=nw$, $k=w^3/n$, $L=\max(1,\log\log n)$, $k/L^3\to\infty$,
$P=n^{1/3}$ and $R\asymp P^{1/3}k^{-2/9}$. Write $X=R/k$.
Useful identities are
$$
      X\gg1,\qquad w\asymp X^3 k^4,\qquad
      n\asymp X^9 k^{11},\qquad \lambda=w^2 k .
$$
Original roots $a,p,b,q$ on $C,D,G,E$ in order have
weight $U\gamma_p\gamma_q/W_{ab}$ with all data frozen
as in [the starting proof](rank-four-quadrangles.md).
We seek $O(n^2 L^6)$ against a lower bound $\gg w^6=n^2 k^2$.
The auxiliary four-factor count instead uses $g$ from
[the common preparation](quadrangle-induced-trees.md#4-a-single-surviving-family-for-the-original-measure).
A lower bound in that count on actual crossings has not been
transferred to original crossings in general. No such transfer
is needed for the following result.

For each fixed small $\delta$ delete at most $\delta I$
original gaps. Take any family $\mathcal Q$ of remaining
original roots and prescribe for each root any quarter-list
on its actual opposite circle $G$. Continue at a fresh gap
there by a crossed full-rank event on $G,F$ with its two
new connectors, keeping the induced incidences. At fixed
initial physical gap $h=ap$ and terminal circle $F$, let
$\nu(h,F)$ be the maximum matching of original triples
$\{D,G,E\}$ admitting such a continuation. Then
$$
 Q_0(\mathcal Q)\ll_\delta (wk^2)^{-1}
                  \sum_{h,F}\nu(h,F).
$$
Every remaining root gives continuation weight
$\gg_\delta w^3 k$. At fixed $h,F$ any one specified
member of a triple costs $O_\delta(wR^3)$ in product
weight. The average with denominator $I n$ must therefore
be $\gg_\delta k^4$ in the excess regime, even for adverse
interval choices. An upper estimate $O(k^2L^6)$ would
suffice for fixed $\delta$, or $O(k^2L^5)$ for an $o(I)$
deletion sequence by slow diagonalization. There is no
proof of this matching estimate. The reduction needs the
initial circles to retain whole-list status only. All
individual matching and role deletions are internal to the
continuation proof. The independent collaborator checked
this point and the return inequality.

## 2. New recursion on actual cyclic lists

[Recursive windows](quadrangle-recursive-windows.md) is
the main new structural result. See especially §§2,6,7.
For $mj\le c_0 k$ and $1\le j\le\sqrt k$, set
$b=\lceil C_b X^{4/3}m j^2\rceil=o(w)$. The whole
initial preparation has enough original roots to retain
$\gg w^6$ original weight. Each root opens its four lists.
At an opened list take a fresh gap among at least $1/4$
of the positions in the chosen block or macroscopic interval.
Request either crossing or completing. The remaining
four-factor load is $\gg\lambda/j^3$. The two new adjacent
supports open at depth one less. Crucially, the new opposite
support opens at **unchanged depth**, and one may again
prescribe either role at a fresh gap. Total $m$ attachments.
All ordinary marks, sites and supports have exactly the
specified incidence relation. For a fixed integer $s$,
permitted blocks include choices within $2b$ positions of
any multiple of $1/s$ of a list turn from entry. Turns
are measured by original indices. Every interval of length
at least a prescribed positive fraction of the list works
as well. The constants depend on the fixed permissions.
There is a separate one-role version with all three supports
usable until the total budget is exhausted.

Two mechanisms matter. First retain the endpoint weight
in $M_v(G)=g_v\sum_{y\in G}m_{vy}/R$, take
$r=\xi wk/(R^2 mj^2)$ and sum excess
$(M_v(G)-r)_+/r$ over all distinct marks. Pair
intersections plus Cauchy bound this sum over $G$ at
each $v$ by $4w/(Rr)$. Delete supports above $b/2$ global
excess at small cost. Every other support is safe on every
list in the aggregate. Second, maintain two event families,
one per role. At a level the two tested positions need
live status for that role. The other two positions only
need previous-level membership. Charge the earliest failure
of the two tested statuses, after restricting to a common
failed class. Each surviving block has a positive proportion
with **both** statuses, although the entering gap need
only have its own role. Charging failures at the other
positions would not justify depth renewal.

The independent collaborator and main thread converged on
the per-support maximal counting in [long windows §7](quadrangle-long-windows.md).
The collaborator supplied excess averaging, deletion by
distinct marks, the rotation grouping and the arguments
for simultaneous configurations below. The operator tests
and depth bookkeeping are in the local manuscripts.

## 3. Reuse now follows, even in a joint induced configuration

[Return fans](quadrangle-return-fans.md) uses actual crossings
on **both** steps, so its counts are in a different measure
from §1 here. A fixed starting gap $h$ admits two successive
crossings via many middle circles $G$ ending on one $F$,
with the second departure in a prescribed quarter-list
of $G$. At fixed $h,F$, one can get $\gg k$ joint
histories with distinct sites and private supports after
rechoosing connectors by the last-position test. Some
ordinary marks may be common. See §5. With variable
$h$ in one quarter-list on $C$, §§6–7 give $\gg k^4$
joint histories with **all** additional marks and sites
private, and $\gg k^2$ monotone in both actual cyclic
orders. These need no rechoosing. The product law on each
heavy outer pair has atom bounds $O(k^{-4})$ for outer
marks, $O(k^{-7})$ for middle marks and sites, $O(k^{-8})$
for private supports. Independent sampling and weighted
JJMT control extraneous incidences. Finally §8 gives four
initial circles and $\gg k^4$ common terminal circles,
a joint history for every edge of this complete bipartite
index graph. One can align the orders of $\gg\sqrt k$
columns on all four initial lists. This is not a forbidden
incidence biclique. Edges represent two actual crossings
on different gaps of the middle circle.

## 4. Earlier steps in this phase

* [Location fans](quadrangle-location-fans.md) resolves
  the positive-power location question from the preceding
  handoff by inverting at an opposite endpoint. It also
  gives the restricted $Q_0\ll n^2L^2$ for $k\le n^{1/576}$.
* [Mixed orders](quadrangle-mixed-orders.md) gives an
  unweighted $O(n^2 M^2)$ upper bound for crossed families
  avoiding the two specified mixed interval minors, with
  $M=3r2^{8r}$. Both tests matter.
* [Ordered occurrences](quadrangle-ordered-occurrences.md)
  charges missing grids on any $c\le n$ supports at the
  point-line scale. [Ordered depth](quadrangle-ordered-depth.md)
  keeps those tests on induced attachments including the
  crossing sites. Their order grids are on the residual
  event family before the individual forbidden lists.
* External inputs are the [JJMT incidence and cutting results](https://arxiv.org/pdf/2411.07188#page=4)
  as used in induced extensions and [Fox Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
  for interval minors, with the earlier separation and
  point-line arguments. No Chan–Zheng dependency here.
  The collaborator's parallel normalization ideas are
  [recorded separately](quadrangle-normalized-audit.md)
  and are not dependencies.

## 5. Checks and next investigation

Lean 4.36.0 passed locally on [locations](review-lean/P1085Locations.lean),
[windows](review-lean/P1085Windows.lean) and
[returns](review-lean/P1085Returns.lean), ten finite lemmas
with only propext, Classical.choice and Quot.sound. These
are partial checks. The geometric claims, asymptotics,
external theorems and recursive construction are not
formalized by those files. Independent collaborator
reported successful recompilation too. Local tests
[location fans](check_location_fans.py),
[windows](check_long_windows.py),
[returns](check_return_fans.py) and
[adaptive lists](check_adaptive_lists.py) passed. This
includes 16848 cyclic cases, 113483 rotated targets,
200 fractional excess cases, 30000 weighted histories
and 100000 role-status tests. The latter encountered 66502
irrelevant prior deletions. Please review the new two-status
§7 and the fixed-anchor connector restoration separately.

**Next main direction.** At fixed $h$ and terminal $F$,
do not throw away the three ordered coordinates of matched
histories: the second sites of $D,E$ on $C$ and the new
transverse site on $F$. Try to bound matchings via ordered
covers that keep ties, with the choice of opposite
quarter-list on $G$ made adversarially before counting.
A useful intermediate would be either a power improvement
over $O(wR^3)$ for the cost of a **specified** middle
support across heavy terminal fibers, or a dichotomy
between small $Q_0$ and polynomially many distinct sites
with both connector orders controlled in one original
fiber. The earlier order tests at $h$ alone allow a new
opposite support in every cell. The aim now is to force
the same $F$ throughout. A single induced configuration of
private arms is not itself a contradiction.

**Independent collaborator.** Please test whether the
fixed-$h$ original reduction can retain distinct actual
terminal sites, even when $C,G$ are not required to cross.
The target is a positive power of $k$ distinct sites in a
large triple matching on one $h,F$, or a sharp obstruction.
Use the frozen original weights on step one and the four
factors on step two. The available raw continuation price
given $G,F$ is $O(R^2)$, but at fixed $h,F,z$ the crude
sum over $G$ still loses the full degree at $z$. The
crossed-both-steps argument does not give the same estimate.
