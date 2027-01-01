# Arbitrary aspect with six independent blocks and three relabelled axes

[Provisional local hand proof for independent audit.] This is a different tradeoff from [pinched six](pinched-six.md) and [eight blocks](eight-blocks.md). The number of independent blocks falls and all three axes are relabelled. The two main devices are the two halves of a common-word walk, and separation of the two auxiliary starting names before forming the trace. The proof uses the pinching estimate in pinched six, with its cubic inequality also checked in [Lean](PinchedSix.lean).

## 1. Statement

Let $G$ have order $m$. In each cell of its multiplication table prescribe **any** Latin square of order $h$ on the fibres of the corresponding vertices. Relabel its row, column and output lists by three independent uniform random permutations. The choices of triples of permutations are independent on any set of at most **six base cells**. No further independence is required. Uniformity of the images of every ordered list of up to six distinct points within each permutation also suffices.

As $m,h\to\infty$ at arbitrary relative rates, with probability tending to one the joint conclusion of [pinned returns §§3–4](pinned-returns.md) holds for all three orientations. Specifically, for any fixed palette, the vectors of all densities and all ordered four-colour pattern counts achievable after seeing the table are within $o(1)$ in both directions of the seven-tag experiment, with counts normalized by $(mh)^3$. Actual intercalate descriptions have negligible mass. At every fixed coverage, vanishing of the extremal summed monochromatic count is equivalent between the base and lift, including for any prescribed subset of the pivots. A positive base liminf suffices to obtain cubic counts of distinct four-sets on exactly seven physical vertices upstairs.

Only the joint comparison is proved here. The threshold and counting implications use the trimming and rounding of pinned returns. There is no assumption of a base density theorem in the comparison itself. This result is for full group bases. Compare [lift profiles §§4–8](../lift-profiles.md) for a one-axis theorem with twenty-wise independence and more general bases. We use its two-coordinate matching calculation below. We make no priority claim for the model or the independent sampling case.

## 2. Two separated auxiliary starts

Use the notation of [pinched six §§1–2](pinched-six.md), including the matching matrix $L_z$, baseline $C_{\bar z}$, two-way name words $I_3$, $K_3=\sum_\pi d_\pi^{-2}$, and the same comparison matrix $P$ for two opposite arms. In the sparse second-moment test, with $|W_z|\le L_z$, take
$$
     A=\mathbb E_z (L_z-C_{\bar z})\otimes W_z^{\mathsf T}\otimes W_z^{\mathsf T}
$$
and let $A'$ discard rows whose two auxiliary column names agree. The corresponding two auxiliary row names on the other side agree exactly then, by Latin uniqueness. The difference in the normalized bilinear test $n^{-3}u^{\mathsf T}Av$, $n=mh$, is at most $2/m$ because the absolute row sums are at most two and $u,v$ are unit-bounded. This operation is performed on the expanded second moment. We do not assume the truncated sum is a square.

The proof of pinched six (2) applies verbatim to $A'$ since the support and per-column mass upper bounds persist. Use the row exclusion $E_R$, that is, remove name words satisfying $\ell_1=\ell_2,\ell_3=\ell_4,\ell_5=\ell_6$. Write $R_i^+(w)$ and $R_j^-(w)$ for the unweighted counts of returns at a fixed starting name in the forward and backward directions. For a common physical word $w$, set
$$
  X=\frac1m\sum_i R_i^+,\qquad
  Y=\frac1m\sum_j R_j^-,\qquad
  Z=\frac1{m^2}\sum_{j\ne l}R_j^- R_l^- .
$$
The normalized residual trace for $A'$ has upper bound
$$
        \mathbb E_{I_3} 1_{E_R^c}|X-1|Z.                         \tag{1}
$$
Indeed at every step the current name is a bijection of the start, so the two auxiliary names remain unequal throughout precisely when their starts differ. The auxiliary trace sum thus runs over exactly the displayed pairs of starts, with each signed count bounded by its unweighted version. There is no restriction depending on the root start, so its trace is still $m(X-1)$. The exclusion depends only on the name word. We will prove that (1) tends to zero in expectation over the table. The trivial bound $Z\le Y^2$ suffices except in one repeated-block case.

## 3. Generic name words and a pair of three-step products

Call a cyclic word of six names regular if no cyclic neighbours agree. In either direction, at every start a regular legal word traces a simple six-cycle of base cells. Indeed an immediate reversal would require two adjacent equal labels. A repeated vertex on a closed bipartite walk of length six would give a two-step closed subwalk by taking the shorter cyclic segment. Thus the six cells are distinct. The exceptional fraction is at most $6k/(mK_3)=o(1)$ under $I_3$, where $k$ is the number of conjugacy classes. An adjacent equality leaves a free letter and a two-way legal four-letter word after cancelling that pair, for at most $m^3 k$ out of $m^4K_3$ possible name words per slot. Cyclic shifts interchange the two directions and preserve the law. Use $k^2\le mK_3$.

Fix a regular name word. At a single start and fixed physical word in the prescribed fibres, expose five blocks and all but one endpoint permutation in the sixth. The number of returns is the number of agreements of that permutation with a fixed bijection. The first four moments are bounded by absolute constants since the factorial moments of orders one through four equal one for $h\ge4$. In particular $\mathbb E Y^4=O(1)$ by Jensen. The first moment over physical words at each fixed start is **exactly one in every table**, by the last-step rule.

For two starts $i,j$ in the same direction put
$$
          S_{ij}=\mathbb E_{w\mid\lambda} R_i(w)R_j(w).
$$
At most $36/m$ of the pairs share a block, by fixing two slots and using the bijection on starting names. These pairs cost $O(1/m)$ in the expectation of the absolute covariance by the single-start second moments. For disjoint starts, form the six paired moves
$$
             M_t=\mathbb E_{z:\bar z=\ell_t} H_{t,z}\otimes H'_{t,z}.
$$
The $H$'s are the corresponding matching permutations in the two different blocks in the appropriate direction, with the same physical pivot value. Use matrix order along the walk. Thus $S_{ij}=\operatorname{tr} (M_1\cdots M_6)$. Each move preserves constants, kills either singly centred sector by the Latin property, and maps the doubly centred sector to itself. For the last restriction $Q_t$,
$$
            \mathbb E Q_tQ_t^{\mathsf T}\preceq
              (1/h+1/(h(h-1)))I = I/(h-1),                       \tag{2}
$$
and likewise in reverse. To see it, expand the product in two pivot values. Equality costs $1/h$. On a distinct pair, in either block the composition is a conjugate of a derangement by the randomized endpoint permutation, with mean $-I/(h-1)$ on centred vectors. Independence of these two blocks gives $I/(h-1)^2$ for the tensor. This is the two-coordinate calculation of [lift profiles §4](../lift-profiles.md).

Each half of three consecutive moves uses six distinct blocks. Integrating their product one factor at a time by (2) gives
$$
     \mathbb E\|Q_1Q_2Q_3\|_F^2\le (h-1)^2/(h-1)^3=1/(h-1),
$$
with the same inequality for the other half. No conditioning across the halves is permitted or needed. Frobenius Cauchy and then probabilistic Cauchy give
$$
         \mathbb E_T|S_{ij}-1|\le1/(h-1) .                       \tag{3}
$$
This avoids sampling twelve independent blocks. In particular at every regular word
$$
     \mathbb E_{T,w\mid\lambda}(X-1)^2
                  \le O(1/m+1/h)
$$
by expanding and using the exact first moment. Hence Cauchy with the fourth moment of $Y$ proves the desired estimate for (1) on the regular part.


## 4. Repeated blocks without an aspect restriction

We use two elementary facts.

**Derangement agreement.** Let $D$ be a fixed derangement and $\pi$ a random permutation with uniform images on lists of up to six points. The number of agreements of $\pi^{-1} D\pi$ with any fixed permutation $F$ has bounded third moment uniformly in $h,D,F$. For its factorial moments choose $r\le3$ distinct directed edges $x\mapsto F(x)$, omitting loops since they never agree. They form directed paths and cycles with $v\le6$ vertices and $c$ components, $v\ge2c$. For each of boundedly many ordered shapes there are at most $O(h^c)$ choices, by planting one vertex per component. At most $h^c$ of the $(h)_v$ injections by $\pi$ can preserve the edges into $D$, by the same propagation. Thus the contribution is $O(h^{2c-v})=O(1)$. Finitely many small orders can be absorbed in the constant. Inverse permutations have the same uniformity.

**Four steps in separate copies of one base label.** In two distinct independently relabelled blocks take four steps in each individual block with the same four uniform independent physical letters of the common pivot name. If the two return counts are $F_1,F_2$, then
$$
                         \mathbb E F_1 F_2=O(1).                 \tag{4}
$$
With a singleton physical letter, in each block expose the old pivot images of all the other letters. Varying the last free letter gives mean at most $h/(h-3)$ for $h>3$ since over the full pivot list exactly one label completes the path from each starting point. The two blocks are independent for fixed letters. Words without a singleton cost at most $(3/h^2)h^2$. The assertion permits inverse directions and cyclic reindexing.

We now fix a name word with at least one adjacent equality and surviving the row exclusion. It has at least two distinct letter names. For any one start, a cell used just once gives a bounded third moment for that return, by the same endpoint argument as in §3. Otherwise the base walk has at most three distinct edges and hence is on a tree. Every edge is used an even number of times.

If three edges are used twice each, choose a leaf. Its immediate turn with distinct physical letters acts by a conjugated derangement on the neighbour fibre. Conditional on the other blocks and the other two permutations in the leaf block, the permutation at the neighbour is still uniform on lists of up to six points. The remainder is a fixed bijection, so the derangement agreement estimate applies. If the two physical letters agree, erase that turn, retaining the trace by cyclicity and inverse cancellation. Repeating on the smaller tree gives the same estimate, unless all three pairs agree. That event has probability $h^{-3}$, which pays for the cube of the trivial bound $h$. The erasure choices depend only on the name walk and letter equalities. Thus the third moment integrated over the physical word and the table is bounded. If all starts in both directions are of the types treated so far, Jensen and Hölder give $O(1)$ for the conditional cost of (1). This suffices since the exceptional name words have vanishing proportion.

The only remaining possibility is a tree of **two** edges, one used four times and the other twice. In this case the two edges meet and have different names, and the walk consists of three out-and-back turns at their common vertex. Consequently, up to cyclic shift the name word is
$$
                           (b,b,a,a,a,a),\qquad a\ne b .
$$
Conversely in either direction at every start this word follows just these two blocks, since equal consecutive letters return to the same base vertex. Cyclically shifting to the displayed positions in all walks preserves their traces. It also preserves distinctness of two auxiliary starts because every prefix induces a bijection of name sets. If the physical $b$-letters differ, using this turn gives bounded third moment as before. If they agree, with probability $1/h$, erase that turn. The two auxiliary paths in every summand of $Z$ now run in **distinct** $a$-blocks. Their starting vertices at the common end are different, so Latin uniqueness forces the blocks to differ. Apply (4) to these two paths, integrating over the four remaining letters, which are still independent uniform. Pay the deterministic $|X-1|\le h$ without conditioning on any root permutations. The resulting cost is $O(1)$ since $(1/h)h=1$. This is where replacing $Z$ by $Y^2$ could lose an unbounded factor. The one-edge case was already excluded by $E_R$.

Together §§3–4 show that the expectation of (1) is $o(1)$, uniformly in the initial tables. The same proof after exchanging rows with columns, and for each choice of pivot, gives the two one-sided cut bounds required in pinned returns §3.

## 5. Arbitrary base-cell weights with six independent blocks

Here we give the weighted three-vertex discrepancy directly. An alternative is the two-coordinate part of [lift profiles §§4,5,8](../lift-profiles.md) with three instead of five factors.

Repeat [pinned returns §1](pinned-returns.md) with the forward-forward tensor $B=\mathbb E_z D_z\otimes D_z$, $D_z=\psi(\bar x,\bar y)(L_z-C_{\bar z})$ entrywise, for any base weight of magnitude at most one. Discard its rows with the two starting names equal to obtain $B'$. The squared discrepancy is at most
$$
        4/m+\left(\|B'\|_{S_6}^6/m\right)^{1/6}.
$$
Indeed the absolute row sums are at most four, and the comparison is still a union of $m$ complete averaging blocks with fifth power on the support equal to $m/n^2$. Pair by six-factor Schatten Hölder as in [six steps §1](six-arm-returns.md).

On the **one-way** legal name words of length six, each with independent uniform physical lifts, the calculation of [pinned returns (3)](pinned-returns.md) gives
$$
      \|B'\|_{S_6}^6/m
          \le \mathbb E_{\lambda,i,j}1_{i\ne j}|S_{ij}-1|.
$$
Each factor of the base weight is fixed along a name path, and the retained pairs of starts remain distinct at all steps. The closure probability is $1/m$. On regular words §3 applies verbatim. Under this one-way law there are $m^5$ legal words and at most $6m^4$ with an adjacent equality by cancelling one adjacent pair. On exceptional words with at least two different names, every individual return has bounded **second** moment after averaging letters and the table. The only case needing a check beyond §4 is the two-edge tree with equal physical $b$-letters. Its probability $1/h$ pays for the second moment at most $h$ on the four remaining steps, since the first moment over the four letters is one. Thus Cauchy bounds the expected $S_{ij}$ by a constant. For a single name, distinct starts mean distinct blocks on all six steps. Use the proof of (4) with six letters. On a singleton letter the mean in each block is at most $h/(h-5)$ for $h>5$, and with no singleton the word probability is $O(h^{-3})$, sufficient for the product bound $h^2$. This proves the required weighted discrepancy.

## 6. Conclusion and scope

Markov and a finite union bound give the deterministic inputs of [pinned returns §3](pinned-returns.md) with high probability. Its argument from the crossed-slot and weighted vertex estimates onward applies unchanged, including adaptive colourings, the convention of two fresh crossed tags, and the reverse direction. Thus the conclusion in §1 follows. For example, the result covers arbitrarily fast growing $h$ even when every prescribed block is the same group table and all base squares are intercalates. In that case the earlier four-step word moment cannot tend to zero when $h/k$ stays bounded below. This proof does not reduce the single-axis hypothesis of pinched six to six-wise independence or remove its size restriction.

## 7. A local symmetry corollary and checks

Suppose instead the law on every set of at most six blocks is invariant under **separate** arbitrary relabellings of all three parts of each of those blocks, with no restriction on dependence of the unlabelled fillings. This suffices for the theorem. Indeed in each estimate involving up to six specified blocks, independently relabel just that list before taking expectations, and condition on the original list. The local law is unchanged and the estimates are uniform over its realized fillings. For (3) do this separately to estimate the two expected squared norms, without modifying their joint law when using Cauchy. The same separation applies to the two factors in the moment estimates on exceptional words. We do not change the law of the whole table by a resampling assertion. In particular six-wise independent uniform Latin fillings satisfy this condition without any appeal to a small-pattern estimate for uniform Latin squares. A uniform random filling law in each block separately need not give the required local symmetries jointly.

[Exact checks](check_six_blocks.py) give six signed trace tests with separated starts, 125,688 regular walks in both directions, 9,000 two-block walks of type $4+2$, 3,176 derangement agreement moment checks through order six, and 353 paired-move entries. The checker also compares two independent pivot relabellings against sharing the very same block in (4). In the additive table of order 24 the means are $17147/5796$ and $24$, respectively. In general the latter mean is $h$, since the return is $h$ on a fraction $1/h$ of words and zero elsewhere. This explains why the exclusion before taking the sixth trace matters for arbitrary growth. These checks are finite and leave the general counting arguments for independent review.
