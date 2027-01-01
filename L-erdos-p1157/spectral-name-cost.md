# Paying for small irreducibles in the crossing test

[PROOF, provisional hand proof] This is a refinement of [crossed name mixing §§1–2](ramsey/crossed-name-mixing.md). The crossing comparison used below is that of the parallel Ramsey session. The new estimate combines its support bound with the fourth powers of the singular values of the **original** occupied shadow. It concerns a low-excess regime on the mark itself.

## 1. Statement

Use three balanced maps to a group $G$ of order $m$, each with fibres of size $h$ on sides of order $n=mh$. All entries of a partial Latin table of density $\delta>0$ satisfy $ij=l$ in these names. Let $k$ count the conjugacy classes, $K=\mathcal N/n^4$ the ordinary count in these units, and
$$
      \Delta=K-m\delta^8,\qquad
      R=\sqrt{\delta^8+\Delta/m}-\delta^4,\qquad
      b_*^4=3\min\{\Delta/k+(m/k-1)\delta^8,\
                           (\delta^4+\sqrt{\Delta/k})^2-\delta^8\}.
$$
For $D\ge1$ let $k_D$ be the number of inequivalent irreducible complex representations of dimension $2\le d\le D$. For $D=\infty$ use all nonlinear ones and drop the reciprocal term below. The ordered occupied-square count $Q$ at the output pivot, with repetitions, satisfies
$$
 \boxed{\quad Q/n^3 \ \ge\
        \delta^4-b_*-\delta^2
             \left(\sqrt{k_D R}+\frac{\delta(1-\delta)}{D+1}\right).\quad}  \tag{1}
$$
Here $D$ is an integer or infinity. In particular at fixed positive density and $\Delta=o(k)$ we have the following.

* If $k_D k=O(m)$ for some fixed $D$ with $\delta>1/(D+2)$ by a fixed margin, the count is cubic.
* If this class-number condition holds for every fixed $D$, the lower bound is $(\delta^4-o(1))n^3$. For example $k=O(\sqrt m)$ suffices. No lower bound on the smallest nonlinear representation degree is required.

The same assertions hold at either other pivot by cyclic permutation with the third group coordinates inverted. When $Q=o(n^3)$ and $\Delta=o(k)$, for each fixed $D$ as in the first item we necessarily have $k_D\Delta\gg_\delta m$ if the margin is chosen in terms of $\delta$. These results allow $k_D k/m$ to be unbounded when $k_D\Delta/m$ is small enough.

## 2. A fourth-power budget

Write $F$ for the physical zero-one occupied shadow on the two inputs, and $p(i,j)$ for its block means. View $F/n$ and $p/m$ as matrices in counting Euclidean spaces. The number of ordered rectangles in the shadow is $n^4\|F/n\|_{S_4}^4$. At most $n^4/m$ ordered words of physical outputs are possible since any three output names in a rectangle determine the fourth. Cauchy over words gives
$$
                   \delta^4\le\|F/n\|_{S_4}^4\le \sqrt{K/m}.
$$
This proves $\Delta\ge0$. Compress both sides of $F/n$ to normalized indicators of the input name classes and invert the second coordinate. The resulting matrix is $H_{ij}=p(i,j^{-1})/m$. Its Schatten fourth norm can only decrease.

Let $\Pi_\pi$ project in the first coordinate onto all copies of an irreducible $\pi$ in the right regular action. These projections are orthogonal. Then
$$
       \sum_{\pi\ne 1}\|\Pi_\pi H\|_{S_4}^4\le R.                 \tag{2}
$$
Indeed the squared Frobenius norms of the diagonal blocks of $HH^*$ sum to at most its squared Frobenius norm. The trivial block alone contributes at least $\delta^4$ by testing the constant vectors.

## 3. Crossing

By [crossed name mixing (1)](ramsey/crossed-name-mixing.md) on the two actual occupation indicators,
$$
             Q/n^3\ge\delta^2\mathbb E_{i,j,s}p(i,j)p(is,sj)-b_* .
$$
For clarity the comparison uses the physical crossing adjacency divided by $n$ and the group crossing operator lifted by averaging on fibres. The third power of the latter is $k/n^2$ on the common support. This permits testing the fourth-norm error without an extra growing factor of $k$.

After inversion in $j$, the group average is the quadratic form on $H$ of the mean of simultaneous right translations by $(s,s^{-1})$. On two irreducible copies this is zero for inequivalent types and is the flip divided by $d$ for equal types in matched bases, as in §2 there. Indeed the matrix entries use orthogonality of coefficients of $\pi(s)$ and $\tau(s)$ with the latter two indices reversed. This orthogonality follows by averaging $\pi(s)A\tau(s)^{-1}$ for matrix units $A$, which gives an intertwiner, zero or the normalized trace times the identity. Decomposition into orthogonal irreducibles follows by averaging an inner product. The rank of $\Pi_\pi$ is $d^2$ since taking the inner product of the character with the regular character gives multiplicity $d$.

The one-dimensional terms are nonnegative, with contribution $\delta^2$ from the constant. Types above $D$ can lose at most $\delta(1-\delta)/(D+1)$ by the variance bound. Each remaining nonlinear type loses at most
$$
                  \|\Pi_\pi H\|_{\rm F}^2/d\le\|\Pi_\pi H\|_{S_4}^2
$$
by the rank bound. Summing by Cauchy and (2) gives (1). Finally $R\le\Delta/(2m\delta^4)$, proving the asymptotic statements.

This does not settle the group crossing average at small densities when there are many low-dimensional types and no small excess of the required size. In particular it does not yield a bound for unstructured partial Latin tables by assigning all vertices a single name.
