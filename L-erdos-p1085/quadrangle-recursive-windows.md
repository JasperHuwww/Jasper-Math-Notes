# Reopening the lists of newly chosen circles

The [whole-list argument](quadrangle-long-windows.md) lets us
attach at many positions of the four original circles. Here
**all three circles introduced at an attachment** can in turn
be used at other original positions. The key is to retain the
weight at the endpoint in the test for an old circle, then
sum the excess over distinct marks before returning to lists.
This gives a restriction on any excess example. Section 7
allows successive moves to opposite supports at no depth cost.

## 1. Two versions

Use the excess regime, weights and preparation in
[long windows §§1–3](quadrangle-long-windows.md). In particular
$P=n^{1/3}$, $w=P k^{1/3}$, $I=nw$, $k\to\infty$,
$k\ll P^{3/11}$, and $\lambda=w^2 k$. Put
$$
     b=\lceil C_b (R/k)^{4/3}m j^2\rceil,\qquad
     1\le j\le\sqrt{k},\qquad 1\le m\le c_0 k/j.
$$
Here $R\asymp P^{1/3}k^{-2/9}$ is the fixed multiplicity
cap of the preparation, $C_b$ sufficiently large and $c_0$
sufficiently small. In particular $w\asymp R^3 k$ and
$R/k\gg 1$. The unrestricted depth version takes $j=1$.
Partition each sufficiently long list in advance into consecutive
blocks of lengths from $b$ through $2b$. The choice of block
boundaries is arbitrary. No positions are skipped.

**Prescribed roles.** There is original weight $\gg w^6$ on
certified roots with the following construction for up to $m$
requests in total. Initially the four circles each have a
block containing the actual root gap, of depth $j$. At any
step choose any opened block of depth $d>0$. At least one
quarter of its original positions are available as fresh
anchors. Choose any one, and prescribe crossing or completing.
The remaining four-factor load of choices of an attached
rectangle is $\gg\lambda/j^3$. Each of its three fresh
supports comes with the block containing its actual side,
of depth $d-1$. The old block keeps its depth. Thus new
requests can move along the actual cyclic lists, including
the lists first encountered at the preceding step. The
first move on a new circle is within $2b$ original positions
of the entering gap. No direction is guaranteed.

**Unrestricted depth with a choice of one role.** For $m\le c_0 k$
one can instead keep all opened blocks usable until the total
budget is spent, with load $\gg\lambda$. For each available
anchor one of the two roles is guaranteed. It can be fixed for
that anchor in advance of the history. In particular at least
one eighth of each opened block offers a common role at the
given step. We cannot prescribe which one.

In both versions the positions on offer may depend on the
history. Each new anchor contributes two fresh endpoints
incident so far only to its own support. Each attachment adds
two further original marks, three supports and the distinguished
crossing site. Among all recorded points and supports the only
geometric incidences are the specified ones, including precisely
two at each new crossing site. Each attached event is crossed,
has rank four and belongs to a family satisfying the ordered
erasures of [ordered occurrences §1](quadrangle-ordered-occurrences.md).
The orders and grids concern the family before the individual
history restrictions. The two versions may have different
families of roots.

## 2. Uniform protection for every retained circle [PROOF]

Use the preparation on all original positions, with original
pruning only at the eventual root recount. In the prepared graph
write $m_{vy}\le R\asymp P^{1/3}k^{-2/9}$ and
$g_v\sum_y m_{vy}\le2w$ as in long windows. Use this same
graph to define all exceptional pairs, even if it is later
restricted. Drop as candidate supports the lists of length
less than $2b$, of total cost $O(nb)=o(I)$, and those of
length greater than
$$
 N_*=C_*w(R/k)^{1/3}\asymp C_* P^{10/9} k^{-2/27}.
$$
The latter cost is
$$
 O(n\log n+n^2/N_*^2+n^3/N_*^{9/2})
    \ll o(I)+C_*^{-9/2} I
$$
by dyadic summation of [the rich-circle estimate](quadrangle-cyclic-fans.md)
on the original marks. Indeed $N_*\gg P^{12/11}$
and $I=P^4 k^{1/3}$. Take $C_*$ large for any fixed
small loss. Also $m j^2\le c_0 k^{3/2}$ gives
$b/w\ll R^{-5/3} k^{-5/6}=o(1)$ with constants fixed.
By increasing $C_b$ one can ensure $b\ge 1000m$
even when the ratio $R/k$ is bounded.

Put $D=w/R$ and fix a small constant $\xi>0$. Use
$$
 r=\frac{\xi wk}{R^2 m j^2},\qquad
 \Delta=\frac{\xi wk}{R m j^2},\qquad A=\frac Dr.
$$
Since $w/R^3\asymp k$ and $mj^2\le c_0 k^{3/2}$,
we have $r^2\ge8D$ by taking $c_0$ small relative
to $\xi$. Also $\Delta=Rr\gg1$.

**Averaging excess.** The independent collaborator supplied
the use of excess across old supports, pair intersections
and the decisive switch to distinct marks in (2). We use weighted Cauchy to make the
estimate elementary at these thresholds. Put
$$
 M_v(G)=g_v\sum_{y\in G}m_{vy}/R,\qquad
 H_v(G)=(M_v(G)-r)_+/r.
$$
Here $y$ runs over prepared neighbors geometrically on $G$.
For fixed $v$ give $y$ weight $t_y=g_vm_{vy}/R\le1$,
of total at most $2D$. Let $N$ be the number of $G$
with $M_v(G)>r$ and $d_y$ the number of these through $y$.
Write $T=\sum_y t_y d_y$, the sum of $M_v(G)$ over
these circles. Then $rN\le T$. Since any two distinct
circles share at most two points,
$$
  T^2\le 2D\sum_y t_y d_y^2
       \le 2D(T+2N^2)
       \le 2DT+\tfrac12 T^2.
$$
Consequently
$$
             \sum_G H_v(G)\le T/r\le4D/r=4A .         \tag{1}
$$
This is where retaining $g_v$ on the anchor matters. No
bound on its unweighted full degree enters (1).

Sum (1) over the at most $n$ distinct physical marks.
Remove every candidate support $G$ with
$\sum_v H_v(G)>b/2$. This removes $O(nA/b)$ circles
and the total loss in original positions is at most
$$
 O\left(\frac{N_* n A}{b}\right)
   \ll I\frac{C_*}{\xi}\,
        \frac{(R/k)^{4/3}m j^2}{b}
   \le I\frac{C_*}{\xi C_b}                         \tag{2}
$$
up to an absolute constant. Choose $C_b$ sufficiently large.
For every remaining support $G$, every circle $C$, and
**every** interval $B$ of at least $b$ positions on $C$,
$$
     \sum_{ap\in B}(H_a(G)+H_p(G))\le b\le |B| .
$$
Each mark occurs as an endpoint at most twice on that list.
No tests involving a pair of specific supports remain.
Furthermore, given any history of $s>0$ retained supports,
at most $b/200$ distinct marks have total $H$ greater than
$100s$. This exceptional set is simultaneous over all lists.

## 3. Keeping usable blocks [PROOF]

Use the prepared pool after §2. Keep the matching loss of
[long windows §2](quadrangle-long-windows.md) separate.
Every other initial loss together is less than $\epsilon_0 I$
by choosing the constants and then $n$ sufficiently large.
Here and below $\epsilon_0$ can be any sufficiently small
fixed number. Remove a whole block whenever fewer than
$2/5$ of its original positions remain. Initially and
throughout the argument, denote the number of separately
failed gaps by $E$. The number of original positions in
all blocks removed by this rule is at most
$$
                    12(\epsilon_0 I+E).               \tag{3}
$$
In each such block the matching costs at most half its
length rounded up. At first removal at least $1/12$ of
its length must therefore have been lost by other means.
Use disjointness and $b\ge 1000$. Initial support
exclusions can be counted in the nonmatching budget without
charging them a second time.

**Two extra tests.** In both processes enlarge the tests at
the anchor $ap$ as follows, with all parameters frozen
before the first round. First, allow a forbidden set $S_p$
for the new endpoint on the $p$ side, subject to
$$
       g_p\sum_{y\in S_p}m_{py}\le 1000m Rr,
$$
and independently its reflection at $a$. Second, enlarge
each unconditional and each sequential support list by
$\lceil 8m\Delta\rceil$. Use the rules of
[adaptive lists §1](quadrangle-adaptive-lists.md) for what
can be seen before specifying a sequential list.

To check the cost in a common failed restriction use the
weights $f'\le g$ and local degree scale $W_i$ of
[ordered depth §§2–3](quadrangle-ordered-depth.md).
The current multiplicities $m'$ never exceed the frozen
ones. The first exclusion at a fixed gap costs at most
$$
  f'_p\sum_{y\in S_p}m'_{py}
            \sum_q f'_a m'_{aq}m'_{yq}
      \le 1000mR^2rW_i.
$$
The additional support lists cost $O(m\Delta R W_i)$
including the sequential choices by adaptive lists §4.
Here $\Delta\gg1$. Divide the sum over $h_i$ gaps by
the part lower bound of order $W_i^4$. Using
$h_i/W_i^3=\beta_i/W_i^2\ll j^2/(wk)$ gives a ratio
$$
 O\left(\frac{m j^2}{wk}(R^2 r+\Delta R)\right)
     \ll \xi .
$$
Fix $\xi$ small enough for this additional cost. Charging the
tests on the common restriction before comparing with the
load threshold saves one power of $j$.

For prescribed roles, run [ordered depth §§1–3](quadrangle-ordered-depth.md)
for $j$ rounds with the indicated $m$ and
$\tau=\delta\lambda/j^3$. Run the block rule before round
one and after each round, including the last. The separately
failed gaps are the ones removed by the individual role
test. Their count is less than $\epsilon_0 I$. Indeed
otherwise a common failed round and role still gives
$\gg_{\epsilon_0} I/j$ gaps present together before that
round. The lower bound, ordered erasure charges and frozen
test costs there depend only on this common restriction.
The extra block removals between rounds do not affect it.
Choose $\delta,c_0$ small enough for this density. A block
retained at round $d$ offers at least $2/5$ of its positions
with both role guarantees. Each event witnessing these
guarantees uses only sides in blocks retained at round
$d-1$.

For unrestricted depth, initially run the ordered erasures
with $J=m$, and exhaust them again whenever any copies are
lost. Remove a physical gap individually only if **both**
roles fail the load test at $\tau=\delta\lambda$. Each role
may have its own failing test. Remove the events on that gap.
Interleave with the block rule until stable. Count only
individual gap removals in $E$. We claim $E<\epsilon_0 I$
with sufficiently small $\delta,c_0$.

Indeed restrict to $\lceil\epsilon_0 I\rceil$ individually
removed copies if so many exist. Use the same lower-bound
restriction as for one round, *without* grouping by role,
including selection of shores and the within-part weights
$f'\le g$. The starting weight on this restriction is
$\gg_{\epsilon_0} w^6$. Track each of these events until the
first erasure affecting it. It cannot be erased by the block
rule since all four copies in the restriction are individually
removed. The ordered erasure costs are bounded as at depth one.
All certificates restrict to the chosen copies. Once a fiber
at a fixed ordered anchor, adjacent pair or triple is emptied
by an erasure, it never recurs. Thus interleaving does not
introduce a factor for the number of rounds.

For the other events charge the **earliest** individual removal
of one of their gaps. At this removal the event still exists.
Use the frozen failing test for its actual role. The sum of
the two nonforbidden loads there is at most $2\tau$ even in
the original weights $g$. All terms hit by the frozen tests
cost at most twice the one-round bounds, by summing on the
full restriction with $f'$ without regard to removal time.
These are the estimates in ordered depth §3 including the
sequential and last-position bounds. The costs sum to less
than the starting lower bound for sufficiently small
$\delta,c_0$, a contradiction. This proves the claim.
Every final gap now has some role robust to every allowed
test in the **same final pool**, which proves the asserted
choice of a role independently of history.

In either version take $\epsilon_0$ small in (3). Including
all separate nonmatching losses, fewer than $I/100$ positions
in addition to the matching are lost. Intersect with the
original pruning just for the root and apply
[the frozen recount](quadrangle-induced-trees.md#5-returning-to-the-frozen-denominator-on-all-four-sides).
This gives $\gg w^6$ original certified weight with all four
actual positions surviving. First fix the desired
nonmatching loss and preparation constants, including $C_*$.
Then take $\xi$ and the load constant small for this density,
$c_0$ sufficiently small, and finally $C_b$ large.

## 4. Adaptive induction on the opened blocks [PROOF]

Before a request there are at most $4+3(m-1)$ old supports. In the
requested block $B$ of $C$ there are at least $2|B|/5$
surviving positions for the given depth. Sum
$H_a(G)+H_p(G)$ over all other old supports $G$ at
each position $ap$. Its mean over the entire block is
at most $3+3m$. Delete positions where this sum exceeds
$100(3+3m)$, losing at most $|B|/100$. Delete positions with an endpoint
on another old support, at most $4(3+3m)$, and those
incident to any previously used mark or site, at most
$2(4+5m)$. Each point occurs on a list at most once.
Since $b\ge 1000m$ this leaves more than $|B|/4$ positions.
The new endpoints there have precisely the one incidence
with $C$ among all the old supports.

At the chosen anchor $ap$ fix the requested or guaranteed
role. First impose the tests of [long windows §6](quadrangle-long-windows.md)
for the old marks, sites and anchor's own circle, using
[ordered depth §4](quadrangle-ordered-depth.md) for recording
the extra crossing point. These use at most $4+4m$ ordinary
marks and $m$ old sites. The active anchor has fewer than
$\lceil P^{1/4}\rceil$ marks of its part on its circle.
As there, other old supports need no such bound. Ban old
supports as possible new ones explicitly, using $O(m)$ of
the ordinary support list budget $G_0\gg P^{6/11}$.

Take $S_p$ to consist of every original mark on any old
support other than $C$. Its frozen weighted multiplicity at
$p$ is at most $101(3+3m)Rr\le1000mRr$, since
$M_p(G)\le r(1+H_p(G))$. Take
the same set at $a$. This prevents extra old incidences on
the new marks, even when the old circles have many marks
in this part.

The enlarged support lists of §3 are free for external use.
For instance one can additionally exclude
$\lfloor 8m\Delta\rfloor$ supports at each new position,
with separate exclusions for each allowed first adjacent
choice as in adaptive lists §1. The same rules work when
$ap$ is completing. All tests together leave more than
$\tau$ by construction.

Thus every chosen attachment has the required incidences.
Its three new supports already obey (2)'s cutoff. The
depth guarantee follows from §3, and the proof is complete.
The move along a list is a change of anchor on that same
support, with two newly recorded endpoints. There is no
path made of all the intervening original gaps.

## 5. Scope

For any two opposite circles of an original retained root
one can alternately request their blocks, or instead follow
new opposite circles through successive extensions. Each
block uses the original cyclic indexing. The unrestricted
depth version can have a chain of order $k$ new blocks
with induced incidences, but does not force the entering
and departing gaps to have the same role. The prescribed
role version can follow a chain of $\lfloor c\sqrt k\rfloor$
crossing requests, choosing the new opposite list each time.
Neither construction forces different branches to reuse
other supports. Such reuse, or another global restriction
on the surviving class, is still needed for the target upper bound.


## 6. Prescribed rotations and arbitrary macroscopic intervals [PROOF]

The collaborator suggested bundling distant blocks. For
each fixed positive integer $L$ and fixed $0<\eta<1/20$
there is a version of both conclusions with these additional
permissions, changing the constants. They apply on every
opened support of positive remaining depth. Let $h$ be its
entering gap in a list of length $N$, indexed by integers
modulo $N$. The root gaps are the initial entering gaps.

* One may target **any** of the $L$ positions $h+\ell N/L$
  in cyclic index coordinates. At least $b/4$ eligible fresh
  anchors lie within $2b$ positions of the target. For even
  $L$ this includes a half-list turn. The error is $o(N)$.
* One may instead target any interval of $d\ge10\eta N$
  consecutive original positions, anywhere on this circle.
  At least $d/4$ eligible fresh anchors lie in it.

Either choice is available at the time of the request.
The role, load and total attachment allowances are those in
§1. In the unrestricted depth version one of the roles remains
available at each of the stated anchors. The index metric
does not measure angles, nor does the statement guarantee
small intervals around arbitrary second intersection points.

Discard lists of length below $\epsilon_2 w$ at cost at
most $\epsilon_2 I$, with $\epsilon_2$ a small fixed constant.
Since $b=o(w)$, now $N\ge2Lb$. Set $t=\lfloor N/(Lb)\rfloor$.
Use blocks of integer positions in the half-open real
intervals
$$
          [uN/(Lt),(u+1)N/(Lt)),\qquad 0\le u<Lt .
$$
Each has length between $b$ and $2b$. Group the $L$
blocks with the same $u\bmod t$ together. Whenever an
individual block fails the $2/5$ rule, remove its entire
group. These groups are disjoint, so (3) becomes
$$
             24L(\epsilon_0 I+E)
$$
by charging the first failing block of each removed group.
At every depth a retained position has all $L$ blocks of
its group retained at that depth. Translation of its real
coordinate by $\ell N/L$ moves the block by exactly $\ell t$
indices. The count from §4 works there verbatim.

Additionally remove an entire list if the union of
nonmatching losses and removed groups on it ever exceeds
$\eta N$, counting losses before such whole-list removal.
The cost in original positions is at most
$(1+24L)(\epsilon_0 I+E)/\eta$. In each process the
restriction to individually failed gaps in §3 still works.
A copy removed by either bulk rule is never individually
charged. Choose the desired small density $\epsilon_0$
depending on $L,\eta$ at the start, then the preparation and
test constants as before, including $\epsilon_2$ within the
initial nonmatching budget. The recount is unchanged.

At a retained level, in an arbitrary interval of length
$d\ge10\eta N$ at least $d-\lceil d/2\rceil-\eta N$
positions have the required load tests. In §4 the additional
loss for summed excess is at most $d/100$ since $d\ge b$.
Old incidences and points exclude $O(m)=o(d)$ more.
This leaves at least $d/4$ as claimed. In particular these
choices are simultaneous across the two opposite circles of
a root and the three lists newly introduced by any attachment.

**Order of several requests.** On each newly opened list,
one can keep requesting the same $L$ blocks or any subset
in arbitrary chronological order, respecting the global
attachment budget. The blocks and their cyclic order are
fixed at opening. When asking for the crossing role at
distinct target blocks the recorded sites occur on the
chosen circle in their prescribed cyclic block order.
Individual positions in a block are chosen after seeing
the history. In particular this gives no independent
product of choices across histories.


## 7. Prescribed roles without depth loss along opposite sides [PROOF]

This strengthens the first version of §1, including §6.
**Keep depth $d$ on the new opposite support.** The two
new adjacent supports still receive depth $d-1$. Total
budget $m$, load $\gg\lambda/j^3$, both prescribed roles
and all index permissions are unchanged. In particular at
$j=1$ one may make order $k$ successive moves along opposite
circles, asking independently at each fresh anchor for
either role. At a crossing request the next opposite gap
is crossing. At a completing request it is completing.
This describes its role on entry only. The next request
may use a different role at a fresh position of the opened
block. The second version of §1 retains the separate benefit
of continuing along adjacent supports indefinitely within
the total budget.

**Separate status in each role.** Let $S_0$ be the prepared
positions after initial block deletions. At level $d\ge1$
start with $S_{d-1}$, the previous common pool, frozen until
the level ends. Make two independent copies of the event
family on $S_{d-1}$. In the family indexed by role $r_0$
require its two positions of role $r_0$ to have live status
for that role at this level. The other two positions only
need to be in $S_{d-1}$, even if they lose status at the
current level. This convention is essential. Both statuses
are initially live on each member of $S_{d-1}$.

* Apply the ordered event erasures within each family, with
  the same parameters as in §3.
* When a live status at $h$ fails the individual load test
  in its own role family, remove that status and record the
  failing test. Erase affected events in that family only.
  An occurrence of $h$ in the other two positions of a
  family is never directly affected by this rule.
* Measure block density using positions with **both**
  live statuses. At failure of the block, group or whole-list
  test remove all live statuses in that unit. Again only
  the two tested positions of each family are affected.
  Apply the rules until stable, then take $S_d$ to be the
  positions retaining both statuses.

The rules can be interleaved, with status losses processed
one at a time. Never reinsert an event within a level.
In (3) and §6 let $E$ now count all individually removed
statuses over all levels, including both losses if a gap
has two. Each such gap disappears from the common pool
by the end of the level. All bulk charges there apply since
a position losing either status is counted as a loss once
when measuring density. Bulk losses are permanent.

**Charging a single level and role.** If $E\ge\epsilon_0 I$,
select a common level and role with at least
$\epsilon_0 I/(2j)$ individually removed statuses. Use a
subset of this size up to rounding. These are distinct
positions all in $S_{d-1}$. Restrict to them and apply
[ordered depth §§2–3](quadrangle-ordered-depth.md)
at density $\asymp 1/j$ as in §3 above, including the two
additional tests. This gives initial mass
$\gg_{\epsilon_0} w^6/j^4$ in the local weights, in the
selected role family before erasures. Each event in the
restriction has two positions of the tested role.

Trace the first deletion of each such event. An ordered
erasure is charged as in §3, using only the certificates
from this family and level. A bulk deletion cannot be first.
Indeed the two tested statuses are both individually removed
at this level, so neither can be lost by a bulk deletion
before its individual removal. Bulk actions at the untested
positions have no effect. Nor can removing a different
status at a tested position erase this event. Therefore
every event outside the ordered erasure charge is available
at the **earlier individual loss of its two tested statuses**.
Use just that failing test. The forbidden portion is bounded
on the entire restriction as before. The remaining mass is
at most $O((I/j)\tau)$. Choosing the constants as in §3
gives the same contradiction. This proves $E<\epsilon_0 I$
and thereby the original root recount.

**Why the depth renews.** A chosen event in the final family
of a role uses an opposite gap with that status live. Its
block and group have therefore survived, and at least $2/5$
of the positions in each of their blocks belong to $S_d$.
The entering gap itself need not belong to $S_d$. For a
new request pick a fresh position from $S_d$ by §4, with
the permissions of §6. Both roles are available there.
The adjacent positions belong to $S_{d-1}$ and their blocks
are available at that level. They may have been discarded
at level $d$, which is why the proof still loses depth on
a move to an adjacent support. Old supports excluded from a
later level still satisfy the initial global protection of
§2. This verifies the induction without a compatibility or
independence assumption between the two role families.

For example with $j=1$ and $m=\lfloor c_0 k\rfloor$ the
block size is $O((R/k)^{4/3}k)=o(w)$. Starting with
either member of an opposite pair of a retained root,
one can successively enter $m$ new opposite circles by
single transverse crossings. The departing position on
each circle can be chosen near an arbitrary prescribed
rational turn in §6 from the entering position. Each
turn is in the original cyclic index coordinates. The
result gives many such chains and does not by itself
prohibit their coexistence.
