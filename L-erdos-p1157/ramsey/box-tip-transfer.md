# Tips of triangles in synchronized projections

[PROOF, provisional hand proof for independent audit] This combines the two readings of a corner in [outer support §7](outer-support.md) with the inverse composition in [joint box labels §§5–6](joint-box-labels.md). It localizes the obstruction to high tip multiplicity to **the unmarked boxes themselves**. The hypothesis only needs good mass in one projection per index, and the lists can depend on the index. The only external extremal input for the transfer to grids is graph triangle removal.

## 1. Statement

Let $E,B$ be partial Latin tables of order $n$ on possibly different row and column sets, with a common entry set. A cell of $E$ has notation $(x,u,s)$ where $E(x,u)=s$. We can use row and output as inputs, label as entry. Suppose there are at most $n^3$ indices $i$, each with a subtable $A_i\subseteq E$ and partial injections $f_i,g_i$ on its rows and columns, such that
$$
   B(f_i x,g_i u)=E(x,u)\quad((x,u)\in A_i),\qquad
   \#\{i:f_i x=X\}\le C_0 n^2\quad\text{for each }x,X.            \tag{1}
$$
Only **one** of the two axes needs this load bound. For each $i,y,u$ let $\mathcal L_i(y,u)$ be a list of at most $L$ entries. Both $L\ge1$ and $C_0\ge1$ are fixed. A good occurrence in $A_i$ is
$$
             (x,u,s),\quad (y,v,s),\quad (x,v,b)
           \qquad x\ne y,\quad b\in\mathcal L_i(y,u).              \tag{2}
$$
One may further restrict these occurrences in any way. If the total good count over the indices is at least $\delta n^6$, then for all large orders
$$
               \boxed{\quad J(E)\gg_{\delta,C_0} L^{-2},\qquad
                              K(E)\gg_{\delta,C_0,L} n^4.\quad}   \tag{3}
$$
Here $K$ counts grids, and $J$ is the actual joint-label moment in [joint box labels (1)](joint-box-labels.md). The bound on $J$ permits growing $L$ with the order threshold depending only on $\delta,C_0$. The grid conclusion uses fixed $L$.

## 2. Selecting two indices

Write $Y=f_i y,V=g_i v,X=f_i x,U=g_i u$ in (2). For each key $(Y,V)$ the entry $s=B(Y,V)$ is fixed. Build the matching $M_i$ of pairs $(x,X)$ arising at this key in $i$. These are matchings by (1). Each pair recovers the good occurrence, since $Y,V$ have unique preimages and $x,s$ give $u$. Put $h=\delta/2$. For at least $h n^2$ keys we have $\sum_i|M_i|\ge h n^4$, by the upper bound $n^4$ per key.

At one such key retain edges of weight at least $h n^2/2$ in the union, with weight the number of indices containing the edge. Restrict each matching to this graph. The remaining mass is at least $h n^4/2$ and no weight exceeds $C_0n^2$. There are $\gg_{\delta,C_0} n^5$ triples $(j,x,X)$ such that $(x,X)$ is in the graph and $x,X$ are covered **separately** by $M_j$. This is [the matching list argument](../marked-octahedra.md) with the harmless factor $C_0$. To see it directly, pad to $n^3$ indices and sample $n$ of them uniformly with replacement. Each edge has one-draw probability $p\le C_0/n$, hence its chance of being sampled is at least $np/(1+C_0)$. The expected union has $\gg n^2$ edges, and with probability $\gg1$ so does the actual union. Add the sample positions as a third part to the graph, joining each position to both sides of its matching. Each distinct sampled edge supplies a generating triangle at one of its positions, edge-disjoint from the other generators. Triangle removal gives $\gg n^3$ graph triangles on this event. Their expectation is the claimed count times $n/n^3$.

Choose $i$ realizing the edge $(x,X)$, in at least $h n^2/2$ ways. Summing over the keys gives
$$
                      \gg_{\delta,C_0} n^9
           \qquad\text{records }(i,j,Y,V,x,X).                    \tag{4}
$$
There is no loss requiring the first occurrence to be good in $i$ and both coverings to come from good occurrences in $j$, since only such edges entered the matchings.

## 3. What the two coverings give

For fixed $i,j$ take $F=f_j^{-1}f_i$ and $G=g_j^{-1}g_i$. Use the subtable $D_{ij}$ of positions of $A_i$ whose image belongs to the image of $A_j$. At each of these positions $E(Fx,Gu)=E(x,u)$. Mark such a position $(x,v)$ when $E(x,Gv)$ is defined, and denote its joint label by $(E(x,v),E(x,Gv))$.

The $i$ occurrence of (4) has image
$$
                 (X,U,s),\quad (Y,V,s),\quad (X,V,b).             \tag{5}
$$
The $X$-cover in $j$ puts all three cells of (5) in the image of $A_j$. Indeed its first cell has entry $s$ at row $X$ and hence column $U$ by uniqueness in $B$. Its second cell maps to $(Y,V,s)$ by the key. Its third then maps to $(X,V,b)$. Thus all three original positions belong to $D_{ij}$.

The $x$-cover in $j$ need not be the same occurrence. Its first cell is $(x,u,s)$ since the row and entry are fixed in $E$. Its second is $(F y,G v,s)$ by the key. Its third is precisely $(x,G v,e)$, with $e\in\mathcal L_j(F y,u)$. So $(x,v)$ is marked, with joint label
$$
                       (b,e)\in
                    \mathcal L_i(y,u)\times\mathcal L_j(F y,u).   \tag{6}
$$
Neither other position needs a mark. Both triangles are genuine by the definition of good. In particular $x\ne F y$. For given $i,j$ the first triangle recovers the record by its images. This proves that (4) counts distinct composed corners with (6).

Write $\mu_{ij}(b,e)$ for the marked joint class sizes in this composed table and $J_*=n^{-9}\sum_{ij,b,e}\mu_{ij}(b,e)^2$. Given the index pair and $y,u,b,e$, the number $N$ of the records is at most $\mu_{ij}(b,e)$ by choosing $(x,v)$. Summed over $y,u$ it is at most $n\mu_{ij}(b,e)$ by choosing also $s$. Thus $\sum N^2\le n^{10}J_*$. The number of allowed keys $(i,j,y,u,b,e)$ is at most $L^2 n^8$. Cauchy in (4) proves
$$
                      J_*\ge c_{\delta,C_0} L^{-2}.                \tag{7}
$$
This repeats the finite argument of [outer support (10)](outer-support.md) with $n^6$ indices and a mark required at only one corner. No identification of $i$ and $j$, or of their lists, was used.

## 4. Return to actual boxes

Retain **whole** large joint classes without greedy splitting. Write $a n^9$ for a lower bound in (4) with $0<a\le1$ depending only on $\delta,C_0$. Keep classes of size at least $an/(2L^2)$ in each composition. By $N\le\mu_{ij}(b,e)$ and the bound $L^2n^8$ on the number of allowed keys, the loss is at most $an^9/2$ records. Each marked position contributes at most $n$ records for its index pair, by the choice of $s$. Thus the kept tables have total area $\ge an^8/2$, **independent of $L$**, and each uses at most $2L^2 n/a$ joint labels.

Count ordered rectangles in the kept tables allowing repetitions. Two applications of Cauchy within a table and Jensen over $n^6$ padded indices give at least $\rho n^{10}$ rectangles, $\rho=(a/2)^4$. A first corner $(x_0,u_0)$ gives a genuine anchor $\lambda=((x_0,Fx_0),(u_0,Gu_0))$ of the paired graph of $E$. The two adjacent corners place the opposite corner inside its box, and the latter is marked with its very same joint label in $E$. Given $\lambda$, there are at most $C_0 n^5$ possible index pairs by choosing $i$ and prescribing $f_j(Fx_0)=f_i x_0$. For fixed indices and anchor the opposite corner determines the rectangle.

Write $\mu_\lambda^E$ for actual joint class sizes. The rectangles with $\mu_\lambda^E(b,e)<\eta n$ at their opposite corner number at most
$$
                n^3\, C_0 n^5 (2L^2 n/a)\,\eta n.
$$
Take $\eta=\rho a/(4C_0L^2)$. At least $\rho n^{10}/2$ rectangles remain. Each marked occurrence in an actual box comes from at most $C_0 n^5$ rectangles, by the index bound again. Consequently
$$
                  J(E)\ge \eta\rho/(2C_0)
                         = a^9/(2048 C_0^2 L^2).                   \tag{8}
$$
Now [joint box labels §2](joint-box-labels.md) gives $\Omega_{\delta,C_0,L}(n^4)$ grids. The constants in the final triangle removal step depend on the moment. The proof of (8) itself needs no removal after (4).

## 5. Consequences and limitations

Take as indices the ordinary **unmarked** boxes in [synchronized boxes §1](synchronized-boxes.md), let $B=E$ and take $A_i$ to be the full first projection of the paired edges in a box. A prescribed row pair has at most $n$ choices of anchor column pair and then $n$ choices of anchor row pair. This proves (1) with $C_0=1$. The argument even works in the mixed paired graph of $E,B$ with equal entries: its two vertex sets are pairs of rows and pairs of columns, and the same degree and injectivity arguments apply.

Write $m_i(y,u,b)$ for the number of ordered loose triangles in $A_i$ as in (2), before the list restriction. If $K(E)=o(n^4)$ then
$$
     \sum_{i,y,u}\max_b m_i(y,u,b)=o(n^6),\qquad
                   \sum_{i,y,u,b}m_i(y,u,b)^2=o(n^7).             \tag{9}
$$
Take one maximizing entry per pair for the first claim. For the second, $\sum_b m_i(y,u,b)\le n$. Conversely the second implies the first by Cauchy. These assertions are uniform over families satisfying (1) with fixed $C_0$, including subfamilies. The first claim also shows that any lists with $O(n^5)$ triples in total across all indices capture $o(n^6)$ occurrences. Indeed the fibres larger than $M$ have at most $O(n^5/M)$ keys and cost at most $O(n^6/M)$, and the other fibres cost at most $M$ times the first sum of (9). Let $M$ tend to infinity after taking the limit in $n$.

Let $E^+$ be any larger partial Latin table extending $E$ at the same order. For fixed $\gamma>0$ the entries with $m_{E^+}(y,u,b)\ge\gamma n$ give lists of size at most $1/\gamma$ per pair. In particular
$$
    \sum_{i,\omega}m_i(\omega)\,1_{\{m_{E^+}(\omega)\ge\gamma n\}}
                 =o(n^6),\qquad
    \sum_{i,\omega}m_i(\omega)m_{E^+}(\omega)=o(n^7).              \tag{10}
$$
For the second inequality split at $\gamma n$ and then let $\gamma\downarrow0$. One may even choose a different extension $E_i^+$ of $A_i$ for each index. The index-level selection of **either** list is made before the two matchings are combined. This covers extensions sharing the same three parts even if their entries disagree away from $A_i$.

If the ordinary Latin octahedron density of $E$ is bounded below, then $\sum_i|A_i|\gg n^5$ for the ordinary boxes by [synchronized boxes (1)](synchronized-boxes.md). Thus $\gg n^3$ boxes have fixed positive area. Equations (9)–(10) give a dense subtable of $E$ with arbitrarily small normalized prism mass and negligible occurrence mass on high host tips. In fact all except $o(n^3)$ indices satisfy these estimates individually with the denominators divided by $n^3$, by a slow diagonal or by taking square roots of the normalized global errors. Every dense restriction of such a projection satisfies the same upper estimates. On a subsequence where the octahedron density tends to zero one may instead take $E$ itself, by [prism overlap (2)](../prism-overlap.md) and Cauchy for (10). The conclusion on dense marks thus has a purely combinatorial proof. Sparse four-sets, or a subcubic count on a single reciprocal orientation, imply the required grid scarcity by [grid crosses](grid-crosses.md).

In particular, if every positive-density restriction of a dense table has normalized prism mass bounded below in terms of its density, there are $\Omega(n^4)$ grids. First use the hypothesis on the table to give positive octahedron density. Then use it on all the dense first projections, contradicting (9) on any subsequence with sparse grids. This proof uses neither inverse theory nor a group law. It does **not** give the maximum-tip conclusion (12) in [prism chart](prism-chart.md). A single tip per index, even of linear multiplicity, accounts for only $O(n^4)$ good occurrences across all indices. Nor does (9) imply that $E$ itself has negligible prism mass, as witnessed by [the doubled group example](grid-transfer.md). The argument does not handle arbitrary sparse witnesses without (1).

## 6. Finite tests

[DATA] [check_box_tip_transfer.py](check_box_tip_transfer.py), seed 1157760, used 15 source/target pairs of orders three to five, independently thinned isotopes, thinned projections and index-dependent lists. Across 923 indices the tests generated 23,683 good triangles. They checked 1,477,216 records with both coverings, of which 1,065,015 used distinct edges of the second matching. On 2,402 records at least one of the two marks not required by the proof was absent. The checks included the two bounds for $N$, recovery of both tips and the actual anchor, and 17,172,786 returns of ordered rectangles, including repetitions. The tests use all available covers without the asymptotic heavy-edge selection. They do not prove the graph removal lower bound.

## 7. Slowly growing lists

[PROOF, provisional hand proof] The argument gives a stronger quantitative statement than one would get by using the scalar $J$ bound alone. Keep $\delta,C_0$ fixed. With the notation of [outer support §4](outer-support.md), under (1)–(2) and the good count hypothesis one has
$$
      K(E)\ \ge\ \frac{c_{\delta,C_0} n^4}
       {\operatorname{tw}(\lceil C_{\delta,C_0}+C\log_2(L+1)\rceil)}
                            -O_{\delta,C_0}(n^3),                 \tag{11}
$$
where $C$ is absolute. In particular for $1\le L\le 2^{c\log^* n}$ with sufficiently small absolute $c>0$ this gives $n^{4-o(1)}$ grids. The constants controlling the good count and the row load must stay fixed.

Indeed, before squaring to get (8), at least $\rho n^5/(2C_0)$ actual marked occurrences belonged to joint classes of size at least $\eta n$, with $\eta=\rho a/(4C_0 L^2)$. There are $\gg_{\delta,C_0} n^3$ actual anchors with $\gg_{\delta,C_0} n^2$ such positions, each with at most $1/\eta$ times $n$ such joint classes. Discard anchors with equal coordinates in either endpoint at cost $O(n^2)$ anchors because the other endpoint then also has equal coordinates. In each remaining box split rows and columns of the original table independently into two parts. Require that each of the two paired vertices of a marked position have first coordinate in the first part and second coordinate in the second part on its axis. They have distinct coordinates by Latin uniqueness and the nondiagonal anchor. Thus some split retains at least a sixteenth of the positions. Only their number and the **original** number of classes matter.

Batch the surviving joint classes by at most $n$ classes, and in a largest batch there are $\gg_{\delta,C_0} n^2/L^2$ positions. Put a generating graph triangle on each position and its class. The generators are edge-disjoint since each class is a matching. Apply [Fox, Theorem 1](https://arxiv.org/pdf/1006.1300#page=3) on $3n$ padded vertices with deletion fraction a sufficiently small fixed multiple of $L^{-2}$ depending on $\delta,C_0$. This gives $\gg n^3/\operatorname{tw}(\lceil C_{\delta,C_0}+C\log_2(L+1)\rceil)$ graph triangles per selected anchor, including at most $n^2$ generators. Each other graph triangle gives the three positions in [joint box labels (3)](joint-box-labels.md) on separated pairs. They give a grid as there, and an ordered grid determines the three positions by Latin uniqueness. At most $n^2$ anchors and boundedly many orderings give any one grid. This proves (11).

In consequence, for any fixed $\xi>0$, the assumption $K(E)=O(n^{4-\xi})$ implies for every family (1)
$$
      \sum_{i,y,u}\ \sum_{b\text{ among the largest }L\text{ at }i,y,u}
                      m_i(y,u,b)=o(n^6),
               \qquad L=\lfloor 2^{c\log^* n}\rfloor .             \tag{12}
$$
One may equally use tips of multiplicity at least $n/L$ in separate ambient extensions as in §5. This rate does not follow here from qualitative grid scarcity alone. We do not pass through the hypergraph removal steps at the vanishing grid density in (11).

