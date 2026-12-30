# Crossing locations after accounting for the endpoint of the opposite gap

This continues [two orders §9](quadrangle-two-orders.md) in
the four-factor measure $Y$. It gives a positive power of $n$
distinct crossing locations in **each cell** of a grid of
size $\gg \log n$, including the regime $k=n^{o(1)}$.
The key is to count the joint occurrences of an original
endpoint and an interior location on the same gap.

## 1. Setting and result

Use $I=nw$, $k=w^3/n\longrightarrow\infty$,
$w=n^{1/3}k^{1/3}$, $k\ll n^{1/11}$,
$R\asymp n^{1/9}k^{-2/9}$ and $g_xD_x\le w$ with
$\sum D_x\le2I$. All current multiplicities are at most $R$.
Begin with [the preparation of two orders](quadrangle-two-orders.md)
and any fixed positive density restriction as in
[the path charge](quadrangle-path-charge.md). The root
$ap,bq$ on $C,F$ has a single transverse crossing $z$ of
the two actual open gaps, with connectors $pb,aq$ on $D,E$.
We work with one prescribed ordering of the crossing roles,
or a bounded number of such orderings. At anchor $ap$
the cell coordinates are the second sites of $D,E$ on
$C$ in their two genuine cyclic orders. No tied site may
be split.

Fix $0<\eta<1/90$. After preliminary deletions of $o(I)$
gaps and deletion of events of $o(w^6)$ four-factor weight,
every active crossing anchor has a grid of size
$\lfloor\eta(\log_2 n)/32\rfloor$ with at least
$$
 \boxed{ \left\lfloor n^{-4\eta}
             \max\{n^{1/18} k^{44/9},k^7\}\right\rfloor }       \tag{1}
$$
different actual locations $z$ on its open gap in each cell.
In (1) a location is a point in the plane, counted once
regardless of all support choices. For instance $\eta=1/400$
gives more than $n^{1/23}$ for large $n$. The threshold (1)
is simultaneous with at least
$\lfloor n^{2/9-4\eta}k^{41/9}\rfloor$ different opposite
physical gaps per cell. The stronger cover formulation is
given below. The same proof gives an upper bound $o(w^6)$
for any family failing the grid test at its assigned crossing
anchors. It does not bound the weight of the family passing
the test.

## 2. Two richness cutoffs [PROOF]

Write $d_z$ for the number of original supports through
the point $z$. Before the crossed recount erase every gap
with an interior point of $d_z\ge n^{2/5}$ as in
[two orders §9](quadrangle-two-orders.md). This uses
the rich-point estimate derived there from [JJMT,
Corollary 1.12](https://arxiv.org/pdf/2411.07188#page=4).
One can also erase endpoints with $D_x>n^{2/5}$ by
[order grid §4](quadrangle-order-grid.md). Take
$$
 T=n^{2/9+\eta} k^{-22/9},\qquad
 t=n^\eta\max(1,n^{1/18}k^{-19/9}).
$$
Here $T\gg n^\eta$ and $T\le n^{1/4}$ eventually. By
the same dyadic computation the number of support pairs
at locations with $T\le d_z<n^{2/5}$ is
$O(n^{7/5}+n^2/T+n^{9/5}T^{-1/5})=O(n^2/T)$.
The total mass of events crossing at these locations is
at most $O(n^2R^2/T)=O(w^6 n^{-\eta})$.

For a fixed endpoint $b$, let $d_b(z)$ count distinct
supports with a current gap incident to $b$ containing $z$
in its interior. Invert about $b$. Such supports belong
to a family of at most $D_b$ distinct lines. The inverse
of $z$ lies on at least $d_b(z)$ of them. The inversion
is injective on the relevant points and each support
contributes at most one gap with this interior point.
The point-line count from [two orders §3](quadrangle-two-orders.md)
gives
$$
          \sum_{z:\ d_b(z)\ge t} d_b(z)
               \ll D_b + D_b^2/t^2.                         \tag{2}
$$
Indeed, for degrees from $t$ to $\sqrt{2D_b}$, dyadic
summation of the $O(D_b^2/u^3)$ bound gives $O(D_b^2/t^2)$.
At larger degrees the elementary rich-point incidence
count of [order grid §2](quadrangle-order-grid.md) gives
$O(D_b)$ without a logarithm. When the family of lines
is smaller than $D_b$, one can use its actual size in both
arguments.

Remove events with $d_b(z)\ge t$. For each occurrence in
(2) the opposite gap on $F$ is specified. There are at most
$T$ choices of the other crossing support, each fixing the
gap on $C$ up to orientation. The connectors then have
at most $R^2$ choices. Keep $g_b$ even while dropping the
other three weights. The cost is
$$
 O\left(R^2T\sum_b g_b(D_b+D_b^2/t^2)\right)
       \ll R^2 T I (1+w/t^2) = O(w^6 n^{-\eta}).             \tag{3}
$$
For the last equality use
$$
 \frac{R^2 T I}{w^6}\ll n^{-2/9+\eta} k^{-41/9},\qquad
 \frac{R^2 T Iw}{w^6}\ll n^{1/9+\eta} k^{-38/9}.
$$
Apply the deletion at each of the four possible endpoints.
No independence between the two richness tests is used.
The bound at $b$ is on other supports at the specified
**crossing** location, not the second site at which a
connector meets $C$.

## 3. Cost per location in a block of the two orders [PROOF]

Use the site blocks of [order grid §§2–3](quadrangle-order-grid.md)
with
$$
 A=\sqrt k,\quad B=\lceil n^{2/9-\eta} k^{14/9}\rceil,\quad
 r=\lfloor\eta(\log_2 n)/32\rfloor,\quad M=3r\,2^{8r}.
$$
Then $B^2\gg n^{2/5}$ with a strict power margin and
$M\le n^{\eta/2}$ eventually. Within a block pair of at most
$2B$ entries per shore, a given $z$ costs at most
$$
                   O\big(\min(TR^2,\ BtR)\big).             \tag{4}
$$
The first bound uses all opposite supports through $z$.
For the second, first choose the actual connector $pb$ in
the first block, fixing $b$. By (2)–(3) among the remaining
events at most $t$ opposite supports can supply the interior
crossing there on a gap incident to $b$. Each fixes its
other endpoint $q$. Use at most $R$ choices of $aq$.
In particular the number of choices of $b$ is not multiplied
into this bound again.

Let $J_z$ be (1) and $J_F=\lfloor n^{2/9-4\eta}k^{41/9}\rfloor$.
Mark a block cell if no joint cover of its events by at most
$J_z$ locations and at most $J_F$ physical opposite gaps
exists. Either coordinate of an event suffices to cover
it. This condition is preserved on enlarging cells.
If the resulting projection has no all-marked $r$ by $r$
interval minor, use [Fox, Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
as in the order-grid argument. This includes the small
endpoint-degree case by its trivial estimate. At unmarked
cells pay (4) and $O(R^2)$ per opposite gap. With
$O(D_aD_p/B^2)$ cells per remaining anchor, the normalized
cost, in addition to (3) and the $d_z$ deletion, is
$$
 O\left(\frac{A}{k}+\frac{MRB}{wk}
       +\frac{J_F R^2}{B^2 k}
       +\frac{J_z\min(TR^2,BtR)}{B^2 k}\right)
   \ll k^{-1/2}+n^{-\eta/2}.                                \tag{5}
$$
To check the last term, $k\le n^{1/38}$ is precisely the
range in which $n^{1/18}k^{44/9}\ge k^7$. There
$t=n^{\eta+1/18}k^{-19/9}$ and
$J_z tR/(Bk)\ll n^{-2\eta}$. For larger $k$ use
$J_zTR^2/(B^2k)\ll n^{-\eta}$. The term with $J_F$ is
$O(n^{-2\eta})$.

As before, when a current crossing anchor fails this grid
test, remove its events in the tested role. The aggregate
removed projection at each anchor is grid-free since it is
removed in one batch. Thus (5) holds through all iterations.
One can interleave the tests of the previous notes.
In the surviving grid every cell retains more than $J_z$
locations even after excluding $J_F$ arbitrary opposite
gaps, and conversely. Every prescribed location gives at
most one open gap per opposite support. Each support also
meets $C$ at most twice. In particular for large $n$ one
can choose $\lfloor J_z/(4r^2)\rfloor$ events per cell with
all crossing locations and all opposite supports different
across the entire grid, by avoiding the previously chosen
locations and both possible locations on each used support.


## 4. Many separated crossing intervals at once [PROOF]

One can force grids in a power of $n$ disjoint subintervals
of the very same physical anchor gap. No lower bound on
Euclidean length is asserted. Take
$$
 \eta=1/144,\quad s=\lfloor n^\eta\rfloor,\quad
 r=\lfloor(\log_2 n)/1280\rfloor,\quad
 B=\lceil n^{2/9-3\eta}k^{14/9}\rceil,\quad
 J_z=\lfloor n^{2\eta}k^{25/9}\rfloor,\quad
 J_F=\lfloor n^{1/6}k^{41/9}\rfloor .
$$
Here $M\le n^\eta$ eventually and $B^2\gg n^{29/72}$
so the site argument applies at degree $n^{2/5}$.
Take $T,t$ as in §2. Use the same joint no-cover test
at these new budgets.

At each anchor allow any decomposition of the assigned
events into at most $2s$ subfamilies with no grid of this
type in any subfamily. In particular the decomposition may
be selected after examining all events at that anchor.
The bounds on the two richness cutoffs and the exceptional
second sites are paid only once, as these deletions do not
depend on the decomposition. On the other events sum §3
over the $2s$ subfamilies by giving them arbitrary numbers
at each anchor. The three terms from the block argument are
$$
 \frac{s MRB}{wk}\ll n^{-\eta},\qquad
 \frac{s J_F R^2}{B^2 k}\ll n^{7\eta-1/18}=n^{-\eta},
 \qquad
 \frac{s J_z tR}{Bk}\ll n^{7\eta-1/18}=n^{-\eta}.            \tag{6}
$$
In the last inequality simply use $t\le n^{1/18+\eta}$.
Thus the total four-factor cost of the assigned events is
$O(w^6(A/k+n^{-\eta}))$, with $O(I/A)$ large-site gap
deletions as in order grid §2. For $A=\sqrt k$ this is
negligible. This statement includes failure at an anchor
in the following iterative restriction. Whenever such a
decomposition exists there, erase its current events in
that role. Those events vanish in one batch, so use (6)
just once over all such batches. Hence every surviving
active anchor resists **all** such decompositions.

In the actual linear order of the crossing locations on
the open gap, repeatedly take the shortest remaining initial
segment carrying a grid. Stop if none exists. Each such
segment is a union of a grid-free prefix and its last
location, which by itself cannot pass the no-cover test.
The final remainder is grid-free as well. Fewer than $s$
segments would give a decomposition into at most $2s$
grid-free subfamilies, which is impossible at a surviving
anchor. This proves the claimed separation. Every one of
the $s$ disjoint intervals has its own $r$ by $r$ grid
with more than $J_z$ locations per cell even after excluding
$J_F$ opposite physical gaps. The two site partitions
can differ from interval to interval.

As a result a crossed family of four-factor mass $\gg w^6$
can be pruned to one of the same order with this property
at **both** crossing gaps of every event. Use the inherited
density lower bound on physical gaps after the preliminary
deletions. The statement can be imposed simultaneously with
(1) by using both sets of preliminary deletions and both
pruning rules. The two grids need not coincide.

## 5. Original weight in the small-excess regime [PROOF]

Here the grid-free class meets the original target after
$o(I)$ gap deletions. Suppose that $k\le n^{1/576}$ and
each of the two opposite crossing roles in a family of
certified events admits the decompositions of §4. In
particular this includes the case of fewer than $s$ disjoint
crossing intervals with the indicated grids at each anchor.
Then the surviving original weight is
$$
                      \boxed{Q_0\ll n^2 L^2 .}              \tag{7}
$$
This is an upper bound on the specified crossed subfamily
only. No crossed lower bound in $Q_0$ is needed.

Use $A=L=\max(1,\log\log n)$ both for the large-site
deletion and for the lens cap, now
$R\asymp L n^{1/9} k^{-2/9}$. The latter costs $o(I)$ by
[connector codegrees §2](quadrangle-connector-codegrees.md).
Use [the separator §7](quadrangle-planar-partition.md)
with budget $L^2n/w^2$ to lose $O(I/L)$ further gaps and
obtain
$$
          \sum_i \left(\sum_{x\in i}1/g_x\right)^2
                  \ll L^2 n^2/w^2
$$
on the nonsingleton parts, since $D_x$ is bounded by twice
the selected degree. Thus [cyclic fans (4)](quadrangle-cyclic-fans.md)
gives $Q_0(\mathcal F)^2\ll L^2 w^6 Y(\mathcal F)$
on every remaining subfamily, using the original denominators.

Pay for two exceptional vertices directly by
[two orders §2](quadrangle-two-orders.md), at $O(n^2L^2)$
cost. Use its large-site threshold $\max(2,\lceil\sqrt{2m}\rceil)$
at each endpoint with $m$ active lines. On each other event
assign the crossing gap with no exceptional endpoint, possible
since the two crossing gaps are opposite. For this anchor
all relevant site classes have $O(n^{1/5})<B$ copies for
large $n$. Therefore no $A/k$ term is needed in (6). Keep
the same $T,t,B$ and level budgets. With the new $R$,
(3), the global location cutoff and (6) cost at most
$O(L^2 w^6 n^{-\eta})$ in $Y$. By the comparison their
$Q_0$ cost is
$$
             O(L^2 n^2 k^2 n^{-1/288})=O(L^2 n^2).
$$
This proves (7). The same charge applies to unions of
batches of grid-free decompositions at assigned anchors
with no exceptional endpoint, provided each anchor in a
fixed role is used for at most one batch.
