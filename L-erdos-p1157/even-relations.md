# Even words, transposed rectangles and short signed relations

[PROOF, local draft, unrefereed] The initial results hold for every dense partial Latin square. We keep the notation of [reverse words](reverse-words.md) for the diagonal walk, but here the edge density $\alpha=|E|/n^2$ can be any number in $[0,1]$. The three parts $X,Y,Z$ each have size $n$. Define $M_t:X\to Y$ by the matching at $t\in Z$ and write $A$ for the mean of the partial involutions $(x,y)\mapsto(M_t^{-1}y,M_t x)$. Let $R$ average the column at each fixed row.

**Later length-four result.** [Paired directions §§6–10](paired-directions.md) gives positive $D_{2l}$ in every orientation and at every fixed $l\ge2$ already at arbitrary positive density with $N(E)=o(n^3)$. It excludes prediction by lists of any fixed size with a positive loss uniform in the list size. This uses no half-density hypothesis.

**Later result.** [Five reversals](five-reversals.md) excludes every one of the equivalent conditions of §6 in the half regime. The results in §§1–3 are independent.

**Update.** [Triangle correlation §§4–7](triangle-correlation.md) forces diverging joint letter multiplicity on almost all red cells under the second labelling hypothesis of §§6–8 below.

## 1. One closed track and one open track

For every fixed integer $l\ge2$ set
$$
 D_{2l}=\operatorname{tr}(R A^{2l})-\frac1n\operatorname{tr}A^{2l}.
$$
Then $n^{2l+1}D_{2l}$ counts paths of $2l$ moves for which the start and end have equal rows but **different** columns. We have
$$
 D_{2l}\ \ge\ \alpha^{4l}-\frac1n\operatorname{tr}A^{2l}.
 \tag{1}
$$
Indeed $R$ dominates the constant projection, $A^{2l}$ is positive semidefinite and Jensen gives $\langle1,A^{2l}1\rangle\ge\langle1,A1\rangle^{2l}$. The last one-step mean is $n^{-3}\sum_t |M_t|^2\ge\alpha^2$, with $|M_t|$ counting matched pairs.

Take a starting row $x_0$, a starting column $y_0$ and a word $t_1,\dots,t_{2l}$. The first track alternately applies $M_t$ and $M_t^{-1}$ from $x_0$ and the second applies the opposite maps from $y_0$. Write the successive edges as $E_i,E'_i$. If the row returns and the final column is $y_{2l}\ne y_0$, then
$$
 \sum_{i=1}^{2l}(-1)^{i-1}(r_{E'_i}-r_{E_i})=e_{y_0}-e_{y_{2l}},
 \quad r_{(x,y,t)}=e_x+e_y+e_t .
 \tag{2}
$$
This has the form of the integer relations of [approximate labels §9](binary-labels.md). The common letters cancel, and all internal track vertices cancel.

All but $O_l(n^{2l})$ of these paths have $2l$ distinct letters, $2l$ distinct rows and $2l+1$ distinct columns. To see the first assertion, parameterize by the $2l$ vertex positions of the first cycle, with its start specified, and the initial column of the other track. Equality of two cycle vertices of the same type costs one free choice. Adjacent equal letters force such a repeat. For nonadjacent equal letters the two cycle edges use disjoint formal positions. Fix three of their endpoints to force the fourth. For coincidences across tracks, use that given the first cycle each position of the opposite track is an injective function of its initial column. For a repeat inside the opposite track, exclude the endpoint pair since it does not coincide. The intervening word is a proper interval. Specify the first cycle by its vertex at the start of the interval, the second track by its value there, and all letters except one inside and one outside the interval. The interval must close the second track, uniquely determining its one omitted letter by following the known prefix forwards and the known suffix backwards from that value. Closing the first cycle then determines the remaining letter in just the same way. All positions, including any earlier ones in the second track, are recovered by injectivity. This gives at most $n^{2l}$ choices. Only the first track is a cycle. There is no assumption of a closed second track.

On the remaining paths the $XZ$ projection is a single simple $4l$-cycle. At every $t_i$ pass from the edge of one track to the other. The $X$-pairs in the first track are $(2,3),(4,5),\ldots,(2l,1)$ and those in the second are $(1,2),(3,4),\ldots,(2l-1,2l)$. The traversal therefore uses every edge. As in [odd extension §5](odd-extension.md), no proper nonempty subset of such a support can give an integer relation with boundary confined to $Y$.

In particular $\liminf D_{2l}>0$ gives $\Omega_l(n^{2l+1})$ different supports and $\Omega_l(n^2)$ pairwise edge-disjoint ones, with constants also depending on the liminf. A fixed edge on the first track fixes two vertices of the original cycle. A fixed edge on the other track determines one letter, which restricts the two corresponding first-cycle vertices to at most $n$ choices, and then the second starting column is determined. Thus a fixed edge is in at most $4l n^{2l-1}$ paths.

## 2. A rectangle statistic at length four

Let $N(a,b,c,d)$ count ordered occupied rectangles whose array of letters is
$$
 \begin{pmatrix}a&b\\ c&d\end{pmatrix},
$$
including repeated rows or columns. Let $O=\sum N(a,b,c,d)^2$ and $O^\top=\sum N(a,b,c,d)N(a,c,b,d)$. Then
$$
 n^4\operatorname{tr}A^4=O^\top
 = O-\frac12\sum_{a,b,c,d}\big(N(a,b,c,d)-N(a,c,b,d)\big)^2.
 \tag{3}
$$
In fact the first closed track gives the array with entries $t_1,t_4,t_2,t_3$ in reading order and the second gives $t_1,t_2,t_4,t_3$. The starting positions of the two cycles distinguish the indicated rows and columns. This explains the transpose. An ordinary count of pairs with the same four entries in the same order gives an upper bound only.

Consequently any order-$n$ sequence of density at least $\kappa>0$ with $\limsup O^\top/n^5<\kappa^8$ has $\Omega(n^5)$ eight-edge supports as in §1. The conclusion holds in particular when $O=o(n^5)$. The hypothesis applies to the partial square actually used, so an upper bound for the host suffices. There is no assumption on odd walks. For an abelian group table every simultaneous even word returning on the first track returns on the second, so no unconditional positive lower bound for $D_{2l}$ at positive density alone is possible.

## 3. Meaning of the deficit for paths of half the length

Put $C=A^l$ and $p_{u,x}=\sum_y C(u,(x,y))$ for grid cells $u$. Then
$$
 D_{2l}=\frac1n\sum_{u,x}
  \left(p_{u,x}^2-\sum_y C(u,(x,y))^2\right).
 \tag{4}
$$
This is just multiplication of the symmetric matrix $C$ out from the middle of the walk. Thus if $D_{2l}=o(1)$, for each $u$ there is a function $f_u:X\to Y$ such that
$$
 \frac1{n^2}\sum_{u,x}\sum_{y\ne f_u(x)} C(u,(x,y))=o(1).
 \tag{5}
$$
Indeed take a most frequent column in each group. Its omitted mass $d_{u,x}$ satisfies $d_{u,x}^2\le p_{u,x}d_{u,x}\le p_{u,x}^2-\sum_y C(u,(x,y))^2$. Apply Cauchy–Schwarz. If the analogous deficit with the parts swapped also tends to zero, intersect the two lists of most frequent positions. For almost every $u$, almost all the endpoint mass is then supported on a **partial matching**. Conversely (5) implies $D_{2l}=o(1)$ since $p_{u,x}\le1/n$ for $l\ge1$ by forcing the last letter, and each summand in parentheses is at most $2p_{u,x}d_{u,x}$.

For $l=2$ this gives a deterministic interpretation. At a fixed $(u,v)\in X\times Y$ one may label each $x$ by a most frequent $y$. Choose an occupied $(u,b)$ with letter $t$, an occupied $(x,b)$ with letter $s$, and require $M_t^{-1}v$ and $M_s M_t^{-1}v$ to exist. Apart from $o(n^4)$ choices in total over $u,v,b,x$, the latter column must be the one assigned to $x$ at $(u,v)$. The statement is only on these actual domains. The maps obtained need not be permutations or almost commuting extensions.

All these alternatives concern short relations. A low transposed count by itself does not give a four-edge configuration, and a high count has yet to yield an approximate abelian labelling in the required density regime.


## 4. A nearly complete second labelling at the half threshold

We now combine the two lengths $l=2,3$ with the length-five test of [odd extension](odd-extension.md). Assume the half-density hypotheses there. Give the original occupied cells the name red and the missing cells the name blue. Denote the actual partial Latin labels by $L(x,y)$. Suppose in both the current orientation and the one interchanging $X,Y$ (retaining $Z$ as letters),
$$
 D_4=o(1),\qquad D_6=o(1),\qquad K_5=o(1).
 \tag{6}
$$
Then there is a second partial Latin labelling $C$ of the $XY$ grid by $n$ colours with these properties.

1. It is defined on all but $o(n^2)$ cells. Apart from $o(n)$ colours each colour occurs on $(1/2+o(1))n$ red cells and $(1/2+o(1))n$ blue cells.
2. Except for $o(n^3)$ ordered pairs of cells with the same original label $L$, the two crossed positions have the same $C$ colour and opposite red-blue status.
3. Except for $o(n^3)$ ordered pairs of differently marked cells of the same $C$ colour, their two crossed cells are either both blue or both red with the same original label $L$.

The proof uses no separation assumptions and no density Hales–Jewett. It does not assert that this $C$ can be completed without changing any entries.

### 4.1. The endpoint distributions

Set $W=A/\beta$ with $\beta=1/4$. The row sums of $W^j$ for fixed $j$ are $1+o_{L^1}(1)$ and bounded by $4^j$. Use the sign extension $Z_p(u)$ of [odd extension (1)](odd-extension.md), where $u$ is a cell. In the notation of that proof, $AD=\beta/2+o_{L^2}(1)$, $Af=-(\beta/2)Z+o_{L^2}(1)$ and $AZ=-\beta Z+o_{L^2}(1)$. For $j=2,3$ this gives
$$
 n\sum_y W^j(u,(p,y))
  =\beta^{-j}(A^{j-1}B_p)(u)
  =1+(-1)^{j-1}Z_p(u)+o_{L^1(p,u)}(1).
 \tag{7}
$$
The first equality uses $B_p=n A1_{\{\mathrm{row}=p\}}$. The same formula holds for the column marginals with the separate extension on the other orientation. In particular for each of the two projections the sets with limiting marginal $2/n$ at times two and three are complementary. Their sizes are $n/2+o_{L^1}(n)$.

For each $u$ and $j$, retain one most frequent endpoint at each row and one at each column as in (5), taking the intersection. This loses $o(1)$ mass in mean over $u$, by (6). Keep only endpoints in the two specified active sets for time $j$, and only endpoints of the correct red-blue status relative to $u$ (the same at time two and the opposite at time three). By (7) and the original angle condition these deletions cost $o(1)$ in mean. Call the resulting partial matchings $S_u$ at time two and $Q_u$ at time three. They are disjoint in rows and columns. By (7),
$$
 \mathbb E_u\sum_v \left| W^2(u,v)-\frac2n1_{v\in S_u}\right|
 +\mathbb E_u\sum_v \left| W^3(u,v)-\frac2n1_{v\in Q_u}\right|=o(1).
 \tag{8}
$$
Indeed on every retained row there is only one entry to compare with $2/n$. The errors are bounded by the row-sum errors and the deleted mass, counting the deleted mass at most twice. In particular both matchings have size $n/2+o_{L^1}(n)$. Extend their union arbitrarily to a perfect matching $P_u:X\to Y$, adding $o(n)$ cells on average. We also use $P_u$ to denote its graph.

### 4.2. Consistency and mutual membership

For typical directed steps the matchings at the two ends are close,
$$
 \mathbb E_u\sum_w W(u,w)|P_u\triangle P_w|/n=o(1).
 \tag{9}
$$
In fact the mean mass of $W^3(u,\cdot)$ outside $Q_u$ is $o(1)$. Factor it as $W W^2$ and apply (8) at $w$ with the bounded column sums of $W$. This bounds the mean of $|S_w\setminus Q_u|/n$ by $o(1)$ in the step measure. Since the sizes are equal up to $o_{L^1}(n)$, it also bounds the symmetric difference. Reverse the step by symmetry to get the corresponding comparison between $Q_w$ and $S_u$. This proves (9).

We also have
$$
 \frac1{n^3}\#\{(u,v): v\in P_u,\ u\notin P_v\}=o(1).
 \tag{10}
$$
Indeed the matrix $1_{v\in P_u}/n$ has mean row $L^1$ distance $o(1)$ from the symmetric matrix $(W^2+W^3)/2$ by (8). This proves (10) without any assumption about the matching at a designated starting cell.

### 4.3. A reference row

Choose a uniform row $a$. Provisionally assign colour $P_u(a)$ to cell $u$. Delete the assignment unless
$$
 u\in P_{(a,P_u(a))}.
 \tag{11}
$$
The retained cells of colour $b$ belong to the perfect matching $P_{(a,b)}$, so the result is a partial Latin square. The expected number deleted is $o(n^2)$ by (10), since varying $a$ runs over the entire matching at $u$. Before deletion the expected fraction of directed moves with different endpoint colours is $o(1)$ by (9). Each deleted cell belongs to at most $2n$ oriented moves counting both endpoints. Finally the matchings $P_{(a,b)}$ have total absolute red-size discrepancy from $n/2$ of $o(n^2)$ in expectation over $a$, by (8) and the imposed statuses of $S,Q$. Choose one row with the sum of the three normalized errors tending to zero. Since total missing mass is $o(n^2)$, passing from these matchings to the retained subsets costs only $o(n^2)$ more. This proves properties 1 and 2, using the flip of the original marks.

For property 3 the number of ordered mixed pairs of one colour, summed over colours, is $n^3/2+o(n^3)$. The number of these pairs with the first crossed cell red is $n^3/4+o(n^3)$, by the cut estimate on the original occupancy over the two rectangles per colour (one for each order of the colours of the marks). The same holds for the second crossed cell. But property 2 already supplies $n^3/4+o(n^3)$ ordered mixed pairs with both crosses red of the same original label, since $\sum_t |M_t|^2=(1/4+o(1))n^3$ and crossing is an involution. This proves property 3.

## 5. A local permutation identity

Identify the colours with a copy of $Y$. Extend each row of $C$ separately to a permutation $C_x:Y\to Y$. By property 2, on all but $o(n^3)$ triples $(x,x',t)$ for which both entries exist,
$$
 C_x(M_t x')=C_{x'}(M_t x).
 \tag{12}
$$
In particular this simultaneous local identity follows unless there are many bounded integer relations of one of three specific lengths. More precisely, if in both choices of output part the numbers of supports in §§1 and [odd extension §5](odd-extension.md) are respectively $o(n^5),o(n^6),o(n^7)$ for lengths $8,10,12$, (6) holds. The path-count argument in those sections gives the implication since the multiplicity of a nondegenerate support is bounded at fixed length.

For a reference row $a$ set $V_x=C_a^{-1} C_x$. Then
$$
 V_x M_t a=M_t x,\qquad
 V_x V_{x'}M_t a=V_{x'} V_x M_t a
 \tag{13}
$$
for all but $o(n^4)$ quadruples $(a,x,x',t)$ with the indicated three entries of $M_t$ defined. This follows by applying (12) to the three pairs of rows, each exceptional triple allowing at most $n$ choices for the last row. The first equality alone holds with $o(n^3)$ errors on triples $(a,x,t)$ with both entries defined. Thus a typical anchor gives large overlap in [commuting overlap (3)](commuting-overlap.md). The commutation check in (13) is restricted to inputs at which all three entries exist. It does **not** imply the unrestricted mean Hamming commutation estimate required there.


## 6. Fewer tests and a converse

**Downward propagation.** At the half threshold a single $D_{2l}=o(1)$ implies $D_{2h}=o(1)$ in the same orientation for every $1\le h\le l$. Indeed let $f_u$ be as in (5) at time $l$ and factor $A^l=A^{l-h}A^h$. For each intermediate cell $w$ the mass of $A^h(w,\cdot)$ outside the graph of $f_u$ is at least the minimum missed mass over all functions at $w$. Multiply by $A^{l-h}(u,w)$ and average over starting points, summing over $w$. The column sums of $A^{l-h}$ are $\beta^{l-h}+o_{L^1}(1)$, and all missed masses are bounded by one. Thus the mean minimum tends to zero. Apply the converse of (5). In particular $D_4$ may be dropped from (6).

**Converse.** At the half threshold the following are equivalent for fixed letters $Z$.

* In both orientations $D_6=o(1)$ and $K_5=o(1)$.
* There is a partial Latin square $C$ with $n$ colours on all but $o(n^2)$ cells satisfying (12) up to $o(n^3)$ errors. No balance or converse condition on its colours need be assumed.
* In both orientations $D_j=o(1)$ for every fixed even $j\ge4$ and $K_j=o(1)$ for every fixed odd $j\ge3$.

The first gives the second by §§4–5 and downward propagation. For the second, call a step exceptional if either end is unlabelled, its two colours differ, or the marks fail to flip. There are $o(n^3)$ exceptional steps by the hypotheses. On a $j$-step path returning to the same row, absence of exceptions forces return to the same cell by row injectivity of $C$, and this is impossible at odd length. As in [reverse words §1](reverse-words.md), a fixed exceptional step at a specified position allows at most $n^{j-2}$ paths subject to the row return. Omit the last letter if the fixed step was earlier and otherwise omit the first, recovering it from the prescribed row. Repeat in the other orientation. This gives the third condition and finishes the proof.

Consequently failure to find such a $C$ under the half hypotheses has a witness among just the lengths **ten and twelve** in the sense of §5, on a subsequence. If the proportion of erroneous or missing steps for the best $C$ is bounded below, the maximum of the four normalized support counts at these lengths has positive liminf. The witnessing length or output part may depend on $n$.

## 7. Two systems of matchings

Assume the equivalent conditions of §6. All conclusions below apply to **any** $C$ in the second condition. To see the balance and property 3 of §4 directly, let $a_s,b_s$ be the red and blue sizes of colour $s$. Property 2 provides $(1/4+o(1))n^3$ ordered mixed pairs of one colour with both crossed cells red of the same $L$-label. The number of ordered mixed pairs with the first cross red is
$$
 \sum_s a_s b_s+o(n^3)\le n^3/4+o(n^3)
$$
by the cut estimate on $F$, since $a_s+b_s\le n$. This forces $a_s,b_s=n/2+o_{L^1}(n)$ and gives property 3 by testing each cross.

Write $S$ for the set of colours, $U_s:X\to Y$ for the matching at colour $s$, extended separately to a permutation, and define the red shadows in the new labelling
$$
 B(x,s)=F(x,U_s x),\qquad J(y,s)=F(U_s^{-1}y,y).
$$
Use hats for signs. All entries added in extending the matchings have total size $o(n^2)$ and may be discarded in these shadows. They will contribute at most $o(n^3)$ errors in the next identities.

### 7.1. Overlay rule

For a fixed $s,t$ draw the arrows of the partial injection $U_s^{-1}M_t$ on $X$, colouring the points by $B(\cdot,s)$. Apart from $o(n^3)$ arrows in total, the components with arrows have one of the following forms.

* A two-cycle with different colours.
* A single isolated arrow with both endpoints the same colour.

Indeed an arrow $x\to p$ corresponds to $y=M_t x=U_s p$. If $p$ has an outgoing arrow $p\to q$, then the two $t$-edges have crossed cells $(p,y)$ and $(x,U_s q)$, so (12) gives
$$
 C(x,U_s q)=C(p,y)=s,
$$
forcing $q=x$. The flip makes their colours different. The analogous argument works with an incoming arrow at $x$. Conversely, if $x,p$ have different colours, property 3 applied at $s$ gives the reverse arrow because $(x,y)$ is red. Each failed use of (12) or property 3 costs bounded multiplicity, since the matched pair determines the cross and its colour when present. A missing entry in a matching extension costs at most $O(n)$ choices of the other endpoint or of $t$. Repeated arrows at one point are negligible, with at most $n^2$ genuine loops across all $s,t$. A longer component has every one of its arrows in an adjacent pair failing the two-cycle test. This proves the claimed total exception bound.

Equivalently, on all but $o(n^3)$ choices of a red edge $(x,y,t)$ and a colour $s$,
$$
 \widehat G(U_s^{-1}y,t)=\widehat H(U_s x,t)
 =-\widehat B(x,s)\widehat J(y,s).
 \tag{14}
$$
In fact the first two indicators express existence of the continuation at $p$ and the predecessor at $x$ respectively. Each holds exactly on the two-cycles, so both indicators equal the exclusive OR of the colour bits.

### 7.2. The new red square in two orientations

On almost all red edges $(x,y,t)$ paired with any row $p$, or any column $q$, respectively, in the same counting sense,
$$
 \begin{split}
 \widehat B(x,C(p,y))&=-\widehat F(p,y)\widehat G(p,t),\\
 \widehat J(y,C(x,q))&=-\widehat F(x,q)\widehat H(q,t).
 \end{split}
 \tag{15}
$$
Substitute $s=C(p,y)$ and $s=C(x,q)$ into (14). These substitutions are injective in the extra variable wherever defined. With $s_0=C(x,y)$ we also have
$$
 \begin{array}{ll}
 \widehat B(p,s_0)=\widehat G(p,t)&\text{if } F(p,y)=1,\\
 \widehat J(q,s_0)=\widehat H(q,t)&\text{if } F(x,q)=1.
 \end{array}
 \tag{16}
$$
For the first identity exchange $x,p$ in (15) and use the original flip between the two edges at $y$. Interchange the parts for the second.

Regard the red cells with their $C$-labels as a new partial Latin square. For a pair of its edges at $y$, with row and colour pairs $(x,s_0),(p,s_1)$, the first equations in (15) and (16) give **opposite** signs for $B(x,s_1)$ and $B(p,s_0)$. The same is true at $x$ for the $J$ crosses. Thus in both of these orientations the new square has $o(n^3)$ boxes. In particular $B,J$ have cut discrepancy $o(1)$ from $1/2$ by [half-cap §1](half-cap.md) and total density. The colour orientation of the new square is a separate issue. The two equations do not imply opposite $F$ crosses on a same-colour red pair.

For example, (15) gives an explicit partial isometry on signs at a column $y$. For all but $o(n^3)$ choices of $(x,x',y)$ with both positions red and letters $t,t'$,
$$
 \mathbb E_s\widehat B(x,s)\widehat B(x',s)
   =\mathbb E_p\widehat G(p,t)\widehat G(p,t')+o(1).
 \tag{17}
$$
The exceptional estimates are in mean absolute error, by (15) on the two edges and the almost bijection $p\mapsto C(p,y)$. This uses the unrestricted variable in (15).

## 8. Only one even test is needed

In the first condition of §6 it is enough to assume $D_6=o(1)$ in **one** of the two orientations, together with $K_5=o(1)$ in both. The result is symmetric, so suppose the available deficit is for the row return. This also supplies $D_4=o(1)$ by downward propagation. For $j=2,3$ the marginal formula (7) still holds on both sides, since it used only the odd tests.

Retain one most frequent endpoint per row, requiring the active row and column sets and the indicated red-blue status. This costs $o(1)$ mean mass by the row test and the two marginal bounds. Let $T_u$ be this list. Just as in (8) the mean row $L^1$ error in approximating $W^j(u,v)$ by $(2/n)1_{v\in T_u}$ is $o(1)$. Write $d_u(q)$ for the number of retained entries at column $q$. By summing the errors in each column and using the other marginal bound,
$$
 \mathbb E_u\frac2n\sum_q(d_u(q)-1)_+
 \ \le\ \mathbb E_u\sum_q\left|\frac{2d_u(q)}n-\sum_p W^j(u,(p,q))\right|
   +\mathbb E_u\sum_q\left(\sum_p W^j(u,(p,q))-\frac2n\right)_+
 =o(1).
$$
Deleting all but one retained entry per column therefore preserves (8). This gives both matchings and the rest of §4 applies unchanged.

In particular, given either choice for the part of the twelve-edge boundary, one needs just the two ten-edge tests and that one twelve-edge test. With both ten-edge counts small, either the second labelling exists or a deficit bounded below in its construction forces many twelve-edge witnesses in **each** orientation. This is a sequential statement, with lower bounds along subsequences where the minimum normalized error of (12), including missing entries, stays bounded away from zero.
