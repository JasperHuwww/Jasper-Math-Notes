# Five swaps in an odd signed Latin table

[PROOF, provisional hand proof] We work with the second model of [checker lift §1](checker-lift.md), but need just the signing in **one** orientation. This is a restriction on the intercalate fraction of the almost complete base. The final bound is a strict improvement on $3/4$ in §7. We use the notation for $f_2$ in [odd row sums](ramsey/odd-row-sums.md). The five-swap inequality itself needs no pair dichotomy.

## 1. Statement

Let an order-$m$ partial Latin table with $H$ holes carry signs on all its filled row-column positions. Assume every fully occupied nontrivial matched rectangle in this projection has sign product $-1$. Write $f(s,t)$ for the fraction of all $m$ rows lying on intercalates between $s,t$ when $s\ne t$, and set $f(s,s)=0$.

For five independent uniform labels $s_1,\ldots,s_5$,
$$
 \boxed{\quad
  \mathbb E\left(1-\sum_{i<j}(1-f(s_i,s_j))\right)_+
                   \le 5H/m^2+5/m .\quad}                       \tag{1}
$$
In particular for $H=o(m^2)$ and fixed $0<\theta<1/10$ the graph of pairs with $f\ge1-\theta$ has $o(m^5)$ copies of $K_5$. Every subset of size $\Omega(m)$ therefore has internal density at most $3/4+o(1)$ in this graph. With the short cycle comparisons of [odd row sums §5](ramsey/odd-row-sums.md), the **mean** of $f$ on each such subset is at most
$$
                               13/16+o(1).                         \tag{2}
$$
In particular the number of intercalates in the whole table is at most $(13/64+o(1))m^3$. For proof independence we spell out the inputs for the pair comparison below. No lower bound on $f$ is assumed or obtained.

## 2. A signed return

Work on the disjoint union of row and column vertices. A letter $s$ interchanges the endpoints of each occupied $s$-edge. The move is partial, and its sign in either direction is the sign of that edge. A walk has sign the product of its step signs. Two consecutive letters $s,t$ can be swapped with unchanged endpoint and reversed sign whenever their initial vertex lies on an $s,t$ intercalate. This works from either part on exactly $m f(s,t)$ starts there. Repeated equal letters cancel with sign $+1$ wherever defined.

For the swap tests only, complete each labelled matching separately by an arbitrary bijection between its unused vertices with sign one. The completed permutations need not be mutually disjoint. Require every successful test to occur on an **original** intercalate. For fixed labels start at a uniform row and consider the doubled word in traversal order
$$
                         12345\,12345 .
$$
Move the second $1$ left through $5,4,3,2$, cancel the two $1$'s, and continue in order. There is one swap for each unordered pair of indices. For each of these ten formal swaps the prefix leading to it is a bijection onto one part. The probability of failure is thus exactly $1-f(s_i,s_j)$ for that swap. The union bound suffices.

If no test fails, the completed walk returns to its start with sign $+1$ since ten is even. All ten steps of the initial walk are actual. To see the domain check, track the occurrences. A successful swap replaces two actual edges by two actual edges. All other occurrences retain their edges at that step, and also at a cancellation unless themselves cancelled. The two cancelling copies traverse the same edge. In every cancelling pair at least one copy has participated in a successful swap before cancellation. For the last pair, the first $5$ participated in the very first swap. Thus an added edge could neither be swapped nor be cancelled without a failure. Only the original table is used from now on.

## 3. Five ordinary rectangles

Let $v_0,\ldots,v_{10}=v_0$ be the resulting original walk on success. Write $a_i$ for the sign of its step $i$ and use the symmetric notation $F(u,v)$ for the sign of an occupied edge, in either order. For $0\le i<5$ compare the two parallel occurrences of step $i+1$. If they are different edges of the matching and the two other positions are occupied, then
$$
          F(v_i,v_{i+5}) F(v_{i+1},v_{i+6}) a_{i+1}a_{i+6}=-1 .     \tag{3}
$$
Indeed the two copies are traversed in opposite part orders. Multiplying the five equalities would give sign $-1$ for the doubled word because the diagonal factors cancel, using $F(v_5,v_{10})=F(v_0,v_5)$. This contradicts §2.

Count holes at the five positions $v_i,v_{i+5}$. On an actual walk, for each fixed $i$ the first five labels in cyclic order from step $i+1$ determine this length-five path from $v_i$, and these are all five indices exactly once. Prescribe the hole and the first four labels of the path. The last label is determined if there is an actual edge to the prescribed endpoint. Inverting the prefix recovers $v_0$. Thus the total charge for this index is at most $Hm^4$ among the $m^6$ labelled starts.

The two matching edges of (3) coincide only if $v_{i+1}=v_{i+5}$. The intervening path uses four different indices. Prescribe $v_{i+1}$, the first three of them and the remaining unused label. Closing the path determines the fourth, and again the prefix determines $v_0$. This costs at most $m^5$ starts per index. Together these bounds upper bound the probability of swap success by the right side of (1). The conditional lower bound from §2 proves (1).

## 4. Edge density

A five-clique in the threshold graph contributes at least $1-10\theta$ in (1). To see the asserted edge density bound without a graph removal input, sample $k$ distinct vertices uniformly in any fixed positive fraction of the label set. With probability tending to one the induced graph has no five-clique, for every fixed $k$. A graph on $k$ vertices of clique number at most four has at most $3k^2/8$ edges. Indeed maximize the quadratic sum of products of vertex weights across edges for nonnegative weights of total one. Move the weight of one of any two nonadjacent positive vertices to the other without decreasing the sum. At termination the sum is at most $(1-1/4)/2$ by Cauchy. Compare to uniform weights. Taking expectations on the sample and then sending $k$ to infinity proves the $3/4$ bound.

## 5. The pair comparison used in (2)

Here is a short check of the local inputs of [odd row sums](ramsey/odd-row-sums.md) and [odd short](ramsey/odd-short.md) in the form needed. Write $\epsilon>0$. We claim that up to $o(m^2)$ ordered pairs
$$
               f(s,t)>1/4+\epsilon\ \Longrightarrow\
                                    f(s,t)\ge1-\theta .            \tag{4}
$$
One may discard labels having more than $o(m)$ holes and rows and columns having more than $o(m)$ holes, choosing a sufficiently slow tolerance. This discards $o(m)$ objects of each kind. Denote by $P$ the successor on rows, moving by $t$ and returning by $s$. In an $s$-indexing normalize each column sign so its $s$ entry is positive, leaving unindexed columns unchanged. Call the resulting matrix $A$, using zero on holes. Write $r_i=A_{i,Pi}$. Distinct typical rows are orthogonal up to $o(m)$. Match the common labels at those two rows. The products of the two row signs on the source and target columns of each arrow cancel when both crosses exist. Row holes and missing arrows cost $o(m)$ terms. Each typical row has squared norm $m-o(m)$.

For distinct rows on disjoint pieces of the successor relation with the needed crosses present, the two matched tests give
$$
                        A_{Pi,j}=r_i r_j A_{i,Pj}.                \tag{5}
$$
In fact the test at $s$ makes $A_{Pi,j}=-A_{j,Pi}$, and the test at $t$ gives the other factor. On every two-cycle $r_j r_{Pj}=-1$.

Take seven distinct successive $s$-indexed rows $i_0,\ldots,i_6$ with all these rows and their indexed columns typical. On every two-cycle disjoint from this path with both cross blocks intact, iterating (5) twice gives
$$
                A_{i_{a+2},j}=-r_{i_a} r_{i_{a+1}} A_{i_a,j}.
$$
Only $o(m)$ two-cycle columns are lost by typicality and each cycle having size two. Take the four even-position rows with signs chosen recursively by this last equation. Their sum has squared norm $4m+o(m)$ by row orthogonality and at least $16(f(s,t)m-o(m))$ by agreement. This excludes the path when $f(s,t)>1/4+\epsilon$. Except at $o(m)$ starts the seven steps use typical indexed vertices whenever distinct, since the partial successor is injective and loses only $o(m)$ domain at each step. Thus all but $o(m)$ rows lie on cycles of lengths two through six.

On a typical three- or five-cycle, (5) iterated twice and then around the odd cycle forces $+1=-1$ against an intact two-cycle. Indeed the product of the $r_{i_a}r_{i_{a+1}}$ over the two-step orbit is one. On a typical six-cycle use only the three even positions. Their signed sum has squared norm $3m+o(m)$ and at least
$$
                    9 f(s,t)m+(1-f(s,t))m-o(m)
$$
by agreement on the intact two-cycles and oddness on every other column outside the row holes. This too is impossible.

Finally a typical four-cycle with all sixteen positions present has $\prod r_i=-1$. Index by $0,1,2,3$ cyclically. The product of $A_{i,1-i}$ is $+1$ by the skew test at $s$ on two disjoint pairs. In the $t$ indexing there are two fixed positions and one swapped pair, giving $-\prod r_i$. But the twice iterated (5) against an intact two-cycle gives $\prod r_i=+1$. For the damaged four-cycles sum the exceptional count over all ordered $s,t$. A missing position must have offset $2$ or $-1$. In the first case its endpoints are joined by a path of label sequence $t,s,t$, and in the second by $s,t,s$. Given a hole and the repeated label, the first and last edges are determined and so is the middle label. Thus at most $2mH$ cycles are charged, with four rows each. This is $o(m^3)$, permitting exclusion of $o(m^2)$ exceptional label pairs to leave only $o(m)$ rows on damaged four-cycles. This proves (4).

Using (4) and §4 on any subset of positive limiting fraction gives the mean at most $3/4+(1/4)(1/4+\epsilon)+o(1)$. Send $\epsilon$ to zero to obtain (2). Each intercalate contributes four ordered samples of a symbol pair and initial row, giving the count asserted in §1. No claim is made that the bound is sharp.

## 6. A weighted bound of three quarters

The following improves (2). For $H=o(m^2)$, uniformly on any subsets $U$ of labels of size at least $\delta m$ for fixed $\delta>0$,
$$
                  \frac{1}{|U|^2}\sum_{s,t\in U} f(s,t)
                                \le 3/4+o(1).                    \tag{6}
$$
Call a pair high if $f\ge1-\theta_m$, choosing $\theta_m\downarrow0$ sufficiently slowly in (4). Outside $o(m^2)$ exceptions all remaining weights are at most $1/4+o(1)$. By (1), outside $o(m^5)$ exceptions every five vertices have total weight at most $9+o(1)$. Use uniform errors going to zero throughout.

Sample $k$ distinct vertices as in §4. With high probability all the stated restrictions hold in the sample. In any induced subgraph of order $l$ with a high four-clique, the sum from any outside vertex into this clique is at most $3+o(1)$. The same bound holds on its own vertices. Hence one of its four members has weighted degree at most $(3/4+o(1))l$. If there is no such clique then the high graph has ordered edge count at most $2l^2/3$ by the weight argument in §4, and the same degree conclusion holds by averaging over the whole subgraph. Remove a vertex of this degree and iterate. Doubling the sum of removed degrees, then taking expectation and sending $k$ to infinity gives (6).

The near-equality case uses the following three-class obstruction. It only needs the *unsigned* swaps between different classes and the impossibility of a monochromatic matched rectangle in the original signing. In particular it works for more than two fixed colours if the uniform swaps are given separately.

## 7. A strict bound, also on restrictions

For each fixed $\delta>0$ there is $\eta(\delta)>0$ such that in (6) one can replace $3/4$ by $3/4-\eta(\delta)$. In particular the entire table has at most
$$
                          (3/16-\eta_0)m^3                        \tag{7}
$$
intercalates for an absolute $\eta_0>0$ and all sufficiently large orders along the sequence. We use [three moves §§1–4](three-moves.md), which uses partite tetrahedron removal.

Suppose along a subsequence some such sets $U$ of order $l$ have mean tending to $3/4$. Almost every vertex has weighted degree at least $(3/4-o(1))l$. In general, if the limiting upper bound on the ordered mean of nonnegative weights is $p$ on every linear subset and is attained on the whole set, there cannot be linearly many vertices of degree below $(p-\gamma)l$ for any fixed $\gamma>0$. Removing a fraction $\lambda>0$ of such vertices leaves weight at least $(p-2\lambda(p-\gamma)-o(1))l^2$, contradicting the upper bound $p(1-\lambda)^2 l^2+o(l^2)$ for small enough fixed $\lambda$. We apply this observation twice.

If the high graph has $\Omega(l^4)$ four-cliques, select one with all four weighted degrees at least $(3/4-o(1))l$. Require also that the five-vertex bound of §6 hold with all but $o(l)$ fifth vertices, and on each triangle of the clique with all but $o(l^2)$ pairs of further vertices. These requirements discard $o(l^4)$ choices by averaging. Almost every vertex outside this clique must be high to exactly three of its members. Indeed the four weights sum to at most $3+o(1)$ on typical vertices and attain that bound in mean. Two or fewer high edges give at most $5/2+o(1)$ by the pair comparison, and we may choose the clique avoiding the exceptional pair degrees as well. Split these vertices by the missing fourth member. Within each of the four classes almost all weights are $o(1)$, since two vertices together with their three common high neighbours already have nine high edges. If the class proportions are $\lambda_i$, this gives
$$
                        3/4\le 1-\sum_i\lambda_i^2+o(1).
$$
Hence every class has proportion $1/4+o(1)$ and the mean weight between each pair tends to one.

Otherwise pass to a subsequence with $o(l^4)$ high four-cliques. By sampling as in §4 the high graph has ordered edge density at most $2/3+o(1)$ on every linear subset. Attainment of the weighted bound forces high density $2/3+o(1)$ on $U$. The degree observation gives high degree at least $(2/3-o(1))l$ at almost every vertex. There are $\Omega(l^3)$ high triangles by counting common neighbours across high edges with these degrees. Take one with the three stated degrees, having only $o(l)$ common high neighbours and with each of its edges in $o(l^2)$ high four-cliques. Almost every vertex is high to exactly two of the three. Within each class given by its missing neighbour the number of high edges is $o(l^2)$, by the condition on the other two anchors. The same sum of squares argument, now on high edges, forces the three classes balanced and all cross densities tending to one.

In either case any three of the classes contradict [three moves (1)](three-moves.md) by colouring with the given signs. A monochromatic rectangle has positive product. This proves the strict bound. A diagonal selection gives uniformity in the sequence, since a failure of uniformity would give $m\to\infty$, $H/m^2\to0$ and mean tending to $3/4$ on some such subsets. Neither proof gives a positive lower bound on intercalates from oddness.
