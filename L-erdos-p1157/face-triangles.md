# A triangle representation of ordinary octahedron density

**Update, 2026-12-30.** [Triangle switches](triangle-switches.md) uses the single auxiliary triple of §1 directly to produce a packing of odd trails at a prescribed matching axis. It needs no structure theorem.

[PROOF, provisional hand proof] The finite part is independent of
the metric argument. It gives a direct version of the array transfer
in [synchronized boxes §8](ramsey/synchronized-boxes.md), an inverse
to the mixed four-table test, and lower bounds for the patterns
left open by the planar restriction of [universal switching §6](universal-switching.md).

## 1. One common choice of three tables

Take a partial Latin table $E$ on three axes of order $n$. On three
new sets $I,J,K$ of size at most $n$, put three auxiliary partial
Latin maps
$$
     A:I\times J\to X,\quad B:J\times K\to Y,\quad C:K\times I\to Z .
$$
A successful triangle $(i,j,k)$ means that all three entries exist
and $(A(i,j),B(j,k),C(k,i))\in E$. Let $p(E)$ be the largest density
of successful triangles in units of $n^3$. Then
$$
                 p(E)^8\le\nu_E=\mathcal N_E/n^5\le p(E).          \tag{1}
$$
In the upper bound we need only use restrictions and separate
reindexings of $E$ itself as auxiliary tables.

The first inequality is [mixed four-table tests (1)](mixed-four-tables.md)
at the chosen role $E$. For the other, view the eight slots of an
ordinary octahedron as the vertices of a cube, the twelve variables
as its edges, each edge in its coordinate part. Fix the slot $111$
to an actual cell. The three slots of weight two now have one fixed
variable each and give three partial bijections between their two
remaining variables. Keep one variable per bijection, determining
the other. Each slot of weight one now takes two of the three kept
variables, possibly reindexed by the bijections, and outputs a
variable at $000$. Thus these are three auxiliary tables of exactly
the stated kind. The role at $000$ requires the output triple in
$E$. Triangles and extensions of the fixed cell correspond bijectively
including all repetitions. Sum over the at most $n^2$ choices at
$111$. In particular $\nu_E\le (|E|/n^2)p(E)$.

Once a lift of density $p>0$ is fixed, each actual cell has at most
$n$ preimages by fixing one new coordinate and using Latin uniqueness.
Hence there is a subset $E_0$ of at least $p n^2/2$ cells each
with at least $pn/2$ preimages. Every $D\subset E_0$ of size at
least $\eta n^2$ gives success density at least $\eta p/2$ for the
**same three tables**, with the target restricted to $D$. This
is useful even if the three auxiliary tables need no colours.

## 2. A converse for a metric chart

In particular each of the following properties of a sequence is
equivalent, with constants allowed to depend on the sequence.

* Ordinary octahedron density has positive lower limit.
* One may realize a positive density of triangles as in §1.
* A positive density of cells has a separated metric chart as in
  [rounded directions (1)](rounded-directions.md) of error at most
  $10^{-15}$.

Only the implication from the first to the third uses an external
inverse theorem, [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9).
For the converse we use the elementary covering step of rounded
directions §1 alone. Neither local group structure nor a line theorem
is needed here.

Use the notation of that covering step. In particular at least $c n^2$
cells have $r\in R$, symbol coordinate $z\in(B^2P)_{2\epsilon}$
and label coordinate $Y_i$ with $d(rz,Y_i)\le\epsilon$.
Each $t\in R$ and such cell give a triangle of points
$$
                            t,\quad t r,\quad t r z .
$$
Keep $t$ exact. Replace the other points by deterministic centres
within $\rho=10^{-7}$, using maximal $>\rho$ separated lists in
$B^2$ and in the finite set of points $trz$, respectively. Both
lists have $O(n)$ entries. Moreover each ball of radius $1/4$ on
each list has $O(1)$ entries. Indeed use the cover and local packing
proof of rounded directions §1 with $\rho/2$ on $B^2$ and $B^4$.
For the last list split by the bounded set $P$ and move by at most
$2\epsilon$ into $B^4$ times its assigned representative. To allow
for this motion in local packing, points in a common original ball
have pairwise distances at most $1/2+4\epsilon$ after motion.
Multiplying on the right by $R$ still gives separation at least
$1/2-4\epsilon$ for different right factors. Within a common right
factor the separation is greater than $\rho-4\epsilon$. The cover
at length five suffices.

The three pair differences recover respectively $r,z,Y_i$ uniquely
by separation, since the error is at most $2\rho+\epsilon$. Thus
the triangles of centres are all distinct. Given either endpoint
of a pair and its actual value, there are only $O(1)$ possibilities
for the other endpoint by the local packing just proved. Accordingly
the three tables from pairs to actual values have bounded two-slot
loads. Split each into a bounded number of Latin layers and their
vertex sets into boundedly many parts of size at most $n$. A choice
of layers and parts retains $\Omega(n^3)$ triangles. The axes in
§1 may be permuted. This proves the equivalence. In particular the
fixed tolerance implies a positive-density chart at every smaller
**fixed** tolerance, possibly on a different set, by applying the
inverse theorem to the chart cells alone.

## 3. Counting any connected pattern on the three sets

Use any three tables giving density $p>0$ in §1. Take a fixed
three-partite family of triples on $f$ vertices, using all vertices
and connected through its pairs. Use a distinct variable for each
pair appearing in the triples. A triple requires one cell of $E$
on its three pairs, with the axes prescribed by their types.
There are at least
$$
              (p^{\,2^{f-3}}-O_f(1/n))\,n^{f-1}                  \tag{2}
$$
assignments with all pair variables in each axis distinct.

In fact choose a point at every vertex of the fixed family. Require
all possible triples of points across the three parts to be successful.
After padding the sets to size $n$, duplication by Cauchy gives
probability at least $p^{2^{f-3}}$. At a duplication retain all the
old constraints not involving the vertex and square the conditional
mean at that vertex. Coincident points cost $O_f(n^{f-1})$ choices.
For any two distinct pairs of the same type with equal outputs,
freeze all points except a vertex used only in the first pair.
The second value, the other endpoint of the first pair and Latin
uniqueness determine the remaining point, also at cost $O_f(n^{f-1})$.
A connected pattern of pair values has at most $n$ preimages by
propagation from a single vertex. This proves (2). In this argument
connectivity means that the graph of all the pairs is connected.

For instance the complete family recovers the array count of
synchronized boxes (10). For sparse patterns the proof bounds the
load after keeping only the requested cells. It does not divide a
complete-array count by an assumed bound on its unspecified entries.

## 4. Cubic patterns at the maximum counting scale

Let $H$ be a fixed connected simple cubic graph on $2r$ nodes,
properly edge-coloured by the three axes. For each of the three
pairs of colours, the edges of those colours partition the nodes
into cycles. Take all these cycles as vertices in three parts,
classified by their missing colour. At a node of $H$ take the
triple of cycles through it. Each edge of $H$ of colour $X$, for
example, gives a pair of cycles of types $Y,Z$. If different edges
give different pairs, (2) applies with $f$ the total number of
cycles. The pair graph is connected by connectedness of $H$.
Distinct nodes give distinct triples, since otherwise all three
incident edges would be shared by the same two nodes.

We always have $f\le r+2$. Over the binary field the cycle vectors
have just the one dependency given by summing them all. Indeed a
zero combination has equal coefficients across each pair edge.
The cycle space has dimension $3r-2r+1=r+1$ by a spanning tree.
If $f=r+2$ and $H$ has edge connectivity at least three, the pairs
are automatically distinct. Otherwise two edges have identical
membership in all the two-colour cycles and hence in every cycle
by spanning. Deleting the second edge would make the first a bridge,
a contradiction.

Thus, for each such $H$ with $f=r+2$ and edge connectivity at least
three, the following are equivalent.

* $\nu_E$ has positive lower limit.
* There are $\Omega(n^{r+1})$ assignments of $H$ in $E$.
* Every fixed finite colouring admits a single class with
  $\Omega(n^{r+1})$ injective assignments for each fixed $H$ of
  this kind, with $r$ varying with the pattern.

For the forward assertion take a largest colour class on $E_0$
and apply (2) on that class. For the reverse assertion use
[mixed four-table tests §§2–3](mixed-four-tables.md) on any such
graph. In fact at count $\delta n^{r+1}$ we have $\nu_E\ge\delta^4$.
After freezing the exterior variables, both chosen branch tables
are restrictions of reindexings of $E$, so their octahedron
densities are at most $\nu_E$. Use the two-role bound in §6 there.

A planar drawing whose facial boundaries alternate two colours
has $f=r+2$. Each face traces one of these cycles and every cycle
is used, since a corner determines a unique face and the colour
pair at that corner forces the continuation. Euler's formula
gives the count. In the converse direction one can glue a disc
along each two-colour cycle. There are two discs at each edge
and the three corners at a node form a circle in the link. At
$f=r+2$ the connected closed surface has Euler characteristic
two, hence is the sphere. The lower bound above needs only the
elementary cycle-space argument.

In particular, under $N=o(n^3)$ and $\liminf\nu_E>0$ the eight-colouring
of [universal switching §6](universal-switching.md) has the following
exact division for fixed simple three-edge-connected cubic patterns.
One class attains the maximum order for **all** the alternating-face
patterns. Every class has negligible normalized count for each other
pattern. This last assertion uses the earlier switching and nonplanar
results, whereas (1)–(2) do not. At $N=O(n^2)$ ordinary scarcity
excludes the premise $\liminf\nu_E>0$. No assertion here makes that
premise automatic for general dense tables.

## 5. Checks

[DATA] [Finite checks](code/check_codex_face_triangles.py) recovered
193,931 ordered octahedra on 240 partial Latin tables by the lifts
at 2,483 fixed cells. On 1,618 colourings of cubic graphs the
cycle count test found 48 cases at the maximum and verified the
different-pair condition there. The generator uses ordered perfect
matchings with the first matching fixed, up to eight nodes.
