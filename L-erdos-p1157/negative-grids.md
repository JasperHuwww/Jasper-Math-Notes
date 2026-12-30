# Three simultaneous pairs of large negative load

[PROOF, provisional hand proof] The localization of [negative row pairs](negative-row-pairs.md) actually gives a single six-cell grid with simultaneous loads in three parts. The third load requires a separate count because the same output symbols need not belong to unique bins across the shifts.

## 1. Statement

Let $E$ be partial Latin with $N=O(n^2)$ four-edge sets spanning at most seven points, and suppose $A$ is a dense metric piece at tolerance $1/256$ with all three axes one-separated. Use the actual global shadows $F,G,H$ on row-label, row-symbol and label-symbol pairs. In the orientation $P_i:X\to Z$ assume $C_0=o(n^3)$ as in chart corners (1), automatic in the half regime. For any two endpoints in one part let their negative load at a second part be the number of common vertices in that second part such that the two corresponding entries have both crosses in the third part missing. Thus $e_-^Y(b,c)$ counts common labels $i$ with $G(b,P_i c)=G(c,P_i b)=0$. Use the analogous convention for the other parts.

On every fixed positive-density restriction of $A$ there are $\omega(n^3)$ distinct grids of the following form, with each letter drawn from its indicated axis:
$$
        (b,i,w),\ (c,i,V),\ (b,l,v),\ (c,s,v),\
        (q,l,V),\ (q,s,w).                                      \tag{1}
$$
The three rows $b,c,q$ are distinct, as are the three labels $i,l,s$ and the three symbols $w,V,v$. In the host
$$
  G(b,V)=G(c,w)=F(b,s)=F(c,l)=H(l,w)=H(s,V)=0,                   \tag{2}
$$
and for a fixed $\alpha>0$ depending on the density,
$$
             e_-^Y(b,c),\qquad e_-^Z(l,s),\qquad e_-^X(w,V)
                            \ \ge\ \alpha n .                    \tag{3}
$$
The positions in (1) are roles, so the passage to unordered sets costs at most a constant. For example, $(b,i,w),(c,s,v),(q,l,V)$ are disjoint, and the other three are disjoint, with all nine intersections between the two triples of cells. In the half regime the sets of pairs in each of (3) have size $o(n^2)$. No claim of $\Omega(n^4)$ grids is made.

## 2. A weighted set of triangles and the three missing pairs

Use the classes $d$, the heavy cutoff $H_n\to\infty$ and the dense blocks of [negative row pairs §2](negative-row-pairs.md). Here a block is indexed by $d$ and two bins indexed by $A_1,B_1$ with sets $I_{A_1},J_{B_1},V_{A_1B_1}$ of sizes $s_0,t_0,u_0$. Suppress $d$ in this notation. In a retained block the sizes are comparable within a fixed factor $K$ by [translation blocks §2](translation-blocks.md), and $L=\max(s_0,t_0,u_0)\ge H_n$. Weight the triangles of §3 there by $1/L$. Their total weight is $\gg n^3$ since $t_0\le L\le K t_0$.

At a triangle the three source records in the notation $(i,j,v,w)$ of chart corners (3) are
$$
                   (i,j,v,w),\quad (i,k,V,W),\quad (s,k,v,w).
$$
Indeed the edge $(k,v)$ of the triangle has the same output $w$ in the block. Put $b=p_j,\ c=x_k,\ q=p_k,\ l=l_i$. The three sources give (1) together with the cells
$$
                         (x_j,i,v),\quad(q,i,W),\quad(q,l_s,v).    \tag{4}
$$
The indexed cells (1) recover all the data, since $x_j=T_i v$, the row pair $(x_j,b)$ gives $d$, and $j=x_j,k=c$. The two references are fixed once per class. We may check injectivity even before removing degeneracies.

The missing $G(c,w)$ follows from the third source. Each of the other five positive tests that would violate (2) forces a double positive, allowing repetitions. The following table specifies the original cells at the pivot, the other occupied cross, and a single free coordinate after which the reconstruction is unique.

| Unwanted test | Original pair | Other cross | Free |
|---|---|---|---|
| $G(b,V)$ | $(b,l,v),(q,l,V)$ | $G(q,v)$ | $i$ |
| $F(b,s)$ | $(b,i,w),(q,s,w)$ | $F(q,i)$ | $v$ |
| $F(c,l)$ | $(c,i,V),(q,l,V)$ | $F(q,i)$ | $v$ |
| $H(l,w)$ | $(b,l,v),(b,i,w)$ | $H(i,v)$ | $q$ |
| $H(s,V)$ | $(c,s,v),(c,i,V)$ | $H(i,v)$ | $q$ |

In the first row obtain $c=T_i V$ and then $s$ at $(c,v)$. In the second get $c=T_s v$, then $V=P_i c$, then $l$ at $(q,V)$. In the third get $b=T_l v$ and $s$ at $(c,v)$. In the fourth $q,l$ give $V$ and then $c,s$. In the fifth $q,s$ give $w$ and then $b,l$. The positive error count per pivot part is $O(n^2)$ over all angles by the four-edge bound. This costs $O(n^3/H_n)=o(n^3)$ in weight. The stipulated distinctness in each of the three parts follows immediately from (1) and (2), even if some data were initially repeated.

## 3. Row and label loads

The weight of failures of the first lower bound in (3) is $O(\alpha n^3)$ by (3) of negative row pairs. Namely, fix $d,B_1,j,k$, then choose the free label $i$ in fewer than $\alpha n$ ways, paying weight at most $1/t_0$ per choice. This costs at most $\alpha n\sum_{d,B_1}t_0$.

For the label pair, fix $d,A_1,i,s$, determining $l$. There are fewer than $\alpha n$ possible $v$ on a low-load pair by (1)–(2), then $x_j=T_i v,\ c=T_s v$ determine the rest. The cost is at most $\alpha n\sum_{d,A_1}s_0$ since $1/L\le1/s_0$. Both estimates are $O(\alpha n^3)$.

## 4. Symbol loads

We first trim blocks with an unusually large number of possible symbol conjugators. In the metric group define
$$
 m_Z(w,v)=\#\{z:\operatorname{dist}(Z_z^{-1}Z_w Z_v^{-1} Z_z,
                                           Z_v^{-1}Z_w)\le1/4\},
$$
using the symbol list of the piece. At a record with this pair, $Z_w Z_v^{-1}$ and $Z_v^{-1} Z_w$ are within $r=1/128$ of $E_j,D_i$ respectively. For each bin use the $E$ or $D$ of any one member as its representative, say $E_{B_1},D_{A_1}$. By translation blocks §2,
$$
 \{z\text{ counted in }m_Z(w,v)\}\subseteq
 \{z:\operatorname{dist}(Z_z^{-1} E_{B_1}Z_z,D_{A_1})\le1/4+6r\}.
$$
At fixed $d,B_1$ these latter sets are disjoint over $A_1$, since $2(1/4+6r)<1-2r$. Discard each block in which some used pair has $m_Z(w,v)>C L$ for a fixed large $C$. At fixed $d,B_1$ at most $n/(C t_0)$ blocks are discarded. Each has triangle weight at most $L^2\le K^2 t_0^2$, hence summing costs $O_K(n^3/C)$. Keep positive weight.

For an undiscarded triangle $V$ itself belongs to the conjugator set for $(w,v)$ by applying the two metric equations at $(i,k,V,W)$. Indeed the first quotient at $(w,v)$ is within $r+2r+r=4r$ of $Z_W Z_V^{-1}$ by the common second bin, and the second within $2r$ of $Z_V^{-1}Z_W$ by the common $i$. Thus the error in the conjugation is at most $6r<1/4$.

Now fix just $v,w$. There are at most $m_Z(w,v)$ choices of $V$ across **all** blocks. With (2), a low-load $(w,V)$ permits fewer than $\alpha n$ choices of $q$. These four parameters determine (1) directly. Find $l,s$ at $(q,V),(q,w)$, then $b=T_l v$, $c=T_s v$, and $i$ at $(b,w)$. The weight per choice is at most $C/m_Z(w,v)$ by the trimming. This gives $C\alpha n^3$ for all failures in the third case, with no count of blocks at a given $v,w$ needed. Choose $\alpha$ sufficiently small after $C$. The remaining $\gg n^3$ weight supplies $\gg H_n n^3$ ordered grids by $L\ge H_n$ and the reconstruction from (1).

## 5. A joint sparse obstruction

For example, in the quadratic half regime, if for every fixed $\alpha>0$ the number of actual ordered grids satisfying (2)–(3) is $O_\alpha(n^3)$, then there is no dense separated piece. Hence all three ordinary octahedron counts are $o(n^5)$ by the same inverse theorem as in [translation blocks §5](translation-blocks.md), and (7) there holds for the unsigned label-pair counts. This hypothesis can be tested using only the actual host, in one fixed orientation. An $o(n^4)$ global grid count does not give the required $O_\alpha(n^3)$ estimate.

## 6. Simultaneous growth in the three coordinates

Assume now the subcubic negative bound in all three orientations used in (2), for example the half regime. With $m_X$ as in [negative row pairs (1)](negative-row-pairs.md), $m_Y$ defined analogously using $Y$ coordinates, and $m_Z$ as above, one can retain the positive weight conclusion of §4 with
$$
   \min\{m_X(b,c),m_Y(l,s),m_Z(w,V)\}\ge \Lambda_n L,
                         \qquad \Lambda_n\to\infty .              \tag{5}
$$
This compares each to the same diverging block scale $L$.

Let $B_n=o(n^2)$ be the sum of the three high-load pair counts in (3). Take $\Lambda_n\to\infty$ with $\Lambda_n B_n=o(n^2)$. At a fixed $(b,c)$, each possible $x_j$ belongs to the conjugator set counted in $m_X(b,c)$ by negative row pairs (6). The row pair $(x_j,b)$ determines the class and $c$ determines $k$ within it. There are at most $n$ choices of $i$. Thus the total weight failing the first test is at most $n\Lambda_n B_n$.

For a fixed $(l,s)$, $i$ is counted in $m_Y(l,s)$. Indeed let $d_i'=Y_lY_i^{-1}$ and $d_s'=Y_{l_s}Y_s^{-1}$. They are within $1/8+4\eta$ of each other and their respective conjugates by $Y_i,Y_s$ are the inverses of $D_i,D_s$, within $2r$. The calculation of negative row pairs (5)–(6) gives the assertion since $1/8+4\eta+2r<1/4$. The pair $(i,l)$ need not determine the class, but it leaves only a bounded number of choices. Every possible centre for this pair is within $1/16+2\eta$ of $d_i'$. Its original representative row pair in chart corners §2 had $\gg n$ distinct label pairs with quotients within $2\eta$ of the centre. These lists are disjoint between representatives by their separation. All listed quotients are within $1/16+4\eta$ of $d_i'$, so their union is a partial matching by separation of the label coordinates. Its size is at most $n$. This proves the bounded choice assertion. With the class and $i,s$ fixed, $v$ gives at most $n$ choices as in §3. Hence the cost of the second failure is $O(n\Lambda_n B_n)$.

Finally at fixed $(w,V)$ the possible $v$ are counted in $m_Z(w,V)$. The condition that $V$ contributes to $m_Z(w,v)$ is equivalent to $v$ contributing to $m_Z(w,V)$, by multiplying the two compared elements by $Z_V^{-1}$ or $Z_v^{-1}$ on the right and using symmetry of distance. The free row $q$ then suffices by §4. This costs at most $n\Lambda_n B_n$ in weight. Thus all three costs together are negligible.

[DATA] [Checks](code/check_codex_negative_grids.py) passed on 60 masked permutation tables, with 35,084 triangular comparisons and 33 surviving grids. They check all five keys for the positive errors, the three keys for small negative loads, all six cells of each surviving grid, and the conjugator membership tests. The asymptotic extraction and grid abundance are hand arguments.

## 7. Linear completions at every used triple, simultaneously

One may additionally require that every ordered triple $(b,c,q)$, $(i,l,s)$ or $(w,V,v)$ appearing on one of the three axes of a retained grid occurs on at least $\zeta n$ grids **in the same retained family**, for fixed $\zeta>0$. This refinement applies with (5). Indeed one can dispense with the low-load deletions of §3 and the last paragraph of §4 if using it to prove (3) directly. Here are the details.

Start with positive total weight in units of $n^3$ after the stated deletions. Require $x_j\ne q$ as well. If $x_j=q=p_k$, then $d,j$ determine $k$ so there are at most $O(n^3)$ choices including $i$. They carry $o(n^3)$ weight since $L\ge H_n$. Thus the three optional cells (4) have new vertices, one apiece. In detail $x_j\ne b,c$ by the source conditions and $j\ne k$. We have $W=P_i q\ne v,w,V$ by the three row inequalities. The label $l_s$ at $q,v$ differs from $l,s$ by $v\ne V,w$ and from $i$ by $v\ne W$.

For each used triple let its price be the maximum weight $1/L$ of any grid on it before peeling. **The sum of prices is $O(n^2)$ in each of the three parts.**

* A row triple determines the class $d$ from $c=x_k,\ q=p_k$, then $k,j$ from $c,b$ in the two row injections. Its price is at most $1/t_0$. Sum over $d,B_1,j,k$, paying at most $\sum_{d,B_1}t_0$.
* A label triple can be specified by $d,A_1,i,s$ since $l=l_i$. Each compatible specification gives price bound $1/s_0$ for grids from that specification. Bound a maximum by the sum of these bounds over specifications. This costs at most $\sum_{d,A_1}s_0$.
* A symbol triple has price at most $C/m_Z(w,v)$ by the trimming in §4. There are at most $m_Z(w,v)$ choices of $V$ for each $w,v$.

Remove all grids on a triple as soon as its current degree is below $\zeta n$. A triple is charged at most once and the lost weight is $O(\zeta n^3)$ in total. Small fixed $\zeta>0$ preserves positive weight. No lower bound on $H_n$ other than divergence is needed.

At fixed row triple, $i$ determines $w,V$, then $l,s$ and $v$. Moreover every one of the six label and symbol coordinates determines the rest by propagation on the six-cycle with those rows specified. The same holds at fixed label or symbol triple. Thus the completions are injective in each of the other six coordinates separately and automatically give (3) at $\alpha=\zeta$. At each used triple the completion count is at most $n$, hence there are $\omega(n^2)$ different triples in each of the three parts. At the same time all three sets of triples have size $o(n^3)$ in the half regime, by (3).

## 8. Four shared rows and all fixed sizes from six onwards

For every fixed $k\ge6$ the restriction has
$$
          \omega(n^{\max(3,\,1+\lfloor(k+1)/4\rfloor)})\quad
          \text{sets of }k\text{ cells on exactly }k+3
                              \text{ vertices}.                 \tag{6}
$$
This uses the original restriction for every edge, including the optional edges of (4). For $6\le k\le9$ use (1) with any $k-6$ of (4).

For $k=10$, take the ordered root $(b,c,i)$ of each grid. It specifies the two cells $(b,i,w),(c,i,V)$ and their five vertices. At most $n^3$ roots carry $\omega(n^3)$ grids, so Cauchy gives $\omega(n^3)$ ordered pairs of grids at common roots. Inside one root, any one of the four other vertices $q,l,s,v$ determines the rest by the four remaining cells of (1). Discarding pairs in which any of these four new vertices of the second grid was used in the first costs $O(1)$ per first grid. The number of pairs is still $\omega(n^3)$ since the ratio of the pair count to the grid count diverges. Their unions have ten cells on thirteen vertices.

For $k=7+4h+j$ with $h\ge1$ and $0\le j\le3$, use the $\omega(n^2)$ occupied row triples of §7. At fixed $(b,c,q)$ even the **fourth** row $x_j$ of (4) is fixed. Indeed $c,q$ determine the class $d$, and $b$ determines its unique predecessor in the row matching of $d$. In this paragraph denote the fourth row by $a$ to avoid ambiguity with the residue $j$.

Take a first grid, adding its chord $(a,i,v)$. It gives seven cells on four rows and six other vertices. Choose $h$ more completions of the same row triple and use just the four cells
$$
               (b,i,w),\quad (q,s,w),\quad(c,s,v),\quad(a,i,v)
$$
from each, using its own labels and symbols. These form a four-cycle in the label-symbol projection. Each adds two labels and two symbols. For the last $j$ additions use up to two edges $(q,i,W),(q,l_s,v)$ from the first completion and, if necessary, one such edge from the next. Each edge adds just one vertex. All eight label and symbol positions in a completion including the optional positions are separately injective on the list at the row triple. For $W,l_s$ this follows from $W=P_i q$ and $l_s=M_v q$. Thus when choosing the completions we can insist on disjointness of all these label and symbol sets across completions, excluding only $O_k(1)$ choices at each step. This gives $\gg_k n^{h+1}$ choices per row triple.

The resulting set has the required order and span. For all three cases an unordered set admits only $O_k(1)$ descriptions, by assigning the chosen roles to actual cells. In the last case the four selected cells of a further completion recover that completion by any one of their labels at the given row triple. Thus the exponent for $k\ge11$ is $h+3=1+\lfloor(k+1)/4\rfloor$.

At quadratic count and half density, the existence of a positive-density graph of negligible unsigned reversals supplies a dense metric piece by [neighbour octahedra](neighbour-octahedra.md). Then every fixed finite colouring of the host has **one** colour with (6) for all these fixed $k$, by taking a largest colour class of the piece. The negative tests in this conclusion are those of the original host. This application does not deduce a count at $k=4,5$ from the presence of the piece.

[DATA] [Checks](code/check_codex_grid_fans.py) verify propagation from the three axis triples and the two-cell root, 144 weighted peeling tests, and distinct edge counts, linearity and exact spans for all 117 templates from $k=6$ to $122$. They do not prove existence of a counterhypothesis host.
