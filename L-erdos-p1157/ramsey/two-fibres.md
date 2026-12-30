# Keeping the full triangle before averaging

[PROOF, provisional hand proof] Use [simultaneous weights §§1–3](simultaneous-weights.md) and its notation. There is a stronger necessary condition: the **same** bounded weights with per-triangle coverage have a decomposition on the unaveraged occurrences. It implies rank estimates for all bounded signed reweightings and all admissible relabellings simultaneously.

## 1. Statement

Let $\tau$ run over the family $\mathcal T$ of triangles with $m\le M_n=o(n)$, with outer vertices $a,b,c$. We use arrays $L(p,\tau)$ on full rows $p\in X$ and all these occurrences. Unused rows and columns are padded by zero when needed. Write $\Pi$ for the entry restriction to $p\in A_{b(\tau)}$, and
$$
     \langle L,J\rangle=n^{-4}\sum_{p,\tau}L(p,\tau)J(p,\tau),
                   \qquad \|L\|^2=\langle L,L\rangle .
$$
For each $a,b$ let $L^{ab}$ have rows $p$ and columns the occurrences at $a,b$, at most $n$. Let $L^c$ have rows $p$ and columns **all** occurrences at $c$, at most $n^2$, across all $b$. For $\nu$ either the operator norm or the nuclear norm (sum of singular values), define
$$
 \mathcal A_\nu(L)^2=n^{-2}\sum_{a,b}\|L^{ab}/n\|_\nu^2,\qquad
 \mathcal C_\nu(L)^2=n^{-1}\sum_c\|L^c/n^{3/2}\|_\nu^2.            \tag{1}
$$
With ordinary Frobenius norms in place of $\nu$, both expressions give $\|L\|^2$.

There exist $0\le h(p,\tau)\le1_{B_\tau}(p)$ satisfying the maximum deficit estimate [simultaneous weights (1)](simultaneous-weights.md) and real arrays $A,C$ such that
$$
             \|h-\Pi(A+C)\|=o(1),\qquad
            \mathcal A_*(A)+\mathcal C_*(C)\le n^{o(1)},          \tag{2}
$$
where $*$ denotes nuclear norm. In particular we may take every $A^{ab}$ and every $C^c$ to have rank at most $n^{o(1)}$. In the second term the ambient row directions at a given $c$ are common across all $b$, **before** the active-row restriction. The two summands may have signs and need not be separately bounded. We do not obtain a low rank for the whole matrix with all occurrences as columns.

## 2. Arbitrary occurrence tests and the two norm constraints

In the hinge estimate [simultaneous weights (3)](simultaneous-weights.md) take $L(p,\tau)$ instead of $L_b(p,s)$, with
$$
 L=\Pi L,\quad \|L\|\le1,\quad
          \mathcal A_{\rm op}(L),\mathcal C_{\rm op}(L)
                                                \le n^{-\alpha}   \tag{3}
$$
for any fixed $0<\alpha<1/2$. Only the following three estimates change.

* The column trimming still loses at most $n^3/(C')^2$ occurrences, by the bound on $\|L\|$.
* For every selected law of dense lists at dense roots, $\mathbb E_{a,b}\|\mathbb E_{\tau\mid a,b}L(\cdot,\tau)\|_2^2=O(1)\mathcal A_{\rm op}(L)^2$. Indeed the uniform list gives a coefficient vector of Euclidean norm $O(n^{-1/2})$ at the root and the output norm uses uniform rows. The root law has atoms $O(n^{-2})$. The same bound with a changed fixed constant applies on every fixed positive fraction of roots and sublists. This suffices for the centring term against $q$ by Cauchy–Schwarz.
* For orthogonal projections $B_c'$ of ranks at most $l$ depending only on the output symbol, the test vector $U_\tau=-g_c L(\cdot,\tau)/C'$ has
$$
   \mathbb E\|B_c' U_\tau\|_2^2
       \le O(1)n^{-4}\sum_c\|B_c'\operatorname{diag}(g_c)L^c\|_{\rm Frob}^2
       \le O(1)l\,\mathcal C_{\rm op}(L)^2 .                     \tag{4}
$$
Here the Frobenius norm is unnormalized. We used the occurrence atom bound $O(n^{-3})$ and orthogonality of sign multiplication. For $l=\lfloor n^\alpha\rfloor$ this tends to zero. No conditioning on $b$ is needed for this estimate.

Thus all other steps, including the fixed mesh for the level profiles, the lower tail of $q$, covariance selection and [tensor descent](../tensor-descent.md), apply as stated. In particular the averaged positive hinge deficit still tends to zero uniformly. Minimax as in [simultaneous weights §3](simultaneous-weights.md) now gives for each fixed $\alpha$ weights satisfying its (1) and
$$
                  \sup_{L\text{ satisfying }(3)}
                           \langle L,h\rangle\le\epsilon_n=o(1).  \tag{5}
$$
The value $\epsilon_n$ can be taken strictly positive.

## 3. Separating the two kinds of tests

For either partition of the occurrences, the dual of the norm in (1) with $\nu=\mathrm{op}$ is the corresponding nuclear norm expression with the same scaling, in the pairing of §1. Indeed apply ordinary singular-value duality in each block and Cauchy–Schwarz across blocks. Equality is attained by choosing a leading singular pair in each block for the norming nuclear test and scaling the block norms proportionally to the operator norms. The converse follows by transposing the duality or using partial isometries on the singular spaces. The normalizations agree since $n^{-2}n^{-2}=n^{-1}n^{-3}=n^{-4}$.

In the active subspace take the convex hull of these three compact sets:
$$
 \{\Pi J:\|J\|\le1\},\qquad
 \{\Pi J:\mathcal A_*(J)\le n^\alpha\},\qquad
 \{\Pi J:\mathcal C_*(J)\le n^\alpha\}.
$$
Its support function at active $L$ is the maximum of $\|L\|,n^\alpha\mathcal A_{\rm op}(L),n^\alpha\mathcal C_{\rm op}(L)$. By (5), $h$ belongs to $\epsilon_n$ times this hull. Otherwise a separating active $L$ scaled to support value one would contradict (5). Consequently $h=\Pi(J+A+C)$ with
$$
          \|J\|\le\epsilon_n,\qquad
  \mathcal A_*(A)+\mathcal C_*(C)\le \epsilon_n n^\alpha .
$$
Allow $\alpha$ to tend to zero sufficiently slowly to preserve both (5) and the maximum deficit estimate. To impose the rank bounds, truncate each block to $\lceil n^{2\alpha}\rceil$ directions. The sum of squared singular values beyond rank $k$ is at most the squared nuclear norm divided by $k$. Each truncation therefore costs at most $\epsilon_n$ in the global norm, even before $\Pi$. This proves (2) without requiring the two column partitions to commute.

## 4. One choice for all proper relabellings and signed weights

Choose a label $i(\tau)\in[n]$ in any way which is injective at each fixed $a,b$ and at each fixed $b,c$. Any of the three internal indices $s,r,t$ works by linearity. For **any** coefficients $|w_\tau|\le1$ define
$$
    W_b(p,i)=n^{-1}\sum_{\tau:\, b(\tau)=b,\ i(\tau)=i}
                                     w_\tau h(p,\tau).
$$
Then $|W_b|\le1$ and, with the **same** weights $h$ for all choices,
$$
               \frac1n\sum_b\sum_{j>k_n}
                          \sigma_j(W_b/n)^2=o(1),
                      \qquad k_n=n^{o(1)}.                       \tag{6}
$$
Both $k_n$ and the error bound are independent of $i,w$, which may be chosen after observing $h$. Indeed there are at most $n$ terms per $b,i$. By Cauchy–Schwarz the averaging operation is contractive from the norm of §1 to the normalized array norm on $b,p,i$.

To check the nuclear bounds, the image of $\Pi A$ at $b$ is the mean over $a$ of its blocks $A^{ab}$ with column permutations, padding, signed contractions, and active row restriction. The mean square over $b$ of the nuclear norm after division by $n$ is therefore at most $\mathcal A_*(A)^2$. For the other term split $C^c$ into blocks $C^{bc}$ by $b$. The elementary inequality
$$
           \sum_b\|C^{bc}\|_*^2\le\|C^c\|_*^2
$$
follows by writing a singular expansion $\sum_j \sigma_j u_j v_j^\top$ of $C^c$ and applying the triangle inequality in $\ell^2(b)$ to the block bounds $\sum_j\sigma_j\|(v_j)_b\|_2$. Now average over $c$ at $b$, using the second injectivity, and take mean square over $b$. The bound is $n^{-4}\sum_{b,c}\|C^{bc}\|_*^2\le\mathcal C_*(C)^2$. Thus the approximating images have root mean square normalized nuclear norm $n^{o(1)}$. Truncation at a sufficiently slowly growing subpolynomial rank gives (6) by the same tail estimate as in §3. This also allows reweighting by the indicator of an arbitrary subfamily without changing the original choice of $h$.

