# Bounded interaction graphs on the fourth singleton letters

[PROOF, provisional hand proof for priority independent audit] Extend [singleton products §7](singleton-products.md). The block estimate here can also replace §§2–6 of that note for proving the qualitative conclusion. It uses a different conditioning to treat arbitrarily small nonzero discrepancies.

## 1. Statement

Use the usual hypotheses of arbitrary binary projective products of growing minimum order. For each mask $K$, let $\Phi_K$ be a sign on the letters $s_K$. Suppose there is a graph on $K$ of maximum degree at most $d$ such that at each site $i$ the ratio of the two signs upon changing that letter depends only on the two letters there and the letters at its neighbors. The graph and all functions can depend on $K$, and $d$ is fixed. Let $a$ be a bounded amplitude stable under ordinary letter noise as in singleton noise (1). Then
$$
        \tau(f)\to0\quad\Longrightarrow\quad
                    L_{a\Phi}(f,g,h)\to0 .                       \tag{1}
$$
This includes any product of bounded real factors on overlapping groups of letters if the graph joining pairs in the same factor has bounded maximum degree. Indeed at each mask independently round each value of each factor to a sign of that expectation and use multilinearity. A sequence of counterexamples would give sign counterexamples. A chain of arbitrary two-letter factors on successive observed letters, with the order chosen based on the mask, is an example. Since the single-character case is included, the unrestricted twist condition is necessary for vanishing on the entire class.

## 2. A fixed-size block

Work on a nonempty list $S$ of at most $d+1$ sites, each with a distinct triple pattern. Let $T$ be the product of the zero-flag operators, and $D^\psi$ the product of the second exceptional moves weighted by a sign $\psi$ of their distinguished letters. Let $p$ be the least disagreement probability between $\psi$ and a signed product character under the independent nonzero letter law. For sufficiently large minimum order depending only on $d$,
$$
                          \|T D^\psi T\|\le1-p/256.               \tag{2}
$$

Write $P$ for projection onto the differences $(r_i,t_i)$ of the triples $(w_i,w_i+r_i,w_i+t_i)$. First we prove
$$
                        \|P D^\psi P\|\le1-p/2.                  \tag{3}
$$
By [bounded overlaps (8)](bounded-overlaps.md), for fixed $t$ this is a symmetric matrix on $r\in\prod_i(V_i\setminus\{0,t_i\})$. From $r$ sample $w$ uniformly and independently from these same alphabets excluding $w_i=r_i$, and weight by $\psi(r+w)$. For $p\ge1/100$ use full convolution with zero extension as in bounded overlaps §4. The norm is at most
$$
                  (1-2p)\prod_{i\in S} b_i/(b_i-2)\le1-p/2
$$
at fixed $d$ when the product is at most $1.005$.

For $p\le1/100$ multiply by a global sign and conjugate by the minimizing character. The matrix is $Q-2E$, where $Q$ is the product of uniform off-diagonal transitions and $E$ keeps the transitions with an erroneous increment, putting zero elsewhere. The norm of $Q$ off constants is at most $1/(b_*-2)$ by tensoring. Each row sum of $E$ is at most $p\prod_i b_i/(b_i-2)\le2p$, so $\|E\|\le2p$ by symmetry. Its mean row sum is at least $p/2$: for any nonzero increment $s_i$, at least $b_i-3$ of the $b_i-1$ starting letters $r_i$ also have $r_i+s_i$ allowed. The probability of that increment relative to the ordinary nonzero law is therefore at least
$$
                  b_i(b_i-3)/((b_i-1)(b_i-2)).
$$
The product of these lower bounds is at least $1/2$ for large minimum order.

For a real unit vector $\beta e+z$ with $e$ the unit constant, $z\perp e$, $s=\|z\|$, the upper quadratic form is at most
$$
  1-(1-1/(b_*-2))s^2-p(1-s^2)+8ps+4ps^2
             \le 1-p-.8s^2+8ps\le1-p+20p^2\le1-p/2 .
$$
The lower bound $-1/(b_*-2)-4p$ suffices for the bottom eigenvalue. This proves (3), including when a single tuple is the only discrepancy.

For the outside operators in (2), condition **both** moves at every site also to avoid the first letter. The weight of this choice in their convex expansion is $\prod_i(1-1/(b_i-2))^2\ge1/2$. Every other term is a contraction. On this branch the operator at either end is $X$, the product of the uniform off-diagonal moves on the basepoints with the differences held fixed. Thus $X P=P X=P$ and $\|X(1-P)\|\le1/(b_*-3)\le1/10$.

For a unit vector $v$ put $z=Xv$. Unless $\|z\|\le1-p/128$ we have $\|(1-P)v\|^2\le p/32$ by squared loss. Thus $\|Pz\|\ge .9$ and $\|(1-P)z\|\le\sqrt p/40$. By (3) and isometry of $D^\psi$,
$$
      \|(1-P)D^\psi z\|\ge .9\sqrt{1-(1-p/2)^2}-\sqrt p/40
                                             \ge\sqrt p/2.
$$
The final $X$ loses at least $.99p/4$ in squared norm. Hence $\|X D^\psi X\|\le1-p/128$ in both cases. Averaging proves (2). Merely paying $O(1/b_*)$ for either outside replacement could overwhelm the discrepancy of a rare tuple.

## 3. Local variation and separated neighborhoods

At each fixed mask define
$$
 d_i(K)=\min_{\eta_i}
         \mathbb E_{s_{K\setminus i}}\operatorname{Var}_{s_i}
                       \big(\Phi_K(s_K)\chi_{\eta_i}(s_i)\big),
 \qquad D(K)=\sum_{i\in K}d_i(K).
$$
For each choice of frequency the inner variance depends only on the neighboring letters. Indeed the table of values in the $i$th variable is determined up to a common sign by the ratios. If a block contains the closed neighborhood of $i$, freezing the letters outside it leaves this averaged variance unchanged for each frequency. For a block sign with discrepancy $p$ from a signed character we have $d_i(K)\le4p$ since the mean squared error to that character bounds the conditional variance after demodulation.

Select centers at graph distance at least four with total $d_i(K)$ at least $D(K)/(d+1)^3$. A greedy coloring joining sites of distance at most three uses at most $1+d+d^2+d^3\le(d+1)^3$ colors. Use a heaviest class. Their closed neighborhoods are disjoint and have no edges between them. On the union of any subfamily, after fixing the exterior variables, the sign factors as a constant times one sign per neighborhood. To see this start at a reference tuple and change one site at a time in each successive neighborhood. The ratios for that neighborhood do not depend on the states of the other chosen neighborhoods. The discrepancy for each resulting sign is at least one quarter of its center's $d_i(K)$ by the preceding paragraph, uniformly in the exterior.

## 4. Masks with large total variation

Initially take the amplitude to depend only on $K$. Restrict to masks with $D(K)>R$. Condition the cubed walk of bounded overlaps (5) on the patterns and all three flag words. In the first mask $K$ of the middle step use the neighborhoods of §3. Keep only neighborhoods all of whose sites are clean, meaning distinct triples and zero outside flags as in bounded overlaps §3. Given $K$, each neighborhood fails this condition with probability at most $7(d+1)/b_*$. With probability at least $1-14(d+1)/b_*$ the clean centers retain at least half the selected variation, by Markov. This estimate uses the original pattern distribution, hence the bounded endpoint fields in (5).

Freeze the path outside the clean neighborhoods. The other five weights depend only on that exterior. The middle first weight factors over the clean neighborhoods, so the remaining operator is a tensor of the sandwiches (2). Its norm is at most
$$
              \exp\left(-\sum_{i\ {\rm clean\ center}}d_i(K)/1024\right).
$$
As in bounded overlaps §3, Jensen on the frozen outside path and the pointwise bound on the terminal field justify the estimate in squared norm. This tends to zero as $R$ grows and then the minimum order is sufficiently large, without using any twist hypothesis.

For a stable amplitude, erase blue letters from the amplitude alone, with blue probability $q>0$ independently. As in singleton products §5 the resulting mean pairing error is arbitrarily small for fixed small $q$. In the preceding proof require all sites of a retained neighborhood to be blue as well as clean. Given $K$, first consider blue eligibility alone. The weighted sum of eligible centers has mean at least $q^{d+1}S$ with $S$ the selected variation, and variance at most $S$ by independence on disjoint neighborhoods and $d_i\le1$. Except with probability at most $4/(q^{2(d+1)}S)$ it is at least $q^{d+1}S/2$. The loss to unclean neighborhoods is still at most half the eligible sum except with probability $14(d+1)/b_*$. The frozen amplitude reads no retained letters. Jensen's inequality for the color average or the twelfth-power bound at each coloring now gives the same vanishing tail conclusion, taking $R$ sufficiently large at fixed $q$.

## 5. Remaining masks

On $D(K)\le R$, choose the minimizing frequencies independently at all positions, as functions of $K$. After multiplying by the resulting character the sum of letter variances is at most $R$ on every such mask. Refreshing independently at probability $q$ changes the residual sign in mean square by at most $2qR$ by the orthogonal decomposition over letter supports. The residual sign times the original amplitude times this mask cutoff is therefore stable at fixed $R$. Apply singleton products §7 for mask-dependent characters with a stable amplitude. This proves (1).

This argument controls interaction degree conditional on the mask. It permits unbounded connected components, overlap of the factors and arbitrary dependence of the graph on the mask. It does not supply a bound for unrestricted joint functions of all singleton letters.

