# A matching of problematic short chords on every cyclic list

Local manuscript continuing [the strip estimate](quadrangle-strip.md)
and [carrier pruning](quadrangle-carrier-pruning.md).
A carrier is any ordinary circle or straight line.

## Result [PROOF using the previous incidence estimates]

Start with the original selected incidences in the planar excess range,
$I=nw$, $w/(n^{1/3}L)\to\infty$, $L=\max(1,\log\log n)$,
$\ell=\log(2n)$. Consider **all** forward arcs spanning one, two or
three original gaps. There are at most $3I$ of them. One can discard
$o(I)$ occurrences from this enlarged system and prepare a set of
forbidden pairs on each list with the following properties.

* The forbidden pairs on each list form a matching.
* For **any** later choice of permitted, nondiscarded arcs, all
  carriers through a chosen side $xy$ have at most
  $t=n^{1/6-1/2000}$ distinct neighbors of $x$ on the carrier,
  and likewise at $y$, in the graph of chosen arcs.
* On every list of even length one can retain one mark in each
  consecutive block of two and no forbidden pair. An odd last
  mark can be omitted. Apart from one boundary gap per list,
  the resulting successive pairs span at most three original gaps.
  After discarding unusable arcs the resulting graph still has at
  least $I/2-o(I)$ gap copies.

This is a way of choosing **new** cyclic lists for an excess
contradiction. It does not redefine the original marked quadrangle
weight. The matching assertion itself includes the genuine original
one-step edges.

## 1. Small balls in a preliminary graph

Use the full-degree and rich-lens cutoffs
$$
 H=n^{2/3}w^{-5/6}\ell,\qquad
 R_*=\left\lceil(n^{1/2}\ell^2/w)^{2/3}\right\rceil .
$$
Delete the marks of full incidence degree above $H$ from use as
endpoints, retaining their original positions. Short lists of length
less than seven cost $O(n)$ incidences. Discard candidate arcs of
central turn at least $\pi$. There are $O(n)$ of these since the
sum of all candidate turns is at most $12\pi$ per list. Also
discard candidate pairs of multiplicity exceeding $R_*$. This costs
$o(I)$ by the lens estimate as in [the trace note](quadrangle-rich-traces.md).
To justify the application, on a list the closed candidate arcs
overlap only boundedly. The graph joining indices whose closed
arcs meet has bounded degree since each arc spans at most three gaps.
Color it properly using an absolute constant number $c_1$ of colors.
Short arcs realizing the same physical pair on this list are unique.
For each heavy pair keep its largest color class, apply the
nonoverlapping lens estimate separately per color with threshold
$\lfloor R_*/c_1\rfloor$, and multiply the bound by $c_1$.
All hidden constants are absolute. The bound used is
[Ezra, Raz, Sharir and Zahl, Theorem 1](https://arxiv.org/pdf/2012.04204).

For the graph metric use the **one-step** graph. Use
[the long-route estimate, §5](quadrangle-rich-traces.md) or
apply its greedy packing directly to the original one-step graph
with cap $\lceil w^3/(n\ell^5)\rceil$. Only ordinary marked-vertex
switches are needed. We use the latter choice so that all losses
so far are $o(I)$. For any fixed sufficiently large integer $r_*$,
discard $o(I)$ physical gaps to obtain a graph $G_0$ with closed
balls $B_s(x)$ satisfying, for $s\le r_*$,
$$
 \sum_x |B_s(x)|\ll \ell^{10/3}n^2/w^2,\qquad
 \max_x |B_s(x)|\ll n^{7/18}\ell^5 . \tag{1}
$$
Indeed the number of packed routes is
$O(nk+n^{4/3}k^{1/3})$ for that cap $k$. Each uses at most
$r_*$ gaps and any residual reachable pair is saturated. The
first bound follows. Before the maximum cutoff there are at most
$O(n^{17/18}\ell^{-5/3})$ exceptional vertices at radius $r_*$.
Deleting their incident edges costs $o(I)$ by the point-circle
estimate in the trace note. Delete also any one-step gap whose
vertex was removed above. Require every remaining candidate arc
to be traversable on its own list in $G_0$. Every deletion of
a one-step gap obstructs at most six candidate occurrences.
The balls in (1) are now frozen, even if further deletions are made.

## 2. A global bound for local carrier lists

Let $\mathcal J_x$ contain all carriers through $x$ having at least
$t$ distinct marks in $B_6(x)$ and put $j_x=|\mathcal J_x|$.
We claim
$$
 \sum_x j_x \ll n^{1+1/400}. \tag{2}
$$
The lists may count the same carrier at many marks. The important
point is to count their incidences over a larger graph ball.

Put $\delta=1/2000$ and choose one of the finitely many radii
$s=6,18,54,\ldots,6\cdot3^{2000}$ at each $x$ so that
$$
 |B_{3s}(x)|\le n^\delta |B_s(x)|.
$$
Otherwise growth over 2001 steps would exceed $n$. Choose
$r_*\ge 6\cdot 3^{2001}$ once and for all in (1). Equivalently,
one can use the growing radius of the trace note once it exceeds
this fixed number. The constants are asymptotic and this choice
does not give a practical finite threshold.

For $y\in B_s(x)$ we have
$B_6(x)\subseteq B_{2s}(y)\subseteq B_{3s}(x)$.
Distribute each incidence $(x,J)$ equally to the marks of
$B_s(x)$. At a fixed recipient $y$ and a fixed radius $s$, put
$b=|B_{2s}(y)|$. The received amount is at most $n^\delta/b$
times the number of incidences of this $b$-point set with its
$t$-rich carriers. The rich-circle tail from the trace note and
the usual line estimate give at most
$$
 O\left(b\ell+b^2/t^2+b^3\ell/t^{9/2}\right)
$$
incidences by dyadic summation. Sum the resulting bound over $y$
and the fixed finite set of radii. By (1),
$$
 \sum_x j_x\ll n^\delta\ell^{10}
 \left(n+\frac{n^{4/3}}{t^2}
       +\frac{n^{4/3+7/18}}{t^{9/2}}\right).
$$
The three powers before $n^\delta$ are $1$, $1+2\delta$ and
$1-1/36+9\delta/2$, proving (2).

## 3. Repacking the endpoints with many labels

Remove candidate occurrences incident to vertices with
$j_x>n^{3/50}$. This costs $o(I)$ since the number of vertices
is $O(n^{1+1/400-3/50})$ and each has at most $6H$ incident
candidate copies. The exponent after division by $I$ is at most
$1/400-3/50+1/18<0$ apart from logarithms.

Put $A=\{x:j_x>n^{1/40}\}$. By (2),
$|A|\ll n^{1-9/400}$. Repeat the greedy packing on $G_0$, **only
for endpoint pairs in $A$**, with length at most six and cap
$k=\lceil w^3/n\rceil$. In the drawing the only vertices needed
are the endpoints in $A$. At other marks use the same local
routing disks as for internal switches. The crossing budget is
$O(n^2)$ even if a route goes through another point of $A$.
Consequently
$$
 F\ll k|A|+k^{1/3}(|A|n)^{2/3}=o(I).
$$
Here $k|A|/I\ll w^2/n=o(1)$ and the other ratio is
$O(n^{-3/200})$. Delete the consumed gaps and any candidates
using them. The number of ordered distinct surviving reachable
pairs in $A$ at distance at most six is now
$$
 O\left(|A|+ (n^2/w^2)n^{-3/200}\right). \tag{3}
$$
This step is separate from the construction of $\mathcal J_x$.
No recalculation of those lists is permitted.

## 4. Two different labels cost few paths

Label a remaining pair $xy$ by **all** carriers through $x,y$
having at least $t$ marks in either $B_3(x)$ or $B_3(y)$.
Every such label is in both $\mathcal J_x,\mathcal J_y$, since
the candidate spans at most three surviving steps. There is no
requirement that every pair have a label.

Count two-step choices of candidate copies $ax,xb$ with $a\ne b$
for which there exist distinct labels $J$ on $ax$ and $J'$ on $xb$.
For fixed $a,b$ the number is at most $2j_a j_b R_*^2$, since
$x$ is in the intersection of two distinct carriers. For pairs
not both in $A$, use (1) at radius six and
$j_a j_b\le n^{3/50+1/40}$. For both in $A$, use (3) and
$j_a j_b\le n^{6/50}$. Since $R_*^2\ll n^{2/9}\ell^{8/3}$,
the resulting count is
$$
 O\left(n^{4/3+2/9+3/50+1/40}\ell^6+
 n^{4/3-3/200+2/9+6/50}\ell^6\right)=o(Iw). \tag{4}
$$
The margins below $5/3$ are $1/9-17/200$ and
$1/9-21/200=11/1800$, respectively. The $|A|$ term is smaller.
Choices with $a=b$ cost at most $O(I R_*)=o(Iw)$.

At each vertex consider the list of incident labeled gap copies
and assign one arbitrary available label to each physical pair
consistently at both ends. Write $d_x$ for the number of such
copies and $h_x$ for the largest label count at $x$, zero for
an empty list. At least $d_x(d_x-h_x)$ ordered pairs use distinct
assigned labels. Thus by (4)
$$
 \sum_x(d_x-h_x)\le
 \sqrt{n\sum_x d_x(d_x-h_x)}=o(I).
$$
Discard copies that do not use a most frequent label chosen once
at each end. All remaining labeled edges have matching vertex
labels. This operation deletes only $o(I)$ candidate occurrences.

## 5. From local labels to a matching

A chosen vertex label can itself be one of the original supporting
circles. The number of pairs $(x,G)$ where the label at $x$ is $G$
is at most $n$. Discard the at most six incident candidate copies
per such occurrence. On any circle $G$ at any one of its marks
$x$, all remaining labeled pairs from $x$ lie on a single other
carrier. That carrier meets $G$ at $x$ and at most one other
point. Thus on each original list the labeled pairs form a matching.
Declare precisely these pairs forbidden.

Every remaining permitted edge has **no** label. If one of its
ends $x$ had at least $t$ distinct neighbors on any carrier through
this edge, all such neighbors would already lie in $B_3(x)$, making
it a labeled pair before the last deletions. This proves the
claimed uniform conclusion for every subsequent subgraph.

For selection, group positions on each linearized list into
consecutive blocks of two, omitting a final singleton. On the
remaining positions the block pairs and the forbidden pairs form
a union of two matchings. Every cycle alternates and is even.
Two-color the union and keep one color class. Exactly one mark
per block survives. Consecutive selections between blocks span
one to three original gaps and avoid the forbidden matching.
Leave the one wraparound unused. The price for all previously
discarded candidates remains $o(I)$, since each selected gap
corresponds to at most one such occurrence. This proves the result.

## 6. Consequence for the actual crossing sum

Use the new lists only here. Apply the original length-two greedy
packing with cap $k=\lceil c w^3/n\rceil$ to the retained successive
gaps of §5, using $w$ as the old numerical scale and $c>0$ a
sufficiently small absolute constant. The number consumed is
$O(kn+k^{1/3}n^{4/3})$. Delete surviving endpoint pairs with fewer
than $k$ remaining copies. Their cost is bounded by the same
expression via the residual support bound. These two costs together
are below $I/100$ for small enough $c$ and large $n$. Delete gaps
containing horizontal extrema for a generic projection at cost $O(n)$.
Apply the low-pair deletion last so every remaining nonzero pair
has at least $k$ copies. These are all consecutive gaps on the
new lists and do not overlap on any supporting circle. No new
adjacencies are made by these further deletions.

Let $m_{xy}$ count surviving copies of the new gaps. The number of
paired occurrences with both incident gaps surviving is $\gg I$.
The support of distances up to two is $O(n^2/w^2)$. Use **unit
weights** for this separate necessary raw crossing count, so it
does not depend on the old degree at a new endpoint. Specifically
$\sum_{a:+,b:-} Z_{ab}\ge\sum_p N_p^2\gg I^2/n=Iw$
and $\sum Z_{ab}^2\gg w^6$ with $N_p$ as in
[the strip argument, §5](quadrangle-strip.md). The repetition
and endpoint errors cost $O(R_*^2 H I)=o(n^2)$, using
$\sum_x d_x^2\le H I$ for the marked degrees on the remaining
marks. For endpoint events with omitted incidences use instead
$\sum d_{x,\mathrm{full}}^2\ll n^{19/11}\ell^{4/11}$ on the
remaining points as in the strip note. Both estimates have
strict power savings. Therefore there are $\Omega(w^6)$ raw
four-copy events with a single transverse crossing on the specified
opposite pair.

**Cyclic events are negligible absolutely.** For any carrier
through $x$ with at least one incident gap of this graph, the
weight $M_x$ from [carrier pruning](quadrangle-carrier-pruning.md)
is at most $R_*t$. The cubic moment proof there, with this cutoff
at every vertex, bounds *all* cyclic events by
$$
 O\big(I R_*^2 H\ell + I R_*^3 t^2\big)=o(n^2).
$$
Indeed the two terms are at most
$O(n^{35/18}\ell^{14/3}+n^{2-1/1000}\ell^4)$ after using
$w\ge n^{1/3}$. The strip does not need to be rerun after
this subtraction.

For a noncyclic event, a crossing support containing an extra
vertex shares a remaining mark with the opposite crossing circle.
The number of such ordered crossing gap pairs is at most a constant
times $\sum_x d_{x,\mathrm{full}}^2$ since two circles meet at
most twice. This costs $o(n^2)$ even after multiplication by $R_*^2$.
Fix the two crossing copies in all other cases. Each completion
has at least $k$ choices whenever available, since a tag constrains
only the order of the endpoints. Each completion pencil loses at
most two circles to extra vertices. Once three valid circles have
been chosen, at most one last choice gives singular slack by the
original four-column argument. Thus at least a $1-O(1/k)$
fraction of the remaining raw events has the required four distinct
circles, eight zeros and full rank. This is a relative estimate on
the actual remaining count, which is sufficient for the lower bound.

In particular the planar excess hypothesis forces $\Omega(w^6)$
**full-rank, transversely crossing** four-copy events on sublists
spanning at most three original gaps per side. This remains true
after any sufficiently small fixed fraction of additional physical
gap deletions if the low-pair cutoff is repeated, charging those
newly sparse pairs to the lost copies at half the former cutoff.
The argument uses **neither** a new value for an old $W_{ab}$
**nor** a claim that the new raw events are a subset of the
originally weighted ones. They give a separate necessary condition
for excess. The high-completion crossing upper bound is open.
