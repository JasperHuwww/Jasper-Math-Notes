# Counting covered triple systems with a span budget

[PROOF, provisional hand proof] This refines [covered counts §7](covered-counts.md) for triples. The lower bound is an extremum over hosts even under a worst fixed finite colouring. The upper bound applies to each host. No assumption on four-cell counts, centre signs or prism multiplicities is made.

## 1. Statement

Use any linear triple system on at most $An$ vertices, and let $T(k,v)$ count unordered sets of $k$ distinct blocks spanning at most $v$ vertices in which **each block is in a loose triangle of the set**. Write $T_{=}(k,v)$ for exact span. As in covered counts put
$$
          R=n/k^{1/3},\qquad S=k/\log^2 k,\qquad
          x=\min(1,\sqrt{S/R}).
$$
Fix $0<\gamma<1$ and $A>0$. For $n^\gamma\le k\le An$,
$$
                  T(k,v)\le (C S)^k x^{-v}.                       \tag{1}
$$
In particular for $v=k+3$ this is
$$
                  \left(C\max\{S,\sqrt{RS}\}\right)^k
                    =\left(C\max\left\{\frac{k}{\log^2 k},
                                  \frac{\sqrt n\,k^{1/3}}{\log k}
                              \right\}\right)^k.                  \tag{2}
$$
The extra factor $x^{-3}$ costs at most a polynomial in $k$. Constants throughout may depend on the fixed parameters.

For every fixed finite number of colours there exist $c,c_1>0$ such that a **single colour** in every such colouring of the binary addition table of order $n=2^m$ satisfies, simultaneously for $n^\gamma\le k\le c_1 n$,
$$
                T_{=}(k,k+3)\ge(c\max\{S,\sqrt{RS}\})^k.         \tag{3}
$$
Here the table has $3n$ vertices. It is enough for the colour to have a fixed positive cell density. For arbitrary orders use a binary table of order in $(n/2,n]$ and isolated vertices to obtain the extremal lower bound for partial tables, or scale by a constant to use at most $n$ vertices in general linear systems. At the lower endpoint take $\gamma$ smaller if needed. Section 5 gives a Steiner triple system example. Consequently the logarithms of the maximum counts, also in the sense of maximizing over hosts after taking the worst colouring and then the largest monochromatic count, are
$$
           k\log\max\{S,\sqrt{RS}\}+O_\gamma(k)
$$
in the indicated range, for both the exact and at-most span conditions. The constants also allow dependence on the number of colours. For $R\le S$ the lower bound already holds in every positive-density host by [star growth (6)](star-growth.md) and tripartition. For $R>S$ we do not claim this for every such host.

More generally if $R\ge S$ and $\epsilon k\le v\le(2-\epsilon)k$ with fixed $0<\epsilon<1$, the binary table gives
$$
                      T_{=}(k,v)\ge (c S)^k x^{-v}.               \tag{4}
$$
This interval includes $k+3$ for all large $k$. These conclusions concern covered sets. Unrestricted configurations in [maximum.tex](maximum.tex) may contain isolated blocks with no covering triangle.

## 2. A weighted enumeration

It suffices to bound the sum of $x^{|\cup U|}$ over all covered $k$-block sets $U$ by $(CS)^k$. Each set counted in (1) contributes at least $x^v$. Use the following convention in an ordered construction. A choice introducing $j$ previously unseen vertices has weight $x^j$. The product is the desired weight. We may omit individual discounts, since $x\le1$. When a stage selects an unordered family of $b$ objects which can be added in every order, a uniform bound $D$ on the sum of next-choice weights gives a total at most
$$
                   D^b/b!\le C^k(D/k)^b,\qquad 0\le b\le k .
$$
Indeed every permutation gives the same product, and $k^b/b!\le\exp(k)$. This argument permits overlaps in vertices. At any stage discard histories that cannot give admissible sets. All bounds below use only the already specified objects and necessary constraints on such histories. There are polynomially many choices of the counts at all stages.

Here just one threshold is enough. Call a vertex heavy at selected degree at least $k^{2/3}$. Record the heavy set at cost $\exp(O(k^{1/3}\log n))=\exp(o(k))$, omitting the initial weight for its vertices. All of these vertices are in the final set. Take $H$ to be the selected blocks incident with a heavy vertex, $h=|H|$.

At any specified pivot, among blocks incident there at most $O(k)$ have one of their other two vertices already present, by linearity. The rest each get weight $x^2$. Thus the weighted sum is at most
$$
                  C(k+n x^2)\le C' k^{1/3} S .
$$
Here $n x^2\le k^{1/3}S$ and $k\le k^{1/3} S$ for large $k$. With at most $3k^{1/3}$ heavy vertices, after dividing the candidate bound by $k$ we get the base $C k^{-1/3} S$ for $H$.

Select the remaining blocks $P$ that complete any two blocks of $H$ to a loose triangle. Their unweighted base is $C h^2/k$ since any pair has boundedly many completions. In units of $S$ per block the excess factor from $H,P$ together is bounded by
$$
            k^{-h/3}(h\log k/k)^{2|P|}\le C^k.
$$
Indeed set $z=h\log k/k$ and use the finite supremum over $z\ge0$ of $-z/3+2\log\max(1,z)$, with the convention $0^0=1$ in the product.

## 3. Cover the rest in three stages

For the unselected blocks of $U$, use the following order **within a description of a fixed final set**. All covering triangles here are inside $U$.

1. Choose a maximal family of block-disjoint triangles using three new blocks each. Fix the entire family before passing to the next stage.
2. Now no triangle has three new blocks. Choose a maximal family of triangles with two new blocks and an old third block, requiring that the pairs of new blocks be disjoint across this family. The old pool for this stage is fixed at its beginning.
3. No triangle now has two or more new blocks. Since $U$ is covered, each remaining block completes two old blocks. Specify the set of remaining blocks, not witnesses for them.

Within stages 1 and 2 every ordering works. Maximal means inclusion-maximal. No choices need be canonical for the upper bound. These stages are an alternative to the minimal cover encoding of covered counts §2.

For stage 1 let $j$ be the number of old vertices in a candidate triangle. The whole old vertex set has size at most $3k$. The respective candidate bounds at $j=0,1,2,3$ and $j\ge4$ are
$$
                     O(n^3),\ O(kn^2),\ O(k^2n),\ O(k^2n),
                     \ O(k^3).
$$
Indeed the three internal points (the pairwise intersections) determine the triangle. A vertex is in $O(n^2)$ triangles. For two prescribed vertices there are $O(n)$ triangles. For two internal points choose the third. For an internal and an outer point on a common block, that block is fixed and one more internal point suffices. For an internal point opposite the outer one choose the block at the outer point. For two outer points choose the intersection of their two incident blocks. In the last two cases linearity then gives boundedly many completions. At $j=3$ we only use two of the three old vertices.

If at least four vertices are old, **three old ones suffice to determine the triangle up to bounded choices**. Use all internal points if possible. With two old internal points at least one of the two or more old outer points is on a block joining an old internal point to the missing internal point, determining the latter. With just one old internal point all three outer points are old, and the two on its incident blocks suffice. This proves the last bound.

Consequently the weighted sum of choices is at most
$$
       C(n^3 x^6+kn^2x^5+k^2 n x^4+k^2 n x^3+k^3)
                   \le C' k S^3.                                \tag{5}
$$
For $x=1$ use $n\le k^{1/3}S$ and $k=O(n)$. For $x<1$ the first term equals $kS^3$. The ratios of the second, third and fourth terms to the first are $k/(nx)$, its square, and $\log^3 k/\sqrt n$, all bounded since $n\ge k/A$. Also $k^3\le kS^3$ for large $k$. Thus stage 1 costs $O(S^3)$ per triangle apart from the common constant to power $k$.

For stage 2 there are at most $k$ choices of the old block. Through a fixed block there are $O(n)$ triangles, and at most $O(k)$ of them meet an old vertex off this block. Indeed a given outside vertex occurs with the block in $O(1)$ triangles, as in [covered counts §7.3](covered-counts.md). Thus the weighted candidate sum divided by $k$ is $O(n x^3+k)=O(S^2)$ since $n x^2\le k^{1/3}S$. The two new blocks can share vertices with those of previous additions.

Finally in stage 3 the two old blocks must meet at a light vertex. Otherwise the completion would have been in $P$. There are at most $3k^{5/3}$ such pairs by summing degrees in the old pool. Each has boundedly many completions. Thus the last base is $O(k^{2/3})=O(S)$ even ignoring all weights. Multiplying proves (1).


## 4. A fixed dense colour at every scale

Let $E$ be a subset of density at least $\delta>0$ in the Latin table
$$
      (a,b,a+b),\qquad a,b\in\mathbb F_2^m,\qquad n=2^m
$$
with three separate parts. For a finite colouring take any one largest class. By [graph triangle removal](https://arxiv.org/abs/1006.1300) on its shadows, $E$ contains $\Omega_\delta(n^3)$ loose triangles as in [triangle padding §3](triangle-padding.md). When $R\le S$, (3) follows from [star growth (6)](star-growth.md) at a sufficiently small upper endpoint, since $k^{4/3}\ge n\log^2 k$ in this case.

Now suppose $R\ge S$. In particular $k=o(n)$. Let $L$ be a power of two in $(k/(2\log k),k/\log k]$. Partition each part into cosets of a fixed subgroup of size $L$. Each ordered pair of cosets of the first two parts gives an order-$L$ subtable with symbols in their sum coset, and these subtables partition the **cells** of the whole table. Some subtable has density at least $\delta$ in $E$. Hence there are $\Omega_\delta(L^3)$ loose triangles of $E$ inside it.

Fix one internal symbol $t$ in at least $\Omega_\delta(L^2)$ of those triangles. Each has two arms at $t$ and a cross on the two opposite coordinates as in [star growth §2](star-growth.md). The crosses are distinct since each determines both arms at fixed $t$. Use the union of the supports of this entire list as a set $V_0$ of size $v_0\le 3L$. To fix the support, select one triangle of the list witnessing each vertex of $V_0$, and also one witnessing each arm in the list. This fixes a covered set $U_0$ of $d_0\le12L$ cells on exactly $V_0$ containing all arms. There are still $\Omega_\delta(L^2)$ unused crosses. Each can be added independently, staying on exactly $V_0$ and lying in a triangle with two of the fixed arms.

For any $\epsilon k\le v\le(2-\epsilon)k$ choose the unique $u\in\{0,\ldots,5\}$ giving integers
$$
       b=(v-v_0-11u)/6,\qquad q=k-3b-6u
                 =k-v/2+v_0/2-u/2 .
$$
This uses coprimality of eleven and six. For large $k$, both $b$ and $q-d_0$ are positive of order $k$. Outside $V_0$ first take a fixed collection of $u$ pairs of triangles, each pair sharing exactly one vertex, with all pairs disjoint from one another. Each pair uses six cells and eleven vertices. Such choices exist in $E$ by [triangle padding §2](triangle-padding.md). Then take $b$ more vertex-disjoint loose triangles, disjoint also from all earlier sets. Since $v=o(n)$ each step has $\Omega_\delta(n^3)$ choices. The possible unordered collections number at least
$$
                 (c n^3)^b/b!\ge(c' R)^{3b}.
$$
Add $q-d_0$ unused crosses to $U_0$. This gives at least
$$
            \binom{\lfloor c''L^2\rfloor}{q-d_0}
                    \ge (c''' S)^{q-d_0}
$$
choices since $L^2/k\gg S$. Here $\gg$ means bounded below by a positive constant multiple. The product counts distinct sets. Restrict to $V_0$ to recover the crosses, discard the fixed pairs outside it, and recover the other triangles from their components.

All cells are covered, the cell count is $q+6u+3b=k$, and the span is exactly $v_0+11u+6b=v$. As $3b=v/2+O(k/\log k)$ and $q-d_0=k-v/2+O(k/\log k)$, replacing the exponents by $v/2$ and $k-v/2$ costs at most $\exp(O_\gamma(k))$ using $\log n=O_\gamma(\log k)$. The product thus gives (4), and $v=k+3$ gives (3). The choice of colour was made before choosing $k,v$. The small subtable, pivot and fixed witnesses may vary with those parameters.

## 5. Steiner systems

The nonzero vectors of $\mathbb F_2^{m+2}$ with blocks $\{a,b,a+b\}$ for distinct nonzero $a,b$ form a Steiner triple system of order $4n-1$, by the unique third point for each pair. The three nonzero cosets of a codimension-two subspace give the full order-$n$ addition table after translation. Restrict any colouring to these transversal blocks and apply §4. All counted sets are actual sets of distinct blocks in the original system, with the same span and the same internal triangles. The full-system upper bound follows from (1) with $A=4$.

Thus along these orders the maximum over Steiner triple systems against worst fixed finite colourings also has the logarithmic value in §1. This construction establishes a lower bound for specified hosts. It does not show that arbitrary Steiner triple systems contain the dense small subtables used in §4. The lower bound for all dense hosts from star growth still applies to Steiner systems after tripartition in its own range.

### 5.1. All sufficiently large admissible orders

A direct application of [Bryant and Horsley, *A proof of Lindner's conjecture on embeddings of partial Steiner triple systems*](https://doi.org/10.1002/jcd.20189) gives the same extremal conclusion at every sufficiently large admissible order $N\equiv1,3\bmod 6$. See also the [statement of the embedding range](https://arxiv.org/abs/1911.02196). Use the largest power of two $n\le (N-1)/6$. The entire binary Latin table is a partial Steiner triple system on $u=3n$ vertices. The embedding theorem applies because $N\ge2u+1$. The colour chosen on the embedded table is still a single colour in the entire system. Since $n=\Theta(N)$, replacing $n$ by $N$ in (2)–(3) changes the bases by bounded factors and permits a smaller fixed upper endpoint $c_1 N$. The embedding is only an existence input for the selected host, exactly as in the different application in [maximum.tex](maximum.tex).

For full Latin squares of arbitrary sufficiently large order $N$, take the largest power of two $n\le N/2$. Complete the $n$ rows of the binary square to an $n$ by $N$ Latin rectangle using the first $n$ rows of a cyclic square on the other $N-n$ symbols in the new columns. After any $j<N$ rows, the bipartite graph of missing symbols by column is $(N-j)$-regular, so Hall's theorem gives the next row. This embeds the given table and the same scaling argument applies.

## 6. Checks

[DATA] The [checker](check_covered_span.py) uses the binary Steiner systems on seven and fifteen points. It passed 6,720 tests that four old vertices contain three determining the triangle, and 1,034 orders in 517 encodings. These used 1,938 three-new triangles, 395 two-new triangles and 393 one-new blocks. On an order-2,048 table with the colour class excluding symbols divisible by four, 36 exact constructions using a subtable of order 64 included 16,632 chosen crosses. Twelve outputs had $v=k+3$. All six correction residues occurred six times each. These tests cover finite reconstruction and span identities, not the asymptotic enumeration, the graph removal input or the external embedding theorem.
