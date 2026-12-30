# How many original occurrences can lack the ordered crossing grids?

This upgrades the [occurrence estimate](quadrangle-occurrence-tail.md)
to a simultaneous restriction on the orders along the original
cyclic lists. The count is at the point-line scale. It does
not bound the number of occurrences passing the test.

## 1. Statement

Use $n$ planar marks and any chosen family of $c\le n$
distinct circles with selected cyclic lists. Set
$P=(c^2/n)^{1/3}$, $0<g_x\le1$ and
$\sum_x1/g_x\le C_0 n$. A gap is an actual consecutive
gap, even if neighboring occurrences are later excluded.
Use precisely the full-rank crossed events of
[occurrence tail §1](quadrangle-occurrence-tail.md)
with the four factors $g$. They have four distinct marks,
exactly the prescribed incidences, noncyclic marks and
a chosen single transverse crossing $z$ of two opposite
gap interiors. Use each ordered assignment only once.
All the positions are among the $c$ chosen supports.

For $c>n^{3/4}$ take $\alpha=1/48$ and
$$
 \begin{split}
 s&=\lfloor P^\alpha\rfloor,\quad
 r=\lfloor(\log_2 P)/432\rfloor,\quad
 J_z=\lfloor P^{2\alpha}\rfloor,\quad J_F=\lfloor P^{1/2}\rfloor,\\
 K_z&=\lfloor P^{2/5}\rfloor,\qquad K_q=\lfloor P^{1/4}\rfloor .
 \end{split}                                                 \tag{1}
$$
Assume sufficiently large $n$. The smaller $c$ case needs
no tests. Fix any integer $J\ge1$. Start with all the events
above. Apply any sequence of the following erasures to
exhaustion. The tests use events currently remaining.

* **At a crossing anchor.** Fix the physical gap and its
  ordered role on $C$. Its two connector lists are ordered
  by second sites on $C$ without splitting ties, as in
  [location fans](quadrangle-location-fans.md). Inside
  a specified subfamily a grid has $r$ disjoint ordered site
  intervals on each axis. In each product cell its events
  cannot be covered by $\le J_z$ crossing locations and
  $\le J_F$ actual opposite gaps. Either coordinate covers
  an event. Erase all events at this anchor in its role
  if they can be partitioned into at most $2s$ subfamilies
  each having no such grid. As in location fans §4, at a
  surviving active anchor at least $s$ disjoint subintervals
  of the **open gap** each carry a grid. The site intervals
  need not coincide between grids.
* **At an adjacent pair.** Fix a crossing copy $ap$ and a
  connector $pb$, with their ordered roles. Erase the current
  fiber if its events can be covered by $\le K_q$ values
  of the last mark $q$ and $\le K_z$ locations $z$. Allow
  this test in all four adjacent positions. Thus in an
  active fiber even excluding $K_q$ arbitrary last marks
  leaves more than $K_z$ different locations on the same
  physical arc.
* **At three fixed copies.** With ordered marks and three
  actual copies fixed, erase the fiber if it has at most
  $J$ remaining choices at the last edge. Allow each position.

All the tests are monotone in the event set. The process is
finite. It does not erase every event at a gap merely because
one role is not available there. For each physical gap let
$L_\times,L_\circ$ denote its two role loads, crossing and
completing, in the **common final event family**, summed over
orientations.

Let $E(\tau)$ count the original incidences $(x,C)$ at which
neither incident gap has both $L_\times>\tau$ and
$L_\circ>\tau$. Include occurrences on short lists where
gaps are unusable. For every $\tau\ge0$,
$$
 \boxed{ E(\tau)\ll_{C_0} n+J^{1/3}(nc)^{2/3}
                       +(\tau n^4 c^2)^{1/5}. }              \tag{2}
$$
In particular for $J=1$, $\tau=0$ the scale is
$O(n+(nc)^{2/3})$. At $c=n$ the disjoint-interval
count is $\lfloor n^{1/144}\rfloor$ and each grid cell
requires more than $\lfloor n^{1/72}\rfloor$ distinct
crossing locations even after banning $\lfloor n^{1/6}\rfloor$
opposite gaps. There is no assumption of comparability between
the lengths of two different circular intervals.

## 2. Restricting after the actual pruning [PROOF]

For $c\le n^{3/4}$ even the total selected incidences
satisfy (2) by [induced extensions §1](quadrangle-induced-trees.md).
Suppose $c>n^{3/4}$ and let $\mathcal E$ be the set counted
on the left of (2), $e=|\mathcal E|$. Unless the first two
terms suffice, assume
$$
 W=e/n,\qquad \kappa=e^3/(n^2c^2)=(W/P)^3\ge C_1 J
$$
for $C_1$ as large as needed depending on $C_0$.
Here $P\ge n^{1/6}$ and $c\ge P^3$. Let $\mathcal N$
consist of all physical gaps incident to these occurrences,
with degrees $d_x$ and at most $2e$ copies. Use the auxiliary
weights
$$
 f_x=\min(g_x,W/d_x)
$$
at positive degrees and $f_x=g_x$ otherwise. We have
$\sum 1/f_x\le(C_0+4)n$ and $f_xd_x\le W$. The $g$ loads
always dominate the $f$ loads.

The lower bound [occurrence tail §2](quadrangle-occurrence-tail.md)
applied with $f$ supplies $\mathcal G\subseteq\mathcal N$
of size $\ge e/3$, every restriction of size $\ge e/6$
giving four-factor weight $\gg_{C_0} eW^2\kappa$ **before**
the event erasures. We will also use this assertion at any
fixed smaller positive fraction such as $e/8$. This follows
by the same proof, replacing $e/48$ by $e/64$ in its branch
selection, taking the lower multiplicity constant smaller
and $C_1$ larger. All the error comparisons there have strict
power margins. We can therefore exclude $o(e)$ additional
gaps from $\mathcal G$.

The point of taking $\mathcal E$ **after** the pruning is
that every deletion certificate restricts to the corresponding
subfamily on these gaps. Each ordered fiber emptied by a
rule can be charged only once for that rule. A grid-free
partition for an anchor restricts to one on the remaining
events. The lists only lose entries. The old order and
cuts are inherited, and an interval minor in the restriction
would give one in the original by filling back the lost
positions. Likewise a cover of a fiber still covers the
restricted events. In bounding the erased mass we may thus
measure all richness, ties and degrees locally to these
gaps. We do not rerun the process on a smaller family and
assume it gives the same answer.

## 3. Uniform cutoffs at $P$ [PROOF with the earlier literature inputs]

Use
$$
 R=\lceil P^{1/3+\alpha/4}\rceil,\quad
 T=P^{2/3+\alpha},\quad t=P^{1/6+\alpha},\quad
 B=\lceil P^{2/3-3\alpha}\rceil .
$$
We record the exponents for the imbalanced case. By the
[log-free lens bound](quadrangle-induced-trees.md) based
on [JJMT Corollary 1.11](https://arxiv.org/pdf/2411.07188#page=4),
gaps in pairs of multiplicity exceeding $R$ cost
$O(c+c^{3/2}/R^{3/2})=o(nP)=o(e)$, since $c\ge P^3$
and $nP=c^2/P^2$. Apply this to minor gaps, with the
usual closed-arc coloring. Remove gaps incident with marks
of full incidence degree $\ge P^{6/5}$, and those containing
a support intersection of that degree in their interiors.
By the rich-point count [two orders (4)](quadrangle-two-orders.md)
the total cost is
$$
 O(c\log(2c)+c^2/P^{12/5}+c^{9/5}/P^{36/25})=o(nP).
$$
Indeed the last ratio is bounded by $P^{14/25}c^{-1/5}
\le P^{-1/25}$. Interior disjointness and at most two
incident gaps per mark on one support justify both charges.
Now every used endpoint has $O(P^{6/5})$ line degree after
inversion, while $B^2\gg P^{6/5}$ with strict margin
$4/3-6\alpha-6/5=1/120$.

The mass of events crossing at points with degree in
$[T,P^{6/5})$ is at most
$$
 O(R^2(c P^{6/5}+c^2/T+c^{9/5}/T^{1/5}))
        \ll R^2 c^2/T=o(eW^2\kappa),
$$
since $T\le c^{1/4}$, $c\ge P^3$ and
$eW^2\kappa=c^2\kappa^2$. Next apply the endpoint
incidence bound [location fans (2)](quadrangle-location-fans.md)
inside the restricted gaps. The cost of the $d_b(z)\ge t$
test at any crossing endpoint is
$$
 O(R^2 T e(1+W/t^2))=o(eW^2\kappa).
$$
For the two terms it suffices to check
$R^2 T/P^2\ll P^{-2/3+3\alpha/2}$ and
$R^2 T/(P t^2)\ll P^{-\alpha/2}$.
These are upper estimates on events irrespective of how
they were erased.

## 4. Paying for tied sites without a maximum per anchor [PROOF]

At a mark $p$ invert all current supports there to a family
of $m_p\le d_p$ lines, including parallelism in the projective
completion. The points incident to at least
$\max(2,\lceil\sqrt{2m_p}\rceil)$ lines have $O(m_p)$
total incidences by [order grid §2](quadrangle-order-grid.md).
For the oriented anchor $h=ap$ let $A_{h,p}$ count such
points on its own line. We have
$$
                     \sum_{h,p} A_{h,p}\ll e
$$
including both orientations. No anchor deletion is needed.

At this anchor ignore events where $pb$ hits such a site.
For any $b$ off the supporting circle of $h$ there are
at most $A_{h,p}$ choices of $pb$ by uniqueness through
three points or the parallel test. With $m_{xy}$ the
current multiplicities, the total ignored cost for this
particular $h$ is at most
$$
 A_{h,p}\, f_a f_p\sum_q f_q m_{aq}
                     \sum_b f_b m_{qb}\le A_{h,p} W^2 .
$$
Thus the cost over all anchors and all roles is $O(eW^2)$.
This avoids paying separately for the largest number of
large sites on a line and works on the restricted system.
All remaining site classes have $O(P^{3/5})<B$ copies
for large $n$.

## 5. All erasures and the two roles [PROOF]

For the first rule repeat [location fans §§3–4](quadrangle-location-fans.md)
with these blocks, using $M=3r\,2^{8r}\ll P^\alpha$
by [Fox Theorem 13](https://arxiv.org/pdf/1310.8378#page=9).
Here and below the list sizes can be bounded by $d_a,d_p$.
Apart from the preceding costs, the loss divided by
$eW^2\kappa$ is
$$
 O\left(\frac{sMRB}{W\kappa}
      + \frac{s J_F R^2}{B^2\kappa}
      + \frac{s J_z t R}{B\kappa}\right)=o(1).
$$
The three powers of $P$ at $W=P,\kappa=1$ are at most
$-3\alpha/4,\ -1/6+15\alpha/2,\ -1/6+29\alpha/4$,
respectively. These are all negative.

For the second rule there are $O(eW)$ weighted adjacent
pairs, using $\sum f_p d_p^2\le4eW$. With such a pair
fixed, one value of $q$ allows $R^2$ choices. One value
of $z$ allows $tR$ by §3. Hence these tests cost at most
$$
 O(eW(K_q R^2+K_z t R))=o(eW^2\kappa)
$$
since $1/4+2/3+\alpha/2<1$ and
$2/5+1/2+5\alpha/4<1$. For the third rule use
[the three-edge charge](quadrangle-path-charge.md) on
the restricted graph to pay $O(J eW^2)$.

We have thus bounded all erased mass inside the restricted
family by $O(J eW^2)+o(eW^2\kappa)$. For every gap left
in the lower-bound graph choose one role whose final load
is at most $\tau$, possible since the gap belongs to
$\mathcal N$. A most frequent role gives $\mathcal H$
of size $\ge e/8$ after the $o(e)$ exclusions. The initial
lower bound on $\mathcal H$ is $\gg_{C_0} eW^2\kappa$.
Choose $C_1$ sufficiently large. At least a fixed fraction
of this bound remains, yet the final $f$-weight there is
$O(e\tau)$ since the events use that same role. Thus
$e^5\ll_{C_0}\tau n^4 c^2$. This proves (2).
