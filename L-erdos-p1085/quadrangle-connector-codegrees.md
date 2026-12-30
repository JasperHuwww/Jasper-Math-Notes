# A direct upper bound for relations between the two connectors

This uses the original quadrangle measure and the log-free inputs of
[induced extensions, §1](quadrangle-induced-trees.md). The original
denominator is never replaced in the family being estimated.

## 1. Statement

Use $I=nw$, $K_0=w^3/n$, $L=\max(1,\log\log n)$ and the excess
assumption $K_0/L^3\to\infty$ of
[rank-four quadrangles](rank-four-quadrangles.md). For any $A\ge1$
delete $O(I/A^{3/2}+o(I))$ physical gap copies, once, without
changing the original data. For each oriented remaining copy
$h=ap$ on $C$, take the two lists of possible adjacent copies
$pb$ on $D$ and $aq$ on $E$. Use **physical copies** in these
lists. The original weights on $a,C,p,D,b,F,q,E,a$ are
$U\gamma_p\gamma_q/W_{ab}$. The vertex $p$ here is a weighted
intermediate, $a$ a diagonal endpoint. Either type can be first
in the original eligibility test. The naming is local to $h$.

Choose any bipartite graph $\mathcal R_h$ between these two lists.
Allow arbitrary dependence on $h$ and the whole drawing. For
each $h$, suppose any two distinct left vertices have at most
$r$ common right neighbors, **or** any two distinct right
vertices have at most $r$ common left neighbors. The choice of
which condition holds can depend on $h$. Then the surviving
original mass with $(pb,aq)\in\mathcal R_h$ at **any** of its
four sides is
$$
             \boxed{O(A n^2(1+\sqrt r)).} \tag{1}
$$
In particular $A=L$ and $r=L^{10}$ give the target $O(n^2L^6)$
after $o(I)$ deletions. The estimate does not need a crossing
or impose a test on the last circle $F$. It also allows rules
on circles instead of copies, since each specified circle gives
at most two choices at a mark. In this interpretation duplicate
rows for the same circle must first be merged, as explained below.

## 2. Two moments at the exact powers [LIT + PROOF]

Write $D_x=\sum_y\mu_{xy}$ for the frozen pruned degrees, and
$R_0=n^{1/3}w^{-2/3}$. Remove all gaps on retained endpoint pairs
of multiplicity exceeding $R=\lceil A R_0\rceil$. The log-free
lens bound $O(n+n^{3/2}/R^{3/2})$ of
[induced extensions, §1](quadrangle-induced-trees.md) gives
$O(n+I/A^{3/2})$. That input uses
[Janzer, Janzer, Methuku and Tardos, Corollary 1.11](https://arxiv.org/pdf/2411.07188#page=4)
with the hereditary cutting transfer. Also delete copies
incident to $D_x>n^{1/2}$ at $o(I)$ cost.

Here are the degree details. For $h\ge h_0$ with $h_0$ a
sufficiently large absolute constant, the number $N_h$ of
marks of degree $\ge h$ satisfies
$$
 N_h\ll n/h+n^2/h^3+n^{9/5}/h^{11/5},\qquad N_h\le2I/h .
$$
Indeed $hN_h/2$ is at most the incidence count on those marks.
Use [Corollary 1.12](https://arxiv.org/pdf/2411.07188#page=4)
for actual circles and absorb the linear mark term. At
$h=n^{1/2}$ the bound is $O(n^{7/10})$, and applying the same
incidence estimate to these marks gives $O(n^{6/5})=o(I)$
incident gap ends. We also have $w\ll n^{4/11}$.

On the surviving marks set
$$
 H=n^{2/3}w^{-5/6},\qquad
 S_2=\sum_{D_x\le n^{1/2}}D_x^2,\qquad
 S_{3/2}=\sum_{D_x\le n^{1/2}}D_x^{3/2}.
$$
The low degrees give $O(IH)$ to $S_2$. Dyadically above $H$
the three bounds contribute at most
$O(n^{3/2}+n^2/H+n^{9/5}/H^{1/5})=O(IH)$.
In fact $H\gg w$, $H^2\gg n/w$, and
$n^{9/5}/H^{1/5}=IH$. Thus
$$
 S_2\ll IH,\qquad S_{3/2}\le(2I S_2)^{1/2}\ll I\sqrt H .
$$
The two needed comparisons are
$$
 R_0\sqrt w\, IH=n^2,\qquad
 R_0 w I\sqrt H=n^2\sqrt{w/H}\ll n^2. \tag{2}
$$
In particular the orientation with the worse degree moment
has no spare power. No logarithmic summation is needed.

## 3. Proof of (1)

At $h$ let $d\le D_p$ and $e\le D_a$ be the two list sizes.
Let $B_h$ be the number of allowed pairs. If pairs on the
left have codegree at most $r$, then summing squares of right
degrees and using Cauchy gives
$$
 B_h^2\le e(B_h+r d^2),\qquad
 B_h\le e+\sqrt r\, d\sqrt e.
$$
This is the elementary two-row case of the Kővári–Sós–Turán
bound. For the other direction exchange $d,e$. For rules on
supports alone apply this count to the distinct supports
then lift at cost at most four. The same proof allows total
ordered codegrees on the chosen shore at most $r d^2$ or
$r e^2$, respectively, in place of a maximum bound.

Once $h,pb,aq$ are fixed the opposite endpoints are fixed,
so $F$ has at most $R$ choices. Drop $U/W_{ab}\le1$ and
$\gamma_q\le1$, retaining $\gamma_p$. Up to bounded order
factors the total is at most
$$
 R\sum_{h=ap}\gamma_p
 \left[D_a+D_p+\sqrt r\left(D_p\sqrt{D_a}+D_a\sqrt{D_p}\right)\right].
$$
The sum without roots costs $O(S_2)$ since each mark appears
at most $D_x$ times in either role. For the two other sums
use $\gamma_pD_p\le w$ and $\gamma_p\sqrt{D_p}\le\sqrt w$,
respectively. This gives
$$
 O\left(R[S_2+\sqrt r\,(wS_{3/2}+\sqrt w S_2)]\right).
$$
Apply (2). The bound is uniform over the chosen relations,
including ones obtained by projecting a particular subfamily
of quadrangles onto the two connector lists. It is not a
union bound over different choices of graphs.

## 4. A simultaneous necessary condition [PROOF]

For each $h$ and any current subfamily of weighted events,
project the events at $h$ onto the simple bipartite graph of
their two adjacent copies. Consider either shore with original
list size $d$. Test whether the sum over ordered pairs of
distinct vertices on that shore of their current common-neighbor
counts is at most $r d^2$. If so, erase **all** current
events at this $h$. Iterate in any order, with either shore
allowed to fail. Every erased event is covered by (1), since
each $h$ with a nonempty projection is erased at most once.
Freeze its relation and its failing shore at that time.
For the other $h$ use the empty relation. All original list
sizes in this test are fixed after §2.

The loss is therefore $O(A n^2(1+\sqrt r))$ for the whole
iteration. With $A=L,r=L^{10}$ this is $o(w^6)$. Alternatively
take $A$ a sufficiently large constant and $r=c K_0^4$ with
$c$ sufficiently small. The initial physical deletions cost
an arbitrarily small fraction of the certified weight by the
original per-gap bound, and (1) costs another arbitrarily
small fraction. On every active side **both** ordered codegree
sums must then exceed their thresholds simultaneously.
The argument applies also to the root subfamily of
[induced extensions, §5](quadrangle-induced-trees.md),
retaining its extension property, with the original extension
pools left unchanged.

In the fully unrestricted graph many connector copies can
have the same second endpoint. Indeed the projection can
contain large complete bipartite blocks even on a single
choice of $b,q$. The test above does not charge those common
neighbors cheaply, and it does not prove (1) for the full graph.

## 5. Geometric instances

Identify a true support $G$ with its point
$v_G=(u,v,r)$ in the [parameter space](quadrangle-plane-fibers.md)
of equations $|x|^2+u x_1+v x_2+r=0$. The plane $P_z$ consists
of parameters of equations vanishing at $z$. For fixed $h$ the
two connectors lie in $P_p$ and $P_a$. Each plane has affine
coordinates $(u,v)$ and we use column vectors $(1,u,v)$ for
their homogenizations, denoted by $d,e$.

* At every $h$ prescribe any nonsingular real $3$ by $3$
  matrix $M_h$. Events satisfying $d^T M_h e=0$ at any side
  have mass $O(A n^2)$. Distinct $D$ give nonproportional
  linear forms on the projective $e$ plane. Two have at most
  one common projective zero. This applies for example to
  $(c_D-s_h)^T B_h(c_E-t_h)=\rho_h$ with $c_D,c_E$ the two
  physical centers, $B_h$ invertible and $\rho_h\ne0$.
  Indeed the affine changes in both planes are invertible,
  and in the translated coordinates the matrix has diagonal
  blocks $-\rho_h,B_h$. The parameters can be chosen anew
  for each $h$, independently of the opposite gap. A singular
  bilinear form need not have the same codegree property.
* More generally one may prescribe any one of a family of
  plane curves in $P_a$ for each $D$ if any two have at most
  $r$ common candidate supports. Repeated curves with many
  common candidates require a separate bound. The assertion
  allows either orientation and arbitrary subgraphs.

Here is a separate estimate allowing actual complete bipartite
subgraphs. Require the anchored $h$ to cross the opposite $bq$
and both connectors to lie on two given algebraic curves in
their respective planes. For each $h$ take nonzero polynomials
$P_h(d),Q_h(e)$ in the affine coordinates of degrees at most
$s\ge1$. With the **original** ceiling $R_*=\lceil n^{1/8}\rceil$
the weight of such events is
$$
 O(s^2 n^2+sR_*^2 w I)=O(s^2 n^2). \tag{3}
$$
This part requires no new deletions. To see it, the parameter
line of the pencil through $p,b$ is $P_p\cap P_b$.
Unless contained in the zero set it gives at most $s$ choices
of $D$. The lines for different $b$ are distinct since any
three different marks lie on at most one true circle. Each
contained line contributes a distinct linear factor of $P_h$,
so there are at most $s$ exceptional $b$. Likewise for $q$.
An exceptional $b$ permits at most $R_*$ choices of $pb$ and
at most $R_*$ opposite copies after $aq$ is chosen. Its total
cost over all $h$ is at most $O(s R_*^2 S_2)$ with a high-degree
cutoff, but one can do better without a cutoff. Fix $h,pb$
as one path and sum the other path with its original
normalization to get at most $U\gamma_p$. This costs
$O(s I R_* U)\ll s R_*^2 w I$, since $K_0\ll R_*$. For an
exceptional $q$ fix $aq$ and use $\gamma_p D_p\le w$ for
$pb$, then $R_*$ for $bq$. This costs $O(s I wR_*^2)$.
On the remaining pairs of opposite copies there are at most
$s^2$ choices. Only $O(n^2)$ ordered pairs of opposite copies
cross, by disjoint interiors on each original circle and two
intersections per support pair. Finally
$R_*^2 wI\ll n^{1+1/4+8/11}=n^{2-1/44}$.

One may combine (1) and (3). For example suppose that except
on the two exceptional curves, the relation has at most $s$
choices of $E$ at each $D$ outside its curve, and at most
$s$ choices of $D$ at each $E$ outside its curve. Split off
those two graphs by (1), and use (3) on the product of the
two curves if the opposite copies cross. No irreducibility,
genericity of the input points or uniform choice of the
curves over different $h$ is needed.

## 6. Removing repetitions of the first endpoint [PROOF]

The codegree test on the left can count only pairs with
**different $b$**. In the reverse orientation count only
pairs with different $q$. Keep the other shore as physical
copies and allow either test at each $h$. Then (1) becomes
$$
 O\left(R_*^2 IH+A n^2\sqrt r\right)
 \ll O(n^{2-1/44}+A n^2\sqrt r). \tag{4}
$$
In fact write $g_v$ for a right degree and group its neighbors
by their $b$. Each group has size at most $R_*$, so equal-$b$
ordered pairs, **including** the diagonal, contribute at most
$R_* g_v$. Hence $\sum_v g_v^2\le R_* B_h+r d^2$ under the
modified total test. This gives
$B_h\le R_* e+\sqrt r\,d\sqrt e$. In the global sum the
linear part is at most $O(R_*^2 S_2)$ using the original
ceiling also for $F$. Since $IH=n^{5/3}w^{1/6}\ll n^{19/11}$,
this is $O(n^{2-1/44})$. The opposite direction is identical.
One may also take the first shore to be the original
individual copies and impose a maximum of $r$ common right
neighbors only for rows with distinct $b$.

Run §4 with these modified tests and fixed large $A$.
Consequently at **every** active $h$ there are two genuinely
different endpoint values $b_1,b_2$ with one choice of $D$
at each and $\gg K_0^4$ common physical $aq$ copies. They
involve $\gg K_0^4/R_0$ distinct $q$, with the analogous
reverse statement as well. A common copy means membership
in each projected graph edge, not the same $F$ or the same
quadrangle weight. Since $R_0=n^{1/9}K_0^{-2/9}$ the count
of distinct $q$ is forced to diverge by this bound when
$K_0/n^{1/38}\to\infty$.

More generally if the **simple endpoint** projection on $b,q$
has at most $s$ common $q$ for each two different $b$, use
$r=Rs$ in (4), and likewise in the other direction. This
still loses $\sqrt R$. It explains the distinction between
the endpoint version and the physical connector version at
small excess. The same proof applies to simple endpoint
projections of arbitrary subfamilies.

## 7. A companion for each individual event [PROOF]

A stronger deletion rule than §4 is available. Fix a positive
integer $J$. At each $h$ let $u,v$ be the two connector copies
of a current event. For the left test count the **different
second endpoints** $b'\ne b(u)$ for which some row $u'$ over
$b'$ is adjacent to $v$ and has more than $r$ common right
neighbors with $u$ in the current projection. If there are
fewer than $J$, remove **all events with this projected edge
at this anchor**. Use the reflected rule too and iterate in
any order. The total additional loss is
$$
 O(J R^2 IH + A n^2\sqrt r). \tag{5}
$$
This remains true after any initial restrictions on the events.

For each $h$ collect in one graph all edges removed there by
the left test, remembering their deletion order. In the sum
of right degree squares count the diagonal and ordered pairs
of distinct left rows meeting at a column $v$. For a distinct
pair associate the common neighbor with its earlier deleted
edge. If the codegree in the then-current full projection was
at most $r$, that unordered pair contributes at most $r$
such common neighbors in total, by taking the earliest such
deletion. Otherwise the earlier edge sees at most $J$ possible
endpoint groups for its companion, including its own group.
This costs at most $JR$ companions per earlier edge.
The diagonal and the two orders give
$\sum_v g_v^2\le (1+2JR)B_h+r d^2$.
The right-test graph is handled separately. Apply §3 to these
two collected graphs, each used just once per anchor. This proves
(5), without assuming that deleting one projected edge has no
effect at other anchors.

Here $R_0^2 IH=n^{35/18} K_0^{-7/18}$. Thus $A=L$,
$J=\lfloor n^{1/18}\rfloor$, $r=L^{10}$ cost $O(n^2L^6)$.
With fixed large $A$ the choices
$J=\lfloor c n^{1/18}K_0^{43/18}\rfloor$ and $r=c K_0^4$
cost an arbitrarily small fraction of $w^6$ for small $c$.
Every remaining **individual event**, at every anchor and in
each orientation, has these companions through its own
opposite connector. Their shared lists of $>r$ physical copies
may still concentrate on a single second endpoint.
