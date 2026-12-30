# Three actual orders at a common return circle

The [return inequality](quadrangle-return-bound.md) did not
test the second sites on the initial support. Here we retain
both of them and the actual transverse site on the terminal
circle. There is still no crossing condition on the original
root. The result is a restricted upper bound and a necessary
condition on the remaining cases.

## 1. Statement

Use $I=nw$, $k=w^3/n$, $L=\max(1,\log\log n)$, $k/L^3\to\infty$.
Fix a small $\delta>0$. After at most $\delta I$ additional
physical gap deletions use any family $\mathcal Q$ of original
certified quadrangles. Keep all original weights and eligibility
data frozen. At each root pick an oriented side $h=ap$ on $C$,
naming the weighted intermediate $p$. Write the cycle
$a,C,p,D,b,G,q,E,a$. All arguments allow splitting into the
boundedly many assignments.

As in [return bound §1](quadrangle-return-bound.md), for
each root prescribe any quarter-list of $G$. Continue at
a fresh gap in this interval on $G$, crossing a new gap
on $F$ by a full-rank event with precisely the induced
incidences there. Record
$$
       x=(C\cap D)\setminus\{p\},\qquad
       y=(C\cap E)\setminus\{a\},\qquad z\in G\cap F .
$$
Here $x,y$ denote the individual second points, with the
original endpoint used for a tangency. The last point is
the chosen crossing of actual open gaps. Use cyclic orders
on $C,C,F$ respectively, cut and oriented arbitrarily
before each test. Equal sites stay together.

The following two simple matrices can be tested at each
fixed **physical** $h$ and terminal **support** $F$.

* On $(x,z)$ record occupancy by any such history.
  One may use separate matrices at each fixed $b$.
* On $(y,z)$ do the same, optionally separately at
  each fixed $q$.

An $r$-grid means $r$ ordered disjoint intervals on each
axis with occupancy in every product. Set $M=3r\,2^{8r}$.
If both tests have no $r$-grid, then
$$
                     Q_0(\mathcal Q)\ll_\delta n^2 M^2.       \tag{1}
$$
This works even if the histories are first split into
arbitrary subfamilies at fixed $h,F$ as long as each
history is covered by both tests, one for each connector,
with the capacity condition below. A version for one
test only gives $O_\delta(n^2(kM+\sqrt M))$.

In particular the original target $O(n^2L^6)$ holds for
$M=O(L^3)$ with fixed $\delta$, or $M\le L^{5/2}$ with
$o(I)$ additional deletions by taking $\delta\to0$
sufficiently slowly as in return bound §4. More importantly,
if $\mathcal Q$ has a fixed positive fraction of $w^6$,
there is a **single** $h,F$ carrying both types of grids
with $r\gg\log k$, including in the versions at fixed $b$
and at fixed $q$. The particular $b,q$ exhibiting the grids
need not form a common root. Section 6 gives a stronger
simultaneous pruning assertion.

## 2. Common auxiliary laws for two variable connectors [PROOF]

Use the preparation of [return bound §2](quadrangle-return-bound.md)
with the whole-list loss parameter sufficiently small, say
$\eta=1/1000$, and $R\asymp_\delta R_0=n^{1/9}k^{-2/9}$
an upper bound for both root and continuation multiplicities.
In particular $R^3\asymp_\delta w/k$. The available
continuation load per eligible anchor in that preparation
is $\gg_\delta\lambda$ where $\lambda=w^2 k$. An interval
of length at least $N_G/32$ supplies $\gg_\delta w$ anchors.
Impose also a separate partition on the remaining original
root graph with terminal weights $1/g_v$, where $g_v=\gamma_v$
at positive frozen degree and $1$ otherwise. Here
$\gamma_v=\min(1,w/D_v)$ at positive pruned degree $D_v$.
Since $\sum 1/g_v\le 3n$, [the separator](quadrangle-planar-partition.md)
at budget $C_\delta n/w^2$ costs at most the allotted small
fraction of $I$ in gaps. A root now lies in a single part.
No matching deletion is imposed on the roots by this step.
Only the root is restricted by this extra partition.

A history at a fixed root will receive auxiliary weight
$u$ bounded by the four-factor weight of its continuation
using the preparation of recursive windows. Each root gets
total auxiliary weight at least $c_\delta w\lambda$.
The construction will have this additional property.
Fix $h$, the physical $bq$ on $G$ and all four original
marks. There is a common majorant on continuation choices
independent of the two remaining root copies $D,E$,
of total mass $O_\delta(w\lambda)$. This allows a
count on the original full product even if interval
assignments vary with the two connectors.

To construct it, split the $N_G$ positions into 16
nearly equal consecutive intervals. Every assigned
quarter-list contains at least one such full interval
for large $N_G$. Classify each admissible pair $D,E$
by choosing one contained interval. In one nonempty
class choose a representative pair. On its common
interval take the indicated continuations for this
representative, truncated to a fixed mass
$c_\delta w\lambda$, at most $c'_\delta\lambda$
per new anchor. Use a constant number times $w$
anchors up to rounding. These are geometric weights,
with at most one copy of each ordered choice.
For any one such continuation, validity for another pair
can fail only on $O(1)$ values of $D$ or $O(1)$ values
of $E$. Each new marked point or the crossing site excludes
at most one circle through the two prescribed old endpoints.
The new points avoid all four old marks. Coincidence with
a new support also excludes only a bounded number of choices.
All other requirements of a geometric continuation are
unchanged. Internal preparation tests need not be repeated.

Averaging, all but $O(1)$ individual $D$ values lose at most
a quarter of this mass to $D$-specific failures, and similarly
for $E$. Thus outside these rows and columns each pair
retains at least half the mass. For each exceptional row
repeat with a representative in that row. There are now only
$O(1)$ exceptional entries since $D$ is fixed. Give those
their own representative measures. Do the same for exceptional
columns. The total of all measures over all classes is a
common majorant of the claimed size. For each pair use only
the valid part of **one** measure. This proves the assertion,
including the per-anchor cap. Extra discards of at most
$c''_\delta w$ anchors on $G$ per root are harmless for
sufficiently small $c''_\delta$.

## 3. Weighted filtering on the middle circle [PROOF]

The independent collaborator suggested discarding unwanted
locations by a weighted intersection count on each middle
circle. Use this separately at **every adjacent pair**,
and in the root weights
$$
              Y=g_a g_p g_b g_q
$$
per choice. These $g$ need not be the auxiliary weights on
the continuation. For fixed $h$ and a fixed physical $pb$
on $D$, put $A(G)$ equal to the sum of the root $Y$ weights
using those copies and that opposite support. Then
$$
    \max_G A(G)\le 2R g_a g_p g_b,\qquad
    \sum_G A(G)\le w R g_a g_p .                         \tag{2}
$$
Indeed, on $G$ at $b$ there are at most two $bq$,
then at most $R$ choices at $aq$. For the sum over $G$
use $g_bD_b\le w$. Identical estimates with $q$ in place
of $b$ apply at a fixed physical $aq$ by reflecting
the count. In particular both enjoy the common upper
bounds $2R g_a g_p$ and $wR g_a g_p$.

On each possible $G$ discard as new anchors positions
whose closed gaps contain a point $z$ with
$$
         \sum_{G'\ne G:\ z\in G'} A(G')>B_\delta R g_a g_p.
$$
Sum the left hand side over all intersection points on
$G$. It is at most $2\sum_{G'}A(G')$ by pair intersections.
There are therefore at most $2w/B_\delta$ such points,
each hitting at most two positions. Perform this for both
fixed adjacent pairs of every root. Section 2 allows both
discards simultaneously by taking $B_\delta$ large.
The majorant there is unaffected. At a retained history
through $z$, including its own $G$, the sum of $A$ over
all possible middle supports through $z$ is
$O_\delta(R g_a g_p)$.

Consequently at fixed $h,F$ and a fixed physical adjacent
copy, a prescribed $z$ costs
$$
                         O_\delta(R^3 g_a g_p)              \tag{3}
$$
in the product of $Y$ with the retained auxiliary weight.
For each candidate middle support $G'$ the two crossing
gaps at this $z$ on $G',F$ are determined up to orientation,
leaving at most $R^2$ new connector choices. This step
does not require a separate high-degree cutoff at $z$.

## 4. Orientation and the two different costs [PROOF]

Here is the capacity form of the result. For each connector
separately, a history can be covered in either of two ways.

* Its $z$ belongs to a list of at most $P_1$ points
  depending on $h,F$ and that **physical adjacent copy**.
* Its connector belongs to a list of at most $J$ copies
  depending on $h$, the original marks, the original
  physical $bq$ on $G$ and the entire continuation,
  independently of **both** original connectors.

For a cover of both connectors the bound is
$$
         \boxed{Q_0(\mathcal Q)\ll_\delta
                    n^2(\sqrt{P_1}+J^2).}                  \tag{4}
$$
For a cover of one prescribed connector use $kJ$ in
place of $J^2$. Both estimates are on root weight. We can
also estimate just the covered histories if we divide
their product weight by $w\lambda$.

For the first rule on either side, sum (3) over the lists,
over the at most $n$ choices of $F$, and then over adjacent
copies. Since
$\sum_{h=ap}g_ag_p(D_a+D_p)\le 4Iw$ up to orientation,
the total $Y u$ cost is $O_\delta(n P_1 R^3 Iw)$.
After division by $w\lambda$ this is
$O_\delta(P_1 w^6/k^4)$. Indeed
$n R^3 I/(w^2 k)=n^2/k^2$ up to constants.
For each root let $\theta$ be its covered auxiliary
mass divided by $w\lambda$. It is bounded by an absolute
constant depending on $\delta$. Then
$$
    \left(\sum_{\rm roots} Q_{\rm root}\theta\right)^2
            \ll_\delta w^6\sum_{\rm roots}Y\theta .        \tag{5}
$$
This is [cyclic fans (4)](quadrangle-cyclic-fans.md)
with bounded fractional coefficients. In detail the
Cauchy second factor is bounded by
$O_\delta(U^2\sum_{a,b\ {\rm used}}1/(g_a g_b))$ by
summing the original full product at fixed $a,b$.
The reciprocal sum is $O_\delta(n^2/w^2)$ by the
extra partition. This proves (5) and gives
$O_\delta(n^2\sqrt{P_1})$ in the original measure.

For histories using only the second rule, work in the
original weight from the outset. At fixed base and
continuation the two specified lists allow at most
$J^2$ pairs. Both original lists have size at least
$K\gg k$ before any additional deletion. The weight
$U\gamma_p\gamma_q/W_{ab}$ is constant on their full
product. Use the common majorant of §2 before summing
over continuations. After division by $w\lambda$ this
costs at most a constant times $(J/k)^2$ of the total
unrestricted product on active diagonals, bounded by
$2UIw=O(w^6)$. All restrictions besides the active
diagonal can be dropped in this last sum. For one
connector the corresponding ratio is $O(J/k)$. This
proves (4) and its single-connector form.

## 5. From intervals to capacity [PROOF]

Use [Fox, Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
as in [mixed orders §3](quadrangle-mixed-orders.md).
A grid-free simple matrix has at most $M(u+v)$ ones on
every submatrix with $u$ rows and $v$ columns. Repeatedly
delete a vertex of degree at most $2M$ and point its edges
outwards, obtaining an orientation of outdegree at most
$2M$. An edge going from the connector site to $z$ supplies
the first rule. For one going from $z$ to the connector
site, the specified continuation fixes $z$. Given $b$,
a site $x$ fixes at most one $D$ through $p,b$ since $b$
is off $C$. At tangency use the unique parallel after
inversion at $p$. The same holds for $y$ and $E$ at $q$.
This gives the second rule. The optional fixed-$b$ or
fixed-$q$ subdivision works in both directions. Thus
$P_1=J=2M$ suffices for (1).

## 6. Simultaneous pruning [PROOF]

For positive original mass use the retained weighted
histories from §§2–3. When any one of the specified
single-connector matrices on the current family lacks
its grid, erase **all** its current histories. Use both
choices of connector, and the versions at fixed $b,q$.
Each matrix is charged only once. The two orientations
over all charged matrices of one type give a single
cover of the histories erased by this type, since each
key in §4 determines which matrix to use. The single-test
estimate bounds the erased product weight divided by
$w\lambda$ by $O_\delta(n^2(kM+\sqrt M))$. At
$M\le c_\delta k$ with small enough constant depending
also on the initial mass fraction, a positive fraction
survives. Each surviving history thus has, at its own
$h,F$, both a grid at its own $b$ in $(x,z)$ and a grid
at its own $q$ in $(y,z)$. Taking $r=\lfloor(\log_2 k)/16\rfloor$
suffices for large $k$.

The two grids may use different intervals in $z$.
They alone do not prove a three-dimensional grid, or an
upper bound on the complementary class.
