# A direct upper bound for missing extensions to three rows and three columns

Local manuscript. This is a separate estimate from
[connector codegrees](quadrangle-connector-codegrees.md).
It keeps the original measure, uses distinct endpoint marks
throughout the extension test and permits arbitrary further
deletions before testing. The extension graph need not be
bipartite. All common neighborhoods in this note are **simple**.

## 1. Finite inequality [PROOF]

Suppose the remaining original copies form a loopless graph
with multiplicity at most $R$ on each unordered pair. All
edges are internal to parts of at most $S$ marks, with at
most $n$ marks in total. A vertex may be in either shore of
a proposed extension. For $a,p,b,q$ four different marks of
a rectangle, write
$$
 H_{pq}=N(p)\cap N(q),\qquad h_{pq}=|H_{pq}|,\qquad
 t_{abc}=|N(a)\cap N(b)\cap N(c)|.
$$
A third row $c\in H_{pq}\setminus\{a,b\}$ with $t_{abc}>M$
gives more than $M-2$ choices for a third column besides $p,q$.
There are then six distinct physical marks since loops are
absent. There is no requirement on additional edges.

For $T\ge1,M\ge2$ and $0<\theta\le1$ call the ordered
rectangle deficient in this direction if
* $h_{pq}<T$, or
* at least $\theta h_{pq}$ choices of $c\in H_{pq}\setminus\{a,b\}$
  have $t_{abc}\le M$.

Give each choice of the four physical copies **any** weight
in $[0,1]$. The total deficient weight, including both
directions of the test if desired, is at most
$$
 \boxed{O\left(n R^4\left[S T^2+
                 \frac{S^2 M^2}{\theta T}\right]\right).} \tag{1}
$$
Indeed, the ordered column pairs in one part of size $s$
have at most $s^2 T^2$ choices of row pairs with the first
failure. For the second failure with $h_{pq}\ge T$, charge
at least $\theta T$ different third rows. For each ordered
triple of distinct rows with at most $M$ common neighbors
there are at most $M^2$ ordered pairs of such neighbors.
Hence the number of deficient rectangles of this type is
at most $s^3 M^2/(\theta T)$. Multiply by $R^4$ and sum,
using $\sum s\le n$. Exchanging the two shores costs a factor
of two. No multiplicity factor occurs for the five extra
edges. In particular with $T=(SM^2/\theta)^{1/3}$ the result is
$$
            O(n R^4 S^{5/3} M^{4/3}\theta^{-2/3}). \tag{2}
$$

## 2. Original quadrangle weights [LIT + PROOF]

Write $I=nw$, $K_0=w^3/n$ and $L=\max(1,\log\log n)$.
Use the [log-free lens bound](quadrangle-induced-trees.md)
to discard pairs of multiplicity above
$R=\lceil A n^{1/3}w^{-2/3}\rceil$, at $O(n+I/A^{3/2})$
cost. Use [the arrangement partition](quadrangle-planar-partition.md)
with $O(I/B)$ cuts and nonsingleton part size at most
$S=C B^2 n/w^2$. Constants $A,B\ge1$ may grow.
Every cut destroys at most one original gap. Ignore isolated
marks. The original weights $U\gamma_p\gamma_q/W_{ab}$
are at most one on the certified family. Thus (2) becomes
$$
 \boxed{O\left(n^2 A^4 B^{10/3}
         K_0^{-2} M^{4/3}\theta^{-2/3}\right).} \tag{3}
$$
Indeed $n(n^{1/3}w^{-2/3})^4(n/w^2)^{5/3}=n^4/w^6=n^2/K_0^2$.

* For $A=B=L^{1/4}$, $M=L^6$ and $\theta=L^{-2}$,
  the initial physical loss is $o(I)$ and (3) is
  $O(n^2 L^{31/6})$ in the excess range $K_0/L^3\to\infty$.
  This lies strictly below the requested $O(n^2L^6)$.
  More generally $M=K_0^{3/2}L^{17/8}$ still gives $O(n^2L^6)$.
* For fixed sufficiently large $A,B$, fixed sufficiently
  small $\theta>0$ and $M=c K_0^3$, (3) is an arbitrarily
  small fraction of $w^6$ for small $c>0$. Then
  $T\asymp (n/w^2)^{1/3}K_0^2
   =n^{1/9}K_0^{16/9}$, with constants allowed to depend
  on the fixed choices. Both diagonals of surviving events
  have at least $T$ different common neighbors. All but
  $\theta h_{pq}+2$ of these on the first side each give
  $\gg K_0^3$ different choices on the other side. The
  reflected assertion holds simultaneously.

These estimates hold on the **current** graph after any
additional gap deletions. The upper bound counts only roots
still present, with their original witnesses and weights.
It does not charge any additional deletions automatically.

## 3. Simultaneous use and limits

For the fixed-constant version take as the graph the deep
survivor family in [induced extensions, §§4–5](quadrangle-induced-trees.md).
It already has both caps and retains original weight
$\gg w^6$. One may first remove endpoint pairs of
multiplicity below $\alpha''K_0$ within this graph, with
cost $O(\alpha'' n S K_0)=O_B(\alpha'' I)$ copies.
Take $\alpha''$ sufficiently small. The original load cap
makes this loss affordable. Then all nine positions in the
extension have $\gg K_0$ physical choices each in the deep
graph. The four root copies remain fixed. On the other
five positions one may require distinct supports and no
additional incidences with the six marks at the new supports,
by excluding $O(1)$ choices at each position. This does
not verify the old supports against the two new marks.
One can further apply [the companion test, §7](quadrangle-connector-codegrees.md)
to the surviving roots, leaving the extension graph unchanged.

This is a count of **extensions**, not a claim that every
subrectangle is an original certified event. In particular
new rank and crossing requirements on a designated subrectangle
require care. The weighted question that remains is to control
the roots for which the extension count is large, allowing for
strong concentration of the extra columns in particular
parts of the cyclic orders.

## 4. Induced complete bipartite extensions [PROOF]

In the fixed-constant setting of §3 we can in fact require a
simultaneous induced $K_{3,2+j}$ for $j=\lfloor c'K_0\rfloor$,
with the four root copies unchanged, for mass $\gg w^6$.
Here edges are physical gaps and induced refers to the full
incidence relation between the chosen marks and supports.
Every noncyclic four-cycle in this drawing can be made rank four.

First select, for **each ordered vertex tuple** passing §2, a
single third row and $j$ distinct new common columns. Use the
simple graph only, independently of the four physical copies.
This can be done in both orientations with separate extensions.
Every side of the root has $\ge \alpha''K_0$ deep copies.
In the product of those four lists the fraction using a root
support through any prescribed additional mark is at most
$4/(\alpha''K_0)$ by uniqueness through three distinct points.
Taking a union over all extra marks and both extensions costs
$O((j+1)/(\alpha''K_0))$ of the **product** measure. For each
fixed eligible tuple all weights are identical. Over all tuples
the unrestricted product before the other geometric exclusions
has weight at most $2IwU$ by summing the original second path.
Hence by choosing $c'$ small this loss is an arbitrarily small
fraction of $w^6$. This addresses the old supports left
untested in §3.

Next fix one extension and choose its remaining edge copies
in any order. At each step forbid all extra incidences with
the $5+j$ marks. This costs at most $3+j$ choices. For each
noncyclic four-cycle finished by this choice forbid also the
unique possible rank failure, using
[the original rank argument, §4](rank-four-quadrangles.md).
An edge belongs to $2(j+1)$ such cycles at most. The combined
cost is less than $\alpha''K_0$ for small $c'$. The original
four-cycle was already valid. No two chosen supports can
coincide because each has only its specified two marks.
The second orientation can be treated separately. This proves
the claim without assuming any conclusion on cyclic four-cycles.
For each two root columns and a third column, the $K_{3,3}$
parity argument of [three columns, §1](quadrangle-three-columns.md)
now gives an odd total of transverse intersections between
independent edges. Thus an opposite pair crosses exactly once
on its arcs, possibly in a cyclic four-cycle.

## 5. Removing all cyclic four-cycles at larger excess [PROOF]

Here is one range in which the last caveat can be removed.
Fix $\epsilon>0$ and suppose
$$
             K_0\ge n^{8/223+\epsilon}.
$$
Put $P=n^{1/3}$ and $k=K_0$. With fixed preparation constants
$S\ll P k^{-2/3}$ and $R\ll P^{1/3} k^{-2/9}$.
Lower the medium-carrier threshold of the induced proof to
$$
 u'=P^{8/21+\delta} k^{-34/63}
$$
for sufficiently small fixed $\delta>0$. This is below the
previous $P^{39/100}$ and grows polynomially since
$k\ll P^{3/11}$. The additional deletion before the matching
costs $o(I)$ by [the medium estimate](quadrangle-extended-scales.md),
since, with $w=P k^{1/3}$,
$$
 \frac{R S^2}{w(u')^{7/2}}\ll P^{-7\delta/2},
 \qquad
 \frac{R S}{wu'}\ll P^{-1/21-\delta}k^{-43/63}.
$$
All later error bounds improve with this smaller cutoff.
Now $u'=o(k^3)$ since $(8/21)/(3+34/63)=24/223$
and $k\ge P^{24/223+3\epsilon}$. Also $k^3\ll T$
by $k^{11/9}\ll n^{1/9}$. In particular $u'=o(T)$.

In the vertex choice of §4 first exclude third rows on either
generalized circle through $p,q$ and one of the two root rows.
Each contains an edge of the deep graph and hence fewer than
$u'$ marks in the part. At most $2u'$ rows are lost. For the
remaining third row with $>M$ common columns, form a conflict
graph on those columns. Two columns conflict if they are
concyclic or collinear with any pair of the three rows.
Its maximum degree is at most $3u'$, again by the carrier
cutoff on every used edge. The two original columns do not
conflict. Delete their neighborhoods and greedily extend
this pair to an independent set. The size of the extension
depends on the ratio of the common-neighbor count to the
maximum degree.

* Throughout the stated range one can take
  $j=\lfloor c'\min(k,k^3/(1+u'))\rfloor\to\infty$.
  Indeed the conflict graph gives $\gg k^3/(1+u')$
  additional independent columns. This is enough for the
  greedy choice with that $j$.
* For $k\ge n^{1/20+\epsilon}$ one may take
  $j=\lfloor c' k\rfloor$, since
  $(8/21)/(2+34/63)=3/20$ in powers of $P$.

Use these vertex choices in §4. Every four-cycle now has
noncyclic marks, exactly eight prescribed incidences and
rank four. In particular every selection of three of these
columns contains a genuine full-rank crossed rectangle. This
gives a necessary ordered configuration, not an upper bound
on the surviving class.
