# Simultaneous matching signatures up to the square-root scale

[PROOF, provisional, priority independent review] We strengthen the uniform single-key tests of [page blocks §2](page-blocks.md) for a library sampled on the **same** part. The signatures use the two endpoint types of [letter entropy §1](../letter-entropy.md). We compare full joint laws by first symmetrizing inside Hamming slices and then counting their masses.

## 1. Statement

Take any partial Latin table $T$ of order $n$ and a probability law $p$ on $X$. Set $d_x=\deg_T(x)/n$, $d_p=\sum p_xd_x$, and
$$
 S(p)=\frac1n\sum_{(x,y,z)\in T,s}p_xp_sF(s,y)G(s,z),\qquad
 e=S(p)+(1/2-d_p)_+ .
$$
Here $F,G$ are the respective shadows on $XY,XZ$. Take $k$ iid letters $x_i$ from $p$ and keep the actual matchings. On the two parts take the empirical laws $\mu,\nu$ of the words
$$
       U(y)_i=F(x_i,y),\qquad V(z)_i=1-G(x_i,z).
$$
A used entry $(x_i,y,z)$ is good at $i$ if $U(y)-V(z)=e_i$ in ordinary integer coordinates, where $e_i$ denotes the coordinate unit vector. Let $b_i$ be the number of bad entries at index $i$ divided by $n$, $b=\sum b_i$. Write $\lambda$ for the uniform law on the whole binary $k$-cube. With total variation defined as half the unnormalized absolute sum,
$$
 \boxed{\quad \mathbb E b\le2k(k-1)e,\qquad
 \max_{\xi=\mu,\nu}\mathbb E\,{\rm TV}(\xi,\lambda)
                   \le 8k(k-1)e+40\sqrt{ke} .\quad}                \tag{1}
$$
In particular for $k^2 e=o(1)$ both empirical laws tend to uniform in total variation and only $o(n)$ actual entries in total violate the indicated changes, in probability. No bound on a pair-repetition parameter is needed here. Neither this limit nor the proof asserts equal physical letters at the ends of two different paths reading the same word.

## 2. Errors for one and two letters

Use $L$ for the two-component signed degree operator in [transported degree (2)](../transported-degree.md), with entries centered at $1/2$. For $\delta_x=d_x-1/2$ that identity gives
$$
 \|Lp\|^2\le e,\qquad
 \frac1n\sum_{(x,y,z)\in T,s}p_xp_s1_{\{F(s,y)=G(s,z)\}}
       = 2S(p)-\|Lp\|^2-\sum_x p_x\delta_x\le 2e .                 \tag{2}
$$
An actual $i$ entry always has $U_i=1,V_i=0$. Each other coordinate mismatch costs (2) in expectation. This proves the first bound of (1). Repetition of sampled letters is allowed in this argument.

For $\rho=p1_{\{\delta>0\}}$, the same signed identity gives $\|L\rho\|^2\le S(p)$, then
$$
        \sum_x p_x(\delta_x)_+
                     \le S(p)+\|Lp\|\|L\rho\|\le 2e .
$$
Hence $S(p)+\sum p_x(-\delta_x)_+\le3e$. For any signs $a_x$, split $p$ into $p_+,p_-$ according to their two values. Use the same inequality on both pieces and the nonnegativity of the success summands to get
$$
     \|L(ap)\|^2\le2\|Lp_+\|^2+2\|Lp_-\|^2
                      \le2\left(S(p)+\sum p_x(-\delta_x)_+\right)\le6e .
$$
Thus for either sign function $f(x,y)=2F(x,y)-1$ or $f(x,z)=1-2G(x,z)$, on its own input part,
$$
     |\mathbb E_y \mathbb E_p f|^2\le 4e,\qquad
     \mathbb E_{y,y'}(\mathbb E_p f(x,y)f(x,y'))^2\le24e .        \tag{3}
$$
For the second use $a_x=f(x,y')$ with $y'$ fixed and average. The diagonal $y=y'$ is included.

## 3. Within a slice

For the specific list of matchings, the submeasure of $\mu$ with bit $i$ equal to one, shifted down in coordinate $i$, and the submeasure of $\nu$ with that bit zero agree except for two remainders of mass $b_i$ each. The matched good entries give their common submeasure, and all required endpoints are used exactly once. In particular for $i\ne j$ compare the $\mu$ patterns $10$ and $01$ on $i,j$, keeping the other bits. Both compare to $00$ of $\nu$ through the respective edges. Their unhalved absolute difference on the other bits is at most $2b_i+2b_j$. This is precisely an upper bound on the total variation of $\mu$ from its image under the transposition $(i,j)$. Compare the same two $\nu$ patterns through $11$ of $\mu$ for the reverse bound.

Any permutation is a product of transpositions using each index at most twice, by using successive pairs along each disjoint cycle in the appropriate order. Telescope using invariance of total variation under permutations. Thus either law $\xi$ is within $4b$ of its average $\bar\xi$ under permutations. The average is uniform conditional on Hamming weight, with the original weight distribution. This costs a single sum of the actual matching errors for the entire law.
## 4. Between slices

We show that the empirical Hamming-weight law has expected total variation distance at most $40\sqrt{ke}$ from $\operatorname{Bin}(k,1/2)$. This equals the expected distance of $\bar\xi$ from $\lambda$. A direct expansion in unbiased characters has cross terms between unequal subsets, since the mean of a sign at a prescribed input can be nonzero. We use centered expansions for each separate input. Assume $k\ge1$ and $ke\le1/1600$, as otherwise the bound is immediate.

Write $m_y=\mathbb E_p f(x,y)$ for the chosen input part and $a_y=\sqrt{1-m_y^2}$. From $\|Lp\|^2\le e$ we have $\mathbb E_y m_y^2\le4e$. Retain the inputs $J$ with $|m_y|\le 1/(2\sqrt k)$, discarding probability at most $16ke$. For $y\in J$ put
$$
      Z_i(y)=(f(x_i,y)-m_y)/a_y,\qquad
      r(y,y')=\mathbb E Z_1(y)Z_1(y').
$$
The expectation is over the sampled letter. By (3) and $a_y^2\ge3/4$,
$$
  \mathbb E_{y,y'}1_J(y)1_J(y')r(y,y')^2
      \le (32/9)(24e+16e^2)\le100e.                             \tag{4}
$$
In this section $1_J$ is inserted on any expression defined only on $J$.

Let $\pi_m(t)$ be the binomial mass at weight $t$ with success probability $(1+m)/2$. For the product law with mean sign $m$ use the orthonormal basis of symmetric functions
$$
       \psi_h=\binom{k}{h}^{-1/2}\sum_{|I|=h}\prod_{i\in I}Z_i,
                   \qquad 0\le h\le k .
$$
Here $Z_i$ is centered and standardized with this $m$. Orthogonality follows by independence, and the dimension is $k+1$. On an input $y$ use $m=m_y$. Write $c_h(m,t)=\pi_m(t)\psi_h(t)$ for the expansion coefficient of the weight-$t$ indicator. Then
$$
 \sum_t c_h(m,t)^2/\pi_m(t)=1,\qquad
 \mathbb E\psi_h(y)\psi_l(y')=1_{\{h=l\}} r(y,y')^h .              \tag{5}
$$
Indeed any unmatched index in the two products has mean zero at its own input. No independence of responses at two different inputs is required.

For the constant terms the mean absolute-sum error to $\pi_0$ is at most $4\sqrt{ke}$ by $\sum_t|\partial_m\pi_m(t)|\le\sqrt{k/(1-m^2)}$ and $\mathbb E|m_y|\le2\sqrt e$. Compare the discarded part of the actual empirical law directly to the same mass of $\pi_0$, costing at most $32ke$ in absolute sum.

For $h\ge2$ let $W_t$ be the average over the retained inputs in the original denominator of the sum of these terms at $t$. Use $q_t=\max_{|m|\le1/(2\sqrt k)}\pi_m(t)$, so $\sum q_t\le 3$ by integrating the preceding derivative bound. By (5) and Cauchy in $t$, the absolute sum of the coefficient products divided by $q_t$ is at most one for each pair of input means at each $h$. Thus
$$
 \mathbb E\sum_t W_t^2/q_t\le k\mathbb E_{y,y'}1_J(y)1_J(y')r(y,y')^2
                       \le100ke .
$$
Consequently $\mathbb E\sum_t|W_t|\le18\sqrt{ke}$.

For $h=1$ the coefficient vector is
$$
         c_1(m,t)=\pi_m(t)(2t-k-km)/\sqrt{k(1-m^2)}.
$$
Its derivative has absolute sum at most $2\sqrt{k/(1-m^2)}+|m|/(1-m^2)\le4\sqrt k$ on the retained range. This follows by the product rule and the first two standardized binomial moments. Replace the coefficient vector by $c_1(0,\cdot)$ at expected absolute-sum cost at most $8\sqrt{ke}$ since $\mathbb E|\psi_1(y)|\le1$. Its new absolute sum is at most one. For each retained $y$, replacing $\psi_1(y)$ by $k^{-1/2}\sum_i f(x_i,y)$ costs at most $1-a_y+\sqrt k|m_y|$ in expected absolute value. Averaged, this is at most $4e+2\sqrt{ke}$. Extending this new sum to the discarded inputs costs at most $\mathbb E_y1_{J^c}(1+\sqrt k|m_y|)\le16ke+2\sqrt{ke}$. The expected absolute value after averaging on all inputs is at most
$$
      \sqrt k\,\mathbb E_p |2d_x-1|\le 10\sqrt k\,e
$$
by §2. This works also for the complemented $Z$ signs. Summing all absolute-sum costs and dividing by two proves the stated $40\sqrt{ke}$ estimate. Together with §3 it proves (1).

A shorter proof of convergence in the range $k^2e=o(1)$ is to randomize each input bit independently across samples to have mean exactly zero as a sign, changing it with probability $|m_y|/2$. This costs at most $k\sqrt e$ in expected total variation at the level of words. The mean square of the new two-input correlation is still $O(e)$ by (3), since the change is at most $|m_y|+|m_{y'}|$. Apply (5) at mean zero to the randomized bits. This gives expected chi-squared distance $O(ke)$ on weights and proves the limit, at the weaker rate for the original weight distribution.

## 5. Physical consequences

Along $k^2 e=o(1)$, with probability tending to one the letters are distinct. Indeed $S(p)\ge\sum p_x^2 d_x$, so $\sum p_x^2\le 2S(p)+2\sum p_x(-\delta_x)_+=O(e)$. With the same probability the following holds for the actual sampled subtable, after deleting $o(n)$ bad entries.

* On the fibres of the two signature maps, each label $i$ maps the $Y$ words $u$ with $u_i=1$ to the $Z$ words $u-e_i$. At most $o(n)$ entries in total are missing from the original matchings restricted to these transitions. The two sides have asymptotically uniform empirical laws in total variation, including when $k$ grows. For each label, all its good edges are partial bijections between the indicated physical fibres. No completion or equality of the sizes of individual fibres is assumed.
* Two distinct retained labels through a common $y$ have **both** reverse crosses absent even in the original table. Indeed the $Z$ word reached using $i$ still has bit $j$ equal to one, so that vertex has no incident edge with label $x_j$. Exchange the two labels or start at a common $z$ for the other assertions.
* Two entries of the same sampled label have neither cross owned by any of the sampled labels in the retained subtable. At either cross the bit in that label's coordinate must drop from one to zero, so a good edge would have to use that same label, contrary to Latin uniqueness. Outside labels are uncontrolled at these crosses.
* In particular the retained subtable has no four entries on at most seven physical vertices. In a tripartite linear system three entries at a common point already use seven vertices, and an additional entry inside them is impossible by linearity and the parts. Otherwise the intersection graph needs at least five edges, hence contains two triangles sharing an edge. In a proper three-colouring of these intersections by the parts, the two vertices of degree three correspond to matched entries and the other two to the occupied crosses. This contradicts the preceding properties.

For a quantitative use on lists from [page blocks §1](page-blocks.md), set $p=\lambda_D/b_D$ on keys with $b_D\ge c>0$. With the indicator of this restriction, $\mathbb E e\le c^{-2}S_0+c^{-1}w$. Thus (1) gives the conclusions for typical retained keys and sampled lists whenever $k^2(S_0+w)=o(1)$ and the retained keys have positive lower density. This applies also to the two-tip law of [prism pages §5](prism-pages.md) with its own $B_0$. An individual joint model of the signatures does not identify any actual endpoint from its signature. In particular these restrictions on the sampled subtable alone do not control the entire host.

## 6. Many actual lists on both sides simultaneously

Fix $k\ge2$ and let $\lambda_D$ be either raw page law in §5, now setting
$$
      A=n\mathbb E_D\lambda_D\lambda_D^\top,\qquad
      R=\operatorname{tr}A^2,\qquad D_*=\operatorname{tr}A.
$$
Assume the mean key mass is bounded below and the corresponding one-shift cost plus $w$ tends to zero. Then there are
$$
                \gg_k n^k/(R D_*^{\,k-2})                        \tag{6}
$$
different ordered lists of distinct letters, with positive physical realizations on a single key for each list, satisfying all the §5 conclusions. The constant may also depend on the mean mass lower bound. On **each** list and **both** input parts every one of the $2^k$ signatures occurs $(2^{-k}+o(1))n$ times. In particular there are that many common $Y$ inputs with all $k$ outgoing entries and all $k(k-1)$ off-diagonal crosses absent in the host, and likewise on the $Z$ side. The two sets of common inputs need not be connected by any matching.

Indeed restrict the keys to mass at least $c>0$ and $n\sum\lambda_D^2\le C D_*$ for fixed small $c$ and large $C$. A positive fraction of keys remain by Markov. The raw list law $W=\mathbb E_D 1_{\rm retained}\lambda_D^{\otimes k}$ has mass bounded below, and all but $o(1)$ of this mass has the conclusions, by (1) and §5. Its squared sum is at most
$$
      (C D_*/n)^{k-2}\mathbb E_{D,D'}\langle\lambda_D,\lambda_{D'}\rangle^2
             =(C D_*/n)^{k-2}R/n^2 .
$$
Here $D,D'$ are independent and the bound on each retained inner product is Cauchy. Another Cauchy proves (6). Discarding all inputs incident to any bad entry costs only $o(n)$ letters on each side.

For $k=2$ this gives $\gg n^3/R$ ordered double negatives on **each** pivot part through the same family of pairs. For example, on the ordinary split cube with $d\to1/2$, $w=o(1)$ and $K=o(n)$, if either pivot has $o(n^3/R)$ double negatives then the prescribed raw $S_0(X)$ has positive lower limit. Otherwise a vanishing subsequence gives the contradiction, since the mean key mass is bounded below by the shadow rectangle density. In that case there are $\gg n^3/R$ distinct three-owner targets with $\gg n^3$ ordered length-nine certificates each. Indeed the pair law is $A/n$ and the independent base step costs $1/n$, so target mass has squared sum at most $R/n^3$. Remove the equal endpoints of mass $K/n$, then discard low-supply targets and use Cauchy. Here a double negative means two different matching entries with both opposite crosses absent. This condition on their number is stronger than an $o(n^3)$ bound when $R$ grows.

## 7. Exact checks

[DATA] [Checker](check_signature_slices.py) tested 21,160 ordered lists with repetitions on 544 tables, 126,960 transposition inequalities and 1,680 four-sets surviving the joint good-edge rule. No surviving four-set used at most seven vertices. Exact rational arithmetic on four two-input laws through length seven verified 812 centered symmetric-product identities. Three laws have nonzero off-diagonal terms in the uncentered calculation at length two.
