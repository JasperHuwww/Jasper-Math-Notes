# Mixed orders of a connector site and the actual crossing on a fixed circle

Use the original measure $Q_0$ of [two orders](quadrangle-two-orders.md)
on actual crossed roots. In this note the estimate also
holds for the **number** of physical choices, with no
normalization. In particular it applies directly to the
four-factor count $Y$. It is a restricted upper bound.

## 1. Statement

The crossing roles are $C$ on $ap$, $F$ on $bq$ with
interior transverse crossing $z$. The connectors are $D$
on $pb$ and $E$ on $aq$. All four marks are distinct, the
supports have exactly the prescribed incidences with those
marks, and every gap is an actual consecutive original gap.
At an anchor $e=ap$ on $C$, require two tests.

* Order all possible second sites $x$ of $D$ on $C$
  cyclically with any cut. Use $p$ itself for tangency.
  On the other axis order the actual crossing locations
  $z$ along the open $ap$ gap. Record the occupied pairs
  $(x,z)$ as a simple ordered relation.
* Do the same for the second site $y$ of $E$ on $C$,
  using $a$ for tangency, against the same $z$ coordinate.

Equal locations stay together. For the first relation one
may also form separate matrices at fixed $b$, and for the
second at fixed $q$. The opposite anchor is defined by
reversing the crossing roles. In each test one may choose
either anchor, even using a different one for the other test.

Let $M=3r\,2^{8r}$ and $L=\max(1,\log\log n)$.
After $o(I)$ preliminary gap deletions, if the two tested
projections avoid an all-ones $r$ by $r$ interval minor,
then the number of such events is
$$
                         O(n^2 M^2) .                        \tag{1}
$$
In particular this is $O(n^2 L^6)$ for $M\le L^3$,
e.g. $r=\lfloor(\log_2 L)/4\rfloor$ at large $n$. The
estimates work throughout the excess range. The assertion
means that one tests each connector once, at one of the
two adjacent crossing gaps. One can split events into four
families according to the choices of the two testing roles.
The projections of a given test use the corresponding family,
with witnesses on the other gaps existentially quantified.

There is also a one-relation estimate. With the same deletions,
if a test holds for $D$ only, the count is
$$
           O(n^2 M R),\qquad R=\lceil L n^{1/3} w^{-2/3}\rceil.
                                                               \tag{2}
$$
This beats $w^6$ for $k^2/(M R)\to\infty$.

## 2. Short lists of possible locations at a fixed adjacent pair [PROOF]

Take the gap deletions of [connector codegrees §2](quadrangle-connector-codegrees.md)
with $A=L$. In particular use the cap $R$ in (2) and
$S_2=\sum D_v^2\ll I H\ll n^{19/11}$ on retained marks.
Also erase gaps containing a point with $d_z\ge n^{2/5}$
in their interiors as in [location fans §2](quadrangle-location-fans.md).
No separator or minimum multiplicity assumption is needed
in the following estimate.

For every fixed pair of actual adjacent copies $ap,pb$,
allow an arbitrary list of at most $P$ crossing locations
for the opposite gap $bq$ with $ap$. Then the unweighted
count of events using the lists is
$$
        O\left(n^{2-1/100} + P L n^{2-1/15}\right).          \tag{3}
$$
For the first term one may decrease the exponent saving if
needed. The estimates below give the indicated $1/100$.

Use the two richness cutoffs in location fans with
$T=n^{6/25}$ and $t=n^{1/10}$ in place of its choices.
The unweighted cost of high $d_z$ below $n^{2/5}$ is
$O(n^2R^2/T)$, since $T<n^{1/4}$. It is
$O(L^2 n^{2+2/9-6/25})$. For high joint degree $d_b(z)$,
the **unweighted** version of its (3) costs at most
$$
 O(R^2 T(I+S_2/t^2)).
$$
The larger exponent here, before $L^2$, is
$2/9+6/25+19/11-1/5<2-1/100$
using $I\ll n^{15/11}$. This proves the first term
of (3), independently of the choice of lists.

At a remaining specified $z$, with the two adjacent copies
fixed, there are at most $t$ choices of the opposite gap
through $b$, up to orientation. Each fixes $q$, leaving
at most $R$ choices of $E$. There are $O(S_2)$ adjacent
pairs. By $R S_2\ll L n^2/\sqrt w$ this costs
$O(P L n^2 t/\sqrt w)=O(P L n^{2-1/15})$ as claimed.
The estimate also works at the other three ordered adjacent
pairs. The leading high-degree exclusions can be shared
across all lists.

## 3. Orienting a mixed projection [PROOF]

By [Fox, Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
any submatrix on $u$ rows and $v$ columns of a projection
in §1 has at most $M(u+v)$ entries equal to one. Indeed
deleting rows or columns cannot create the forbidden interval
minor, and a rectangle may be padded to a square. Thus its
simple graph can be oriented with outdegree at most $2M$
by repeatedly removing a vertex of degree at most $2M$ and
pointing all remaining edges there outwards.

Apply this to the first relation. Entries directed from
$x$ to $z$ give a list of at most $2M$ locations for
each fixed adjacent pair $ap,pb$, so all such events are
paid by (3). For an entry directed from $z$ to $x$,
fix the crossing copies $ap,bq$ and the crossing location.
There are at most $2M$ second sites $x$. Each gives at most
one $D$ through $p,b$ because $b$ is off $C$. At tangency
invert at $p$ and draw the parallel line through the image
of $b$. The same argument works on fixing $b$ as part of
the test, since both the adjacent pair and the crossing
pair specify $b$.

With just this one relation use $R$ choices for $E$.
With both relations the events directed from a connector
site to a location in either test are already paid. For
all remaining events use at most $2M$ choices **for each**
connector at the two fixed physical crossing copies and
location. The opposite anchor, if chosen for a test, is
also fixed by this conditioning. There are $O(n^2)$
ordered crossing pairs with location, by the two intersections
per pair of supports and the disjoint interiors on each
support. This proves (1)–(2).

## 4. More general capacity condition

No order assumption is needed for an oriented projection.
The same proof gives
$$
 O\left(n^{2-1/100}+ P L n^{2-1/15}
                      +n^2 J_D J_E\right)                    \tag{4}
$$
provided for each of the two connectors either an exceptional
list of $\le P$ locations depending on the adjacent physical
pair applies, or the choice belongs to a list of at most
$J_D$ or $J_E$ respective connector copies depending on the
two crossing copies and the actual location. This includes
$P=\lfloor n^{1/20}\rfloor$ and $J_D J_E\le L^6$ at the
target scale. The choices counted by the latter lists need
not be intervals. Their product is essential.

In particular the two mixed projections need not satisfy
a common sparsity rule. It suffices to orient each with a
large budget from sites to locations and a small one in the
other direction. The estimate concerns these projections of
the physical family. It does not show that either is sparse
for arbitrary circles. Within a single pencil both orders
can support many distinct choices.
