# Iterating the ordered tests on the four actual root gaps

This combines [ordered occurrences](quadrangle-ordered-occurrences.md)
with [induced extensions §§1–5](quadrangle-induced-trees.md).
It keeps the original certified measure on the root. The
auxiliary crossed events use the separate four-factor count.
No lower bound for crossings in the original measure is assumed.

## 1. Statement

In the original excess regime put $P=n^{1/3}$,
$w=P k^{1/3},\ I=nw,\ k=w^3/n,\ \lambda=w^5/n$.
Use the preparation, the parts, and the original-gap pool
of induced extensions §§3–4. In addition remove gaps incident
to a mark of full degree $\ge P^{6/5}$ or containing an
interior intersection of this degree. This costs $o(I)$
as in ordered occurrences §3. Choose positive integers
$m,j$ with
$$
          j\le\sqrt k,\quad mj\le c_0 k,\qquad
          \tau\le c_1\lambda/j^3                            \tag{1}
$$
for sufficiently small fixed constants. Use $g_x$ as in
induced extensions §4. The thresholds below refer to
four-factor load with those weights.

A family of original certified quadrangles of original weight
$\gg w^6$ has **all four of its actual copies** surviving
to depth $j$ in the following process.

* At each level take all full-rank crossed events on the
  previous pool. Run the three erasures of ordered occurrences
  §1 to exhaustion, with its $s,r,J_z,J_F,K_z,K_q$ and with
  the third test budget $J=m$. Use this common residual
  event set for the whole level.
* Keep a gap for the new pool when in each requested role,
  after every allowed test at that gap, its residual load
  exceeds $\tau$. The tests include all the adaptive and
  conditional lists in induced extensions §§1–2. In addition,
  for each choice of an actual adjacent copy to the given
  gap, forbid up to $K_z$ possible locations of the
  distinguished crossing. Use both adjacent positions and
  allow the lists to be different at each choice. The
  forbidden tests for this load may depend on the gap,
  its role, the level and the history. They do not change
  the event pool for any other gap.

Thus an attachment on a side of positive depth, crossing
or completing as requested, can be chosen in the common
ordered event family of that depth. Its three new gaps
have depth at least one less. All active crossing gaps
in that family have the disjoint-interval grids of ordered
occurrences. This last assertion is about the residual
family **before** the individual forbidden lists are used.
The chosen side retains its depth for later requests.

## 2. Restricting to the common failed round [PROOF]

We detail the additional estimates needed in the proof
of induced extensions. Its preparation gives
$$
 k\ll P^{3/11},\quad R\asymp P^{1/3}k^{-2/9},
 \quad\beta_i\ll w/k
$$
where $\beta_i$ is the reciprocal cost of part $i$ before
the within-part clipping of [adaptive lists §3](quadrangle-adaptive-lists.md).
If at least $I/100$ gaps are lost in these $j$ levels, take
the common failed round and role, freeze a failing test at
each of its gaps, restrict shores, direction and branch,
and take the multiplicity threshold $\gg k/j$ as there.
After the light part deletion one has current counts $h_i$,
local weights $f'_x\le g_x$, and
$$
 W_i=h_i/\beta_i\gg w/j,\quad
 f'_x d'_x\le W_i,\qquad
 \sum_i h_i\gg I/j,\quad \sum_i\beta_i\ll n .
$$
Here $d'_x$ is the degree in this restriction. In each
remaining part the starting crossed lower bound with $f'$
is $\gg W_i^4$. Its sum is
$$
         \sum_i W_i^4\gg w^6/j^4\ge n^2 .                    \tag{2}
$$
Indeed Hölder gives the lower bound
$(\sum h_i)^4/(\sum\beta_i^{4/3})^3$ and
$(\sum\beta_i^{4/3})^3\ll n^3w/k$.
The implicit constant applies to the whole inequality.
These are the initial events at the common level before
any of its ordered erasures. As in ordered occurrences §2
the actual deletion certificates restrict to these events.

## 3. Paying for the ordered erasures [PROOF]

Let $\alpha=1/48$ and use the same
$B=\lceil P^{2/3-3\alpha}\rceil$,
$t=P^{1/6+\alpha}$ as in ordered occurrences §3, but take
$$
                T=P^{2/3+\alpha}k^{-4/9}.
$$
This tends to infinity and $T\le n^{1/4}$ eventually.
Temporarily set aside all the events crossing at a point of
degree at least $T$, and those having an endpoint of
a crossing gap with joint degree $\ge t$ there, measured
on the full prepared gaps. For the global charge use
the original selected gap degrees $d_x$ and $g_xd_x\le 2w$.
The estimates in [location fans §2](quadrangle-location-fans.md)
bound the total mass in $g$, hence also in $f'$, by
$$
 O(R^2n^2/T+ R^2 T I(1+w/t^2))=o(n^2).
$$
For the first term the ratio to $n^2$ is $O(P^{-\alpha})$,
and for the latter two terms the ratios are
$O(P^{-2/3+\alpha}k^{-5/9})$ and
$O(P^{-\alpha}k^{-2/9})$. This absolute charge is used
only at the one selected round. By (2) it can be absorbed.

Inside each remaining part use the large-site cost
$O(h_i W_i^2)$ of ordered occurrences §4. The last-edge
test costs $O(m h_i W_i^2)$ by the three-edge estimate.
Both ratios to $W_i^4$ are $O(mj/k)$ since
$h_i/W_i^2=\beta_i/W_i\ll j/k$.

For the other estimates observe
$$
 \frac{\beta_i}{W_i^2}\ll\frac{j^2}{wk}\le\frac1P,\qquad
 \frac{\beta_i}{W_i}\ll\frac jk\ll1.                       \tag{3}
$$
Hence the three block costs relative to $W_i^4$ are
$$
 O\left(\frac{sMRB}{P}
       +\frac{sJ_F R^2}{B^2}
       +\frac{sJ_z tR}{B}\right)=o(1).
$$
Here $M=3r\,2^{8r}$. These are bounded by the powers
checked in ordered occurrences §5 since $R\ll P^{1/3}$.
For the adjacent-pair erasures the relative cost is
$O((K_q R^2+K_z tR)/P)=o(1)$. The same last bound
covers the new individual location lists at the failed
gap. Indeed in an adjacent pair exactly one gap has a
crossing role and the other is a connector, independent
of the role of the failed gap. The pair specifies the
crossing gap, the other crossing gap's endpoint and the
list. Each listed location permits at most $tR$ choices
up to a bounded factor. Sum the weights of the adjacent
pairs, using $O(h_i W_i)$.

All other frozen forbidden tests are absorbed by the
estimates of induced extensions §§1–2. Take $c_0$ small
enough for the combined constant times $mj/k$. The
common-round lower bound therefore forces
$$
             (I/j)\tau\gg w^6/j^4,
$$
contradicting (1) with small $c_1$. Fewer than $I/100$
physical gaps disappear. Recount strengthened eligible
paths as in induced extensions §5, including the additional
$o(I)$ losses in the initial nonmatching budget by adjusting
the preparation constants. This proves the claimed original
root weight with the **unchanged** $W_{ab}$.

## 4. Recording the new crossing points themselves [PROOF]

In the induced construction one can now also record the
distinguished crossing of each new rectangle as an additional
point incident to exactly its two crossing supports. All
such points are distinct, and the new incidence matrix
including them has no other incidences. This statement
does not require the root to cross. The added points are
not treated as selected marks in any original cyclic list.

Use at most $m$ attachments overall. For the next attachment
forbid new marks already used or on old supports as in
induced extensions §3. This also excludes all previously
recorded crossing points. The mark bound on old supports
refers only to original marks of the part. On each new
support forbid extra incidences with old marks **and**
with the previously recorded crossing points. These are
fewer than $20m$ points per support. The two endpoints are
known for this test. Each extraneous point forbids at most
one support through the endpoints.

Let $h$ be the retained attachment side. If it is crossing,
use a new location list on it consisting of the marked
points in the part on its circle and all intersections
with the other old supports. There are fewer than
$\lceil P^{1/4}\rceil+2(4+3m)$ points. An old crossing on
this support also lies on another old support. If $h$
is completing, one adjacent choice is a new crossing gap.
On that chosen gap use the marked points in the part on
its support and all intersections with **all** old supports.
Again this costs $O(P^{1/4}+m)<K_z$ for large $P$,
since $m\ll k\ll P^{3/11}$. The new crossing support is
distinct from every old one by the fresh mark test. These
lists exclude every coincidence between the new crossing
and an old point, every original mark of the part, and
any unwanted incidence with an old support.

Finally exclude the new crossing point from each **new**
completing support by the last-position test, since its
location is specified by the other copies. For the new
support's own two endpoints such a condition is unnecessary
if the proposed location were one of them, since all eligible
events already have that location in the interiors of crossing
gaps and none of their endpoints is an extra incidence.
For every other point this costs at most one support and fits
the same $20m$ allowance together with the old points.
All choices obey the dependency rules. This proves the
assertion by induction. The tests on marks of the part
impose no condition on unrelated marks in other parts.


## 5. Prespecified intervals for successive attachments [PROOF]

An order constraint can be imposed even **after** individual
exclusions, with the following tradeoff. Let $1\le l\le m$,
$j\le\sqrt k$, $2lmj\le c_0 k$, and $\tau$ as in (1).
Apply §§1–3 with parameter $m'=2lm$ in place of $m$.
At every surviving physical side of positive depth, for a
crossing request, there exist $l$ disjoint ordered subintervals
of its open gap with this uniform guarantee. In any one of
them the load exceeds $\tau/(2l)$ after every allowed test
with each budget reduced to its floor after division by $2l$.
Use the level at which this side is requested. The intervals
can be fixed before any history is specified.

To prove this, order the finitely many distinct crossing
positions of all candidate events at the given side. Take
the shortest remaining prefix having the stated guarantee,
and repeat. If fewer than $l$ prefixes are obtained, their
prefixes without the last position and the final remainder
give at most $l$ intervals failing the guarantee. Choose
one failing test for each such interval. Their union fits
the full budgets, including in every conditional list
separately. Also forbid the fewer than $l$ last positions
by adding them to the crossing location lists for every
adjacent choice. There is room since $l\ll\sqrt{k}$ and
$K_z\gg P^{2/5}$. The surviving load would be at most
$l\tau/(2l)$, contrary to the test for the full side.

The tests needed for the $m$ actual attachments of §4
fit the reduced budgets. For conditional choices use
$20m'/(2l)=20m$ and the $20m' \lceil P^{1/4}\rceil$
mark allowance in the same way. The location allowance
suffices because
$$
      l(P^{1/4}+m)
        \ll P^{1/4+3/22}+P^{3/11}=o(P^{2/5}).
$$
Thus the $l$ intervals may be used in any requested order
on one side, with the decisions made adaptively. For
example at depth one, order $\sqrt{k}$ attachments on
one original side can have any prescribed relative ordering
of their distinguished crossing points, with all previously
recorded marks and sites respected. At $l=1$ the full
single-side budget still has order $k$ at depth one.
There is no assertion of a jointly valid product of
independent choices inside all intervals. The adaptive
choices use the previous history.

## 6. What remains

The statement gives simultaneous ordered extensions on
the actual sides of positive original root weight. It does
not convert those original roots into crossed ones in that
measure. The witnesses at successive calls can use different
long lists, and the proof does not give a contradiction
from the occurrence of many active intervals on one list.
