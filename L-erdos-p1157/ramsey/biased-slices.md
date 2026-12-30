# Random restrictions with a biased frozen letter

[PROOF, provisional hand proof] The following refinement of [box slices §3](box-slices.md) allows a different and very concentrated bias at each site. A second lemma handles shared words under the same change of law. No box inverse input in this note.

## 1. One or a bounded number of draws

Let $X=\prod X_i$ be a product of finite binary spaces. A draw samples a site $i$ with probability $p_i$, then a value $t$ there with a specified law. Write $w_i(t)$ for $p_i$ times the density of this law relative to the uniform letter on $X_i$. Assume
$$
          \sum_i p_i=1,\qquad 0\le w_i(t)\le\gamma=o(1).
$$
There is no bound on $\sum_i\|w_i\|_\infty$. The spaces $X_i$ may themselves be pairs of words on the site. In what follows the uniform product probability is used for all unqualified expectations. With $W(x)=\sum_i w_i(x_i)$ one has
$$
                  \mathbb E W=1,\qquad
                  \mathbb E(W-1)^2\le\gamma .
$$
Also $W\to1$ in every fixed finite $L^r$, since $\mathbb E e^W\le\exp(e-1)$ for $\gamma\le1$ by independence and the chord bound.

One may make a fixed number $k$ of independent such draws, even with separate arrays satisfying the bounds. Ignore coincidences of sites. The total joint density of the resulting word, with other coordinates uniform, is the sum over distinct ordered choices of the products of the $k$ weights at the word. It tends to one in every fixed $L^r$. Indeed the unrestricted product of $k$ sums does so by Hölder, and forcing an equality of two indices costs at most $\gamma$ times a product of $k-1$ sums pointwise, by dropping one weight. Excluding any further bounded set of indices costs the same per index. This holds uniformly even on the remaining space after arbitrary previous choices held fixed. One can normalize there, since each excluded $p_i\le\gamma$.

For any unit-bounded $f$ the conditional mean of $f$ given the frozen letters, averaged over this experiment, differs from $\mathbb E f$ by $o(1)$ **in mean absolute value**. For one draw, using the single-site conditional projections $P_i$ and constant projection $P$,
$$
 \sum_i\mathbb E w_i(x_i)|(P_i-P)f|^2
       \le\gamma\sum_i\|(P_i-P)f\|_2^2\le\gamma.
$$
Iterate on the complement of the previous choices for a fixed number of draws. This also covers a unit test fixed before the draws on an arbitrary subset of sites, with the specified excluded sites avoided.

## 2. A biased directional slice bound

Use $d\ge1$ independent translation increments from subgroups $H_j=\prod H_{j,i}$ of $X$. Write $Q(f)$ for the mean $d$-fold multiplicative difference, the $2^d$-th power of the corresponding box seminorm. For a draw as above write $f_{i,t}$ for the section on the complement, with the remaining translation subgroups. For $|f|\le1$,
$$
         \mathbb E_{\rm draw} Q(f_{i,t})\ \le\ Q(f)+o(1)          \tag{1}
$$
uniformly at fixed $d$. It follows by iteration for any fixed number of independent draws with distinct sites. In particular vanishing mean moment persists. For $d=1$ the proof below works with no preliminary directions.

Fix $0<c<1$ and choose a set $S$ of sites by independent inclusion with probability $c$. For the term at $i$, take $S$ conditional on $i\in S$. In that section further restrict the first $d-1$ increments to vanish on $S$. This increases their joint moment by the monotonicity in each direction in box slices §3. After inserting the weight $w_i(x_i)$ and summing, this gives the upper bound
$$
       c^{-1}\mathbb E_{S,\text{first increments}}
                 \sum_{i\in S}\mathbb E_x w_i(x_i)|P_{-i}G|^2,   \tag{2}
$$
where $G$ is the product of differences using those common first increments, $|G|\le1$. Here $P_{-i}$ averages the last direction off $i$, and $P$ below averages that direction on the full product. The weight is invariant under the last restricted increment, giving the square in (2). All terms in the sum now use **the same** $G$.

For fixed $S$ and those increments the ranges of $P_{-i}-P$ are pairwise orthogonal by the tensor decomposition into fixed and orthogonal parts under the last direction. Consequently
$$
     \sum_{i\in S}\mathbb E w_i|(P_{-i}-P)G|^2\le\gamma.
$$
Replacing $P_{-i}$ by $P$ in (2) costs at most $2\sqrt\gamma/c$ by Cauchy and $\sum p_i=1$. The sum of weights over $S$ differs from $c$ in joint $L^2(S,x)$ by at most $\sqrt{c\gamma}$, using independence of the site pairs. Therefore (2) is at most the ordinary moment restricted on $S$ in the first $d-1$ directions, averaged over $S$, plus $2\sqrt\gamma/c+\sqrt{\gamma/c}$. Restrict also the last direction on $S$, increasing the unweighted moment. By box slices (3) the result is bounded by
$$
                  Q(f)+d c^{1/d}+2\sqrt{\gamma}/c+\sqrt{\gamma/c}.
$$
Send $\gamma$ to zero and then $c$ to zero. This proves (1). The argument would fail if one inserted an unrestricted letter-dependent weight into the monotonicity step on a direction that could move that letter.

## 3. Shared-word estimate with biased masks

A private label $\alpha$ consists of $k$ ordered distinct drawn sites, letters at them as in §1, and arbitrary auxiliary data conditionally sampled given the sites and letters. The number $k$ is fixed. Normalize by the probability of distinct sites, which is $1-o(1)$. Write $J$ for its sites, $x\mid\alpha$ for the word equal to its letters there and independently uniform elsewhere. Take two independent labels $\alpha,\beta$ of this kind, possibly of different types. Suppose for private word functions bounded by one,
$$
      U(a)=\sup_{|A|\le1}\mathbb E_\alpha\max_\xi
                  |\mathbb E_{x\mid\alpha}a_\alpha(x)A(x)\chi_\xi(x)|
                    \to0.
$$
On disjoint masks $J,K$ use uniform completions of the two sets of prescribed letters on the same word. Then
$$
      \mathbb E_{\alpha,\beta}1_{J\cap K=\varnothing}\max_\xi
       |\mathbb E_{x\mid\alpha,\beta}a_\alpha(x)b_\beta(x)\chi_\xi(x)|
                   \to0                                          \tag{3}
$$
uniformly for unit-bounded $b$. The empty label is allowed. Further independent biased freezes on the remaining sites are permitted by §2 with $d=2$, using the $U^2$ fourth moment as in [shared unaries §5](shared-unaries.md).

Here are details on the change of law in the proof of [shared unaries §§2–4](shared-unaries.md). For uniform $x$ let $L_x(d\alpha)$ denote the **unnormalized** measure on private labels obtained by summing the products of the weights at $x$ over distinct sites, with letters read from $x$, conditional auxiliary data drawn by their kernels, and the same fixed distinctness normalization. Its total mass tends to one in every fixed $L^r$ by §1. It can therefore be replaced in any bounded integral with a fixed number of label draws by a probability measure, normalizing at each $x$ and filling empty cases arbitrarily. This costs $o(1)$ in the joint integral by Hölder. Restore the unnormalized measure after Cauchy. In these integrals the mass of mask intersections is $o(1)$ by the weight bound in §1, and on disjoint masks integrating $x$ gives exactly the independent private labels with uniform completion. This order of steps is essential for interpreting the cycle test.

First omit the characters and include an arbitrary unit-bounded scalar $d(\alpha,\beta)$. Use Cauchy in $x,\beta$ to drop $b_\beta$. After expansion and restoration of the measures as described above, the squared absolute integral is bounded up to $o(1)$ by
$$
 \mathbb E_{\alpha,\alpha',\beta}1_{\rm disjoint}
   d(\alpha,\beta)\overline{d(\alpha',\beta)}\,
   \mathbb E_{x\mid\alpha,\alpha',\beta}
                   a_\alpha(x)\overline{a_{\alpha'}(x)} .
$$
For each fixed disjoint $\alpha,\alpha'$ replace the inner conditional mean by that given just these two labels, in mean absolute error $o(1)$ over $\beta$ by §1. Indeed the product tested on the remaining space is independent of the last choice. Restore intersections with $\beta$ at their independent probability cost. Reversing the representation for the two remaining labels gives
$$
      \mathbb E_{\beta}\mathbb E_x
              \left|\int a_\alpha(x)d(\alpha,\beta)L_x(d\alpha)\right|^2
               +o(1).
$$
Replace the squared modulus by the modulus for an upper bound up to $o(1)$, since the total mass tends to one in $L^2$. Test the latter by a bounded function of $x$ for each fixed $\beta$, giving at most $U(a)$. Separate private character modulations preserve $U(a)$.

Now for a maximizing character table $\xi_{\alpha,\beta}$ and phases $d(\alpha,\beta)$ on a relation of disjoint labels, apply Cauchy twice at fixed $x$, with the normalized conditional label measures. This gives the four-cycle test of shared unaries §4 up to $o(1)$ on restoring the measures. On four disjoint masks the labels are independent and the remaining uniform letters force the four frequencies to sum to zero off the union. Hence a fixed correlation $\eta>0$ gives cycle agreement with probability at least $\eta^4/2$ for large sizes. Two independent auxiliary pairs with disjoint unions as in shared unaries §3 split the frequency into a sum of two private frequencies off $J\cup K$ on a subrelation of mass at least $\eta^8/8$. The discrepancy on $J\cup K$ is read from the labels. On this subrelation the preceding no-character bound applies after separate modulations. Iterate a bounded number of times at fixed $\eta$, then let $\eta$ decrease. This proves (3).
