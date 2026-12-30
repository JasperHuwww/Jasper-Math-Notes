# A strict half gap for simultaneous agreement of two-step maps

[PROOF, provisional hand proof for independent checking] This is a grid density and fixed-palette statement on partial Latin tables. It needs no signing or near-fullness assumption. It uses the two overlap matrices of [prism overlap §1](prism-overlap.md) and the four faces of [three moves §4](three-moves.md).

## 1. Statement

Let an arbitrary partial Latin table have parts $X,Y,Z$ each of size $m$. Let $P_s$ be the partial involution between $X$ and $Y$ supplied by the actual matching of $s\in Z$. Use rightmost-first composition. On the $m^2$ indices $i=(a,h)\in Z^2$ put $Q_i=P_hP_a$, acting separately on rows and columns. For $i,j$ write
$$
     R_{ij}(x)=1_{\{Q_i x=Q_j x\}},\qquad C_{ij}(y)=1_{\{Q_i y=Q_j y\}},
     \qquad r_{ij}=\mathbb E_x R_{ij},\quad c_{ij}=\mathbb E_y C_{ij}.
$$
Each equality requires both paths actual. Use full denominators throughout. Put
$$
                         \mu=m^{-3}\sum_{i,j} r_{ij}c_{ij}.        \tag{1}
$$
This is the mixed Gram product $\langle LL^\top,VV^\top\rangle/m^5$ in prism overlap, up to names of the parts. In particular for the multiplicities $m_\omega$ of (possibly degenerate) triangles with common outer triple there we have
$$
          \left(m^{-4}\sum_\omega m_\omega^2\right)^2\le\mu        \tag{2}
$$
by (2)–(3) there, also for sublists.

There are **absolute** $\epsilon,\gamma>0$ such that if $\mu\ge1/2-\epsilon$, then for all sufficiently large $m$ the table contains at least $\gamma m^4$ different grids (six cells on nine vertices with intersection graph $K_{3,3}$). At this same threshold for every fixed $q$ there is $\gamma_q>0$ such that any $q$-colouring of the occupied cells gives at least $\gamma_qm^3$ monochromatic nontrivial matched rectangles in the **specified** row-column projection for all sufficiently large $m$ depending on $q$. In particular the same holds when the left side in (2) meets this threshold. On groups, large ordinary octahedron density alone would not give the assumption here.

We show that at $\liminf\mu\ge1/2$ the count in (4) with $\eta=1/4$ cannot be negligible. By a diagonal sequence this gives an absolute threshold and a fixed positive lower bound in the units of (4). Both conclusions will follow from that same lower bound. For any $i$ and fixed first letter $b$,
$$
                \sum_{j=(b,d)}r_{ij}\le1,\qquad
                \sum_{j=(b,d)}c_{ij}\le1.                       \tag{3}
$$
Indeed, the second letter on the prescribed path is determined. The same holds fixing the second and varying the first. These bounds are symmetric in $i,j$.

## 2. At a shared input the image tests exclude each other

Fix a constant $\eta>0$. If either the grid count is $o(m^4)$ or the monochromatic count for a fixed palette in this projection is $o(m^3)$, then on pairs $i=(a,h),j=(s,k)$ with $\max(r_{ij},c_{ij})\ge\eta$ we have
$$
         \sum_{i,j}\mathbb E_x R_{ij}(x) C_{ij}(P_s x)=o(m^3).    \tag{4}
$$
The sum is restricted as indicated. We may replace $P_s$ by $P_a$ by interchanging $i,j$.

Indeed every success gives the actual paths
$$
                     P_kP_hP_a x=P_aP_hP_k x=P_s x .
$$
The first equality to $P_s x$ follows from the row test. At $P_s x$ the column test reads $P_hP_aP_s x=P_k x$, giving the other path by inversion. If $a,h,k$ are distinct these two three-edge paths make a closed six-step walk with labels $a,h,k,a,h,k$. Successive edges use distinct letters, so the three visited rows are pairwise distinct and so are the three visited columns. In this six-cycle opposite edges share a label. Thus it is a grid. There are at most six descriptions per grid (initial row and direction), since $s$ is forced by the endpoints. Repeated letters among $a,h,k$ cost at most $3m^3$ raw records, again since $s$ is forced. This proves (4) from a negligible grid count.

For the direct monochromatic implication, at fixed $a,h,k$ at most $2/\eta$ choices of $s$ occur by (3). If (4) fails, freeze $h$ and the index of $s$ on this bounded list on a positive fraction of the $m^4$ records. Thus $s=s(a,k)$, and there are $\Omega(m^3)$ distinct triples $a,k,x$.

Here is the removal step in a form needing no extra actual move after the two three-letter paths. Write $U_j=P_hP_j$ for a variable **letter** $j$. For independent letters $a,k$ and rows $p,d$, test the positions with rows $U_a^{-1}p,U_k^{-1}d$ and columns $P_k p,P_a d$. Require all four actual, of one prescribed colour, with actual paths, and require the labels of the two diagonal positions to be $s(a,k)$. Each test reads only three of $a,k,p,d$. On the retained roots put $p=U_a x,d=U_k x$. The four positions coincide at $(x,P_s x)$. Choose the colour on a positive fraction, then each face determines the root by path inversion and Latin uniqueness. By [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) there are $\Omega(m^4)$ accepted tuples. Equal rows cost at most $m^3$, and distinct rows imply distinct columns by the common actual label. An ordered rectangle and $a$ recover $p$ from the first row, $k$ from the first column and $d$ from the second row, so the multiplicity is at most $m$. This contradiction proves (4).

## 3. What equality forces

Set $r=r_{ij},c=c_{ij}$. By completing each $P_b$ arbitrarily to a bijection between the parts (for taking averages only), (4) implies
$$
                      \sum_{i,j} (r+c-1)_+=o(m^3).                \tag{5}
$$
In fact the summand vanishes if $\max(r,c)<1/2$, and the row test already requires the first steps. Use
$$
             r+c-4rc=(r-c)^2+(r+c)(1-r-c).
$$
By (3),(5) we have $\limsup\mu\le1/2$. At the assumed limit, $\sum r,\sum c=(1-o(1))m^3$, and the sum of $(r-c)^2+(r+c)(1-r-c)_+$ is $o(m^3)$. The table is almost full, since $\sum r\le m\sum_i\Pr_x(Q_i x\ \mathrm{actual})\le m|T|$ with $|T|$ the number of occupied positions.

Consequently there is a simple graph $H$ on the ordered pairs of letters with the following properties:
$$
\begin{split}
 & |H|_{\rm ord}=(2+o(1))m^3,\quad
      \sum_{ij\notin H}(r_{ij}+c_{ij})=o(m^3),\\
 & ij\in H\quad\Longrightarrow\quad
      r_{ij},c_{ij}=1/2+o(1),\qquad
      R_{ij}(x)=1-C_{ij}(P_b x)\ \text{up to }o(1)
      \text{ in row probability},                               \tag{6}
\end{split}
$$
where $b$ can be the first letter of **either** endpoint. Errors in the second line are uniform on the edges. To see this, first discard $r+c<1/2$ at negligible total mass. On the other $O(m^3)$ pairs use the two vanishing deficits and (4) with $\eta=1/4$, in both orders, to discard $o(m^3)$ exceptions at sufficiently slow tolerances. Loops cost $O(m^2)$. On a retained edge the two indicators have means near half and negligible intersection, giving complementarity. All $P_b$ inside this complementarity statement and below are completed bijections. The tests $R,C$ retain their original definitions.

For a fixed $i$ and any $b$ there are at most two neighbours of $i$ whose first letter is $b$, by (3). Thus degrees are at most $2m$ and almost every $i$ has two such neighbours for all but $o(m)$ letters. When there are two, their row agreement indicators with $i$ are complementary up to $o(1)$: the events are disjoint by Latin uniqueness and have means near half. Likewise on the columns.

## 4. Counting common neighbours one letter at a time

For an edge $ij$ and a label $b$ put
$$
          K_i(b)=\{k\in N_H(i): k\text{ starts with }b\},
          \qquad D_{ij}(b)=|K_i(b)\cap K_j(b)|.
$$
Suppose both sets have size two. On a uniform row $x$, the row test at $i$ singles out one member of $K_i(b)$ and the column test at $P_b x$ singles out the other, except with probability $o(1)$ uniformly, by (6) on these two edges. The same holds at $j$. The row choices agree exactly when $R_{ij}(x)=1$, since they are specified by the endpoint of the path with first letter $b$ from $x$. The column choices agree exactly when $C_{ij}(P_b x)=1$ by the same reasoning. These comparisons use actual paths whenever the choices exist.

If the two sets were disjoint, $r_{ij}$ would be negligible. If they have precisely one member in common, the two agreements cannot both occur, as the row and column choices at $i$ differ. Since each has probability tending to half, they are complementary up to $o(1)$. If they have both members in common, the two agreements coincide up to $o(1)$. In particular, with $u_{ij}=2R_{ij}-1$ and $v_{ij}=2C_{ij}-1$,
$$
           u_{ij}(x)v_{ij}(P_b x)=
           \begin{cases}
                -1 & D_{ij}(b)=1,\\
                +1 & D_{ij}(b)=2
           \end{cases}                                           \tag{7}
$$
up to a uniform $o(1)$ probability. At the first letter of $i$, (6) directly gives the minus relation without any size condition.

Choose typical endpoints of degree $(2-o(1))m$, so the size condition only fails on $o(m)$ labels. For each such edge (7) gives each sign on half the labels up to $o(m)$ error: over a uniform row and label the pair $x,P_b x$ differs from independent uniform vertices in total variation by $o(1)$ by near-fullness. There is also a simultaneous bound. For two such edges $ij,ik$ define
$$
                   B_{ij}=\{b:D_{ij}(b)=1\}.
$$
Then
$$
                     |B_{ij}\cap B_{ik}|/m\ge1/4-o(1).           \tag{8}
$$
In fact the expectation over $x,b$ of the product of the two left sides in (7) is
$\langle u_{ij},u_{ik}\rangle\langle v_{ij},v_{ik}\rangle+o(1)$ by the same total variation estimate. The two inner products differ by $o(1)$ since $P_a$ at the first letter $a$ of $i$ carries both sign functions to the negatives of their partners by (6). The product is nonnegative up to $o(1)$. Each separate mean is $o(1)$, proving (8). No independence of the two edges or of their common-neighbour sets is assumed.

## 5. The contradiction at a single vertex of the graph

With $i$ fixed, two neighbours $j,l$ that are nonadjacent in $H$ typically satisfy
$$
                  R_{il}=1-R_{ij}\quad\text{in }L^1
                  \text{ up to }o(1).                            \tag{9}
$$
Indeed the intersection at a row requires $R_{jl}$ by transitivity. For a typical $i$ the sum of $r_{jl}$ over these ordered pairs is $o(m^2)$, since the total summed over $i$ is at most $2m\sum_{jl\notin H} r_{jl}=o(m^4)$. This uses the degree bound and includes any repeated endpoint among the exceptional cases. Remove exceptional $j$ so that for each remaining one $r_{jl}=o(1)$ for all but $o(m)$ of its nonneighbours in $N_H(i)$. We may fix a typical $i$ with all but $o(m)$ neighbours of typical degree by the degree bound, and retain only those neighbours. All tolerances can be chosen to tend to zero slowly.

For any two retained $j,k$, take a label $b$ from (8) avoiding those $o(m)$ exceptions and the size exceptions. There is a unique $l_j\in K_i(b)$ outside $N_H(j)$ and similarly $l_k$ for $k$. By (9), $R_{ij}$ and $R_{ik}$ each agree approximately with the complement of the indicator for the respective missed member. The two missed members are either identical or the two members of $K_i(b)$, whose indicators are complementary. Thus **every** pair of retained row indicators at $i$ is close in $L^1$ to equal or complementary.

Finally fix one retained $j$. Choose a label $b$ with $D_{ij}(b)=2$ and both members of $K_i(b)$ retained and distinct from $j$. This is possible since almost half of the labels have that count. Both members are neighbours of $j$, and one of them, say $l$, must have $R_{il}$ close to the complement of $R_{ij}$. But on a graph triangle $i,j,l$ the three actual row agreement events have probabilities $1/2+o(1)$ each, and two true equalities imply all three. The probability of all three is at least $1/4-o(1)$ by summing their indicators. This contradicts complementary row indicators and proves §1.

The strict gap and the grid statement use only (4) at $\eta=1/4$ and the elementary arguments above. Partite removal is needed only for the monochromatic conclusion. With the additional local input of [grid crosses §§1–3](ramsey/grid-crosses.md), one colour has the cubic count in all three projections simultaneously. There is no lower bound on (1) for a general partial Latin table, and neither the pure octahedron count nor merely a positive mixed overlap is assumed to imply the stated conclusion.

[DATA] [Local checks](code/check_codex_two_end_overlap.py) on 139 boards included 307,132 Gram entries and 89,667 actual roots. Of the $6\cdot5058$ oriented grid walks in the sample, 2,140 lacked the closing cell required for (4). The tests also compare the common-tip histogram and the square of the switch on ordered positions, and include 288,000 exact sign-product comparisons for (8).

For a better bound on $P$ using additional removal input see [prism third](prism-third.md).
