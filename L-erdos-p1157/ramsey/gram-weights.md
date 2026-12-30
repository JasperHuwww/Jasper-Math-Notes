# Localizing unsigned reversals with positive semidefinite weights

[PROOF, provisional hand proof] The mathematical prompt came from a local handoff on [SynchronizedGramKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/4c1e37c0b52ba5cd1a400442cdf1dbf422c59417/lean/GoldbachCircleToolkit/SynchronizedGramKit.lean) and [CoherentAtomListKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/4c1e37c0b52ba5cd1a400442cdf1dbf422c59417/lean/GoldbachCircleToolkit/CoherentAtomListKit.lean). The source snapshot was inaccessible here. We check the supplied mathematical formulations directly, without relying on the code or assuming import eligibility.

Use the half regime with $N=O(n^2)$. Write $K=K_3$ for the unsigned probability in [pair centres §1](pair-centres.md), and $B,P$ for the occurrence Gram and its mean from [pair Gram §1](pair-gram.md). Averages use all ordered pairs, including the diagonal. All weight arrays are allowed to vary with the system.

## 1. The proposed estimate

For a fixed $m$ and any Gram matrices $G_l$ of real unit vectors on the label set put
$$
          W_{ij}=\prod_{l=1}^m (1+G_l(i,j))/2 .
$$
Then $0\le W\le 1$ entrywise, and
$$
    \mathbb E W\ge 2^{-m},\qquad
    \mathbb E KW\ge 2^{-37}\mathbb E BW-o(1)
                  \ge 2^{-37-m}P-o(1).                            \tag{1}
$$
In fact the expansion has a constant summand $2^{-m}$, with every other term a Gram of tensor products times the same coefficient. The entrywise product with $B$ has the same property. The mean of every Gram is a squared norm. The first lower estimate on $\mathbb E KW$ uses the mean positive-part error of pair Gram (1), hence is uniform in $W$. Vanishing along any subsequence would imply $P=o(1)$ there. By pair Gram (2) on all labels we then get $\mathbb E WK\ge 2^{-40}\mathbb E W-o(1)$, a contradiction. This proves positive lower limit even when the vectors and their dimensions vary. It does not give a single explicit lower constant by taking a minimum of the two bounds, since the second step requires a vanishing moment.

## 2. Arbitrary positive semidefinite weights

Let $0\le W\le1$ be any real symmetric positive semidefinite array. Write $\lambda=\|W/n\|_{\rm op}\ge\mathbb E W$. If $\liminf\lambda>0$, then $\liminf \mathbb E KW>0$. This already follows from pair Gram, without a triangle bound. Choose a nonnegative eigenvector $a$ for $\lambda$ normalized by $\mathbb E a^2=1$ (taking absolute values maximizes the Rayleigh quotient as well). Put $b=\sqrt\lambda a$. Then $W-bb^\top$ is positive semidefinite, so $0\le b_i\le1$. If $\mathbb E KW=o(1)$ then $\mathbb E B(i,j)b_i b_j=o(1)$ as in (1). Choose $S=\{i:b_i\ge c\}$ for a fixed sufficiently small $c>0$. This set has positive lower density since $\mathbb E b^2=\lambda$. By pair Gram (2), $K\ge 2^{-40}$ almost everywhere in $S^2$. The total $W$ mass there is at least $(\mathbb E 1_S b)^2$ by positivity, a contradiction.

There is also a quantitative statement about the **mass of pairs**. For any sequence $t_n\downarrow0$,
$$
      \mathbb E W_{ij}1_{\{K(i,j)>t_n\}}
            \ \ge\ \lambda^2/3-o(1).                              \tag{2}
$$
Use the triangle exclusion of [tensor packing §1](../tensor-packing.md) on $D=\{K\le t_n\}$. This is the only host input for (2). The weighted triangle average is $\operatorname{tr}((W/n)^3)\ge\lambda^3$. Its portion in $D$ on all three edges is $o(1)$. On a specified remaining edge the completion weight is
$$
             \mathbb E_k W_{ik}W_{jk}=(W^2/n)_{ij}\le\lambda.
$$
Indeed $0\preceq W^2/n\preceq\lambda W$ and $W_{ii}\le1$, so apply Cauchy to the two diagonal entries. The union bound proves (2) for $\lambda$ bounded below, and the conclusion is automatic on subsequences with $\lambda\to0$. No bound on a number of Gram factors is needed.

In particular, at $\lambda\ge\delta>0$ there is some **fixed** $t>0$ with asymptotic lower weight at least $\delta^2/4$ on $K>t$, by slow diagonal selection. We may also insist on $W\ge\delta^2/8$ at a cost of at most $\delta^2/8$. Thus there are linearly many choices per side in the sense of $\Omega(n^2)$ pairs, and $\Omega(n^4)$ actual labeled reversals from pair centres §1. With $i\ne j$ the only additional degeneracies to discard are $t'=P_i p$ or $P_j p$ for the two centre coordinates $(p,t')$, costing $O(n^3)$ in total. The sign of the centre is unrestricted. A rank-one mask $1_S1_S^\top$ can be included for any dense prescribed set $S$, or one can use the Gram of agreement on any fixed finite list of tests. Two unrelated sets on opposite sides have no such guarantee.

For comparison, triangle exclusion alone need not put half of the *weighted* mass on good pairs. On five equal parts take $D$ the cycle blow-up and $W=(1+G)/2$ for the five unit directions at the vertices of a regular pentagon. Then $\mathbb E W=1/2$ while $\mathbb E DW=(1+\cos(2\pi/5))/5>1/4$. This is a counterexample to that inference from triangle exclusion, with no claim of realizability by a Latin host.

## 3. Simultaneous tests at a common pivot

Write $u_{ik}(x)=f(x,k)h(k,P_i x)$ on $A_i$. Under the same hypotheses, for every fixed $b\ge1$ the following holds for independent uniform labels $i,k_1,\ldots,k_b$. On every nonempty subset of the $b$ slots **both** signs of the product on $A_i$ have frequency bounded away from zero in probability, using the iterated lower-tail convention of pair centres (1).

Indeed condition on the slots except one in the subset. The product of the other factors gives a prescribed centre at each $i$. Apply [transport obstruction (4)](transport-obstruction.md), which permits the best centre on each matching. The bound is uniform in all the fixed slots. A finite union bound suffices. One can include an arbitrary prescribed multiplier at each pivot on any one of these tests. The conclusion persists under any law of the whole tuple having density bounded by a fixed constant in the full denominator.

For a concrete consequence, encode the $b$ signs at a row as a point in $\mathbb F_2^b$. If each side of each nontrivial parity test has mass at least $\eta$ in units of $n$, the points of mass at least $\eta/2^{b+1}$ affinely span the cube. Otherwise a nonzero parity would be constant there. Fix an affine basis $p_0,\dots,p_b$ of such points. The sum of **exactly $b$ rows** can give each prescribed word in at least $(\eta n/2^{b+1})^b$ ways. Start with $b$ copies of $p_0$ and use a subset of the independent differences $p_j-p_0$ to obtain the desired word, substituting $p_j$ in slot $j$. Repeated rows cost $O_b(n^{b-1})$. This asserts no such statement for a single row.

In particular choose $a,d\ge1$ fixed and take $b=a+d$. In the graph where $K>t$ and $W\ge\delta^2/8$ from §2 there are $\Omega(n^b)$ ordered distinct copies of $K_{a,d}$ by two applications of Jensen to the common-neighbour count. Each of the $ad$ edges supports $\Omega(n^2)$ actual unsigned choices of centres independently. The matching test above is available at a common additional pivot for a positive fraction of the copies and pivots, by first fixing the density lower bound and then decreasing $\eta$. This realizes any prescribed product word together with the actual pair reversals. It does not synchronize their centre coordinates, or turn the product signs into individual Latin signs.

## 4. A common list of exceptional labels

If each label has a family of unit atoms, and the absolute inner products **between labels** are bounded by $\xi<r^2$, at most $(1-\xi)/(r^2-\xi)$ labels can have a response in absolute value at least $r$ against one common unit probe. Select one witnessing atom per label and flip its sign to make the response positive. For $l>0$ such atoms, $l^2r^2\le l+l(l-1)\xi$ by Cauchy. If the coherence assumption is only an upper bound without absolute values, apply this proof to positive responses without flipping. Vanishing mean absolute coherence permits $\lfloor\sqrt n\rfloor$ copies of a unit vector at different labels and orthogonal private vectors elsewhere, so does not imply a bounded list.

For the dictionaries of [transport obstruction §4](transport-obstruction.md), there is a direct substitute. If the frame bound is $L$, at most $L/r^2$ dictionary indices respond to a common unit probe at level $r$. For all prefix-projected words of length $a$ in tensor packing (4) the corresponding bound is $L^a/r^2$, even if the labels of interest are arbitrary disjoint groupings of these words. For a common rank-$h$ subspace in place of a probe the bound is $hL^a/r^2$ by trace, with response measured by the norm of the projection. All these estimates permit a union over a fixed list of tests. They do not bound how many host labels reuse the same dictionary index, nor handle probes chosen separately for every tested word.


[DATA] [Finite checks](check_transport_obstruction.py), seed 1157251, used integer numerators for 768 Gram product steps and 96 weighted triangle charges against greedy triangle-free graphs. All 60,384 affinely spanning supports in dimensions one through four passed the exact-length word test. These are checks on the finite ingredients only.

## 5. An explicit uniform bound from switching

[JOINT COROLLARY, provisional] The new [universal switching (9)–(11)](../universal-switching.md) of p1157 gives a stronger localization under the same half and $N=O(n^2)$ hypotheses as §§1–3. For **every** symmetric positive semidefinite $0\le W\le1$ entrywise, uniformly even when chosen after seeing all counts, and any $t_n\downarrow0$,
$$
 \mathbb E WK\ge 2^{-40}\mathbb E W-o(1),\qquad
 \mathbb E W1_{\{K>t_n\}}\ge \tfrac12\mathbb E W-o(1).             \tag{3}
$$
In fact every cut leaves uncut mass
$\tfrac12(\mathbb E W+n^{-2}\sigma^\top W\sigma)\ge\tfrac12\mathbb E W$.
Zeroing the diagonal afterwards costs $O(1/n)$. Apply (11) there with the off-diagonal weights for the first bound. For the second, the support $K\le t_n$ is contained in a cut up to $o(n^2)$ pairs by that same inequality applied to its indicator. Equivalently for a fixed $t>0$ the lower weight is at least $\tfrac12\mathbb E W-2^{39}t-o(1)$, with the same argument. These estimates improve (2) since $\lambda^2\le\mathbb E W^2\le\mathbb E W$ where the middle expression is the mean of the entrywise squares. In particular the synchronized weight of §1 has $\mathbb E WK\ge 2^{-40-m}-o(1)$ for fixed $m$. No uniform relative statement for vanishing mass is implied.

This application uses the host switching theorem and its discrepancy input at quadratic witness count. A Schur product argument alone does not imply (3). There is still no direct lower bound for a prescribed pair or a prescribed bipartite graph.
