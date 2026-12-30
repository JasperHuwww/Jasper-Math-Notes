# A common row test on two shadow matrices

[PROOF, working hand draft] Use the hypotheses of [product columns §3](product-columns.md). There is a spectral obstruction concerning the same rows in $f$ and $g$. Unlike a bound on either individual operator norm, it can also be tested after restricting to arbitrary subsets of these rows.

## 1. Statement

Use ordinary Euclidean matrix conventions throughout, and let
$$
     C_F=ff^\top/n,\qquad C_G=gg^\top/n,\qquad S=C_G^{1/2}.
$$
Thus the two $C$ matrices have diagonal one, and $P_{pq}=S_{pq}^2$ is a symmetric stochastic matrix. This square is entrywise.

If $K_5=o(1)$ in the half regime, then
$$
                   \liminf_n\ \frac1n\sum_{p,q}P_{pq} C_F(p,q)>0 .
                                                                  \tag{1}
$$
In fact let $f^{>L}$ be the part of $f$ on singular values **of $f/\sqrt n$** above a fixed $L$. In (1) one may replace $C_F$ by $C_F^{>L}=f^{>L}(f^{>L})^\top/n$, with a positive lower bound independent of the fixed $L$.

There is a second alternative. Use $S^{>L}$ with its eigenvalues at most $L$ set to zero. Either
$$
 \inf_{L\ge1}\liminf_n\frac1n
       \sum_{p,q} (S^{>L}_{pq})^2 C_F(p,q)>0,                     \tag{2}
$$
or on a subsequence a positive proportion of triangles have $m\ge\xi n$ for some fixed $\xi>0$. In the second case we will specify the first and second triangles more precisely. Do not truncate both matrices at once in this formulation.

## 2. Coupled triples of labels

Sample the uniform hole $a,b$ and independent $s,s'\in S_{ab}$ as in [product columns §3](product-columns.md). Ignore holes with fewer than $n/8$ choices. Write $c=c_s,c'=c_{s'}$. The compact form of (6) there is
$$
 \mathbb E \frac1n\sum_p f_s(p)g_c(p)g_{c'}(p)\ge \delta>0          \tag{3}
$$
eventually. Both $(s,c)$ and $(s,c')$ are diffuse with absolute atom bounds. The former follows from the actual first central edge having at most $n$ choices of moving letter. For the latter, $c'$ has a diffuse marginal by the second central edge, and the fresh $s$ costs $O(1/n)$ given the second triangle.

Let $B_s(c,c')=n^2\Pr(s,c,c')$ in this law, optionally restricted to any event without renormalization. All row and column sums of these nonnegative matrices are bounded by an absolute constant $C$, so $\|B_s\|_{\rm op}\le C$ by Cauchy–Schwarz. The weighted average in (3) on the restricted event is
$$
 \frac1n\sum_s\operatorname{tr}\big(B_s^\top G^\top D_s G\big),
 \qquad G=g/n,\quad D_s=\operatorname{diag}(f_s).                \tag{4}
$$
The formula is linear in the inserted row weights. For instance to test $p$ in a prescribed set $U$ insert $1_U$ in $D_s$.

## 3. Trace estimate and the first truncation

For any real diagonal $D$ we have
$$
 \|G^\top D G\|_*=\frac1n\|S D S\|_*
       \le \left(\frac1n\sum_{p,q}S_{pq}^2D_{pp}D_{qq}\right)^{1/2},
                                                                  \tag{5}
$$
where $*$ denotes the sum of singular values. Indeed use an orthogonal factor in the polar decomposition of $G$. Against any orthogonal matrix $U$, bound $\operatorname{tr}(USDS)$ by the product of the Frobenius norms of $S^{1/2} U S^{1/2}$ and $S^{1/2}D S^{1/2}$. The first squared norm is at most $\operatorname{tr}S^2=n$ by Cauchy–Schwarz. The second squared norm is the sum in (5) before division by $n$. Maximization over $U$ gives the bound by the singular value decomposition. This also proves the same inequality for $S^{>L}$, with the corresponding truncation of $G$.

Use (5) in (4) and Cauchy–Schwarz in $s$. The absolute value of (4) is at most $C$ times the square root of the expression in (1). This proves (1).

In the original unrestricted experiment, replacing $f_s$ by $f_s^{>L}$ costs $o(1)$ for fixed $L$. Condition on $a,b,c$ and on the second triangle. The first $s$ is uniform among its $m$ preimages. For $f^{\le L}=f-f^{>L}$ the squared normalized norm of the mean of these columns is at most $L^2/m$ by the singular value cutoff. By [triangle correlation (13)](triangle-correlation.md), $m\to\infty$ in probability. Thus the low part costs $o(1)$ by Cauchy–Schwarz against $g_cg_{c'}$. Apply (5) with the high part instead to prove the further claim of §1.

For the version restricted to rows, the unrestricted experiment gives
$$
 \left|\mathbb E_{a,b}\frac1n\sum_{p\in U} q(p)(1-q(p))\right|
 \le C\left(\frac1n\sum_{p,r\in U} P_{pr} C_F^{>L}(p,r)\right)^{1/2}
       +o(1) ,
$$
with $q$ from [product columns (5)](product-columns.md). The error bound is uniform over $U$ since both the $L^1$ error there and the truncation bound above permit this insertion.

## 4. Truncating the other matrix

Restrict the original experiment to $m(a,b,c')\le\eta n$. For given first triangle and any particular $c'$ the restricted probability of that $c'$ is at most $8\eta$. Hence each entry of the restricted $B_s$ is $O(\eta)$. Its squared Frobenius norm is $O(\eta n)$ by the row sums. Write $G=G_{\rm hi}+G_{\rm lo}$ at the cutoff $L/\sqrt n$ for $G$, so $G_{\rm hi}$ corresponds to $S^{>L}$.

In (4) on this event replace $G$ on both sides by $G_{\rm hi}$. Each of the two error terms inside the trace is bounded in absolute value by
$$
             \|B_s\|_{\rm Frob}\ \frac L{\sqrt n}\|D_s\|_{\rm op}
                  \|G\|_{\rm Frob}\ \ll L\sqrt\eta .
$$
Here we use the original signs in $D_s$, so its norm is one. On the high part use (5) as before. If (2) fails, choose a fixed $L$ with the liminf so small that the high-part bound is below $\delta/4$ on a subsequence. Then fix $\eta>0$ small enough to make the two errors together smaller than $\delta/4$. The remaining experiment with $m(a,b,c')>\eta n$ contributes at least $\delta/2$ to (3). Thus its probability is bounded below.

More precisely, as in the final estimates of [product columns §3](product-columns.md), we can retain $\Omega(n^4)$ records in this remaining experiment with $\langle f_s g_c,g_{c'}\rangle\gg1$ and both $d(g_c,w),d(g_c,g_{c'})\gg1$. Moreover $g_{c'}\simeq w$ there outside a negligible fraction. Indeed the average of $f_{s'}$ over the preimages of $c'$ has norm at most $\gamma_F/\sqrt\eta=o(1)$, and $w=g_{c'}$ on the positive entries of $F(\cdot,s')$ up to the usual averaged errors. At the first central edge this forces $V_\cdot(r,s)\simeq g_{c'}$ despite a positive distance to $g_c$.

Finally $(S^{>L}_{pq})^2\le L^{-2}$ because $S^{>L}$ is positive semidefinite and each diagonal entry is at most $(S^2)_{pp}/L=1/L$. Its squared row norms are at most one. Thus (2) needs positive correlations among many distinct rows of $f$ in the following sense. For some fixed $\tau>0$ and every fixed $M$, a positive proportion of rows, bounded below independently of $M$, have at least $M$ other rows with inner product at least $\tau$. Otherwise choose $L$ large compared with $\sqrt M$ and split the sum at $\tau$. This implication concerns (2) only. The large-multiplicity alternative remains possible.
