# An upper bound from the order of the connectors on each actual circle

Local proof. The main application uses the four-factor weight
$Y$ and the comparison with the frozen certified weight
$Q_0$ in [cyclic fans (4)](quadrangle-cyclic-fans.md).
Section 5 also gives a direct $Q_0$ estimate. We use
[Fox, Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
on all-ones interval minors.

## 1. Lists and the obstruction

Use $I=nw,\ k=w^3/n,\ R=\lceil C n^{1/3}w^{-2/3}\rceil$
as in [cyclic fans, §4](quadrangle-cyclic-fans.md).
In particular $R^3\asymp w/k$, $g_xD_x\le w$,
$\sum D_x\le2I$. The $D_x$ are frozen degrees. Consider
any subfamily of physical four-cycles with four distinct
marks, four distinct circles and no additional incidence
among them. We can impose any further tests.

At one oriented gap $e=ap$ on $C$, the adjacent copies
$pb$ on $D$ and $aq$ on $E$ are the two lists. The closing
gap is $bq$ on $F$. Order each list **on the same circle**
$C$ by its other intersection with $C$, cutting the cyclic
order anywhere. For tangency use the shared endpoint itself
as the site. Coinciding sites must stay together. The
nonincidences exclude $b,q$ on $C$, and exclude $a$ on
$D$ and $p$ on $E$. Use a fixed direction and cut per list.
Every projection below uses only events in the specified
family at this anchor.

A grid of size $r$ consists of $r$ disjoint ordered intervals
of sites in each list. In every one of the $r^2$ products,
require a matching of size $J$ on the **mark pairs** $(b,q)$
of projected events. This means $J$ choices with all $b$
different and all $q$ different within that cell. A matching
on the two shores also gives $\ge J/3$ choices with all
$2\lceil J/3\rceil$ or more physical marks distinct by
greedy selection, since a chosen pair conflicts with at most
two others. The same chosen marks may recur in different
cells. The $F$ witnesses need not be the same throughout.
If all the events require $C,F$ to cross on their gaps,
each $F$ supplies at most two disjoint physical $bq$ pairs
in a matching, by the two intersections with $C$.

Write $M_r=3r\,2^{8r}$. For $A\ge1$ we can remove $O(I/A)$
gaps before considering subfamilies. For an integer $B\ge1$
with
$$
                  B^2\ge 8\max D_x                         \tag{1}
$$
on the remaining vertices, the following bound holds. Suppose
that for each anchor its projection has no such grid. Then
$$
 \boxed{\quad \frac{Y}{w^6}
    \ll \frac{A}{k}
        +\frac{M_r RB}{wk}+\frac{J R^2}{Bk} .\quad}          \tag{2}
$$
For $J=1$ the last term can be omitted. Here each event is
charged at one prescribed side. The bound also holds when
events are assigned to arbitrary sides and the obstruction
holds in each assigned subfamily. Multiplicities due to
orientations are bounded by absolute constants.

## 2. Large classes of identical sites [PROOF]

At a mark $p$ invert around $p$. Each support at $p$ carrying
an available gap there becomes a line. There are $m\le D_p$
distinct lines. For an anchor on a line $l$, the other sites
of connectors at $p$ correspond to points on $l$, including
its point at infinity for parallel lines. Count these points
in the real projective plane. Two distinct points are on
at most one common line of our set.

Put $s=\lfloor B/2\rfloor+1$. There are at most $2m/s$
points of degree at least $s$ if $s^2\ge2m$ and $s\ge2$.
Indeed for $N$ such points the total incidences $T\ge sN$
satisfy $T^2\le m(T+N^2)$ by summing degree squares on the
lines. Consequently $T^2\le mT+T^2/2$ and $T\le2m$.
Take $B\ge 2$ if necessary, automatic in the nonempty
case of (1). Discard the gaps at $p$ whose line contains
more than $A$ such points. Since each line accounts for
at most two gaps at $p$, this costs $O(D_p/A)$ copies.
Do this at both ends using the original sets of lines.

For each remaining anchor, first ignore its at most $A$
sites at either end of this kind. Given $e$, the endpoint
$b$ and a specified such site, there is at most one $D$.
At an ordinary site different from $p$ this follows by
uniqueness through $p,b$ and that site, since $b$ is off $C$.
At the point at infinity it follows by uniqueness of the line
through the image of $b$ parallel to $l$. Similarly there is
at most one $E$ at the other end for a given $q$ and site.
Thus the [three-edge charge](quadrangle-path-charge.md)
bounds the entire ignored four-factor weight by $O(Aw^6/k)$.
No point at infinity of the original drawing is being added.
The use of the projective plane here only records parallelism
after inversion.

Every other site class has at most $B$ physical entries,
since every line has at most two incident gaps at the mark.
In forming these lists exclude $C$ itself. They can be
taken from all original available adjacent copies passing
the individual nonincidence tests, even ones no longer
participating in a surviving root.

## 3. Large and small cells [PROOF]

Make consecutive blocks in each list, without splitting sites.
Close a block as soon as its size reaches $B$, allowing one
last smaller block. Each has at most $2B$ entries, and the
numbers of blocks are at most $1+D_p/B$ and $1+D_a/B$.
If either $D_p$ or $D_a$ is below $B$, use the whole trivial
bound $D_pD_a\le B(D_p+D_a)$ at that anchor in the first
count below.

For the other anchors mark a cell when the simple projected
relation on $(b,q)$ in the cell has a matching of size $J$.
If these marked cells contain the $r$ by $r$ all-ones matrix
as an interval minor, contraction gives the required grid
on the actual site lists. Thus by Fox's theorem the number
of marked cells is $O(M_r(D_p+D_a)/B)$, by padding the
matrix with zeros to a square. Each cell has at most $4B^2$
pairs of physical copies. Each such pair fixes $b,q$ and
leaves at most $R$ choices of $F$. Pay $g_ag_p$ and drop
$g_b,g_q$. Over all anchors this costs
$$
       O(M_r R B I w),
$$
using $g_xD_x\le w$. This includes the small-degree case.

Every unmarked cell has a cover by fewer than $2J$ marks
on its two shores, from the endpoints of a maximal matching.
For one such $b$ there are at most $R$ copies of $pb$ and
at most $2B$ physical entries on the other list. The same
count holds with $q$ fixed. Paying $R$ once more for $F$
and using $O(D_pD_a/B^2)$ cells gives total weighted cost
$$
       O(JR^2 Iw^2/B).
$$
For $J=1$ these cells are empty. This calculation uses both
internal vertex weights and does not replace $g_x$ by the
degree of a surviving subgraph. Divide by $w^6$ to prove (2).


## 4. Consequences on actual sites [PROOF]

We may ensure $\max D_x\le n^{2/5}$ on the remaining
endpoints at additional cost $o(I)$. Indeed first use the
$\sqrt n$ deletion in [connector codegrees, §2](quadrangle-connector-codegrees.md),
then its bound $\sum D_x^2\ll IH$ on remaining endpoints,
$H=n^{2/3}w^{-5/6}\le n^{7/18}$. The further cost is at most
$O(IH/n^{2/5})$. The old values of $D_x$ stay frozen.

Choose
$$
      B=\lceil (JRw/M_r)^{1/2}\rceil,\qquad M_r\le n^{1/90}.
$$
This satisfies (1) for large $n$ since $Rw\gg n^{4/9}$.
Balancing the two terms in (2) gives
$$
 \boxed{ \frac{Y}{w^6}
    \ll A/k + (J M_r/k^3)^{1/2}. }                          \tag{3}
$$
In the regime $J=1$, instead use $B=\lceil 4n^{1/5}\rceil$
to get
$$
 \boxed{ \frac{Y}{w^6}
    \ll A/k + M_r n^{-1/45} k^{-14/9}. }                     \tag{4}
$$
The second bound permits $r=\lfloor(\log_2 n)/800\rfloor$,
as $M_r\le n^{1/90}$ eventually. The first permits
$r=\lfloor(\log_2 k)/160\rfloor$, $J=\lfloor k^2\rfloor$,
since $k\ll n^{1/11}$ and $M_r\le k^{1/2}$ eventually.
In fact in the latter choice $M_r\le k^{1/12}$ eventually,
so $M_r\le n^{1/90}$ as well. Choose $A=\sqrt k$.
Both costs are $o(w^6)$, and each requires $o(I)$ deletions.
For the smaller $r$ the bound is $O(w^6 k^{-1/4})$.
The two preparations can be performed at once by union.

On surviving certified roots in parts as in cyclic fans,
$Q_0^2\ll w^6Y$ gives negligible original cost for either
obstruction too. For a lower bound with the original weight
one must keep the original density argument, for example
doing these gap deletions before the recount of
[induced extensions, §5](quadrangle-induced-trees.md).
For the crossed lower bound with the four factors use any
fixed dense restriction after the deletions and
[the path charge, §3](quadrangle-path-charge.md).

There is a simultaneous form. Start with $\gg w^6$ crossed
weight with the [site-order extensions](quadrangle-site-order.md)
and retain only events with one chosen crossing pair of
opposite supports. Repeatedly remove all events at an anchor
failing either grid test in its current projection. For each
test and role collect the events removed by it, grouped by the
anchor that incurred the loss. At a given anchor they were
all removed in a single batch and form a grid-free family.
Use (3) and (4) once each per role. At termination $\gg w^6$
weight remains and both grids exist at **every active side**.
In particular the opposite gap crosses the anchor at the two
roles of the chosen crossing pair. All entries use the current
surviving events. The extensions are frozen witnesses in the
original prepared pool, not asserted to lie in the final set.

For the matching grid one may even select
$\lfloor J/(100r^2)\rfloor$ events per cell with all $b,q$
distinct across the entire selection, and with distinct $D,E,F$
throughout, at a crossing anchor. Indeed first get $J/3$
disjoint pairs per cell as above. Each forbidden mark removes
at most one pair. A specified old support can be used at most
twice at each connector and on at most two physical opposite
gaps at the anchor. Hence each previously selected event
blocks at most $2+3\cdot6=20$ candidates in a given cell.
The greedy choice works with the stated constant. No
nonincidence between previously unrelated events is claimed.

## 5. Direct original upper bound with ties refined [PROOF]

An alternative formulation pays no exceptional site cost
at all, by specifying a finer order when sites coincide.
Use the deletion and moment estimates of
[connector codegrees, §2](quadrangle-connector-codegrees.md)
with $R=\lceil A n^{1/3}w^{-2/3}\rceil$, $A\ge1$.
This section needs no partition. Partition the adjacent
physical lists arbitrarily into classes of at most $T$
copies and order the classes arbitrarily. This allows
ordering by second site with large ties split into packets,
or using one class per mark $b$ or $q$ and an arbitrary
order of these marks when $T=R$. For the latter one can
order the marks by the second site of a representative.

If at each anchor the occupied class pairs avoid the
$r$ by $r$ all-ones interval minor, then
$$
 \boxed{ Q_0\ll M_r T R I H
        \ll M_r T A n^2/\sqrt w . }                          \tag{5}
$$
Indeed, sample uniformly and independently one entry in
each class padded by dummy copies to size $T$, and discard
empty classes in the sampled graph. Its ordered matrix
still avoids the minor. By Fox the expected number of
edges is at most $M_r(D_p+D_a)/T$. Each physical projected
pair has selection probability $1/T^2$, hence there are
at most $M_r T(D_p+D_a)$ pairs. Use $R$ choices of $F$,
bound each certified weight by one and sum $D_p+D_a$ over
anchors by the moment estimate. This proves (5).

For $T=R$ the cost is $O(M_r A^2 n^{35/18} k^{-7/18})$.
In particular with $A=\max(1,\log\log n)$ and
$r=\lfloor(\log_2 n)/800\rfloor$, it is $o(n^2)$
after $o(I)$ deletions. This is a direct upper bound in
the original measure for this class of projections. It
does not identify the refined order with a strict order
of geometrically coincident sites.

## 6. Limitation

An interval minor can have just isolated entries in most
cells. Even the matching enhancement does not turn a grid
of occupied intervals into a complete bipartite graph on
individual connectors. Nothing above rules out grids on
many different original gaps on the same long supporting
circle. Bounding that reuse is still needed for a global
upper bound.
