# A reversal criterion from two graphs of exceptional pairs

[JOINT CONSEQUENCE, provisional hand proof] The argument combines the conditional sampling step in [sparse walks §4](sparse-walks.md) with p1157 [fresh flip §2](../fresh-flip.md) and [square synchronization §§2–5](../square-synchronization.md). The signed Gram graph is suggested by [strip cliques](../strip-cliques.md). We do not need an assumption on the adjacent spectral heads. The conclusion concerns **unsigned** reversals on a square of labels.

## 1. Statement

Use the half regime, $|E|=(1/2+o(1))n^2$, $N=o(n^3)$, and the notation of [pair centres §1](pair-centres.md). In particular $E$ is a partial Latin square. Write $M_u x=i$ at a real cell $(x,i,u)$ and $P_b p=z$ at $(p,b,z)$. Define
$$
 \begin{split}
 e(x,x')&=\sum_{u}F(x,M_u x')F(x',M_u x)\qquad(x\ne x'),\\
 J(c,c')&=\mathbb E_p g(p,c)g(p,c'),\qquad
 R=1+N/n^2,\qquad B_g(k)=\sum_{j\le\lceil k\rceil}\sigma_j(g/n)^2 .
 \end{split}
$$
In the first sum both maps must exist. In particular $\sum_{x\ne x'}e(x,x')\le12N$ by [fresh flip (3)](../fresh-flip.md). Use full denominators in all sublist counts.

Take any $1\le r=r_n\le n$. For every fixed $\eta>0$ assume both of the following bounds. One may discard $o(n)$ vertices on each side before counting, with the deleted sets allowed to depend on $\eta$.

* On $X$ there are $O_\eta(nr)$ ordered distinct pairs with $e(x,x')\ge\eta n$.
* On $Z$ there are $o(n^2/r)$ ordered pairs with $J(c,c')\ge\eta$, **including** the diagonal.

Then for every fixed $\rho_0>0$ and all $S\subset Y$ of density at least $\rho_0$,
$$
          \boxed{\quad\liminf_n\ \inf_S
                  K(S)>0,\qquad
          K(S)=\mathbb E_{b,s}1_S(b)1_S(s)K_3(b,s).\quad}         \tag{1}
$$
One may transpose $X,Z$ throughout. A simple sufficient condition is
$$
                        \boxed{\quad B_g(R)=o(1).\quad}            \tag{2}
$$
Indeed take $r=R$. The first bound follows by counting. To obtain the second choose $k/r\to\infty$ slowly with $B_g(k)=o(1)$ and write $g=D+U$ for the leading $k$ terms and the residual in entry scale. The columns of the two matrices lie in orthogonal subspaces. Outside $o(n)$ columns the norms of $D_c$ tend uniformly to zero in probability $L^2(X)$. The Gram matrix $U^\top U/n$ has normalized squared Frobenius norm
$$
                 \sum_{j>k}\sigma_j(g/n)^4\le 1/k=o(1/r).
$$
Markov proves the second bound. The proof gives the same conclusion with $B_g(r)=o(1)$ for any scale satisfying the first bound. In particular if every fixed positive level of $e/n$ has only $O_\eta(n)$ pairs after the allowed deletion, the cut of $g$ suffices at $r=1$, irrespective of the rate of $N=o(n^3)$. This includes $\max_{x\ne x'} e(x,x')=o(n)$.

In the contrary case $K(S)\to0$, not only must $B_g(R)$ have positive lower limit, but each of $B_{f1_S}(R)$ and $B_{h^\top1_S}(R)$ must also have positive lower limit by [square synchronization (1)](../square-synchronization.md). This follows by subsequences. No claim is made for an arbitrary bipartite graph of selected pairs.

## 2. A version of fresh flip with exceptional pairs

Under the first bound of §1, let a random parameter $\omega$ give a test set $U_\omega\subset X$ and a probability law $\pi_\omega$ on labels. Given $\omega$ draw $s$ from this law. Suppose the marginal masses of $s$ are $O(1/n)$ and the maximum conditional atom is $1/L$ or less with $L/r\to\infty$. Then
$$
   \mathbb E_{\omega,s}\Pr_{p\in X}\{p\in U_\omega,\ F(p,s)=1\}
        =o(1)\quad\Longrightarrow\quad
                    \mathbb E|U_\omega|/n=o(1).                  \tag{3}
$$
Here and below the test point is independently uniform on the full part. In [fresh flip (6)–(9)](../fresh-flip.md), the fresh symbol $v$ gives a subprobability $\lambda(x)$ by transferring $s$ through $M_v^{-1}$. Its total mass is at most one, $\mathbb E\lambda(x)\le 1/n$ and $\lambda(x)\le1/L$. The only use of $R/L\to0$ was to make
$$
                 \sum_{x\ne x'} (e(x,x')/n)
                               \mathbb E[\lambda(x)\lambda(x')]
$$
negligible. For fixed $\eta$ the discarded rows cost $o(1)$ by the single marginal in either order. The remaining large pairs cost $O_\eta(nr)/(nL)=o(1)$, and the rest cost at most $\eta$. Send $\eta$ down to zero. The diagonal costs at most $1/L$ in the separate repeated-row term. All previous angular errors still use the full subcubic hypothesis. This proves (3).

## 3. The lower scale at the tip

Assume to the contrary $K(S)\to0$. Use the triangles
$$
            (a,s,t),(i,b,t),(i,s,c),\qquad b,s\in S,\qquad
                       F(a,b)=G(a,c)=H(b,c)=0.                    \tag{4}
$$
Write $m$ for their own multiplicity at $(a,b,c)$. We first show $m/r\to\infty$ in occurrence measure. If not, on a positive sublist $m\le C r$ for fixed $C$. By [adaptive triangles (2),(4),§7](../adaptive-triangles.md) we may further retain positive mass with
$$
         2\mathbb E_p F(p,b)g(p,c)g(a,P_b p)\ge q>0              \tag{5}
$$
for a fixed $q$. This uses both active tests on $S^2$. No adjacent spectral hypothesis is needed. Retain only holes $a,b$ with at least $\delta n$ surviving occurrences for small fixed $\delta>0$. There are $\Omega(n^2)$ such holes, and the retained list still has positive mass.

Choose one such hole uniformly and resample two independent uniform occurrences there, with symbols $c,c'$. Given the hole, the mean column $\overline g$ pairs with the norm-at-most-one probe $F(\cdot,b)g(a,P_b\cdot)$ to at least $q/2$. Consequently
$$
              \mathbb E[J(c,c')\mid a,b]=\|\overline g\|_2^2
                          \ge q^2/4.
$$
The event $J\ge q^2/8$ has probability bounded below. However, the marginal mass of any $c$ is $O(1/n)$ since $b,s,c$ recover the triangle and each occurrence has mass $O(n^{-3})$. At any fixed hole the conditional atom of $c'$ is at most $Cr/(\delta n)$. The ordered pair atoms are thus $O(r/n^2)$ by conditional independence. The second graph bound in §1 makes the event negligible, even allowing the deleted vertices by the two individual marginals. This proves the claimed lower scale.

Now discard whole tips with $m<L$ for some $L/r\to\infty$ sufficiently slow, at negligible occurrence cost. At a retained tip draw $s$ uniformly from its $m$ representations, sampling the tip with weight proportional to $m$. The labels are distinct and each has overall marginal $O(1/n)$. Use (3) on
$$
                U_{abc}=\{p\in A_b:g(p,c)\ne g(a,P_b p)\}.
$$
The first active test of [reverse words (6)](../reverse-words.md) on (4) makes the hypothesis true. Hence the full active agreement holds in mean on (4), that is $\mathbb E|U_{abc}|/n=o(1)$ in the occurrence law.

## 4. A second use of the same scale

Now use the **original** list (4), not the sublist in the contradiction of §3. Choose a uniform eligible hole $a,b$ as in [square synchronization §4](../square-synchronization.md), meaning at least $(|S|/n)n/8$ representations. Choose two uniform independent occurrences there with outputs $c,c'$. Each $(b,c)$ and $(b,c')$ has atom $O(1/n^2)$, since $b,c$ leave at most $n$ choices of $s$ and hence of occurrences. In particular the triple $(b,c,c')$ has atoms $O(1/n^2)$, without any further independence. Set $V=\{p:g(p,c)\ne g(p,c')\}$. By §3 and the domination of each single draw by full triangle mass,
$$
                      \mathbb E |V\cap A_b|/n=o(1).               \tag{6}
$$

For fixed $\eta>0$, restrict to $J(c,c')\ge\eta$ outside the exceptional vertices of §1. There are $u=o(n^2/r)$ such pairs. We claim
$$
                  \mathbb E 1_{\{J\ge\eta\}} |V|/n=o(1).          \tag{7}
$$
Indeed the exceptional vertices cost $o(1)$. Choose $L/r\to\infty$ slowly enough that $Lu/n^2=o(1)$. Discard each pair of unconditional mass below $L/n^2$, losing $o(1)$. Given a remaining pair, the conditional mass at any $b$ is $O(1/L)$ by the triple bound. Should the remaining event have probability bounded below on a subsequence, its label marginal after normalization is still $O(1/n)$. Use (3) with parameter $(c,c')$, set $V$ and random label $b$, applying (6). This proves (7) by subsequences.

On $J<\eta$ the other alternative is forced. In exact Hamming units
$$
    \operatorname{dist}(g_c g_{c'},f_b)
       =\tfrac12 J(c,c')+\tfrac12-|A_b|/n+2|V\cap A_b|/n .
$$
The marginal on $b$ and its degree concentration control the middle difference. Combining with (6)–(7) and sending $\eta\downarrow0$ gives
$$
       \mathbb E\min\{\operatorname{dist}(g_c g_{c'},1),
                     \operatorname{dist}(g_c g_{c'},f_b)\}=o(1).
$$
This is exactly [square synchronization (7)](../square-synchronization.md), contradicted by §§4–5 there. This proves (1).

The small exceptional sets are used separately at fixed thresholds. No assertion about a uniform threshold for all positive-density selections is needed. In particular the proof does not give a new bound on the density of the partial Latin square itself.

