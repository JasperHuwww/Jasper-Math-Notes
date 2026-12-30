# A distributed family of actual full-rank crossings

Local manuscript. Use the new sublists and the raw crossing
necessity of [short matching, §6](quadrangle-short-matching.md).
The capacity argument and minimum-degree test below incorporate
suggestions from the independent audit of the strip inequality.

## 1. Simultaneous pruning [PROOF]

An event is an ordered choice of four distinct marks and four actual
gap copies $ap,bq,aq,bp$ in the strip roles. The indicated pair
$ap,bq$ crosses once transversely in the gap interiors. Require the
actual cyclic eight zeros, noncyclic marks and rank four. Include
both tag types. A physical gap has no orientation or assigned position.
Give a new event capacity $g_p g_q$, where $g_x=\min(1,w/d_x)$
on the positive degrees of the new graph. Freeze $g_x$ before
any subsequent deletions. The crossing necessity holds with these
capacities. Indeed in §6 of the short-matching note use arc
weights $\sqrt{g_p}$ in the column role. The lower bound
$\sum g_p N_p^2\gg Iw$ follows by Cauchy since
$\sum_{p:d_p>0}g_p^{-1}\le3n$. All absolute errors decrease,
and for fixed crossing copies the full-rank fraction is unchanged.
Thus there are constants $c_0,\delta>0$ such that deleting
any $\le\delta I$ physical gaps leaves total event capacity
at least $c_0w^6$.

There is a choice of weights in $[0,1]$ supported on those events
with total mass $\Theta(w^6)$ and, for an absolute $c>0$,
$$
 \lambda=w^5/n,\quad h=w^6/n^2,
$$
satisfying the following simultaneous bounds.

* Each physical gap has total load at most $\lambda$.
* For each used gap in each active role (including orientation)
  its load in that role is at least $c\lambda$.
* Every used ordered crossing pair has load at least $ch$.
* Every used ordered adjacent pair of copies meeting at $x$,
  with the two roles fixed, has load at least $c\lambda/d_x$.
  Here $d_x$ is its degree in the **new** multigraph before this
  pruning, with $d_x\le2H$ and $\sum d_x\le2I$.

To prove this, process each event once, accepting up to its capacity
without exceeding load $\lambda$ at any of its four physical copies.
If $\delta I$ or more gaps saturate, total accepted mass is at
least $\delta I\lambda/4$. Otherwise discard all saturated gaps
for the counting argument only. All events avoiding them were fully
accepted, since loads never decrease during this procedure.
Robustness gives the other lower bound $c_0w^6$. The upper bound
follows from the capacity sum.

Now iteratively delete the events of any nonempty role class,
crossing pair or adjacent pair below its displayed threshold.
Each index can vanish only once. There are at most $8I$ oriented
role classes, at most $32n^2$ ordered crossing pairs by the circle
intersection budget, and at most $8d_x^2$ ordered adjacent copy
classes at $x$ with roles. The total lost weight is at most
$$
 8cI\lambda+32cn^2h+8c\lambda\sum_x d_x\le56c w^6.
$$
Choose $c$ small in terms of $c_0,\delta$. All tests now hold.
This is a finite packing of a new witness family. It does not change
$U/W_{ab}$ in any previously weighted upper estimate.

## 2. Consequences at a fixed crossing gap [PROOF]

Fix an active oriented crossing copy $e=ap$ in its role. Form the
bipartite graph on $b$ adjacent to $p$ and $q$ adjacent to $a$,
joining $b,q$ if a copy $f=bq$ crosses $e$ in a surviving event.
For any nonisolated $b$ choose a participating copy $bp$ and apply
the adjacent-pair test at $p$. Each fixed $q$ allows at most
$R_*^2$ choices of $f,aq$, each of weight at most $g_p$.
Similarly fix $aq$ and vary $b$.
Consequently the minimum degrees on the nonisolated vertices are
at least
$$
 \frac{c\lambda}{g_p d_p R_*^2}\quad\text{and}\quad
 \frac{c\lambda}{d_a R_*^2},
$$
respectively. These are $\gg n^{1/9}\ell^{-8/3}$ and
$\gg n^{1/18}\ell^{-11/3}$, by $g_pd_p\le w$ and the cutoffs
in the short-matching note. In particular these are
distinct neighboring marks, not copies. Also each $e$ has at least
$c\lambda/R_*^2\gg n^{4/9}\ell^{-8/3}$ distinct crossing copies
in this role, since only the two completion multiplicities remain
after $e,f$ are fixed. They use $\gg\lambda/R_*^2$ distinct
supporting circles since each such circle meets the support of
$e$ at most twice. For every active $e,f$ the product of the
two completion multiplicities is $\ge ch$.

## 3. Excluding concentrated sets of circles [PROOF]

For each mark $x$, let $S_x$ be any set of at most $s$ circles.
Delete events with an adjacent pair at $x$ whose two copies
are on members of $S_x$. At most $O(s^2)$ adjacent pairs occur
there. A more useful bound follows by charging the individual
gap capacities. The total weight of events using even one
incidence $(x,G)$ with $G\in S_x$ is $O(ns\lambda)$, which is
$o(w^6)$ for $s=o(w)$. The same statement holds if on each
supporting circle one specifies $o(w)$ exceptional marks uniformly.
The capacity test also permits deletion of any $o(I)$ physical
copies independent of role. The lower thresholds can then be
restored by repeating the low-load pruning with a smaller constant.

## 4. Remaining issue

A crossing budget of $O(n^2)$ still permits $\Theta(w^6)$ accepted
mass if a typical active pair supports many completions. The
estimates here force many nearby alternatives simultaneously but
do not establish the necessary upper bound for genuine long lists.
