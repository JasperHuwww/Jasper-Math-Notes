# Ordered families on one pole in the original measure

Use [projected pairs](quadrangle-projected-pairs.md), including
its original weights, and $\lambda=w^2 k$, $R\asymp Xk$,
$w=X^3k^4$, $n=X^9k^{11}$. The results also apply independently
to arbitrary original crossed subfamilies with the cap $R$,
without the paired-occurrence assumption. The input needed from
the designation is $O(1)$ pairs of physical gaps per ordered
pole pair. For each record choose one of the two intersections
as $z$, with the other denoted by $z'$. For projected pairs
we choose the intersection used in the locator. These are
contacts of the original opposite supports, not auxiliary
crossings or newly supplied pencil copies.

## 1. Statement

There is a cleaned projected family of original certified weight
$\gg w^6$. In **any** subfamily of the cleaned records the following
is a sufficient upper-bound test. Let $1\le h\le X k^4$.
If there is no configuration below of size at least $c_* h$
for a sufficiently small fixed $c_*>0$, the subfamily has weight
$$
          \boxed{\quad Q_0\ll n^2\sqrt{h/X}.\quad}             \tag{1}
$$
In particular absence at scale $h=XL^{12}$ gives the target,
where $L=\max(1,\log\log n)$ and $k/L^3\to\infty$.
The configuration is as follows.

* All records share a designated pole $P$. They have pairwise
  disjoint other supports, distinct ordinary marks and distinct
  transverse intersection sites $z_i,z'_i$ of the designated
  pairs. Even the endpoints on $P$ are all distinct. On the
  full union of these points and circles the incidences are
  **exactly** the designated ones. Each site belongs just to
  $P$ and its opposite $K_i$.
* A single arc $V$ of $P$ contains all the $z_i$ and none of
  the $z'_i$. Index by the order of $z_i$ in $V$. At $z_i$
  the direction of passage of $P$ into or out of the disk
  of $K_i$ is the same for every $i$. Thus for every $i$,
  **all** earlier sites are strictly on one side of $K_i$
  and **all** later ones strictly on the other, with common
  choice of side. A common role of $P$ can be required.
* All original rank, weight and incidence tests are preserved
  separately in every record. In the actual crossing case or
  if $P$ is the pole containing its locating site on its
  physical gap, its anchor order follows the site order. In
  the other case there is no such assertion.

Consequently any fixed positive fraction of $w^6$ on this
family forces size $\gg X k^4$. On a further subfamily of
size $\gg (X k^4)^{1/4}$ the partner sites and the anchor gaps
also have monotone orders relative to $z$, allowing either
reversal and independent fixed cuts. Apply Erdős–Szekeres twice.
When the anchors contain their sites, only one application
is needed, giving $\gg (X k^4)^{1/2}$.

## 2. Cleaning the original family [PROOF]

Use the rich-point count in [connector codegrees §2](quadrangle-connector-codegrees.md)
on the full supporting circles. It applies to arbitrary finite
point sets. For sufficiently large $t$ the number of concurrence
points of degree $\ge t$ is
$$
           O(n/t+n^2/t^3+n^{9/5}/t^{11/5}).                  \tag{2}
$$
Delete gaps at marks of full degree $\ge T=n^{2/5}$, at cost
$o(I)$ by summing $t$ times (2) dyadically from $T$. Also delete
supports containing three or more concurrence points of degree
$\ge n^{3/4}$. There are $O(n^{1/4})$ such points and hence
$O(n^{3/4})$ deleted circles by three-point uniqueness. Their
list lengths total $o(I)$ by the incidence bound. Both operations
can precede the projected selection.

Remove records for which either site has degree $\ge n^{3/4}$.
At fixed three other gaps, including one designated pole, that
pole has at most two such points. The missing opposite support
must contain its two assigned endpoints and one of these points.
The endpoints are off the fixed pole by the root tests, so there
are at most two choices. Bound in the unrestricted frozen product
on the same active noncyclic tuples, which costs $O(UIw)$ and
has a multiplicity floor $\gg k$ in the missing position. Thus
the lost weight is $O(UIw/k)$, even after the earlier selection.
There are boundedly many roles for this charge.

As in [detours §9](quadrangle-return-detours.md), the range
$n^{3/8}\le t<n^{3/4}$ costs $O(n^{7/4}\log n)$ pole pairs
by summing $t^2$ times (2), and sites at original marks of
smaller degrees cost $O(n^{7/4})$ pairs. Each pair costs
$O(R^2)$ by the locator hypothesis, so this is $o(w^6)$
since $w^6/R^2\gg n^{16/9}$. Thus both sites can be required
unmarked and of degree at most $T$. Exclude also sites on
a connector of the same record. With the two designated copies
fixed each site excludes at most one copy in each connector
position, again costing $O(UIw/k)$ by the unrestricted product.
This proves the assertion about the cleaned family. Estimate
(1) applies **after** these deletions. Their cost need only
be small relative to $w^6$.

## 3. Cutting with a measure on the actual sites [PROOF]

In a tested subfamily let $\nu_P$ place the weight of each
incident record at its first site $z$ on $P$, for **each** of
the two poles. There is no requirement that $z$ belong to the
physical gap on $P$. The whole price per unordered pole pair
is $A=O(R^2)$. Every site, first or second, has atomic weight
$\ll T R^2=o(\lambda)$ at fixed $P$ by the degree test. In
fact $TR^2/\lambda\ll X^{-2/5}k^{-13/5}$.

Call a record short on $P$ if at least one of the two closed
arcs from $z$ to $z'$ has $\nu_P$-mass at most $M$. The total
weight short on both poles is
$$
                       O(n^{3/2}\sqrt{A M})                  \tag{3}
$$
for $M\ge A$. To see this choose one witnessing arc on each
pole. At any point $v$ all such arcs containing $v$ form a
union of mass at most $2M$: from $v$ take the farthest reach
in each direction. For a fixed witnessing arc, intersecting
arcs on its pole either contain one of its two endpoints or
are contained in it. The former cost $\le4M$ by the preceding
observation since their first sites are in the union, the latter
$\le M$. Thus the whole conflict price is $O(M)$. Apply the
sampling argument of [near lenses §1](quadrangle-near-lenses.md)
with the divided conflict bound $O(M/A)$. This proves (3).
Here and below $\nu_P$ is fixed during the argument. No estimate
on a changing sublist is invoked.

Set $M=h\lambda$. If the total tested weight is larger than a
sufficiently large constant times (3), at least half the weight
is long on some pole. Assign each of these records to such
a pole. Choose a pole $P$ whose assigned mass is at least a
quarter of $\nu_P(P)$, using $\sum_P\nu_P(P)=2Q_0$. Then
$\nu_P(P)>2M-o(M)$ since there is a long record there.
Take the pole of positive mass. Partition the cyclically ordered
first-site atoms on $P$ into consecutive blocks of mass at most
$M$ by maximal prefixes after a cut. Every nonfinal block has
mass at least $M-o(M)$ uniformly. Thus some block contains
$\gg M$ assigned weight. Thicken its closed span slightly to
an arc $V$ meeting no further first-site atoms. Each assigned
record there has $z'$ outside $V$, or the arc along $V$ to $z'$
would witness shortness. Keep a common direction of passage at
$z$, and a common pole role, losing bounded factors. Denote the
remaining records of weight $\gg M$ by $\mathcal B$.

## 4. Private objects and joint incidence [PROOF]

Draw a record from $\mathcal B$ with probability proportional
to its original weight. Bounds below concern any one specified
role and are uniform when $1\le h\le Xk^4$.

* A point on $P$, either endpoint of the anchor or either site,
  has atom $O(1/h)$. For endpoints use the two incident gap
  positions and the load bound $O(\lambda)$. For sites use §3.
* A specified ordinary point off $P$ belongs to the opposite
  support, with at most $T$ choices. Its atom is at most
  $O(TR^2/M)=O(h^{-7/5})$, using
  $X^{2/5}k^{13/5}\ge h^{2/5}$ eventually.
* Any private circle has atom $O(h^{-2})$. For the opposite
  circle use the pair bound $O(R^2)$. For a connector use the
  price of an adjacent pair of supports. They meet at at most
  two possible shared marks and there are boundedly many
  incident gap choices. At a weighted intermediate the price
  per such choice is at most $U$ by summing out the other path.
  At a diagonal endpoint it is at most $wR$, by paying the
  remaining multiplicity $R$ and using $\gamma_p D_p\le w$
  on the other side. Thus the claimed bound follows from
  $\lambda/(wR)\gg X^2 k^4\gg h$.

In two independent draws, a point on $P$ from one lies on
a private circle of the other with probability $O(1/h)$ by
two intersections. For an off-pole point and a private circle
use the weighted incidence estimate obtained by independently
sampling each point or circle with probability its marginal
mass times $m_0=c h^{7/5}$ or $c_0=c h^2$, respectively.
Take $c$ small enough that the probabilities are at most one.
The expected incidence count divided by $m_0c_0$ bounds the
probability by
$$
 O\left(m_0^{-5/11}c_0^{-2/11}
       +(m_0c_0)^{-1/3}+1/m_0+1/c_0\right)=O(1/h).
$$
Indeed the samples are independent and all nontrivial exponents
in the incidence bound are below one, so expectation uses
concavity. For the input see [induced extensions §1](quadrangle-induced-trees.md).
Point and private-support coincidences are also $O(1/h)$ by
the atom bounds. There are boundedly many roles.

Take $\lfloor c' h\rfloor$ independent samples. For $c'$ small,
the expected number of conflicting pairs is less than half the
sample size when it is positive. Delete one record from each
conflict, using a single record for the bounded small-$h$ case.
This gives the claimed joint family with both sites of every
record, no reselection and no incidence between objects from
different records except the prescribed common pole incidences.
The common direction on $V$ gives the strict side tests since
each $K_i$ meets $V$ just once.

Finally $n^{3/2}\sqrt{A M}\ll n^2\sqrt{h/X}$, proving (1).
The test places no restriction on the other unrecorded contacts
between the supporting circles. In particular a large ordered
family of this type need not be contradictory by itself.
