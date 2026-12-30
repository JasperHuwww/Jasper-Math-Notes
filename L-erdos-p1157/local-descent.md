# Localizing the descent at quadratic configuration count

[PROOF, provisional hand proof for independent review] This strengthens [local centres §1](local-centres.md) and [fibre descent §5](fibre-descent.md). It uses the geometry of the nearly invariant relation only once. The exponent in the final rank cutoff must be chosen **before** the two metric balls are known.

## 1. Statement

Use the half setting, output $Y$ and the triangle notation of [local centres §§1–2](local-centres.md). In this note take $N=O(n^2)$. Suppose $K_{\min}\to0$. Then for some $v_n=n^{o(1)}$, for **every** fixed $\delta>0$,
$$
  \boxed{\quad \liminf_n
    \min_{\substack{R=I\times J\\ |I|,|J|\ge\delta n}}
      B_{1_Rg}(\max\{\lceil M\rceil,\lceil v_n\rceil\})>0 .\quad}     \tag{1}
$$
Here $M=n^{-3}\sum_\omega m(\omega)^2=o(n)$ by the [parallel octahedron estimate](ramsey/octahedron-diamonds.md). We use $B_A(k)=\sum_{j\le k}\sigma_j(A/n)^2$. The occupied case already uses $\lceil M\rceil$ alone at subcubic count. Only the missing sign needs the new proof.

Two consequences follow immediately.

* For **one** positive-area rectangle $R$ suppose $M D_4(R)=o(1)$ and $B_{1_Rg}(\lfloor n^\alpha\rfloor)=o(1)$ for some fixed $\alpha>0$, where $D_4(R)=\sum_j\sigma_j((1_Rg)/n)^4$. Then $\liminf K_{\min}>0$. Indeed the energy through $\lceil M\rceil$ is at most $\sqrt{\lceil M\rceil D_4(R)}=o(1)$ by $M\ge1/8+o(1)$. In particular the head condition follows from $D_4(R)=O(n^{-\gamma})$ at any fixed $\gamma>0$.
* If $M=n^{o(1)}$ and a sign vanishes, one common subpolynomial rank carries positive energy on **every** positive-area rectangle, with lower bound allowed to depend on its minimum side density. More generally, if $K_{\min}\to0$ and $D_4(R)=O(n^{-\gamma})$ on just one such rectangle, then $M=\Omega(n^\gamma)$, so there are $\Omega(n^{3+2\gamma})$ ordered Latin octahedra by [prism overlaps (2)](prism-overlap.md).

## 2. A local impossibility at fixed parameters

Fix $0<\epsilon<1$ and $\alpha>0$, and put $\eta=\epsilon^2/10^4$. Take any $l_n\to\infty$. The following data cannot exist on a subsequence.
1. Sets $C\subset X,D\subset Z$ and a family of at least $\epsilon n^3$ triangles with $m\ge l_n$ and $t\in D$.
2. At each $b$ a **common** $A\subseteq A_b\cap C$, allowed to depend on $b$. On this set put
$$
     Z_s(p)=\frac{f(p,s)+h(s,P_b p)}2,\qquad
     U_\tau(p)=-g(p,t)\frac{f(p,s)-h(s,P_b p)}2,
$$
extending both by zero. At each retained triangle require
$$
    \begin{split}
      |\{p\in A:Z_s(p)=1\}|&\ge\epsilon n,\\
      \#\{p\in A:W_\omega(p)\ne Z_s(p)+U_\tau(p)\}&\le \eta n,
            \qquad W_\omega(p)=g(p,c)g(a,P_b p).
    \end{split}                                                    \tag{2}
$$
3. Writing $G_0=1_Cg1_D$, require that the column $t$ of its first $\lceil n^\alpha\rceil$ singular terms has normalized norm $\le\eta$ at each retained occurrence.

No small global $Q_*$ hypothesis is present. We give details to ensure the positive error allowed in (2) is independent of the number of steps of the descent.

Fix a label $b$ supporting at least $\epsilon n^2$ occurrences. Keep roots at this $b$ retaining at least $\epsilon/2$ of their full multiplicity in this list. This leaves at least $\epsilon n^2/2$ entries since the full list at $b$ is parametrized by $s,t$. Weight the roots by retained counts, then draw uniformly within a root. As in [fibre descent §3](fibre-descent.md), we can restrict to any fixed positive probability of roots and keep any fixed positive proportion of entries per remaining root, leaving root probabilities proportional to their previous weights. The estimates
$$
   \Pr(s,t)=O(n^{-2}),\quad
   \Pr(s)=O(n^{-1}),\quad
   \Pr(s\mid\omega)=O(1/m)
                                                                  \tag{3}
$$
hold with constants allowed to depend on those proportions.

With a prime denoting an independent draw at the same root, put $D_s=\{Z_s\ne0\}$, $V_s=\{Z_s=1\}$. Here $D_s$ is a set of rows, distinct from the fixed input set $D$ of symbols. Define
$$
       d=|V_{s'}|/n,\quad
       v=\mathbb E_{s\mid\omega}|A_s\cap V_{s'}|/n,\quad
       L=\mathbb E |D_{s'}\setminus D_s|/n .
$$
Using (2), on $D_s\cap V_{s'}$ we have $f(p,s)=1$ except for at most $2\eta n$ positions. On $D_{s'}\setminus D_s$ we have $U_\tau=Z_{s'}$ with the same exception bound. Thus
$$
        \mathbb E(d-v)\le L+2\eta,\qquad
        \mathbb E\langle U_\tau,Z_{s'}\rangle\ge L-4\eta.          \tag{4}
$$
Also $\mathbb E v^2\le2\mathbb E(d-v)+o(1)$. To see this, at a uniform symbol draw two conditionally independent labels at the root and require both preimages to belong to $V_{s'}$. The joint probability is at least $\mathbb E v^2$ by Jensen. Equal labels cost $O(1/l_n)$. If both crosses are occupied there are at most $12N$ ordered label-label-symbol records, of individual mass $O(1/(n^2l_n))$ by (3). A missing cross costs at most $\mathbb E(d-v)$ in each direction by injectivity at the other label. This is the only use of the rate on $N$. The set $V_{s'}$ is fixed before sampling the two labels and the fresh symbol.

Since $d\ge\epsilon$, either $\mathbb E(d-v)\ge\epsilon/2$ or $\mathbb E v\ge\epsilon/2$. In either case $\mathbb E(d-v)\ge\epsilon^2/8-o(1)$. Replace $g(p,t)$ in $U_\tau$ by the residual column of $G_0$ after the indicated rank, calling the result $\widetilde U_\tau$. The column error on $A$ is at most $\eta$ since $t\in D$. Hence on every one of the allowed restrictions
$$
                \mathbb E\langle\widetilde U_\tau,Z_{s'}\rangle
                     \ge\epsilon^2/8-7\eta-o(1)
                     \ge\epsilon^2/10-o(1).                       \tag{5}
$$
All vectors have norm at most one, by projection for the residual.

## 3. Fixed-scale descent

Select inside each root as in [fibre descent §4](fibre-descent.md). For any fixed $\xi>0$, by an energy increment keep a fixed positive fraction of its list so both conditional covariance operators have arbitrarily small norm. Indeed if a centred projection has variance $\ge\zeta$, split by its sign. Each side has probability $\ge\zeta/8$ since the centred scalar is bounded by two. The expected increase of the sum of squared mean norms is at least $\zeta^2/4$, so retain a child achieving this increase and repeat at most $8/\zeta^2$ times. By (5) the conditional mixed mean is $\ge\epsilon^2/20$ except at roots of vanishing probability, since a fixed positive fraction of contrary roots could be selected. Conditional independence gives variance at most $2\zeta$. Thus, choosing $\zeta$ sufficiently small,
$$
     \Pr(\langle\widetilde U_\tau,Z_{s'}\rangle<\lambda)
                       \le\xi+o(1),\qquad \lambda=\epsilon^2/40.   \tag{6}
$$
The constants in (3) may now depend on $\xi$.

Choose $r_0$ with $3\Delta<\alpha$, $\Delta=1/r_0$. For any projections $B_s$ of ranks at most $\lceil n^{3\Delta}\rceil$,
$$
                  \mathbb E\|B_s\widetilde U_\tau\|^2
                         =O_\xi(n^{3\Delta-\alpha})=o(1).         \tag{7}
$$
Indeed at fixed $b,s$ the multiplier on the residual column is a fixed diagonal contraction. The covariance of a uniform residual column has operator norm $\le n^{-\alpha}$ because the original sign has normalized squared norm at most one. Sum over $s,t$ using (3). This uses no information on the rank of the unrestricted $g$.

Here is the remaining iteration at the single scale $n$. Write $\pi$ for the marginal law of $s$ and $P Y(\omega)=\mathbb E(Y_s\mid\omega)$ for any vector-valued feature of norm at most one. At level $\beta$ approximate this mean in root $L^2$ to error $e$ by $\sum_d\pi(d)L(\omega,d)Y_d$, requiring
$$
               \mathbb E_\omega\sum_d\pi(d)L(\omega,d)^2
                        \le n^{\beta+\Delta} \cdot 2.             \tag{8}
$$
At $\beta=1$ the error is zero since the conditional probability divided by $\pi$ costs at most $|\operatorname{supp}\pi|\le n$. For $\gamma=\beta-\Delta$ let $Q$ project off the first $\lceil n^\gamma\rceil$ covariance directions of $Y_s$ under $\pi$ (uncentred), using $Q=1$ at $\gamma=0$. Consider
$$
         I=\mathbb E\langle\widetilde U_\tau,Z_{s'}\rangle
                            \langle QY_s,Y_{s'}\rangle^2 .
$$
By (6) and Jensen this is at least $\lambda(\mathbb E\|Q P Y\|^2)^2-(1+\lambda)\xi-o(1)$. For the upper bound project $\widetilde U_\tau$ off the first $\lceil n^{3\Delta}\rceil$ directions of
$$
         W_s=\sum_d\pi(d)\langle QY_s,Y_d\rangle^4 Z_d\otimes Z_d .
$$
This costs $o(1)$ by (7). The trace is at most $n^{-\gamma}$, using boundedness at $\gamma=0$. Thus the remaining operator norm is at most $n^{-\beta-2\Delta}$. Use (8) on the feature $Z_d\otimes Y_d\otimes Y_d$ to replace its conditional mean at cost at most $e$. By Cauchy–Schwarz the resulting expression costs at most $(2n^{-\Delta})^{1/2}$. Consequently the error bound off the indicated directions at level $\gamma$ is
$$
                 \left(\frac{e+(1+\lambda)\xi}{\lambda}\right)^{1/4}
                       +o(1).
$$
For $\gamma>0$ the complementary projection of $P Y$ has coefficients satisfying (8) at $\gamma$. In each positive eigenvalue direction divide the conditional mean coordinate by its eigenvalue and multiply by the corresponding coordinate of $Y_d$, then add the terms. Orthogonality under $\pi$ and conditional Jensen give expected cost at most one per direction. At $\gamma=0$ the error bound applies to the whole conditional mean. Start at zero error, choosing $\xi$ small enough before the selection that the final bound is below $1/2$ after the fixed $r_0$ steps. The constant feature one contradicts it. This proves §2.

## 4. Choosing parameters before the rectangle

Consider $K_-\to0$. Choose $l_n$ as in [local centres §2 (3)](local-centres.md), uniformly over all positive-density $D_0\subset Z$ at each fixed minimum density. For each integer $j\ge2$ apply §2 above at $\alpha=1/j$ simultaneously for **all** $\epsilon=1/i$ with $2\le i\le j$. For each fixed $j$ this is a finite list. The impossibility holds eventually for the entire list, uniformly over sets, labels and families, since otherwise one could select a violating subsequence. Choose $j_n\to\infty$ so slowly that the impossibility at $j_n$ holds at order $n$. We can also impose $j_n\le\sqrt{\log n}$. Set $v_n=n^{1/j_n}$, $k=\max(\lceil M\rceil,\lceil v_n\rceil)$.

If (1) fails, pass to a subsequence with a fixed positive minimum side density and a rectangle with $B_{1_Rg}(k)=o(1)$. Apply [local centres §§2–6](local-centres.md) at this rank. Through (13) the only size requirement on the rank is $k\ge M$. We obtain fixed positive-density sets $C,D,C_0,D_0,D_1,S$ with the inclusions (11) there,
$$
          B_{1_C g1_D}(k)=o(1),
$$
and only $o(n^4)$ errors in the sign comparison (12) on $p\in C,\ c\in D$.

For $b,s\in S$ use the same kept pairs as in [local centres §8](local-centres.md). Their number is $\Omega(n^2)$ by skew with slack. At almost all these pairs there are $\ge |D_0|/10$ triangles with $t\in D_0$ by (17), and the number of $p$ in
$$
          A=A_b^{D_0}\cap C,\qquad F(p,s)=H(s,P_b p)=1
$$
is also at least $|D_0|/10$ by the identical central count and (11). The displayed $A$ is fixed for the whole column test at $b$. Discard the negligible mass with $m<l_n$ by (3) there. Also discard $a,r\notin C_0$ in either coordinate and $c\notin D_1$ at negligible cost by (11). On what remains (2) holds with any fixed sufficiently small $\epsilon>0$ and $\eta=\epsilon^2/10^4$ after deleting $o(n^3)$ more triangles. The leading column of $1_Cg1_D$ at rank $\lceil v_n\rceil$ has norm at most $\eta$ for all but $o(n)$ values of $t$ by the displayed energy bound, hence all but $o(n^3)$ occurrences.

There is a quantifier point here. The last two errors need not be smaller than $1/(10^4j_n^2)$. The simultaneous choice for $2\le i\le j_n$ keeps the error tolerance separate from the shrinking exponent. After seeing the limiting positive densities above, fix a single sufficiently large $i$ so the retained family has at least $n^3/i$ triangles and each indicated set has at least $n/i$ positions. The errors just established meet its fixed tolerance. This contradicts the uniform choice and proves (1).

In the occupied case use (19) and in fact (4) of local centres directly. For alternating signs make the diagonal choice along the missing-sign subsequence, taking any slowly growing subpolynomial sequence on the other one.

One can also replace $\lceil M\rceil$ in (1) by any ranks $k'_n$ with $m/k'_n$ tight under the triangle law, using [local centres §10](local-centres.md) for the restricted comparison (13). Only the upper tail is needed here, since (14)–(16) there are replaced by the descent.

The same argument at subcubic count works if, for the near-nonnegative orders in (3) of local centres on every fixed positive-density $D_0$, the mass with $m\le C'(1+N/n^2)$ tends uniformly to zero for every fixed $C'$. Choose $l_n/(1+N/n^2)\to\infty$ by this assumption. This escape is additional outside quadratic count. No conclusion about a strict half gap is drawn.


## 5. Checks

[DATA] [check_codex_local_descent.py](code/check_codex_local_descent.py) tested 90 systems with additional common row restrictions. It checked 1,648 mixed tests, 470 activation counts, 320 spectral comparison bounds and 4,740 masked projection bounds. The last two use a numerical symmetric eigensolver and tolerance $10^{-8}$. [check_codex_fibre.py](code/check_codex_fibre.py) retains its original results on 12,135 systems when the new optional restrictions are absent. The existing [tensor](code/check_codex_descent.py) and [ordered](code/check_codex_ordered.py) checks also passed on rerun. These verify finite calculations and do not test the asymptotic diagonal choices.
