# A sum of squares forcing opposite meetings

Local manuscript continuing [the convex selection](quadrangle-convex-paths.md).
All gaps in this argument are genuine. This comparison bypasses
separate upper bounds on the two nonmeeting classes in that note.
The remaining estimate concerns high completion multiplicity at
**actual** contacts. The comparison does not yet bound it.

## 1. A weighted strip inequality [PROOF]

Use finitely many planar marks with pairwise distinct horizontal
coordinates. There are two types of vertices in a bipartite graph.

* A row is a mark $a$ with a tag $+$ or $-$. All its incident arcs
  lead right for $+$ and left for $-$.
* A column is a mark $p$. Each arc from row $a$ to column $p$
  is the graph of a continuous function on the closed interval
  between their horizontal coordinates, with the specified endpoints.

Allow a mark to be used in both roles. There are no loops at a mark,
and two copies of the same mark with different tags have no common
neighbor. Use any nonnegative arc weights $u_e$, parallel arcs
allowed, and put $m_{ap}=\sum_{e:ap} u_e$. All row subscripts
include the tag. Put
$$
 Z_{ab}=\sum_p m_{ap}m_{bp}\qquad (a\text{ tagged }+,\ b\text{ tagged }-).
$$
A rectangle is an **ordered** choice of distinct rows $a,b$,
distinct columns $p,q$, and one arc in each of the four positions
$ap,aq,bp,bq$. Its physical marks are all distinct. Its weight is
the product of the four arc weights. Write $X$ for the weight of
rectangles in which at least one pair of opposite closed arcs meets.
Define
$$
 E_c=\sum_p\left(\sum_a m_{ap}^2\right)^2,\qquad
 E_r=\sum_a\left(\sum_p m_{ap}^2\right)^2 .
$$
Then
$$
 \boxed{\displaystyle
 \sum_{a:+,\ b:-} Z_{ab}^2 \le X+ (E_c+E_r)/2 .} \tag{1}
$$
In particular the rectangles on the right can use two rows of
the **same** tag. They need not belong to the convex family.

### Signs on the two-step paths

For each pair of rows with common column $p$, define a sign $S_{ab}(p)$
using the two chosen arcs there. For opposite tags it is $+1$.
For equal tags look at the row nearer to $p$ in horizontal coordinate.
Evaluate the arc from the farther row at the nearer row's horizontal
coordinate and take the sign of its height minus that row's height.
Use $+1$ for zero. For each pair of columns with common row $a$
define $T_{pq}(a)$ by the same height comparison at the nearer
column, using the arc from $a$ to the farther column. Both columns
are on the same side of that row. Every sign uses only two arcs.

For any rectangle without opposite meetings,
$$
 S_{ab}(p)S_{ab}(q)=-T_{pq}(a)T_{pq}(b). \tag{2}
$$
To check equal tags, reflect horizontally if necessary and order the
coordinates $a<b<p<q$ (inequalities here refer to horizontal
coordinates). On $[x_b,x_p]$, the height difference of arcs $ap,bq$
has signs $S_{ab}(p)$ and $-T_{pq}(b)$ at the two ends. The difference
of arcs $aq,bp$ has signs $S_{ab}(q)$ and $T_{pq}(a)$. Neither
difference can vanish, so their respective signs agree at both
ends. Multiplication proves (2). For opposite tags take
$a<p<q<b$. On $[x_p,x_q]$ the difference of arcs $aq,bp$ has
signs $T_{pq}(a)$ and $-T_{pq}(b)$ at the ends. This proves (2)
since both $S$ signs are positive. All ties at the comparisons
already yield an opposite meeting at an endpoint. This proof allows
tangencies, repeated intersections, and meetings of adjacent arcs.

In every rectangle, therefore,
$$
 2\,\mathbf1_{\mathrm{opposite\ meeting}}
 \ge S_{ab}(p) S_{ab}(q)+T_{pq}(a)T_{pq}(b).
$$

### Summation

For distinct rows let $B_{ab}$ be the signed sum of the two-arc
products $u_{ap}u_{bp} S_{ab}(p)$ over all common columns and
arc choices. Define $C_{pq}$ for distinct columns analogously
using $T$. When expanding the two squares, removing repeated columns
from the first and repeated rows from the second costs at most
$E_c,E_r$ respectively. For instance the repeated-column part
is bounded by $\sum_{a\ne b,p}m_{ap}^2m_{bp}^2$. Thus
$$
 2X\ge\sum_{a\ne b}B_{ab}^2+\sum_{p\ne q} C_{pq}^2-E_c-E_r.
 \tag{3}
$$
For each mixed pair $B_{ab}=Z_{ab}$ and the sum includes both
orders. This gives (1). In particular no regularity, independence
of different circles, or lower bound on three-way common neighbors
enters the inequality.

## 2. Application with the frozen quadrangle weights [PROOF]

Use the original $D_x,\gamma_x,\mu_{xy},W_{ab},U$ and
$w=I/n$ of [the full-rank lower bound](rank-four-quadrangles.md).
Take the convex subfamily and permit any additional deletions.
Let $m^0_{ap}$ count surviving monotone gap copies from the tagged
row to the column. It suffices to include the sides occurring in
the selected family in their endpoint and intermediate roles.
Alternatively include every horizontally monotone surviving gap
in both roles. Give each copy weight $\sqrt{\gamma_p}$, so
$m_{ap}=\sqrt{\gamma_p}m^0_{ap}$. In the mixed case $Z_{ab}$
counts the left-to-right two-step paths, with the original factor
$\gamma_p$.

Let $Q$ denote the actual selected full-rank weight, with $a$ left,
$b$ right and $x_p<x_q$. Then
$$
 Q\le \sum_{a:+,\ b:-:\ W_{ab}\ge U}
    \frac{U}{W_{ab}} Z_{ab}^2
 \le \sum_{a:+,\ b:-}Z_{ab}^2. \tag{4}
$$
The first bound drops tests and the restriction on the order of
the intermediates. The second uses only the original threshold.
The sum of squares in (3) is taken **after** this step. Inserting
$U/W_{ab}$ into the $T$ square would not in general be valid.

The two error terms are small. Remove vertices with original degree
above $n^{1/2}$ at a cost of $o(I)$ genuine gap copies and use
$\sum D_x^2\ll n^{19/11}\log^{4/11}(2n)$ on the remaining vertices
by [the degree estimate](quadrangle-orders.md). Then
$$
 E_c+E_r\le 2 R^2\sum_{x:D_x\le n^{1/2}}D_x^2
 \ll n^{87/44}\log^{4/11}(2n)=o(n^2). \tag{5}
$$
Here $R=\lceil n^{1/8}\rceil$, $m^0_{ap}\le R$ and the tags
partition incident copies in the row role. Only one tag at any
fixed row mark can occur for a given column. The degree estimate
uses the planar incidence bound of
[Ezra, Raz, Sharir and Zahl, Theorem 1 and §5.1](https://arxiv.org/pdf/2012.04204).

## 3. Fixed opposite circles and the remaining sum

For each ordered pair of meeting gap copies $e=ap$, $f=bq$ in
the row-to-column roles, with all four marks distinct, use
$$
 P(e,f)=\gamma_p\gamma_q m^0_{aq}m^0_{bp}.
$$
The last two factors must respect the same row tags. Put
$Y=\sum_{e,f} P(e,f)$ over these ordered pairs. Then (1)–(5) give
$$
 Q\le X+o(n^2)\le 2Y+o(n^2). \tag{6}
$$
Indeed the two choices of opposite positions give identical sums
by interchanging columns. The cost uses only the two completion
multiplicities and no full-rank test. Two different gaps on one
supporting circle have disjoint interiors and can only meet at a
shared mark, excluded here. Two distinct supporting circles have
at most two common points, each in at most two closed gaps on
each circle, with at most two row-role orientations per gap.
Thus at most $32n^2$ ordered pairs enter $Y$. The part with
$P(e,f)\le L^6$ already costs $O(n^2L^6)$, where
$L=\max(1,\log\log n)$.

This proves a global reduction. Even if the original selected
quadrangles have mostly nested triangles, they force real meetings
elsewhere in the same gap system. The present obstruction is
$$
 \sum_{e,f:\ P(e,f)>L^6} P(e,f).
$$
The weight here is **raw**. It lacks the original diagonal
denominator and can include same-tag pairs, noneligible paths,
and degenerate ranks. Neither the $32n^2$ count nor (3) alone
bounds this last sum by $O(n^2L^6)$. A proof of $o(w^6)$ for it
after allowed deletions would contradict the convex lower bound.

## 4. Only single transverse crossings are needed [PROOF]

This and the direct lower bound in §5 incorporate observations
from the independent audit. In the equal-tag case denote the four
signs $S_{ab}(p),S_{ab}(q),T_{pq}(a),T_{pq}(b)$ by $A,B,C,D$.
The right side of the pointwise inequality is positive only if
$AB=CD=1$. If no comparison is zero, $AD=BC$. Thus exactly one
of the two sign-change tests $AD=1$ for $ap,bq$ and $BC=-1$ for
$aq,bp$ succeeds. For mixed tags the same conclusion for the
single overlapping pair follows from $T_{pq}(a)T_{pq}(b)=1$.
A zero comparison is itself a meeting at an endpoint.

The estimate therefore holds with $X$ restricted to rectangles
with an endpoint meeting or a strict sign change on the common
interval of two opposite arcs. The latter requires just a single
transverse interior crossing of those two gaps for circles, assuming
no endpoint meetings. Two different circles have at most two
intersections. At a tangency the sign cannot change and the circles
have no other intersection. Each transverse contact reverses the
sign. In particular double intersections need not be charged.

For endpoint events take the degree cutoff in §2 on the **full**
geometric incidence degree $d_x$ instead of $D_x$, with the same
$o(I)$ cost and second-moment bound up to constants. At a mark
$x$ at most $O(d_x)$ oriented gap copies end and $O(d_x)$ pass
through, including unmarked incidences on the latter circles.
Each pair contributes at most $R^2$ to $Y$. Consequently the
endpoint cost is
$$
 O\left(R^2\sum_{x:d_x\le n^{1/2}}d_x^2\right)=o(n^2).
$$
We can replace $Y$ in (6) by $Y_1$, its restriction to a single
transverse interior crossing of the two indicated gaps. We do not
require those circles to have only one intersection on their full
circumferences.

## 5. Direct necessity of the crossing sum [PROOF]

The demand $Y_1\gtrsim w^6$ can also be proved directly in the
excess range. Start with the original pruned multiplicities.
Take **all** remaining horizontally monotone gaps in both roles
after the full degree cutoff and any further $o(I)$ deletions.
Let $N_p$ count the original marked occurrences at $p$ with
both adjacent gaps still present and horizontally monotone.
There are at most two extremum-containing gaps per circle and
each lost gap affects at most two occurrences, so
$\sum N_p\gg I$. Each paired occurrence supplies one left gap
and one right gap at $p$. Hence
$$
 \sum_{a:+,\ b:-} Z_{ab}\ge\sum_p\gamma_p N_p^2
 \ge\frac{(\sum_p N_p)^2}{\sum_{p:N_p>0}\gamma_p^{-1}}\gg Iw
$$
since the last denominator is at most $n+2I/w$. The original
two-step support has size $O(n^2/w^2)$, so
$\sum Z_{ab}^2\gg w^6$. Apply (1), (5) and §4.
This gives the same necessary crossing problem without requiring
eligibility, slack rank, or the convex selection. For the direct
comparison to the selected quadrangle weight use (4).

## 6. Local verification

[Lean file](review-lean/P1085Strip.lean). The declarations
`P1085Review.strip_equal` and `P1085Review.strip_mixed` verify the
sign relation on a strip without opposite meetings, taking the
continuous height differences as input. `P1085Review.strip_squares`
verifies (3) on finite real arrays after aggregating the choices
of parallel arcs. It takes the distinct-index inequality and
pointwise coefficient bounds as hypotheses. All three passed local
Lean 4.36.0 with Mathlib using only propext, Classical.choice and
Quot.sound. The implementation of the geometric array inputs and
the asymptotic bounds are paper arguments.
