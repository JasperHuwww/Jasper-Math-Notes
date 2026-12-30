# Repeated supports at two fixed poles

The independent collaborator suggested counting unrefined wedges
before imposing any site order. This avoids paying for small blocks
twice. The calculation below is quantitative in the tested weight
and gives another restricted upper bound.

## 1. Statement

Use any subfamily of the cleaned original records from
[signed poles §2](quadrangle-signed-poles.md). Give the ordered
pair roles $P,K$ with the first site $z$ in the actual anchor on
$P$. Keep the second site $z'$ as well. If a family of the following
kind of size $\ge c h$ is absent, $1\le h\le Xk^4$, then
$$
                      Q_0\ll n^2\sqrt{h/X}.                   \tag{1}
$$

There are two fixed, distinct poles $P_1,P_2$ and different
$K_i$. Each $(P_j,K_i)$ has its own certified original record.
All ordinary marks and all sites are distinct, and the supports
coincide only as prescribed by the common $P_j$ and common $K_i$.
The union has exactly the designated incidences, including the
four recorded sites per $i$. Thus the anchors on each $P_j$ are
pairwise endpoint-disjoint and their order is the order of the
actual first sites. The two gaps on each $K_i$ have no common
endpoint. We do not assert that the sites lie on those $K_i$
gaps in the projected case.

For a fixed positive fraction of $w^6$ take $h$ a small constant
times $X k^4$. For the target upper bound take $h=XL^{12}$.
Section 3 adds a simultaneous order test on $\gg h^{1/3}$ indices.
This does not require the two poles to be disjoint.

## 2. Weighted wedges [PROOF]

The price per ordered pole pair is $\le A=C R^2$.
Write $T=Q_0$, and suppose $T\ge C' n^2\sqrt{h/X}$.
Two independent draws from any **one** pole of total price
$\gg \lambda h$, where $\lambda=w^2 k$, have unwanted
incidences or coincidences with probability $O(1/h)$ except
for that pole's prescribed incidences. Use
[signed poles §4](quadrangle-signed-poles.md) with the full
pole as the sampling domain. The proof uses only a lower
bound on the sampling mass there. In particular no shortness
test, direction or common block is needed. The same marginal
bounds hold for a distribution dominated by the original
weights divided by $c\lambda h$. They also apply across two
different reference poles for point coincidences and private
support coincidences, and for extra incidences of off-pole
points against private supports. For an on-pole point always
exclude first the case where the other support is precisely
its reference pole.

Write $t_K$ for total price with second pole $K$. Retain
$t_K\ge T/(2n)$, keeping at least $T/2$. Here
$$
            T/n\gg \lambda h,\qquad
            T^2/(n^3 A)\gg\lambda h                           \tag{2}
$$
by $h\le Xk^4$, $X\gg1$ and the parameter identities. At each
retained $K$ take ordered pairs of records with product weight.
All but an $O(1/h)$ fraction have exactly the desired joint
properties, by the preceding observation at $K$. In particular
the other poles are distinct. We may assume $h$ exceeds a
large fixed constant. For bounded $h$ one may make the constants
in (2) large enough for a fixed sufficiently large sampling
parameter instead, since $Xk^4\to\infty$.

The total clean wedge weight is $\gg \sum_K t_K^2\gg T^2/n$.
Some ordered $P_1,P_2$ thus carry weight $\gg T^2/n^3$.
For the normalized product law there, the marginal probability
of any one record on $P_1$ is at most its price times
$O(A n^3/T^2)$, because the total compatible price for
$(P_2,K)$ is at most $A$. The other marginal is symmetric.
This is exactly the domination required in (2).

Now draw two wedges independently. The incidences involving
a fixed pole $P_j$ have already been checked **within each
wedge**, including the other record there. Test every other
potential conflict between records from different draws. In
each test a point on a fixed pole has atom $O(1/h)$ and
any private support intersects that pole in at most two points.
For off-pole points versus private supports use the same
two marginal bounds as above. Repeated $K$ is a private
support coincidence. Thus the failure probability is $O(1/h)$,
without any assertion of independence of the two records in
one wedge. The usual sampling and deletion gives $\gg h$
mutually compatible wedges. This proves (1).

## 3. Simultaneous order alternative [PROOF]

On each fixed pole join each pair of intersection sites by a
shorter closed arc, breaking a diameter tie arbitrarily. On
a subfamily of size $\gg h^{1/3}$ one has on **each** pole
one of two alternatives:

* The chosen arcs share an interior point and their complements
  share an interior point. There is a common interval containing
  the first sites and none of the second sites, after a constant
  loss. Each opposite disk separates earlier from later first
  sites in one common direction.
* The chosen arcs are pairwise disjoint. Both sites of every
  other pair are on the same strict side of each opposite circle,
  with that side the same for all indices after a constant loss.

Indeed if a point is covered by $s$ shorter arcs, its antipode
is avoided except possibly at endpoints. Delete arcs with the
point or antipode as endpoint, at most two by distinctness.
The two cuts separate the two endpoints of every remaining
arc. Choose which half contains the first sites, then choose
the direction of passage. In the disjoint case every other
pair is on the complementary open arc, so choose the majority
side.

For $N$ arcs of depth $\le D$ there are $O(N D)$ intersecting
pairs, by charging any meeting to an endpoint in the other arc.
Hence some $\gg N/D$ are disjoint by the elementary independent
set bound (sample at probability $c/D$ and remove one per
conflict). If either pole has depth $\ge h^{2/3}$, keep a
common-point family there. Apply the single-pole depth versus
disjointness alternative on the other pole at the square root
of the remaining size. If both depths are smaller, the union
of the two intersection graphs has $O(h^{5/3})$ edges on
$\asymp h$ indices, so extract $\gg h^{1/3}$ simultaneously
disjoint on both. Make all bounded color choices last.
An additional monotone comparison of the two first-site
orders costs at most a square root by Erdős–Szekeres.

## 4. A common coordinate in the disjoint-interval case [PROOF]

One can run §3 in coordinates adapted to the two poles.
Circular inversions below transport the sites, their order and
the separation tests. Disk sides may swap, handled by a
constant coloring. Actual gap positions always refer to the
original lists. In these coordinates the disjoint-interval
alternative on both poles can be arranged with a common center
order without the last square root.

For disjoint pole circles, use a Möbius map making them
concentric. To check existence, put centers at $0,d$ on the
real axis and radii $r,s$. If $d=0$ nothing is needed.
Otherwise solve $uv=r^2$ and $(u-d)(v-d)=s^2$. The discriminant
for $u,v$ is $((d^2-(r+s)^2)(d^2-(r-s)^2))/d^2>0$.
Both circles are level sets of $|(z-u)/(z-v)|$. On concentric
circles the two shorter arcs cut out by any crossing circle
have midpoint angles equal modulo $\pi$, because both chords
are perpendicular to the same center line. If the image of
$K_i$ is a line, use its normal instead. Fix a choice of the
difference $0$ or $\pi$ across indices. Disjoint shorter arcs
on each pole then have the same midpoint order, and so their
first sites have the same cyclic order up to reversal.

For tangent poles invert at the point of contact, obtaining
parallel lines. No $K_i$ contains the contact because both
intersections with each pole are recorded and distinct. The
ordinary intervals cut on the two lines have the same center
coordinate by orthogonal projection. For crossing poles invert
at one crossing to obtain lines meeting at $O$. Again no $K_i$
contains either pole crossing. In unit signed distance on each
line the product of its two intersections with a circle is the
same power at $O$. On negative power take the common cut at
$O$ and the other at infinity on both lines. On positive power
both endpoints are on a single ray on each line. Fix the rays
across indices. In log distance the two ordinary intervals
have the same midpoint, half the logarithm of the power.
For ordinary intervals use the same depth argument with
infinity as the second cut. Thus when both sets of intervals
are disjoint, their center orders agree and determine their
first-site orders up to the orientations of the two lists.
