# A cubic crossing inequality for original untagged gaps

Local manuscript. This is a separate necessary condition in
the planar excess range. It uses **only original consecutive
gaps**, with arbitrary deletions. The finite inequality is
topological. Its application below uses the [cutting
transfer](quadrangle-cutting-transfer.md) from
[Chan and Zheng, Theorem 1.1](https://arxiv.org/pdf/2612.08300).
There is no assumption of comparability between the new path
weights and the old diagonal denominator.

## 1. The finite inequality [PROOF]

Draw a bipartite graph with distinct physical vertices in
the plane, allowing parallel edges. Work with circular arcs.
Give each row $a$ and column $p$ weights $g_a,g_p\in(0,1]$.
Write $m_{ap}$ for the number of copies and
$$
 D_{ab}=\sum_p g_p m_{ap}m_{bp},\qquad
 H_3=\sum_{a,b}g_ag_b D_{ab}^3.
$$
Ordered pairs in these definitions include repeats. For a
rectangle of four distinct vertices choose all four edge
copies. Call it charged if two independent edges have an
endpoint contact, overlap, or an odd number of transverse
interior crossings. Count a charged rectangle with row order
$a,b$ and column order $p,q$ once in $X_{ab}$ with weight
$g_pg_q$, regardless of the choice of opposite pair witnessing
the charge. Let $E$ be the weight of all terms in the expansion
of $H_3$ with a row or column repeated. Then
$$
 \boxed{\quad H_3\le 3E+9\sum_{a,b}g_ag_b D_{ab}X_{ab}.\quad} \tag{1}
$$
In particular this does not need mixed left/right paths or
any lower bound on their count.

**Parity fact.** Every drawing of $K_{3,3}$ as above has a
charged pair of independent edges. In a generic polygonal
drawing, the parity of the sum of crossings between independent
edges is invariant. With fixed endpoints changing one edge
adds the intersection parity of a closed curve with the
four edges independent of it. Those four edges form a cycle,
so the added parity is zero. Vertex positions can be mapped to
any six prescribed positions by a plane homeomorphism, moving
one point at a time along a path avoiding the others, using
temporary points if necessary. Alternatively moving a vertex
past a nonincident edge changes exactly two independent
crossing counts. In a convex hexagon with one shore followed
by the other there is one crossing per choice of two rows and
two columns, hence nine. For circular arcs, if no independent
pair has an endpoint contact or an overlap, a small generic
polygonal approximation preserves all the independent parities.
For each pair one may use disjoint disks about its intersections
away from the endpoints. Alternation on the disk boundary
gives the parity in each disk, including zero at tangencies.
Only finitely many pairs have to be preserved. Otherwise the
contact or overlap itself gives the charge.

**Three columns.** Fix distinct ordered columns $p,q,r$ and
give each star at $a$ with one copy to each of the three
columns mass $g_a$. Its row has total mass
$s_a=g_a m_{ap}m_{aq}m_{ar}$. Put $T=\sum_a s_a$. If $T>0$,
draw three stars independently from this normalized mass.
Either two rows coincide, or by the parity fact some pair
of rows and pair of columns gives a charged rectangle.
The union bound, multiplied by $T^2$, gives
$$
 T^2\le 3\sum_a s_a^2+
 3\sum_{\{i,j\}\subset\{p,q,r\}}\ \sum_{a,b}
 g_ag_b\,X_{ab}(i,j)\,m_{ak}m_{bk}.
$$
Here $k$ is the unused column and $X_{ab}(i,j)$ counts just
the charged copy choices without weights on that column pair,
zero for equal rows. The order of $i,j$ is immaterial.
This also holds for $T=0$. Multiply by $g_pg_qg_r$ and sum
over distinct ordered triples. Extending the unused column sum
to all columns gives $D_{ab}$. The repeated columns on the
left and the diagonal row terms on the right are covered by
$3E$. This proves (1).

## 2. A dense family of original gaps without rich carriers [PROOF]

Use $I=nw$, $K_0=w^3/n$ and the original selected degrees
$d_x$, with $g_x=\min(1,w/d_x)$ on positive degrees and 1
otherwise. Start with the short original gaps on lists of
length at least three. In particular we may start with the
original pruned family of [rank-four quadrangles](rank-four-quadrangles.md),
which lost at most $0.01 I$ in total endpoint degree.
Use $R=n^{\delta+1/3} w^{-3/4}$, rounding up, with sufficiently
small fixed $\delta>0$. Multiplicities above $R$ cost $o(I)$.
Use the partition with the reciprocal costs of
[the four-weight note](quadrangle-four-weights.md), $A$ a
sufficiently large absolute constant, to discard at most
$I/100$ more gaps. Thus
$$
 S=O(n/w^2),\qquad
 \sum_i\left(\sum_{x\in i}1/g_x\right)^2\ll n^2/w^2 \tag{2}
$$
on the nonsingleton parts, with at most $S$ marks in each.

Apply [the medium and large carrier proof, §3](quadrangle-extended-scales.md)
with $t=1$, $u=n^{1/8}$ and $V=n^{\delta}\sqrt{n/w^2}$.
Indeed $v=\log_n w\in[1/3,16/45+o(1)]$. With
$r=1/3-3v/4$ and $s=1-2v$, the medium loss relative to $I$
has exponent, before small losses,
$$
 r+\max(s/2,s-1/8,2s-29/64)-v\le -7/192.
$$
The large-label different-path estimate requires
$2r<4v-1$, which holds with a fixed margin. Discard its
matching. This time losing $I/2$ can destroy all paired
occurrences, but leaves a fixed positive fraction of $I$
actual copies. We need only the latter property in (1).

Any further sufficiently small fixed fraction of arbitrary
deletions is permitted. Make a random bipartition of the
marks and keep the gaps between shores, choosing a partition
retaining at least half the available copies. Choose the row
shore once. Discard physical pairs with multiplicity below
$c K_0$ last. This costs $O(cI)$ by (2), for sufficiently small
constant $c$. Write $m_{ap}$ for the remaining multiplicities.
Each endpoint pair uses at most one copy per support, and
all copies at that pair have the same endpoints and roles.
The number of retained copies is $\gg I$.

## 3. Scale of the cubic moment and absolute errors [PROOF]

Now $D_{ab}$ is computed on this bipartite graph, with the
original selected-degree weights fixed. By Cauchy and
$\sum g_x^{-1}\le 2n$,
$$
 \sum_{a,b} D_{ab}=\sum_p g_p\left(\sum_a m_{ap}\right)^2\gg Iw.
$$
It is also $O(Iw)$ since $\sum_a m_{ap}\le 2d_p$. By Hölder
and (2), summing only on the support of $D$,
$$
 H_3\ge\frac{(\sum D_{ab})^3}
              {(\sum_{D_{ab}>0}(g_ag_b)^{-1/2})^2}
 \gg w^6\,wK_0. \tag{3}
$$
We record the details of degree truncation by weights. Put
$e_x=\sum_y m_{xy}$ using symmetric physical multiplicities.
Then $g_x e_x\le 2w$, $D_{ab}\le R\min(e_a,e_b)$ and
$\sqrt{g_ag_b}D_{ab}\le 2Rw$. Repeated rows cost at most
$\sum g_a^2 (R e_a)^3\ll R^3 w^2 I$. Repeated columns cost
at most $3R^2\sum g_ag_b D_{ab}^2\ll R^3 w^2 I$.
The ratio to (3) is $O(R^3/(w K_0^2))=o(1)$.

For the comparison to a four-weight count without $D_{ab}$,
we must address large selected degrees. In general
$D_{ab}$ itself need not be $O(Rw)$. The following modification
keeps one full factor of $g_x$ at every vertex after using
the maximum. Apply (1) with row weights **$g_a^2$** and
column weights $g_p$. Denote the resulting moment by
$$
 H_*=\sum_{a,b}g_a^2 g_b^2 D_{ab}^3.
$$
Bound (3) still holds, since its reciprocal sum now uses
$(g_ag_b)^{-1}$ and (2) is exactly strong enough. The
repeat bounds decrease. One also has
$$
   g_a^2g_b^2D_{ab}\le 2Rw g_a g_b . \tag{4}
$$
All remaining estimates use $H_*$.

By [the extended scale proof, §§4–5](quadrangle-extended-scales.md)
the four-weight cost of cyclic or collinear rectangles and of
all rectangles with any extra incidence, including endpoints
touching the opposite arc, is bounded by
$$
 O\left(R^2 w I\log(2n)+ R^3 u^2 I+
 I R w ((Rw)^{1/3}+1+R)\right).
$$
All these are $o(w^6 K_0/R)$. At $v=1/3$ the respective
powers for the first two and the largest of the last terms
are $11/6,11/6,17/9$, below $23/12$ for the target.
Relative to the target the exponents decrease with $v$.
Therefore (4) pays for these errors at $o(H_*)$. Every
remaining charged rectangle has a single transverse interior
crossing on at least one opposite pair, because two distinct
circles intersect at most twice.

## 4. Full rank and the upper-bound target [PROOF]

Fix an ordered pair of opposite crossing copies in a remaining
rectangle. All its vertex weights and $D_{ab}$ are fixed. On
each completing pair at most two supports introduce an extra
incidence. With those choices excluded, at most one last choice
is singular for every valid first choice by
[the original rank argument](rank-four-quadrangles.md), §4.
All multiplicities are at least $cK_0\to\infty$.
Consequently a fraction $1-O(1/K_0)$ of all completions
works at this crossing. The possibility of two charged
opposite pairs costs at most a factor two.

Let $X^{(4)}_{ab}$ count the remaining charged, full-rank
rectangles with column weights $g_pg_q$, four noncyclic marks
and exactly eight zeros. We have proved
$$
 \boxed{\quad \sum_{a,b}g_a^2 g_b^2 D_{ab}X^{(4)}_{ab}
 \gg H_*\gg w^6 wK_0.\quad} \tag{5}
$$
In particular for $Y^{(4)}=\sum g_a g_b X^{(4)}_{ab}$,
$$
 Y^{(4)}\gg w^6 K_0/R . \tag{6}
$$
There is a stronger dichotomy. Write $T_{ab}=g_ag_b D_{ab}$.
On $T_{ab}\le M wK_0$ the left side of (5) costs at most
$M w K_0 Y^{(4)}$. Thus for any fixed $M$, either
$Y^{(4)}\gg w^6/M$ or a fixed positive fraction of **the
whole cubic moment** is paid by crossing rectangles on the
higher pairs. This distinguishes the loss in (6) from a loss
on every contributing pair.

The comparison uses new weights and does not assert any lower
bound for the restriction of the original $U/W_{ab}$ weights
to actual crossings. The new feature is that all arcs can
be required to be genuine original gaps, despite losing a
matching, and the same method works on any subfamily of the
cleaned gaps of size $\gg I$ with constants depending on that
fraction and a fresh low-multiplicity cutoff. A direct bound
on the last term of (5), or a way of paying for it by a
negligible fraction of $H_*$, remains open.
