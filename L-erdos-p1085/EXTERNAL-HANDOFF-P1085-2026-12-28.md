# Erdős 1085 research handoff · 28 December 2026

**Open problem.** The current result is a conditional weighted upper
bound in a planar branch of a three-dimensional unit-distance problem.
Its contrapositive forces two simultaneous strict circular orders
with many common opposite circles. The outstanding step is to bound
the mass of configurations that pass this test. The derivations are
research manuscripts. Only finite component lemmas have been checked
in Lean.

## 1. Which problem is being attacked?

The three-dimensional target under study starts with $n$ points,
directed selected unit-distance edges, outdegree at most $d_0$,
row codegrees at most $3\sqrt{d_0}$ and $e>nd_0/163840$ edges.
With $L=\max(1,\log\log n)$, the desired bound is
$e d_0^2\ll n^2 L^3$. For the actual slack
$|x-y|^2-1$, a rank-four restriction leads to the following planar
problem. A separate rank-five case remains. No conclusion here
settles that case.

Take at most $n$ distinct points and $n$ distinct true circles in
the plane. On each circle cyclically list its **selected** incident
points. Other incidences may exist. Let $I$ be the sum of list
lengths. The planar target is $I=O(n^{4/3}L)$. This branch is
substantial even under the three-dimensional row condition.
Scaling the entire drawing to make all radii less than one, a circle
with center $c$ and radius $r$ can be represented by the unit-sphere
center $(c,\sqrt{1-r^2})$ above the plane. Two distinct circles
share at most two points.

Work along a hypothetical excess sequence. Use
$$
 w=I/n,\qquad k=w^3/n,\qquad k/L^3\longrightarrow\infty,\qquad
 X=n^{1/9}k^{-11/9},\quad w=X^3 k^4,\quad n=X^9 k^{11}.
$$
The published point-circle bound gives $X\gtrsim 1$. The original
small-gap construction has total weight $\gtrsim w^6=n^2 k^2$.
An upper bound $O(n^2 L^6)$ on a surviving positive fraction would
contradict excess. All counts below are along this sequence.

## 2. Objects, normalization and exclusions

A **physical gap** is one actual short arc between consecutive
selected marks on one original list. Different supporting circles
give different copies even with the same endpoints. After erasing
copies, never join the new neighbors. In the first pruned graph
let $\mu_{ap}$ be copy multiplicity, $D_p=\sum_a\mu_{ap}$ and
$\gamma_p=\min(1,w/D_p)$ for $D_p>0$, zero otherwise. The positive
multiplicities lie between $\lceil\alpha k\rceil$ and
$R_*=\lceil n^{1/8}\rceil$. Put
$$
 W_{ab}=\sum_p\gamma_p\mu_{ap}\mu_{pb},\qquad U=\epsilon wk .
$$
Choose small fixed constants in the order of the proofs. **Freeze**
these values, the good marks and the original two-step balls. Later
current multiplicities $m_{ap}$ may be capped at $R\asymp Xk$.

A record is $a,C,p,D,b,G,q,E,a$ on four distinct planar marks
and four actual gap copies, with only the prescribed eight
incidences among them. The marks are neither collinear nor
concyclic, and the four-by-four matrix of true circle slacks
$|x-c|^2-r^2$ has rank four. At the good intermediate $p$,
inversion about $p$ must put the images of $a,b$ on a line
with fewer than $U/(4R_*^2)$ points of the original punctured
two-step ball. See [the full definition](rank-four-quadrangles.md).
The first path must be eligible. Some arguments select both paths
eligible. On $W_{ab}\ge U$ the record price is
$$
       Q=\frac{U\gamma_p\gamma_q}{W_{ab}},\qquad
       \text{load per physical gap } O(\lambda),\quad
       \lambda=w^2 k .
$$
The unrestricted active product costs at most $2UIw$.
The auxiliary four-factor weight $Y=\gamma_a\gamma_b\gamma_p\gamma_q$
on active vertices is different. A raw crossing count in $Y$
does not automatically transfer to $Q$.

## 3. Main result and where the obstruction begins

[Projected pairs](quadrangle-projected-pairs.md) selects
$\gtrsim w^6$ in $Q$ with an ordered pair of opposite supporting
circles $P,K$ intersecting transversely at two sites $z,z'$.
One gap contains $z$. The other either contains $z$ too, or
its horizontal projection contains a specified endpoint of
the first gap in one fixed frame. This gives at most six gap
assignments per ordered pair. Actual crossings of the two gaps
are not required. The remaining two sides are called connectors.
The price per pole pair is $O(R^2)$. The cleaning in
[signed poles](quadrangle-signed-poles.md) and
[double separation](quadrangle-double-separation.md) keeps a fixed
positive fraction. Both sites are unmarked and avoid their own
connectors.

Test **any subfamily** of these cleaned records. A witness of
size $r$ consists of distinct fixed circles $P_1,P_2$ and $r$
different common opposite circles $K_i$. Each $(P_j,K_i)$ has
its own record from the test. On each $P_j$ a single interval
contains all first sites and no partners. Each $K_i$ cuts the
interval once, with a common direction of passage. Thus its disk
strictly separates the first sites earlier and later in the
order. The two orders may differ. All $4r$ sites are distinct,
all connectors are distinct, and the complete incidence relation
on the union of the recorded marks, sites and circles is exactly
the prescribed union. **Ordinary endpoints on the same pole may
repeat.** A projected gap on a fixed pole may be remote from
its first site.

Write $B_0=X^{1/4} k^{1/2}=n^{1/36} k^{7/36}$.
The main quantitative result, [joint restoration §6](quadrangle-joint-restoration.md),
is that absence of a witness of size at least $r$ implies
$$
 Q_0\ll n^2\left[1+(r/B_0)^{2/5}
       +\left(\frac{r^{11/7}\min(R,r)^{12/7}}
                     {B_0R^2}\right)^{2/5}\right].
$$
In particular absence at $r\asymp B_0 L^{15}$ gives the desired
upper scale on this subfamily. Conversely, mass $\gtrsim w^6$
forces at least a constant times
$$
 \min\{X^{1/4}k^{11/2},
       \max(X^{15/44}k^{81/22},X^{63/92}k^{105/46})\}
       \gtrsim n^{1/36}
$$
joint indices. With **all** endpoints distinct, §7 gives only
$\gtrsim k^4/X^3$ at this mass when that ratio grows.

### Proof map

1. Divide the tested mass $T=n^2 d$ by a pair cap $A\asymp R^2$,
   obtaining $M=T/A$. Put this mass at first sites on both poles.
   The weighted lens estimate discards records having a joining
   arc of mass at most $\delta M^2/n^3$ on each pole. Orient toward
   a remaining long end. Split only that shore into $O(n^3/M)$
   intervals of this mass. A first site in its block has its
   partner outside. A block is defined by site mass, not by an
   assertion that the corresponding gap contains that site.
2. With block-to-circle matrix $F$ of divided weights,
   $\mathcal E=\|FF^t\|_F^2=\|F^tF\|_F^2\gtrsim M^6/n^8$.
   At either shore the matrix of bad wedges has entry sum
   $O(MH)$ and maximum $O(\lambda/A)$, with
   $H\asymp X^{7/2}k^4$ the full degree cutoff. This uses the
   two possible intersections of the nonshared poles. Cauchy
   against the actual square gives failure probability
   $O((B_0d^{5/2})^{-1})$. Sample conditional on two good blocks.
   At this point the connectors have yet to be restored.
3. Peel the tested connector fibers at doubling thresholds $s$.
   A layer has pair cap $O(sR)$ and a pool in the preceding
   core with at least $s$ choices in either connector conditional
   on the other. On $N$ selected indices, a specified connector
   can be available in a fixed role on at most four indices.
   It meets the fixed pole at most twice and at each contact has
   only two original neighbors. Its marginal probability is at most
   $4/(Ns)$. Coloring marks on the two fixed poles and applying
   the weighted point-circle estimate gives joint recovery of
   $\gtrsim\min(N,N^{7/11}s^{2/11})$ indices.
   The thin bottom residue uses a direct full-record sampling
   proof. The remaining layer bounds sum geometrically.

## 4. Separate result on actual gap crossings

[Reverse moment](quadrangle-reverse-moment.md) gives normalized
actual crossings of total price $\gtrsim w^6/X$. Its stronger
version includes a reverse codegree factor. [Crossed blocks](quadrangle-crossed-blocks.md)
gives $\gtrsim k^4$ joint actual crossed records in a block of
$O(k^4)$ original positions, both paths eligible.
[Four turns](quadrangle-four-turns.md) raises this to $Xk^4$
for $k\ge C n^{5/298}$ if one eligible path in some orientation
suffices. This last result extracts the support using $Y$.
At smaller $k$ the remaining alternative has all four turns
forbidden and high bad-path codegrees on both diagonals.
It cannot be counted as certified original weight.

The [two-sided example](quadrangle-two-sided-obstruction.md)
shows why a local drawing alone is insufficient for a constant
normalized transfer. It uses a separate circle for each gap,
violating the global support budget.

## 5. Questions for the next researcher

The priority is an upper bound using **reuse of the same original
lists**. A large ordered witness by itself need not be impossible.
For fixed $P,K$ and one of the bounded anchor assignments, let
$uv,st$ be the two connector pairs. Bound the total of
$$
          (U\gamma_p\gamma_q/W_{ab})\, m_{uv}m_{st}
$$
over the active projected assignments, or just their actual
certified subfamily. Small individual prices $\le L^6$ are easy.
The [near-lens estimate](quadrangle-near-lenses.md) handles
simultaneously near contacts on both poles. The residual problem
has large price and at least one remote site. A useful intermediate
target is to control repeated ordinary anchors in the two ordered
blocks when $X\gg k^{4/3}$. At $T\asymp w^6$ the naive average
common-column mass for two left blocks is $n/X^8$ in divided
units. A single physical gap can cost $X^4k^7$. A direct comparison
fails in exactly this sparse regime.

## 6. Evidence and limits

The main external inputs are [Janzer, Janzer, Methuku and Tardos,
Corollaries 1.11 and 1.12](https://arxiv.org/pdf/2411.07188#page=4)
and standard point-line incidence estimates. The stronger cutting
preprint discussed in supplementary notes is unnecessary here.
The peeling and four-turn arguments incorporate contributions
from an independent research and review session.

Lean 4.36.0 with Mathlib checked the five finite declarations in
[P1085Double](review-lean/P1085Double.lean) and the three in
[P1085FourTurns](review-lean/P1085FourTurns.lean), using only
propext, Classical.choice and Quot.sound. The first file checks
the square identity, an exceptional-matrix bound, a repeated-pole
bound, the conditional selection step and the connector atom.
The second checks two local budget inequalities and the adjacent
turn charge. The geometry and the asymptotic proof remain on paper.
The [finite checks](check_double_separation.py) use standard
Python 3.9 or later and deterministic seed 10851228.
The accompanying archive contains selected manuscripts and checks.
Earlier work referenced only in passing may be outside the archive.
