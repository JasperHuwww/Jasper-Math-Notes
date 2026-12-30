# P1085. Cyclic orders on opposite circles, progress and remaining problem

**The unrestricted weighted upper bound remains open.**
Local work after [homogeneous stars](HANDOFF-homogeneous-stars-2026-12-27.md).
No new ProofMesh operations. The old note #20077 covered an
earlier model. This handoff supersedes the [working log](HANDOFF-weighted-fans-2026-12-27.md).
The most direct new upper bound is in
[two orders, §§1–6](quadrangle-two-orders.md).

## 1. Exact objective and two measures

Use $I=nw,\ k=K_0=w^3/n,\ L=\max(1,\log\log n)$ with
$k/L^3\to\infty$ for contradiction. Genuine cyclic lists of
selected marks on at most $n$ circles, at most $n$ marks.
Use [the old preparation](rank-four-quadrangles.md) with
$D_x=\sum_y\mu_{xy}$, $\gamma_x=\min(1,w/D_x)$ on positive
degrees and $W_{ab}=\sum_p\gamma_p\mu_{ap}\mu_{bp}$.
The original certified physical four-cycles $a,p,b,q$ on
$C,D,F,E$ in order have mass $Q_0$ with weight
$U\gamma_p\gamma_q/W_{ab}$, $W_{ab}\ge U=\epsilon wk$.
We need $O(n^2L^6)$ after permissible $o(I)$ deletions, or
an equivalent contradiction. The certified lower bound is
$\gg w^6=n^2k^2$.

Use $g=\gamma$ on positive degrees and 1 elsewhere for
the separate four-factor count $Y$ with weight
$g_ag_pg_bg_q$. In every fixed-density restriction of the
prepared graph we have $\gg w^6$ in $Y$ on full-rank
actual crossed roots. An upper bound $o(w^6)$ **for those
crossings in this measure** would also give a contradiction.
On any subfamily in the prepared parts, $Q_0^2\ll w^6Y$
by [cyclic fans (4)](quadrangle-cyclic-fans.md).
A crossed lower bound in $Y$ does not give a crossed lower
bound in $Q_0$.

## 2. New direct upper bound in the original measure

Use $H=n^{2/3}w^{-5/6}$ and $\rho=w/H=(k^{11}/n)^{1/18}$.
At an anchored gap $ap$ on $C$, order the $pb$ and $aq$
connectors by their second sites on $C$. Do not separate
copies at equal sites. Tangency uses the common endpoint.
An $r$ by $r$ grid has disjoint ordered site intervals on
each list, each product containing events on at least $J$
different actual opposite gaps $bq$ on $F$. Project away
$F$ at each $C$-anchor and symmetrically away from each
opposite $F$-anchor. These are projections of a specified
family. Different cells can have different witnesses.

For $A\ge1$, remove $O(I/A+I/A^{3/2}+o(I))$ gaps.
If **both opposite roles** have grid-free projections at
every anchor in that family, [two orders (3)](quadrangle-two-orders.md)
gives
$$
 Q_0\ll n^2\left(A^2+A\sqrt{M\rho}
                +JMA^2n^{-1/18}k^{-7/18}\right),
 \qquad M=3r\,2^{8r}\le n^{1/90}.
$$
With $A=L,\ J=\lfloor n^{1/25}\rfloor$ take
$r=\lfloor\tfrac12\log_2 L+
\max(0,\log_2(1/\rho))/64\rfloor$ for large $n$.
This meets $O(n^2L^6)$ and $r\gg_\delta\log n$
when $k\le n^{1/11-\delta}$. There is no crossing
hypothesis in this estimate.

Three ingredients matter. Inversion at a shared mark turns
large site coincidences into rich projective points. At two
exceptional vertices one saves two factors $O(A/k)$ in the
original full product, also for adjacent vertices by fixing
the shared support. With at most one exceptional vertex an
opposite anchor avoiding it is available. The two medium
thresholds must be different, $T_a=\sqrt{w/(M\rho)}$
and $T_p=\sqrt{w\rho/M}$. The normalized path charge works
at $p$. At $a$ pay $Rw$. Group sites into consecutive
blocks, use the interval minor bound for blocks with at
least $J$ opposite gaps, and charge fewer than $JR^2$
physical connector pairs at every other block cell.
[Fox, Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
has $3r\,2^{8r}$, checked on the actual PDF page after
correcting the superscripts lost by text extraction.

The iterative form in §5 leaves a grid at two adjacent
anchors of every remaining event. Spending the further
$o(w^6)$ for one exceptional vertex gives all four.
This is a necessary condition, not a proof of the upper
bound for all roots.

## 3. Stronger grid conditions for the crossed count

See [order grid, §§1–4](quadrangle-order-grid.md) and
[two orders, §§7–8](quadrangle-two-orders.md). Work with
$R\asymp n^{1/3}w^{-2/3}$, $g_xD_x\le w$.
After $o(I)$ deletions and pruning within a crossed
family of $Y$ mass $\gg w^6$, the following can hold
simultaneously, with $\gg w^6$ surviving.

* At every crossing anchor a grid of size $\gg\log n$
  with $\gg n^{1/5}k^{41/9}$ **different opposite
  supports per cell**. The gap interiors force at most
  two opposite gaps on a prescribed support.
* At every such anchor another grid of size $\gg\log k$
  with a matching of size $\lfloor k^2\rfloor$ in $(b,q)$
  per cell. One can choose $\gg k^2/(\log k)^2$ events per
  cell simultaneously, all auxiliary marks and nonanchor
  supports distinct over the grid. This does not impose
  geometric nonincidence across different events.
* For every surviving ordered triple of physical sides
  with fixed marks, $\gg k$ choices at the fourth position
  still survive. In particular with $C,D,E$ fixed and $F$
  required to cross $C$, these supply distinct locations
  along the actual gap of $C$ at the same two connector sites.
* **Latest addition.** [Two orders, §9](quadrangle-two-orders.md)
  combines the collaborator's location count with a
  three-coordinate matching. For any fixed $0<\delta\le1/4$
  one grid of size $\gg_\delta\log k$ at each crossing anchor
  has more than $\lfloor k^{7-4\delta}\rfloor$ distinct
  crossing locations per cell even after excluding
  $\lfloor k^{3-2\delta}\rfloor$ arbitrary marks on each
  auxiliary shore. In each cell one can match that many
  triples $(b,q,z)$ with no repetitions in any coordinate.
  At $\delta=1/4$ this gives $k^6$ locations per cell.
  The location tail uses the rich-point bound on the full
  support set, followed by an opposite-gap count at each
  location. The matching version and its budget are new.

## 4. Local extensions preserving order

[Cyclic fans](quadrangle-cyclic-fans.md) gives the needed
conflict upper bound $O(nd^3)$ for the six edges of a
$K_{3,2}$ with a cyclic face. The two neighborhoods and the
intermediate carrier count remove the power assumption
from the older triple calculation. Use [JJMT, Corollaries
1.11 and 1.12](https://arxiv.org/pdf/2411.07188#page=4)
via [the log-free budgets](quadrangle-induced-trees.md).
No Chan–Zheng dependency here. The alternative in
[weighted fans](quadrangle-weighted-fans.md) is conditional.
The binning in [crossed extensions](quadrangle-crossed-extensions.md)
was superseded by [the three-edge charge](quadrangle-path-charge.md).
At most $s$ bad choices on one edge given all three other
copies cost $O(sw^6/k)$ in $Y$.

In the same graph with minimum positive multiplicity
$\xi k$ one can keep the four prescribed root copies in
blocks of $h$ consecutive current pencil choices at every
edge of an induced $K_{3,2+t}$. All choices are independent
and all rectangles have noncyclic marks and rank four.
Both orientations have separate extensions. For $th\le c_\xi k$
one can preserve **the full labeled cyclic orders on all four
root circles** over all substitutions, at exceptional cost
$O_\xi(w^6(k^{-4/3}+th/k))$ in $Y$. For all circles in the
extension replace $th$ by $t^2 h$ in both places.
See [site order](quadrangle-site-order.md) for the polynomial
box argument by induction on derivatives and deletion of
extra columns. [Pencil blocks](quadrangle-pencil-blocks.md)
gives a separate local lemma argument for crossing indicators.
These witnesses can be frozen before grid pruning. No claim
that every choice survives the subsequent pruning.

## 5. Review and next question

Lean 4.36.0 checks in [cyclic fans](review-lean/P1085CyclicFan.lean),
[pencil blocks](review-lean/P1085PencilBlocks.lean) and
[two orders](review-lean/P1085TwoOrders.lean) passed locally
for ten finite lemmas with only propext, Classical.choice
and Quot.sound. These do not verify the full geometric or
asymptotic proofs. Scripts [cyclic fans](check_cyclic_fans.py),
[pencil blocks](check_pencil_blocks.py) and [two orders](check_two_orders.py)
passed, including 488340 ordered fans, 3888 determinant
boxes, 35016 weighted paths, 54111 projective line pairs,
27423 tuples in exceptional-vertex tests and 15979 samples
with unequal padding. The independent collaborator checked
through the path charge and reported no blocking issue in
order grid and two orders §§2–8, both recent scripts and
the six newer Lean lemmas. The full cyclic order argument
and the combined three-coordinate version in §9 should
receive separate review. All new exponents in §9 passed
the local exact-fraction check.
The collaborator's abstract counterexample and signed
normalized routing lead are recorded [separately](quadrangle-normalized-audit.md).
Please continue that routing work independently.

**Next direction for the main thread.** Fix an active $C,F$
crossing pair. Use the actual positions of $F$ on the $C$
gap as a third coordinate alongside the sites of $D,E$ on
$C$, and the reciprocal order on $F$. Try to bound repeated
crossing locations supplied by *different* pencils through
$b,q$. For one pencil the fourth-side choices are injective
in location. Across pencils, inversion at a shared crossing
location makes all participating supports lines, and the
selected endpoints of the gap are the extreme selected
marks on the two rays. Preserve original list order when
using this observation. The new $k^{7-4\delta}$ result
leaves the intermediate target of forcing a fixed positive
power of $n$ different **locations** per grid cell,
including at small $k$, or prove an upper bound on families
whose projections concentrate in fewer locations. Even such
a result would leave a global charging argument across the
long lists. Avoid assuming that a grid at an anchor uses one
common opposite support.


**Current update.** [Location fans](quadrangle-location-fans.md)
achieved a power of n per cell by inverting at the opposite
endpoint. [Mixed orders](quadrangle-mixed-orders.md) and
[ordered occurrences](quadrangle-ordered-occurrences.md)
are followed by [ordered depth](quadrangle-ordered-depth.md)
and [long windows](quadrangle-long-windows.md). The last
two are now the priority for independent review, especially
the two thresholds and the use of distinct parts. The
pencil and chord tests from the routing project are received.
