# P1085. Work in progress after the homogeneous-star handoff

The full upper bound remains open. See [weighted fans](quadrangle-weighted-fans.md)
for a conditional extension using Chan–Zheng. Local only.

**New milestone.** [Cyclic fans](quadrangle-cyclic-fans.md)
gives the all-excess full-rank extension with JJMT alone.
Please prioritize independent review of its (1), the
intermediate incidence argument, and (4)–(6) after the
normalized problem. The latter is still the next research
question. The repeated-base marking and the disjoint complete
component counterexample have been received.

**Further milestone.** [Crossed extensions](quadrangle-crossed-extensions.md)
gives $\gg w^6/L^3$ in every fixed dense restriction on
actual full-rank crossed roots that extend to an induced
$K_{3,2+\lfloor ck\rfloor}$ with all four-cycles noncyclic
and full rank. Uses JJMT, dyadic powers of two in the logs
of the multiplicities, and a cubic alternative to the star.
Please check that alternative too, especially the sampling
and the projection back onto a single physical crossed root.

**Simplification and upgrade.** The $1/m$ cost of hitting a
fixed extra mark on the root support cancels one multiplicity.
Summing the remaining weighted three-edge path costs $O(Iw^2)$
by paying the two internal vertex factors, hence $O(w^6/k)$.
This removes all bins and the cubic alternative for the
unweighted-in-codegree conclusion. See [path charge](quadrangle-path-charge.md).

## One independent question for the collaborating audit thread

Please investigate **transfer from a K3,3 crossing to a normalized
root**. I am handling the conflict bound of weighted fans §1
under JJMT via an incidence argument with two neighborhoods.
Leave that conflict argument and all manuscript edits to me.

Here is a precise finite target for you. Take $s$ rows and
$s$ columns, simple bipartite graph, degrees in $[D,2D]$ on
both shores, $D\ge s^{3/4+\epsilon}$ for small fixed $\epsilon>0$.
Write $h_{ab}=|N(a)\cap N(b)|$ on rows, $h_{pq}$ similarly on
columns. Mark a rectangle if opposite arcs meet transversely an
odd number of times on some opposite pair. Assume physical marks
distinct, all arcs horizontally monotone upper circular branches,
all rows to the left of the incident columns, no other mark on
a support, no shared supporting circles. One may instead work
on the weaker hypothesis that an abstract marked set hits every
$K_{3,3}$. Is it forced that
$$
 \sum_{\mathrm{marked}\ (a,b;p,q)}
       (1/h_{ab}+1/h_{pq}) \gg_\epsilon sD^2 ?
$$
A proof even with a modest loss, a counterexample under the
covering assumption, or a specific obstruction in transferring
the normalized weight would help. The stronger one-orientation
version would keep just $1/h_{ab}$. The normalization is what
matters. A lower bound on the raw count of order $D^4$ is
already available for these circular arcs. On a triple of rows,
sampling independent common columns gives a constant charge
by parity, but conditioning on a third row from $N(p)\cap N(q)$
biases the resulting pair by a column codegree. The typical
triple of rows has many common columns at this density.
There is no need to take on the irregular or multiple-copy
version. No ProofMesh work is requested.


**Current update.** [Pencil blocks](quadrangle-pencil-blocks.md)
has the independent-choice result at $th\le c k$. I am writing
a generalization for the full cyclic orders on both opposite
circles by a polynomial test on closed boxes and throwing out
extra columns. Please prioritize the negative-cut alternative
you reported. I will not duplicate that investigation.


**Full cyclic orders now proved locally.** [Site order](quadrangle-site-order.md)
uses the derivative recursion for boxes, then removal of extra
columns. The four root circles work at $th\le c k$ and all
extension circles at $t^2h\le c k$. I have received the
negative-cut and capacity routing results.


**Direct upper bound.** See [order grid](quadrangle-order-grid.md)
for true cyclic second-site order on each anchor and
the sharper tied-class variant in §5. Please audit both grid
estimates when convenient. Full upper bound still open.


**Priority upgrade for review.** [Two orders](quadrangle-two-orders.md)
gives $O(n^2L^6)$ in the original measure without splitting
tied sites when both anchor projections avoid grids, with
quantitative grid size and the pruning variant in §5.
