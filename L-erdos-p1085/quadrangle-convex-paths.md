# A convex two-path reduction for genuine full-rank quadrangles

Local manuscript. Use exactly the conventions, retained graph, weights,
good vertices and constants of [the original lower bound](rank-four-quadrangles.md).
This strengthens the geometric structure of the large subfamily.
No change to $W$, $U$, $\gamma$, $\epsilon$ or the eligibility test
in the original family is needed.

## Result [PROOF using the original incidence inputs]

Take a horizontal axis for which all marked points have different
horizontal coordinates and no marked point is a horizontal extremum
of any of its circles. In the excess regime there is still
$\Omega(w^6)$ weight of full-rank quadrangles with all of the following
properties, allowing a single common vertical reflection of the family.

* $a$ is leftmost and $b$ rightmost. Both intermediates lie strictly
  below the straight chord $ab$.
* All four **original surviving gaps** are graphs on lower
  semicircles. The two actual paths $a,C,p,D,b$ and $a,E,q,F,b$
  are strictly convex graphs. At each intermediate the incoming
  slope is strictly smaller than the outgoing slope.
* Both paths satisfy the original eligibility condition. The
  intermediate vertices can be ordered $x_p<x_q$ (here $x_v$
  denotes the horizontal coordinate of $v$). The opposite gaps
  $ap,bq$ then have disjoint horizontal domains. The only possible
  pair of intersecting opposite gaps is $pb,aq$.

This lower bound tolerates any $o(I)$ further gap deletions by the
original load estimate. It is enough for the excess contradiction
to control this subfamily, though this is not an upper bound on
the entire original family.

## 1. Paired occurrences and exceptional lines

Each circle has at most two gaps containing a horizontal extremum.
Ignore the occurrences at both ends of those gaps when forming pairs.
At a good vertex $p$ use circles on which **both** original incident
gaps survive and neither meets an extremum. One goes left, the
other right. They are in the same half of their circle. Write $N_+$
for the number on lower semicircles, $N_-$ for upper semicircles,
$N=N_++N_-$, and $D=D_p$. If $e_p$ counts ignored occurrences due
to extrema, set $\delta_p=D_p^0-D_p+2 e_p$. Then
$$
 2N\ge D-\delta_p,\qquad
 \sum_{p\text{ good}}\delta_p\le 0.01 I+O(n).
$$
Indeed of the original $D_p^0/2$ circles, each unpaired one costs
at least one missing or ignored occurrence.

Fix $\lambda=10^{-7}$. In the inversion about $p$ use the lines
containing at least $t'=\lambda U/R^2$ points of the **original**
punctured two-step ball. Call this set $\mathcal L'$. Avoiding
these lines implies original eligibility. The estimate
$|\mathcal L'|=o((D/R)^2)$ from §3 of the original proof is unchanged
for this fixed $\lambda$. Give inverted neighbors their original
weights $\mu_{pa}$ and denote the weight on a line by $M_l$.

For every fixed $\xi>0$ the lines in $\mathcal L'$ can be divided
into a bounded number of heavy lines and other lines with
$\sum M_l^2\le\xi D^2$, uniformly at good vertices for large $n$.
Indeed those with $M_l\le B R$ have square sum $o(D^2)$ for fixed
$B$. In the range $BR<M_l<\eta D$ the weighted line tail
$O(RD^2/h^3+D/h)$ at level $h$ gives $O(D^2/B+\eta D^2)$ by dyadic
summation. Choose $B$ large, then $\eta$ small. The remaining lines
are $O_\xi(1)$ in number. This division does not require the heavy
lines to have small total weight.

## 2. Tangent order and a triangle-free graph

Work in one semicircle class, reflecting vertically for the upper
class. List its paired circles in order of increasing tangent slope
at $p$. In the inversion, let $L_i,R_i$ be the images of their
left and right neighbors. For each heavy line remove the index of
the paired circle whose inverted line equals it, if present. Also
remove indices for which $L_i$ or $R_i$ is on two different heavy
lines. These removals cost $O_\xi(1+R)$ indices since two distinct
lines meet at most once and each neighbor has weight at most $R$.
Each remaining $L_i$ or $R_i$ has at most one heavy-line label,
and the two labels of an index cannot be the same heavy line.
Indeed the inverted supporting line already contains both images.

Join indices $i<j$ by an undirected bad edge if $L_i,R_j$ lie on
one heavy line. This graph has no triangle. In a triangle $i<j<k$,
edges $ij,ik$ must use the same heavy line at $L_i$. Edges $ik,jk$
must use the same heavy line at $R_k$. This puts both $R_j,L_j$
on that line, a contradiction. Thus for $s$ remaining indices
there are at most $s^2/4$ bad edges. For completeness, the degrees
at the ends of each edge sum to at most $s$, and summing this
inequality and using Cauchy gives the bound.

Every unblocked pair $i<j$ gives a candidate path, taking the left
gap of $i$ and the right gap of $j$. Discard ties in slope. Circles
tangent at $p$ have no other common point. In each tie group all
the left neighbors are therefore distinct. Since each is a neighbor
in the original retained multigraph with multiplicity at least $K$,
the group size is at most $D/K$. Summing over the groups costs
$O(D^2/K)=o(D^2)$ pairs. The slopes on the chosen arcs increase
strictly and jump upwards at the common endpoint.

The nonheavy lines of $\mathcal L'$ forbid at most $\xi D^2$
additional choices per class by the square-sum bound. Thus the
number of accepted paths, over the two classes, is at least
$$
 \frac{N_+^2+N_-^2}{4}-2\xi D^2-O_\xi((R+1)D+D^2/K)
 \ge \frac{D^2}{32}-\frac{D\delta_p}{16}
      -2\xi D^2-o(D^2). \tag{1}
$$
Here $D\ge w/2$, so the error is uniform. Strict convexity and the
left-to-right order imply the apex lies strictly below the chord
after the class reflection.

## 3. Weighted selection without changing the threshold

The good vertices have $\sum D_p\ge I$. Since
$\gamma_p D_p^2\ge w D_p-w^2/4$ and there are at most $n$ vertices,
$$
 \sum_{p\text{ good}}\gamma_p D_p^2\ge 3Iw/4.
$$
Also $\sum\gamma_p D_p^2\le2Iw$. Use $\xi=10^{-4}$ in (1).
The loss from $W_{ab}<U$ is at most $C_0\epsilon Iw/2<Iw/80$,
because only $x_a<x_b$ is used and the original support estimate
counts **ordered** pairs in both directions. The weight after this
loss, counted with $\gamma_p$ per path, is at least
$$
 Iw\left(\frac3{128}-\frac{0.01}{16}
              -4\xi-\frac1{80}-o(1)\right)>Iw/200.
$$

Write $Z_{ab,s}$ for the accepted path mass in semicircle class
$s\in\{+,-\}$ at a surviving diagonal. Cauchy gives
$$
 \sum_{a,b,s}\frac{U Z_{ab,s}^2}{W_{ab}}
 \ge \frac{U (Iw/200)^2}{4 Iw}=IwU/160000.
$$
For each first path, at most $1+t'$ choices of the other intermediate
are equal to it or make a concyclic or collinear quadruple. Their
total contribution relative to the unrestricted other path is at
most $R^2/U+\lambda$. Summed against first paths this costs at
most $2IwU(\lambda+o(1))$.

The restrictions by tangent order can correlate the circle choices.
To remove third-vertex and rank failures, bound their **absolute**
cost in the unrestricted original product with $W_{ab}\ge U$.
For any remaining vertex tuple the excluded fraction there is at
most $8/K+1/(K-2)$ by the original four-column argument, hence
the cost is $o(IwU)$. No independence within the restricted family
is used. Choose the heavier common class and reflect if necessary.
Swapping $p,q$ preserves the tests on both paths and their weights,
so we can retain $x_p<x_q$.

## 4. Exact remaining order test

Write $f_G$ for the lower graph of a supporting circle restricted
to its actual gap. On $[x_p,x_q]$ compare $f_D$ and $f_E$. A
change of sign between
$$
 p_y-f_E(x_p),\qquad f_D(x_q)-q_y
$$
forces an interior meeting of opposite arcs. Neither difference
is zero by the third-vertex exclusions. If there is no meeting,
one graph lies strictly above the other throughout the interval.
No other opposite pair can meet. Meetings of adjacent arcs away
from their common endpoint are not excluded by this argument.

With the notation of [the cap calculation](quadrangle-caps.md)
the subfamily with an opposite meeting and completion factor
$B\le L^6$ has weight at most $8n^2 L^6$ by charging the two
actual gaps. A remaining upper bound must address large completion
factors and the two strict graph orders on the overlap. In
particular strict convexity does not force opposite crossings.

## 5. One line per point, chosen simultaneously [PROOF]

The subfamily can be required to have an additional property. There
is a single slope $t_v$ assigned to each participating vertex $v$.
For every used gap on $G$ oriented from $u$ to $v$ with $x_u<x_v$,
write $s_{uv}=(v_y-u_y)/(x_v-x_u)$. Then
$$
 t_u < f'_G(x_u) < s_{uv} < f'_G(x_v) < t_v. \tag{2}
$$
In particular this holds on a **single graph** carrying
$\Omega(w^6)$ of the original full-rank weight.

First strengthen the selection in §2 by insisting on a rank separation
of at least $\beta D$ between the chosen indices in the original
class order, before heavy-line removals, with $\beta=10^{-5}$.
This costs at most $\beta D^2+O(D)$ choices at a vertex. The
additional total loss $2\beta Iw+o(Iw)$ leaves the bound $Iw/200$
in §3 valid. Each tie block has size at most $D/K=o(D)$, so there
are eventually at least $\beta D/2$ slopes counted with multiplicity
strictly between the two selected slopes.

After selecting the common class, at each vertex independently
choose a slope smaller than all incident lower-arc slopes with
probability $1/3$, a larger slope with probability $1/3$, and a
uniform slope from the original paired list of this class with
probability $1/3$. For an empty list give the third choice any value.
The first option at $a$ and second at $b$ suffice for those endpoints.
For $p,q$ the third option falls strictly in the jump with probability
at least $\beta/6$ unconditionally at each point. The vertices are
distinct. Thus every selected quadrangle survives (2) with probability
at least $(1/9)(\beta/6)^2$. Take a realization achieving the
expected lower bound. If desired perturb the slopes slightly to avoid
any finite set of ties, preserving all strict tests on surviving gaps.

The relation
$$
 u\prec v\quad\Longleftrightarrow\quad
 x_u<x_v,\quad t_u<s_{uv}<t_v
$$
is transitive, by the weighted-average formula for successive secants.
Every directed path made by switching arbitrarily between the used
gaps is a strictly convex graph. Each supporting circle contributes
a matching of used gaps, because two consecutive ones on that circle
would require the same derivative at their common vertex to be
strictly above and below its assigned slope. The matching assertion
does not extend to different circles.

## 6. Comparisons at the two intermediates [PROOF]

Keep $x_p<x_q$. Write $s=s_{pq}$ and $\ell_v(x)=v_y+t_v(x-x_v)$.
If $t_p>s>t_q$ then
$$
 f_D(x_q)>\ell_p(x_q)>q_y,\qquad
 f_E(x_p)>\ell_q(x_p)>p_y.
$$
This forces an opposite meeting **independently of the four circle
choices subject to (2)**. In the reverse order $t_p<s<t_q$, the
four points form a strictly convex chain since
$s_{ap}<t_p<s<t_q<s_{qb}$. The straight chords $pb$ and $aq$
cross. If the opposite arcs do not meet, one of two more restrictive
events must occur.

* If $f_D<f_E$ on the overlap, $q$ is in the cap of $pb$ and
  the assigned line at $q$ cuts the open gap $pb$ twice.
* If $f_D>f_E$ there, $p$ is in the cap of $aq$ and the assigned
  line at $p$ cuts the open gap $aq$ twice.

For the first case $f_D(x_q)<q_y$ and $q$ lies strictly below the
chord $pb$. Both endpoints $p,b$ lie strictly above $\ell_q$,
so there is a cut on either side of $x_q$ by continuity. The other
case follows using $a,q$ and $\ell_p$. Each fixed line and circle
can support at most one such twice-cut gap. This does not control
the number of completions with the same line and gap. The other
two cases $s<\min(t_p,t_q)$ and $s>\max(t_p,t_q)$ allow neither
conclusion in general.

## 7. A further exact constraint on the twice-cut case [PROOF]

In the first case let $r$ be the radius of $D$, $c$ its center,
$T$ the assigned line at $q$, and $d$ the chord length $|p-b|$.
The two cuts lie on the open minor gap, so their distance is
strictly less than $d$. Thus
$$
 r^2-d^2/4 < \operatorname{dist}(c,T)^2 < r^2.
$$
Moreover $q$ lies between the two cuts on $T$, and
$$
 0 < r^2-|q-c|^2 < d^2/4.
$$
This is the product of the distances from $q$ to the cuts. The
same assertions hold with $E,p,|a-q|$ in the second case. For
each circle the sum of the lengths of its used gaps is at most
its circumference. Consequently after the usual turn deletion
at $A/w$ for $A\to\infty$, the two defects relative to $r^2$
are at most $A^2/(4w^2)$. The condition uses one independently
fixed line per marked point, shared across every quadrangle.

## 8. Simultaneous tests by points and directions [PROOF]

The selection in §5 can supply three slopes $l_v<t_v<r_v$ at
each vertex. All used incoming derivatives are below $l_v$, all
used outgoing ones above $r_v$. At an intermediate $v$ both open
halves of the window contain at least $cD_v$ original paired-circle
slopes counted with multiplicity, for an absolute $c>0$.
In the random choice in §5 use three independent samples in the
third option and sort. For a prescribed jump there are eventually
at least $\beta D_v/2$ ranks strictly inside. Subdivide them into
five consecutive blocks as equal as possible and require the samples
in blocks one, three and five, respectively. Ties at block boundaries
cost $o(D_v)$ ranks, so both intervening blocks still supply
$\gg\beta D_v$ slopes strictly between the samples. This has constant
positive probability. At the two extreme options choose all three
slopes below or above the entire list of incident derivatives.
One can exclude realizations with poorly populated windows from
being used at an intermediate. The same expectation argument works.

For a comparable pair $p\prec q$ in §6 with no opposite meeting,
mark one of the following windows, according to the graph order.
$$
 \begin{array}{c|c|c}
  \text{order} & \text{vertex and slope window} & \text{gap cut twice} \\
  f_D<f_E & q,\ [t_q,r_q] & pb\\
  f_D>f_E & p,\ [l_p,t_p] & aq
 \end{array}
$$
In the first case every listed slope lies strictly between
$s_{pq}$ and $s_{qb}$, so the proof by two cuts works for **every**
slope in the window. In the second the interval is strictly between
$s_{ap}$ and $s_{pq}$. In particular the entire window lies strictly
inside the tangent-slope interval of the corresponding gap by
Rolle's theorem applied to the difference with the cutting line.

Let the footprint of a marked window be the union of **full lines**
through the vertex having slopes in the window. Also include the
window itself as directions at infinity. For every fixed finite
test point $u$ at most two gaps on each circle can account for
any footprints containing $u$. Indeed the corresponding cutting
line contains $u$. If $u$ is in the open disk it is between the
two cuts and belongs to the unique cap. On the circle it is one
of the cuts, interior to the gap. Outside the disk, the polar
angle about $u$ has equal values at the two cuts, since both lie
on the same ray from $u$. On the intervening arc it has a stationary
point (take a branch on the disk). This gives a tangent from $u$
in the open gap, and there are at most two such tangents. The
direction-at-infinity case follows from the same tangent argument.

For **any** probability measure $\sigma$ on test points and
directions, quadrangles in this case whose marked footprint $V$
has $\sigma(V)\ge\zeta$ have total weight at most
$$
 16 n w U/\zeta. \tag{3}
$$
Integrate the preceding count using the load bound $8wU$ for
each gap. This applies to an empirical law chosen after the family
and the windows are known. With $\zeta=w^5/(n^2 L^6)$ the result
is $O(n^2 L^6)$. With $\zeta=A/w$ for $A\to\infty$ it is
$o(w^6)$. In particular, if this case alone carries a fixed
positive multiple of $w^6$, no $o(w)$ fixed test points and
directions can hit all its footprints. There must be $\Omega(w)$
pairwise disjoint marked **slope intervals**, by the greedy
earliest-right-endpoint stabbing algorithm on the real line.
This last assertion concerns intervals, not disjoint plane regions.

One can also take $\sigma$ to be the law of tangent slopes at all
paired occurrences in the chosen class, or the uniform law on
marked points. This test remains meaningful when physical angles
are arbitrarily small. There is no lower bound here on the mass
of an arbitrary marked footprint for any single global law.

## 9. A necessary incidence configuration in the exceptional case

Suppose the comparable case of §8 with **no** actual opposite
meeting still contributes at least $c_0 IwU$ for fixed $c_0>0$.
There is then a set $S$ of actual intermediate vertices carrying
$\sum_{z\in S}D_z\gg I$, each with a choice of one fixed half-window
$J_z$ and corresponding double cone $V_z$, such that
$$
 \sup_{u\text{ finite or at infinity}}
       \sum_{z\in S:\ u\in V_z}D_z \ll_{c_0} n. \tag{4}
$$
In addition each $J_z$ contains the tangent slopes at $z$ of
$\gg D_z$ distinct marked circles having both original retained
gaps at $z$. One may keep just one of the two graph orders.

Indeed take the heavier order, denote the weight marked at $z$
by $M_z$ and use the load bound to get $M_z\le8D_z wU$.
Discard vertices with $M_z<c_0 D_z wU/8$. This costs at most
$c_0 IwU/4$ since $\sum D_z\le2I$. On what remains (4) follows
from the fixed-point bound $\sum_{z:u\in V_z}M_z\le16 n wU$.
The slope assertion is precisely the buffer in §8.
The vertex cutoff of [the four-shift estimate](quadrangle-four-shifts.md)
may be applied first. In particular $|S|\gg I/H$ with
$H=n^{2/3}w^{-5/6}\ell$, hence $|S|\gg n^{17/18}/\ell$.

For independent draws from $S$ with probabilities proportional
to $D_z$, the two half-windows intersect with probability $O(1/w)$.
An intersection puts the left endpoint of one interval inside the
other, so this follows from (4) at infinity. For any deterministic
choice $u_z$ of a point associated to the first draw, the probability
that it lies in the second double cone is also $O(1/w)$. This
extends the small-footprint requirement to an incidence-weighted
set of vertices. It does not prove that (4) is impossible.

## 10. Extending the test to every nonmeeting with crossing chords

The line test has a version that needs no comparison of $t_p,t_q$.
If $s_{ap}<s_{pq}<s_{qb}$, the chords cross. In the case
$f_D<f_E$ use the entire **open** slope interval
$(s_{pq},s_{qb})$ at $q$. In the other order use
$(s_{ap},s_{pq})$ at $p$. Each line with slope in this interval
cuts the specified open gap twice, by exactly the argument of §6.
The fixed-point estimate and (3) apply with these larger event-specific
windows. The uniform rich tangent count in §9 requires the rank buffer
and is not asserted for these open intervals.

The remaining geometric possibilities when opposite arcs do not
meet can be described without tangent tests. If $f_D<f_E$ then
$p$ is below the straight chord $aq$, hence $s_{ap}<s_{pq}$.
Unless the chords cross, $s_{pq}\ge s_{qb}$, placing $q$ in the
closed triangle $apb$. If $f_D>f_E$ then $q$ is below the straight
chord $pb$, hence $s_{pq}<s_{qb}$. Unless the chords cross,
$s_{pq}\le s_{ap}$ and $p$ is in the closed triangle $aqb$.
Equality allows a collinear triple. Both intermediates are strictly
below $ab$ by §2. Thus once actual meetings and the cap class are
set aside, the remaining order is a triangle containment.
