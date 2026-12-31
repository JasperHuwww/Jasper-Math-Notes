# Preparing two exactly regular parts at unchanged order

[PROOF, provisional hand proof] This strengthens the regularity of two designated parts in [regular input](latin-regular-input.md). We do not require a minimum degree on the remaining part. No new occurrence on at most seven points is created. This is useful for [Catalan moments](latin-catalan.md).

## 1. Statement

For every fixed $0<\delta\le1$ and sufficiently large $n$, any partial Latin table $E\subset X\times Y\times Z$ of order $n$ and size at least $\delta n^2$ supplies a table $E'$ of the same order with both $X'$ and $Y'$ degrees **exactly** $d\ge c_\delta n$. Each of its three vertex maps to the original parts carries the triples injectively into the original triple set when taken together. The labels in $Z$ may be kept unchanged, with isolates allowed.

Here and throughout the reduction the rank of the new tensor is a separate quantity. No monotonicity of tensor rank under selecting edges or splitting vertices is used.

## 2. A bipartite block

In the $XY$ shadow there are equal sides of size $m\ge c'_\delta n$ inducing a bipartite graph of minimum degree at least $\delta m/4$ such that
$$
     e(U,V)\ge(\delta/2)|U||V|
         \qquad(|U|,|V|\ge \lambda m),\qquad \lambda=\delta/16.    \tag{1}
$$
This has a short density-increment proof. Start at size $n$ and maintain current density $p\ge\delta$. If one degree is less than $\delta m/4$, remove that vertex and a vertex on the other side of degree at most $pm$. At $m\ge4$ the density goes up by at least $\delta/(2m)$, since the excess over $p(m-1)^2$ is at least $(p-\delta/4)m-p$.

Otherwise if (1) fails, the deficient rectangle has deficit at least $\xi m^2$ against density $p$, where $\xi=\delta\lambda^2/2$. In the two by two partition defined by it, one of the other rectangles has excess at least $\xi m^2/3$. Its shorter side has length at least $\xi m/3$ and its density is at least $p+\xi/3$. Taking equal sides of the shorter length by averaging on the longer side retains this density increment. There are at most $3/\xi$ such operations. The sum of $1/m$ over single deletions is at most $2/\delta$. Their multiplicative size loss is bounded since $\log(m/(m-1))\le2/m$. Thus every size reached is at least
$$
               n \exp(-4/\delta)(\xi/3)^{3/\xi}
$$
as long as the operations started at size at least four. For sufficiently large $n$ this also keeps the next size above four, so the procedure terminates at the claimed block.

## 3. Integer degrees and splitting

Set $\ell=\lfloor n/m\rfloor\ge1$. On each side of the block choose an arbitrary list of copy counts $k_i\in\{\ell,\ell+1\}$ with sum $n$. Prescribe degrees $d k_i$ in the block with
$$
                   d=\left\lfloor{\xi m\over\ell+1}\right\rfloor .
$$
This gives $d\ge c_\delta n$ at sufficiently large order by the preceding size bound. Write $k_U=\sum_{i\in U} k_i$. For every two subsets of the sides,
$$
                     e(U,V)\ \ge\ d(k_U+k_V-n).                   \tag{2}
$$
Indeed when both sizes are at least $\lambda m$, use (1) and $dn\le \xi m^2$. If the right side is positive and $|U|<\lambda m$, then $\ell(m-|V|)< k_U\le(\ell+1)|U|$, so the number of neighbours of each vertex of $U$ in $V$ is at least $\delta m/4-2\lambda m=\delta m/8$. This dominates $d(\ell+1)$. Exchange the parts for small $V$.

For clarity, connect a source to the first side with capacities $d k_i$, the actual edges from first to second side with unit capacity and the second side to a sink with capacities $d k_i$. A cut retaining $U$ on the first side and the complement of $V$ on the second has capacity $d(n-k_U)+e(U,V)+d(n-k_V)\ge dn$. Starting with zero flow augment along residual paths by integer amounts as long as possible. On termination the reachable vertices give a cut of capacity the flow value, hence that value is $dn$. Retain the graph edges carrying one unit.

At each vertex separately distribute these retained incidences into $k_i$ lists of size $d$. Take a new vertex for each list. Keep the original label on every edge. Every original triple is used at most once and linearity follows by projection. A set of distinct new triples projects to equally many distinct originals on no more points. This proves §1.

## 4. Consequence for the existence problem

In particular any hypothetical dense free sequence in BES(7,4) supplies such a sequence after the elementary reduction in [regular input §3](latin-regular-input.md). The same procedure on partial Latin sequences with $O(n^2)$ total witnesses retains that count bound. Subject to the ordinary-scarcity input, [Catalan moments (2)](latin-catalan.md) gives on this prepared sequence, for every unit-modulus weighting, a linear combination of matching matrices of rank $n-o(n)$ using only signs, and complex border rank at least $(2-o(1))n$. The factor $2$ comes from the alternating flattening, without an inverse-slice hypothesis.
