# Configurations from a growing mean number of equal rectangles

[PROOF, provisional hand proof] This uses only partial Latin uniqueness and the finite path inequality in [swap rims §3](swap-rims.md). There are no box or reversal assumptions. Positive ordinary octahedron **density** has stronger consequences at small sizes by [the metric route](metric-roadmap.md). Here even the mean multiplicity can grow arbitrarily slowly.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table of order $n$. Let $\mathcal N$ count ordered pairs of ordered rectangles with the same four entries at corresponding corners, including repetitions. Set
$$
                          \tau=\mathcal N/n^4\le n .
$$
This is $n$ times the usual density $\nu$. For a lower bound on $\tau$ one may count rectangle pairs with the word transposed instead, since the dot product of the word-count vector with its transpose is at most its squared norm. There is no need to identify the two counts.

Suppose that $k\ge2$ is fixed and $\tau/n^{1/k}\to\infty$. For every fixed $h\ge2$ and $l\ge0$ put
$$
                      e=6+(4k-2)h+4l .
$$
There are
$$
         \boxed{\quad\Omega_{k,h,l}(n^{5-h}\tau^{kh+l})
          \quad\text{sets of }e\text{ cells on exactly } e+5-h
                     \text{ vertices}.\quad}                        \tag{1}
$$
In particular all fixed $e\ge12k-2$ occur on at most $e+3$ vertices, and every fixed size $8k+2+4l$ occurs on exactly $e+3$ vertices. For example $\tau/\sqrt n\to\infty$ suffices for size 18 and all sizes from 22. For any fixed $\eta>0$, $\tau\ge n^\eta$ suffices for every sufficiently large fixed size.

If only $\tau\to\infty$ is assumed, then every integer
$$
           150+112\,\frac{\log(2n)}{\log\tau}\le e\le |E|            \tag{2}
$$
occurs on **at most** $e+3$ vertices for large $n$. The threshold in (2) is $o(\log n)$. The constructions through $3n$ work after arbitrary deletion of up to $n\tau/16$ cells in the original table. They also work inside a single class of any fixed finite colouring, with the parameter of that class at least a constant times $\tau$.

## 2. A graph at each ordered equal pair

Use the bipartite graph on $X^2,Y^2$ in which $(a,a')$ and $(b,b')$ are adjacent if
$$
                          E(a,b)=E(a',b')
$$
with both entries defined. The common entry is the edge colour. Each vertex sees at most $n$ neighbours. Each coordinate of the neighbour and its edge colour individually identify the neighbour at a given vertex.

The ordered four-cycles $q,p,i,j$ in this graph, with repeated vertices allowed, count $\mathcal N$. Here $q,i\in X^2$ and $p,j\in Y^2$. We can discard $O(n^4)$ cycles and assume the four row variables are distinct, the four column variables are distinct, and the four letters are distinct. Within the first rectangle a repeated row or column leaves at most $n^3$ choices, and an opposite repeated letter costs the same by fixing three coordinates. Each first rectangle has at most $n$ partners by specifying one coordinate in the second rectangle. For a coincidence between the two rectangles this coordinate is already specified. Repetitions internal to the second rectangle are covered by the same count in reverse.

At the fixed edge $qp$ make the local graph $G$ on the neighbours $i$ of $p$ and $j$ of $q$, inserting edge $ij$ for each retained four-cycle. Independently colour rows and columns each into two classes for the two copies, and letters into four classes for $qp,ip,qj,ij$. Require the indicated colours for each four-cycle, choosing palettes at this fixed edge to retain a constant fraction in expectation. Thus in any subgraph of $G$ all row variables are distinct, including the two of $q$, and the analogous fact holds for columns. Indeed among the $i$ the first coordinates are injective, the second coordinates are injective and the two lists are disjoint by colouring. The same holds for the $j$. The spokes $ip,qj$ have distinct letters. The rim edges $ij$ are properly coloured and their colours are disjoint from the other roles.

Write $D_{qp}=|E(G)|/n$. Over at most $n^3$ edges $qp$ we have $\sum D_{qp}\ge c n^3\tau$ eventually for an absolute $c>0$. Keep only edges with $D=D_{qp}\ge c\tau/2$, retaining half this bound. In their graphs remove vertices of degree below $D/4$, leaving at least $nD/2$ edges.

## 3. Many internally disjoint paths on the same pair

In a pruned local graph let $P$ be its symmetric normalized adjacency and $H=P^k$. Use path weights given by products of entries of $P$. By [swap rims (4)](swap-rims.md) the total weight of pairs of length-$k$ paths between the same endpoints whose concatenation with the second reversed is not a simple cycle with all edge colours different is
$$
                    o(\operatorname{tr}P^{2k})=o(\textstyle\sum H_{xy}^2).
$$
Indeed $D/n^{1/k}\to\infty$ uniformly. For $H_{xy}>0$ draw paths independently between $x,y$ with probabilities proportional to their weights. Discard endpoint pairs where the failure probability for two paths is greater than $1/(2h^2)$. The remaining sum of squares is at least $1/2$ eventually since $\operatorname{tr}P^{2k}\ge1$. At each such pair $h$ draws succeed simultaneously with probability at least $1/2$ by the union bound. Over the retained pairs,
$$
          \sum H_{xy}^h\ \ge\
           \frac{(\sum H_{xy}^2)^{h-1}}{(\sum H_{xy})^{h-2}}
                      \gg_h n^{2-h}.
$$
Here $\sum H_{xy}\le2n$ by the operator norm bound. Each tuple has product weight at most $(4/D)^{kh}$. Thus there are $\Omega_{k,h}(n^{2-h}D^{kh})$ ordered systems of $h$ paths of length $k$, internally disjoint with distinct ends, all rim colours different.

Attach $l$ more vertices one at a time by a single rim edge from the first end, avoiding all used vertices and rim colours. At most a bounded number of neighbours are lost for fixed parameters by proper colouring. This gives another factor $\Omega_{k,h,l}(D^l)$.

## 4. Counting cells and interpolating sizes

The rim now has $t=2+(k-1)h+l$ vertices and $r=kh+l$ edges. Include the $t$ spokes and $qp$. Each of the $1+t+r$ edges gives two actual cells, one in each copy. Their ordered row-column positions are distinct by the coordinate restrictions. The vertices number
$$
             4+2t+1+t+r=2(1+t+r)+3+t-r=e+5-h.
$$
Ordered descriptions cost a bounded factor at fixed parameters by assigning cell roles. Sum §3 and apply Jensen to $D^{kh+l}$, padding by zeros to $n^3$ terms. This proves (1).

For $h=2$ the sizes are $8k+2+4l$. For $h=3$ we have $12k+4l$ on only two more vertices. We may delete one cell or add one cell. For addition take a fresh neighbour $j$ of $q$ and just the **first** cell of its spoke. Its new column and letter are unused. This gives at least a constant times $D$ choices. For deletion any one specified cell can be recovered from the roles of the others, since every coordinate still occurs. Indeed the letters occur twice and each row and column has degree at least two. So the counts at $12k+4l-1,12k+4l,12k+4l+1$ are at least
$$
               \Omega_{k,l}(n^2\tau^{3k+l+s}),
                  \qquad s=0,0,1\ \text{respectively}.
$$
These three residue classes together with the $h=2$ class give the claim from $12k-2$.

## 5. A small subgraph with surplus

We prove (2) at one retained $qp$, allowing repeated rim colours. Use the pruned graph of §2 with minimum degree $m\ge c\tau/8$, and set $R=\lceil 2\log(2n)/\log\tau\rceil+1$. A breadth-first ball of radius $R$ has at least seven edges outside a breadth-first tree. Otherwise, each vertex at depth below $R$ has at least $m-7$ neighbours through tree edges, and so at least $m-8\ge\sqrt\tau$ children eventually. This would give more than $2n$ vertices.

Take seven such nontree edges and the tree paths from the root to their endpoints. This connected subgraph has $t\le1+14R$ vertices and $r=t+6$ edges. Its two copies with spokes and $qp$ give $2(1+t+r)\le18+56R$ cells. Even allowing repeated letters the number of vertices minus the number of cells is at most $3+t-r=-3$.

Extend the subgraph one edge at a time to the entire component, using an edge with an old endpoint until all component vertices occur. Then add the other components one by one in connected order. At every stage $r-t\ge5$, since the first edge of a fresh component decreases it by one and any complete component has positive surplus. Include the spokes of the current vertices. Each increment adds two, four or six cells and the vertex excess stays at most $-2$. For any intermediate requested size delete at most five cells from the next stage. This gives excess at most three. The first size is at most $130+112\log(2n)/\log\tau$ and the final one exceeds $3n$ eventually. Larger sizes are immediate.

## 6. Deletion and colours

Any specified cell occurs in at most $8n^3$ ordered rectangle pairs. Specify its slot, choose the remaining row and column in the same rectangle and one coordinate in the other. Thus deletion of $n\tau/16$ cells preserves at least half the count. One can use the original $\tau$ in the proof with smaller constants in §2. In particular any sequence of the allowed sizes of total at most $n\tau/16$ can be packed cell-disjointly.

For a fixed $b$-colouring, specify a colour for each of the eight slots retaining at least $\mathcal N/b^8$ ordered pairs. The eight slots form the vertices of a cube, with the row, column and letter variables on its edges. Split at one cube direction. Conditional on the four variables on that cut the two faces have independent internal summation variables. Cauchy bounds the count by the geometric mean of the counts obtained by reflecting one face or the other across the cut, copying all four of its colour requirements. The uncoloured table is the same at every slot. Keep the larger count and repeat in each remaining direction. Each step retains the previously imposed colour symmetries, yielding one monochromatic count at least $\mathcal N/b^8$. Work inside that colour thereafter. The constants for the deletion budget then use its own fourth moment.

These are sufficient conditions on a growing multiplicity. For example absence at $12k-2$ or at any larger fixed size implies $\mathcal N=O_k(n^{4+1/k})$ with the implicit constant also allowed to depend on the specified size. We do not obtain a contradiction for $O(n^4)$ pairs, nor a four-cell result at the thresholds used here.

## 7. A simultaneous saving in vertices

Here is a further uniform bound, still assuming only $\tau\to\infty$. Write $R$ as in §5 and $L=56R+18$. For every integer $L\le e\le |E|$ some $e$-set uses at most
$$
                          e+5-6\lfloor e/L\rfloor                  \tag{3}
$$
vertices. Thus, for example, at $e\ge2L$ the saving from $e$ is at least $e/L$. For $2L\le e\le |E|/n-4$ there are also sets on **exactly** $e+3$ vertices. More precisely, writing $b=2\lfloor e/L\rfloor-3\ge1$, their number is at least
$$
          \frac{(|E|-(e+3)n)^b}{b!}.                              \tag{4}
$$
This interval reaches $cn$ for dense tables. The range uses the vertex-cover observation in [prism components](ramsey/prism-components.md).

Keep one graph in §2 with $D\ge c\tau/2$. Repeatedly take the connected subgraph of §5 but delete only its rim **edges**. While at least $nD/2$ edges of the original graph remain, pruning temporarily at $D/8$ still leaves a nonempty graph, and $D/8-8\ge\sqrt\tau$ eventually. Thus the same $R$ suffices each time. This gives a list of edge-disjoint connected graphs, each with $r=t+6$. The final union has at least $nD/2$ rim edges. The spokes of its vertices and $qp$ are used only once, regardless of the intersections.

Start with $qp$, adding one graph at a time in connected edge order. After $b$ completed graphs the number of vertices of the rim union minus its number of edges is at most $-6b$. Within the next graph that difference increases by at most one since only the first edge can have two new endpoints. After $b$ full graphs the number of cells is at most $2+b(L-2)$. For $L\le e\le3n$ stop when the count first reaches or passes $e$. At least $\lfloor e/L\rfloor$ graphs have been completed, since that many graphs together with $qp$ use at most $e$ cells and each new edge strictly increases the count. If the last edge overshoots, trimming up to five cells naively would cost five in the excess. Instead consider its three possible types.

* With no new endpoint the last increment is two. If only one arm is needed its additional vertex cost is at most one.
* With one new endpoint take the spoke first, then the rim pair. The two spoke cells together cost at most three vertices and a single one at most two. The rim pair introduces at most one vertex.
* With two new endpoints take both spokes first, then the rim pair. The excess can increase by at most two over the previous stage. This case is possible only at the start of the graph.

For the last two cases a positive temporary increase must also account for $3+t-r$ before the step. At the start of the graph this is at most $3-6b$. Midway it is at most $4-6b$. Consequently the direct upper bound in a partial step is $5-6b$ as required. If the last graph completes exactly at $e$, use its completed bound. If its last step overshoots, the number of earlier graphs alone is at least $\lfloor e/L\rfloor$ by the same upper size bound. For $e>3n$ one may continue the construction to the end of the edge-disjoint list. Beyond its end (3) holds trivially since that end has $\omega(n)$ cells and the table has only $3n$ vertices.

To verify the exact version, start with the set in (3), which for $e\ge2L$ has at most $e-7$ vertices. For an arbitrary ordering of its cells let $v_i$ be the vertex count of the first $i$ and set $s_i=v_i+3(e-i)-(e+3)$. This nonincreasing integer starts positive, drops by at most three at a step and is negative already at $e-2$. Choose the last $i$ with $s_i\ge0$. Then $s_i\le2$ and $e-i\ge3$. Clear the used vertices from the host, take a fresh star of $1+s_i$ cells about one new row, then $e-i-1-s_i$ completely disjoint cells. The initial $v_i\le e-4$ vertices miss at least $|E|-(e-4)n\ge8n$ cells, so some new row still supports the required star. It saves exactly $s_i$ vertices from the disjoint budget by Latin uniqueness. The final count is $e+3$. At each disjoint step at most $e+3$ vertices have been used and the choices thus number at least $|E|-(e+3)n$.

In fact $s_i\le 2-6\lfloor e/L\rfloor+3(e-i)$ by (3), so $e-i\ge2\lfloor e/L\rfloor$. There are at least $b$ disjoint steps. Fix the prefix, the star and all but the last $b$ of the disjoint steps. The remaining order costs at most $b!$ descriptions, giving (4). For a deletion or colour class use the size of the remaining host in this exact-size statement.

## 8. Consequence for the reversal branch

The estimates on a subtable $U'$ in [swap rims §2](swap-rims.md) give $\tau(U')\gg J$. Indeed each ordered pair of distinct centres at one turn gives a pair of transposed rectangles. In the notation there the rows $a,d$ against the columns of $p,j$ give the four rim-square letters, and the rows of $p,j$ against $b,s$ give their transpose. The two ordered rectangles recover the data. There are $\Omega(n^4J)$ choices. The word-vector inequality in §1 finishes the comparison.

This implication is one-way. In particular (3) and the higher path counts also work after half deletion in that setting with constants adjusted. Formula (1) at $h=2$ recovers the fixed residue of swap rims, but the other residues there use extra cells supplied by the actual turns. The ordinary pair graph in this note does not assume those cells.

[DATA] [Checks](code/check_codex_octahedron_rims.py) include 217,949 ordered pairs on 28 partial tables, 300 path systems, 4,300 single-arm deletions, 3,448 connected prefixes and 76 exact restorations. These check the finite accounting only.
