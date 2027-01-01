# Pruning three-step paths before taking a sixth trace

[Provisional local hand proof for independent review.] This gives the two-axis version of [six blocks](six-blocks.md). The key point is an operator estimate on the discarded paths **before** squaring. There is no need to estimate the full trace of their square. A different estimate below also gives a single fixed endpoint version.

## 1. Statement

Prescribe any Latin filling of order $h$ in each cell of a full group table of order $m$. In each cell independently relabel two of its three axes by independent permutations with uniform images on ordered lists of up to **four** distinct points. The choice of the two axes and the laws can vary deterministically from cell to cell. Independence between cells is required on sets of at most **six** cells. Let $m,h\to\infty$ without a relative growth condition.

With probability tending to one the joint comparison of [pinned returns §§3–4](pinned-returns.md) holds simultaneously at all three pivots. For each fixed finite palette the vectors of all densities and ordered four-cell pattern counts, in units of $n^2$ and $n^3$ respectively, $n=mh$, achievable by arbitrary colourings after exposure are at distance $o(1)$ in both directions from the seven-tag experiment with any finite tag sizes allowed. The two crosses of a square use two fresh pivot tags even if they project to the same name. The extremal vanishing equivalences at each fixed coverage follow, including exactly seven vertices upstairs and any specified nonempty set of pivots. In particular a positive base liminf suffices to get cubic counts in the lift. The comparison does not assume such a liminf.

All proofs are for full group bases. The operator lemma below can be used separately from this probabilistic setting. Compare [lift profiles §§4–8](../lift-profiles.md) for a one-axis theorem under twenty-wise independence, also on partial Latin bases. We use its weighted vertex estimate.

## 2. A deterministic inequality with a deleted set of paths

Let $P$ have nonnegative singular values $s_i$, left and right singular vectors $l_i,r_i$, $K=\sum s_i^6>0$, $K_2=\sum s_i^4$. For a real matrix $A$ of the same size write $AA^{\mathsf T}A=B+E$. For contractions $U,V$ on the two sides,
$$
 \frac{|\langle A,U(PP^{\mathsf T})^2P V^{\mathsf T}\rangle_F|}{K}
 \ \le\
 \left(\frac{\|B\|_F^2}{K}\right)^{1/6}
       +\sqrt{K_2/K}\,\|E\|_{\rm op}^{1/3}.                    \tag{1}
$$
In fact for any $\|v\|\le1$,
$\|Av\|^3\le\|AA^{\mathsf T}A v\|$ by scalar Jensen in the spectral measure of $A^{\mathsf T}A$, with missing mass placed at zero. Thus
$$
 |\langle U l_i,A V r_i\rangle|
 \le\|B V r_i\|^{1/3}+\|E\|_{\rm op}^{1/3}.
$$
Multiply by $s_i^5$ and sum. Hölder gives $K^{5/6}\|B\|_F^{1/3}$ for the first sum, since $\sum_i\|BV r_i\|^2\le\|B\|_F^2$. Cauchy gives $\sum s_i^5\le\sqrt{K K_2}$ for the other. This proves (1).

For the sparse test of [six blocks §2](six-blocks.md) write
$$
 A_0=\mathbb E_z (L_z-C_{\bar z})\otimes W_z^{\mathsf T}
                    \otimes W_z^{\mathsf T},\qquad |W_z|\le L_z.
$$
Here $L_z$ is the actual matching at physical pivot $z$ and $C_{\bar z}$ averages on each compatible pair of fibres. As there, let $A$ set to zero the rows with equal auxiliary names. This costs $2/m$ in the unit-bounded bilinear test. The opposite names then also differ. Take $P=\mathbb E_\ell C_\ell\otimes C_\ell^{\mathsf T}\otimes C_\ell^{\mathsf T}$ with all names allowed. By [six steps §1](six-arm-returns.md) and [pinched six §2](pinched-six.md), for $k$ conjugacy classes and $K_3=\sum_\pi d_\pi^{-2}$,
$$
 K=mK_3,\quad K_2=mk,\qquad
 ((PP^{\mathsf T})^2P)_{pq}=K/n^3 \quad\text{on }\operatorname{supp} A.
$$
Use the diagonal matrices of the two tests for $U,V$ in (1).

Expand $AA^{\mathsf T}A$ as an average over the three pivot names. Keep in $B$ precisely those paths on which **all three names are distinct**. Each fixed-name factor has both absolute row and absolute column sums at most two, also after the row restriction. The discarded terms therefore have total operator norm at most $8\cdot 3/m$. The second term in (1) is at most
$$
 \sqrt{k/K_3}\,(24/m)^{1/3} \le 24^{1/3}m^{-1/12},
$$
using $k^2\le mK_3$ and $K_3\ge1$. This avoids applying two different pinchings to the same signed trace.

Use the uniform law $I_3$ of name words $(a,b,c,d,e,f)$ closing in both directions, with the six physical pivot letters conditionally independent uniform in their fibres. Let $J$ mean that $a,b,c$ are distinct and $d,e,f$ are distinct. With $X=m^{-1}\sum_i R_i^+$, $Y=m^{-1}\sum_j R_j^-$ and $Z=m^{-2}\sum_{j\ne l}R_j^-R_l^-$ as in six blocks, where the $R$'s count physical returns at the indicated starting name, we have
$$
  \frac{\|B\|_F^2}{K} \ \le\ \mathbb E_{I_3} 1_J |X-1|Z .        \tag{2}
$$
Indeed the two expanded paths in the Frobenius square give exactly the filter $J$, since reversing the second path does not change distinctness. It is independent of every start. The root still contributes $m(X-1)$ by centring, and the two transposed auxiliary traces have distinct starts at every common slot. Bound their signed returns by their unweighted counts, using $m^3\Pr(I_3)=K$ for an unconditioned uniform name word. All bounds are independent of the actual choice of $W$. In particular the unweighted upper bound is simultaneous over the adaptive tests.

## 3. Generic words

When no cyclic neighbours agree, each closed six-step name walk is a simple six-cycle. The proof of [six blocks §3](six-blocks.md) goes through as follows. In every cell there is a randomized endpoint. At a fixed physical word a single-start return has bounded fourth moment by exposing one such permutation last in a cell visited once. This counts agreements with a bijection. The first four factorial moments are one when $h\ge4$. For any deterministic table the mean over the physical word at each legal start is one by the last-step rule.

For two starts in the same direction with disjoint cell lists, at slot $t$ write $M_t$ for the average of the tensor of their two matching matrices at a common uniform physical letter. It is bistochastic, kills both singly centred spaces, and let $Q_t$ denote its restriction to the doubly centred space. The expectation of $Q_tQ_t^{\mathsf T}$ and of $Q_t^{\mathsf T}Q_t$ is $I/(h-1)$ as in six blocks (2). In either tested direction, **in each block** at least one of the source and pivot is randomized. At two different letters, averaging a source conjugation gives the uniform off-diagonal transition. If using the pivot instead, the two old letters are uniform distinct. For each first old letter the second sends the given point to every other point once, by Latin uniqueness. The transition on centred vectors in each block is therefore $-I/(h-1)$, independently in the two blocks. Equality of letters costs $1/h$ and contributes the identity.

The expected squared Frobenius norm of $Q_1Q_2Q_3$ is at most $(h-1)^2/(h-1)^3$ by independence on the six cells. The other half has the same bound. Two Cauchy inequalities give
$$
 \mathbb E_T\left| \mathbb E_{w\mid\lambda}R_i^+(w)R_j^+(w)-1\right|
   =\mathbb E_T|\operatorname{tr}(Q_1\cdots Q_6)|\le 1/(h-1).
$$
At most $36/m$ of ordered start pairs meet in a cell and cost a bounded amount per pair by the second moments. Hence the mean square of $X-1$ is $O(1/h+1/m)$ conditional on any such name word, averaging over tables and physical letters. Cauchy with $Z\le Y^2$ and the fourth moment gives $o(1)$ in (2). No independence between the two halves has been used.

## 4. The only nonsimple paths left

The words with at least one adjacent equality have probability at most $6k/(mK_3)=o(1)$ as in six blocks. With $J$ the only possible equalities are at the joins $c=d$ and $f=a$. With just one equality every walk has a singleton cell. Indeed a walk with no singleton uses at most three edges and must use at least three by the distinct names on the first half. Its support is a tree, traversed in both directions. Each leaf gives an immediate reversal, requiring both joins. With a singleton, the fourth-moment bound of §3 already gives a bounded cost.

When both joins agree, cancellation gives $b=e$. Every walk is a simple three-edge path followed by its reverse. Write the names as
$$
                          (a,b,c,c,b,a).
$$
The three distinct edges form a path because the first three steps have no reversal and the graph is simple bipartite. This holds at every starting name and in either direction. For **two distinct starts in the same direction** the paths are cell-disjoint. Indeed a shared cell must bear the same name, so it occurs at a common slot of the forward halves. The walk to that slot is bijective on names. This is the reason for deleting $a=c$ as well as the immediate repetitions in §2.

Suppose first that the two physical $a$-letters differ and the two physical $c$-letters differ. The turns at the two ends of the path are then derangements of their respective neighbouring fibres. Use a randomized endpoint of the **middle cell**. Conditional on the other two cells and the other permutations of this cell, the return is the number of agreements of a uniformly conjugated derangement with a fixed bijection. In fact the two passages through the middle cell are in opposite directions, and its permutation on the chosen side and its inverse flank the turn at that side. The two middle letters need not agree. Cyclically start at that side to see the conjugation. This argument works even if neither leaf cell randomizes its neighbouring endpoint.

The second moment of this agreement count is bounded under four-point uniformity. For one or two distinct source points the specified nonloop edges of the fixed bijection form directed paths and cycles on $v\le4$ vertices with $q$ components. There are $O(h^q)$ placements and at most $h^q$ compatible images among $(h)_v$ injections by the conjugating permutation. Use $v\ge2q$. For $Z^2$ apply Jensen to the pairs of auxiliary starts with the missing diagonal filled by zero. The squared returns for the two different starts are independent at fixed physical letters by disjointness and six-wise independence. Thus $\mathbb E_T Z^2=O(1)$. Also $\mathbb E_T X^2=O(1)$, so Cauchy gives a bounded cost without conditioning the root on either auxiliary.

If exactly one outer physical pair agrees, cancel it. This event has probability at most $2/h$. There remain two turns in different cells with distinct names and at least one unequal pair of letters. If the other pair agrees there are no returns. Otherwise either turn has a uniform off-diagonal transition over the random table since at least its common endpoint or the pivot is randomized. Expose one turn and average the other to get mean at most $h/(h-1)$. The two auxiliary paths are still disjoint and independent at fixed letters, so $\mathbb E_T Z\le4$. Use $|X-1|\le h$ on this event. If both outer pairs agree then a return requires identical middle letters as well. This event has probability $h^{-3}$, which pays for the worst bound $h^3$. Thus the total cost conditional on the name word is bounded in all cases. This finishes (2).

## 5. Remaining transfers

The same estimates apply to the transpose with the other choice of root. They imply the two one-sided cut estimates by [split returns §2](split-returns.md), via the difference of the sparse and dense second moments. The absolute weighted vertex estimate follows from [lift profiles §§4,5,8](../lift-profiles.md) using only the two-coordinate part. Explicitly at distinct starting names mark one coordinate. Assign the joint move to the direction having its marked source or pivot randomized. Its expected input Gram on the doubly centred space is bounded by $(2/h)I$. For each direction and state the blocks for distinct pivot names are disjoint. With the full denominator $m$, the mean of the positive Gram contractions has expected cubed operator norm at most
$$
                 3/m+\sqrt{h^2(2/h)^3}.
$$
Indeed in its cube discard repeated indices by the operator bound one. For three distinct indices integrate the squared Hilbert–Schmidt norm of the product one matrix at a time using $G^2\preceq G$ and independence of the six cells. This gives the displayed estimate by Cauchy. The equal-start pairs cost $1/m$ separately. This proves the required discrepancy by the indicated two-coordinate test, also against arbitrary base-cell weights.

Markov and the finite union over orientations now give the deterministic inputs of pinned returns §3. Apply that argument from the crossed-slot estimates onward and §4 for the thresholds. No assertion about general BES or the strict half gap is used or follows. All local estimates hold as well if the joint law of the unlabelled fillings is arbitrary but the law on every set of at most six cells is invariant under separate relabellings on the chosen two axes per cell. As in six blocks §7 insert independent permutations on just the list used in each local estimate, and condition on the original list. This does not assert any resampling identity for a larger union of lists.

## 6. Only a fixed endpoint randomized

For any requested pivot suppose instead the only randomized axis is one common endpoint axis in every cell. Retain four-point uniformity and six-wise independence. We claim the same conclusion for all such pivots jointly, thus for **both other axes** when one axis is randomized throughout. This section does not claim the orientation in which the randomized axis itself is the pivot. See [overlapping moves](overlapping-moves.md) for a separate result including that orientation with higher internal uniformity.

### A paired overlap lemma

Let $M,N$ be two paired moves of §3 with arbitrary fixed Latin data, in the directions giving a common intermediate pair space. Write $\Pi$ for the averaging projection there and $U$ for the tensor of two independent four-point uniform permutations. Let $D$ be the restriction of $M U N$ to the doubly centred spaces, using ordinary matrix multiplication. We have
$$
     \mathbb E\|D\|_F^2=O(1),\qquad
     \mathbb E\|D\|_{S_4}^4=O(1/h),\qquad
     \mathbb E\|D\|_{S_3}^3=O(h^{-1/2}).                         \tag{3}
$$
In this notation put $P=M^{\mathsf T}M$, $R=NN^{\mathsf T}$. These are symmetric stochastic matrices on pairs, with $P-\Pi,R-\Pi$ supported on the doubly centred sector. Under the uniform stationary law the two ends of a $P$-edge have **any three of their four individual coordinates independent uniform**. Indeed each output coordinate is uniform for every input pair, and the same holds in reverse. This follows for each paired move from its common uniform Latin letter and passes to compositions. The assertion holds equally for $R$.

For the first bound of (3) the uncentred expression is $\operatorname{tr}(P U R U^{\mathsf T})$. Classify its two vertices by exact equality patterns on the two coordinates separately. Use the same argument below with one edge of each colour. For the second bound the uncentred expression is $\operatorname{tr}((P U R U^{\mathsf T})^2)$. Take vertices numbered $1,2,3,4$ in cyclic order. The $P$-edges are $12,34$ and the $R$-edges are $23,41$. In both expressions subtract one for the constant sector to recover the desired moment.

In detail let $v=2$ or $4$. For an equality pattern $T$ on each of the two axes let $r,s$ be the numbers of identifications, i.e. $v$ minus the numbers of distinct values. Write $p_P(T)$ for the probability of the pattern under $v/2$ independent stationary $P$-edges in their prescribed positions, and $p_R(T)$ similarly with the other pairing. The expected contribution to the uncentred trace is
$$
        \frac{h^{2v}p_P(T)p_R(T)}{(h)_{v-r}(h)_{v-s}}.           \tag{4}
$$
Indeed the permutations average the second list uniformly over all placements with the given patterns. Each stationary edge probability is its transition entry divided by $h^2$. Both probabilities are at most $h^{-\max(r,s)}$ by the separate iid marginals. Thus every term is bounded, proving the first assertion. For $v=4$ the all-distinct term is at most $1+O(1/h)$ and $r\ne s$ costs $O(1/h)$ per term. For $r=s>0$ choose two equal first coordinates. Their positions belong to **different** edges of at least one of the two pairings. In that pairing, even conditioning on all the second coordinates, these two first coordinates are independent uniform by the three-coordinate property and independence between edges. The corresponding probability is at most $h^{-s-1}$. This proves the second assertion by summing the bounded number of patterns and subtracting one. The last assertion follows by Cauchy first on the singular values and then over the permutations.

### Application

For disjoint starts on a regular six-cycle group the six paired moves into three consecutive pairs, rotating the trace so every internal join of a pair is on the randomized axis. Each pair uses four distinct cells. The two relative permutations at that join are independent with the stated uniformity by conditioning on the two permutations on one side of the join. The remaining factors are fixed. Hence (3) and Schatten Hölder with exponents $3,3,3$, followed by probabilistic Hölder, give
$$
             \mathbb E_T|\operatorname{tr}(Q_1\cdots Q_6)|
                          = O(h^{-1/2}).
$$
Independence among the three pairs is unnecessary. The single-start bounds of §3 and the middle-cell argument of §4 continue to hold unchanged.

After a single equal outer turn is cancelled in §4, the two edges remaining meet at opposite endpoint types in the root and auxiliary paths. If the common endpoint is randomized in the auxiliary paths, their product has bounded expectation as before. Otherwise both auxiliary returns are deterministic at the fixed letters since the randomizations at the leaves cancel. The root has bounded expectation at these letters by its randomized centre, with no conditioning on auxiliary permutations. Over the four remaining letters $\mathbb E Z\le \mathbb E Y^2\le h$ by the last-step rule. This uses all four letters freely for the upper bound after dropping the inequality on the surviving outer pair. The factor $1/h$ for the erased pair pays for this cost. The case of two simultaneous erasures is unchanged. The two-coordinate test in §5 already allows just one randomized axis. This proves the assertion.

## 7. Checks and limits

[Integer tests](check_pruned_returns.py) compare the filtered matrix path square with the signed word formula before taking absolute values. Seven tests with varying two-axis choices or a fixed single endpoint cover 74,628 physical words. The path classification in cyclic groups, $S_3$ and $D_8$ gives 91,932 walks without join equalities, 35,040 with one and 7,452 with two, checking cell disjointness in the last case. These check finite identities, not the general probability bounds. The choice of a common endpoint in §6 matters both in grouping the joins and when only one turn is erased. We have not deduced that version with arbitrary varying single axes.


[Paired checks](check_overlapping_moves.py) also compare (4) with direct averaging of the trace over all pairs of permutations. The numbers of positive patterns on the first pairing at orders $2,3,4$ are $16,40,71$, respectively. The centred fourth traces averaged over the two relabellings are $1,1,19/48$ in the examples. The estimates concern growing order.
