# Rank four. Switching, residual distances and the scale of a possible obstruction

Local manuscript for [the dense incidence node](next-dense-low-codegree.md).
Here $P$ consists of $m$ planar points and $\mathcal C$ consists of $c$
distinct genuine circles, with $I$ selected incidences. Use $m,c\le n$
and $L=\max(1,\log\log n)$.

## 1. Exact scope of the planar reduction [PROOF]

In the rank-four rectangle one shore lies in a plane or sphere. Intersect
with the opposite unit spheres. Empty and one-point intersections cost
at most $c$ incidences if $c$ counts the opposite vertices before
pruning. At most one opposite unit sphere equals the carrier, costing
at most $m$. A degenerate carrier of radius zero supports at most one
point. A genuine intersection circle has at most two possible unit-sphere
centers, by its axis and radius. Retain the representative with most
selected incidences for each circle. A spherical carrier can be projected
stereographically from a point outside the finite union of circles and
marked points. This preserves the cyclic adjacencies up to reversal.
These operations preserve the selected row restrictions in either
orientation, with at most a factor two and an additive $O(n)$ in recovery.

Conversely **any** finite set of distinct ordinary planar circles with
selected point incidences admits the unit lift of
[§3 of the construction](rank-four-repeated-chords.md). In the
circle-row orientation the codegree hypothesis is automatic for $d\ge1$.
In particular, for $m\le c$ and $d/2\le |N(C)|\le d$ on every circle,
the lift has $nd/e\le4$ with $n=m+c$. The node would imply
$I=O(c^{4/3}\max(1,\log\log c))$ for every such family. Thus this
orientation already includes a regularized planar incidence problem.

## 2. Switching lemma [PROOF]

Draw the cyclic gaps on circles with at least three selected points.
This gives a multigraph $G$ on $P$ with $I_0\ge I-2c$ edges counted
with multiplicity. Fix integers $r,K\ge1$. There is a set of at most

$$
 O\big(r[K m+K^{1/3}(mc)^{2/3}]\big)
$$

gap copies whose removal leaves a multigraph $H$ such that the number
$S_r(H)$ of **distinct unordered pairs of different vertices** at
graph distance at most $r$ satisfies

$$
 S_r(H)\ll m+K^{-2/3}(mc)^{2/3}. \tag{1}
$$

More precisely the removed gaps are partitioned into $F$ edge-disjoint
paths of length at most $r$, with pair multiplicity at most $K$ and
$K S_r(H)\le F$. This allows switching circles at any marked vertex.

**Drawing.** Any collection of edge-disjoint such paths with distinct
endpoints on each path can be drawn with $O(c^2)$ crossings in total,
independently of path length. Take small disjoint disks around all
vertices and all intersections of different circles. Outside them
the used portions are disjoint. At a disk traversed by $j$ circles,
there are at most $2j$ incoming ports. Connect specified pairs by
chords and terminal ports to the vertex, moving switches off the
vertex. One may perturb port positions in disjoint boundary intervals
in their cyclic order to avoid collinearities with the vertex and
unintended triple intersections. This costs $O(j^2)$ crossings when
$j\ge2$ and none when $j\le1$. This treatment also routes a gap past
a point omitted by its own circle. The sum of $\binom j2$ is at
most $2\binom c2$. Erase any self-intersections from individual walks
without increasing crossings. The multigraph crossing calculation in
[the plan](next-dense-low-codegree.md) now gives

$$
 F\ll K m+K^{1/3}(mc)^{2/3}. \tag{2}
$$

**Packing.** Greedily choose a path of length in $[1,r]$ in the
unused gaps whose endpoint pair has been chosen fewer than $K$ times,
and consume its gaps. At termination each pair counted by $S_r(H)$
is saturated. This proves the claimed inequalities. No random choice
of a path or independence across circles is needed.

**Excess consequence.** If $I/(n^{4/3}L)\to\infty$ then for
$K=\lceil L^3\rceil$ and every fixed $r$, (2) is $o(I)$.
The residual graph keeps $I-o(I)$ gaps and satisfies
$S_r(H)=o(I/L^3)$. This also holds with $r\to\infty$ as long as
$r n^{4/3}L=o(I)$. Hence proving a robust lower bound of order
$I/L^3$ for such a distance support in the **excess range** would
suffice. This is a necessary structure theorem, not such a lower bound.

## 3. A local necessary condition [PROOF]

At a vertex $p$ let $a_p$ count the circles whose two incident gaps at
$p$ survive. Then $\sum_p a_p\ge I_0-2rF$. Two surviving neighbors
on the same circle are different. No pair of neighbors can be obtained
twice at $p$ because three distinct points determine at most one circle.
Thus $a_p\le\binom{|N_H(p)|}2$. There is also a longer version.
Let $a_p(s)$ count marked circles at $p$ with at least $2s+1$ marks
on which all $s$ gaps on both sides survive. For $1\le s\le r$,

$$
 \sum_p a_p(s)\ge I-2sc-2srF .
$$

Indeed a deleted gap destroys at most $2s$ such runs. Invert in a
circle centered at $p$. These $a_p(s)$ circles become distinct lines
with at least $2s$ points each from the inverted punctured graph ball
of size $b_p=|B_H(p,s)\setminus\{p\}|$. Joining consecutive points
on the lines gives a simple graph with at least $(2s-1)a_p(s)$
edges and at most $\binom{a_p(s)}2$ crossings. The simple crossing
inequality therefore gives

$$
 b_p\gg\min\{s a_p(s),s^{3/2}\sqrt{a_p(s)}\},
 \qquad \sum_p b_p=2S_s(H).
$$

For $r=s$ growing with $s^2n^{4/3}L=o(I)$ almost all runs survive
in incidence mass. For roughly regular degree $d$ and $s\ll d$
the local bound is only of order $s^{3/2}\sqrt d$, short of
$d/L^3$ at slowly growing excess.

## 4. Removing imbalanced shores

**Elementary bound [PROOF].** Counting two circles at a point gives
$\sum_p\binom{\deg p}2\le2\binom c2$. Hence
$I\le m+\sqrt{2m}\,c$. In particular $m\ll n^{2/3}L^2$ or
$c\ll n^{5/6}L$ suffices for the target $I\ll n^{4/3}L$.

**Stronger range [LIT + calculation].** The rich-lens theorem and the
point-circle argument of [Ezra, Raz, Sharir and Zahl, Theorem 1 and
§5.1](https://arxiv.org/pdf/2012.04204) give, with a harmless enlarged
logarithm and integer threshold $k\ge2$,

$$
 I\ll m k+(mc)^{2/3}k^{1/3}
        +c+c^{3/2}\log(2c)k^{-3/2}.
$$

For this citation one can first restore all incidences on the same
point and circle sets. The low-codegree assumption is unnecessary.
Discard at most two gaps per circle to keep only arcs strictly shorter
than a semicircle and charge small circles separately. Heavy pairs
give nonoverlapping lenses, and (2) bounds the remaining edges.
Take $T=n^{4/3}L$ and
$k=\lceil 2+c(\log(2n)/T)^{2/3}\rceil$.
The linear terms and the lens term are $O(T)$ since $m,c\le n$.
The middle term is $O(T)$ provided

$$
 m^6 c^9 \log^2(2n)\ll T^{11}.
$$

In particular, either one of

$$
 m\ll n^{17/18}L^{11/6}/\log^{1/3}(2n),\qquad
 c\ll n^{26/27}L^{11/9}/\log^{2/9}(2n)
$$

suffices. For $m=c=n$ the displayed incidence bound optimized at
$k\asymp n^{1/11}\log^{6/11}(2n)$ gives only
$O(n^{15/11}\log^{2/11}(2n))$.

## 5. What the tests distinguish

* [Repeated chords](rank-four-repeated-chords.md) give balanced
  examples with both codegree bounds where all bounded-cost single-circle
  arc selections fail. A two-gap switch produces a simple graph of
  asymptotically half the incidence count there.
* [Translated lattice circles](rank-four-lattice-paths.md) obstruct
  even switched paths of bounded average length without a size
  condition. The elementary estimate above already handles those
  examples. Neither construction concerns the excess range.
