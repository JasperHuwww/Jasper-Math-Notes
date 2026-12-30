# Reduction to a logarithmic strip attaining exact equality

[PROOF, provisional hand proof] The positive direction below is a conditional construction from any counterexample to BES(7,4). The result identifies a subclass on which the original problem would suffice. It produces no unconditional dense zero-count example.

## 1. Statement

Call a triple system free if it has no four distinct blocks on at most seven points. The following two assertions are equivalent.

1. BES(7,4) fails, in the sense that arbitrarily large free triple systems have a fixed positive density in units of the square of their order.
2. There are arbitrarily large free partial Latin tables on **three equal parts** of size $n$, with every vertex in every part having degree at least $c n$ for some fixed $c>0$, with the following extra property. An even number $m=\Theta(\log n)$ of columns give precisely the positive entries of a full two-coloured Latin rectangle attaining equality in [extreme rectangles (1)](extreme-rectangles.md). Both colours have zero count inside this rectangle, and each of the $m$ columns has exactly $n/2$ positive entries. Every sublist of at least three of the $m$ columns has zero distinct-position deficit in [one-mark chains (1)](one-mark-chains.md).

There is also a one-ground-set version. For **each fixed** $d_0\in(0,1/2)$ the first assertion is equivalent to existence of free linear systems of orders $N\to\infty$ with positive lower normalized minimum shadow degree and the following property. For $\pi$ uniform on a list of $\Theta(\log N)$ points, the weighted density $d$ of [ambient profile](ambient-profile.md) tends to $d_0$, and $\Gamma=O(1/\log N)$. The list is independent in the shadow. For $1/3\le d_0<1/2$ the lower bound on the minimum degree divided by $N$ can be taken to be $c'(1-2d_0)$ for a **common** $c'>0$ under the first assertion. This order as $d_0\uparrow1/2$ agrees with the upper bound there. The exact endpoint is excluded for positive lower minimum degree by that same bound.

The reverse implications are immediate by summing degrees. We prove the forward constructions. The equal-parts instance of the construction has $d_0=1/3$ in the one-ground-set normalization, with column density $1/2$ in the sampled Latin strip.

## 2. A gluing operation preserving zero count

Use three disjoint row sets $X_r$ and three disjoint symbol sets $Z_r$, all of size $b$, indexed by $r\in\mathbb Z/3$. Let the columns be the disjoint union of $I$ of size $m$ and $J_r$ of size $a$ each. The three roles are disjoint. Use six arbitrary free partial Latin tables of the following shapes, writing the column set last,
$$
             (X_r,Z_r,I),\qquad (X_r,Z_{r+1},J_r)
                                \qquad(r\in\mathbb Z/3).           \tag{1}
$$
Call the first tables old, the second new. Their union is a free partial Latin table on parts of sizes $3b,3b,m+3a$. The shadows of distinct tables are disjoint on each pair of parts. Hence linearity is automatic.

In a tripartite linear system every four-set on at most seven points gives a matched rectangle at some pivot. A part with a single vertex would force both other parts to have size four. Thus two parts have size two, and between them the four distinct pairs form a rectangle. Some label in the third part occurs twice, necessarily at opposite corners. Its two matched triples have both crossed pairs present.

It suffices to check these tests.

* At a column in $I$, if both matched edges are from the same copy then the crossed pairs can only be in that copy. If the copies differ, both directions $r\to s$ and $s\to r$ would be required among the new tables. The directed three-cycle has no such pair.
* At a column in $J_r$ both matched edges and all possible completions of the crosses are in that new table.
* At a row in $X_r$ the only possibilities are the old table $r$ and the new table $r$. For one of each, the cross between $Z_r$ and $J_r$ is absent. For two of the same kind both crosses must be completed within that table.
* At a symbol in $Z_r$ use the old table $r$ and new table $r-1$. The cross between $X_r$ and $J_{r-1}$ is absent for a mixed pair. Unmixed crosses can only be completed internally.

Thus no mixed witness occurs. In fact every witness is entirely inside a constituent, and counts add exactly even without the freeness hypothesis. The cycle length is important. With only two copies a common old column and one new column on each direction can already give four triples on exactly seven points with singleton tables.

## 3. Dense new tables with given part sizes

Assume assertion 1. We can obtain free partial Latin tables on at most $T$ points with each vertex of degree at least $\lambda T$ for some fixed $\lambda>0$ and $T\to\infty$. Indeed in a free system a given pair lies in at most three triples. A greedy selection of triples with disjoint pair shadows keeps at least one seventh of all edges, since each selected edge can remove at most six others. A random three-partition keeps a fraction $2/9$ in expectation as transversal edges. Starting from a positive constant times $T^2$ edges, trim vertices of current degree below $\lambda T$ until none remain, taking $\lambda$ small enough that the total loss $\lambda T^2$ leaves edges. Each remaining part has size between $\lambda T$ and $T$.

Fix a ratio $\alpha>0$. Choose a constant $\beta>0$ with $\beta\max(1,\alpha)<\lambda/4$. For any integers $b\sim\beta T$ and $a\sim\alpha b$ we may take part sizes **exactly** $b,b,a$, with every vertex in the first two parts of degree at least $\lambda\alpha\beta^2T/4$ and every vertex in the last part of degree at least $\lambda\beta^2 T/4$. To see this, independently sample points in each original part with probabilities giving expected sizes $b+T^{3/4},b+T^{3/4},a+T^{3/4}$. Count at each point, regardless of its own sampling, the incident edges whose other two ends are sampled. These indicators are independent at that point by linearity. The expected count in the first two parts is at least $\lambda b a/T$ and in the last part at least $\lambda b^2/T$, with variance at most $T$ in every case. By Chebyshev the expected number of points below half their corresponding lower bound is $O_{\alpha,\beta,\lambda}(1)$. With probability tending to one there are at most $T^{1/2}$ such points and all three sizes differ from their means by at most $T^{2/3}$. Remove the exceptional points and trim arbitrarily to the targets. Each retained point loses at most one incident edge per further removed point. This costs $o(T)$, proving the degree assertions. For every fixed $\alpha\le1$ one may use the same $\beta=\lambda/8$, with the threshold on $T$ allowed to depend on $\alpha$.

## 4. Inserting the exact strip

Choose $m$ a multiple of six with $m=\Theta(\log T)$ and the height $n_m$ of [extreme rectangles (3)](extreme-rectangles.md) at most $\sqrt T$. This is possible by the exponential upper bound there. Take $b=n_m\lfloor\beta T/n_m\rfloor$. At each old shape in (1) use the positive entries of the two-coloured rectangle of height $n_m$, repeated on disjoint row and symbol sets to height $b$, always sharing the $m$ columns. Every column has $b/2$ positive entries per old copy. The three full rectangles together, on the old column list, form a full Latin rectangle of height $3b$. The positive and negative marks separately give zero count in the strip by the same pivot checks. The sign means and their second moments are unchanged by repetition, hence equality in the two-colour bound holds. The degree and suffix laws of [extreme rectangles §§3–6](extreme-rectangles.md) imply zero distinct-position deficit for the positive set on each sublist of size at least three. In detail the positive opposite sets for active labels consist of all inactive labels and a suffix of the ordered active labels. Restricting the ordered lists preserves this property, so [one-mark chains §2](one-mark-chains.md) gives equality.

Take the new tables from §3, using isomorphic copies on the three new shapes. In the equal-part problem choose $\alpha=1$ and $a=b-m/3$. Then $m+3a=3b=n$. The old columns have degree $3b/2$, and the new tables alone give degree $\Omega(n)$ at every other vertex. The combined table is free by §2. This proves assertion 2 from assertion 1.

## 5. All interior one-set densities

Given $0<d_0<1/2$, take $\alpha=1/d_0-2>0$ and $a=\lfloor\alpha b\rfloor$ in §3. The total ground size in (1) is $N=6b+3a+m$. Use the uniform distribution on the $m$ old columns. There are no covered pairs between them, and each covers exactly $3b$ ground points in its shadow. Therefore $d=3b/N\to d_0$. On a uniform row or symbol the activity proportion is uniform on the grid $0,1/m,\ldots,1$. On all columns it is zero. Consequently
$$
          a_{\rm moment}=\frac{d(2m+1)}{3m},\qquad
          b_{\rm moment}=\frac{d(m+1)}{2m},\qquad
          P=d/m,\qquad \Gamma=\frac{3d}{2m}.                      \tag{2}
$$
In this display the moment subscripts distinguish the second and third moments from the part sizes. The diagonal is included in $P$. The minimum shadow degree is a positive fraction of $N$ by §3. For $0<\alpha\le1$ the same choice of $\beta$ gives a uniform lower bound by a positive constant times $\alpha/(2+\alpha)=1-2d_0$, since each incident triple contributes two neighbours. This completes the one-set version.

## 6. Consequence for the research route

The weighted profile and its sharp equality model give real restrictions on the sampled columns. But in §4 their ordered pairs occur only within corresponding old row and symbol copies. Even the full equality law there can coexist with the original unrestricted problem on the shifted copies. In particular a consequence using only the absence of an exact logarithmic strip in a dense minimum-degree free partial Latin table would already prove BES. A route via such strips must use information about the rest of the table.

## 7. Prescribing many disjoint strips in all three roles

There is a simultaneous variant of assertion 2. Fix any $k\ge1$. Under assertion 1 one can require $k$ disjoint lists of $m=\Theta_k(\log n)$ labels **in each part**, with zero distinct-position deficit on all sublists of size at least three, and density $1/2-O_k(\log n/n)$ in each of the $3k$ strips. Each full two-coloured extremizer lives on the two opposite parts with their listed points omitted. Those omissions are isolated vertices for the given strip, so the one-mark equality is still exact in the full parts.

In each role use core groups indexed by $\mathbb Z/3$, each of size $b$, and one extra set of $km$ points, partitioned into $k$ lists of size $m$. Use $m=\Theta_k(\log T)$ chosen so $n_{km}\le\sqrt T$, and choose $b\sim\beta T$ divisible by $n_{km}$. Put dense free tables from §3 on the equal-index triples of core groups, with $a=b$. For each of the three roles use it as the label part and the next two roles in cyclic order as the endpoints. Over its common set of $km$ extra labels put the old extremizer of width $km$ between core groups $r$ and $r+1$ of the two opposite roles for **every** $r$. There are no edges meeting two extra sets. The total side size is $n=3b+km$ and the minimum degree is $\Omega_k(n)$. Every extra label has degree $3b/2$.

The pair shadows of the constituents are disjoint. At a listed pivot, two matched edges from different copies $r,r'$ could only succeed if both $1+r-r'$ and $1+r'-r$ belonged to $\{0,1\}$, impossible modulo three. In the same copy all completions are internal. At a core pivot, two edges using lists in opposite roles have a cross between two listed points. For a dense edge and a list edge, the cross between two core points in the remaining two roles needs shift $-1$, which is absent. Indeed, call the core pivot role $X$ and the next roles $Y,Z$. The dense edge through $X_r$ has its other points in $Y_r,Z_r$. An edge through $X_r$ with a label in $Y$ uses $Z_{r-1}$, so the cross $Y_r,Z_{r-1}$ is absent. An edge through $X_r$ with a label in $Z$ uses $Y_{r+1}$, so the cross $Y_{r+1},Z_r$ is absent. Two listed edges with labels in the same role use the same constituent. For edges in the same constituent the only possible completions are internal. Thus counts again add exactly. Restrict its ordered active lists to the desired sublist as in §4. This proves the simultaneous assertion and the converse follows from minimum degree.

It is important that the lists at one role come from a **single** wider extremizer. Giving each list a separate cyclic shift can create mixed hits even with a progression-free shift set. At a common core pivot the other core endpoints of two such edges can each be paired with the other listed label in a different constituent. For example shifts $1,3$ modulo $37$ already fail on singleton constituents. There is no assertion of independent prescription of the $k$ lists.

### Limits of this reduction

The extra lists together use $O_k(\log n)$ points per part. The statement gives no positive-density coverage by these strips. Moreover, a single criterion of the form $\min d_i=o(1-2d)$ for all zero-count sequences with $d\to1/2$ from below, $\Gamma=O(1/\log N)$ and $(1-2d)$ tending to zero arbitrarily slowly would already imply BES. Indeed §5 may be diagonalized by taking $\alpha\downarrow0$ through a sequence of positive constants, taking $T$ sufficiently large at each value. The common lower bound on the ratio would contradict that criterion. The same choice of $m$ and $\beta$ works along this diagonal.

[DATA] [Local checker](code/check_codex_extreme_transfer.py) tested 1162560 angles in the allowed schemes, with 15912 internal hits and no mixed hits. Both length two in §2 and the distinct-shift schemes in §7 gave mixed hits, including the progression-free control. Actual width-three and width-four strips and 97 moment identities were also tested. These tests do not provide the hypothetical dense free input.
