# A common terminal pencil throughout the excess range, with a detour

This result uses the independent collaborator's weighted
four-cycle argument on the **support graph** and their
suggestion to take the original root choices after finding
a return. We keep the four-cycle condition during deletion.
This gives a version at every retained root tuple and a
version for dense families in the original measure. The
additional choice of disjoint menus of paths permits joint
incidences. No lower bound on crossed original roots is used.

## 1. What is obtained

Use $I=nw$, $k=w^3/n\to\infty$ in the original excess
regime and $X=n^{1/9}k^{-11/9}\gg1$. Thus
$$
          w=X^3k^4,\qquad n=X^9k^{11},\qquad R\asymp Xk.
$$
Use the prepared original copies of [induced extensions
§§4–5](quadrangle-induced-trees.md), including the matching,
the cap $R$ and the degree exclusions of
[long windows §2](quadrangle-long-windows.md) and
[ordered depth §1](quadrangle-ordered-depth.md).
There is a further restriction losing an arbitrarily small
fixed fraction of $I$, for which the original recount still
gives certified weight $\gg w^6$. In particular the matching
is an explicit earlier cost. This is a lower-bound
preparation, not a deletion of only $o(I)$ positions from
the entire original graph.

**Every retained tuple.** Take any ordered original tuple
$a,p,b,q$ with a certified root in this restriction.
Choose the side $bq$ in any of the four roles, using the
appropriate relabeling of the tuple and of the intermediate
positions. There are a fixed $h=ap$ on $C$, a fixed terminal
circle $F$ and lists of $\gg k$ choices on **each** of
$pb,aq,bq$, denoted by $D,E,G$ respectively. All triples
give actual certified roots. For each of these $G$ there is
a path of three transverse crossings
$$
                        G\;-\;J_G\;-\;K_G\;-\;F              \tag{1}
$$
using fresh gaps at the two ends of each step. Each step
has two completing circles making a crossed rank-four
quadrangle. These steps depart at a gap of $G$ disjoint
from the entering $bq$. The last sites on $F$ are distinct
and their gaps have disjoint endpoints. The same three
steps work with **every** $D,E$ in the product. Moreover
each $G$ crosses the very same physical gap of $F$ on
its own initial gap $bq$, at a different site for each
$G$. This auxiliary direct crossing also has a full-rank
completion. The path avoids its four marks and site.
The union has precisely the prescribed incidences on the
recorded objects. The direct crossing reuses $b,q$.
The detour in (1) does not.

**Dense restrictions.** For any subfamily of weight
$\ge c w^6$ on the prepared copies with the oriented side
assigned per root, there is a fixed $h,b,q,F$ with
$\gg_c k$ layers on distinct $G$ as above and constant
density of the allowed $D,E$ matrix at each layer.
The common choices can be taken to give an interval grid
of side $\gg_c\log k$ with the same pair in each cell for
every selected terminal site, or an actual product of side
$\gg_c\sqrt{\log k}$ with the joint incidences. Use the
second sites of $D,E$ on $C$ and the **last** crossing site
on $F$. One may replace the last coordinate by the direct
crossing site or record it as well. If the two site orders
on $F$ must be monotone relative to each other, select
$\gg_c\sqrt k$ layers in monotone order by Erdős–Szekeres
before extracting the smaller product or interval grid.

Unlike [common boxes](quadrangle-common-box.md), this does
not prescribe an arbitrary quarter of $G$ or give a
one-step return at a fresh position. It does give a
four-cycle of actual crossing supports through the initial
position, with a common direct terminal gap and a common
terminal support after rerouting. No contradiction with
circle geometry follows from this statement alone.

## 2. A weighted detour lemma [PROOF]

Use ordered auxiliary events with four-factor mass
$\prod_v g_v$ from the preparation, one copy per ordered
choice. Each edge has two crossing supports and records
the four endpoints of their two gaps and their transverse
intersection. Temporarily forget the completing supports
but retain parallel choices with their weights. The poles
of an edge are its two crossing supports. The following
estimates also apply to any subfamily.

* One ordered pair of poles costs $O(R^2)$, since their
  intersection determines the open gaps up to bounded
  choices.
* At a pole, a given crossing gap costs $O(w^2R)$.
  Sum the two adjacent gap choices using the endpoint
  factors $g_v d_v\le 2w$, and pay $R$ for the opposite gap.
* All five points have full support degree at most
  $T=n^{2/5}$ by preparation.

Divide weights by a fixed large constant times $R^2$, so
each ordered pair costs at most one. A specified gap now
costs $O(w^2/R)$. Take any subfamily of original auxiliary
mass $\ge c_* w^6$. Its rescaled mass $M$ satisfies
$$
 M/n\gg_{c_*} d=w^3k/R^2\asymp X^7 k^{11},\qquad
                   d^2/n\asymp X^5 k^{11}.                 \tag{2}
$$
At **every edge separately** allow a list of at most
$\lfloor X^4 k^8\rfloor$ forbidden intermediate supports
and up to $\lfloor k^{7/2}\rfloor$ forbidden gap positions
at either of its poles. There exists a four-cycle all of
whose edges are in the subfamily, such that the other three
edges give a detour for **each** of its edges under its
own lists. The four poles are distinct. All four sets of
five points are disjoint, and the only incidences of these
points with the four poles are those specified on their
own edge, including the two incidences of each site.

To prove this make two shores of at most $n$ support
labels with the given pole orientations. Write $D_*=M/n$.
Split each nonisolated vertex of degree $a$ into
$\lceil a/D_*\rceil$ copies, distributing each edge weight
uniformly and independently over its two clone sets.
There are at most $2n$ vertices per shore, maximum degree
$\le D_*$ and entries still $\le1$. For the resulting
matrix $B$, two Cauchy inequalities give the total
ordered closed-walk weight
$$
 \sum_{i,i'}\left(\sum_j B_{ij} B_{i'j}\right)^2
                  \ge M^4/(2n)^4 .
$$
Expand entries back to labeled edges, counting the four
edge choices independently.

Given an edge, at either endpoint veto an adjacent edge
if its other support repeats an original pole, is on the
forbidden list or contains any of the edge's five points.
Veto the listed positions at the shared pole and all
positions within cyclic index distance $k^3$ of its gap
(in particular every gap sharing an endpoint). The total veto
mass at a clone of the shared pole, including all clones of
the opposite labels, is at most
$$
 L_*\ll 1+ X^4 k^8+5T+(1+k^{7/2})w^2/R=o(d^2/n).
$$
Indeed $w^2/R\asymp X^5k^7$. At a fixed ordered adjacent
pair of slots the cost of a violation is at most
$M L_* D_*$ by summing the offending two edges, a third
edge of total weight at most $D_*$ and the last matrix
entry at most one. This is negligible relative to the
displayed lower bound by (2). Union over the bounded
number of directed adjacent slots. This also excludes
repeated labels across opposite positions on either shore.
Every pole off an edge is accessible as the other support
of one of its two neighboring edges. Thus all unprescribed
pole incidences are excluded. The only possible remaining
repeated points would be ordinary endpoints on a shared
pole, excluded by the position rule. This proves the lemma.

## 3. Keeping rerouting and last-edge choices together [PROOF]

Use the auxiliary events on the prepared copies. Erase any
edge lacking the §2 detour for some permitted lists, and
freeze one witness at erasure. In **any** sequence of such
erasures, possibly interleaved with other deletions, their
total four-factor mass is $o(w^6)$. Otherwise apply §2
to just those deletions using their frozen lists. The first
deleted edge of the resulting four-cycle still had the
other three available, a contradiction. This argument needs
a four-cycle good from all four directions.

For any fixed small $\delta>0$ run the following process to
stability, with $m=\lfloor c_0 k\rfloor$ and $\lambda=w^2 k$.

1. Apply these detour erasures.
2. With marks and three physical copies fixed, erase the
   current fiber if it has $\le m$ choices of the last copy,
   in any of the four positions.
3. At a physical gap whose total crossing load is
   $<c_1\lambda$, delete its crossing status and all events
   using it as a crossing gap. Its use as a completing gap
   is unaffected.

The last-position charge is $O(mIw^2)$, once per triple,
by [path charge §1](quadrangle-path-charge.md) with
$g_v d_v\le2w$. If $\delta I$ crossing statuses are lost,
restrict to that many lost positions. The initial mass
on them is $\gg_\delta w^6$ by the dense restriction bound
in [ordered depth §2](quadrangle-ordered-depth.md) at
$j=1$. The smaller within-part weights there are dominated
by $g$. Losses of the first and second types cost at most
their global bounds. Every other event in the restriction
is charged at the first loss of a crossing status, costing
$O(c_1 I\lambda)$ in total. Choosing $c_0,c_1$ sufficiently
small contradicts the lower bound. Thus fewer than $\delta I$
statuses disappear. Recount original roots on the surviving
crossing positions as in induced extensions §5. This proves
the preparation assertion. Only these statuses are required
of the original root. The auxiliary completing gaps need
only be in the earlier preparation.

Each nonempty pair of endpoints of surviving crossing
positions now has more than $m$ such copies. Indeed one
event using a crossing gap on this pair exists, and the
last-edge rule applied in that crossing position gives
more than $m$ distinct supports, all with crossing status.
We will use this fact on the three other sides as well.


## 4. A joint set of paths at a common direct crossing [PROOF]

Suppose $t\asymp k$ different $G_i$ through $b,q$ each
occur in a final event crossing the **same gap** on $F$
with their $bq$ gap. The other two copies can be fixed
initially. Write $u,v$ for the endpoints of this direct
gap on $F$. All the direct sites are distinct, since
$G_i,G_j$ have no common point outside $b,q$. The two
poles of any direct edge avoid the other pole's endpoints.
Allow an extra forbidden list of $O(T+X^2+k)$ supports
for the inner poles, and include all $G_i$ in it.

For each $i$ build a menu of
$P_0=\lceil k^2 T\rceil$ detours by §2 in the final
family. Within a menu make all intermediate poles distinct
by excluding the earlier ones. This is possible since
$$
      2P_0+O(T+X^2+k)=o(X^4 k^8).
$$
Whenever a terminal gap of $F$ has occurred
$\lceil P_0/k^3\rceil$ times in that menu, forbid it.
At most $k^3$ positions are ever forbidden. We already
obtain cyclic index separation $>k^3$ at every corner of
each four-cycle from the proof of §2. For each gap
transition use the two crossing copies of the event, and
temporarily forget its two completing supports.

Select one path independently and uniformly from each
menu. Count a conflict between two layers for an extraneous
incidence or repeated private object, or for terminal
positions within cyclic distance $k^2$.

* For any one of the recorded points of another layer,
  conditioning on that layer, the chance of hitting an
  inner pole is at most $T/P_0$. This includes the other
  layer's direct site. Repeated inner poles are also
  detected using the points on them.
* Every recorded point outside the four direct marks
  belongs to at most one $G_i$ by their common pencil.
  Thus all such extraneous hits together cost $O(t)$.
  The four marks have the specified incidences already.
* At $F$ itself the within-path tests already exclude all
  unprescribed incidences. The frequency cap gives
  probability $O(1/k)$ of a terminal position within
  distance $k^2$ of the other layer's terminal position.
  Any remaining repeated point besides the direct marks
  has to lie on a private pole of at least one layer, or
  be a repeated terminal endpoint. These cases are covered
  by the tests above.

The expected number of conflicting pairs is $O(t)$.
Choose an outcome with this bound and an independent
set of $\gg t$ layers by the random-order degree estimate
in [return fans §4](quadrangle-return-fans.md).
This proves the joint statement for all crossing poles
and points before choosing root connectors and restoring
the auxiliary completing supports. The menu argument was
also found independently by the collaborator.

## 5. All remaining tuples [PROOF]

Fix the tuple in §1 and one of its surviving $bq$ copies.
At this position there is a direct event in the final
family with $F$ avoiding $a,p$. Indeed the load is at
least $c_1 w^2 k$, and poles through either of these two
marks cost $O(T R^2)=o(w^2 k)$ by the fixed-pair price
and the full degree cutoff. Fix the other three copies
of this direct event. The last-edge test in the $bq$
position now gives $>m$ choices of $G$. Remove at most
two passing through $a$ or $p$. Keep a sufficiently small
fixed multiple of $m$ of these. In §4 forbid all inner
poles through $a,p$. All auxiliary marks and sites now
avoid the two extra marks.

Each of the three other root positions has more than $m$
choices by §3. Remove any of them hitting an unintended
root mark or auxiliary point, or repeating a crossing
support. Each extra point forbids at most one choice
on its pencil by uniqueness through three points.
In this test skip prescribed incidences at $b,q$.
There are only $O(1+t)$ exclusions per pencil. By choosing
$t/m$ small, at least $m/2$ choices remain. Fix one of
the surviving $C$. Apply the ratio selection of
[common boxes §4](quadrangle-common-box.md) to $D,E,G$.
All the hypotheses depending only on the tuple, including
the original eligibility and active denominator, hold
unchanged. This leaves $\gg k$ choices in each position
with all products certified.

Finally, on each direct and detour edge rechoose both
auxiliary completing copies in succession, using the
last-edge test in the final family. Keep the two crossing
copies and all recorded points fixed. The location is
fixed since the two gaps have a single transverse crossing.
Avoid every extraneous point and every already assigned
support, including those in the root product. Each point
other than the prescribed endpoints costs at most one
choice on that pencil. Reduce all three root dimensions
first to sufficiently small constant multiples of $m$.
The number of exclusions in any choice is then $<m$.
This works even on the direct edges where $b,q,u,v$
repeat across layers. Each new pair of completing supports
gives actual rank four. Every auxiliary event remains
in the final family. This finishes the proof for all
remaining tuples, using the full certified family there.

## 6. Arbitrary dense families [PROOF]

Here the supplied family need not be closed. We give
the argument separately to ensure that the product
belongs to it. Use one of the bounded orientation assignments.
Call a physical $bq$ copy heavy if its original load in
that role is at least $c_2 w^2 k$. With $c_2>0$ small
enough there are $\gg_c I$ such copies by the bound
$8wU$ per gap. Give each a heavy orientation, keeping
one if there are two. Apply §3 on **just these copies**
in all four auxiliary positions, with $\delta$ small
relative to their density. The failed-class proof still
applies because each tested restriction consists of
prepared copies. We do not recount roots on this smaller
pool. Here the heavy copies already have their roots in
the given family.

For $v=b,q$ let $m_{vy}$ count prepared copies before
this restriction. Say $L$ is dangerous if
$$
                   \sum_{y\in L}m_{vy}>\epsilon wk/R
$$
at either endpoint. The full prepared degree cutoff is
$O(H)$ with $H=w\sqrt X$. By [long windows §4](quadrangle-long-windows.md)
the number of such supports at fixed $b,q$ is
$O_\epsilon(X^2)$: substitute $H/R\asymp X^{5/2}k^3$
and $r=\epsilon wk/R^2\asymp_\epsilon X k^3$ in (2) there.
For a surviving heavy gap some final direct event has
nondangerous $F$, since the others cost at most
$O_\epsilon(X^2 R^2)=o(w^2 k)$. Take its $>m$ choices
of $G$ at fixed other three copies, retaining a common
heavy orientation by pigeonhole. Make the choices of §4
with all dangerous supports forbidden as inner poles.
This gives $\gg_c k$ jointly clean layers independently
of the other root positions.

At a selected $G$ remove roots having $a$ or $p$ on
one of its three new poles $J_G,K_G,F$. For any such
pole $L$, roots with $p\in L$ cost at most
$$
         \left(\sum_{p\in L}m_{bp}\right) w R
                   \le\epsilon w^2 k .
$$
Here sum $aq$ with $\gamma_q$, pay $R$ for $ap$, and
use $U/W_{ab}\le1$. For $a\in L$, instead sum the
entire path through $p$ with the original denominator,
at cost at most $U$ per $aq$ copy. The resulting bound
is $U\epsilon wk/R=O(\epsilon w^2 k)$. Take $\epsilon$
small for the heavy threshold.

Also exclude roots with any extraneous hit on $C,D,E$
by the layer's direct and detour points or coincidence
with its crossing supports. At fixed $b,q,G$ the unrestricted
original product measure on $(a,p,C,D,E)$ is independent
of $G$, after dropping certification and retaining the
active denominator. Its total is at most $wU$, by summing
the path through $p$ and using $\gamma_q D_q\le w$.
At each tuple every nonempty frozen list has size
$\gg k$. For any one tested position an extraneous point
excludes at most one support after ruling out coincidences
of $a,p$ with the new points. Coincidence with a specified
support has the same price. Thus this further exclusion
costs $O(wU/k)$ per layer. Each layer retains a fixed
positive fraction of $w^2 k$.

Average these retained weights against the **same**
unrestricted reference measure over $a,p,C$, with the
two full $D,E$ multiplicities included. For one $a,p,C$
a constant fraction of the layers retain constant density
among $D,E$ choices. This proves the claimed common array.
Use [common boxes §3](quadrangle-common-box.md) for the
two extractions. For the actual product restore the eight
auxiliary completing copies of each layer as in §5.
For the interval grid one only needs individual histories:
restore them for each chosen root and layer, preserving
its fixed crossing poles, points and sites. In that case
one does not need simultaneous compatibility of all the
different pairs in different cells.

## 7. Scope of the obstruction

The unbounded multiplicity case thus forces a common return
even when $k$ grows more slowly than any power of $n$.
One end of every four-cycle is the same gap on $F$.
The other position on $F$ is separated from it by more
than $k^3$ original indices and is separated from every
other selected terminal position by more than $k^2$.
The other three corners have separation $>k^3$ as well.
None of these index conditions implies a fixed angular
separation. The first step in (1) may fall outside a
prescribed macroscopic window. The unrestricted weighted
upper bound is still open.


## 8. Both turns, small angles and the separation tradeoff [PROOF]

The collaborator suggested ordered wedges and a second
stage of direct-edge erasures. The following replaces the
scale of §7 if desired. Fix $1\le \ell\le3$ and set
$$
     B=\lfloor b_0 k^{(4-\ell)/3}\rfloor
$$
with $b_0>0$ sufficiently small for the fixed density
and loss. At **both** ends of the direct edge one may
now prescribe independently the next or previous quarter
for the detour gap, relative to the direct gap. On every
one of the four poles, including the two inner ones, the
two crossing positions of the four-cycle have

* cyclic index distance $>k^\ell$ and at most
  $\lceil N/B\rceil$ on a pole of list length $N$,
* circular angular distance at most $2\pi/B$ between
  the two crossing sites about that pole's center.

Terminal positions of different detours can be separated
by more than $3 k^{\ell-1}$, so for $\ell=1$ the angular
bound is $O(1/k)$ with disjoint terminal gaps. At $\ell=3$
it is $O(k^{-1/3})$ with index separation as in §7.
All **four choices of end directions** can be realized
simultaneously for each layer, keeping one common direct
edge at that layer, even in the joint product. This gives
four alternative paths. It does not impose a choice of
the starting gap away from the neighborhood of that edge.

### Ordered wedges

First stabilize §§2–3. In this fixed family call an edge
bad if for at least one pair of directions and some permitted
lists there is no such detour in the fixed family. Use
$\lfloor X^4 k^8\rfloor$ forbidden supports and
$\lceil 4 k^\ell\rceil$ listed gap positions per end.
This time the mass of bad edges can be made smaller than
**any prescribed** $\zeta w^6$ for large $n$, by choosing
$b_0$ small depending on $\zeta$.

Otherwise freeze lists and directions at each bad edge.
Keep one direction pair of positive mass, obtaining
$M\gg_\zeta nd$ after rescaling as in §2. Partition each
pole by $B$ consecutive equal-index ranges up to rounding
on its positions, and $B$ equal-angle ranges on the actual
sites. Take the common refinement **on the cyclic order
of sites**, assigning a site its containing gap's index.
The gap positions follow this cyclic order. There are at
most $2B+1$ nonempty pieces per pole, including any split
needed to linearize the order. Regard the pieces as
separate vertices. Split into clones as before with
$D_*=M/(nB)$, giving $O(nB)$ vertices per shore.

For two right clones $f,j$ let $V_{fj}$ be the weight
of wedges at a common left clone whose edge to $f$ is
weakly before that to $j$ in the requested direction
at the left pole. This is measured in its single short
piece and includes the actual edge choices. Since swapping
the two edges counts at least one order, Cauchy gives
$$
 \sum_{f,j} V_{fj}\ \gg\ M^2/(nB),\qquad
 \sum_{f,j} V_{fj}^2\ \gg\ M^4/(nB)^4.
$$
This counts walks on which **both** left rows prefer
$f$ before $j$. Forbid the §2 violations at every corner,
using separation $k^\ell$ there and the new lists. Their
total charge is $O(M L_* D_*)$, now with
$$
     L_*\ll X^4 k^8+T+(1+k^\ell) w^2/R
          \ll X^5 k^{7+\ell}.
$$
The ratio is $O_\zeta(B^3 nL_*/d^2)=O_\zeta(b_0^3)$.
Take $b_0$ sufficiently small. In a surviving walk the
comparisons are strict. At $f$ take whichever of its two
incident rows occurs first in the requested right-hand
direction. This direct edge has both requested turns,
and its detour respects the frozen lists. The small
blocks give both upper bounds in the statement, contradicting
failure.

Only **one** corner was shown to work for the two directions.
Consequently discard all these bad edges just once as direct
choices. Run the last-edge and crossing-status rules again
on the remaining direct choices. Use the same thresholds
and charge erasures cumulatively. Each fixed last-edge
fiber empties only once and a status is lost at most once.
The extra loss $\zeta w^6$ is small for the failed-class
proof of §3. Every remaining direct edge has detours in
the earlier fixed family, which retains its own last-edge
rule for the detour connectors. This also applies within
the heavy restriction of §6. No ordered choice is inferred
for an edge absent at the earlier stage.

### Four choices together

Repeat the menu construction of §4 separately for each
direction pair and each layer. Cap the frequency of a
position at **each** end at $\lceil P_0/k^\ell\rceil$,
using at most $k^\ell$ listed positions per end. Independently
sample one path from every menu. For two different draws
a position conflict at a shared end within distance
$3 k^{\ell-1}$ has probability $O(1/k)$. The inner-pole
incidence estimate stays $O(k^{-2})$ per point. Within
a layer its own $G_i$ and $F$ are shared and the only
points allowed on them are those from their own gaps
and sites. All direct data are deliberately identical
for the four choices. Thus a layer has internal failure
probability $O(1/k)$ and the expected number of conflicts
between layers remains $O(t)$. Delete internally failed
layers and take an independent set as in §4. More
explicitly one may choose an outcome with boundedly
many failed layers and $O(t)$ cross conflicts by Markov.
There are still $\gg k$ layers. In §6 the forbidden
root incidences now involve a bounded multiple of the
former number of points and poles. Decrease $\epsilon$
and the size constant in the final simultaneous product
accordingly. This proves the claimed upgrade.


## 9. A distant second crossing in the same pencil [PROOF]

We give a further version of §§1,8. It adds a transverse
meeting on the actual **same two** circles $G,F$, distant
on $G$ from its entering position $bq$. The collaborator
proposed the other-site cutoff, the lens estimate and
the use of bounded-load witnesses on restrictions.

The product and the dense-family conclusions can require
the following, with sufficiently small constants for the
density and losses.

* Record the **other** intersection $z'$ as well as $z$
  on each direct edge. Each is unmarked and has precisely
  its two specified incidences in the recorded union.
  Both arcs from $z$ to $z'$ on $G$ contain at least
  $c' X k^4$ intervening prepared positions. In particular
  $z'$ belongs to a different open gap on $G$ and $F$
  separates $b,q$.
* In §8 one may use index separation $S=X k^\ell$
  in place of $k^\ell$, with $B=\lfloor b_0 k^{(4-\ell)/3}\rfloor$
  unchanged. Separation between terminal positions can
  be $>3S/k$. Alternatively at separation $S=k^3$ use
  $B=\lfloor b_0(Xk)^{1/3}\rfloor$.
* On the same $F$ the different direct sites have different
  partners $z'$. The two cyclic orders are linked by a
  single circle homeomorphism. The partners need not be
  in different gaps on $F$. No completion is asserted
  at $z'$ itself. The direct and the three detour events
  still have their full-rank completions.

Here is an implementation with all restrictions fixed
in the required order.

### Removing bad second sites

Let $N_t$ count intersection points on at least $t$
original supports, using the full geometric degree.
By [connector codegrees §2](quadrangle-connector-codegrees.md),
applied to this finite point set,
$$
          N_t\ll n/t+n^2/t^3+n^{9/5}/t^{11/5}
$$
for large $t$. There are $O(n^{1/4})$ points of degree
$\ge n^{3/4}$. Drop supports through three or more of
these, at most $O(n^{3/4})$ supports by uniqueness.
Their total list lengths are $o(I)$ by the incidence
bound in [induced extensions §1](quadrangle-induced-trees.md).
At a fixed triple of other copies, $F$ is now fixed and
at most two choices of $G$ through the given $b,q$ can
have an extreme second site on $F$. Neither $b$ nor $q$
is on $F$. By [path charge §1](quadrangle-path-charge.md)
the total auxiliary mass with such a site is
$O(Iw^2)=o(w^6)$.

For dyadic $n^{3/8}\le t<n^{3/4}$ the number of ordered
pairs at sites of degree in $[t,2t)$ is $O(t^2N_t)$.
Their sum is $O(n^{7/4}\log n)$. The number of ordered
pairs at original marks of degree below $n^{3/8}$ is
$O(n^{7/4})$. Pay $O(R^2)$ per pole pair, negligible
since $w^6/R^2\gg n^{16/9}$. Exclude these cases for
both sites. The initial selected crossing already had
degree below $T$. Afterward the two sites have degree
at most $T$ and are unmarked. The three-point exclusions
at connector renewal can include both sites.

### A reserve and a direct family

Fix a small $\delta$ for the number of failed statuses.
Work on the fixed prepared pool, or on heavy positions
as in §6, with the whole-support exclusions above made
before selecting heavy positions. On every restriction
to at least $\delta I$ positions, take the auxiliary
witness in [near lenses §5](quadrangle-near-lenses.md).
It has mass $\gg_\delta w^6$ and crossing-gap loads at
most $\lambda=w^2 k$. This is possible by the lower
bound at density $\delta/2$, including the preceding
negligible event losses. Use the fixed initial positions
of this pool to count intervening entries. Delete events
that have at most $\lfloor c' X k^4\rfloor$ intervening
positions along some route between the two sites on
**each** pole. By the lens estimate these deletions have
arbitrarily small mass in every such witness, for $c'$
sufficiently small. In each remaining event designate as
first pole one on which **both** routes are long, with
consistent tie breaking. This determines the only crossing
position whose status will be tested. The orientations
are assigned once in the full pool, independently of
the restriction.

In the resulting full event family first stabilize the
last-edge rule with sufficiently small $m/k$, grouping
by the designated roles. The total cost in full weights
is $O(mIw^2)$ and can thus be made small also in each
witness. Freeze this family as the reserve. It still
has a witness of mass $\gg_\delta w^6$ on every restriction
under consideration. For direct use keep only edges
with the four directional detour guarantees of §8 in
this reserve. Include all **six** points per edge in
the adjacent pole vetoes. Two sites of a single edge
are of course allowed on both of its poles. For a point
shared by sites of different edges a forbidden third pole
would be present. The same six-point convention works
in the menu and root estimates and in rechoosing completing
copies.

For clarity, the mass estimate for bad direct edges now
applies to **each fixed witness**. If that witness loses
$\ge\zeta w^6$, apply §8 to its losing submeasure using
their lists witnessing failure in the entire reserve.
Keep the support budget $\lfloor X^4 k^8\rfloor$ and use
$\lceil4S\rceil$ listed gap positions per end. The divided
price of a specified position is at most
$O(\lambda/R^2)=O(X^4 k^7)$ within the witness. Thus the
two required small ratios follow from
$$
 B^3\big(X^4 k^8+T+S X^4 k^7\big)
                       \ll b_0^3 X^5 k^{11}.
$$
Both choices of $B,S$ above satisfy this relation.
Take $b_0$ sufficiently small after $\zeta$. A surviving
ordered cycle on the losing submeasure would also be
available in the reserve. This contradiction proves the
estimate without any union bound over restrictions.
In the menu construction cap frequencies by
$\lceil P_0/S\rceil$ at both ends. We have $P_0\gg S$.
The same $O(1/k)$ pair probability and joint choices follow.

Now run the last-edge rule again on the good direct
family, together with the crossing-status rule on the
**designated** pole only. Erasing a status has no effect
on that gap as the other pole or as a connector. If
$\delta I$ statuses fail, use the surviving witness on
those positions. Every event in this restriction has its
designated gap there. Thus the final last-edge and
threshold charges in §3 give the contradiction, regardless
of which side was designated. The last-edge test on the
designated gap itself supplies $>m$ alternatives through
$b,q$ with that same role. All of them still have the
distance guarantee. Apply §§4–6 with the reserve for
detour events and the final good family for direct events.
When rechoosing an auxiliary connector, the ordered
crossing pair stays fixed, so the distance guarantee is
unchanged.

### The two orders on the terminal circle

Since $G$ crosses $F$ once on $bq$ and the other crossing
lies elsewhere, $b,q$ lie on different sides of $F$.
Invert at $b$. All the $G$ become distinct lines through
the image of $q$, which lies inside the transformed $F$.
Mapping either point on the transformed $F$ to the opposite
end of its chord through that interior point is conjugate
by radial projection to the antipodal map. Conjugate back
to the original circle. This fixed-point-free involution
preserves cyclic order and takes each direct site to its
partner. The two sets are disjoint by the original pencil.
They may also be placed in separated open arcs after a
constant-factor selection, by choosing a generic diameter
on the radial circle and a majority semicircle. This
conclusion concerns actual locations even if several
partners lie on one gap.
