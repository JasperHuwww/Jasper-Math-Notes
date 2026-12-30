# Marked rectangles with prescribed holes on a common list of queries

[PROOF, provisional hand proof] The positive positions can be restricted by a mark on the two upper cells together and a separate mark on the two lower cells together. Negative positions require actual holes in the ambient table. This distinction allows arbitrary dense cell marks on the occupied side. The proof is at any positive density, without the near-half assumption.

## 1. Statement

Let $E$ be a partial Latin table on three sets of order $n$, with $N=o(n^3)$ four-sets spanning at most seven points and $R\nu=o(1)$ as in [corner overlap §1](corner-overlap.md). The latter holds if $N=O(n^2)$ by [ordinary scarcity §1](ordinary-scarcity.md), subject to its inverse-theorem inputs. For each wedge $w=(x,y,j)$, write $a=L(x,y),u=L(x,j)$ and query it with a letter $b$. Restrict the wedge family arbitrarily, and fix **any** submark $Q\subseteq H$ of the column-letter incidences. Use the following three mutually exclusive states, allowing some positions to have none of the states.

* $+$ is a selected rectangle $[a,u\,;\,b,v]$, required to have $Q(y,b)=1$. Within the retained wedge family the selection must be a function of $y,j,b$ alone. Equivalently mark the ordered bottom pair arbitrarily.
* $-$ means $Q(y,b)=1$ and the fourth position $(T_b y,j)$ is empty in $E$.
* $*$ means $H(y,b)=0$, so even the third position is unavailable.

If there are at least $\delta n^4$ selected rectangles, then for every fixed $s,t\ge1$ and every prescribed $s$-by-$t$ matrix on $+,-,*$ there are $\Omega_{\delta,s,t}(n^{2+s+t})$ assignments with this matrix. Use **one** ordered pair $(a,u)$, $s$ wedges of that key and $t$ query letters. In fact the same $\Omega_\delta(n^2)$ keys (with the constant also allowed to depend on $s,t$) each give $\Omega_{\delta,s,t}(n^{s+t})$ assignments for every one of the matrices. The row vertices of the wedges, their $2s$ columns and the $2+t$ letters can be required distinct within each part. All new rows and fourth letters used by the pattern can also be required fresh and pairwise distinct within their parts.

For example, take any subfamily $A$ of at least $\alpha n^2$ cells, put $Q$ equal to its column-letter projection, and require every positive rectangle to be wholly in $A$. There are at least $\alpha^4 n^4$ such rectangles with repetitions by two applications of Cauchy. By restricting the wedge sets throughout to wedges in $A$, **all specified cells** are in $A$, while every prescribed absence is in the host $E$. More generally, all participating wedges can be required to lie in the initial wedge family.

## 2. A finite bound when partial responses have short lists

Ignore $*$ as well as positions with no state. Give every key a list of at most $q$ binary strings on the query alphabet and choose one string at each wedge. Write $\zeta n^4$ for the number of incorrect responses on $+,-$. We claim
$$
      \delta^4/16\ \le\ 2\zeta+2(4q^2R\nu/\delta^2)^{1/3}.        \tag{1}
$$
This part has no asymptotic or cut hypotheses. Wedges outside a specified restriction may simply be omitted.

As in [corner overlap §§2,5](corner-overlap.md), group by key and chosen index. Drop groups of size below $n/L_0$ where $L_0=2q/\delta$, losing at most $\delta n^4/2$ positive positions. Pair the $m_0$ wedges in each remaining group with weight $n/m_0$ on each ordered pair. Write $P$ for surviving wedge mass in $n^3$ units. The positive fraction under the new wedge law and a uniform query is at least $\delta/(2P)$.

At fixed $p=(y,y',j)$ use
$$
 I=\{T_b y': Q(y',b)=1,\ (y,j,b)\text{ selected as }+\}.
$$
All first wedges used are retained. The hypothesis on the bottom mark makes $I$ independent of $k$ and of which path at those columns was used. This would fail for an arbitrary mark on complete rectangles.

Let $\pi$ be the conditional law of $k$ and $U(r)=\sum_k\pi_k F(r,k)$, $v=\int_I U$ with denominator $n$. As in (4) of corner overlap,
$$
                   v^2\le\pi^\top B\pi+2\int_I(1-U).
$$
Averaged over the weighted paths, $v$ is at least the probability of two positive responses at a common uniform letter. By independent drawing inside the group and Cauchy, $\mathbb E_*v\ge(\delta/(2P))^2$. The integral of $1-U$ counts a positive first response and a negative second response. At a fixed group and letter the predictor has a single bit, so the probability of this ordered event is at most the conditional error probability of one uniform member. Hence $\mathbb E_*\int_I(1-U)\le\zeta/P$. The marginal refinement after (10) of corner overlap gives $P\,\mathbb E_*\pi^\top B\pi\le2(R L_0^2\nu)^{1/3}$. Now $P\le1$ and Jensen give (1).

## 3. Finding mixed rectangles in the response matrices

Here is a self-contained partition argument. At a fixed key identify its wedges by $y$, which determines $x$ and $j$. Pad the matrix on $(y,b)$ with rows carrying no marks. Use the three indicator matrices for the states and put zero in dummy rows. Put $\theta=\delta^4/1024$ and choose a fixed $\epsilon<\theta$ so small that
$$
                         4st\epsilon<\theta^{st}/2.
$$
Partition the rows and columns separately. We can make the total area of irregular blocks at most $\theta n^2$, with at most $q_0=q_0(\theta,\epsilon)$ parts on each side. Regular means that in each state the sum over any subrectangle of the centred indicator has absolute value at most $\epsilon$ times the **whole block** area, centring by the individual block mean.

Indeed, start with one block and use the sum over states of the global mean squares of the block means as energy, at most one by disjointness. For each irregular block choose a witnessing state and subrectangle. Split each part by all chosen subsets on its side. A block with a witness gains at least $\epsilon^2$ times its normalized area in energy by Cauchy, using the variance identity for refinement. Thus each stage before termination gains at least $\theta\epsilon^2$. If the old maximum number of parts was $m$, the next is at most $m 2^m$. This gives the required bound, chosen once for all keys.

Set $\lambda=\theta/(2q_0)$. Blocks with a side of size below $\lambda n$ cost at most $\theta n^2$ area per key. On all remaining regular blocks with both $+$ and $-$ densities at least $\theta$, the $*$ density is at least $1/2-o(1)$ **provided the row part consists of retained wedges**. Split dummy rows from real rows in the initial partition so this is automatic, using initial size two in the recurrence. Indeed [half cap (1)](half-cap.md) on $H$ bounds its density by $1/2+o(1)$ on every such rectangle, since the columns $y$ indexing the wedges are distinct. Missing incidence in the host is what gives the third state.

At each key choose one prediction string for each row part, taking the majority of $+,-$ in each column part. If no large regular block has both signs at density at least $\theta$, this makes at most $3\theta n^2$ mistakes. If fewer than $\theta n^2$ keys have such a block, the overall error fraction is at most $4\theta$. This contradicts (1) with $q=q_0$ when $R\nu=o(1)$. Thus at least $\theta n^2$ keys have a block supplying all three states at density at least $\theta$.

## 4. Counting patterns and removing identifications

Use one such block for each of the good keys. Draw $s$ rows and $t$ columns independently in it. The specified pattern has probability at least $\theta^{st}-4st\epsilon$ by replacing its tests by their block means one at a time. Indeed freeze all other vertices of the pattern. All the remaining factors separate on the two unfrozen variables, so the regularity estimate applies. This counts at least $\tfrac12\theta^{st}\lambda^{s+t} n^{s+t}$ tuples at every good key. The block is common to all the patterns of this fixed size.

Drop $a=u$ and any coincidences among the free vertices or initial columns. These cost $O_{s,t}(n^{1+s+t})$ in total, since at a fixed key the maps from a wedge to each of $x,y,j$ are injective and $y\ne j$ when $a\ne u$. For a $+$ or $-$ position in pattern row $i$ and query column $d$, the new row $r_{id}=T_{b_d} y_i$ is injective in $b_d$ on its domain. For a $+$ position the new letter $v_{id}=L(r_{id},j_i)$ is also injective in $b_d$, and cannot equal $b_d$. Freezing all other queries therefore removes collisions against earlier vertices or across different queries at the same cost. Within a query, new rows for distinct wedges are distinct by Latin uniqueness.

For a repeated fourth letter in two $+$ positions in the **same** query the two wedges yield an actual pair of rectangles of identical ordered entries. There are at most $\nu n^5$ choices for these five free variables, counting the two key letters, two wedges and one query. The remaining choices cost at most $n^{s+t-3}$. Since $\delta>0$ implies $R\ge\delta$ by the diagonal and the cell count, this is $o(n^{2+s+t})$. Summing over the bounded number of collisions and patterns and dropping keys with large losses leaves $\Omega_\delta(n^2)$ keys (constants may depend also on $s,t$), as claimed.

The construction permits other unspecified cells of the ambient table. Prescribing a $-$ or $*$ is a genuine absence statement. The construction does not force the two opposite cells of a matched pair to be present. In particular it does not prove a four-set on seven vertices.

## 5. Checks and a distinction about the output letters

[DATA] [Marked tests](code/check_codex_corner_patterns.py) check the fixed-row-set comparison in §2, charging ordered misses, and count the same-query collisions exactly. On 44 thinned or full tables there were 24,146 weighted fibres, 87,471 selected positive positions, 356,959 ordered same-query collisions including repetitions, and 796,812 fresh two-by-two assignments. All 81 patterns occurred across the sample, with no assertion for a particular board. On the cyclic boards alone only 64 occurred with the freshness restriction. Indeed in addition tables two positive answers in one query have the same letter $b+u-a$. This illustrates the need to charge those collisions separately. The finite computations do not check the asymptotic regularity step.

## 6. Prescribing one wedge and packing extensions through it

Keep $N=o(n^3)$ and $R\nu=o(1)$. Fix a pattern, a cell mark $A$ and any family $\mathcal W$ of ordered wedges in $A$. Require every upper wedge and the bottom wedge of every $+$ to lie in $\mathcal W$. Every single third cell at a $-$ must be in $A$. As before the two absence tests refer to the ambient table. This simultaneous restriction has a useful hereditary property. For **every** subfamily $\mathcal V\subseteq\mathcal W$ of size at least $\xi n^3$ there are $\Omega_{\xi,s,t}(n^{2+s+t})$ fresh assignments with the same requirements using $\mathcal V$. In fact, if $d_{yj}$ counts the wedges of $\mathcal V$ with these ordered columns, then
$$
          \sum_{y,j}d_{yj}^2\ge |\mathcal V|^2/n^2\ge\xi^2n^4 .
$$
Use these ordered pairs in §1, taking $Q$ from $A$. Repetitions in the initial count are harmless. In particular the two marks in §1 may be the very same arbitrary family of ordered wedges.

Choose a particular upper position or the bottom pair at a particular $+$. Let $D(w)$ be the number of assignments through the prescribed wedge $w$ in this role. Then
$$
  \lim_{\eta\downarrow0}\limsup_n n^{-3}
     |\{w\in\mathcal W:D(w)<\eta n^{s+t-1}\}|=0.               \tag{2}
$$
Indeed, a subfamily of size $\xi n^3$ of these wedges would give the hereditary count entirely inside it. Counting by the specified role gives at most $\eta n^{2+s+t}$, impossible for sufficiently small $\eta$. The same argument with the cell example in §1 gives (2) for **any single occupied cell role** with denominator $n^2$ and threshold $\eta n^{s+t}$, when the only mark is $A$. In that case restrict all occupied cells to the exceptional subfamily of cells. Both conclusions allow finitely many patterns and roles simultaneously by a union bound. They give a lower tail, without requiring any one fixed $\eta$ to work off $o(n^3)$ or $o(n^2)$ exceptions.

For an upper wedge with at least $\eta n^{s+t-1}$ extensions one can choose $\Omega_{\eta,s,t}(n)$ of them having pairwise disjoint vertices outside its two cells. The key is fixed, leaving $s-1$ upper wedges and $t$ queries free. Specifying any one additional vertex costs a factor $n$ in the trivial upper bound. For another upper wedge this follows by injection into each of its three row and column coordinates. For any new row or fourth letter fix the other upper wedges first and use injectivity in the query. A fixed extension therefore conflicts with $O_{s,t}(n^{s+t-2})$ others, so greedy selection works. This last assertion concerns an **upper** wedge. In particular it does not prescribe an entire rectangle.

## 7. Almost complete monochromatic packings and their count

Give the cells and the ordered wedges two arbitrary colourings, each with a bounded palette. Require all displayed occupied cells in a tile to have a single cell colour, and all its upper and positive bottom wedges a single wedge colour. These colours may vary from tile to tile. Write $p,d$ for the number of $+,-$ positions, so a tile uses
$$
                        h=2s+2p+d
$$
distinct occupied cells. The freshness conditions make them distinct also when $s=1$ or $t=1$. The packing is disjoint on the displayed cells. Its holes and unavailable queries are always judged in $E$.

In any remaining family $A$ of $\xi n^2$ cells one can choose a cell colour with $\Omega(\xi n^2)$ cells. Cauchy in the rows gives $\Omega(\xi^2 n^3)$ ordered wedges on those cells up to palette constants. A largest wedge colour supplies $\mathcal W$ in §6. Hence there are $\Omega_{\xi,s,t}(n^{2+s+t})$ eligible tiles entirely on the remaining cells, with constants also depending on the palettes. A maximal packing consequently covers all but $o(n^2)$ cells. This applies to every maximal packing including one assembled by arbitrary greedy choices. For a fixed finite set of patterns we may even change the required pattern at each step as long as the remaining cell density has a fixed positive lower bound.

Suppose every query column has at least one $+$ or $-$. Count a tile only by its unordered set of $h$ displayed cells. Each such set accounts for at most $h!$ assignments, since naming the displayed roles determines every query and all upper wedges. For any fixed $\xi,\kappa>0$ and integer $k$ with
$$
                 \kappa n^2\le k,\qquad hk\le |E|-\xi n^2 ,
$$
the number $\mathcal P_k$ of unordered packings of $k$ tiles satisfies
$$
           \log \mathcal P_k=(s+t)k\log n+O_{\xi,\kappa,s,t}(k).  \tag{3}
$$
Take the product of the preceding lower bounds along the greedy procedure and divide by $k!$. For the reverse inequality there are at most $n^{2+s+t}$ assignments before any restrictions, and each packing admits all $k!$ orders. Use $\log k!=2k\log n+O_\kappa(k)$. As above the constants may depend on the palette sizes. If a column is entirely $*$ the same estimate counts tiles with those query labels recorded explicitly. All the patterns in these statements use one common key **within a tile**. Keys need not agree across tiles.

For instance, on any positive-density sequence with $N=O(n^2)$, subject to the ordinary scarcity input, this yields almost complete packings for each of the $81$ two-by-two patterns, including under fixed colourings. Conversely a positive-density sequence admitting a fixed pattern and fixed palette sizes for which a maximal packing always leaves at least $\xi n^2$ cells must have $N/n^2\to\infty$ by passing to a bounded subsequence otherwise. No density increment in the general BES problem follows solely from this count.
