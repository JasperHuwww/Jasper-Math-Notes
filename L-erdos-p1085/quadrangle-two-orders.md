# Two opposite cyclic-order tests at the original target scale

This is a direct upper bound for a restricted family in the
original measure. It uses no transfer from the four-factor
lower bound and requires no crossing hypothesis. Unlike the
last estimate of [order grid](quadrangle-order-grid.md) it
keeps all coinciding second sites together. The original upper
bound for arbitrary projections remains open.

## 1. Statement

Use $I=nw,\ k=w^3/n,\ L=\max(1,\log\log n)$, in the excess
range of [the original reduction](rank-four-quadrangles.md).
Write
$$
 H=n^{2/3}w^{-5/6},\qquad \rho=w/H=(k^{11}/n)^{1/18}.
$$
By [connector codegrees, §2](quadrangle-connector-codegrees.md),
using JJMT there, $\rho=O(1)$. Fix $A\ge1$. Delete
$O(I/A^{3/2}+o(I))$ copies to use
$$
 R\asymp A n^{1/3}w^{-2/3},\quad
 S_2=\sum_{x\ {\rm retained}}D_x^2\ll IH,\qquad
                   R\sqrt w\, IH\asymp A n^2 .                \tag{1}
$$
Keep $\gamma_x,U,W_{ab}$ and all original tests frozen.
Additional deletions of $O(I/A)$ copies will be specified.
In all counts the four vertices are $a,p,b,q$, with
$p,q$ the intermediates and $a,b$ the diagonal endpoints.
Let $C,D,F,E$ denote the actual supporting circles in that order.
There are exactly the prescribed incidences among the four
marks and four circles.

Use the strict site lists of [order grid, §1](quadrangle-order-grid.md)
at an oriented gap on $C$, and separately on the opposite
gap on $F$. For a given family, at each $C$-anchor record the
positions of $D,E$ on $C$ as an occupied cell if the event
occurs for **some** $F$. At each $F$-anchor likewise project
away $C$. Use any one direction and cut for each list, fixed
at that anchor. All copies at the very same geometric site
of a list form one entry. Use $J=1$, so an $r$ by $r$ grid
means $r$ disjoint ordered intervals of each list, every
product containing an occupied cell.

Suppose **both** projections, at every anchor used in those
two opposite roles, have no $r$ by $r$ grid. With
$M=3r\,2^{8r}$, the certified original weight of the family is
$$
   \boxed{ Q_0\ll n^2\big(A^2+A\sqrt{M\rho}\big). }           \tag{2}
$$
For the stated estimate take $M\le n^{1/90}$. The pair of
opposite roles may be the other pair throughout or events may
be split between two such families. With $A=L$ the bound is
$O(n^2 L^6)$ for $M\rho\ll L^{10}$.
For example one may take, rounding down to at least one,
$$
 r=\left\lfloor \tfrac12\log_2 L+
                    \frac{\max(0,\log_2(1/\rho))}{64}\right\rfloor .
$$
Indeed $2^{8r}\le L^4\max(1,\rho^{-1/8})$, and
$r\max(\rho,\rho^{7/8})\ll 1+\log L$.
Here $M\le n^{1/90}$ eventually since $k\ge1$.
This gives $r\gg_\delta\log n$ for $k\le n^{1/11-\delta}$,
and growing $r$ even at the largest permitted $k$.

## 2. Two exceptional vertices save two factors [PROOF]

At each vertex $x$, invert the supports carrying remaining
gaps at $x$ to $m\le D_x$ distinct lines. A point on a line
corresponds to a second site. Use the parallel class as the
point at infinity if the original circles are tangent at $x$.
Call a point large if incident to at least
$\max(2,\lceil\sqrt{2m}\rceil)$ lines. By the elementary
incidence count in [order grid, §2](quadrangle-order-grid.md)
there are at most $2m$ incidences with large points. Discard
gaps at $x$ on lines incident with more than $A$ large points.
This costs $O(I/A)$ summed over both ends. Freeze the large
point lists before the discards.

Call $x$ exceptional **in a given event** if the two supports
adjacent there meet at such a large projective point after
inversion. Fix the four marks and either of those supports.
The other support has at most $A$ choices for this condition,
by drawing the line through its other mark's image and one of
the large points on the fixed line. Those two points are
different by exact nonincidence. The statement works from
either side of the relation, including parallelism.

If two distinct vertices are exceptional, at fixed marks the
proportion of the **original full product** of the four gap
lists is $O((A/k)^2)$. For opposite exceptional vertices,
the two conditions involve disjoint pairs of variables. For
adjacent ones, fix the shared variable first and restrict
the other two independently. In either case the two lists
restricted each had original multiplicity at least $K\gg k$.
Only fixed choices surviving the large-point deletion can
witness the event, so the estimate also applies when the
unrestricted lists include old deleted copies.

Sum this proportion against the original weight, dropping
all other side tests after keeping $W_{ab}\ge U$. The full
product cost is at most
$$
       \sum_{a\ne b:W_{ab}\ge U}
              (U/W_{ab}) W_{ab}^2\le2UIw\ll n^2k^2 .
$$
Thus any two exceptional vertices cost $O(A^2n^2)$ including
a union over the six pairs. In the remaining events at least
one of the two opposite anchors has neither endpoint
exceptional. Assign the event to such an anchor. This is
where having two opposite roles matters.

## 3. Medium sites in the two different roles [PROOF]

For $m$ projective lines the total number of ordered pairs
meeting at a point of degree $>T/2$ below the large threshold
is $O(m^2/T)$ for $T\ge1$. For clarity, the usual point-line
argument suffices. Change the line at infinity to avoid all
the finitely many intersections and all chosen lines. For
$N$ points on $m$ lines draw edges between consecutive
points on each line. There are at least the incidence count
minus $m$ edges, a simple graph with at most $\binom m2$
crossings counted by pairs. If there are $e\ge6N$ edges,
sample vertices independently at rate $6N/e$. The induced
drawing has at most three times its vertex count plus its
crossing count in edges, by deleting one edge per crossing
and using planarity. Crossings have four distinct endpoints.
Taking expectations gives $e^3\ll m^2N^2$ for $N>0$.
This gives $O(N+m+(mN)^{2/3})$ incidences, hence
$O(m^2/d^3+m/d)$ points at degree at least $d$ for large
$d$, with bounded $d\ge2$ handled by pairs. Up to the
large threshold this is $O(m^2/d^3)$, proving the pair
estimate by dyadic summation. A line gives at most two
incident copies at $x$, an absolute factor.

Let $T_p,T_a\ge1$ be class caps, the same for all intermediate
and diagonal roles respectively. A site with more copies than
its cap uses more than half that many lines. Count these
medium configurations at the assigned anchor $ap$.

* At $p$, given the two copies $ap,pb$, summing over the other
  path with the original denominator costs at most $U\gamma_p$.
  Hence the medium cost is
  $O(U\sum_p\gamma_p D_p^2/T_p)=O(n^2 k^2/T_p)$.
* At $a$, given the two copies $ap,aq$, use $U/W_{ab}\le1$
  on every contributing diagonal. The cost over all $b$ is
  at most $\gamma_p\gamma_q R\min(D_p,D_q)\le Rw$.
  The medium cost is $O(Rw S_2/T_a)=O(A n^2\sqrt w/T_a)$.

The same estimates apply after reversing the roles of the
opposite anchors. The normalization at a fixed intermediate
does not by itself give the first estimate at a diagonal endpoint.

## 4. The remaining ordered projection [PROOF]

At $ap$ pad each remaining site class at $p$ to $\lceil T_p\rceil$
and at $a$ to $\lceil T_a\rceil$ with dummy copies, and sample
one entry per class. The sampled projection with dummy entries
discarded still avoids the all-ones interval minor, since
deleting rows or columns cannot create such a minor. By
[Fox, Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
the expected number of sampled edges is
$O(M(D_p/T_p+D_a/T_a))$. Therefore the original physical
projection has $O(M(T_a D_p+T_p D_a))$ pairs. Pay at most
$R$ choices of $F$ and retain $\gamma_p$ from the weight.
Use $\sum_{ap}\gamma_p D_p\ll I w$ and
$\sum_{ap}\gamma_p D_a\ll S_2$. The total here is at most
$$
 O\big(M R(T_a Iw+T_p IH)\big)
       =O\big(A n^2 M (\rho T_a+T_p)/\sqrt w\big).
$$
Take
$$
        T_a=\sqrt{w/(M\rho)},\qquad T_p=\sqrt{w\rho/M}.
$$
Both exceed one for large $n$ by the bounds on $M,\rho,w$.
The ordered projection and diagonal medium costs are
$O(A n^2\sqrt{M\rho})$. The intermediate cost fits because
$k^2/\sqrt w=\rho^3$ and $\rho=O(1)$. With §2 this proves (2).


## 5. A form allowing arbitrary deletions in the projections

One can charge a family with at most one exceptional vertex
at its **chosen** nonexceptional anchor by §§3–4 as soon
as that assigned projection is grid-free. This still works
if the grid-free tests are made at different times in a
decreasing sequence of families. For each fixed role and
anchor collect the events deleted there. Their union is a
subprojection of the projection at the first such test.

In particular remove all events with two exceptional vertices.
On the rest, at each step erase all events at any anchor with
neither endpoint exceptional in those events, when their
projection at that anchor has no grid. There are four possible
roles. Summing the previous bounds once per role shows that
the total loss still satisfies (2). Every surviving event has
grids at all anchors with neither endpoint exceptional.
At least two adjacent anchors qualify, including at least one
of each opposite pair. If one also erases every event having
even one exceptional vertex, this costs an additional
$O(A n^2 k)$ by the one-factor version of §2. For $A=L$
this is $o(w^6)$, though it need not meet $O(n^2L^6)$.
By making that extra deletion **before** the grid pruning,
one obtains grids at all four anchors at negligible relative
cost. These are simultaneous necessary conditions.

The other opposite gap in an occupied cell is existential.
A grid obtained on $C$ may use different $F$'s, even for
different entries of one row. We have not proved that fixing
one particular pair $C,F$ and finding grids in the two
larger projections bounds the sum over that pair. The
remaining problem is the weight of the family in which
the ordered projections survive this pruning.


## 6. Many different opposite gaps per cell at the same target [PROOF]

The grid test in §§1 and 5 can be strengthened. In **each**
cell require at least $J$ distinct physical opposite gaps
$bq$ occurring in the assigned family. These are choices
including $F$, counted once each regardless of how many
connector pairs witness them. For the new obstruction
the right hand side of (2) becomes
$$
 \boxed{O\left(n^2\left(A^2+A\sqrt{M\rho}
                + J M A^2 n^{-1/18} k^{-7/18}\right)\right).} \tag{3}
$$
In particular for $J=\lfloor n^{1/25}\rfloor$, $A=L$,
$M\le n^{1/90}$ the additional term is $o(n^2)$
since $1/25+1/90-1/18=-1/225$.

Use §§2 and 3 verbatim. Replace the sampling argument of
§4 by consecutive blocks of sites, of sizes from $T_p$ to
$2T_p$ in **copies** on one side and similarly with $T_a$
on the other, allowing a last smaller block in each list.
No site is split, by the medium exclusions. If $D_p<T_p$
or $D_a<T_a$ the trivial bound $D_pD_a$ for physical pairs
is at most $T_pD_a+T_aD_p$ and fits §4. Otherwise there
are $O(D_p/T_p)$ and $O(D_a/T_a)$ blocks. Mark a block cell
if at least $J$ opposite gaps occur there. Its matrix avoids
the all-ones interval minor, so the **marked** block cells
together give at most
$O(M(T_aD_p+T_pD_a))$ physical connector pairs as before.
At unmarked cells there are fewer than $J$ choices of
opposite gap. Each fixes $b,q$ and leaves at most $R^2$
physical connector pairs, even when they are scattered
throughout the cell. The new total cost is therefore at most
$$
 O\left(\frac{J R^2}{T_p T_a}
          \sum_{ap}\gamma_p D_pD_a\right)
 \ll J M R^2 I H
 \ll J M A^2 n^{35/18} k^{-7/18},
$$
using $T_p T_a=w/M$. This proves (3), including the deletion
version since the property is monotone under adding events.

At an anchor whose opposite gaps cross its interior, these
$J$ gaps involve at least $J/2$ distinct supporting circles.
At most two such gaps per support can meet the anchor in
their interiors at transverse crossings. In particular
one fixed pair of crossing circles cannot by itself pass
the improved grid test at either anchor, even if both
connector pencils have arbitrarily large multiplicities.
By choosing witnesses cell by cell and avoiding the
supports already used one can take
$\lfloor J/(2r^2)\rfloor$ distinct opposite supports per
cell, all distinct across the grid. The grouping here
can be arbitrary. No order of the opposite supports is needed.

## 7. A simultaneous four-factor version for every active crossed gap

For the crossed family in [order grid, §4](quadrangle-order-grid.md)
one can retain a much larger number of distinct opposite
supports. Take $r=\lfloor(\log_2 n)/1600\rfloor$,
$M\le n^{1/180}$ eventually, $A=\sqrt k$ and
$$
 B=\lceil n^{77/360} k^{14/9}\rceil,\qquad
                  J=\lfloor n^{1/5} k^{41/9}\rfloor .
$$
Use (1)–(2) of that note, marking cells by $J$ opposite
physical gaps instead of by matching number. The same
calculation as in §6 here replaces the last term of (2)
there by $JR^2/(B^2 k)$ because one opposite gap allows
at most $R^2$ connector choices. Hence the relative
four-factor cost is
$$
 O\left(A/k+ M RB/(wk)+JR^2/(B^2 k)\right)
                \ll k^{-1/2}+n^{-1/360}+n^{-1/180}.
$$
Indeed $R\asymp n^{1/9}k^{-2/9}$ and $B^2\gg n^{2/5}$.
This is negligible. Include this grid in the same iterative
pruning. At every active crossing anchor each cell of a grid
of size $\gg\log n$ now requires $\gg n^{1/5} k^{41/9}$
distinct opposite supports. The total on **one** anchor
cannot exceed the number of supports, but this count per
cell alone is still below the ambient crossing budget.
The matching and opposite-support grids may be different.


## 8. Distinct locations in each occupied cell

In the four-factor pruning of §7 one may in addition prune
whenever at most $c k$ events remain at a fixed ordered
vertex tuple with three actual copies fixed and the last
copy variable. Use one fixed ordering of roles for the
crossing pair and no repeated labels on an event. At each
position and each such fiber at most $ck$ copies are removed
by this test in total, since the current fiber is emptied.
By [the path charge](quadrangle-path-charge.md) this loses
$O(cw^6)$, as small as desired. The grid pruning and this
new pruning can be interleaved until stable, because each
anchor that loses its entire current projection in a role
stays empty there.

Hence for every surviving triple $C,D,E$ in the crossing
roles with its marks, there are $\gg k$ choices of $F$
in the final family. Each crosses the fixed physical $ap$
gap on $C$ at a different location. Indeed two different
supports through $b,q$ cannot also share a point of $C$
since $b,q$ are off $C$. The two connector sites do not
change. Thus every occupied position, even before grouping
into cells, has $\gg k$ distinct crossing locations on the
anchor. This does not imply $\gg J$ such locations for
the $J$ distinct supports of §7. Coincidence between
different pencils and reuse of long lists remain open.


## 9. Distinct crossing locations and matching on the same grid [PROOF]

The collaborating audit thread supplied the high-location
deletion and the $k^6$ distinct-location estimate below.
Here we impose a matching on the same grid as well, including
the crossing locations among the matching coordinates.

Fix $0<\delta\le1/4$. For each active crossing anchor there
is a grid of size $r\gg_\delta\log k$ such that in every cell

* at least $\gg k^{7-4\delta}$ distinct crossing locations
  occur on the actual anchor gap, and
* there is a matching of size $\lfloor k^{3-2\delta}\rfloor$
  in the three coordinates $(b,q,z)$, where $z$ is the
  actual crossing on the anchor gap. In particular all
  locations in the matching are distinct.

The first assertion can still hold after excluding arbitrary
small lists in all three coordinates in each cell, as
specified below. The costs are $o(I)$ preliminary gap
deletions and $o(w^6)$ additional four-factor mass. This
grid may differ from the one of size $\gg\log n$ in §7.

**Location degrees.** Use all intersections of distinct
original support circles, and let $d_z$ be the number of
original supports through such a point. By [JJMT,
Corollary 1.12](https://arxiv.org/pdf/2411.07188#page=4)
the number of points of degree at least $u$ is
$$
       O(n/u+n^2/u^3+n^{9/5}/u^{11/5})                     \tag{4}
$$
for $u$ above a sufficiently large constant. This is the
rich **point** version. Before the crossed recount erase
every gap with an interior point of degree $\ge n^{2/5}$.
By disjoint gap interiors this costs, after dyadic summation,
$O(n\log n+n^{6/5}+n^{33/25})=o(I)$.

Put $T=n^{2/9} k^{-22/9+\delta}$, which tends to infinity
since $k\ll n^{1/11}$. For $T\le d_z<n^{2/5}$ the number
of ordered support pairs counted at their locations is
$$
    O(n^{7/5}+n^2/T+n^{9/5}/T^{1/5})=O(n^2/T).
$$
Here $T\le n^{2/9}$. At a crossing the pair fixes the
two physical gaps up to orientation. Pay $R^2$ for the
connectors. Thus removing these events costs
$O(n^2R^2/T)=O(w^6 k^{-\delta})$. Every remaining location
on a fixed anchor supports at most $T$ opposite gaps up to
a bounded orientation factor.

**One grid with both properties.** Use the block proof of
[order grid, §§2–3](quadrangle-order-grid.md) with $A=\sqrt k$
and
$$
 r=\lfloor\delta\log_2 k/32\rfloor,\quad M=3r\,2^{8r}\le k^{\delta/2},
 \quad B=\lceil n^{2/9} k^{14/9-\delta}\rceil,\quad
 J_1=\lfloor k^{3-2\delta}\rfloor,\quad
 J_2=\lfloor k^{7-4\delta}\rfloor .
$$
Use sufficiently large $k$ so $r\ge1$. The upper endpoint
degree cutoff $n^{2/5}$ in order grid §4 ensures its condition
(1). Mark a block cell if **no cover** by $\le J_1$ values of
$b$, $\le J_1$ values of $q$ and $\le J_2$ values of $z$
hits all its events. A cover hits an event if it contains
one of its coordinates. An unmarked cell uses at most
$O(J_1 R^2B+J_2 T R^2)$ events. For each forbidden $b$
or $q$ use the matching calculation of order grid §3.
For each location use at most $T$ opposite gaps and at
most $R^2$ choices per gap. Using $O(D_pD_a/B^2)$ cells,
the total normalized four-factor cost for a grid-free
projection, including marked cells and site exclusions, is
$$
 O\left(\frac A k+\frac{MRB}{wk}
          +\frac{J_1 R^2}{Bk}+\frac{J_2 T R^2}{B^2 k}\right)
   \ll k^{-1/2}+k^{-\delta/2}+k^{-\delta}.
$$
The property persists under enlarging a cell, so an
interval minor of marked block cells gives the desired grid
in the actual orders. Use the same interleaved deletion
as in §§7–8. In each final grid cell, after banning any
$J_1$ values of $b$ and any $J_1$ values of $q$, more
than $J_2$ locations remain. A greedy matching now works
by banning previously used coordinates. Even if both
endpoint lists must avoid every previously used physical
mark, one can take $\lfloor J_1/(3r^2)\rfloor$ events
per cell with pairwise disjoint auxiliary marks and distinct
locations across the entire grid. Taking $\delta=1/4$
gives $k^6$ locations and order $k^{5/2}$ matching size
within each cell. The exponents can approach seven and
three at the cost of the constant in $r$.
