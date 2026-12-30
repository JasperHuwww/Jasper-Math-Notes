# A bound on singular plane classes at a fixed pair of crossing circles

Local manuscript continuing [the annular calculation](quadrangle-annuli.md).
Use its sites $(C,F,z)$, $I=nw$, $K_0=w^3/n$ and scales $t$.
All arcs on each connector still have **original** list distance
in $[t,2t)$. The final crossing arcs in this argument may use
between $t/2$ and $4t$ original steps. We do not change the
weights of the original quadrangle problem.

## 1. Statement

[PROOF] For absolute $t_0$ sufficiently large and $c$ sufficiently
small the annular lower bound with **rank four** holds for
$$
 t_0\le t\le \min(n^{1/125},cK_0^2) . \tag{1}
$$
Specifically sum over ordered sites the number of ordered
pairs of distinct connector circles $D,E$ on the two prescribed
sides that admit such a quadrangle. Its weight may be taken to
be one. The total is $\gg w^6 t^2$. The four points are
distinct and not on a common circle or line, each support
contains exactly its indicated two vertices, and the crossing
arcs meet once transversely at $z$ in their interiors. Endpoints
on either side of $z$ are within the first $2t$ selected marks
as before. The crossing arcs are monotone and turn less than
$\pi$. They need not be members of the pruned candidate lists.
In particular the dyadic bound on the number of scales for fixed
$C,F,D$ in [the annular note, §1](quadrangle-annuli.md) is unchanged.

The main upper estimate below is
$$
 \sum_{C,F,z}\sum_{\Pi:B_\Pi(C,F,z)\ge T} B_\Pi(C,F,z)^2
 \ll n^2 K_0 (t^4/T+t^2),\qquad T\ge C_0 t. \tag{2}
$$
Here $\Pi$ ranges over the planes containing the parameter
points for the two fixed supports. A singular event has both
its connectors in the same plane. The definition of $B_\Pi$
in §3 counts actual connectors with marked endpoints. Estimate
(2) does not assume the size bound in (1).

## 2. Circle coordinates and weighted starting events

Write $v_G=(u,v,r)$ if the circle $G$ is
$x^2+y^2+u x+v y+r=0$. A mark $p$ determines an affine
plane $P_p$ of parameters. A line through $v_C$ containing
two other circle points describes a pencil. If one of its
other circles and $C$ both pass through $p$, then every circle
on the line passes through $p$. Two distinct circles have at
most two common points.

Use the annular construction without the low-multiplicity cutoff.
Let $d_p$ be the original selected degree, put
$g_p=\min(1,w/d_p)$ for positive degrees, and give each arc
weight $\sqrt{g_p}$ when $p$ is its column endpoint. The lower
bound in the strip proof now uses
$$
 \sum_p g_p N_p^2\ge
 \frac{(\sum_p N_p)^2}{\sum_{p:d_p>0}g_p^{-1}}\gg Iw t^2,
$$
since the denominator is at most $2n$. All absolute errors
only decrease. Thus we start with events of total weight
$\gg w^6t^2$, weight $g_p g_q$ in the order
$a,C,p,D,b,F,q,E,a$. All tests in §1 hold except possibly
rank. This step uses the full third-vertex estimate, not the
rank cutoff of the previous note.

The four point lifts are independent. Hence rank fails exactly
when the four circle parameters are coplanar. Neither connector
is on the parameter line $v_C v_F$, since it shares a mark with
$C$ outside $F$. Thus each connector defines a unique plane
through that line, and rank fails exactly when their planes
coincide. Equivalently, if $z'$ is the other intersection of
$C,F$, the two homogeneous evaluations at $z,z'$ have kernel
spanned by the two homogeneous circle vectors. Equality in the
projective ratio of these evaluations characterizes this same
failure, as noted in the independent audit.

## 3. Weighted plane count [PROOF]

For a site $(C,F,z)$ count choices $(p,D,b)$ satisfying the
following relaxed tests.

* $p$ is among the first $2t$ marks on $C$ in either direction
  from $z$, with $p\notin F$. Likewise $b$ is on $F$, off $C$.
  Both are selected on $D$, of original list distance at most
  $2t$ there. Require $D$ distinct from $C,F$.
* $v_D$ is in the plane $\Pi$ through $v_C,v_F$.

Let $B_\Pi(C,F,z)$ be the sum of $g_p$ over these choices.
The other connector has upper bound $B_\Pi(F,C,z)$, with the
weight at $q$ on $F$. We may ignore circles $C$ with fewer
than $8t$ original marks throughout, since these support no
starting events. In (2) we restrict both site supports this way.

### Group by a short window of $C$

Partition the original cyclic positions on $C$ into blocks with
between $t$ and $2t$ positions. For a site assign $z$ to the
block of the next mark, using a fixed direction and ignoring
$z$ itself. Enlarge that block by $2t+1$ positions on either
side, so the resulting window $W$ covers all possible $p$.
Each $C$ has $O(h_C/t)$ windows for list length $h_C$.

Fix one window on $C$. Form the weighted list of $(p,D)$ with
$p\in W$ selected on $D\ne C$, of weight $g_p$. Its sum is
at most $O(tw)$. Group these entries by the line through
$v_C$ and $v_D$. In any plane $\Pi$ containing $v_C$ remove
one line of largest group weight **from that plane's count**.
Write $s_\Pi$ for the remaining total in the plane. Then
$$
 \sum_\Pi s_\Pi^2\ll(tw)^2. \tag{3}
$$
Indeed, for group weights $w_j$ in one plane with sum $s$,
$s_\Pi^2\le s(s-\max w_j)\le\sum_{j\ne k} w_j w_k$.
Two distinct lines through $v_C$ determine just one plane.
Only finitely many planes have positive $s_\Pi$.

For a fixed $F,z$ the removed line supplies $O(t)$ choices.
For each eligible $b$ off $C$, the plane $P_b$ meets that
line in at most one point since $v_C\notin P_b$. For this $D$
there are at most two choices of $p$ shared with $C$. Thus,
at threshold $T\ge C_0t$ for sufficiently large $C_0$,
at least half the counted weight comes from the remaining lines.

### Inside the plane

For fixed $C,W,\Pi$, on the remaining lines let $m_b$ count
the weight of $(p,D)$ for which $b\notin C$ is selected on $D$
within $2t$ steps of $p$. Then
$$
 \sum_b m_b\ll t s_\Pi,\qquad \max_b m_b\ll t .
$$
For the second bound, given $p,b$ there is at most one such
$D$ in $\Pi$ when $\Pi\ne P_p$. The constraints $P_p,P_b$
intersect in a line through $v_D$ not containing $v_C$, and
$P_p\cap\Pi$ is a line through $v_C$. If $\Pi=P_p$,
a tested $F$ in $\Pi$ would contain $p$, forbidden by the
definition of $B_\Pi$. Accordingly omit any $p$ with
$P_p=\Pi$ from this $m_b$ construction. This omission does
not change the required upper bound.

For each tested $F$ in $\Pi$ the remaining sum at a site is
bounded by
$$
 H_F=\sum_{b\text{ selected on }F}m_b .
$$
Inside $\Pi$ each $b$ gives a line $P_b\cap\Pi$ if it
contributes. A line can have at most two such labels when
it contains two distinct parameters of circles, since those
circles share every label on it. If it contains only one
original circle parameter then it cannot contribute a
$D,F$ combination with $D\ne F$. Drop these latter lines
from $H_F$ and its definition of $m_b$ when needed. The
remaining $H_F$ may still count $D=F$, harmless for an upper
bound. Also $H_F\le 4t s_\Pi$, but this crude maximum will
not be used. For the upper tail instead use
$$
 H'_F=\sum_{(p,D):D\ne F}g_p
    \#\{b\text{ in the construction selected also on }F\}
 \le 2s_\Pi.
$$
This dominates the remaining weight at every relevant site and
is itself bounded by $H_F$.

For any $j$ distinct tested circles $F$, the weighted
Szemerédi–Trotter bound in the plane gives
$$
 \sum_F H'_F\ll t s_\Pi^{2/3}j^{2/3}+t s_\Pi+t j.
$$
Indeed combine identical lines and sample with probabilities
proportional to their weights divided by an absolute multiple
of $t$. Apply the ordinary point-line estimate and concavity.
Ordinary Szemerédi–Trotter follows by joining consecutive points
on the lines and the [simple crossing inequality](next-dense-low-codegree.md).
At level $u\ge T/2$ this implies
$$
 \#\{F:H'_F\ge u\}\ll t^3s_\Pi^2/u^3+t s_\Pi/u.
$$
Use dyadic summation to $2s_\Pi$ and the at most two sites
per $C,F$. The sum of squares above the original threshold
in this plane and window is at most
$$
 O((t^3/T+t)s_\Pi^2).
$$
Sum (3) and use $O(I/t)$ windows. The result is
$O((t^3/T+t)t^2 w^2 I/t)$, which is exactly (2).

## 4. Obtaining independent pairs of connectors [PROOF]

We want every combination of two retained connector choices
at a given site to work, apart from rank. The broadening of the
two crossing arcs in §1 is used precisely here.

At a site keep just one class of the starting events, losing at
most an absolute factor in weight. Fix the sides of $z$ on
$C$ containing $p$ and $a$ and similarly the sides on $F$
containing $b$ and $q$. On each of $C,F$ record which arm from
$z$ contains at least half the steps of the arc, counting an
arm ending at the $j$-th mark with length $j$. The sum of the
arm lengths equals the original number of steps if $z$ is
itself a selected mark of that support and exceeds it by one
otherwise. Choose the longer arm with an arbitrary tie rule. Also record one
of $C,F$ whose chosen arc avoids the other intersection $z'$.
There is one since the two arcs intersect only once. There
are only a bounded number of classes. The original arcs on
each support lie within the same monotone semicircle containing
$z$ because they are monotone and $z$ is interior. Thus when
the two arms on each support are recombined, the new arcs
are monotone of turn less than $\pi$, have between $t/2$ and
$4t$ steps, and still meet just once. The lower bound uses the
chosen long arm and at least one mark on the other arm. The
record concerning $z'$ ensures that at least one of the
recombined arcs avoids it.

Each starting event specifies a first choice $(p,D,b)$ and
a second choice $(q,E,a)$. Independently color the marks of
$C,F$ off their two common points with three colors. Retain
a first choice if its two prescribed endpoints have color 1
and any other intersections of $D$ with the two supports at
noncommon marks of these supports have color 0. For a second choice
use color 2 at its endpoints and color 0 for other such
intersections of $E$. Each original event survives with at least
a fixed positive probability since no third vertex is present.
This ensures that all mixed choices have the required exact
incidences, including distinct supports. A connector passing
through all four endpoints could not pass both tests.

For the noncyclic test invert about $z$ and take the image
of $z'$ as origin. The images of $C,F$ are two intersecting
lines. Use signed distances $P,A$ on the first and $B,Q$ on
the second for $p,a,b,q$. They are nonzero. The four original
points lie on a generalized circle exactly when $PA=BQ$,
by power of the origin on the two lines. Indeed a line cannot
contain two distinct points on each, and a circle through three
of the images has its fourth intersection determined by this
identity. Independently two-color all the finitely many ratio
values and require different prescribed colors at $P/B$ and
$Q/A$ respectively. This retains a quarter of the starting
weight in expectation. Hence there are two lists of choices
at each site whose entire Cartesian product works apart from
rank and whose product weights sum over sites to $\gg w^6t^2$.
To see the last assertion, every surviving starting event gives
a distinct pair of choices, since its arcs through $z$ and its
roles are specified. The two lists may be chosen afresh at
each site.

## 5. Removing matching plane classes [PROOF]

At a site let $A_\Pi,B_\Pi^*$ count the two resulting lists
in plane $\Pi$ with weights $g_p,g_q$ respectively. Write
$A=\sum A_\Pi$, $B=\sum B_\Pi^*$. Their product $AB$ counts
the new combinations. The singular part is
$\sum A_\Pi B_\Pi^*$. When both entries are below $T$,
the sum over these planes is at most
$$
 T\min(A,B)\le T\sqrt{AB}\le AB/2+T^2/2.
$$
The rest is bounded by the sum of squares of all entries
at least $T$, since each product is at most the larger square.
The two applications of (2) are legitimate because the two
lists count subsets of the choices defining $B_\Pi(C,F,z)$
and $B_\Pi(F,C,z)$. Consequently the total nonsingular weight
is at least
$$
 c_0 w^6t^2-O(n^2 T^2+n^2 K_0(t^4/T+t^2))
$$
for some absolute $c_0>0$. Choose $T=\epsilon K_0 t$, first
fixing $\epsilon$ sufficiently small. Since $K_0\to\infty$
this meets the lower threshold in (2). The error divided by
$w^6 t^2=n^2 K_0^2 t^2$ is
$$
 O(\epsilon^2+t/(\epsilon K_0^2)+1/K_0).
$$
This proves the claim for (1) by choosing $c$ sufficiently
small. As before a fixed ordered pair $D,E$ at a site accounts
for at most 16 choices, each of weight at most one.

## 6. Scope

This extends the full-rank range from order $K_0$ to order
$K_0^2$ with the stated broadening of just the two crossing
arcs. The plane tail (2) also gives the optimized error
$O(n^2 K_0^{2/3}t^{8/3}+n^2K_0t^2)$
on using $T=(K_0t^4)^{1/3}$ in §5. It is an upper bound
on the cost of excluding equal plane labels after absorbing
half the product. It does not bound the contribution from
**different** plane labels. This latter contribution is the
substantial remaining issue.

## 7. Arbitrary exclusions in the circular order of planes [PROOF]

A stronger conclusion holds. At each site consider any prescribed
relation on first and second plane labels with at most $r$ partners
per label **in either direction**, including the equal-plane pairs.
The relations may depend on the input lists separately at every
site. For any integer
$$
 1\le r\le c_3 K_0/\sqrt t
$$
with sufficiently small absolute $c_3>0$, there are still
$\gg w^6t^2$ full-rank choices as in (1) **outside the relation**.
In particular the assertion applies to two labels close in the
cyclic order of the pencil of planes through the parameter line
$v_Cv_F$. This is an order bound, with no minimum angle assumed.
One can also exclude a union of prescribed matchings or any
fixed degree-bounded graph of near coincidences at each site.

Indeed run §4 unchanged. For the forbidden products in which
both factors are below $T$ the sum at the site is at most
$$
 rT\min(A,B)\le AB/2+r^2T^2/2.
$$
Each remaining product is at most the larger square. Each large
entry pays at most $r$ times. Thus the loss after absorption of
half the product is at most
$$
 O\left(n^2 r^2 T^2+r n^2 K_0(t^4/T+t^2)\right).
$$
Use $T=\epsilon K_0t/r$. The threshold condition holds for
sufficiently small $c_3$ after fixing $\epsilon$. The error
as a fraction of $w^6t^2$ is
$O(\epsilon^2+r^2 t/(\epsilon K_0^2)+r/K_0)$.
Adjust the constant in (1) so the stated interval includes 1.
For the cyclic test one may use the order of all possible
labels at the site before the choices in §4, or the order on
the actual two lists after that step. Keep the two copies of
an equal label identified when defining the circular distance.

A related direct upper bound without absorption holds for pairs
in the forbidden relation with **at least one label of mass
$\ge T$**. Even before forming the product lists of §4, their
total weight is $O(r n^2 K_0(t^4/T+t^2))$ by (2), where mass
refers to the appropriate $B_\Pi$ including its endpoint factor.
For two prescribed sets of at most $r$ labels each, including
the light-light pairs costs at most $2n^2r^2 T^2$ more. Thus
one can also rule out concentration on the top $r$ labels
in both roles. This latter test does not bound the contribution
from a single concentrated role paired against a diffuse one.
