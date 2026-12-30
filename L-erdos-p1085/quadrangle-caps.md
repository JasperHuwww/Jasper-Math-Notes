# Straight chords versus actual opposite gaps

Local manuscript about the **genuine** weight from
[the quadrangle construction](rank-four-quadrangles.md). Use the cycle
$a,C,p,D,b,F,q,E,a$ and any further gap deletions. The definitions
of $D_x,\gamma_x,\mu_{xy},W_{ab},w,U$ are frozen before these
deletions. All tests are in the original cyclic orders.

## 1. A local geometric test [PROOF]

For a circle $G$ with at least three original marks write $P(G)$
for their convex hull and $D(G)$ for its closed disk. For two
successive marks $x,y$ let $A_G(x,y)$ be the intersection of
$D(G)$ with the closed half-plane on the **arc side** of their
chord, with the two marks themselves removed. The arc used is
the original one without another mark, even for an unused long gap.
In applications to a surviving side it is a minor arc.

The $A_G$ are disjoint over successive pairs in one direction.
Their union is
$Z_G=D(G)\setminus(\operatorname{int}P(G)\cup\{\text{marks}\})$.
Indeed a ray from any interior point of $P(G)$ first leaves
the polygon at an edge or a vertex. In the first case its portion
from the edge to the circle belongs to that edge's cap. In the
second case no portion remains after removing the vertex.
A cyclic interval of caps is therefore $Z_G$ intersected with an
angular interval about that interior point. This holds even when
the center of the circle lies outside the polygon.

Suppose two opposite **straight chords** cross strictly and the
corresponding closed **arcs** do not meet. Then an endpoint of one
chord belongs to the other cap. Indeed in the absence of all four
endpoint events, each chord can be deformed to its arc within its
closed circular segment while avoiding the two opposite endpoints.
The intersection parity is unchanged. For example, changing a chord
to its arc adds a Jordan boundary modulo two. A path between two
exterior points has even crossing number with that boundary. Apply
this first with the other chord and then with the new arc held fixed.
If needed make small transverse perturbations away from the endpoints.
The original strict crossing and the hypothesized final disjointness
are stable under such perturbations. A vertex lying on the opposite
chord already counts as a cap event. This argument makes no claim
that two arcs cannot meet twice.

For a minor arc and $z$ in the cap, both $|x-z|$ and $|y-z|$ are
strictly smaller than $|x-y|$. The extremal distances on the arc
occur at the opposite endpoint and the closed segment is its convex
hull. Also $xz$ lies between the tangent at $x$ and $xy$ on the
arc side, and likewise at $y$. In particular the line through $x,z$
supports $P(G)$ at $x$, allowing equality along an edge.

## 2. Probability measures on a cyclic list [PROOF]

For an oriented occurrence $x,y$ always let $x$ be an intermediate
vertex and $y$ an endpoint of the weighted diagonal. Use $b$ for
its other endpoint and $q$ for its other intermediate. This amounts
to relabeling the cycle and dropping eligibility for an upper bound.
For every consecutive pair in either direction, including unused
positions, define
$$
 \rho_x(b)=\gamma_x\mu_{xb}/w,\qquad
 \eta_{xy}(q)=
 \sum_{b\ne y:\ W_{yb}\ge U}
 \rho_x(b)\frac{\gamma_q\mu_{yq}\mu_{qb}}{W_{yb}}. \tag{1}
$$
Each measure has mass at most one. For a fixed genuine copy of $xy$
in a prescribed side position the weight with $b$ in a set $A$
is at most $wU\rho_x(A)$, and that with $q$ in $A$ is at most
$wU\eta_{xy}(A)$. This follows by summing the remaining three
multiplicities against the original denominator. For the first
bound sum out $q$ and relax the diagonal test. No hypothesis about
the distribution of deleted copies is needed.

Index one directed list by $i=1,\ldots,h$ with cyclic indices,
$A_i=A_G(x_i,x_{i+1})$. For either family of measures $v_i$ in
(1) use the discrepancy
$$
 d_G(v,v')=\max_{J}\left| (v-v')\left(\bigcup_{j\in J}A_j\right)\right|
$$
over cyclic intervals $J$. Let $V$ be the sum over circles, both
directions, both measure families and cyclic indices of
$d_G(v_i,v_{i+1})$. Then **all genuine quadrangles with at least
one opposite endpoint in a side cap** have weight at most
$$
 4 wU(4n+V). \tag{2}
$$
For each list put $T_i=\bigcup_{j=1}^i A_j$. By disjointness
$$
 \sum_i v_i(A_i)=v_h(Z_G)+
 \sum_{i=1}^{h-1}(v_i-v_{i+1})(T_i)
 \le 1+\sum_{i=1}^h d_G(v_i,v_{i+1}).
$$
This computation can start at any mark. Applying (1) costs $wU$
and there are four possible side positions. The use of all positions
only enlarges a nonnegative upper bound. One may instead work on
blocks of the list and pay one per block per measure. In particular
this argument does not require the surviving positions to be
consecutive in a recomputed list.

There is an alternative using only the laws $\rho_x$. If all
surviving multiplicities are at most $R_0$, the $q$ marginal on
genuine choices is bounded, in the units of (1), by
$$
 \frac{R_0}{U}\gamma_q\mu_{yq}
 \le\frac{R_0w}{U\gamma_y}\rho_y(q) \qquad(D_y>0). \tag{3}
$$
Indeed $\mu_{qb}$ can be replaced by its surviving count,
$W_{yb}\ge U$, and $\sum_b\rho_x(b)\le1$. No comparison is
needed at $D_y=0$. One may use the subprobability
$\lambda_y(q)=\gamma_q\mu_{yq}/\max(w,D_y)$ with factor
$R_0\max(w,D_y)/U$.

## 3. Application to the straight crossing class [PROOF]

For a straight crossing of $pb$ and $qa$ define
$$
 B=\frac{U}{W_{ab}}\gamma_p\gamma_q\bar\mu_{ap}\bar\mu_{bq}
$$
using surviving multiplicities in the numerator. For $ap,bq$
crossing use the complementary pair of multiplicities. Only
strict crossings are tested. With $B\le H$ the total weight of
straight crossings is bounded by
$$
 16 n^2 H + 4 wU(4n+V). \tag{4}
$$
Outside the cap events the corresponding two arcs actually meet.
For each ordered pair of distinct supporting circles at most two
intersections and four orientations occur. Intersections at a
gap endpoint are ruled out by the third-vertex tests, and an
interior point lies in at most one surviving gap per supporting
circle. The remaining choices cost at most $H$. Sum over both
possible opposite pairs and use (2) only once.

Thus $H=L^6$ and $V=O(I/\tau^6)$ suffice for $O(n^2 L^6)$
on this class. Here $nwU=\epsilon w^5=o(n^2)$ by the incidence
bound in [the trace note](quadrangle-rich-traces.md). For an
excess contradiction on this class, $H=o(w^6/n^2)$ and $V=o(I)$
suffice. Conversely if this class with $H=L^6$ carries a fixed
positive multiple of $w^6$, then $V\gg I$. Each discrepancy is
at most one and there are at most $4I$ terms. A positive fraction
of successive positions must exhibit a fixed positive change in
one of the two laws on a cyclic interval of caps. The exact
telescoping formula also gives this conclusion for the signed
drops on the prescribed prefixes, for any choice of starting marks.

The discrepancy bound is conditional. The trivial $V\le4I$ gives
no saving. This replaces the angle exceptions in the
[sector argument](quadrangle-sectors.md) for straight crossings
by a different, list-dependent test. It leaves large completion
factors and quadrangles with no strict straight crossing open.
