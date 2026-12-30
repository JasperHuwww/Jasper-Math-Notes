# Disjoint opposite circles and crossing connectors

Local manuscript for [the ordered sum](quadrangle-orders.md). Keep
the original eligibility and the original $U\gamma_p\gamma_q/W_{ab}$
for $(a,p,b,q)$ supported in order by $C,D,C',E$.
Set $d_{ab}=|a-b|$. We use $w=I/n$ and
$I=\tau n^{4/3}L$ with $\tau\to\infty$.

## 1. Cutting by turn and by separators [PROOF]

Take $A\to\infty$ with $A=o(w)$ and let $\delta=A/w$.
Delete the gaps having central angle greater than $\delta$.
The cyclic order gives at most $2\pi n/\delta=o(I)$ deletions.
The gap load bound keeps $\Omega(w^6)$ total weight. This does
not guarantee survival of any particular subclass of quadrangles.
For a bound without deletions the cost for all large-turn
quadrangles is at most $16\pi n wU/\delta$.

Here is a separate estimate. Let $\sigma$ be any probability law on
lines and ordinary circles. Say a test curve separates the quadrangle
if it puts two vertices in different open components of its complement.
The mass of quadrangles separated with probability at least $\xi>0$
is at most

$$
 32 n w U/\xi . \tag{1}
$$

For a fixed test curve, a path along the quadrangle from one open
component to the other must meet the test curve. There is a gap
doing so whose own circle is different from the test curve. Indeed
take the first contact starting at a vertex off the test curve.
Each other circle has at most two contacts, each in at most two
closed gaps. Thus at most $4n$ gap copies suffice to charge all such
quadrangles for the fixed test. Integrate and use the load bound.
In particular (1) is $O(n^2L^6)$ at
$\xi=w^5/(n^2L^6)$, which tends to zero by the known incidence upper
bound. It applies when a test curve separates the two entire opposite
circles, without any condition on the other two. One can instead
remove all gaps touched by a prescribed list of $o(w)$ test curves
other than their own supports at cost $o(I)$.

## 2. A two-circle test at the ends of the diagonal [PROOF]

Directions here are in $\mathbb R/\pi\mathbb Z$, with distance
$\operatorname{dist}_\pi$ in radians. A chord of a retained gap on
a circle of radius $r$ has length at most $\delta r$. Its direction
differs from either endpoint tangent by at most $\delta/2$.

Suppose $C,C'$ are disjoint, allowing either nesting or external
separation. Write $c,c'$ for their centers and $r,r'$ for their radii.
At the endpoints $a,b$ let $u=(a-c)/r$ and $v=(b-c')/r'$. Then

$$
 \min(|u-v|^2,|u+v|^2)\le 2d_{ab}(1/r+1/r'). \tag{2}
$$

For external separation,
$|ru-r'v|\ge r+r'-d_{ab}$. Use
$rr'|u+v|^2=(r+r')^2-|ru-r'v|^2$ and factor the difference of
squares. For nesting $|ru-r'v|\le|r-r'|+d_{ab}$.
Here $rr'|u-v|^2=|ru-r'v|^2-(r-r')^2$, and the sum of the two
lengths in the factorization is at most $2(r+r')$.
The same bounds include tangency.

For $0<h<1/2$ set $\theta_0=2h$ and
$\theta_1=\delta+\pi\sqrt{\delta/h}$. Write
$A_z=\arg(z-a)$ and $B_z=\arg(z-b)$ modulo $\pi$ for an
intermediate $z$. If $C,C'$ are disjoint at least one of the
following holds.

1. $|a-p|<h d_{ab}$ and
   $\operatorname{dist}_\pi(B_p,\arg(b-a))\le\theta_0$.
2. $|b-q|<h d_{ab}$ and
   $\operatorname{dist}_\pi(A_q,\arg(b-a))\le\theta_0$.
3. $\operatorname{dist}_\pi(A_p,B_q)\le\theta_1$.

The small disk of radius $h d_{ab}$ around one endpoint subtends
half-angle $\arcsin h\le2h$ at the other. In the remaining case
$r,r'\ge h d_{ab}/\delta$, so (2) bounds the distance of the two
normal vectors up to sign by $2\sqrt{\delta/h}$. Multiply this
distance by at most $\pi/2$ to obtain the angular bound and include
the two chord errors. This test does not require the other sides,
or even the two fixed gaps, to have comparable lengths.

## 3. Weighted upper bounds [PROOF]

For each ordered diagonal $(a,b)$ with $W_{ab}\ge U$ let

$$
 z_{ab}(p)=\gamma_p\mu_{ap}\mu_{pb},\qquad
 \nu_{ab}(p)=z_{ab}(p)/W_{ab}.
$$

We take the original law before deletions. The mass of any condition
on the two intermediates is at most $UW_{ab}$ times its probability
for two independent draws from $\nu_{ab}$. This follows by summing
over gap copies, always dropping eligibility and exclusions for an
upper bound. Write $F_{ab}^a(\theta)$ for the largest
$\nu_{ab}$ mass in any direction interval of radius $\theta$ as
viewed from $a$, and similarly $F_{ab}^b$. Write $P_{ab}^a(h)$
for the mass of $|a-p|<h d_{ab}$, and similarly at $b$.

The entire contribution with disjoint $C,C'$ after §1 is bounded by

$$
 U\sum_{a,b:W_{ab}\ge U} W_{ab}
 \left(P_{ab}^a(h)+P_{ab}^b(h)+
 \min(F_{ab}^a(\theta_1),F_{ab}^b(\theta_1))\right). \tag{3}
$$

For the third alternative condition on either draw and then use the
other independent draw. The same bound holds for disjoint $D,E$,
with $p,q$ exchanged. Take $h=\delta^{1/3}$ and
$\theta=5\delta^{1/3}$ for large $n$. Define

$$
 \mathcal B(\theta)=\sum_{a,b:W_{ab}\ge U} W_{ab}
 \big(F_{ab}^a(\theta)+F_{ab}^b(\theta)\big).
$$

Using $P_{ab}^a(h)\le F_{ab}^b(2h)$ and its transpose, the
contribution with **either** pair of opposite circles disjoint or
tangent is at most $4U\mathcal B(\theta)$. This gives the target
$O(n^2L^6)$ on any subcollection of diagonals where the weighted
sum defining $\mathcal B$ is $O(Iw/\tau^6)$.

There is a version involving only the original one-step stars.
Let

$$
 M_x(\theta)=\sup_\lambda\sum_{y:\operatorname{dist}_\pi(\arg(y-x),\lambda)
 \le\theta}\mu_{xy}\gamma_y,\qquad
 s_x=|\{b\ne x:W_{xb}\ge U\}|.
$$

Here and in the direction sums only positive multiplicities enter.
Then

$$
 \mathcal B(\theta)\le 2R\sum_x s_x M_x(\theta),\qquad
 \sum_x s_x\ll n^2/w^2. \tag{4}
$$

Indeed one factor in $z_{ab}(p)$ is bounded by $R$ and the other
is summed in the sector. The second inequality is the residual
distance bound. The resulting disjoint-pair estimate is
$O(n w^2 R\max_x M_x(\theta))$. The maximum can be replaced
by the $s_x$-weighted mean using the same upper bound on $\sum s_x$.
In particular $O(n L^6/(w^2 R))$ for that mean suffices for the
target. The current argument does not prove that degree-sector bound.

**Inverse statement.** For any $\rho>0$, diagonal terms for which
both $F$'s are below $\rho$ contribute $O(\rho w^6)$.
More locally, the near-parallel term of (3) can cost more than
$2\rho UW_{ab}$ only if there are matching heavy intervals for the
two projected laws. Indeed discard pairs where the interval of
radius $\theta_1$ about $A_p$ carries at most $\rho$ of the $B$
law, and symmetrically about $B_q$ for the $A$ law. Each loss
is at most $\rho$ by conditioning. With $\rho=\tau^{-6}$ this
discards $O(n^2L^6)$ over all diagonals. The two small-disk
alternatives obey the same one-sided test by their own masses.
These are restrictions on the geometry of a possible exceptional
family. The existence of such heavy intervals is not a contradiction.

## 4. Crossing connector arcs and the order seen from both ends [PROOF]

Consider $D$ from $b$ to $p$ and $E$ from $a$ to $q$. We test their
actual **gaps**, not arbitrary intersections of the full circles.
Use coordinates $a=(0,0)$ and $b=(1,0)$ after a similarity.
For $z$ off the line $ab$, write $\alpha_z,\beta_z\in(0,\pi)$
for the interior angles at $a,b$ of the triangle $abz$, and
$\phi_z=\pi-\alpha_z-\beta_z$. Keep track of which open half-plane
contains $z$. Say $z$ is regular if all three angles exceed $2\delta$.

For regular $p,q$, if the two gaps meet then they are in the same
half-plane, and

$$
 \alpha_q\le\alpha_p+\delta,\qquad
 \beta_p\le\beta_q+\delta. \tag{5}
$$

Conversely if they are in the same half-plane and

$$
 \alpha_q+\delta<\alpha_p,\qquad \beta_p+\delta<\beta_q, \tag{6}
$$

then **every** pair of retained gap copies from these two bundles
meets, even if the corresponding full circles have not been tested
for the correct slack pattern. Here and below a retained copy in
this section must have turn $\le\delta$.

To see this, reflect to the upper half-plane for the first gap.
For every interior $x$ on the $b,p$ gap the direction at $b$ differs
from $bp$ by at most $\delta/2$, so $x$ stays above the axis and
$|\beta_x-\beta_p|\le\delta/2$. Viewed at $p$ its direction differs
from $pb$ by at most $\delta/2$. Regularity at $p$ keeps $x$ on
the side of $ap$ containing $b$, so $\alpha_x<\alpha_p$.
Interchanging the roles shows that on the $a,q$ gap one has
$|\alpha_x-\alpha_q|\le\delta/2$ and $\beta_x<\beta_q$. These
facts give (5) for an interior intersection. For a contact at $p$
or $q$ the weak inequalities still hold. Neither arc can contain the
other's base endpoint.

For (6) use the chart $x\mapsto(\alpha_x,\beta_x)$, a homeomorphism
from the upper half-plane to the open triangle of positive angles
with sum less than $\pi$. Its inverse intersects the specified rays
from $a,b$. The $b,p$ gap traverses the rectangle

$$
 [\alpha_q-\delta,\alpha_q+\delta]\times
 [\beta_p-\delta,\beta_p+\delta]
$$

from left to right, remaining in the interior of its horizontal
strip. The $a,q$ gap traverses it from bottom to top in the interior
of its vertical strip. Take the first complete subcrossing of each
kind, using the last entrance before the first exit. They intersect
by separation in the rectangle. The rectangle lies inside the chart
since $\alpha_q+\delta<\alpha_p$ and $\phi_p>2\delta$. The limiting
first coordinate on approach to $b$ is zero and the limiting second
coordinate on approach to $a$ is zero.

### Measuring the discarded cases

Write $\mathcal B$ as in §3. Choices with $\alpha_p$ or $\beta_p$
at most $2\delta$ have mass at most $U\mathcal B(2\delta)$.
The same holds for $q$. Collinear triples cost the same bound since
the directions are taken modulo $\pi$. For regular $p,q$ in the same
half-plane, the bands $|\alpha_p-\alpha_q|\le\delta$ or
$|\beta_p-\beta_q|\le\delta$ have combined mass at most
$U\mathcal B(\delta)$, by conditioning. Finally for the apex angle
put

$$
 J_p=\sup_\lambda\sum_{x:\operatorname{dist}_\pi(\arg(x-p),\lambda)
 \le 2\delta}\mu_{px}.
$$

First paths with $\phi_p\le 2\delta$ contribute at most
$U\sum_p\gamma_p D_p J_p$. Indeed fixing the first gap at $p$
leaves at most $J_p$ choices for the second, and summation over
the opposite path restores the factor $W_{ab}$. The same holds
at $q$. This gives an upper bound

$$
 3U\mathcal B(2\delta)+2U\sum_p\gamma_p D_p J_p \tag{7}
$$

for all exceptional cases of the comparison. A small direction
interval can contain many entries of a cyclic list. The order
estimates in [§3 of the order note](quadrangle-orders.md) alone do
not make (7) small.

### Counting forced intersections

Write $\bar\mu$ for the remaining multiplicities after gap deletions,
with $W$ and $\gamma$ still defined from the original graph. Let
$\mathcal T$ consist of all ordered distinct quadruples $(a,p,b,q)$
with $W_{ab}\ge U$, $p,q$ regular on the same side, satisfying (6).
Then

$$
 \sum_{\mathcal T}\bar\mu_{pb}\bar\mu_{qa}\le 8n^2 . \tag{8}
$$

In fact each term counts ordered pairs of actual crossing gaps.
The rectangular crossings above are interior. The two gaps cannot
be distinct retained gaps on the same circle, since such interiors
are disjoint. Two distinct supporting circles have at most two
intersection points, each interior to at most one gap on each.
For each ordered circle pair and contact there are at most four
orientations for the two gaps. Thus the count does not depend on
the number of possible choices of the other two circles.

Define the remaining factor on $\mathcal T$ by

$$
 B_{apbq}=\frac{U}{W_{ab}}\gamma_p\gamma_q
            \bar\mu_{ap}\bar\mu_{bq}.
$$

The crossing contribution with $B_{apbq}\le L^6$ outside (7) is
at most $8n^2L^6$. One can also use the sharper subset estimate

$$
 \sum_{\mathcal T'}\mathrm{weight}
 \le \min\left\{
  8n^2\sup_{\mathcal T'} B_{apbq},\
  U\sum_{a,b:W_{ab}\ge U}W_{ab}
      (\nu_{ab}\otimes\nu_{ab})(\mathcal T'_{ab})
 \right\}, \tag{9}
$$

where $\mathcal T'_{ab}$ is the fiber in $(p,q)$ of any nonempty
$\mathcal T'\subseteq\mathcal T$. In particular, if its conditional
inversion probability is at most $\tau^{-6}$ on every diagonal,
it also meets the desired upper bound. The estimates include the
test for the actual cyclic zero pattern and full rank by domination.
Interchange $p,q$ for the other pair of opposite arcs in (5)–(9),
dropping the original eligibility condition when upper bounding.

## 5. Scope

The intersection count (8) alone loses up to $R^2$ in passing
to the weighted quadrangles. It does not settle inversions with
large $B_{apbq}$, or the possibility of large sector masses in
(3) and (7). When both pairs of opposite full circles intersect
but both pairs of selected opposite gaps are disjoint, neither
the disjoint-circle nor crossing-gap count applies. This last class
is a separate issue even if both estimates are improved.
