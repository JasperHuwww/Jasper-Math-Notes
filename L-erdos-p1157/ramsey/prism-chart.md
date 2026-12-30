# From repeated outer triples in dense restrictions to grids

[PROOF, provisional hand proof for independent audit] This combines the metric chart in [ordinary scarcity §1](../ordinary-scarcity.md) with the six-table test in [grid transfer §2](grid-transfer.md). The new step uses two solutions of an approximate square equation to obtain enough commuting inputs for that test. The square calculation for exact full group tables is in [joint box labels (17)](joint-box-labels.md). No uniform small error depending on an extracted density is needed.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table of order $n$, written $L(x,s)=z$. For a subset $A$ let $m_A(a,b,c)$ count the loose triangles
$$
          (a,s,t),\quad (r,b,t),\quad (r,s,c)                     \tag{1}
$$
in $A$. No holes are required at $ab,ac,bc$. Put $P(A)=n^{-4}\sum m_A^2$ and let $K(A)$ be the number of six-cell grids, i.e. the edge intersection graph is $K_{3,3}$. Thus $P$ here includes the diagonal, of order at most $1/n$.

For every fixed $\delta>0$ there is $\eta(\delta)>0$ with the following property. For every fixed $\gamma>0$ there is $\kappa(\delta,\gamma)>0$ such that at all sufficiently large orders,
$$
  P(E)\ge\delta,\qquad
  P(A)\ge\gamma\quad\text{for all } A\subseteq E,\ |A|\ge\eta n^2
       \quad\Longrightarrow\quad K(E)\ge\kappa n^4.                \tag{2}
$$
In fact the first hypothesis can be replaced by $\mathcal N_E\ge\delta^2 n^5$ for the ordinary Latin octahedron count. The first implies this replacement by [prism overlap (2)](../prism-overlap.md). In that estimate one may count repeated entries for the upper bound. Permuting which part carries the entries does not change the cube count, by permuting its three coordinate matchings.

In particular if $E$ has positive density and **every positive-density restriction** has $P$ bounded below in terms of its density, then $K(E)=\Omega(n^4)$. Only two density tests are needed in (2), and $\eta$ is chosen before $\gamma$. Positive $P(E)$ by itself is insufficient by [grid transfer §5](grid-transfer.md). Conversely the conclusion $K(E)=\Omega(n^4)$ does not force any internal prism abundance, as an odd cyclic addition table illustrates.

Here and below constants depend only on fixed inputs. Under $K(E)=o(n^4)$ and the octahedron lower bound, (2) gives a restriction of size at least $\eta n^2$ with $P=o(1)$ by minimizing over restrictions. This is a restriction of the cells, not a deletion of a small number of occurrences.

## 2. Chart with local packing

The external inverse theorem is [Gowers–Long, Theorem 1.9 and §1.2](https://arxiv.org/pdf/1904.08732#page=9). Their ordinary octahedron consists of two rectangles with equal entries at corresponding corners. Repetitions cost $O(n^4)$ by [neighbour octahedra §2](../neighbour-octahedra.md), so one may use $\delta^2/2$ in their theorem. Fix $b_{\rm GL}=10^{15}$ once and put $\epsilon=10^{-15}$. There is a subtable $A_0$ of density at least $\alpha(\delta)>0$ with three internally one-separated lists $X_x,Y_s,Z_z$ in a group with bi-invariant distance, satisfying
$$
                        X_xY_s\simeq_\epsilon Z_z
                     \quad ((x,s,z)\in A_0),                      \tag{3}
$$
where $\simeq_\xi$ denotes distance at most $\xi$. Infinite distances outside the comparisons cause no problem.

Here are details of the short normalization from [rounded directions §1](../rounded-directions.md), to make the constants in the application explicit. One can retain a subtable $A$ of density at least $\eta(\delta)>0$, with all used columns of degree $\gg_\delta n$, and after left and right translations assume the following. Row coordinates belong to a one-separated set $R$ of order $\gg_\delta n$. Put $B=R\cup R^{-1}\cup\{1\}$. Every used column coordinate is within $2\epsilon$ of $B^2$. For $1\le j\le21$,
$$
               B^j\text{ is covered by }O_\delta(n)
                       \text{ balls of radius }48j\epsilon.       \tag{4}
$$
Here products can use repetitions.

Indeed remove rows below $\alpha n/2$ in $A_0$. Say two rows are poor if they share fewer than $\xi n$ columns. The sum of poor-pair counts in column neighbourhoods is at most $\xi n^3$. Neighbourhoods of size at least $\alpha n/4$ account for at least $\alpha n^2/4$ incidences. Choosing $\xi$ small enough, some such neighbourhood of size $l$ has at most $l^2/8$ ordered poor pairs. Keep its rows having at most $l/4$ poor partners in the neighbourhood, yielding a set $U$ of at least $l/2$ rows. Each ordered pair of rows in $U$ admits $\gg_\delta n^3$ walks of length four in the row-column incidence graph, since at least $l/2$ intermediate rows are good with both. From the first row the four entries recover the walk. Thus each outer difference $X_x X_y^{-1}$ has $\gg_\delta n^3$ representations by alternating products of four entries to error $4\epsilon$. Disjointness for distances greater than $8\epsilon$ gives an $O_\delta(n)$ cover at radius $8\epsilon$.

In the rest of this paragraph identify rows with their coordinates. Group the pairs by their covering centres. Cauchy gives $\gg_\delta n^3$ coincidences
$$
        ab^{-1}\simeq_{16\epsilon}a'b'^{-1},
        \qquad (a')^{-1}a\simeq_{16\epsilon}(b')^{-1}b.
$$
For each $a',a$ there are at most $n$ choices on the right, by one-separation. For some fixed $a_*$, at least a constant times $n$ partners $a$ thus give $a_*^{-1}a$ having $\gg_\delta n$ representations by $x^{-1}y$ from $U$ at error $16\epsilon$. These partners give the normalized rows $R$, multiplying row and output lists on the left by $a_*^{-1}$. Every element of $B$ has the same representation bound, using $U$ in its old coordinates. For any product of $j$ specified factors choose these representations independently. Record $x_1,y_j$ and the $j-1$ outer-difference centres for $y_i x_{i+1}^{-1}$. With the factors given this recovers all choices by separation, starting from $x_1$. The record determines the product to error at most $24j\epsilon$. There are $\gg_{\delta,j}n^j$ records per product from $O_{\delta,j}(n^{j+1})$ possibilities. Taking a maximal separated set proves (4).

Retain columns of degree at least $\alpha |R|/4$ on these rows. There are still $\gg_\delta n^2$ cells. A maximal selection of such columns with pairwise disjoint sets of outputs on $R$ has bounded size. Each column shares an output with one of them, so its coordinate is within $2\epsilon$ of $B^2 p$ for that representative $p$. Keep a largest class of columns and multiply column and output lists on the right by $p^{-1}$. This gives the claimed $A$ with (3) unchanged.

Take a maximal $\rho$-separated subset $V$ of $B^{20}$, where $\rho=10^{-6}$ and separation means at least $\rho$. Then $|V|=O_\delta(n)$ by (4). Every ball of radius $1/4$ has only $O_\delta(1)$ elements of $V$. Indeed multiply those elements on the right independently by all of $R$. Products with the same right factor stay separated by $\rho$, and with different right factors they are separated by at least $1-1/2$. Apply (4) at $21$ and divide by $|R|$. In particular the packing bound does not require the ambient metric group to be doubling.

## 3. Two reversals give commuting inputs

Use the second hypothesis of (2) **only on $A$**. There are at least $\gamma n^4$ ordered pairs of representations of one outer triple in $A$. In one representation write $S=Y_s$, $B_b=Y_b$, and identify other coordinate values with their capital letters. From (1) and (3),
$$
    (B_b^{-1} S)^2 \simeq_{3\epsilon} B_b^{-1} X_a^{-1} Z_c .
$$
Indeed $X_r\simeq_{2\epsilon} X_a S B_b^{-1}$ and $Z_c\simeq_\epsilon X_r S$. Thus for the two internal columns $s,s'$,
$$
       Q^2\simeq_{6\epsilon}(QD)^2,\qquad
        Q=B_b^{-1}Y_s,\quad D=Y_s^{-1}Y_{s'} .
$$
Cancelling gives $D Q D\simeq_{6\epsilon} Q$, equivalently $Q D Q^{-1}\simeq_{6\epsilon}D^{-1}$. This calculation takes place in the same chart for **both** triples of cells.

The indices $a,b,s,s'$ determine the two representations by Latin uniqueness. Hence there are $\gg_\gamma n^3$ triples $b,s,s'$ satisfying the displayed reversal. Fix $s=s_0$ giving a relation with $\gg_\gamma n^2$ pairs $b,s'$. By Cauchy there are $\gg_\gamma n^3$ triples $b_0,b,s'$ in which both $b_0$ and $b$ have this relation with $s'$. Fix one $b_0$ with $\gg_\gamma n^2$ pairs. Then the two internally one-separated lists
$$
       D_{s'}=Y_{s_0}^{-1}Y_{s'},\qquad
       H_b=Y_{s_0}^{-1}Y_{b_0}Y_b^{-1}Y_{s_0}
$$
satisfy
$$
               D_{s'}H_b\simeq_{12\epsilon}H_bD_{s'}               \tag{5}
$$
on the retained pairs, since $H_b=Q_0^{-1}Q$. Reversal alone did not give commutation. The common choice of $s_0,b_0$ is needed for separate lists.

## 4. A six-table array

Use any retained pair $(s',b)$, any actual cell $(x,s',z)$ of $A$ and any $v\in R$. The degree and size bounds give $\gg_{\delta,\gamma}n^4$ choices. Write $U=X_xY_{s_0}$, $D=D_{s'}$, $H=H_b$, $Z=Z_z$. In the following array the bracket denotes rounding to a nearest member of $V$, with deterministic tie breaking.
$$
       \begin{array}{ccc}
              U&D&Z\\
              H&v&[Hv]\\
              [UH]&[Dv]&[UDHv]
       \end{array}                                                \tag{6}
$$
Use tagged indices $x,s',z$ on the first row, $b$ and the actual index of $v$ on the second. The first row is the actual table $A$ with its original domains. No membership in $A$ is required in any other row or column.

Every bracket argument uses at most $3+4+8+1=16$ letters of $B$ after replacing each column by its approximation. There are at most seven column occurrences, so the rounding error is at most $\rho+14\epsilon$. For all five auxiliary rows and columns the product of the first two entries agrees with the last within $5\rho$. The bottom row uses (5) to exchange $H,D$. The last column uses $UD\simeq_\epsilon Z$. There are no rearrangements of $U$ or $v$.

Take the auxiliary ternary relations to consist of the used triples. Every two positions have boundedly many completions since the unknown factor or product is restricted to a ball of radius $5\rho$ by bi-invariance, and its own list is one-separated or belongs to $V$. All domains have size $O_\delta(n)$. Equivalently, greedily split each relation into a bounded number of partial Latin tables by conflicts on a fixed pair. A single choice of the five tables retains $\gg_{\delta,\gamma} n^4$ assignments, since the four top-left indices recover the parameters. Pad domains to a common order $O_\delta(n)$.

The mixed six-table lemma [grid transfer §2](grid-transfer.md) now gives positive joint moment in the first table, hence $\Omega_{\delta,\gamma}(n^4)$ actual grids there by [joint box labels §§1–2](joint-box-labels.md). This proves (2). In the lemma one can additionally restrict the first role to any fixed positive-density subset of its high-load cells, as in [grid Ramsey §1](grid-ramsey.md). No approximation of a Latin square by an exact group table has been used.


## 5. Stronger one-tip theorem without nets

[PROOF, provisional hand proof] The following proof supersedes §§2–4 for the implication (2). In an arbitrary **single** metric chart (3) it suffices to have just **one** popular outer triple supported on popular columns. Neither normalization nor a bound for the size of the ambient metric group is needed. The accuracy can be relaxed to $24\epsilon<1$.

Let $D$ be any partial table satisfying (3), with one-separated lists as there. Suppose there are fixed $a,b,c$ such that the set $S$ of internal columns $s$ of (1) at this triple satisfies
$$
                     \sum_{s\in S}\deg_D(s)\ge \sigma n^2          \tag{7}
$$
for some fixed $\sigma>0$. Then **every** fixed positive-density subset of $D$ on these columns has $\Omega(n^4)$ actual grids. In particular (7) itself supplies a dense region for all fixed colours. The same holds for any choice of axis, writing the chart product in the respective order by bi-invariance and inversion.

For $s\in S$ put $V_s=Y_b^{-1}Y_s$ and $J=Y_b^{-1}X_a^{-1}Z_c$. Then
$$
                       V_s^2\simeq_{3\epsilon} J .                  \tag{8}
$$
This is the single-representation calculation in §3. Only this common-square conclusion will be used. More generally the theorem remains true if $V_s=P Y_s$ for any common multiplier $P$, and (8) holds directly on a set of columns satisfying (7). It is important that $P$ is common.

Take a dense subset $D'$ on the selected columns. Use the rows $x$ and outputs $t$ as the two vertex parts of a bipartite graph, with entries the columns $s$. We may multiply the row coordinates on the right by $P^{-1}$ and replace $Y_s$ by $V_s$, preserving both one-separation and the chart equation. A rectangle with labels in the order
$$
                 \begin{pmatrix} B&C\\ D_1&E\end{pmatrix}
$$
satisfies $E\simeq_{4\epsilon}D_1 B^{-1} C$, using capital letters for the group coordinates of labels. To see the order, if the two row coordinates are $x,p$, then $p D_1\simeq_{2\epsilon} x B$ and $p E\simeq_{2\epsilon} x C$. Thus the first three labels specify at most one fourth, since $8\epsilon<1$. There are $\Omega(n^4)$ ordered rectangles by applying Cauchy twice to the dense projection. Their ordered words have support of size at most $n^3$, so the ordinary octahedron count in $D'$ is $\Omega(n^5)$.

By [synchronized boxes §§1–3, (5)](synchronized-boxes.md), there are $\Omega(n^4)$ diagrams with the following actual seven positions in $D'$:
$$
 \begin{array}{c|ccc}
        &t&u&w\\\hline
   p    &\cdot&s&b'\\
   x    &b'&k&d\\
   y    &s&\cdot&l
 \end{array}                                                       \tag{9}
$$
Here $b'$ is a variable label in $S$, unrelated to the fixed outer $b$. Rows are distinct and columns of this display are distinct. To recall the counting input, pair the rows and outputs of two synchronized rectangles to give an edge-coloured bipartite graph of maximum degree $n$ on the two pair spaces, each colour class a matching. Its ordered four-cycle count is the octahedron count. The first corners in each common word form a matching on the original rows and outputs. A first corner occurs in at most $n^2$ such matchings. The random list and graph removal argument of [marked octahedra §1](../marked-octahedra.md) gives $\Omega(n^5)$ synchronized rectangles with the first row of one and first output of the other joined in the original projection. Use the opposite paired edge as anchor. In $\Omega(n^3)$ anchor boxes with at most $n$ vertices per side this leaves $\Omega(n^2)$ marked edges. Graph triangle removal on the endpoints and matching colours there gives $\Omega(n^3)$ corners per box with equal colours on the two arms and all three edges marked. These give (9). The four parameters $p,t,b',s$ determine the three paired edges, each allowing at most $n^2$ anchors, and the repeated-index choices cost $O(n^3)$ after forgetting the anchor. This argument uses only the actual projection of $D'$.

Write $B,C,D_1,K,L$ for the coordinates of $b',s,d,k,l$. The two rectangles in (9) give
$$
               K\simeq_{4\epsilon}D_1 B^{-1}C,\qquad
               L\simeq_{4\epsilon}C B^{-1}D_1 .                    \tag{10}
$$
For the second, for example $yC\simeq_{2\epsilon}xB$ and $yL\simeq_{2\epsilon}xD_1$. Since $V^{-1}\simeq_{3\epsilon}J^{-1}V$ and $V^{-1}\simeq_{3\epsilon}V J^{-1}$ for every selected label, inversion of the first relation gives
$$
 \begin{split}
 J^{-1} K
   &\simeq_{3\epsilon} K^{-1}
    \simeq_{4\epsilon} C^{-1} B D_1^{-1}\\
   &\simeq_{6\epsilon} J^{-1} C B J^{-1}D_1
    \simeq_{3\epsilon} J^{-1} C B^{-1} D_1
    \simeq_{4\epsilon} J^{-1} L .
 \end{split}                                                       \tag{11}
$$
The accumulated error is $20\epsilon<1$. No centrality of $J$ was imposed. Thus $k=l$ exactly. The six cells of (9) other than the one labelled $d$ form a grid. The labels $s,b',k$ are different by Latin uniqueness. The deleted cell is determined by its row and output, so the grid has boundedly many descriptions. This proves the claim. In (11) it actually suffices to assume (8) for $B,C,D_1,K$.

### 5.1. Application to an arbitrary dense mark

In the second formulation of (2) take just the subtable $A_0$ supplied by Gowers–Long, at any fixed integer accuracy parameter $b_{\rm GL}>24$. Discard all columns of degree less than $\alpha n/2$ in $A_0$. The surviving table $A$ has at least $\eta n^2$ cells with $\eta=\alpha/2$. By the hypothesis $P(A)\ge\gamma$ and $\sum m_A\le n^3$, some tip in $A$ has $m_A\ge\gamma n$. The internal columns at this tip are distinct and have degree at least $\alpha n/2$ in $A$. Apply §5 with $\sigma=\alpha\gamma/2$. Thus the second hypothesis of (2) may be replaced by **$\max m_A\ge\gamma n$ for every such restriction**. This criterion does not depend on the squared sum in the restriction. An a priori lower bound on $\mathcal N_E$ is still used for extraction.

In contrapositive form, $K(E)=o(n^4)$ and $\mathcal N_E\ge\delta^2 n^5$ give a mark $A$ of density at least $\eta(\delta)$ with
$$
                      \max_\omega m_A(\omega)=o(n).              \tag{12}
$$
In fact the chart $A_0$ itself has $\sup_\omega\sum_{s\in S_\omega}\deg_{A_0}(s)=o(n^2)$. One can trim low degrees on **all three axes** using fixed floors small enough to preserve positive area. Then (12) also follows with the trimmed table. The chart statement applies to a single pre-existing group chart as well. In particular if a chart of fixed accuracy and positive density has $P$ bounded below, it has positive grid density without any second restriction hypothesis. Indeed if all sums in (7) were $o(n^2)$, each tip would use $o(n)$ columns of degree at least $\xi n$ for each fixed $\xi>0$. Low-degree columns account for at most $O(\xi n^3)$ first occurrences, since their $(r,s,c)$ cell has at most $n$ choices of $t$. This bounds the pairs involving such an occurrence by $O(\xi n^4)$. On the rest use the uniform $o(n)$ bound and let $\xi\downarrow0$.


## 6. What subcubic four-block count forces

Let $E$ have positive density, and suppose $N_4(E)=o(n^3)$, counting all four-sets on at most seven points. By [grid crosses §§1–3](grid-crosses.md), $K(E)=o(n^4)$. On any subsequence where $\mathcal N_E/n^5$ has a positive lower bound, take the mark in (12). A loose triangle in that mark is counted using three cells in the mark, but its outer multiplicity in the original host may be larger. For any family $U$ of outer triples, including a family chosen from the **whole host**,
$$
        \sum_{\omega\in U} m_A(\omega)
          \le |U|\max_\omega m_A(\omega),\qquad
        \sum_{\omega\in U}m_A(\omega)
          \le |U|^{1/2}n^2\sqrt{P(A)} .                           \tag{13}
$$
In particular all $O(n^2)$ lists cost $o(n^3)$ uniformly, for every fixed implied constant. On subsequences with $\mathcal N_E/n^5\to0$, take $A=E$ and use the second inequality and prism overlap. We state the subsequence form to avoid an unjustified interchange of the mark density and the octahedron scale.

Thus on a further subsequence of every subsequence there is a fixed positive-density mark $A$ for which $P(A)=o(1)$ and almost every triangle in $A$ has $m_E(\omega)=o(n)$ in probability. Indeed $\#\{\omega:m_E(\omega)\ge\epsilon n\}\le n^2/\epsilon$ for each fixed $\epsilon>0$. There are $\Omega(n^3)$ triangles in $A$ by ordinary graph triangle removal on its three shadows. The same argument applies starting from any dense subtable of $E$, with the high lists still taken in $E$. Even the following weaker hypothesis on one orientation is sufficient throughout: only $o(n^3)$ ordered pairs of cells on one symbol matching have both crosses occupied, summed over the matchings in that orientation.

In particular it is impossible to have
$$
      \lim_{\epsilon\downarrow0}\limsup_n n^{-3}
             \sum_{\omega:\,m_E(\omega)<\epsilon n}m_E(\omega)=0   \tag{14}
$$
under this subcubic assumption. On any contrary subsequence (14) and the dense triangle count first give $P(E)\gg1$, then (12)–(13) contradict (14). This gives an arbitrary-density obstruction to linear multiplicity tightness, without requiring the half-regime signs, uniform integrability or a quadratic bound. One cannot infer $P(E)=o(1)$ from the restriction argument. More generally, if $K(E)=o(n^4)$ then for each fixed $\xi>0$, all cells outside a union of $O_\xi(1)$ marks of the kind (12) can be required to have $P\le \xi$. To justify the last assertion peel a mark of density at least $\eta(\xi)$ whenever the remainder has $P>\xi$. On that remainder (2) and §5.1 apply uniformly by taking subsequences, and the number of steps is bounded by $1/\eta(\xi)$. Here $P\le\xi$ refers to the table of remaining cells, not to individual cells.

## 7. Data and scope

[DATA] [check_prism_chart.py](check_prism_chart.py) tested 18 full and randomly restricted tables, including the quaternion group, symmetric groups through degree four and the direct product of two copies of $S_3$. It tested 106,907 triangle identities, 624,211 square reversals, 10,008 commutation tests and 5,144 arrays with separate indexed inputs. In the shorter argument it checked 1,321,962 diagrams with the four required labels in the selected set, including 8,824 with $J$ noncentral in the ambient group. There were 7,149,727 diagrams with $k\ne l$ in which at least one of $d,k$ was outside the tested set. In a product metric having a second discrete coordinate of weight $1/25$, independent tags gave 4,242 inexact cells. The checker verifies equalities on the separated first components. It does not certify the error propagation in general metric groups, graph removal, or the inverse theorem.

The implication of §5 uses [Gowers–Long](https://arxiv.org/abs/1904.08732) only for extracting a chart in §5.1. The proof of grid crosses uses [Tao's partite removal formulation, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6). The counting arguments use [graph triangle removal](https://arxiv.org/abs/1006.1300). These external results are inputs, not claims about the new transfer.

