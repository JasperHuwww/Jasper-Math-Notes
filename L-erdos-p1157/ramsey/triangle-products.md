# Arbitrary density in two-factor products, from six edges onwards

[PROOF, provisional hand proof for independent audit] An elementary argument distinct from [row orbits](row-orbits.md). There is no bound on either individual order and there is no near-completeness or palette hypothesis. The cubic conclusion at four and five edges on the same host class is equivalent to the corresponding unrestricted linear problem. We give that reduction separately in §5.

## 1. Two factors suffice

Use two arbitrary **partial** Latin squares $A,B$ of orders $m,l$ with $m\ge l$, $n=ml$. An edge of their product consists of an edge from each, pairing corresponding coordinates. Fix $\delta>0$ and $k\ge6$. For $l$ sufficiently large in terms of $\delta,k$ let $E\subseteq A\times B$ have at least $\delta n^2$ edges. Then for each $6\le h\le k$, with $t=\lfloor(h-2)/4\rfloor$, there are at least
$$
                  c(\delta,k)\,m^{t+2} l^3
                  = c(\delta,k)\,n^3 m^{t-1}                     \tag{1}
$$
different sets of $h$ edges of $E$ on **exactly** $h+3$ vertices. At $h=6$ they can all be grids with intersection graph $K_{3,3}$. They admit three specified optional edges in $E$. In particular the count is $\Omega(n^{3+(t-1)/2})$ without a condition on the balance of the factors.

The conclusion also holds for a positive fraction of the unordered blocks of a direct product of two Steiner triple systems, with points counted in one set. In both versions one can take a positive-density colour class in any fixed colouring of a dense subset. This gives all the conclusions in one colour.

The argument uses the ordinary [graph triangle removal lemma, e.g. Fox, Theorem 1](https://arxiv.org/pdf/1006.1300#page=3). It gives a different hypothesis and generally a different count from the quartic grid hypothesis in [grid transfer](grid-transfer.md). Arbitrary dense linear hosts can be grid-free, as shown by [Gishboliner and Shapira](https://www.math.tau.ac.il/~asafico/grid.pdf#page=1). No priority claim is made for the product observations.

## 2. A book and a triangle with every pair present

Consider the following ordered book of $t$ triangles in the first factor, using distinct points within each part:
$$
         (x,y,z_0),\qquad (x,y_i,z_i),\quad (x_i,y,z_i)
                              \quad(1\le i\le t).                 \tag{2}
$$
It has $e=1+2t$ edges and $3+3t$ points. Each edge has one private point, meaning a vertex of degree one, in part $Z,Y,X$ respectively. In particular the root still has a private point even when there are several pages. The two vertices shared by the root and a page must be the same two for every page.

A partial Latin square with at least $\eta m^2$ edges contains $\gg_{\eta,t}m^{t+2}$ such books, for sufficiently large $m$. In the graph on its three shadows there are at least $\eta m^2$ edge-disjoint triangles coming from the cells. Triangle removal gives $\gg_\eta m^3$ graph triangles. At most $m^2$ are generating cells. For each of the others the three pairs determine the root and the two further cells of (2) with $t=1$. At a fixed root there are at most $m$ choices of $z_i$, so $\gg_\eta m^2$ roots have $\gg_\eta m$ choices. Different $z_i$ at that root give different $x_i$ and different $y_i$ by linearity. Choose any ordered list of $t$ distinct choices. The upper bound on the number of books in the full host is $m^{t+2}$, by choosing the root and then the $z_i$.

For $b\in B$ take the fibre $E_b=\{a:(a,b)\in E\}$. At least $\delta l^2/2$ of the fibres have size at least $\delta m^2/2$. Counting books in these fibres gives $\gg_{\delta,t}m^{t+2}l^2$ incidences. By the upper bound just proved, $\gg_{\delta,t}m^{t+2}$ books $F$ have the common fibre
$$
                   \{b\in B:F\times\{b\}\subseteq E\}
$$
of size $\gg_{\delta,t} l^2$. Apply the one-page case there. This yields $\gg_{\delta,t}m^{t+2}l^3$ ordered pairs consisting of (2) and a loose triangle $D$ of the second factor with the **entire** product $F\times D$ present. This step does not treat the cells of $E$ as independent.

## 3. Exact trimming and multiplicity

The full product has $3e=3+6t$ edges and $2(3+3t)=6+6t$ points. For a first-factor edge $f$ let $p(f)$ be the part of its private point. The triangle has exactly one edge $d_j$ with private point in each part $j$. Mark the $e$ edges
$$
                             (f,d_{p(f)}).                        \tag{3}
$$
Deleting any subset of these marked edges loses exactly one point per deleted edge. Indeed the pair of private points disappears. For the other two parts the triangle coordinate was a shared point and occurs again in an unmarked edge over the same $f$. Every point not of the private-private type is therefore still used. Equivalently a first-factor shared point is incident to edges with private points in other parts, so all pairs of it with the private point in its own part also survive.

Every first-factor edge still occurs. Every second-factor edge still occurs as the private parts in (2) include all three possibilities. Thus both edge sets can be recovered by projection, with at most $e!3!$ ordered edge lists and a bounded number of ways to identify the roles. The same applies after any number of the deletions. The resulting range is
$$
                       2+4t\le h\le3+6t.
$$
It contains $4t+2,\ldots,4t+5$ for every $t\ge1$. This proves (1).

At $t=1$ the unmarked edges correspond to the six ordered pairs $(i,j)$ of different private parts. Two such edges intersect precisely when they have the same first coordinate, the same second coordinate, or reverse one another. The three pairs along a directed 3-cycle are disjoint, and the reverse cycle gives the other independent triple. The graph is $K_{3,3}$. The three marks are the optional edges and each adds exactly one new point. All these counts are cubic at this size. No quartic grid hypothesis is used.

For a single Steiner vertex set take all ordered orientations of the retained blocks. Require disjoint row, column and symbol classes in the **first** factor only. Before partitioning, discard cells diagonal in that factor, a loss of at most $n^2/m$. The other cells have three distinct first coordinates. Assign each point of that factor independently to one of the three classes uniformly. Each such orientation is kept with probability $1/27$, so a fixed partition retains positive density. Treat the second factor as a three-part table, even on its diagonal. The three product parts are distinguished by the first coordinate alone. Thus original blocks and actual points preserve the distinctness and the exact spans. This also covers a product of more factors whenever they split into two sufficiently large groups.

## 4. General hypotheses that suffice for the count

The proof of §§2–3 still works when the two factors depend on $n$, have holes, and the product condition holds only on a subtable of comparable order with injections on the three vertex sets. If the subtable uses distinct link blocks as in [row orbits §6](row-orbits.md), lift the count with the same factor $\Omega(n^{T-2})$ for links at $(T-2)$-sets in a partial $S(T,R,n)$. The upper span is $(R-T)h+T+1$ and the lower count is $\Omega(n^{T+1}m^{t-1})$. Exactness of the span need not persist under lifting.

For the mixed products of [row orbits §1](row-orbits.md) one obtains $\Omega(n^{t+2})$ at **arbitrary fixed density** and exact span for every fixed $h\ge6$. Here are details accounting for a possible single very large binary factor. Let $L$ be a sufficiently large threshold for the smaller factor in §1, allowing a fixed constant loss of density. Take it larger than $4/\delta$, where $\delta$ is measured in oriented cells, and take a constant $M>\max(b,8L)$.

* If all factors have order at most $M$, take the shortest initial product reaching $L$. It has order at most $ML$ and the complement has order comparable to $n$.
* Otherwise take a binary factor of order $a=2^d-1>M$. Its coordinate diagonal has mass $1/a<\delta/4$. The uniform random choice of two distinct nonzero cosets of a random codimension-two subspace from [binary factors §1](binary-factors.md) samples a uniform off-diagonal cell when followed by a uniform cell in that subsquare. This follows by transitivity on ordered distinct vectors. Thus there is a restriction keeping positive relative density of the original set. Its order is at least $n/4$. In this factor the restricted table is the addition table on $\mathbb F_2^{d-2}$, up to three relabellings. Split off a power of two in $[L,2L)$, with the other factors and remaining binary coordinates forming the larger factor. In the Steiner case the cosets already distinguish the three parts.

In both cases the smaller order is bounded in terms of the fixed parameters. This explains the higher exponent in this application. The same splitting by itself does not establish a density statement at $h=4,5$.

## 5. The boundary at four and five

For $h=4$ and separately for $h=5$ the following are equivalent.

* Every linear triple system on $n$ points with at least $\delta n^2$ edges has $\Omega_\delta(n^3)$ different $h$-sets on at most $h+3$ points, for every fixed $\delta>0$.
* This density assertion holds for subsets of products of two sufficiently large arbitrary Latin squares, measuring $n$ as product order. It even suffices to assume it for subsets of squares $S\times S$ of arbitrary Steiner triple systems $S$, measured on the single product point set.

The forward implications use linearity and change the order by at most a factor three. For the reverse we give the counting and embedding details. The assertion here concerns arbitrary dense subsets, with no restriction to a bounded palette.

### Counts which multiply

Use a partial Latin table $A$ of order $m$. Let $a=|A|$, $I$ be its number of intercalates, and $N_h$ count its $h$-sets of the stated span. Fix an ordered permutation of its three axes and write $A(x,y)$ for the entry in this convention. In each statistic below all required cells must be present.

1. Let $D$ count ordered choices of rows $x,u$ and columns $y_0,y_1$ with all four positions present and $A(u,y_0)=A(x,y_1)$. The trivial choices number $a$. Every other choice uses four distinct cells on at most seven points. Conversely every such four-set occurs in some convention. Indeed the two smallest part sizes have product at least four and total span at most seven, so both sizes are two. The four positions share at most three symbols, forcing an equality on opposite corners. Thus $D-a\le 4!N_4$ in each convention, and $N_4\le\sum(D-a)$ over all six conventions.
2. Let $C$ additionally require $A(u,y_1)=A(x,y_0)$. Then $C=a+4I$ in every convention.
3. Let $H$ count ordered rows $x,u$ and columns $y_0,y_1,y_2$ with all three cells in row $x$, the first two in row $u$, and
$$
                      A(u,y_i)=A(x,y_{i+1})\quad(i=0,1).
$$
Equal rows force all columns equal. With distinct rows the only repetition possible is $y_0=y_2$, giving an intercalate. Hence $H-C$ is the count of distinct directed paths and is at most $5!N_5$.

Each of $a,D,C,H$ **including repetitions** multiplies exactly under direct products, since the defining constraints hold coordinatewise. Each is at most $m^3$ by choosing the two rows and the starting column. In fact in a fixed convention
$$
              H(A\times B)-C(A\times B)
              =(H(A)-C(A))H(B)+C(A)(H(B)-C(B)).                 \tag{4}
$$
This avoids charging a free extra column to a projected path when it collapses.

For completeness the exact five-count is
$$
             N_5=\tfrac12\sum(H-C)
                    +\sum_{Q\ {\rm intercalate}}\sum_{v\in V(Q)}
                       (\deg_A(v)-2).                            \tag{5}
$$
As in [joint box labels §9](joint-box-labels.md), the part sizes must be $2,3,3$. In the convention with the smallest part first, exactly one row is full, and the two cells of the other row give two arrows from their columns to the columns with that symbol in the full row. There are no loops and no repeated starts or ends. A path gives a unique directed description in each of the two orders of the other parts. A two-cycle means the set contains an intercalate. The fifth cell then meets it in exactly one point, since every cross-part pair of its vertices is already used and the span is at most eight. Conversely every such extra incident cell works. Two intercalates sharing three cells coincide, as the fourth is forced. This proves (5).

### Passing a sparse count to the square

Suppose the first assertion fails along a sequence. Randomly partition the vertices into three classes and keep transversal edges, retaining a positive fraction. Pad the parts to equal order $m$ equal to the original vertex count. This gives a partial Latin table $A$ of fixed positive density with $N_h=o(m^3)$. For $h=4$ each $D-a=o(m^3)$, whence $D^2-a^2=o(m^6)$ and $N_4(A\times A)=o(m^6)$.

For $h=5$, first prune vertices of positive degree below $\epsilon m$ until none remain. At most $3\epsilon m^2$ edges are lost, so take $\epsilon$ small enough to preserve positive density. Keep isolated vertices as padding. By (5), $I=o(m^2)$ in this pruned table, since each intercalate contributes at least $6(\epsilon m-2)$. The path count $H-C=o(m^3)$ in each convention gives $H^2-C^2=o(m^6)$. Moreover
$$
                 I(A\times A)=\frac{(a+4I)^2-a^2}4
                               =2aI+4I^2=o(m^4).
$$
The second term of (5) on the product is at most $6m^2 I(A\times A)=o(m^6)$. Thus $N_5(A\times A)=o(m^6)$. The pruning is used to get the smaller scale for intercalates.

### Embedding with a constant change of order

Here is a direct completion argument. Take a power $M$ of three with $3m\le M<9m$. In the original $m$ by $m$ array fill holes greedily with new symbols from a total alphabet of size $M$, avoiding repeats in either line. There are at least $2m$ new symbols and at most $2m-2$ forbidden by the two lines. Form the bipartite graph of missing row-symbol pairs on these $m$ rows and the $M$ symbols. Its row degrees are $M-m$ and symbol degrees at most $m$. Add $M-m$ dummy rows and allow parallel edges to fill the deficits to an $(M-m)$-regular bipartite multigraph on two parts of size $M$. The total deficits on the two sides agree. A positive regular bipartite multigraph has a perfect matching by the neighbour count in Hall's theorem. Peel such matchings successively. These $M-m$ matchings restricted to the real rows fill the extra columns. Next fill one whole new row at a time by a perfect matching of columns to missing symbols, again a regular bipartite graph. This gives a Latin square of order $M$ containing $A$.

Take three disjoint parts of size $M$. Use this Latin square for all cross triples, and inside each part use the affine Steiner system on $\mathbb F_3^{\log_3 M}$, with third point $-x-y$. Every pair is covered exactly once. In the resulting Steiner system $S$ of order $3M$, the product $A\times A$ embeds as actual unordered blocks of $S\times S$ by putting each paired vertex into the product of its two corresponding parts. These three parts are disjoint, so there is no further identification of vertices or edges. The number of retained blocks is $\Omega(m^4)$ and the count is $o(m^6)$, contradicting either proposed product assertion. This proves the equivalences.

The same projection idea works at the level of existence for free partial tables. A four-free table has a four-free square by $D=a$. For five-free tables, pruning to minimum positive degree at least three excludes every intercalate by (5), after which $H=C=a$ passes to the square. No analogous reduction by simply squaring a dense grid-free host is possible in view of §§1–3.

## 6. A bounded subtable at positive density

There is a second, independent density observation for the mixed products of [row orbits §1](row-orbits.md). Fix $b\ge3$, $\delta>0$ and $k$. For every sufficiently large such product, every set of $\ge\delta n^2$ cells contains, for $2\le h\le k$,
$$
             \Omega_{\delta,b,k}(n^3)\quad h\text{-sets on at most }
                            3b\sqrt{h-1}+2\text{ points}.           \tag{6}
$$
This permits the augmentation and exponent $2k/3-O_b(\sqrt{k})$ there at span $k+3$, for large fixed $k$. In a product of Steiner systems one can replace $b$ by three in the span bound regardless of the order bound on the nonbinary factors. The sufficiently large order still depends on that bound. The same assertions hold for a fixed positive fraction of unordered blocks.

Use a bounded reserve with all its columns labelled. We claim one can find a subtable of order $N A\gg n$, with outside order $N$ and bounded reserve order $A$, such that $\gg N^2$ outside cells have a fully retained reserve subtable $T^u$ where $2\le a=|T|\le b$ and $u$ is least with $a^{2u}\ge k$. For Steiner factors the target can be taken to be of order three or two per coordinate. Orient all blocks in the one-set version as before. Take a reserve consisting of $J$ groups of $u$ copies each of a fixed labelled table $W$ of order $w$. Assume $W$ contains a subtable $T$. Choose $J$ by [density Hales–Jewett, Theorem 1](https://arxiv.org/pdf/1209.4986#page=1) on the alphabet of the $w^{2u}$ cells of $W^u$ at density $\delta/4$. Every fibre of reserve density at least $\delta/4$ contains a full $W^u$ by the line construction in [row orbits §4](row-orbits.md), hence a $T^u$.

Here are the order and density choices. The possible need to choose $J$ **before** the binary cutoff matters.

* First choose the length for $W=T$ of order two. A single binary factor of sufficiently large dimension supplies $uJ$ order-two coordinates by just **one** coset restriction as in §4 of this note. Choose the dimension cutoff so $2^d-1>4/\delta$ and $d-2\ge uJ$. Averaging keeps density at least $\delta/2$, and the restriction uses three disjoint parts.
* Otherwise the list of labelled types is bounded. Ignore singleton factors. For a nonbinary table of order at most $b$ take $T=W$, except that for a Steiner table we may always take a subsystem on one three-point block. Do the latter also on bounded binary projective factors above $b$. There are now only finitely many lengths to consider. For sufficiently large $n$ some type occurs enough times. Form the reserve without restriction in this case. In the one-set version discard diagonal outside cells, losing at most $1/N$.

Averaging proves the claim. Only a bounded number of reserve embeddings are possible, so fix one occurring at $\gg N^2$ outside cells. For any one good outside column $Y$ the allowed rows form a set of size $d_Y$. Since $\sum d_Y^2\gg N^3$, there are $\gg N^3$ ordered pairs of good cells $(X,Y),(U,Y)$ with different rows. In the one-set case also exclude $U=B(X,Y)$ where $B$ denotes the outside table. This costs at most $N^2$ and ensures distinct projected unordered blocks. Above the first cell put $h-1$ cells of $T^v$, $v$ least with $a^{2v}\ge h-1$. At the second use a single cell sharing a reserve column already used. The counts, span and multiplicity are as in [row orbits §6](row-orbits.md). This proves (6). In this argument every positive-density class works separately. By contrast the small spans for $h=4,5$ in that note use a partition theorem.

**Five edges when intercalates are available.** If the supply of reserve factors is a single sufficiently large binary projective factor or sufficiently many repeated copies of a bounded labelled table containing an intercalate, then take $T$ of order two, setting $u=1$ for this application. Use the whole intercalate above the first cell and just one cell above the second as in the proof. There are $\Omega(n^3)$ five-sets on exactly eight points at arbitrary fixed positive density. The first six points are distinct, and the second projected block or cell meets the first only in their common column point, which is retained in the lift. The fourth edge of an intercalate alone only gives a quadratic lower bound by this method. In particular these five-edge hypotheses cover **every sufficiently large product of binary projective systems with an unbounded total order contributed by dimensions at least three**. If only dimension two is available, all factors are ternary affine and the full-orbit comparison in [row orbits §3](row-orbits.md) applies directly at positive density.

More precisely, for products of binary projective systems alone this proves the five-edge assertion **uniformly**. For fixed density either one reaches the dimension threshold, or there are enough repeats of some dimension at least three below it, or the total order of all factors of dimension at least three is bounded. Each of these systems of dimension at least three contains an intercalate by the nonzero coset construction. In the last case freeze the bounded part on a positive-density fibre, losing only a bounded factor in the count. The rest is an affine ternary table. Apply §3 of row orbits to a single abelian group of exponent three with $s=3$, starting from the common test at step zero. This gives a positive proportion of full two-row orbits inside the retained cells. For different rows the period is three. Excluding equal rows and, for Steiner, any outside diagonal slot costs $O(1/N)$. Use five of the six cells. On a single Steiner vertex set the five projected blocks are distinct by the reflected-cycle argument in row orbits §5. In the affine table the three column points and three symbol points on a good cycle are disjoint by that same argument. Neither of the two row points can occur among them, as the third point of the block of the two rows is also forbidden. Thus the span is exactly eight in the one-set case as well.

## 7. Finite checks

[DATA] [check_triangle_products.py](check_triangle_products.py), seed 1157784, checked all 10,920 trims for one through six pages, the 15 pairs of grid edges, 2,000 book fibres and 3,780 complete book-triangle pairs in sampled subsets. It checked the four statistics on 180 products in all six conventions. Direct classification on 129 small instances enumerated 217,613 four-sets and 754,132 five-sets. The latter included 3,826 paths and 1,304 extensions of intercalates at the required span, agreeing with (5). These checks concern the templates and product formulas. They do not prove removal, density Hales–Jewett or the asymptotic statements.

## 8. Four-block Ramsey with the same number of colours

There is a separate, sharper statement on a single Steiner vertex set. It also applies to the following general construction. Start with a Steiner triple system $S$ of order $m$. Replace each point by a fibre of size $l$ with its own Steiner triple system. On the three fibres over **each** block put an arbitrary full Latin table with those three parts. Different blocks can use unrelated tables. This is a Steiner system $U$ of order $ml$ by pair coverage. A direct product $S\times T$ is a special case, since each base block carries a copy of the Steiner table of $T$.

Colour the blocks of $S$ with $q$ colours, giving colouring $\chi$. Pull the colour back on all triples over a base block, completing within fibres arbitrarily with the same $q$ colours, to obtain $\widehat\chi$. Let $N$ count monochromatic unordered four-block sets on at most seven points and $P$ those on six points (Pasches). Put $W=N+5P$. Then
$$
      0\le W(\widehat\chi)-l^3 W(\chi)
         \le w(ml)-l^3w(m),\qquad
                  w(n)=\tfrac5{12} n(n-1)(n-3).                  \tag{7}
$$
In particular the weighted monochromatic count normalized by the cube of the order changes by $O(1/m)$ uniformly in $l$. There is **no palette increase**. Since $N\le W\le6N$, proving cubic supersaturation at a fixed palette even just for all squares $S\times S$ is equivalent to doing so for unrestricted Steiner triple systems at that same palette. More generally one could choose just one such enlargement of each $S$. This is an obstruction to arguments based only on regularity in a second factor. It is not a negative answer to the Ramsey question.

### Classifying and weighting

A linear four-set on at most seven points has three possible types.

* A point of degree at least three has degree exactly three, on three spokes of a sail. These use seven points. The last edge meets each spoke once away from their centre.
* With maximum degree two, the number of degree-two points is at least five. Each is a distinct intersecting pair of edges, so there are either five or six. With five, the intersection graph is $K_4$ minus one edge, and the two disjoint edges each have one private point. With six it is a Pasch, with every pair of edges intersecting in its own point.

In all cases there is a loose triangle. There are $n(n-1)(n-3)/6$ loose triangles in a full Steiner system of order $n$, by choosing the three pairwise intersections as a noncollinear triple. The number of sails is the same, by choosing the base block and a centre outside it. In each loose triangle consider the three pairs of its private points. The unique block through a chosen pair either contains the third private point, giving a Pasch, or introduces a seventh point, giving the five-intersection type. It cannot contain a triangle intersection, since that would repeat a covered pair. The five-intersection type is counted twice this way, once for each of its two loose triangles. A Pasch is counted twelve times, three for each triangle. Thus the five-intersection count plus six times the Pasch count is $n(n-1)(n-3)/4$. Adding the sails proves that the total weight over **all** four-sets, regardless of colour, is $w(n)$.

### Lifting an individual base configuration

Count only sets projecting onto four specified different base blocks. Distinct projected blocks meet in at most one base point. The base span cannot exceed the lifted span, so if it is seven then every base point has just one representative. Fix a loose triangle of the base set and lift its three intersections in $l^3$ ways. The Latin property determines the three edges. The fourth base edge meets the triangle in precisely two points, whose lifts determine its remaining point. Every choice works with seven distinct points, and the lifts are uniquely recoverable. Their total weight is $l^3$.

Over a Pasch, at most one of the six base points can split into two representatives. Choose one of the six as a **permitted** split, leaving it possible that it does not split. The two edges containing that point are the only pair allowed to separate. Use a triangle of the other two edges and one of this pair. Choose the three lifted intersections arbitrarily. The final edge already has its two required intersections and is determined by them. We get $l^3$ possibilities, with no constraint at the permitted split. Summing over the six choices counts each split configuration once and each unsplit Pasch six times. Thus the exact weight is $6l^3$, with no algebraic relation assumed among the four Latin tables.

Four distinct projected blocks give a monochromatic lift exactly when their base set is monochromatic. The remaining sets have total weight, over all colours, equal to $w(ml)-l^3w(m)$ by subtraction. This proves (7), without needing a bound on the number of completions through a prescribed diagonal edge. In particular it works unchanged at $l=1$.

For a direct product one can also remove the weights. Write $P_T$ for the uncoloured Pasch count of $T$. Over each base Pasch the unsplit count is
$$
                           l^2+24P_T.                             \tag{8}
$$
In fact choose the three second coordinates of the triangle intersections. All equal gives $l$ possibilities. Exactly two equal fails closure, since the private values are then $a,b,b$ with $a\ne b$, which is not an allowed ordered table triple. Three distinct collinear values give $l(l-1)$ successes, as the private values permute the same triple. In the remaining cases the three private values close precisely at a Pasch in $T$, with four choices of triangle and six orders per Pasch. Thus there are $6l^3-5(l^2+24P_T)$ **unweighted** lifts of each base Pasch. Each lifted count in this paragraph refers to sets with four distinct specified projections.

[DATA, historical run] The original checker at the path now used for [Steiner stars](steiner-stars.md), seed 1157785, enumerated 174,370 lifted sets and 2,670 base sets over 14 direct products or systems with independently relabelled Latin tables at the base blocks. This includes 21 base Pasches each in the two regimes. The script checked (7) for test colourings and the weight over every individual base set. It checked (8) only in the direct products. For a fresh independent enumeration see [Steiner descent §6](steiner-descent.md) and [the new checker](check_steiner_descent.py).
