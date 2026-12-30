# A pencil tested by the order on a remote circle

Local manuscript. Use the genuine short gaps and the single
transverse crossing sum of [the strip estimate](quadrangle-strip.md).
The tests below can also use entire original cyclic lists, including
deleted positions, or an auxiliary circle that is not a support.

## 1. Two points of the reference circle suffice [PROOF]

Fix distinct points $x,y$ and an ordinary reference circle $G$.
For each circle $D$ through $x,y$, $D\ne G$, with two distinct
intersection points on $G$, choose **one of the two closed arcs**
of $G$ between them. There exists a set of at most two points
on $G$ meeting every chosen arc, provided the common pair
$\{x,y\}\subset G$ is excluded. In that exceptional case every
intersection pair is just $\{x,y\}$ and the piercing assertion
itself still holds. The multiplicity implication below then fails.

If $x$ or $y$ belongs to $G$, use that point. Otherwise invert
about $x$. The pencil becomes lines through the image $v$ of $y$
and $G$ becomes a circle $G'$. If $v$ is inside $G'$, choose any
diameter through $v$ (a line through the center and $v$). Its
two endpoints on $G'$ lie on opposite sides of every other
secant through $v$, and work also for the diameter itself.
If $v$ is outside, take the two points of tangency from $v$.
The two tangent rays bound the cone of rays meeting the disk.
Each proper secant ray is strictly between them. Thus the
points of tangency lie on opposite sides of the secant line.
Pull back the two points. This includes the case where the
inversion takes one selected arc to a major arc.

If $\{x,y\}\not\subset G$, two different circles in the pencil
cannot give the same unordered intersection pair. Indeed there
would be at least three common points. Moreover their intersection
pairs are disjoint except possibly at $x,y$. The following
consequences use this injectivity.

* If the intersection pairs are consecutive in a fixed cyclic
  list on $G$ of at least three marks, and neither $x$ nor $y$
  is on $G$, there are at most two such $D$. At a piercing point
  two closed consecutive arcs could meet only at a shared
  endpoint, which cannot occur. If one of $x,y$ belongs to $G$,
  just use its two neighbors.
* The same bound holds when both belong to $G$ **after excluding
  the pair $\{x,y\}$ from the list test**, since then no other
  pair is possible. The exclusion of this one pair throughout is
  essential. A single shared chord may have unbounded multiplicity.
* At cyclic distance at most $s$ along the list, with $s\ge1$
  an integer, the bound is $2s$ after the same exclusion.
  If one of $x,y$ is on $G$, count the $2s$ possible neighbors.
  Otherwise choose an arc of at most $s$ gaps for each pair,
  breaking ties arbitrarily. For each piercing point, the first
  endpoints in positive orientation of arcs through it have at
  most $s$ possible positions if it is not a mark. At a mark the
  range of possible first positions has size $s+1$, but the
  earliest and latest choices would share that mark, so at most
  $s$ occur. For $s$ at least half the list size the conclusion
  also follows from disjoint endpoints.

More generally if a collection of closed arcs of $G$ has depth
at most $s$ at every point (counting repetitions), the number
of distinct $D$ passing the corresponding intersection-pair test
is at most $2s$, after excluding the base pair. The argument
applies to a straight reference line as a circle on the Riemann
sphere, with its point at infinity. With $x$ off the line the
same inversion gives an ordinary circle. If a base point is
on the line one can use it directly.

## 2. A subfamily with bounded pair multiplicity [PROOF]

Fix $G$ with a list. Let $\mathcal D_G(s)$ consist of original
supports other than $G$ with two intersections on this list
at cyclic distance at most $s$. These need not be adjacent or
even selected on the supports being tested. For any $m$ marked
points and any $c$ members of $\mathcal D_G(s)$ the total number
of geometric incidences is
$$
 O\big(sm+s^{1/3}(mc)^{2/3}+c\big). \tag{1}
$$
Remove the at most two points on $G$ per support, draw the
consecutive gaps of the other points on each support with at
least three, and use §1. Every endpoint pair has multiplicity
at most $2s$. The crossing count is $O(c^2)$ as in
[the switching argument](rank-four-switching.md). The cost of
discarding short lists is $O(c)$. This proves (1).

In fact fix any reference lists $G_j$ and bounds $s_j$.
For $S=\sum_j s_j$ the union family has incidence count
$$
 O\big(Sm+S^{1/3}(mc)^{2/3}+c\big) \tag{2}
$$
for $S\ge1$, with $c$ the number of **distinct** tested supports.
Assign each support to just one reference. On that support remove
the two marks on the assigned reference only. For each endpoint
pair the contribution of the supports assigned to reference $j$
is at most $2s_j$, since both endpoints are off that reference.
Use a single drawing after these deletions. The linear cost
does not depend on the number of reference lists.

Thus no choice of references of total range $O(L^3)$ can
account for a fixed fraction of excess incidences. Quantitatively,
capturing a fixed fraction forces $S\gg w^3/n$ since $w^2=o(n)$.
For the original weighted events a support subfamily as in (2)
with $S=o(w^3/n)$ can be excluded in every position at a cost
$o(w^6)$ by the original load bound. This uses a globally fixed
family of references.

## 3. References depending on the crossing [PROOF]

Fix the crossing copies $e=ap$ on $C$ and $f=bq$ on $F$, and
their tag choices in the raw sum $Y_1$. Require the completing
circle $D$ through $b,p$ to meet a reference list in a pair of
cyclic distance at most $s$, excluding the pair $b,p$ itself.
Do the same for $E$ through $a,q$. For each of these two roles
one may take an entire bank of reference lists, with total
ranges $S_D,S_E$ respectively. The banks and ranges can depend
arbitrarily on $e,f$ and the whole input, and are fixed for the
count of completions at that pair. The references in the two
roles may coincide. Using §1 the contribution at this crossing
is bounded by
$$
 \gamma_p\gamma_q
   \min(m^0_{bp},2S_D)\min(m^0_{aq},2S_E).
$$
A supporting circle gives at most one copy for prescribed
endpoints and role in the surviving gap system. In particular
this bound applies when replacing $\gamma$ by the new graph
weights of [the crossing family](quadrangle-crossing-core.md).

There is a sequential version. After choosing $D$, the bank for
$E$ may depend on $D$ too, with $S_E$ replaced by its maximum
over these choices. Hence the raw weight of all such events
with $S_D S_E\le L^6$ uniformly is $O(n^2 L^6)$ by the
ordered crossing-pair count. One can exchange the roles.
This test also works for a single prescribed list with a
bounded-depth collection of arcs in place of its cyclic distances.
In particular the auxiliary references need not already occur
among the four supports.

## 4. A limitation

One cannot choose a new arbitrary reference for each completion
of the very pencil that it is supposed to test. For a circle
with three additional marks, a reference through two of those
marks with that pair consecutive can always be constructed,
even at range one. The sequential bound only allows the second
test to depend on the first choice. A general cover for the two
completion pencils of the required cost remains open.
