# Prescribed extra cells at every turn of a swap walk

[PROOF, provisional hand proof] We combine the colouring of [light moves](light-moves.md) with a single-slot version of the triangle trade. Unlike the proof of [chord fans §2](chord-fans.md), this version can enforce ambient lightness on the chosen slot. All placements below use actual cells of the specified subtable.

## 1. Statement

Let $U\subset E$ have density bounded below and $\min C(E)=o(n^3)$. We can retain a single colour class $D\subset U$ of size at least $|U|/8$ as in light moves, simultaneously for all three choices of grid. Use the $XY$ grid with letters $x$ in $Z$, and write $M_x$ for the matching in $D$.

For any fixed $d\ge2$ there are $\Omega_d(n^{d+2})$ walks with positions $q_i=(a_i,b_i)$ for $0\le i\le d$ and letters $x_i$ for $1\le i\le d$, with the following cells in $D$:
$$
 \begin{array}{ll}
 (a_{i-1},b_i,x_i),\quad(a_i,b_{i-1},x_i) & (1\le i\le d),\\
 (a_i,b_i,z_i)&(i\ {\rm even}),\\
 (w_i,b_{i-1},x_{i+1}) &(1\le i<d),\\
 (a_{i+1},b_{i-1},h_i) &(1\le i<d,\ i\ {\rm odd}),\\
 (w_i,b_i,h_i)&(1\le i<d,\ i\ {\rm even}).
 \end{array}                                                       \tag{1}
$$
Within each part all named vertices are distinct, apart from the indicated reuses. Thus (1) gives
$$
     4d-1+\lfloor d/2\rfloor\ \text{cells on}\
     5d+1+\lfloor d/2\rfloor\ \text{vertices}.                       \tag{2}
$$
There are $\Omega_d(n^{d+2})$ different sets by bounded descriptions. Any prescribed reversal of the **local** order at each turn is allowed. At a reversed turn exchange the neighbouring grid positions and interchange the two step letters in the extra cells of (1).

Every interval of length $s\ge2$ has ambient multiplicity $o(n^{s-1})$. We may also exclude any specified $O(n^3)$ endpoint pairs per interval. With $K_3(X,Z;Y)=o(1)$, for a choice of orders given below, all the correlation and internal replacement conclusions (2)–(3) of [light chains](light-chains.md) hold on this same family, with $J=1+j_U(\kappa)\to\infty$ measured on the original $U$. In particular the $d=2$ family in chord fans (3) can be required to have $cJ\le m_E\le o(n)$ on the root pair, with at least $cJ$ actual lists supplying both extra cells there. Under $N(E)=o(n^3)$ the odd positions can be required missing in $E$.

## 2. A trade starting from any dense set of moves

Use a bipartite graph of moves in $D$ between side 0, occupied in $D$, and side 1, unrestricted. Its edge count is $\Omega(n^3)$ by triangle removal on the three shadows of $D$. Indeed each shadow triangle keeps the occupied position and the two arms of the indicated move. Under the extra reversal assumption use the $\Omega(n^3)$ edges with $C(v,w)\le-\gamma$ from [correlated six §2](correlated-six.md) applied to $D$. Here $C$ denotes the residual Gram kernel of that note, distinct from the ordered box counts.

Take **any** family of $\Omega(n^3)$ of these edges. Choose either side for the centre $q=(u,v)$ and mark $(q,x)$ for each family edge of letter $x$ there. At fixed $v$ take on parts $Z,X,Y$ the triangles
$$
                     (x,u,r),\qquad r=M_xu
$$
of marked moves. They are edge-disjoint by Latin uniqueness. Use their three projections. By triangle removal there are $\Omega(n^4)$ choices in total of $v,y,u,r$ with all three faces. The $u,r$ face determines $x$. Put
$$
        c=M_x^{-1}v,\quad d'=M_y^{-1}v,\quad
        s=M_y u,\quad w=M_y^{-1}r.
$$
The faces require marked moves at $(u,v)$ of letters $x,y$ and at $(w,v)$ of letter $y$. The endpoints in the chosen order are $(c,r),(d',s)$. Thus $(w,r,y)$ is a cell, and at a centre on side 1 the image $(d',r)$ is occupied. At a centre on side 0 it is $(w,v)$ that is occupied. These give exactly the last three lines of (1). The two-edge walk determines all the data. There is no multiplicity payment for an auxiliary slot.

We can simultaneously require the vector comparisons of [light chains §3](light-chains.md), assuming its (4) on the marked family. Use the same perpendicular covariance cutoffs and bins on the original $(q,x)$ **before** triangle removal. The load of an original mark is one. The new $y,u$ face preserves the bin and intermediate bound at the very same $q$. Each $(q,x,y)$ has load at most one, so the fixed tail comparison costs arbitrarily little after fixing the leading bins. This proves the claimed positive count with scalar products at least $\beta^2/2$ for all tests. There is no need to test the vectors of the extra edge at $(w,v)$.

## 3. Joining the walks

Prove the assertion on dyadic lengths $l$ before distinctness and dispersion for every positive-density edge family above, with either starting side and every specified choice of local orders. For the one-step case just take the family. For the induction to $2l$ prescribe the left and right halves as walks from the common centre, reversing the left specification. This reverses also its local orders and carries the proper aligned dyadic intervals to aligned intervals.

For each of the two prescriptions call an initial edge good when there are at least $\zeta n^{l-1}$ continuations including that edge and meeting the induction thresholds. The two good sets have dense intersection for sufficiently small fixed thresholds. Indeed let the original edge density floor be $\delta$ in $n^3$ units. Use the induction constants at floor $\delta/4$ for each prescription, and take $\zeta$ less than both count constants. If one bad family had size at least $\delta n^3/4$, induction within that family alone would give more than $\zeta n^{l+2}$ accepted walks, contradicting badness. This argument needs only density because §2 starts from arbitrary dense edge families.

Apply §2 to the intersection in the specified order at the middle turn. Without vector tests every pair of continuations works. With vector tests we restrict the prescriptions recursively. Use the same length-$l$ specification **outwards** on both sides, with the central order freely chosen. Thus in the written walk the right half has the chosen shorter pattern, and the left has its reversal with all local orders flipped. The length-two order may be chosen forward. For a longer non-dyadic walk take a prefix of a dyadic pattern.

In this version there is only one continuation law at each good edge. Test $R(V_xq)$ along the direction of $-R(q)$, and the mean of $R$ at the far end of uniform accepted continuations along the direction of $(-1)^l R(q)$. The inner products with those directions have a fixed positive lower bound by edge negativity and the previous full-interval bound. Section 2 supplies positive inner products between the two neighbours and between the two conditional means. By independent continuation a fixed positive fraction of the continuation pairs then have positive far-end inner product above a fixed threshold. This gives $\Omega(n^{2l+2})$ walks with all the required comparisons. The split recovers both continuations. We use no symmetry of the two cross corners. In fact demanding both orderings at one turn would require a four-cell box in one of the projections.

## 4. Dispersion, collisions and multiplicity

Apply [light moves (4)–(5)](light-moves.md) on every interval of length at least two, at the larger dyadic length before taking prefixes. The total loss is negligible. The odd-position restriction when $N=o(n^3)$ follows because adjacent occupied positions give a box except for loops.

For distinctness of the main position coordinates, letters and even-position symbols use [light chains §7](light-chains.md). In particular equal even symbols are covered by the sparse endpoint lists. A turn's extra row and extra symbol are each injective functions of **either** of its two step letters when fixing its central position and the other letter. In the forward order, varying $x_i$ varies $b_{i-1}$ injectively, hence also $w_i$ and $h_i$ by their formulas and Latin uniqueness. Varying $x_{i+1}$ varies $w_i$ and $a_{i+1}$ injectively, again determining distinct $h_i$. The reversed order follows by reversal. This gives the following exclusions.

* For a collision between two different turns, vary the earlier turn's first letter, with its central position and all later data fixed. The later turn is unchanged.
* For a collision with any main position or its symbol, vary the letter on the side of the turn centre away from that position. For a collision with a letter, vary one of the two local letters different from the one being compared.

For each choice the free data are the central position and all but one letter, so each loss is $O(n^{d+1})$ at length $d$. This proves all distinctness assertions. Each extra row and symbol is uniquely recovered from the main walk and the local orders. Counting $d+1$ main rows, $d+1$ columns, $d$ letters, $1+\lfloor d/2\rfloor$ even symbols and $2(d-1)$ extra vertices gives (2).

In the vector version apply [correlated six (2)](correlated-six.md) to keep the surplus over the compact contribution. Use the fixed-exterior deletion of [light chains §6](light-chains.md) unchanged, with the original occupied set of $U$ in its weight. The upper bound on the loss sums over **unrestricted** exteriors and interiors and needs only the positive full-interval Gram bound on the constructed family. All additional cells are already determined, so a replacement of main positions and letters is counted just once, even though a turn meeting the interval boundary may change its extra cells. This proves §1. At length two use [chord fans §3](chord-fans.md) for mutually disjoint lists off the root.

The excess of vertices over cells in (2) is $d+2$. These longer walks alone do not attain excess three.

[DATA] [Checks](code/check_codex_light_moves.py) tested 10,065 trades at the two kinds of centres and 14,836 injectivity checks in both orders of varying the two incident letters. The asymptotic count and comparison assertions use the hand arguments.
