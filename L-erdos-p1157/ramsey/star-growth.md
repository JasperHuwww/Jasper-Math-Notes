# Exact covered supports from logarithmic to linear sizes

[PROOF, provisional hand proof] This combines the graph search in [octahedron rims §5](../octahedron-rims.md) with a different graph on one star, the two bounded adjustments in [triangle padding §2](triangle-padding.md), and fresh vertices supported by sampled arms. It improves both (1) and the linear-scale count (3) of triangle padding in their respective ranges. The logarithmic argument below gives a smaller count than (1) there where both apply. No rank, centre, ordinary octahedron or four-cell hypothesis is used in the main theorem. No literature priority is claimed.

## 1. Statement

Let $\mathcal T$ be a list of distinct loose triangles of an order-$n$ partial Latin table $E$. Use
$$
          (a,j,t),\quad (i,b,t),\quad (i,j,c),
$$
with internal vertices $i,j,t$ and outer vertices $a,b,c$. No holes are required. Every loose triangle has this form, with distinct vertices in each part. Say that a set of cells is covered by $\mathcal T$ if it is a union of members of $\mathcal T$. Let $A_e$ count unordered such sets of $e$ distinct cells on exactly $e+3$ vertices. They need not be connected.

Suppose $|\mathcal T|\ge\delta n^3$ for a fixed $\delta>0$.

1. For every fixed $\lambda>1$ there are $C,c>0$ depending only on $\delta,\lambda$ such that
$$
       C\log n\le e\le cn \qquad\Longrightarrow\qquad
                   A_e\ge n^3\lambda^e .                         \tag{1}
$$
2. Suppose at least $\rho n$ vertices across the three parts each occur in at least $\beta n^2$ members of $\mathcal T$ in their **outer** role, with $\rho,\beta>0$ fixed. For fixed $\alpha,\epsilon>0$ and all sufficiently large $n$,
$$
      \alpha n\le e\le(\rho-\epsilon)n \qquad\Longrightarrow\qquad
                  A_e\ge (c' n/\log^2 n)^e.                      \tag{2}
$$
Here $c'>0$ may depend on all fixed parameters. The exponent in base $n$ is $(1-o(1))e$, optimal in its leading term by $\binom{n^2}e\le(\exp(1)n^2/e)^e$. Already $|\mathcal T|\ge\delta n^3$ gives a positive $\rho$ at $\beta=\delta/2$, by averaging since each outer load is at most $n^2$.
3. At half density with subcubic four-cell count one may take $\rho$ arbitrarily close to three for the family of all triangles on three outer holes. For arbitrary actual cell deletion of fraction $d_0<1/2$ one may take $\rho$ arbitrarily close to $3(1-3d_0+2d_0^2)$ in the surviving list, with the original holes. Thus (1) extends through the upper endpoint of (2) by overlap of ranges.

In any table with $\Omega(n^2)$ cells use all its loose triangles. These have positive density by the ordinary [graph triangle removal lemma](https://arxiv.org/abs/1006.1300) on the three shadows as in triangle padding §3. Distinct triangle supports are unnecessary here. In particular these results hold inside **one** class of a fixed finite colouring, with density-dependent constants. See §5 for the link application.

## 2. A small palette on a fixed star

At least one $Z$ vertex $t$ is internal in at least $\delta n^2$ listed triangles. At $t$ use the incident cells $(x,y,t)$ as vertices of a graph. A triangle with that internal vertex selects two arms and one cross $(x,y',c)$ using the row of one and label of the other. The cross symbol $c$ differs from $t$. Between two arms there are at most two such crosses. Keep one per pair, marking the graph edge by its actual cross cell. All cross cells are different because the row and label recover the ordered arms. There are at least $\delta n^2/2$ graph edges. Choose a palette of $L=\lceil 16/\delta\rceil$ cross symbols supporting at least $8n$ graph edges by averaging over the symbols. Retain the graph on this palette.

An ordered list of graph edges gives a sequence of covered sets by including each selected cross and the arms incident to the selected edges. For a nonempty prefix with $m$ graph edges, $w$ nonisolated graph vertices and $l\le L$ used symbols, the cell and vertex counts are
$$
          d=m+w,\qquad v=1+2w+l.
$$
Only the $Z$ vertices outside the pivot can be repeated among the extra coordinates. In particular the slack and the residual quantity of triangle padding §2 are
$$
          H=3+d-v=2+m-w-l,\qquad J=e-d-H=e-2m+l-2.             \tag{3}
$$

We order graph edges in short connected pieces with one unit of excess per piece. As long as at most $n$ graph edges have been consumed, the unused graph has a nonempty subgraph of minimum degree at least six by peeling low-degree vertices. This peeling is temporary. Take a breadth-first tree in a ball of radius $R=\lceil\log_2 n\rceil+1$. There are at least two nontree edges in this ball. Otherwise each vertex at depth below $R$ has at least four children, impossible by depth $R$. Take two such edges and the tree paths from all four ends to the root. This is a connected graph with one more edge than vertices, using at most $B=4R+2$ edges. Order its edges with connected nonempty prefixes and remove only these edges from the unused graph. Repeat. Each whole piece increases $m-w$ by at least one, since old vertices may recur. A partial connected piece can decrease it by at most one. At any prefix,
$$
                         m-w\ge\lfloor m/B\rfloor-1 .             \tag{4}
$$
The procedure can reach every $m\le n$.

For $C_0\log n\le e\le c_0n$ with $C_0$ sufficiently large and $c_0$ sufficiently small in terms of $\delta$, stop at the first $J\le3$. Use the formal initial $J=e-2$ at zero edges. Each drop is one or two, so $2\le J\le3$ and $m=(e+l-2-J)/2$. In particular $m\le n$, and $H\ge 20$ by (3)–(4) if $C_0$ is large enough. Apply [triangle padding §2](triangle-padding.md). Explicitly choose $u\in\{0,1,2\}$ congruent to $H-4J$ modulo three. Add $u$ pairs of triangles sharing one vertex and $J-u$ pairs sharing exactly one cell, otherwise disjoint from one another and the old vertices. Add $(H-4J-u)/3$ disjoint triangles. These adjustments are available in $\mathcal T$ since at most $e+3$ vertices are used and $c_0$ can be chosen small. The proof in triangle padding §2 uses the bounds $2n^2,4n$ on vertex degrees and codegrees and the bounds $3n,3$ on loads of a cell and of a cell with one outside vertex. All hold for this list too. The result has exactly $e$ cells and $e+3$ vertices.

To count, retain actual cells independently with probability $p=1/(2\lambda)$. With probability tending to one at least $\delta p^3 n^3/2$ listed triangles survive, by the mean and a variance bound $O(n^4)$ using the cell loads. Apply the preceding construction with that constant, increasing $C$ further so $2^e\ge2n^3$. Each output in the original host survives with probability $p^e$, and a covered output of the sample is an output in the host. This proves (1).

## 3. Fresh vertices with many choices

Call the vertices in the second hypothesis of §1 eligible. For an eligible vertex $z$ in $Z$, view each listed triangle with $c=z$ on its star at the opposite internal vertex $t\in Z$. The two incident arms at $t$ have an actual cross cell with symbol $z$. Each star supplies at most $n$ such crosses. Thus at least $\beta n/2$ pivots $t$ supply at least $\beta n/2$ crosses apiece. Use the same rule for eligible vertices in the other parts. Choose a constant number of pivots in each part so that all but $\epsilon n/4$ eligible vertices are served by at least one chosen pivot with this many crosses. Indeed independent uniform choices have miss probability at most $(1-\beta/2)^k$ at each vertex. Fix the choices and one successful pivot for each served vertex.

In each star independently sample its arms with probability $p=1/\log n$. For a fixed served vertex the crosses at its chosen pivot form a directed graph on arms with indegree and outdegree at most one by Latin uniqueness. Opposite arcs may both occur. Greedy choice gives a matching of at least $\beta n/8$ arcs after forgetting orientation. Each matched pair survives with probability $p^2$, independently for these disjoint pairs. Binomial tails and a union bound give simultaneously at least $\beta n/(16\log^2 n)$ surviving crosses per served vertex, with $O(n/\log n)$ sampled arms overall. The latter follows also by Markov with a sufficiently large constant. Discard arms not involved in any such surviving comparison. For each remaining sampled arm include one whole listed triangle witnessing its use. This leaves a fixed union $U_0$ of $O(n/\log n)$ cells with all the required arms. All vertices already touched, including pivots and any vertices on the extra cells, will be excluded from fresh choices.

## 4. Correct the initial slack once

We describe a deterministic enlargement of $U_0$ to $U$ on exactly $|U|+3$ vertices, keeping $|U|=O(n/\log n)$. The limited palette construction in §2 by itself saves only one vertex per logarithmic number of edges. For this step use a denser small set instead.

Put $r=\lfloor n/\log n\rfloor$. Outside $U_0$ there are still $\Omega(n^3)$ listed triangles, by the degree bound. A set of $r$ unused vertices contains $\Omega(r^6/n^3)$ such triangles by averaging. Since each cell occurs in at most $3n$ triangles, greedy selection gives $\Omega(r^6/n^4)\gg n/\log n$ cell-disjoint ones here. Add a fixed number $q=\lceil 10(|U_0|+r+1)\rceil$ of these triangles, reusing vertices freely. For this union the slack $H=3+d-v$ is at least $3+3q-2|U_0|-r$, which tends to infinity, and $H=O(n/\log n)$. Write $H=3a+4b$ with $a\ge0$ and $0\le b\le2$. Now use $b$ disjoint pairs sharing exactly one cell within each pair, and $a$ further disjoint triangles. Each pair spends four units and each single triangle spends three. The required choices are available by §2 since only $o(n)$ vertices are used. This gives $U$, covered by $\mathcal T$ and containing every required arm.

For $\alpha n\le e\le(\rho-\epsilon)n$, select any fixed set of $e-|U|$ served vertices outside the support of $U$. At each add any of its surviving crosses. Each adds exactly that fresh vertex, since the two other vertices are already in the two arms. Different fresh vertices thus give different cells, even across parts. All additions remain in triangles of the final set, since both arms witnessing each choice are present. They are recovered from the output by their fresh vertices. Hence
$$
            A_e\ge\left(\frac{\beta n}{16\log^2 n}\right)^{e-|U|}
                       \ge(c'n/\log^2 n)^e
$$
for a suitable constant, since $|U|\log n=O(n)=O_\alpha(e)$. This proves (2). In particular no matching theorem is necessary for the stronger linear count.

## 5. Half density and Ramsey applications

The outer role computation of [triangle padding §6](triangle-padding.md) bounds every typical outer load by $(1/8+o(1))n^2$. The full list has size $(1/8+o(1))n^3$. After actual deletion as in §1 at least $(p-o(1))n^3/8$ triangles on original holes remain with $p=1-3d_0+2d_0^2$. In each part these contribute that same total outer load. Exceptional vertices cost $o(n^3)$, so at least $(p-8\beta-o(1))n$ vertices in the part have outer load at least $\beta n^2$. Take $\beta$ small. Thus for any fixed $\epsilon>0$, (2) holds through $(3p-\epsilon)n$. This uses the original half condition and the original $N=o(n^3)$, with neither centre sign prescribed. In combination with (1), a sequence of sizes from $C\log n$ through this endpoint with total at most $d_0|E|$ can be packed edge-disjointly by successive deletion.

For an arbitrary fixed finite colouring of a positive-density partial $S(t,r,n)$ with fixed $2\le t<r$, use [triangle padding §7](triangle-padding.md). The same colour in a positive proportion of links has at least
$$
             c'' n^{t+1}\lambda^e
$$
monochromatic $e$-block sets spanning at most $(r-t)e+t+1$ vertices, for all $C\log n\le e\le c n$, with constants depending on the fixed parameters, density lower bound and $\lambda>1$. The count here is summed over those links. Each set has exactly $t-2$ common points and every block is in a loose triangle after the common points are removed. At $r=t+1$ the span is exact. On every fixed linear interval in this range use $c'' n^{t-2}(c'n/\log^2 n)^e$. The latter leading logarithmic exponent concerns the selected links. No conclusion for bounded $e$ at arbitrary fixed colour count follows from this argument.


## 6. The quadratic range with an upper bound on the span

If the span is only required to be **at most** $e+3$, the upper endpoint of (1) can be replaced by $c_1 n^2$ for some $c_1>0$. Apply the same thinning first. For the surviving family use §2 up to $c_0 n$ and above this take a set of $\lfloor c_0 n/2\rfloor$ vertices containing $\Omega(n^3)$ surviving listed triangles, by averaging. Inside this set take zero, one or two of the five-cell configurations of triangle padding §2 to give the correct cell count modulo three. This uses $5\equiv2\bmod3$. Then greedily add triangles cell-disjoint from all earlier choices up to exactly $e$ cells. At most $3en$ triangles are forbidden by earlier cells, which suffices for small fixed $c_1$. This entire set fits in the span budget. The same thinning expectation gives (1) on the longer interval and the same link argument gives the at-most version of §5 there, still with internal triangle coverage.

## 7. A larger count at intermediate sizes

Write $k$ for the number of selected cells in this section to avoid ambiguity in powers. For fixed $\gamma,\epsilon>0$ the lower bound (2) strengthens to
$$
     n^{1/2+\gamma}\le k\le(\rho-\epsilon)n
           \qquad\Longrightarrow\qquad A_k\ge (c k/\log^2 k)^k . \tag{6}
$$
In fact the construction works from $k\ge C\sqrt n\log^2 n$. Constants can depend on the fixed parameters. For $k$ in either range put $r=\lfloor k/\log k\rfloor$. Use the pivots of §3 with sampling probability $r/n$. The binomial tests now have means at least $\beta r^2/(8n)\gg\log n$, so all pass simultaneously with probability tending to one. There are $O(r)$ sampled arms and $\Omega(r^2/n)$ choices per served vertex.

The larger reserve in §4 is not needed. To produce positive slack outside $U_0$ use [triangle padding §3](triangle-padding.md) with sets of size $r$ in each part, on the remaining triangles. The number of cell-disjoint triangles there is $\Omega(r^3/n)$, which has diverging ratio to $r$. The allowed sets can be sampled from the original parts since triangles meeting $U_0$ were removed first. Take $q=\lceil 10(|U_0|+r+1)\rceil$ of these triangles. The added cells number $3q$ and the new vertices number at most $3r+2q$. Thus $H\ge 3-2|U_0|+q-3r\to\infty$ and is $O(r)$. Use the same disjoint adjustments as before to get $|U|=O(r)$ with exactly $|U|+3$ vertices.

Now choose **all** subsets of $k-|U|$ served vertices outside the support of $U$. At least $(\rho-\epsilon/2)n$ are available. The fresh vertices are recovered as the vertices outside the fixed support. The binomial factor is at least $(c_0 n/k)^{k-|U|}$ by the product formula. Together with the cross choices this gives
$$
      (c_1 r^2/k)^{k-|U|}\ge(c k/\log^2 k)^k ,
$$
since $|U|\log k=O(k)$. This proves (6). The matching [upper bound](covered-counts.md) applies from $k\ge c_0 n^{3/4}\log^{3/2}n$ for any fixed $c_0>0$, under internal triangle coverage.


## 8. Tests and scope

[DATA] [Checker](check_star_growth.py) includes 245 breadth-first searches and 2,976 prefixes in thinned star graphs of cyclic tables, with 296 exact outputs using the two bounded adjustments. On binary addition tables the three fresh vertex directions were used simultaneously in 15 constructions, with 51,302 cross options and 6,264 chosen fresh cells. The tests use small explicit thresholds and private coordinates for disjoint adjustments. They check the graph placement, exact spans, internal triangle coverage, Latin uniqueness and reconstruction. They do not prove the sampling probabilities, asymptotic density hypotheses or originality.


## 9. A growing palette and all polynomial sizes

[PROOF, provisional hand proof] The following improvement is for the lower endpoint in (6). Keep only the hypothesis $|\mathcal T|\ge\delta n^3$ of §1, with no centre or sign hypothesis. There are constants $C,c,c_1>0$ depending only on $\delta$ such that
$$
      C\log^2 n\le k\le c_1 n
            \quad\Longrightarrow\quad
      A_k\ge (c k/\log^2 n)^k .                                   \tag{7}
$$
In particular for **every** fixed $\gamma>0$ one has
$$
     n^\gamma\le k\le c_1 n
            \quad\Longrightarrow\quad
     A_k\ge(c_\gamma k/\log^2 k)^k .                              \tag{8}
$$
Combine this with §7 for the larger upper endpoint when the outer-load hypothesis holds. Both new estimates count sets on exactly $k+3$ vertices covered by the given list.

### 9.1. Many choices across fresh symbols

Take the simple graph on the arms of a single star as in §2, before restricting the palette. Pad with isolated vertices to $n$ vertices. It has at least $\delta n^2/2$ edges, and in each cross symbol the maximum degree is at most two and there are at most $n$ edges. Indeed each row and each column has at most one cell of that symbol.

Put $r=\lfloor k/\log n\rfloor$. Choose a uniform $r$-set of the vertices, writing $m_z$ for the number of induced edges in symbol $z$ and $Z=\sum_z m_z$. Then
$$
        \mathbb E Z\ge c_2 r^2,\qquad
        \mathbb E \sum_z m_z^2\le C_2(r^2+r^4/n).                \tag{9}
$$
For the second assertion, ordered equal-symbol pairs of graph edges that coincide, meet in one vertex, or are disjoint number respectively $O(n^2),O(n^2),O(n^3)$. Their respective inclusion probabilities are at most $(r/n)^j$ for $j=2,3,4$. Since $Z\le r^2$, some sample satisfies $Z\ge c_2 r^2/2$ and $\sum_z m_z^2\le C_3(r^2+r^4/n)$ simultaneously, by Markov on the latter and the positive lower bound on the probability of the former. Ignore all symbols with $m_z>K(1+r^2/n)$, for a sufficiently large constant $K$. At least $c_3 r^2$ edges remain for some $c_3>0$, by division of the second moment by the cutoff.

Retain only sampled arms appearing in these remaining edges. Witness each such arm by including one entire triangle of a remaining edge. This makes a covered set $U_0$ with at most $3r$ cells. Every remaining edge still has both of its arms in $U_0$. We postpone the choices of fresh symbols until after correcting the slack.

### 9.2. Enough excess at small cost

Outside the vertices of $U_0$ there are still at least $\delta n^3/2$ triangles from the list for large $n$. Build the graph of §2 on a star of this remaining family and keep the $L=\lceil\sqrt r\rceil$ most frequent symbols. This graph has at least $c_4 L n$ edges. After removing at most $n$ edges one can still peel temporarily to minimum degree at least $D=\lfloor c_4 L/2\rfloor$ for large $n$. Indeed the number of edges before peeling exceeds $Dn$. As in §2 find a breadth-first ball with two nontree edges at radius
$$
                   R_0=1+\lceil\log n/\log(D-2)\rceil .
$$
With at most one such edge each vertex before that radius would have at least $D-2$ children. The two edges and their paths to the root give a connected piece of at most $4R_0+2$ edges with one more edge than vertices.

Extract $10r$ such pieces, removing just their edges between searches. This is possible since $\log r\ge (\log k)/3$ for large $n$ in the stated range and
$$
               10r(4R_0+2)=O(r\log n/\log k)=O(k/\log k)=o(n).
$$
For their union use all incident arms and all selected crosses. This adds $O(k/\log k)$ cells and the graph parameter $m-w$ in (3) is at least $10r$, allowing repeated vertices across pieces. Only $L$ symbols other than the pivot are used. Thus the union of this addition with $U_0$ has slack $H=3+d-v$ at least $2+10r-L-2|U_0|$, which tends to infinity. Its slack is at most $O(k/\log k)$ as well. As in §4 spend it exactly using disjoint triangle pairs sharing one cell within a pair and disjoint single triangles. The fixed resulting set $U$ is covered, contains $U_0$, has $d=|U|=O(k/\log k)$ cells and exactly $d+3$ vertices. All of these choices precede the fresh crosses.

### 9.3. Count and decode

Add $k-d$ surviving edges from §9.1 as actual cross cells, each with a fresh symbol outside the support of $U$ and different from those already chosen. Even at the last step the total number of forbidden symbols is at most $k+3$. They exclude at most
$$
                        (k+3)K(1+r^2/n)\le c_3 r^2/2
$$
edges by making $C$ large and $c_1$ small in (7), since $k/r^2\le4\log^2 n/k$ and $k/n\le c_1$. Each addition contributes exactly one vertex and one cell and lies in a listed triangle with its two arms. The crosses are recovered as the cells outside the fixed set $U$. Hence the number of unordered outputs is at least
$$
        \frac{(c_3 r^2/2)^{k-d}}{(k-d)!}
        \ \ge\ (c_5 k/\log^2 n)^{k-d}
        \ \ge\ (c k/\log^2 n)^k ,
$$
since $d\log k=O(k)$. This proves (7) and (8). No lower bound on the number of crosses at **each** symbol is needed. The square-root scale in §7 arose from that requirement and from its way of correcting the slack.

[DATA] [Growing-palette checks](check_growing_palette.py) tested the exact collision expansion of (9) on 14,898 samples with 44 size choices, then combined a sampled star and a disjoint reserve star in five finite examples. They used 1,200 pieces, 399 trimmed edges and 150 fresh additions with the full coverage and span checks. The palette and degree constants are chosen for the small examples. The uniform range and order estimates in §9 are hand arguments.
