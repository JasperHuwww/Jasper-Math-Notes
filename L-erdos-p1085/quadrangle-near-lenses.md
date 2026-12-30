# Two intersections near specified positions, in original weight

The collaborator proposed sampling poles and isolating
lenses at second crossings. In particular this gives the
first line of (3) below on actual opposite crossings.
The more general position count yields bounds even when
the two original gaps need not cross. The two circles
must still have two distinct common points. All distances
below are in **cyclic indices on the original lists**.

## 1. Weighted cutting estimate [LIT + PROOF]

Consider weighted records, each with two distinct poles
among at most $n$ circles, with both intersections of
the poles distinct, and one distinguished original
gap on each. Suppose

* the total weight per unordered pole pair is $\le A$,
* the total weight per distinguished physical gap on
  either pole is $\le H$.

For an integer $B\ge1$ say the record is near if on each
pole both intersections lie in the union of closed gaps
at cyclic distance at most $B$ from its distinguished gap.
Let $W$ be the near weight. Then
$$
      W\ll \min\{n^2 A,\ n^{3/2}\sqrt{A B H}\}.              \tag{1}
$$
This formulation includes different orientations, ties
at marked points and intersections on complementary
branches. The caps apply to actual weighted records.

Assume $A,H>0$, and restrict to the near records. On
each pole choose a closed arc joining the intersections
inside the indicated window. Such an arc exists by
connectedness, also if the window covers the whole list.
If arcs from two records share a point on a common pole,
the two distinguished positions there differ by at most
$2B+1$ cyclic indices. Thus, dividing weights by $A$, a
record conflicts with weight $\le \Delta=C B H/A$ on
other pairs. The **same** pair will never be drawn twice.

Take $p=\min(1,1/(2\Delta))$. If $np<1$ the first
bound of (1) implies the second up to an absolute factor.
Otherwise sample circles independently at rate $p$, and
independently for each unordered pair sample at most one
record with probabilities its divided weights. Keep it
only if both circles were sampled. Conditional on retaining
one record, any competing pair sharing a pole requires
one more sampled circle. The expected number of conflicts
is at most $p\Delta\le1/2$. Consequently the expected
number of isolated records is at least $p^2 W/(2A)$.

For a sample of size $N$, each isolated record requires
a separate cut in a decomposition into pseudosegments.
Otherwise one uncut piece on each of its two poles would
contain both intersections. Count piece endpoints as
well, so cuts at an intersection are covered. Assigned
closed arcs on a shared support are disjoint, and the
argument does not need shorter arcs. If necessary use a
small simultaneous generic perturbation as in
[cutting transfer §1](quadrangle-cutting-transfer.md),
since the two intersections of each assigned pair are
transverse. By [Janzer, Janzer, Methuku and Tardos,
Corollary 1.11](https://arxiv.org/pdf/2411.07188#page=4)
the cost is $O(N^{3/2})$. Its expectation is
$O((np)^{3/2})$ by the second moment and $np\ge1$.
This gives $W\ll n^{3/2} A/\sqrt p$.

For $\Delta<1/2$ one small detail is essential. For
each fixed pair, either intersection specifies on either
pole a list of at most $2B+2$ possible distinguished gaps.
Its near weight is thus $\le(2B+2)H$. At the start we
may replace $A$ by $\min(A,4BH)$ and use this improved
cap throughout. Then $\Delta$ is bounded below. This
proves (1) also for a very loose input cap $A$.

## 2. Original opposite pairs [PROOF]

Use $Q_0$, the frozen original weights, $w=I/n$,
$k=w^3/n$, $X=n^{1/9}k^{-11/9}$ and $R\asymp_\delta Xk$.
Drop pairs above this last cap at cost at most $\delta I$
using [induced extensions §1](quadrangle-induced-trees.md).
Take the distinguished gaps to be two opposite sides of
the root. The gap load is $H\ll wU\ll w^2k$.

Suppose that, for each fixed unordered pole pair, there
are at most $J$ different choices for the ordered pair
of opposite physical gaps among the records tested.
Then $A\ll JR^2$ since those gaps fix all marks up
to a bounded number of assignments. There are at most
$R$ choices per connector and the original weight is
at most one. From (1),
$$
      \boxed{\quad Q_0({\rm near})\ll_\delta
                     n^2 \sqrt{BJ/X} .\quad}                \tag{2}
$$
Indeed $R^2 w^2 k/n\asymp_\delta 1/X$. This is a
**direct original-weight upper bound**. No Cauchy
comparison with an auxiliary crossing measure is used.

For example, the following suffice for the target
$O_\delta(n^2 L^6)$, $L=\max(1,\log\log n)$, in addition
to both intersections being in the $B$-windows.
In the first two lines the specified intersection may
itself be a marked point. The gap convention is closed.

| Additional restriction | $J$ suffices | Admissible $B$ up to constants |
|---|---:|---:|
| Each opposite gap contains an intersection | $O(1)$ | $X L^{12}$ |
| One opposite gap contains an intersection | $O(B)$ | $\sqrt X L^6$ |
| No further condition | $O(B^2)$ | $X^{1/3} L^4$ |

These counts follow from at most two gaps containing a
point on a list and the $O(B)$ choices within distance
$B$ of it. In particular the two gaps need not meet.
For any family of weight $\ge c w^6$ in each of the
three settings, a positive fraction must fail the near
test at respective scales
$$
         c' X k^4,\qquad c'\sqrt X k^2,\qquad
                   c' X^{1/3}k^{4/3},                       \tag{3}
$$
provided the records have two distinct intersections.
Here $c'$ is sufficiently small depending on $c,\delta$.
The first statement includes actual crossed roots.
These estimates apply to either opposite pair and finite
unions. They do not treat disjoint or tangent poles.
For an $o(I)$ deletion version take $BJ\le X L^{10}$
and decrease $\delta$ slowly as in
[return bound §4](quadrangle-return-bound.md).

## 3. Adjacent pairs [PROOF]

Take the two sides incident to the weighted intermediate
$p$. They have a common endpoint. Exclude tangency here.
The common endpoint specifies at most four ordered
choices of the two gaps per assignment. Sum the remaining
path with the frozen denominator, getting at most $U$
per such choice. Thus $A\ll U$, $H\ll wU$, giving
$$
           Q_0({\rm near\ at\ }p)\ll n^2 k^{3/2}\sqrt B.
$$
This estimate needs no improved multiplicity cap.
In particular $B=o(k)$ costs $o(w^6)$ at either
intermediate. At a diagonal endpoint $a$ the available
cap is instead $A\ll wR$, by summing $pb$ with
$\gamma_p D_p\le w$ and paying $R$ for $bq$.
This gives $O_\delta(n^2 k^{3/2}\sqrt{XB})$.
Neither estimate asserts that the second intersection
lies far away on **both** participating lists.

## 4. Auxiliary crossed events [PROOF]

For the four-factor events of
[return detours](quadrangle-return-detours.md) we have
$A\ll R^2$ and $H\ll w^2 R$. Both distinguished gaps
already contain the direct site $z$. Events whose other
site $z'$ is within $B$ positions on both poles have
total four-factor mass
$$
             O(n^{3/2}R^{3/2} w\sqrt B)
                       = O(w^6\sqrt B/k^2).                 \tag{4}
$$
Thus one can remove them at arbitrarily small fixed
fraction of $w^6$ for $B=\lfloor c_* k^4\rfloor$ with
$c_*$ sufficiently small. This permits a designated
pole where the second site uses a genuinely different
part of its original list. The argument for retaining
that condition in an entire product is given in
[return detours §9](quadrangle-return-detours.md).


## 5. Two useful variants [PROOF]

One may count indices on **any fixed sublist of active gaps**
on each pole, requiring each distinguished gap there to be
active. Replace a site in a missing run by its position
between the adjacent active entries. More precisely one
may use any connected window about the distinguished gap
reaching the intersections with at most $B$ intervening
active entries each way. Overlapping windows still force
the two distinguished entries within $2B+O(1)$ in this
sublist, and each intersection permits only $O(B)$
possible entries on that circle. Both parts of (1)
therefore still hold. The windows are connected arcs on
the actual circle even though the count skips entries.

Use the **same sublists** for the whole application.
If an interval were certified short on a different
sublist at each erasure, an arc chosen late might span
many earlier distinguished entries. For example, on a
linearly ordered segment one could remove successive
starts from left to right and always extend the arc
back to the leftmost boundary. All these intervals
overlap despite spanning only one remaining start.

**Capping a witness.** Suppose a fixed family of auxiliary
events has load $\gg_\delta w^6$ on every restriction
to at least $\delta I/2$ of its prepared positions.
For each set of at least $\delta I$ of them take a
submeasure of mass $c_\delta w^6$ capped by $w^2 k$
at each crossing gap. Greedily assign up to each
event's weight subject to the target and the two
capacities. If the target fails, at most
$2 c_\delta w^6/(w^2 k)=2 c_\delta I$ positions are
saturated. Delete them. Every remaining event on this
restriction was taken in full, contradicting the lower
bound for small $c_\delta$. This applies separately to
each restriction. The cap is never asserted for the
whole family.

On this witness (1) gives $O_\delta(n^2\sqrt{B/X})$
just as in (2). Taking $B=\lfloor c' X k^4\rfloor$
for sufficiently small $c'$ leaves a positive fraction
of the witness with the other site far on at least
one pole. This is the collaborator's improvement to (4).


## 6. Tangencies and the cutting exponent [PROOF]

The collaborator pointed out that (1) also includes
**tangencies** of distinct circles at a point in the two
windows. Use the proof with a singleton closed arc on
each pole for such a record. In a realized sample the
isolated assignments are disjoint closed sets on each
circle. Perturb all sampled radii independently by
$\pm\epsilon$, with equal probabilities and a common
sufficiently small positive $\epsilon$. Every isolated
external tangency becomes two transverse crossings near
the previous contact if both signs are positive. For
internal tangency use a negative sign on the larger
circle and a positive one on the smaller. These choices
each have probability $1/4$. For small enough $\epsilon$
the original transverse pairs persist in disjoint
neighborhoods of their assigned arcs, and every successful
formerly tangent pair can use two short arcs in the
corresponding neighborhoods. Thus at least a quarter of
the isolated count can be realized simultaneously at
two distinct intersections per successful pair. The
cutting argument is unchanged up to constants. This
proves the same upper estimates in §§2–3 with tangencies
allowed, using the contact as the single location test.
In particular at either weighted intermediate, **all**
tangencies together cost $O(n^2 k^{3/2})=o(w^6)$.
A disjoint pair without any contact remains outside
this application.

For later use the same sampling proof under any hereditary
cutting estimate $O(N^\rho)$, $1<\rho\le 2$, gives
$$
          W\ll_\rho n^\rho A^{\rho-1}(BH)^{2-\rho}.
$$
Indeed the expectation is $O((np)^\rho)$ when $np\ge1$
by the same second moment, and for $np<1$ the pair
bound suffices. The small-cap replacement in §1 is
still permitted. This last assertion is conditional
on the cutting input. Sections 1–5 and the tangency
extension use only $\rho=3/2$.
