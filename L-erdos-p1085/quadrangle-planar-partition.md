# A fractional routing bound and a connected partition of the arrangement

Local manuscript. This is a new way to localize **all** the original
incidences and all intersecting gap pairs at once. There is no bound
on route length. Use $m,c\le n$, $I=nw$ and the same distinct
circles and selected incidences as in the
[original construction](rank-four-quadrangles.md).

## 1. Statement [PROOF with a literature input]

Subdivide all circles at all intersections and all marked points.
Include a mark as a vertex on every circle containing it even if
the incidence with that particular circle is unselected. The resulting
plane multigraph is the arrangement graph. Ignore isolated circles
without marks, and add a bounded number of subdivision vertices per
circle if needed to avoid loops. For each marked point $x$ let $d_x$
be its selected incidence count and set
$$
 u_x=1+\lceil d_x/w\rceil .
$$
For any $A\ge1$, there is a partition of the arrangement graph
into connected parts such that

* at most $O(I/A)$ elementary segments have endpoints in different parts,
* writing $U_i=\sum_{x\text{ marked in part }i} u_x$,
  $$\sum_i U_i^2\ll A^2 n^2/w^2. \tag{1}$$

Here we work in the excess range, using $w^2=o(n)$. Unmarked
arrangement vertices have weight zero. The statement also works
for arbitrary positive integer terminal weights with
$\sum u_x=O(n)$ and $\sum u_x^2=O(n^2/w^2)$. The displayed choice
qualifies since $\sum d_x=I$ and $\sum\binom{d_x}2\le2\binom c2$.

Delete each original gap containing at least one cut segment.
The number of deleted gaps is $O(I/A)$. Every remaining gap is
entirely in one part. Gaps in different parts cannot even touch,
since all contacts were made vertices. Thus a surviving quadrangle
belongs to one part, including all its crossings. If $s_i$ is the
number of marks there, $I_i$ the number of selected incidences
there, and $c_i$ the number of distinct circles carrying those
incidences, then
$$
 \sum_i s_i^2\ll A^2n^2/w^2,\qquad
 \sum_i I_i^2\ll A^2 n^2,\qquad
 \sum_i c_i\ll n+I/A. \tag{2}
$$
Indeed $s_i\le U_i$, $I_i\le wU_i$. Each circle visits at most
one plus its number of cut segments many parts. The same proof
bounds the total number of runs of single-part vertices along
the circles. All original marks and their list indices are
retained for these estimates. Taking $A\to\infty$ makes the
gap deletion $o(I)$, and taking a sufficiently large absolute
constant makes it a small fixed fraction.

## 2. Fractional routing [PROOF]

For each unordered pair of distinct marked vertices $a,b$ permit
all vertex-simple paths in the arrangement graph, allowing
arbitrary switches, including at nonterminal intersections and
passages through other marked vertices. For $k>0$ maximize the
sum $F$ of nonnegative path masses subject to two capacities.
Each elementary segment has total usage at most one. All paths
with endpoints $a,b$ together have mass at most $k u_a u_b$.
Then
$$
 F\ll kn+k^{1/3}n^{4/3}. \tag{3}
$$
Unlike integral greedy packing, this permits $0<k<1$.

Make $u_a$ distinct copies of each terminal in its vertex disk.
Independently for each unordered pair of terminal copies at
different marks $a,b$, select at most one route. Assign a specific
path $P$ of mass $f_P$ the probability $f_P/(ku_a u_b)$.
Leave the pair unused with the remaining probability. This is a
simple graph on $O(n)$ vertices with expected edge count $F/k$.
The expected number of selected paths using one elementary segment
is at most $1/k$.

At an arrangement vertex $v$ belonging to $j_v$ circles there are
at most $2j_v$ incident ports. A visiting path uses at least one
incident segment and visits only once. The expected number of
visits is at most $2j_v/k$. Since distinct selected paths come
from independent terminal-copy pairs, the expected number of
unordered pairs of visits is at most $(2j_v/k)^2/2$. This uses
the second factorial moment, with no first-moment error.

Draw strands parallel and disjoint along each elementary segment,
even when many selected paths use the same segment. In each
vertex disk place distinct port ends and join the prescribed
pairs by chords, or to the relevant terminal copy. General
position inside the disk costs at most a constant per pair of
visits. This also handles vertices that are terminals for some
routes and internal to others. Since
$\sum_v j_v^2=O(n^2)$, the expected drawing crossing count is
$O(n^2/k^2)$. Here the vertices with $j_v\ge2$ are charged to
circle-pair intersections and those with $j_v=1$ are at most
$O(n)$ marks and extra subdivision vertices.

Use the simple crossing inequality from
[the original crossing calculation](next-dense-low-codegree.md)
and concavity of the cube root. This gives
$F/k\ll n+(n^2\cdot n^2/k^2)^{1/3}$ as required.
No independence between paths sharing a terminal-copy pair is
assumed. They cannot both be selected.

## 3. Lengths and the partition [LIT + PROOF]

Finite linear programming duality gives nonnegative lengths
$\ell_e$ on elementary segments and penalties $z_{ab}$ on
unordered distinct terminal pairs with
$$
 \sum_e\ell_e+k\sum_{a<b}u_a u_b z_{ab}=F,\qquad
 \sum_{e\in P}\ell_e+z_{ab}\ge1
$$
for every path $P$ from $a$ to $b$. There are finitely many
vertex-simple paths. Add arbitrarily small positive lengths with
total at most $kn$ if necessary, so all edge lengths are positive.
The constraints still hold and the length sum is at most $F+kn$.

Use [Filtser, On Strong Diameter Padded Decompositions, Theorem 3](https://arxiv.org/pdf/1906.09783)
on each connected component, with excluded minor $K_5$ and
diameter scale $1/2$. For parallel segments one can retain just
the shortest edge for the metric and the partition step. This
gives connected parts of strong diameter at most $1/2$ and cuts
a given segment with probability $O(\ell_e)$ for the adjusted
length. For small lengths apply the padding probability to the
ball at one endpoint containing the other and use
$1-e^{-x}\le x$. For lengths beyond the fixed padding range use
the trivial probability one. Parallel edges satisfy the estimate
with their individual lengths. Some partition therefore cuts
$O(F+kn)$ segments. Every such diameter-bounded partition satisfies
$$
 \sum_i U_i^2\le\sum_x u_x^2+4F/k,
$$
since distinct terminals in a common part have $z_{ab}\ge1/2$.

Finally set $k=w^3/(nA^3)$. Equation (3) gives
$F+kn\ll w^3/A^3+nw/A\ll I/A$ and
$F/k\ll n+A^2n^2/w^2$. This proves (1).

## 4. What remains

The partition controls the **entire connected components** after
cutting and their total circle visits. It does not imply a
uniform maximum on every $U_i$ or prove that a rich arrangement
cannot be decomposed this way. For the crossing problem all
surviving contacts are internal, with at most $O(c_i^2)$ possible
ordered crossing gap pairs in part $i$. The unresolved issue is
how to bound the two completion multiplicities inside these parts
using the fact that their supporting circles must also travel
through other parts.

## 5. Stronger and shorter matching proof [PROOF]

This gives an alternative to §§1–4 of
[short matching](quadrangle-short-matching.md). It uses the padded
decomposition theorem above. Take $A=\ell=\log(2n)$, and discard
all parts with
$$
 U_i>B=\ell^4 n/w^2 .
$$
Indeed $\sum_{i:U_i>B} U_i\ll n/\ell^2$ by (1). Thus only
$O(I/\ell^2)$ marked occurrences are lost. In particular every
remaining part has
$$
 s_i\le B\le n^{1/3}\ell^4,\qquad
 I_i\le wB,\qquad
 \sum_i s_i^2\ll \ell^2 n^2/w^2.
$$
This step is why including incidence weights in the routing cap
matters. Also discard candidate arcs using any cut segment. Each
cut segment affects at most six candidate arcs of length at most
three. Use the same rich-lens cap $R_*$, degree cutoff, and short
turn tests as before. Each surviving candidate is now confined
to one part, as is every path using those candidates.

Fix $0<\eta<1/36$ and put
$$
 t=n^{5/36+\eta}.
$$
Within a remaining part let $\mathcal J_x$ be its $t$-rich carriers
through $x$, counting only the marks in this part. The rich-circle
and line estimates give
$$
 J_i=\sum_{x\text{ in part }i}|\mathcal J_x|
 \ll s_i\left(\ell+s_i/t^2+s_i^2\ell/t^{9/2}\right)
 \ll s_i\ell^9 n^{1/18-2\eta}.
$$
Indeed the exponents in the last two terms are at most
$1/18-2\eta$ and $1/24-9\eta/2$. Label each candidate pair by
all $t$-rich carriers of its part through the pair. For fixed
$a,b$ in part $i$, two different labels on $ax,xb$ leave at
most two choices for $x$ for each ordered pair of labels. Thus
the total number of two-step selections with different labels is
$$
 \ll R_*^2\sum_i J_i^2
 \ll n^{5/3-4\eta}\ell^{23}=o(Iw).
$$
Here $R_*\ll n^{1/9}\ell^{4/3}$ and $\sum_i s_i^2\ll n^{4/3}\ell^2$.
This also bounds repeated endpoints when labels differ, or one
can use $O(I R_*)$ as before. Apply the same majority deletion
and matching argument. This time **no permitted pair lies on a
carrier with $t$ marks anywhere in its entire part**. In the cubic
moment estimate the term $I R_*^3 t^2$ is now
$O(n^{35/18+2\eta}\ell^4)=o(n^2)$.

One may instead take $t=n^{5/36}\ell^{10}$, since the nonconstant
terms in $J_i/s_i$ are then
$O(n^{1/18}\ell^{-16}+n^{1/24}\ell^{-36})$, giving the required
strict logarithmic saving. The first matching proof has the
advantage of avoiding the new decomposition input.

## 6. A separate bound on repeated visits

For the **original** circle family any one supporting circle
having many marks in a part can be charged directly by its
incidences, without labeling all its neighbors. The total number
of marked occurrences on supports with at least $r$ marks in the
same remaining part is
$$
 O\left(n\ell+\frac{\ell^2 n^2}{w^2r^2}
         +\frac{\ell^7 n^3}{w^4 r^{9/2}}\right).
$$
Use the rich-circle tail within each part and
$\sum_i s_i^3\le B\sum_i s_i^2$. For
$r=n^{2/27}\ell^2$ this is $o(I)$, since $w\ge n^{1/3}$.
Consequently all but $o(I)$ original marks are on circle/part
pairs of multiplicity below this threshold. Dropping incident
gaps at those exceptional marks does not reindex the remaining
lists. The same exceptional occurrences may be dropped from use
in the short selection. In particular a circle with many surviving
marks must visit many different parts.

## 7. A uniform separator variant [LIT + PROOF]

The independent audit session suggested the following shorter
argument. It strengthens the conclusion for the present application
and avoids the fractional routing and metric decomposition inputs.
The routing estimate (3) still applies on its own.

For a finite plane multigraph without loops let $D_v$ be its vertex
degrees, $N=\sum_v D_v^2$, and give vertices arbitrary nonnegative
real costs $u_v$ with sum $M$. For every $B>0$, one can cut
$$
 O(\sqrt{NM/B})
$$
edges so that every remaining connected component containing
an edge has total cost at most $2B$. Singletons are allowed any
cost. As usual, only edges between the resulting components need
actually be cut.

Replace each nonisolated vertex of degree $D$ inside a small disk
by a planar $D$ by $D$ grid, one incident edge attached to each
column at its top in cyclic port order, with cost $u_v/D$ on
each top vertex. Attachment in the annulus preserves planarity
since the boundary orders agree. The number of vertices is $N$.
Recursively separate components of cost greater than $B$ using
[Lipton and Tarjan, A Separator Theorem for Planar Graphs, Corollary 3, p. 183](https://www.cs.princeton.edu/courses/archive/fall06/cos528/handouts/sepplanar.pdf#page=7).
Normalize the costs afresh. A subproblem on $s$ vertices loses
$O(\sqrt s)$ vertices and each child has at most half the parent
cost. For $j\ge0$, all subproblems of cost in
$(2^j B,2^{j+1}B]$ are pairwise disjoint, since no two can be
ancestor and descendant. There are at most $M/(2^jB)$ of them
and their sizes sum to at most $N$. Cauchy and a geometric sum
give $O(\sqrt{NM/B})$ total removed vertices.

If at least $D/2$ grid vertices were removed, isolate the old
vertex at a cost of at most $D$ cuts. Otherwise one intact row
connects all intact columns, which include strictly more than
half the ports. Assign the old vertex to this surviving component.
At least half its cost went to the component. Each port outside
the component or removed can be charged to a different damaged
column in this grid. If an edge joins vertices with different
assignments, one of its ports must be lost this way, unless an
endpoint was isolated. Thus the cut cost is at most twice the
number of removed grid vertices. Split assignments into connected
components in the original graph. This proves the claim, including
the possibility of parallel edges and of zero costs.

For the arrangement one may simultaneously use the following costs,
with $u_v$ as in §1 (zero outside the marked set),
$$
 u'_v=u_v+D_v^2/n.
$$
Now $M=O(n)$ and $N=O(n^2)$. Take $B=A^2n/w^2$. There are
$O(I/A)$ cuts and **every nonsingleton part** satisfies
$$
 s_i\le 2B,\quad I_i\le 2wB,\quad
 \sum_{v\in i}D_v^2\le 2nB. \tag{4}
$$
In particular all within-part crossing pairs of uncut gaps together
number $O(nB)$ per part, by counting ports at contacts. Isolated
marks cannot support an uncut gap. The total selected degree of
isolated marks is $O(I/A)$ by charging to incident cut segments.
For (1) use the old $u_v$ costs in the sum of squares and charge
singletons separately as in §1.

With $A=\ell$ this proves the size bounds of §5 with $2\ell^2$
in place of $\ell^4$, without discarding any large nonsingleton
parts. The argument works also with an arbitrarily large constant
$A$ at a fixed small loss. At that scale every nonsingleton part
contains $O(n/w^2)$ marks, $O(n/w)$ selected incidences and
$O(n^2/w^2)$ possible ordered crossing pairs.
