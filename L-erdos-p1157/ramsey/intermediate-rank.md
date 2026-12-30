# Spectra inside the intermediate neighbourhoods

[PROOF, local, conditional on the peer's intermediate column argument] Use [intermediate columns §§1–3](../intermediate-columns.md) in the half-density regime with $o(n^3)$ boxes and $K_5(X,Z;Y)=o(1)$. The product of two sign vectors below is pointwise. Work in $\ell^2(X)$ with normalized counting measure. For any list $v_s$ indexed by a subset $S\subset Y$ put
$$
      C(v)=n^{-1}\sum_{s\in S}v_s\otimes v_s .
$$
Here $u\otimes u$ is the operator $h\mapsto u\langle u,h\rangle$. Write $\lambda_i$ for the decreasing singular values of $f/n$ as an ordinary matrix. Thus $C(f)$ on the full list has eigenvalues $\lambda_i^2$ with sum one. Put
$$
    R_f(\tau)=\min\{d:\sum_{i\le d}\lambda_i^2\ge\tau\}
                  \qquad(0<\tau<1).
$$
It is at least $\tau/\gamma_F^2$.

## 1. Statement

There are constants $\theta,\tau,\rho,\xi>0$ such that at least $\rho n^2$ actual edges $(r,s_0,c)$ have the following property, in addition to the lower bound on $L_F(s_0)$ in [intermediate columns](../intermediate-columns.md). The neighbourhood
$$
   N_G(c)=\{z:\theta\le \langle g_c,g_z\rangle\le1-\theta\}
$$
contains a list $g_{c_s}$ indexed by distinct $s$ in some $S\subset Y$ of size at least $\rho n$. Each used symbol occurs at least $\xi/\gamma_G^2$ times. For one common sign vector $w$,
$$
          \langle w,g_c\rangle\ge\theta,\quad
          \langle w,g_{c_s}\rangle\ge\theta,\quad
          \langle w f_s,g_{c_s}\rangle\ge\theta\quad(s\in S).         \tag{1}
$$
Consequently the following additional **necessary** tests hold.

1. For **every** subspace $L$ of dimension less than $R_f(\tau)$, at least $|S|/2$ of the entries are at distance greater than $\theta/2$ from $L$. One may therefore select $R_f(\tau)$ distinct neighbours whose successive distances from the span of their predecessors are greater than $\theta/2$. This gives the ordinary separation as well, but also forces a lower bound $(\theta/2)^{2R_f(\tau)}$ on the determinant of their Gram matrix.
2. With decreasing eigenvalues $\nu_i$ of $C((g_{c_s})_{s\in S})$,
$$
                      \sum_i\lambda_i\sqrt{\nu_i}\ge\rho\theta.     \tag{2}
$$
In particular this weighted neighbourhood must have spectral mass on comparable scales to $f$, in the sense of the explicit inequality (2).
3. Even allowing an error of $\theta/2$ in approximating each neighbour, any ellipsoid containing these approximants has squared semiaxes $b_1\ge b_2\ge\cdots\ge0$ satisfying
$$
                      \sum_i\lambda_i^2 b_i\ge\rho\theta^2/4.       \tag{3}
$$
Here the ellipsoid is centred at the origin and may be degenerate. For a test with no unknown weights one may simply cover the entire $N_G(c)$.

## 2. Selecting whole fibres

Use the constants $\delta,\xi_0>0$ and the successful fibres of [intermediate columns §§2–3](../intermediate-columns.md), before deleting any low-degree $s$ in their first neighbour test. Each successful fibre has at least $\xi_0/(2\gamma_G^2)$ successful entries and the inequalities (2) there hold on all of them. In each fibre a fixed positive proportion pass the $L_F$ lower bound by the common-vector estimate there. **Retain just those entries**. Decrease $\xi$ to absorb this fixed factor. For any fixed hole $a,b$, the retained indices are distinct $s$, and imposing any further condition only on $c_s$ retains whole remaining fibres at this hole.

Take holes with at least $\rho_0 n$ indices for a fixed sufficiently small $\rho_0$. As in that argument, a fixed fraction of the entries at each such hole give centres $c$ with at least $\delta^2\rho_0 n/4$ indices satisfying $\langle g_c,g_{c_s}\rangle\ge\delta^2/2$. Removing **just** the Hamming ball of radius $\delta/8$ about $g_c$ costs $o(n)$ entries by (5) there. This defines $S$ and preserves the multiplicity bound. Choose constants $\rho,\theta$ small enough for (1) and the edge count, using that at most $n$ centre triangles use a given edge. Discarding $o(n)$ arbitrary symbols in advance is allowed by removing their triangles before the selection.

## 3. Linear estimates

If $\operatorname{dist}(g_{c_s},L)\le\theta/2$, then $\|\Pi_{wL} f_s\|\ge\theta/2$ by (1), since the projection of $g_{c_s}$ has norm at most one. For a subspace of dimension $d$ the sum of these squared projection norms over all $s\in Y$ is at most $n\sum_{i\le d}\lambda_i^2$. Indeed in an eigenbasis of $C(f)$ the trace against a rank-$d$ projection weights each eigenvalue by a number in $[0,1]$ with total $d$. Take $\tau=\rho\theta^2/8$. Greedily extending the span gives the first assertion by Gram–Schmidt. Multiplicities cannot result in repetitions in this greedy choice.

For (2) view the lists $w f_s$ and $g_{c_s}$ as column operators from ordinary Euclidean $\mathbb R^Y$ into the normalized space, scaling each column by $1/\sqrt n$ and filling zeros off $S$. Their trace inner product is at least $\rho\theta$ by (1). The first has singular values at most $\lambda_i$ termwise since restricting the list decreases its covariance, and multiplication by $w$ is orthogonal. The second has singular values $\sqrt{\nu_i}$. For completeness the upper bound on the inner product follows by writing out both singular decompositions and using $|uv|\le(u^2+v^2)/2$ on the two change-of-basis entries. Both matrices of squared entries are doubly stochastic after padding the bases. Their bilinear form on decreasing nonnegative sequences is at most the ordinary dot product by summing indicators of initial segments. This proves (2).

For (3) write the ellipsoid as $B^{1/2}$ applied to the unit ball with $B$ positive semidefinite. Approximation and (1) give $\langle w f_s,B w f_s\rangle\ge\theta^2/4$. Sum over $s$ and divide by $n$, enlarging to all of $Y$. The trace of the product with the rotated $C(f)$ is bounded by the decreasing eigenvalue dot product using the same squared change-of-basis argument. This proves (3).

In particular, local dimension $o(R_f(\tau))$ at every fixed accuracy in probability over $c$ and for every fixed $\tau>0$ rules out the vanishing reversal count. Unlike a packing test, this can allow exponentially many separated points in the approximating subspaces. No unconditional upper bound on this local dimension is proved here.

## 4. Incoming mixed correlations

The same projection and spectral arguments apply to the incoming lists in [product columns §3](../product-columns.md). In that application the common vector in the estimate $\langle w f_s,g_{c_s}\rangle\ge\theta$ is simply $g_{c'}$. Thus for a positive fraction of $c'$ one can use the lists of distinct $s$ with $\langle f_s g_{c_s},g_{c'}\rangle\ge\theta$ and actual edges at $(s,c_s)$. They have assertions 1–3 of §1 here after adjusting the constants. The argument for these assertions does not use a lower bound on $\langle g_{c'},g_{c_s}\rangle$, or a lower multiplicity of each used symbol. Neither of these two extra conditions is asserted in this mixed application. In particular typical incoming lists of small linear dimension are excluded even if many well-separated vectors fit in that dimension.
