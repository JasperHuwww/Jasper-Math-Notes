# Alternating paths of two-square flags

[PROOF, provisional hand proof] This gives a new computable sufficient test for the full Steiner system in [Pasch orientations §1](pasch-orientations.md) and a bounded-length constraint in the whole-host equality case. It does not show a uniform gap below $5/26$.

## 1. A graph intrinsic to the selected Pasches

Take an STS of order $n>3$ and any selection of good Pasches as in [Fano roots §§5,9](fano-roots.md). Use the three matchings outside each block $B$ and the square graph on its letters at each outside point. If a flag has two selected squares, the two edges of the square graph have a common letter, called its centre. For $B=\{s,x,c\}$ form a graph $L_{B,c}$ on the outside points with **exactly** two selected squares and centre $c$. Include the matching edges of $s$ and $x$ induced by those vertices. Repeat for all choices of centre on every block. The graph is simple of maximum degree two. Each cycle has even length by alternation. Write $O$ for the total number of path components of odd **vertex** count, including isolated vertices. Equivalently $O$ is the minimum number of vertices left unmatched over the disjoint union of these graphs. No orientation is needed to compute it.

Let $D_1,D_2$ be the two deficits of [Pasch orientations (3)](pasch-orientations.md). We have the finite inequality
$$
                             O\le D_1+D_2.                         \tag{1}
$$
In fact let $\mathcal A$ be the free triples with no outdegree-two vertex and $m(f)$ the number of missing arrows (unordered pairs with neither orientation). Then
$$
                        O+2\sum_{f\in\mathcal A}m(f)\le D_1+D_2.    \tag{2}
$$

To see this, identify a vertex $y$ of $L_{B,c}$ with the free triple $\{s,x,y\}$ on which $y$ has outdegree two. Here $c=s*x$ and $y$ is outside $B$. The identification works in both directions since the two selected square pairs through $y$ are $\{s,c\}$ and $\{x,c\}$. By the exclusion of reverse arrows there is at most one outdegree-two point. If the third arrow is missing, charge this vertex to $m(f)=1$. Otherwise name the vertices so that $s$ is the sink and $x$ has outdegree one.

The flag with outside $x$ and block $\{s,y,Y\}$, $Y=s*y$, now has the single selected square on $y,Y$. Consequently $\{s,x,Y\}$ is free, and $x$ has its single arrow to $s$ there too. If this new triple has a vertex of outdegree two, it must be $Y$. The new triple is then transitive, with the same sink and middle. This is a matching edge of $L_{B,c}$, chosen in both directions. Otherwise the new triple is in $\mathcal A$ and can be charged only once for this arrow $x\to s$, since its remaining point $Y$ gives back $y=s*Y$. Each such triple thus pays for at most $3-m(f)$ unmatched vertices. The constructed matching leaves at most
$$
           \sum_{f\notin\mathcal A} m(f)+
                 \sum_{f\in\mathcal A} (3-m(f))
                 = D_1+D_2-2\sum_{f\in\mathcal A}m(f)
$$
unmatched. This proves (2). In particular no assumption on $n_3$ or on unmarked squares is needed here.

## 2. A threshold incorporating path parity

For arbitrary marks take all good hit Pasches, $N=n(n-1)(n-3)$ and $W,L$ from [Pasch orientations §1](pasch-orientations.md). Define
$$
             O'=O+2\sum_{f\in\mathcal A}m(f).
$$
A sufficient condition for the cubic monochromatic conclusion of that note is
$$
     \frac{24W}{N}+\max\left\{3L,\ L+\frac{4O'}N\right\}
                        \ \ge\ 5+\epsilon.                         \tag{3}
$$
One can replace $O'$ by $O$. Indeed (2) gives $3D_1+2D_2\ge D_1+2O'$, and also $3D_1+2D_2\ge3D_1$. Use $D_1\ge NL/2$ in [Pasch orientations (6)](pasch-orientations.md). The same comparison forces a cubic number of hit six-line copies or of marked three-square flags. Thus [Pasch grids §§1–3](pasch-grids.md) give the simultaneous conclusion for every fixed $k\ge4$ with one colour.

For instance if $O\ge\lambda N$ and all blocks are coloured, it suffices to exceed $5/26-2\lambda/13$ by fixed slack in $24P/N$. This is a joint condition on a system and its Pasch count. In particular we make no assertion that $O$ is large in systems near the old threshold.

## 3. Short even paths at whole-host saturation

Now suppose all blocks are coloured in a fixed palette with subcubic monochromatic four-set count on at most seven points, and $24P/N\to5/26$. Select all good Pasches. Let $M=N/6$, $n_j$ be the numbers of flags off selected triangles with $j$ selected squares, $k_0$ the number of cyclic tournaments at zero-square targets in [Fano roots §11](fano-roots.md), and $p_L$ the total number of path components, counting singletons. Then
$$
        n_0=(2/26+o(1))M,\qquad
        n_2=3n_0+o(n^3),\qquad
        2p_L=n_0+2k_0+o(n^3),\qquad O=o(n^3).                     \tag{4}
$$
In particular at least $n_0/6-o(n^3)$ paths have order $2,4$ or $6$. They support at least $n_0/3-o(n^3)$ two-square vertices. On all but $o(n^3)$ such paths the free triples have a **common sink**, and their sources are paired by edges of the matching in that sink letter.

For the path count, a vertex $y$ with centre $c$ has an $s$-neighbour $Y=s*y$ on the same $s,c$ square. If this neighbour has a further square on $s,x$, it is also present at $y$, which is impossible. Thus $Y$ either belongs to $L_{B,c}$ or has just one square. The same holds for the $x$-neighbour. Hence $2p_L=\sum_y(2-\deg y)$ is exactly the number of boundary edges with a two-square endpoint and a one-square endpoint along a leaf letter of the former, taken over all the graphs. At a boundary edge the leaf letter is also a leaf at the other endpoint. The two leaves give one group with a single arc in the terminology of Fano roots §11. Conversely every such group has these endpoints and recovers the edge and its centre. Thus $2p_L=b_1$ in the notation there. The estimate on $b_1$, the flag ratios, and (1) prove (4).

Every even path of order at least eight costs eight vertices, and every shorter positive even path costs at least two. If $p_*$ counts the paths of orders $2,4,6$, we have $8(p_L-O)-6p_*\le n_2$, proving the lower bounds. The matching constructed in §1 leaves only $o(n^3)$ vertices unmatched, so it is perfect on all but $o(n^3)$ paths. On an even path the unique perfect matching uses every other edge starting at the first one. By alternation they all have the same letter. On each matched pair this letter was the sink, proving the last assertion. In particular at both ends the boundary letter is the other noncentral letter.

## 4. Incomplete systems and the exact missing terms

The same path graph works in an arbitrary linear triple system. Use free triples only when all three of their pairs are covered. Let $F,J$ count those triples and their arrows, $d=3F-J$ and $a_0=3|\mathcal A|$ for the ones without a source of outdegree two. For flags off selected triangles write $n_{ij}$ for $i$ selected squares and $j$ missing letters. Set
$$
                  A=n_{01}+n_{02},\qquad C=n_{11}.
$$
The exact bookkeeping with the deficits of [Pasch inheritance §1](pasch-inheritance.md) gives
$$
       D_1=d+A-C,\qquad D_2=a_0+A+C,\qquad O'\le d+a_0.            \tag{5}
$$
Indeed $3F=3n_{00}+n_{01}+2n_{10}+n_{20}$ by counting absent square pairs with both letters present. All arrows arise at flags of types $(1,0),(2,0)$ and $J=2n_{10}+2n_{20}$. There is one source per flag of type $(2,0)$, so $a_0=3F-3n_{20}$. Substitute in the two deficits to get the identities. The pairing of §1 still applies. The two-square vertex has all letters present, and in a transitive triple the one-square flag at $x$ supplies the pair $x,Y$ needed for the partner, so the partner again has all three pairs covered.

Consequently
$$
                 6D_1+4D_2\ \ge\ 4O'+8A+2D_1.                     \tag{6}
$$
Equality in the first two relations of (5) shows why merely adding $A+C$ to a matching loss would require a separate check. For arbitrary marks and the original selection of good hit Pasches, a sufficient test for the full marked conclusion of [Pasch grids](pasch-grids.md) is
$$
     \frac{24W+4O'+8A+2D_1+(4/3)b_u}{n^3}+
                   \frac{27}{49}V\ \ge\ \frac{16}{3}+\epsilon.    \tag{7}
$$
This follows directly from [hole components (3)](hole-components.md) by (6) and the marked local triangle bound on its error. The terms $b_u,V$ have exactly the conventions there. The strict improvement of hole components for the raw $W$ need not persist with the added terms in (7).

## 5. Checks and local realizability

[DATA] [check_pasch_paths.py](check_pasch_paths.py), seed 1157973, checked 76 instances, 24,874 flags, 206 paths including 182 odd ones, 84 paired vertices on 12 fully paired paths, and eight cycles. The missing counts were $A=11688$ and $C=442$. This includes selected Pasches in explicit partial strips, with path orders 1 through 12, their paired variants of even order, and cycles of orders 6, 8, 10 and 12. Thus the short paired paths in §3 are locally realizable. No such construction near saturation is asserted. The last two scalar reductions of [SwitchVariance.lean](SwitchVariance.lean) check the comparison in §4 and the short-path count.
