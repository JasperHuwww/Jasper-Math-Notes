# A necessary configuration in the excess range

Local manuscript. This combines the [switching lemma](rank-four-switching.md)
with the degree sum for rich lenses. It is a statement about selected
point-circle incidences in the real plane.

## Result [LIT + PROOF]

Suppose $m,c\le n$, $I=\tau n^{4/3}L$, $L=\max(1,\log\log n)$ and
$\tau\to\infty$. Write $w=I/n$ and set

$$
 U=\epsilon w^4/n=\epsilon\tau^4 n^{1/3}L^4
$$

for a sufficiently small absolute constant $\epsilon>0$. There is a
family of ordered quadrangles $(a,p,b,q)$ with one supporting gap on
each side and weights in $[0,1]$ satisfying all of the following.

* The four points are distinct. A supporting circle contains **exactly**
  its two specified vertices among these four, even for the full
  incidence relation. In particular the four circles are distinct.
  Quadrangle refers to the combinatorial cycle. No simplicity of the
  closed curve is assumed.
* Each side comes from a pair having between $\lceil\alpha w^3/n\rceil$ and
  $\lceil n^{1/8}\rceil$ retained short gaps. The arcs lie on the
  original circles and have disjoint interiors on each circle.
* The total weight is
  $\gtrsim IwU\asymp w^6=\tau^6 n^2 L^6$. Any individual gap copy carries
  at most $8wU$ weight. Thus even a deletion of a sufficiently small
  fixed fraction of all original gaps leaves a constant fraction of
  the certified mass. The count cannot be supplied by a few isolated
  pencils.
* For each used diagonal $(a,b)$ there are at least
  $U/\lceil n^{1/8}\rceil^2\gg\tau^4 n^{1/12} L^4$ different possible
  intermediate vertices in the retained graph.
* The four points are neither concyclic nor collinear. The $4$ by $4$
  matrix of actual planar circle slacks $|x-c|^2-r^2$ on the
  quadrangle has rank **four**.

In particular there are $\gg\tau^6 n^2L^6$ ordered choices of the four
supporting circles up to an absolute factor, since consecutive circles
have at most two common points each.

## 1. Pruning the gap graph

Set $K=\lceil\alpha w^3/n\rceil$, $R=\lceil n^{1/8}\rceil$ with
$\alpha>0$ a sufficiently small fixed constant. By §4 of the switching
note $w\ll n^{4/11}\log^{2/11}(2n)$, so $w^2=o(n)$ and
$1\ll K=o(R)$ with $K\to\infty$.
Use the residual graph from the switching lemma with $r=2$ and cap
$K$. The number of consumed gaps and $K$ times the number of ordered
distinct endpoint pairs at distance one or two are each at most

$$
 O(K n+K^{1/3}n^{4/3})=o(I)+O(\alpha^{1/3} I).
$$

Indeed $K n=O(\alpha w^3+n)$ and the implicit constants are absolute.
Fix $\alpha$ to make each bound at most $I/1000$ eventually. Thus
there are at most $C_0 n^2/w^2$ such ordered pairs for an absolute
$C_0$ depending only on the now fixed $\alpha$.
Drop gaps of angle at least $\pi$ and circles with fewer than three
marks, at cost $O(c)$. Entire pairs with multiplicity less than $K$
now cost at most another $I/1000$.

For pairs of multiplicity greater than $R$, group the actual retained
circles by endpoint pair. These are pairwise nonoverlapping rich lenses,
since on any common circle the open shorter arcs are disjoint.
[Ezra, Raz, Sharir and Zahl, Theorem 1](https://arxiv.org/pdf/2012.04204)
bounds their total multiplicity by

$$
 O(c^{3/2}\log(2c)R^{-3/2}+c)
   \ll n^{21/16}\log(2n)+n=o(I).
$$

Here one can suppose $c\ge n^{5/6}$ by the elementary imbalanced
estimate. This application uses the chosen subfamilies of circles
defining lenses. There is no need to restore omitted incidences.
Discard these pairs as well. Write $\mu_{ap}=\mu_{pa}$ for the number
of remaining gap copies on a pair and $D_p=\sum_a\mu_{ap}$. There
are no loops. Each nonzero multiplicity is in $[K,R]$ and
$\sum_p D_p\ge 1.99 I$. Thus the total loss of vertex degrees
from the original cyclic graph is at most $0.01 I$.

## 2. Weighted two-step paths

Set $\gamma_p=\min(1,w/D_p)$ for $D_p>0$, and zero otherwise. For
$a\ne b$ put

$$
 W_{ab}=\sum_p\gamma_p\mu_{ap}\mu_{pb}.
$$

This is the weight of all ordered two-step paths with those endpoints,
with a choice of gap copy at each step. The total is at most
$w\sum_p D_p\le2wI$. We need a lower bound even after excluding
paths likely to produce a degenerate quadrangle.

Write $b_p$ for the number of vertices at distance one or two from
$p$ in the pruned graph, and $D_p^0$ for its degree in the original
cyclic gap multigraph. Call $p$ good if

$$
 D_p\ge w/2,\qquad D_p^0\le 1.1D_p,\qquad
 b_p\le A D_p n/w^3.
$$

Here $A$ is a sufficiently large absolute constant. The sum of $D_p$
on good vertices is at least $I$ eventually. The first failure costs
at most $I/2$, the second costs at most $0.1 I$ by the deletion
estimate, and the last costs at most $C_0 I/A$ by the distance
support bound.

## 3. Excluding concentration on circles and lines [PROOF]

Fix a good $p$ and abbreviate $D=D_p$. Invert around $p$.
Give the images of its neighbors weights $\mu_{pa}\le R$ and all
other points of its punctured two-step ball weight zero. Each line
has weight at most $D_p^0/2+1\le 0.6D$ eventually. In fact its
preimage is a circle or line through $p$. Each original circle
marked at $p$ contributes at most one neighboring point on that
preimage, unless it equals the preimage. There is at most one such
exception, and the original graph had two gaps per marked circle
at $p$. This is where the use of original consecutive arcs matters.

Let $\mathcal L$ consist of lines containing at least
$t=U/(4R^2)$ points of the inverted punctured two-step ball,
regardless of their weights. The ordinary point-line estimate from
the crossing argument gives

$$
 |\mathcal L|\ll b_p^2/t^3+b_p/t=o((D/R)^2).
$$

Indeed $t\to\infty$ and upon division by $(D/R)^2$ the two terms
are bounded, up to fixed constants, by

$$
 \frac{R^8 n^2}{w^6 U^3}=O_\epsilon(\tau^{-18}L^{-18}),\qquad
 \frac{R^4 n}{w^3 U D}=O_\epsilon(n^{-1/6}).
$$

Both estimates are uniform on the good vertices for each fixed
$\epsilon>0$. The exponent $1/8$ on the lens cutoff is used here.

**Weighted line count.** If the line weights are $M_\ell$, then

$$
 \sum_{\ell\in\mathcal L} M_\ell^2\le 0.8 D^2
$$

for all sufficiently large $n$. To prove it, for any finite set
of $j$ lines sample each neighbor with probability $\mu_{pa}/R$.
Apply the unweighted point-line bound to the sample and take
expectations, using concavity. The sum of their weights is
$O(R^{1/3}D^{2/3}j^{2/3}+D+Rj)$. Hence for $h\ge C R$
the number with weight at least $h$ is
$O(RD^2/h^3+D/h)$. Choose a large fixed $B_0>C$ and a small fixed
$\eta>0$. Lines of weight $\le B_0R$ in $\mathcal L$ contribute
$o(D^2)$ by its cardinality. Summing dyadically from $B_0R$ to
$\eta D$ gives $O(D^2/B_0+\eta D^2)$, which can be made less
than $0.1D^2$. There are $O_\eta(1)$ heavier lines. Each pair of
them shares weight at most $R=o(D)$, so their weights sum to
at most $D+O_\eta(R)$ and their squares to at most
$0.6D(D+O_\eta(R))$. This proves the claim.

Call a first path $(a,p,b)$ eligible when $p$ is good, $a\ne b$,
and the line through the inverted $a,b$ is outside $\mathcal L$.
At each good vertex at least $D^2-0.8D^2-RD\ge D^2/10$ ordered
choices of its two gaps are eligible. Since $\gamma_p D\ge w/2$,
the total eligible weight is at least $Iw/20$. Ignoring pairs with
$W_{ab}<U$ loses at most $C_0 n^2U/w^2=C_0\epsilon Iw$.
Fix $0<\epsilon<1/(40C_0)$ throughout. We retain at least $Iw/40$.

## 4. Collisions and the actual slack

For each retained ordered pair $(a,b)$ combine an eligible first
path through $p$ with an arbitrary second path through $q$ and
weight each ordered choice of four copies by

$$
 \frac{U}{W_{ab}}\gamma_p\gamma_q .
$$

Before any exclusions the total is at least $IwU/40$. For each
eligible first path, the portion with $p=q$ is at most $R^2/W_{ab}$
of the second-path mass. Every other $q$ is in the punctured
two-step ball of $p$ via $a$. If the four points are on a circle
or line then its inverted image lies on the line through the
inverted $a,b$. Eligibility limits such choices to fewer than $t$.
Each summand in $W_{ab}$ is at most $R^2$, so the total excluded
fraction is at most $(t+1)R^2/U=1/4+o(1)$.
Now each side has at least $K$ choices and at
most two contain another vertex of the quadrangle. This follows
from uniqueness of a circle on three distinct points and from using
only short gaps. Deleting these choices costs at most $8/K$ of the
remaining mass. The four supporting circles must now be distinct.

For the rank refinement, with rows indexed by vertices and columns
by sides, each column has two cyclically consecutive zeros and two
nonzero entries. The first three columns are independent by a
triangular minor. Since the points lie on no circle or line, their
lifts $(1,x_1,x_2,|x|^2)$ are independent. The evaluation map from
circle coefficient space to the four slacks is invertible. The fourth column belongs
to a coordinate two-plane. The span of the first three intersects
that two-plane in dimension one, since restriction of those three
columns to the two endpoints of the fourth side has rank two.
Thus at most one fourth circle gives rank three. Two proportional
coefficient vectors of genuine circles give the same geometric
circle by normalization of the coefficient of $|x|^2$. This last
exclusion costs at most $1/(K-2)$ conditionally. All exclusions
combined leave at least $IwU/100$ eventually.

Finally a fixed gap in a prescribed position and orientation has at
most $w$ total weighted choices for the other step on its path,
because $\gamma_p D_p\le w$. The total over the second path after
the factor $U/W_{ab}$ is at most $U$. There are four positions and
two orientations. This proves the claimed $8wU$ bound. It also
explains the need for the factors $\gamma_p$ even though ordinary
Cauchy–Schwarz would give many unweighted collisions.

## 5. Remaining issue

This is a lower bound along an excess sequence. The missing step
would be an upper bound after eliminating configurations supported
on a small exceptional set of gaps. A bound for raw quadrangle
counts under the pair multiplicity limits alone would be suspect.
For example, four prescribed vertices can support $k$ distinct
two-point circles per side, giving $k^4$ cycles on $4k$ circles.
Adding a private third mark on each complementary long arc realizes
the sides as short gaps. This example has bounded average degree.

One possible next test fixes opposite supporting circles. The other
two must connect two specified pairs of endpoints of gaps on the
fixed circles. Each connector belongs to a pencil, but the full-rank
condition excludes one projective choice once three sides are fixed.
This exclusion alone saves too little. An upper bound needs to use
the cyclic order simultaneously on the connectors and the fixed
circles, or another global restriction on reusing the same pencils.
