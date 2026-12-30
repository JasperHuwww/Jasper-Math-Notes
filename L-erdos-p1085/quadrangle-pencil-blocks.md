# Independent choices in ordered pencil blocks

This strengthens [the path charge](quadrangle-path-charge.md)
in the same graph with the same four vertex factors.
Use the JJMT input via [cyclic fans](quadrangle-cyclic-fans.md).
All supports below use current physical copies of original
consecutive minor gaps. No cyclic list is reindexed.

## 1. Statement

Use $I=nw$, $k=w^3/n$ in the excess range. Assume the
preparation and the minimum positive multiplicity $\xi k$
of §2 of the path charge. Fix positive integers $t,h$ with
$$
                          t h\le c_\xi k .                 \tag{1}
$$
Consider the following property of four fixed root copies.

In each choice of shores separately, include their marks in
a $K_{3,2+t}$. At each edge supply a block of $h$ consecutive
current choices in the order of the pencil through its endpoints.
Order each branch separately. Each root block contains its
particular prescribed copy. Choose any one copy per edge,
with **no dependencies between the choices**. Every resulting
drawing has the following properties.

* The marked incidence matrix has exactly the specified
  incidences. All its combinatorial four-cycles have noncyclic
  marks and actual rank four. Even the sign of each ordered
  slack determinant is constant throughout the product.
* The branch of each edge and the sign of its height relative
  to every other mark at an interior horizontal coordinate are
  constant throughout the product. For each pair of independent
  edges the indicator of a single transverse interior crossing
  is constant. In particular every prescribed root crossing
  persists.

The four-factor cost of failure, among all current rectangles,
is at most
$$
             \boxed{O_\xi(w^6(k^{-4/3}+t h/k)).}             \tag{2}
$$
One may use a sufficiently small fixed $c_\xi$, decreased
according to the prescribed density if needed. In particular
in every fixed dense restriction as in the path charge there
are $\gg w^6$ actual full-rank crossed roots satisfying the
property. With $t$ bounded this gives linear-size pencil
blocks. With $t$ and $h$ comparable it gives both of order
$\sqrt{k}$. The quantitative estimate also allows a finite
collection of scale tests by addition.

## 2. Preparing the choices [PROOF]

Fix a shore assignment. Use the first choice of parameters
in [the path charge, §2](quadrangle-path-charge.md). The cost
of deficient tuples is $O(w^6 k^{-4/3})$. At every remaining
ordered vertex tuple fix the third row and $t$ extra columns
from the noncyclic simple extension. This choice is made before
using the physical copies on the root. All edges so obtained
have multiplicity at least $\xi k$. All four-cycles of marks
are noncyclic, without any further choice.

The circles through given endpoints have parameters on a
straight line in the space of normalized equations
$|x|^2+u x_1+v x_2+r=0$. Order the copies by an affine
coordinate of the line. On a given upper or lower branch
this or its reverse is the strict vertical order of the
graphs at every common internal coordinate. In fact the
tangent slope at the left endpoint is a fractional linear
function of the center parameter, with denominator of fixed
sign on the branch. It is injective since two distinct circles
through two distinct given points cannot be tangent at either.
The centers lie on a straight line and an affine change of
the parameter suffices. Endpoint extrema are omitted in the
preparation, or one may take limits at the ends. The order
just to the right of that endpoint persists because distinct
copies cannot meet at any third point.

In each branch list, split into disjoint consecutive blocks
of size $h$ and drop the final remainder. Discard every block
containing a support incident to any unspecified mark of the
chosen extension. For each other mark whose horizontal
coordinate is internal to the edge, also discard any block in
which the height comparison takes both signs. The first test
discards at most one block per additional mark by uniqueness
through three points. The second discards at most one per
branch and mark by order. The total loss is $O((t+1)h)$ copies
per edge, since there are $5+t$ marks in all. Thus each list
retains at least $\xi k/(2h)$ disjoint blocks for $c_\xi$
small. On the four root edges charge all dropped copies by
[the path estimate (1)](quadrangle-path-charge.md) with
budget $O(th)$. Their combined cost is $O(th\,w^6/k)$.

For any pair of independent edges on selected blocks, each
endpoint of their common horizontal interval is an endpoint
of one edge and interior to the other, when the interval is
nonempty. There are no height ties there. The two comparisons
are fixed. A change of sign gives exactly one transverse
crossing since two distinct circles intersect at most twice
and a tangency precludes a second intersection. Without a
change there is no single transverse crossing. Disjoint
horizontal intervals give the same conclusion immediately.

## 3. Bad boxes for one determinant [PROOF]

The four support parameters of a rectangle vary independently
along their four lines. The determinant of the actual slack
matrix is affine separately in each parameter, by multilinearity
in columns. For any fixed three clean choices the remaining
affine function has at most one zero on its line. Indeed by
[the rank argument, §4](rank-four-quadrangles.md) the first
three columns are independent and their span intersects the
coordinate two-plane for the missing side in a line. The four
noncyclic point lifts give an invertible evaluation map.
Two distinct normalized points of the pencil have independent
images, so the determinant is not identically zero.

Call a product of four blocks bad if the corner determinants,
using the two extreme parameters of each block, do not all
have the same strict sign. If a box is good, interpolation
in each variable gives that strict sign on the whole box.
For a bad box some edge of the parameter box has a zero
at an endpoint or a change of sign. This follows by connecting
vertices by cube edges, and includes singleton blocks.

For each of the four positions, fixing the three other
**blocks**, at most eight choices of block per branch at this position
can have such a zero or sign change along its direction.
There are at most eight opposite corner choices, each giving
at most one real zero. Within one branch the closed
parameter intervals of the retained blocks are disjoint.
To allow for any
interleaving of branch lists we use the conservative bound
**sixteen** in all subsequent counts. A singleton bad box
with a zero is covered by the same test. In particular the
bad boxes are covered by four tests, each excluding at most
sixteen blocks conditional on the other three. This bound
does not suppose that every bad box can be charged in a
particular prescribed direction.

## 4. Choosing all nonroot blocks [PROOF]

Freeze the entire vertex extension and all prepared lists.
The four root edges retain their given blocks for now. Choose
independently uniformly a block at every other edge. First
avoid all bad boxes for cycles involving **no** root edge.
Each bad event depends on four variables and has probability
at most $128h/(\xi k)$ by §3. Every edge belongs to at most
$2(t+1)$ four-cycles. The dependency degree is at most
$\Delta=8(t+1)$.

Here are the conditioning details. Let $x=1/(2\Delta)$.
The unconditional probability $p$ of each bad event is at
most $x(1-x)^\Delta$ by (1) with small $c_\xi$, since
$(1-x)^\Delta\ge1/2$. By induction on the conditioning
set, the probability of one bad event conditional on avoiding
any subset of the others is at most $x$. To see this,
split the conditioning set into neighbors and nonneighbors.
The event is independent of the joint avoidance of all
nonneighbors. The further probability cost of avoiding the
neighbors is at least $(1-x)^\Delta$ by exposing those
neighbors in sequence and using the smaller conditioning
sets. The empty conditioning set starts the induction, and
the same product rule ensures positivity. Thus joint
avoidance is possible. Moreover an arbitrary test depending
on at most four variables has conditional probability at
most twice its unconditional probability after this joint
avoidance, by the same argument with its at most $\Delta$
neighbors.

Use the resulting conditional law of the new blocks.
**It is independent of the four particular root choices.**
For every rectangle involving a root edge there are the
four possible directions of charge in §3. For a direction
at a new edge, given the root choices the unconditional
probability of that test is at most $32h/(\xi k)$.
Thus the conditional chance of any such charge in all the
rectangles involving the root is at most
$O(th/(\xi k))<1/2$ for small $c_\xi$. We used at most
$8(t+1)$ rectangles meeting the root in an edge.

For the other directions, fix the new-block sample. At
each root direction there are at most sixteen offending
blocks, or $16h$ physical copies, for each fixed choice at
the other root edges. The tests can be different at every
ordered tuple. They are charged by the three-edge path
estimate (1), with $O(t h)$ budget counting all cycles
meeting this edge. When summing over vertex tuples one
may draw a sample separately at each tuple. Averaging this
bound gives $O(th\,w^6/k)$ total weighted root-direction
charges. If the root admits no completion, at least half the
conditional probability must be charged in a root direction,
since the new directions cost less than half. Integrating
therefore bounds the weight of all impossible roots by
$O(th\,w^6/k)$. This proves (2) in one orientation, and the
union bound gives it in both. All crossing assertions are
from §2.

## 5. The ordered crossing grid

For a fixed crossed root with blocks as above, all $h^2$
pairs of the two opposite crossing lists meet on the specified
gaps. On every one of the first $h$ supports the $h$
intersection points appear strictly in the order of the
second block or its reverse. Indeed the second block is
strictly ordered in height, and the first arc crosses all of
it from below to above or all from above to below on the
common interval. The two endpoint signs determine this
direction and are constant on the product. The reciprocal
order statement holds on every support of the second block.
Thus the intersection points form an ordered grid on the
$2h$ original arcs in the two blocks. Each grid point uses
its own pair of supports. There is no claim that one pair
of circles meets $h^2$ times.

There is also a complete bipartite crossing pattern across
different endpoint pairs in the extension. Fix one support
per edge on the three rows and $2+t$ columns. On any three
columns there is a crossed pair of independent edges by
[the parity argument](quadrangle-three-columns.md). Hence
a constant fraction of ordered pairs of columns have such a
crossing between some distinct rows, by counting triples.
By pigeonholing, a fixed choice of ordered distinct rows
works for a constant fraction of the column pairs. This
predicate is semi-algebraic of fixed complexity in the two
column records, each consisting of its coordinates, three
support centers and radii, and the three branch signs.
All that is needed is horizontal overlap and the two height
comparisons. Each comparison is a center-height test and
a slack sign as in [homogeneous stars, §1](quadrangle-homogeneous-stars.md).
Split the column indices into disjoint shores retaining a
constant fraction of the positive ordered pairs. Apply
[Fox, Pach and Suk, Theorem 1.1](https://arxiv.org/pdf/1502.01730#page=3)
to get two disjoint sets of $\gg t$ columns with the crossing
predicate true on their entire product. By §2 this persists
for **every** independent selection inside the blocks.
All $h$ supports in each position are distinct from those in
every other position, by exact incidence on the chosen marks.
This gives two families of $\gg th$ distinct supports, each
family through a fixed row mark, with all cross-family pairs
meeting once on the selected arcs. Within one family we
assert no crossing condition between different positions.
This last application is unnecessary for (2).
