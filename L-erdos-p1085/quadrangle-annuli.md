# Crossing connectors in disjoint ranges of cyclic distances

Local manuscript. This uses all original lists with no reindexing.
The result is a **separate necessary condition for excess**. It does
not change any of the weights on the original quadrangles.

## 1. Statement

Assume the planar excess range of [the original proof](rank-four-quadrangles.md).
Write $I=nw$, $K_0=w^3/n$, $L=\max(1,\log\log n)$,
$\ell=\log(2n)$. Thus $K_0/L^3\to\infty$ and
$w\ll n^{4/11}\ell^{2/11}$. Use integer scales
$$
 t_0\le t\le n^{1/125}
$$
where $t_0$ is a sufficiently large absolute constant.

Use as sites all ordered triples $(C,F,z)$ of two distinct original
circles and one transverse intersection point. At a site count
connectors $D$ other than $C,F$ as follows.

* There are selected marks $p$ of $C$ and $b$ of $F$, each among
  the first $2t$ selected marks in one of the two directions
  starting from $z$ on its own list (exclude $z$).
* Both $p,b$ are selected on $D$. Their shorter **list distance**
  on $D$ lies in $[t,2t)$. The corresponding physical arc turns
  less than $\pi$. List distance and central turn are distinct tests.

Write $Z_t(C,F,z)$ for the number of **distinct** such circles.
The following bounds hold [PROOF below]:
$$
 \sum_{C,F,z} Z_t(C,F,z)^2\gg w^6t^2. \tag{1}
$$
In fact the sum may count ordered **distinct** connectors $D,E$
with the two marks on $C$ straddling $z$ on a short arc of
$t$ to $2t-1$ gaps and likewise on $F$. The indicated arcs cross
just once. There are four distinct, nonconcyclic, noncollinear
vertices. Each circle contains just its two prescribed vertices
among them. The four supporting circles may also be required to
have rank four for
$$
 t\le c_1 K_0
$$
with a sufficiently small absolute $c_1>0$. No rank claim at the
larger scales is needed for (1).

One may restrict (1) to sites admitting at least $c_2 K_0t$
distinct connectors participating in the indicated events. For
dyadic $t$ a fixed ordered triple $C,F,D$ can contribute to
$Z_t$ for at most four scales and at most two sites, because
$C\cap D$ and $F\cap D$ each have at most two points, and each
ordered pair of marks has one shorter list distance on $D$.

## 2. Simultaneous candidates and multiplicities [LIT + PROOF]

Work at one scale, with constants uniform in that scale.
On lists of at least $8t$ marks take every forward arc spanning
$t$ to $2t-1$ steps. The shorter list direction is then unambiguous.
Short lists cost $O(nt^2)=o(It)$ candidates. Large turns and
arcs meeting a horizontal extremum for a generic projection cost
$O(nt^2)$ more. Each elementary segment or given original gap
belongs to at most $2t^2$ candidates per circle.

Use
$$
 H=n^{2/3} w^{-5/6}\ell,\qquad
 R=\left\lceil C(n^{1/2}\ell^2/w)^{2/3}t^{2/3}\right\rceil .
$$
Delete the candidates with an endpoint of full geometric degree
above $H$ using [the degree tail](quadrangle-four-shifts.md).
This costs $o(It)$. Delete pairs of current multiplicity above
$R$. The cost is $o(It)$ as well. The following improved sampling
argument is due to the independent audit. Independently sample
each physical mark with probability $1/(4t)$, using the same
sample on every support. Conditional on both endpoints of a
heavy pair being sampled, each candidate has probability at
least $1/2$ of having no sampled intervening mark, by the
union bound. Thus for multiplicity $m>R$, the conditional
expected number surviving is at least $m/2$. Ignore outcomes
where fewer than $R/4$ copies survive. The conditional expected
number remaining is still at least $m/4$. The minor arcs are
now consecutive on their sampled lists, including any lists
of length two with at most one minor arc. Properly 3-color the
closed gap positions on each list, keep the largest color class
per rich pair, and apply the nonoverlapping lens tail separately
to each color at threshold $\lfloor R/12\rfloor$. By
[Ezra, Raz, Sharir and Zahl, Theorem 1](https://arxiv.org/pdf/2012.04204),
the original heavy mass is at most
$$
 O(t^2(n^{3/2}\ell/R^{3/2}+n))=O(It/\ell+nt^2).
$$
A given pair on a given list supplies at most one candidate.

Take the [separator partition](quadrangle-planar-partition.md),
§7, with $A=A_0 t$ for a sufficiently large absolute constant
$A_0$. Delete candidates traversing a cut segment, costing
$O(It/A_0)$. Every surviving candidate now lies in one connected
part. For part sizes $s_i$ on nonsingletons we have
$$
 \max s_i\ll t^2n/w^2,\qquad \sum s_i^2\ll t^2 n^2/w^2.
 \tag{2}
$$
Also perform the exceptional incidence deletion of §5 here,
before using (2) to prune labeled pairs.
We will tolerate an additional sufficiently small constant
fraction of $It$ arbitrary candidate deletions, without changing
the constants used in (2).

## 3. Excluding rich carriers without a new list [PROOF]

Take $u=n^{3/20}$. In each part label a candidate by any
circle or line containing its endpoints and at least $u$ marks
of that part, if available. Use a single choice for each pair.
As in [the partition proof, §5](quadrangle-planar-partition.md),
the number $J_i$ of all incidences of its marks with such
carriers satisfies
$$
 J_i\ll s_i(\ell+s_i/u^2+s_i^2\ell/u^{9/2})
 \ll s_i\ell n^{37/750}.
$$
Indeed $s_i\ll n^{1/3+2/125}$, so both powers are at most $37/750$. For two incident candidates
$ax,xb$ with different labels, the two outside labels determine
at most two common points $x$. The number of ordered copy
choices with different labels is therefore at most
$$
 2R^2\sum_i J_i^2
 \ll R^2\ell^2 n^{37/375} t^2 n^2/w^2=o(Iw t^2).
$$
The strict power margin at $w=n^{1/3}$ and $t=n^{1/125}$
is $1/3-2/9-4/375-37/375=2/1125$.
At each endpoint with $d$ labeled incidences and largest label
class of size $h$, there are at least $d(d-h)$ ordered pairs
of different labels. Cauchy therefore permits discarding $o(It)$
candidates so that the labeled survivors at each vertex have
a single common label. If that chosen label is the supporting
circle itself for some marked occurrence, discard the at most
$2t$ candidates there, costing $O(nt)$ over all vertices.

On each list the remaining labeled candidates now form a matching.
At a mark the common label meets the support in at most one
other point. **Discard the entire matching** at cost at most
$I/2$, a small fraction of $It$ by the choice of $t_0$. This
is the advantage of using all the indicated lengths. All retained
pairs now lie on no carrier containing $u$ marks in their part.

For the additional rank assertion only, discard pairs of
multiplicity below $k=10$. Their cost is
$O(k t^2 n^2/w^2)=O(kt It/K_0)$ by (2). Take $c_1$ small
enough to make this a sufficiently small fraction. Apply this
cutoff after any allowed extra deletions. The cutoff is not
used for the larger scales.

## 4. Forcing a single crossing [PROOF]

Use all retained horizontally monotone candidate arcs in the
two row roles of [the strip estimate](quadrangle-strip.md),
with unit weights. At each original marked occurrence away
from the losses there are $t$ left and $t$ right neighbors
on that circle. More precisely, start with the counts in
the forward and backward directions at that occurrence.
If both counts are positive after the monotonicity tests then
they point to opposite horizontal sides. Their minimum is at
least $t$ minus the total number lost there, including the
cases when one is zero. Let $N_p$ be the sum of these minima
at mark $p$. Then $\sum N_p\gg It$. Thus in the strip notation
$$
 \sum_{a:+,b:-} Z_{ab}\ge\sum_p N_p^2\gg Iw t^2,\qquad
 \sum_{a:+,b:-} Z_{ab}^2\gg w^6t^2.
$$
The second claim uses (2) for the support of the endpoint pairs.

Write $d_x$ for the original selected degree of a surviving
endpoint. Its candidate degree is at most $2t d_x$.
The repeated-index error in the strip is $O(R^2 t^2 HI)$.
An endpoint contact at $x$ uses an ending arc ($O(t d_x)$
choices) and an arc containing that mark ($O(t^2 H)$ choices
even for omitted incidences). These events cost
$O(R^2 t^3 HI)$ after the two remaining choices. Overlapping
arcs on a common support, if meeting, are included by this
endpoint test. With no endpoint contact, a strict sign change
on the common interval of two candidate arcs means exactly
one transverse interior crossing. The local sign argument does
not require disjointness of all the arcs on a given circle.

Exclude also crossing supports $C,F$ that share any of the
four vertices. For a common vertex $x$, there are $O(d_x H)$
possible support pairs with at least one incident selection at
$x$. A fixed pair has at most two intersections, and at most
$O(t^4)$ candidate pairs through those intersections. With
the two completion choices this costs $O(R^2 t^4 HI)$.
In this argument a shared vertex of $C,F$ is necessarily an
endpoint of one of their two chosen arcs.
All the above errors are $o(n^2t^2)$, since
$$
 R^2 t^2 HI\ll n^{35/18}\ell^{11/3}t^{10/3}=o(n^2).
$$

By the [truncated carrier moment](quadrangle-carrier-pruning.md),
§3, the total cost of cyclic or collinear events is
$$
 O(R^2 t^2 H I\ell + R^3 u^2 t I)=o(n^2t^2).
$$
Indeed every incident carrier weight is at most $R u$ by §3
and the part condition. After division by $t^2$, the second
term is at most $O(n^{59/30}\ell^4 t)$, with exponent
$59/30+1/125=2-19/750$. These estimates use $w\ge n^{1/3}$
after substituting $R,H$.

There remain $\gg w^6t^2$ ordered crossing events. A completion
circle through a third vertex can be removed at a small
relative cost in the range $t\le c_1K_0$ by the cutoff $k$,
as can a singular last column. A separate argument below is
needed to remove third vertices beyond that range.

## 5. Removing third vertices at every stated scale [PROOF]

This argument uses the incidence weights of the partition. Let
$d_x$ now denote the selected degree before all deletions at a
mark of full degree at most $H$ and zero otherwise. For powers
of two $1\le h\le H$ put $v=\max(h,w)$.
Restrict to the marks with $d_x\ge h$ in nonsingleton parts.
Their total number is $O(I/v)$, and each part has at most
$$
 S_h=C_0 t^2 n/(w v)
$$
of them by the simultaneous mark and incidence bounds in the
partition proof. Set
$$
 r_h=\ell^2\left(1+(S_h/v)^{1/2}+(S_h^2/v)^{2/9}\right).
$$
For each $h$, drop candidate arcs incident to such a mark on a
support containing at least $r_h$ of these marks in its part.
The count of all geometric incidences charged for this $h$ is
$$
 O\left((I/v)(\ell+S_h/r_h^2+S_h^2\ell/r_h^{9/2})\right)
 =O(I/\ell^4+I\ell/w)
$$
by the rich-circle tail within each part. Sum over $O(\ell)$
levels and allow $2t$ candidates per occurrence. This costs
$o(It)$. There is no requirement that an extra mark actually
be selected on the support in question.

Suppose $D$ supplies $bp$ and also contains $a$. Fix this
oriented copy of $bp$. For any given $a$ there are at most
$R$ choices of $ap$ and at most
$2t R\min(d_a,d_b)$ choices of the other path through $q$.
Every vertex belongs to the same part since all four arcs
avoid cuts. For $h\le d_b$, that part has fewer than $r_h$
eligible marks of degree at least $h$ on $D$, since otherwise
the copy at $b$ would have been dropped. Therefore
$$
 \sum_{a\in D\text{ in the part}}\min(d_a,d_b)
 \le 2\sum_{h\le d_b}h r_h
 \ll \ell^3\big(H+t(n/w)^{1/2}
      +t^{8/9}(n/w)^{4/9}H^{1/3}\big).
$$
The sum on $h$ uses just the dyadic levels. There are $O(It)$
choices of the fixed copy. The same charge works for any
completion containing a third vertex by exchanging the two
roles or the two sides. After dividing by $t^2$, the total
bound is at most
$$
 O\left(I R^2\ell^3\big(H+t(n/w)^{1/2}
      +t^{8/9}(n/w)^{4/9}H^{1/3}\big)\right)
 =o(n^2).
$$
Indeed the three powers at $w=n^{1/3}$, before the $t$ factors,
are $35/18,17/9,107/54$. They decrease with $w$. The last is
largest after the $t$ factors too, and
$107/54+20/(9\cdot125)=2-1/1350$.

## 6. From events to distinct connectors [PROOF]

After §5 the four supports have exactly the desired eight
zeros on the four distinct vertices. The carrier subtraction
implies the point lifts are independent. If the cutoff $k=10$
was used, fix the two crossing copies with at least one valid
pair of completions. Among the original available choices
for either remaining role at most two supports contain extra
vertices, and the original four-column argument then rules out
at most one last choice per valid first choice. Here the
multiplicities for an available role are at least $k$ since
the tag depends only on the two endpoints. Hence a fixed
positive fraction gives rank four. No such deduction is made
from noncyclicity alone at larger $t$.

Each of the remaining ordered events determines $C,F,z$ and
two different connector circles $D,E$ through $bp,aq$.
Each endpoint on $C$ or $F$ occurs among the first $2t$
in its own direction from $z$ because the retained crossing
arc has less than $2t$ steps. Given the site and $D,E$, the
four vertices have at most $2^4$ possibilities by intersecting
consecutive supports. The shorter list arcs are unique and
the roles determine the tags. Thus at most 16 ordered choices
for fixed site and ordered connector pair occur. This proves
(1) with the strengthened two-connector condition.

If a site has fewer than $c_2K_0t$ distinct participating
connectors, all such sites together contribute at most
$32 c_2^2 n^2K_0^2t^2=32 c_2^2 w^6t^2$ events.
Take $c_2$ small. The bound on repetitions of $C,F,D$ over
dyadic scales in §1 follows directly, with no assumption that
the partitions at different scales agree. Since the statements
concern the complete lists, one can apply them at every scale
simultaneously. The surviving families used to certify the
bounds may vary with the scale.

## 7. A simultaneous upper-bound target

At each site define $Z_t$ as in §1, before any deletions.
Let $\mathcal T$ consist of the dyadic scales from $t_0$ up
to $\min(n^{1/125},c_1 K_0)$. There are unboundedly many such
scales along an excess sequence. The preceding proof gives
$$
 \sum_{C,F,z}\sum_{t\in\mathcal T}
  \frac{Z_t(C,F,z)^2}{t^2}\gg |\mathcal T|w^6.
$$
One may replace the numerator by the count of compatible
ordered pairs with full rank. Thus an upper bound
$O(|\mathcal T| n^2 L^6)$ would suffice for the planar
contradiction. The benefit is the bounded repetition of a
fixed connector between two fixed lists over the whole sum.
It remains possible for a different large collection of
connectors to serve each successive scale. No upper estimate
of the required strength has been proved.
