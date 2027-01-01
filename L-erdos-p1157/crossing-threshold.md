# One third at the descent threshold

[PROOF, provisional hand proof] This treats growing fibres in [crossing overlap](crossing-overlap.md) at the exceptional density. The only group and operator inputs are the local estimates in [crossing masks §§2–3](crossing-masks.md). All densities of subtables in this note are relative to the **coarse** table, with a negligible additive error on the scale of its ambient square.

## 1. Statement

Put
$$
          a=(3-\sqrt5)/2,\qquad b=1-a,\qquad b^2=a,\quad b^3=1-2a.
$$
Assume the fine table satisfies (H) at all three axes and the fine density above every coarse entry is at least $a-o(1)$ uniformly. The coarse table has a subtable with (H) at all three axes and
$$
                        |D|\ge |M|/3-o(n^2).                       \tag{1}
$$
This constant is sharp in the following sense. For each $\epsilon>0$ there is a sequence of **full** coarse tables with fine (H) on all axes, all fine densities strictly greater than $a$ and tending uniformly to $a$, such that every simultaneous (H) subtable satisfies
$$
                        |D|\le(1/3+\epsilon+o(1))n^2.              \tag{2}
$$
The sequence in (2) may depend on $\epsilon$. In contrast, any fixed uniform gap above $a$ permits retaining at least the integrated fine density by [crossing overlap §2](crossing-overlap.md). For one or two prescribed axes there is no corresponding loss at $a$ by [crossing descent](crossing-descent.md).

## 2. Two choices of subtable

For each incidence put $p_i(t)$ equal to its normalized fine degree. Write $h_i$ for the fraction of $t$ with $p_i(t)\ge\xi$, with $\xi=1/1000$. Thus $h_i\ge d_e-\xi$ and $h_i h_j\ge d_e-2\xi$ for distinct axes of an entry $e$, by pair injectivity. Flag when $h_i\le 13/20$. Since $13/20+a-\xi>1$, every incident pair with at least one unflagged member has overlap bounded below by a positive constant for large orders.

**First choice.** At every vertex sample one independent uniform $t$, and at flagged incidences independently given the samples require success with probability $p'_i(t)=\min(1,2p_i(t)/d_e)$. Keep an entry if all its requirements succeed. At each tested axis the expected normalized count of distinct pairs with overlap at most $\tau$ surviving the tests is $O(\tau)$ for small $\tau$. Indeed both are flagged there and $p'_i\le (4/a)p_i$ for large orders. The corresponding count after testing **only** that axis has variance $O(1/n)$ by independence between its pivots. It dominates the count for the final subtable. Thus [pair overlap (1)](crossing-overlap.md) holds on a choice also attaining the expected total mass up to $o(n^2)$, by the same concentration and diagonal argument as there. Total mass concentration uses independence for entries sharing no vertex.

For an entry with at most two flags the survival probability is at least $d_e$ by [crossing descent (4)](crossing-descent.md). For an entry with three flags it is at least $d_e^{3/2}$. The three flagged fractions at such an entry satisfy
$$
                     h_i\ge (a-2\xi-o(1))/(13/20)>.55.
$$

**Second choice.** Keep just the entries having three flags. The last display gives a uniform positive lower bound on every incident pair overlap, so the second choice also has (H) by [pair overlap (1)](crossing-overlap.md).

Take the larger of the two subtables. Its size bounds any convex combination of their sizes. Give the first weight $w=1/(3a)$ and the second $1-w$. The contribution at an entry with at most two flags is at least $wa-o(1)=1/3-o(1)$. At three flags it is at least $wb^3+1-w-o(1)=1/3-o(1)$. This proves (1). We did not take the union of two (H) subtables.

## 3. Finite conflict graphs for the upper bound

Fix a sufficiently large integer $k$ with $u=\lceil ak\rceil<k/2$. For $j=0,\ldots,k-1$ on the circle $\mathbb R/\mathbb Z$ use half-open arcs $A_j$ starting at $j/k$ of length $a$ and complements $B_j$ of length $b$. At each axis take these types and the whole circle. Two disjoint sets conflict. In particular $A_j$ conflicts with $B_j$. If two length-$u$ cyclic windows on $k$ points are disjoint, the corresponding $A_j$ are disjoint. Thus any independent family accepts at most $u$ of the $A_j$ by the interval count of [crossing masks §5](crossing-masks.md).

Independently on each entry of the base group table choose the following three incidence types.

* With probability $2/3$, choose a uniform axis for a uniform $A_j$ and give the other axes the whole circle.
* With probability $1/3$, use independent uniform $B_j$ at the three axes.

At the three vertices of a fixed base entry let $p_i$ be the fractions of $A$ types accepted by the three independent families assigned there. The fractions of accepted $B$ types are at most $1-p_i$. The expected acceptance is at most
$$
               \frac{2}{9}\sum_i p_i+\frac13\prod_i(1-p_i).
                                                                    \tag{3}
$$
For $0\le p_i\le a$ this is at most $1/3$. It suffices to check corners by separate affinity. With $t$ nonzero coordinates the value is $2at/9+b^t/3$, convex in $t$, and is $1/3$ at $t=0,3$. Allowing $p_i\le u/k$ adds at most $1/k$ by clipping coordinates at $a$ and bounding the increase of the first term. Choose $1/k<\epsilon$. The union bound of [crossing masks §4](crossing-masks.md) makes the actual optimum at most $1/3+\epsilon+o(1)$, since $k$ is fixed. Realize these conflicts by its §§1–3. This already proves the bound for all simultaneous (H) subtables of $M$. The remaining issue is to supply the desired fine tables with growing tags.

## 4. Groups at two sizes

Take groups $U,V$ with orders $m,h$ respectively, minimum nontrivial representation dimensions tending to infinity and $h/m\to b$ from above. For example take direct powers of $\mathrm{SL}_2(\mathbb F_p)$ and $\mathrm{SL}_2(\mathbb F_r)$ for increasing odd primes $p<r$. Their orders before powering are $p(p^2-1),r(r^2-1)$ by choosing the nonzero first column and then solving a linear determinant equation. The latter has a prime divisor $r$ absent from the former, so their logarithm ratio is irrational. Positive integer powers approximate the desired ratio from above to arbitrary accuracy with arbitrarily large orders. Indeed the fractional parts of positive multiples of an irrational are dense by taking a nonzero step within any prescribed distance of an integer by pigeonholing, then its multiples in the direction of that small signed step. This applies also to every tail by translation. The dimension bound is unchanged by powering.

Use $m$ tags at each vertex, equally spaced on the circle. Discretize an $A$ arc by $\lceil am\rceil$ consecutive tags starting at the first one in the arc, and a $B$ arc by $h$ consecutive tags starting similarly. All whole circles use all tags. Every disjoint type pair therefore has $o(m)$ common tags. There are finitely many types. A **recipe** is the ordered triple of base types. On a recipe with an $A$ arc take the group table of $U$ on the tags, restricting the indicated axis to that discretized arc. On a recipe with three $B$ arcs take the group table of $V$ on the three indicated tag sets. In both cases place the table above every corresponding coarse entry. For each recipe and axis choose its labelling independently and uniformly on the full $m$ tags in the first case, and on the corresponding $h$ tags in the second. Use these same labellings at every occurrence of the recipe.

The two fine densities are $\lceil am\rceil/m$ and $(h/m)^2$. Both are strictly above $a$ and converge to $a$. The effect of the $o(m)$ overlap of disjoint types is negligible in the (H) test, as made explicit below.

## 5. Verification with growing tags

At a pivot split the one-step box test by the two recipes of the arms. Unlike [crossing masks §3](crossing-masks.md), we do **not** split by tag values. The finite number of recipe pairs suffices. Terms with conflicting pivot types are supported on $o(m)$ pivot tags, hence have $o(1)$ contribution by boundedness. For compatible types use the relabellings on the group parts from [crossing masks §3](crossing-masks.md) and the tag group coordinates of each recipe. The two endpoints of a given arm always use the same recipe. For each fixed label, restriction to the required base arms is a rectangular restriction. For the $U$ recipe restrictions to the $A$ set can also be dropped, at the endpoint side by box monotonicity and at the pivot side by nonnegativity. The $V$ recipe already uses its full tag group. The resulting matrices are still box-small, because the two endpoint sets on which they are read have relative sizes at least $h/m$ or one. Replacing the ambient normalization by the smaller group's normalization costs only bounded factors.

The group part of the mean rectangular move, including the base and the conflict coordinates but excluding the tags, is within $o(1)$ in operator norm of the independent shift average by [crossing masks (1)](crossing-masks.md). It tensors with the tag move average because the pivot variables are independent. If the two recipes agree, the tag move has the same approximation by the group estimate, with the factor $h/m$ for a tag group of size $h$.

For two distinct recipes, at the pivot each supplies a list of group labels in its random order on the domain of the tag group, padded by nulls on the remaining positions. The tag move is zero if either entry is null. Condition on the first list. The second list is a uniform random permutation on its own domain. Apply [the permutation estimate](permuted-internal-tables.md) to the array indexed by positions of that domain and its possible group labels, using the zero operator at positions null on the first list. Each move permutes an ordered grid of two row coordinates of one group and two column coordinates of the other to the order with the two groups exchanged. The Hermitian dilation acts in dimension at most $2m^4$ and the list has length at least $h$. Thus the error from this first conditional mean is $o(1)$ in operator norm with probability tending to one. Apply the same estimate to this conditional mean as a function of the first list. The unconditional mean is the independent shift average multiplied by the intersection fraction of the two domains in the $m$ positions. There are only boundedly many comparisons at all three orientations. Fix choices passing all of them.

For clarity, the independent shift average acts also between different size groups. On the input rectangle it first projects to the invariants of the two independent simultaneous translations, then applies a fixed move exchanging the two axes. The projection of a box product of vanishing box power is $o(1)$ in $L^2$. The variance argument of [crossing coded §2](crossing-coded.md) uses the column group to vary the column difference, and separately the row group to vary the row difference. It works for different products on the two sides since both minimum dimensions diverge. Thus each compatible pair has vanishing mean box power after dropping the restrictions. Sum the fixed list by the triangle inequality and apply the one-step criterion. This proves fine (H) and completes (2).

## 6. The interval immediately below the threshold

The method gives a sharp curve. For every fixed $1/3<d\le a$ and uniform lower bound $d-o(1)$ on the fine densities, the best guaranteed fraction in (1), with the same quantifiers for sharpness, is
$$
                     V(d)=\frac{d}{d+1-d^{3/2}}.                  \tag{4}
$$
This specializes to $1/3$ at $a$.

For the lower bound choose $c$ with $1-d<c<2d$ and $c<1$. Choose $\xi>0$ small enough that $c+d-\xi>1$ and $(d-2\xi)/c>1/2$. These inequalities have positive margins. Use the proof of §2 with these constants. At most two flags pay at least $d-o(1)$ in the first choice, and three flags pay at least $d^{3/2}-o(1)$ there and one in the second. The first weight $w=1/(d+1-d^{3/2})$ equalizes the two guarantees, giving (4).

For the upper bound put $h=\sqrt d$ and $\lambda=1-h-d\ge0$. Use length-$d$ arcs $A_j$ and let $B_j$ be the complement of the length-$(1-h)$ arc starting at $j/k$. An accepted $A_j$ now forbids each $B_{j-t}$ for $0\le t\le\lfloor k\lambda\rfloor$ (indices taken cyclically). A nonempty proper subset of a cycle increases in size by at least one when enlarged by a unit translate. Thus $s>0$ accepted $A$ types forbid at least $s+\lfloor k\lambda\rfloor$ of the $B$ types, since $s\le\lceil kd\rceil$ and the displayed sum is below $k$ for large $k$. Writing $p$ for the accepted $A$ fraction gives
$$
 \Pr(B\text{ accepted})
        \le 1-\Big(1+\frac{\lfloor k\lambda\rfloor}{\lceil kd\rceil}\Big)p
        \le 1-(1-h)\frac p d+O_d(1/k).
$$
This holds also at $p=0$. Put $t_i=\min(p_i/d,1)$ at the three vertices. Give the recipe with three $B$ arcs probability $V(d)$, the remaining mass to the single-$A$ recipe with uniform choice of axis. The acceptance probability is at most
$$
           (1-V(d))\frac d3\sum_i t_i
                  + V(d)\prod_i(1-(1-h)t_i) + O_d(1/k).
$$
On corners with $j$ ones this is, before the error, $(1-V(d))dj/3+V(d)h^j$. The sequence is convex with both endpoints equal to $V(d)$. Separate affinity finishes the upper bound. Choose $k$ large at the prescribed accuracy before taking the group limits.

Use the construction of §§4–5 with second group order divided by first tending to $h$ from above. For the $A$ tags take $\lfloor dm\rfloor+1$ consecutive positions so the fine densities are strictly above $d$ also for rational $d$. Every geometric disjointness still costs only $o(m)$ common tags. This proves sharpness throughout the stated interval.

## 7. A fixed-size rational check

For $m=8,L=24$ the exact optimum (4) of [crossing masks](crossing-masks.md) on all axes is $64/193$. Give each permutation of $(3,8,8)$ mass $43/193$ and $(5,5,5)$ mass $64/193$. On the threshold choices from that note, the upper test has value at most $64/193$ by checking the number of axes with threshold at most three. For the lower test use all thresholds three with probability $512/579$, and all thresholds four otherwise. If the smallest size is three, the others are eight. If it is four, the others are at least six. If all sizes are at least five, this mixture gives at least $(512/579)(5/8)^3+67/579=64/193$. The case of smallest size three gives equality. The value in (4) here for growing fibres at $d=3/8$ is smaller, since $\sqrt{3/8}<5/8$. Thus the genuinely growing case cannot always be replaced by the smallest fibre realizing the density.
