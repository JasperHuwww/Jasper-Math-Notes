# Variation inside a link is necessary at fifteen colours

[PROOF, provisional, priority independent challenge] For fifteen-coloured partial $S(4,6,n)$ systems there is an absolute $\gamma>0$ such that at all sufficiently large orders
$$
 \eta+\frac{N_6}{n^5}+
   \mathbb E_K\sum_{i=1}^{15}\inf_{\alpha\in[0,1]}
      \mathbb E_{x,y}G_{K,i}(x,y)(D_{G_{K,i}}(x,y)-\alpha)^2
 \ \ge\ \gamma .                                                     \tag{1}
$$
As in [pencil links §1](pencil-links.md), $\eta$ is the missing fraction of four-sets, $N_6$ counts monochromatic sets of six blocks on at most seventeen points, $K$ is a uniform anchor pair and $G_{K,i}(x,y)$ denotes coverage of $Kxy$ in colour $i$. Use the common-neighbour count $D_G$ divided by $n$ and full averages with zero padding, equivalent here to using $n-2$. Each anchor and each colour has its **own** approximating level. No condition on the step complexity, trace norm or approximability of any limiting kernel is imposed.

This strengthens pencil links (1). The theorem requires variation in any putative low-count sequence. It leaves open whether the last term can be dropped.

## 1. Comparing the same two groups on three axes

Throughout the proof assume that (1) fails along a sequence with left side tending to zero. Write $d=1/15$, and fix a colour. At a triple $T=abx$, each block through $T$ in this colour gives a group of three extension points. Order a group with one point first and the other two in either order. For any two distinct ordered groups use three binary matrices $A,B,C$ of size three by three, reading the crossing edges of $G_{ab},G_{ax},G_{bx}$ between the groups with the same orders.

Let $M(A)$ be the sum of the four entries with exactly one index equal to $1$, and put
$$
                  L(B)=2B_{11}+\sum_{j,k=2}^3 B_{jk}.
$$
Every good comparison satisfies, simultaneously for arbitrary $0\le u,v\le1$,
$$
            2M(A)+uL(B)+vL(C)\le 2+2A_{11}.                          \tag{2}
$$
Indeed, in [pencil counts §2](pencil-counts.md) a simplex gives just one cell at identical positions on all three axes. The corner $(1,1)$ costs at most four, each other cell at most two. A pencil has either a single cell or a full three-cell star on just one axis. On $B$ or $C$ any star has weight two. On $A$ it has at most one mixed entry unless centred in the first position, when it has two and hits $(1,1)$. This proves (2). Bad comparisons have bounded cost.

## 2. Selecting one anchor

Use [saturated wedges §4](saturated-wedges.md) and [pencil levels §§2–3,5](pencil-levels.md), including the triangle excess in [pencil counts §5](pencil-counts.md). We recall precisely the inputs used here.

* After discarding $o(n^2)$ anchors, the normalized edge-codegree levels divided by $d^2$ are uniformly within $o(1)$ of vectors from a fixed finite list. Write $p_{K,i}$ for the rounded coordinates. A flat coordinate has value one and its link has cut error $o(1)$ from $d$. Every other coordinate is in $(7/4,2)$. In each such coordinate the limit has an isolated constant square of measure $1/p_{K,i}$ and an isolated remainder admitting a countable partition into independent sets. The degree is $d$ and the common-neighbour kernel equals $p_{K,i}d^2$ on the support. These are simultaneous subsequential statements.
* A positive proportion of anchors have some nonflat coordinate. In each nonconstant vector realized in a typical limit, at least one such coordinate is at most $15/8$. Indeed if $m$ coordinates are nonflat, the constant squares containing a typical point have levels summing to $m$ over these coordinates. Their number is $k>m/2$ and $m\le15$, so $m/k\le15/8$.

Pass to a subsequence on which the frequencies of all vectors converge. Drop vectors of zero limiting frequency, at a cost of $o(n^2)$ anchors. Choose the **smallest** nonflat coordinate $p$ remaining, so
$$
                                7/4<p\le15/8 .                        \tag{3}
$$
Take one fixed colour with this value on a positive proportion of anchors. Henceforth write $p_K$ in this colour, $\rho_K=p_Kd$, and $H_K=1_{p_K>1}$. On exceptional anchors use arbitrary flat labels. The graph $H$ has $o(n^3)$ triangles by [pencil links (4)](pencil-links.md), since $3(7/4)d>1/3$.

Choose a typical sequence of anchors $K=ab$ with $p_K=p$. Extract a cut limit $W$ of $G_{ab}$, retaining the two marks $H_{ax},H_{bx}$ on the vertices. Use $R$ for the isolated remainder of measure $r=1-1/p$, and also for its approximating vertex sets. Put
$$
                  f=\lim\frac1{|R|}\sum_{x\in R}(H_{ax}+H_{bx}) ,
$$
using finite cardinality here. Take further subsequences as needed. Only $o(n)$ pivots have $H_{ax}=H_{bx}=1$, by typicality and triangle scarcity.

We specify the additional typicality requirements. The number of bad group comparisons summed over the pivots of $ab$ is $o(n^3)$, and for all but $o(n)$ pivots both other anchors are typical. The block incidence errors for outgoing counts and edge weights used in §4 below sum to $o(n^3)$ in unnormalized counts over the blocks at $ab$. The justifications in §4 give these estimates in mean over anchors, so they can be imposed before taking limits or choosing $R$. At a fixed anchor there are $\Theta(n^2)$ blocks in the colour by the degree estimate. Each gives a designated $K_4$ in the link, and these cliques partition the edges. Only $o(n^2)$ designated cliques cross out of $R$ by isolation.

## 3. The second-moment gain without a step assumption

Write
$$
                  I=\frac{\int_{R^2} W^2}{dr}.
$$
The square in the numerator is pointwise. We claim
$$
                 \frac{16d}r-12pd\ \le\ 4I\
                             \le\ 1-3d(2-f).                          \tag{4}
$$
For the lower bound use the whole-clique Cauchy argument of [pencil links §3](pencil-links.md). For a random ordered designated clique in $R$ each point is asymptotically uniform there and each ordered pair follows the edge law $W/(dr)$ in bounded fixed tests. Thus the mean squared $L^2(R)$ norm of the sum of its four rows is $4dI+12pd^2$ in the limit. The integral of the sum is $4d$ up to vanishing error. Cauchy gives at least $16d^2/r$, proving the first inequality.

For the upper bound we give details of the conditioning. Keep finitely many independent parts of $R$ missing at most $\delta$ in ambient measure. Refine them into a fixed finite partition with parts $I_j$ of positive measure, using the same approximations by whole vertices as in pencil links §3. At pivot $x\in R$ list all $y\in I_j$ adjacent to $x$ in $G_{ab}$. Denote the length by $l_{xj}$. Draw $y,y'$ independently from this list, putting them first in their respective groups. Use weight $l_{xj}/n^2$. The total mass is $dr+O(\delta)+o(1)$. Drop lists shorter than $\epsilon |I_j|n$ for measure $|I_j|$, losing at most $\epsilon$ in mass, and drop exceptional pivots. Repeated groups and bad comparisons cost $o(1)$ at fixed parts and $\epsilon$, since each group has just three possible first points and the total bad count is $o(n^3)$.

Set $u=1-H_{ax}$ and $v=1-H_{bx}$ in (2). For each retained list, $A_{11}$ has mean $o(1)$ by independence of the part in $W$. Every used term $L$ has mean $6d+o(1)$ by the cut estimate on its own flat axis. These replacements hold on the **same list** because the two draws are independent, every position has atom at most $3/l_{xj}$, and the same two groups are used on all axes. There is no conditioning of one side on a hit from the other. The total weighted mean of $u+v$ before discards is $dr(2-f)+O(\delta)+o(1)$ by the degree estimate, isolation and bounded marks.

The weighted mean of $M(A)$ tends to $4\int_{R^2} W^2$ in the successive limits. To see the required error estimate, use cut replacement first, then let $P$ average $W$ in its first coordinate over each $I_j$. For one mixed term take $y'$ against a uniform partner $z$ of $y$ in its group at $x$. At each retained list the conditional density of $y'$ on $I_j$ is at most $1/(\epsilon |I_j|)$. Summing the weighted marginal of $z$ over pivots at a fixed $j$ gives density at most $|I_j|+o(1)$, since each ordered pair $(y,z)$ has two possible pivots in its designated clique and we choose the partner with probability $1/2$. Consequently replacing $W(y',z)$ by $P(y',z)$ costs at most $\epsilon^{-1}\int|W-P|+o(1)$ over the retained first parts. Work on the vertex intervals, moving the fixed parts to whole vertices at vanishing cost for each fixed partition. Now $P(y',z)=P(y,z)$. Restoring short lists costs $O(\epsilon)$ and restoring the omitted parts costs $O(\delta)$. The pivot restriction to $R$ loses only $o(1)$ on cliques meeting both sides. The same ordered-pair count and cut convergence on the fixed tests in $P$ give $\int_{R^2}WP$ up to these errors. The four terms have that same limit on averaging the two partners and the two orientations. Refine the partition at fixed $\epsilon,\delta$ until the $L^1$ error tends to zero on the retained parts, then decrease $\epsilon,\delta$ to zero.

After division by $2dr$, (2) now gives the upper bound in (4). Only the first position was refined. In particular no lower step approximation or bound on the trace norm enters (4).

## 4. Paying for the possible second nonflat axis

We need an upper bound on $f$ for **the same side** $R$. We prove
$$
                      3(p-1)f\le 11-5p .                            \tag{5}
$$
This part follows the same-core count of [pencil marks §4](pencil-marks.md), now retaining the actual fraction $f$ on the selected side. No calibration between the sides is needed.

Let $E$ be an actual block in the colour, $Q$ one of its four-sets, $T$ one of its triples and $K'$ a pair in $Q$. Use the counts of [pencil counts §§2–3](pencil-counts.md). Write $D=nd/3$ and $Z_Q=c_Q/(nd)$. The weight $w_{K',Q}=e_{K',Q}/3$ and the demand $m_{E,T}$ satisfy
$$
 \frac{w_{K',Q}}D=\rho_{K'}-Z_Q+o(1),\qquad
 \frac{m_{E,T}}D=\frac{1-3\sum_{J\in\binom T2}\rho_J}{2}+o(1).        \tag{6}
$$
The errors vanish in mean absolute value over block incidences. The first is the actual link codegree identity and the second is [pencil rows (2)](pencil-rows.md) after replacing $R_{J,Q}$ there by the rounded value $\rho_J$. These substitutions are justified on covered faces by the edge-error assumption, with bounded multiplicity inside a block. Also $Z_Q\le d$ up to vanishing mean positive excess. Indeed almost every four-set has at least one flat pair, by triangle scarcity of $H$, and $Z_Q$ is dominated by that pair's codegree divided by $nd$. Sampling four-sets through actual blocks in a fixed colour has bounded density against uniform sampling, by packing and the block count.

Average each absolute error or positive excess first over the incidences in a block and then over the pairs in that block. The number of blocks through a typical pair in this colour is $(d/12+o(1))n^2$. Thus the normalized estimates hold in mean also after selecting a typical $K$ as in §2. The residual weight from bad angles in pencil counts (3) is $o(n^5)$ globally, hence $o(n^3)$ for a typical $K$ even if we first count the entire residual of every block containing $K$. All these estimates precede the choice of the side.

Restrict to the blocks through $K$ whose four other vertices lie in $R$. This retains a limiting fraction $r$ of the blocks through $K$, by regular degrees and isolation. In this law a uniform vertex $x$ outside $K$ in the block is uniform on $R$ up to vanishing total variation error. Every pencil with common pair $K$ has each member meeting its transversal at a vertex outside $K$. Hence it stays on the same side unless some block crosses. The crossing blocks account for $o(n^3)$ incidences since there are $o(n^2)$ of them and each occurs in $O(n)$ angles. Each intact pencil contributes four directed units from its members and two units from its transversal to the edge weights at this pair. Thus two thirds of those weights count directed units, up to $o(n^3)$. The total of these units is bounded by the outgoing demands $m_{E,T}$ over $T\supset K$ in our restricted blocks.

Divide by $D$ times the number of restricted blocks. There are six $Q$ and four $T$ through $K$ in each. Using (6) on each side gives
$$
     4(pd-d)\ \le\ 4\cdot
                 \frac{1-3d(p+2+(p-1)f)}2
$$
in the limit. Here the two additional levels at $ax,bx$ are each at least one, and at least $p$ when nonflat, by the choice of the minimum. Exceptional pivots cost $o(1)$. Rearranging proves (5).

## 5. Contradiction

Combining (4) and (5) with $r=1-1/p$ requires
$$
      \frac{16p}{15(p-1)}-\frac{12p}{15}
                  \le\frac35+\frac{11-5p}{15(p-1)} .
$$
But the left side minus the right side is
$$
      \frac{10-12(p-1)^2}{15(p-1)}
                         \ \ge\ \frac{13}{210}>0                    \tag{7}
$$
by (3). The expression decreases for $p>1$. This proves (1).

The small gap in the unweighted comparison is unnecessary. The weight two on the first corner of the other axes in (2) is permitted because a star through that corner has no other entry in the lower two by two square. The same exceptional corner on the measured axis is negligible in the test on independent parts.

[DATA] [check_mixed_cells.py](check_mixed_cells.py) builds the two full components and reads off all three matrices from active faces. The 17,280 masked comparisons satisfy (2). In 624 tests the additive term involving $A_{11}$ is needed. The script checks the first-part multiplicity on 63,706 pairs of list entries in 60 link packings and the normalizations including (7) on 1,001 rational values of $p$. These are finite checks, with no certification of the compactness, conditional sampling or global incidence arguments.
