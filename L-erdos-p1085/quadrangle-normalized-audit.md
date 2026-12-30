# Normalized crossings. Notes from the independent collaborator

These are local reports from the parallel research thread,
recorded here to distinguish them from the proofs used by
the order-grid estimates. Nothing in those estimates uses
the routing argument. No proposed solution of the geometric
normalized problem has yet been confirmed.

## 1. Abstract obstruction

The earlier [question](HANDOFF-weighted-fans-2026-12-27.md)
asked for $\gg sD^2$ marked weight counting a simple
rectangle $(a,b;p,q)$ with reciprocal common-neighbor
factors $1/h_{ab}+1/h_{pq}$, on a $D$-regular graph with
$s$ vertices per shore. Even odd parity of the marked
count in every $K_{3,3}$ plus $\Omega_\eta(D^4)$ marked
rectangles in each restriction to $\eta$ of the edges
is insufficient. Here $\eta$ is fixed and positive.

The collaborator's construction uses $q$ disjoint copies
of a blown-up norm graph. Let $q$ be an odd prime. Use
$\mathbb F_{q^2}\times\mathbb F_q^\times$ on both shores,
with $(x,a)\sim(y,b)$ if $N(x+y)=ab$, for $N$ the field
norm. The base has $v=q^2(q-1)$ vertices on a shore and
degree $d=q^2-1$. Three rows with a common neighbor have
different $x_i$. Put $z=1/(y+x_1)$ and $u_i=x_i-x_1$.
Then for $i=2,3$,
$$
            N(z+1/u_i)=(a_i/a_1)/N(u_i).
$$
Subtracting gives a nontrivial affine line by the trace
pairing. On it the first norm has nonzero quadratic term,
so at most two $z$ occur. Each determines $y,b$. This
excludes $K_{3,3}$ in the base.

Blow up each vertex to $r=q^6$ twins and mark just the
rectangles with a repeated base row or a repeated base
column. In each $K_{3,3}$ let $u,v'$ count the pairs with
different bases in its row and column triples. Each is
$0,2$ or $3$, and one is even. Thus $9-uv'$ is odd.
In a component with $s_0=vr,\ D=dr$, the contribution
with weight $1/h_{ab}$ from repeated base rows is
$O(s_0 rD)$. At every remaining row pair there are
at most $h_{ab}r$ ordered column pairs with a repeated
base, so the remaining contribution is $O(s_0^2r)$.
The other orientation is symmetric. After summing all
components the ratio to $sD^2$ is $O(1/d+v/d^2)=O(1/q)$.
Here $s=qvr\asymp q^{10}, D\asymp q^8$, and larger twin
powers give any fixed exponent below one.

In a fixed-density restriction $\Omega_\eta(q)$ components
retain at least $\eta/2$ of their edges. In each, a positive
fraction of row groups retain $\Omega_\eta(rD)$ edges to
their at most $D$ adjacent columns. Two Cauchy counts inside
each such $r$ by $D$ rectangle give $\Omega_\eta(r^2D^2)$
marked rectangles. This is $\Omega_\eta(qvr^2D^2)$ in all,
of order at least $D^4$ since $qv\asymp d^2$. No circular
drawing of this marking is claimed. In particular it need not
satisfy the local signed lower bound using the support $B$
of [homogeneous stars, §2](quadrangle-homogeneous-stars.md).

## 2. A routing lead for the circular problem

The collaborator is investigating the actual signed
rectangle graph. Below is a record of the proposed mechanism,
not a dependency. See [the strip tests](quadrangle-strip.md)
for $S,T$. Work on the red-blue homogeneous subgraph on
good columns. Each unordered physical rectangle has capacity
$\gamma_p\gamma_q$ and factor $F_{ab}=U/\max(U,W_{ab})$.
Use the two products of signs as its two ports. Red-blue
rectangles have positive $S$ product throughout their
row-pair fiber. Route a negative $T$ product at fixed $p,q$
to a positive one, or a negative $S$ product at fixed $a,b$
to a positive one. Stop at double positives and repetitions.

In either fiber let the elementary two-edge paths have
weight $\sqrt{\gamma_p\gamma_q}$ on the column-pair fiber
and $\gamma_p$ on the row-pair fiber. Let $X,Y$ be the
positive and negative path totals. For opposite signs, with
probability $X^2/(X^2+Y^2)$ keep the positive path and draw
another positive path proportionally to weight. Otherwise
do the negative analogue. The load ratio on unordered
equal-sign pairs is at most $2XY/(X^2+Y^2)$, with half
capacity on a doubled path. Each mixed-sign state can
receive flow only at its positive port. Mixed sources
with red-blue rows cannot receive it there. Thus cumulative
raw flow remains bounded by capacity at transient states
and twice capacity at terminals. The proposed normalized
cost uses $\sum F_{ab} W_{ab}^2\le2UIw$ plus repeated-index
errors. Before hitting $W_{\rm new}\ge H_0\max(U,W_{\rm start})$,
each transported unit pays at least $F_{\rm start}/H_0$.
This leads to an alternative between normalized crossing
mass and escape to a much larger codegree in $O(H_0)$
moves, for fixed $H_0$. The collaborator also reports
a fresh-vertex version via the forbidden path budget
$O(J R_*^2(\sum W_{ab}+\sum D_a^2))$ for $J$ excluded
vertices at a step. Certification along the path and the
escape alternative should be checked before invoking this
lead in a proof.


## 3. Subsequent reports on normalization

The following are research leads from the same collaborator.
They are independent of the proofs in [return bounds](quadrangle-return-bound.md).
In particular no transfer of the four-weight crossing lower
bound to the original measure is used there.

* Up to and including the first escape, the routing uses a
  conditional envelope $2u'/(X+Y)$ for drawing a particular
  new path of weight $u'$ and retaining a specified old one.
  For a fixed triple of middle marks the full product of six
  lists with floor $\xi k$ loses $O(1/(\xi k))$ for extra
  incidences or singularity in the new rectangle. Charge
  visits before escape with $F_{\rm start}\le H_0 F_{\rm input}$.
  The high arrival can thus be included in the geometric
  tests. Original rich-line eligibility needs separate care.
* With $u=n^{13/100}$, $R_*= \lceil n^{1/8}\rceil$,
  $t=U/(4R_*^2)$ and $R\asymp n^{1/9}k^{-2/9}$ the reported
  bad-path mass is $O(Iw f)$ for
  $f=(R^2/(k^2t^3))^{1/3}+(R^2/(wkt))^{1/3}+Ru/w$.
  In particular $Rf/k=o(1)$ for $k/n^{11/364}\to\infty$.
  In that range one can compare to the full frozen weights
  using $B_a=\sum_p\gamma_p\mu_{ap}^2$,
  $\sum B_a\ll RI$ by the dyadic lens tail, and row weights
  $G_a=\min(\gamma_a,\sqrt{Rw/B_a})$ on positive degrees.
  Then $G_aG_b W_{ab}\le Rw$ and the reported normalized
  crossed lower bound is $\gg (k/R) w^6$.
* For all $k$ a fixed-density prepared good-column subgraph
  with current cap $r=O(k)$ suffices for $\gg w^6$ original
  crossing weight even under the full old denominator. Use
  $\gamma_a\gamma_b V_{ab}\le rw$ on current common-path
  weights $V$. Cauchy gives
  $Y_{\rm cross}^2\le Q_{\rm cross}U^{-1}(rw)^2(2Iw)$.
  Thus failure would force $o(I/k)$ distinct endpoint pairs
  in the pruned good-column graph with floor $\xi k$.

## 4. Tests on actual circular representatives

The collaborator also reported three more concrete tests.

**Pencil sweep.** In the frame with chord $ap$ horizontal
let $\sigma_{ap}(b)$ be the smaller fraction of the minor
arc choices above or below $b$ at its projection, zero
outside the chord. Order intermediates by distance from $a$.
For $|aq|\ge |ap|$ and $q\ne p$, $q$ is outside the disk
of diameter $ap$. Two choices of $ap$ on opposite sides
of $b$ enclose a lens separating $b$ and $q$. Thus for
any $bq$ without endpoint contacts one choice has odd
intersection parity. More generally the parity is a
constant XOR the two side bits of $b,q$ in this frame.
The reported consequence of negligible normalized crossings
is negligible averaged $\sigma$ at both other marks for
each arm and negligible odd crossings in a drawing using
a median member per pencil. It does not exclude even crossings.

**Representative minimum.** On an upper strictly monotone
strip with $a<b<p<q$ and opposite row colors use bits
$u(ap,z)=[ap(x_z)>y_z]$ XOR the color of $a$. The height
order at each pencil gives one implication chain, after
pinning constant tests and identifying ties. With
$v_p=\gamma_p m_{ap}m_{bp}$ the bidirected edges joining
$u(ap,b)$ with $u(bq,p)$ and $u(aq,b)$ with $u(aq,p)$
have capacity $(U/W_{ab}) v_pv_q$. Disagreement detects
the respective odd crossing by the strip endpoint signs.
The resulting minimum cut optimizes additive crossing
weight for one representative per pencil and mixed row
pairs only. A half of that minimum, up to certification
errors, lower bounds the actual unordered crossing weight
by sampling representatives. The collaborator tested 190
weighted instances with 531712 assignments. There is no
uniform positive bound on this minimum. On two separated
blocks of the parabola $(Bi,-i^2)$, $B$ very large, there
are upper choices above all intervening points or below
all of them. Choosing one type on red rows and the other
on blue rows gives zero mixed cost even on a complete
bipartite graph.

**Label agreement.** A complementary positive criterion
is to label the copies at each column $q$ by one of $K$
labels. Predict the comparison against $p<q$ from $q,p$
and this label alone. Restrict paths through $p$ to pairs
with a common label. At a fixed active row pair let $V$
be the matched path mass, $D$ the repeated-column product
mass and $E$ the matched product mass on $p<q$ with an
error in either prediction at $q$. Then for actual unordered
odd crossings $X$ the reported inequality is
$4(X+E)+2D\ge V^2$ before certification. Split matched
paths by their two possible row signs. Equal signs at two
columns with correct common prediction at the later column
force a crossing. Bounded $K$, enough matched mass and small
prediction error in the original reciprocal law would give
the desired normalized crossed lower bound. This criterion
handles both types in the parabola example. The uniform
prediction problem remains open.
