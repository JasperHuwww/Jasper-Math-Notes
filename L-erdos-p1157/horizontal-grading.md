# A sign rule for multiplication by the first horizontal spectral layers

[PROOF, provisional hand proof.] The central Fourier convention is that of [horizontal pencils](horizontal-pencils.md). We study the horizontal graph directly. For the consequence for class-two Latin squares one needs the separate proof chain of [horizontal squares](horizontal-squares.md).

## 1. Statement

Let $p$ be fixed and odd, $V=\mathbb F_p^m$, $Z=\bigwedge^2V$. Use uniform probability measures and
$$
          T f(r,z)=\mathbb E_s f(s,z+r\wedge s).
$$
A central frequency $\xi\in Z^*$ has even rank $k$ and support $L_\xi\le V^*$, the image of its alternating map. At that frequency $T$ acts by the kernel $e_p(\xi(r\wedge s))$. Write $Q_k$ for the central rank-$k$ projection and $P_k\le Q_k$ for the projection retaining only horizontal Fourier frequencies in $L_\xi$. Its range consists of coefficients $g_\xi(r)$ depending only on the $k$ readings in $L_\xi$. In particular $P_0$ projects onto constants. Write $P=\sum P_k$. On $P_k$ put $S=p^{k/2}T$, extending by zero on $1-P$. Thus $S$ is a self-adjoint involution on $P$ by character orthogonality. Denote the two orthogonal projections at eigenvalues $\pm1/p$ of $T$ by $P_2^\pm$.

Suppose $F=P_2^\varepsilon f$ for real $|f|\le1$, $\varepsilon\in\{1,-1\}$. Define
$$
     \mu(F)=\max_{\ell}\sum_{\xi:\ L_\xi\supset\ell}
                                     \|F_\xi\|_2^2
$$
over lines in $V^*$. Put $\mu(F)=0$ if the index set is empty. We prove that for any fixed $k$ and $G=P_kG$ one has
$$
     \|(1-P)(FG)\|_2+\|S(FG)-\varepsilon F\,SG\|_2
                      \le C_{p,k}\sqrt{\mu(F)}\|G\|_2.              \tag{1}
$$
In addition, $\|FQ_k\|_{2\to2}\le C_{p,k}$ with $F$ acting by multiplication. No diffuseness or supremum bound on $G$ is required.

For extremal or asymptotically extremal horizontal independent sets $f$ of limiting density $\lambda_p^\infty$, one has $\mu(P_2^\pm f)=o(1)$ by §2. Hence for $F=P_2^- f$,
$$
      \mathbb E F^{2d+1}=o(1)\qquad\text{for every fixed }d.         \tag{2}
$$
This extends the third moment calculation. It also gives mixed identities and the spectral support of products, as detailed in §7. We do not infer symmetry in distribution from these moment identities.

## 2. A subspace test for the maximum line mass

The following stronger statement uses only the abelian homomorphism counting input [central sampling §2](central-sampling.md), from [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). Write $x=\mathbb E f$, and let $H\le V$ be **any** subspace of dimension tending to infinity. For indicators of independent sets with $x\to\lambda_p^\infty$,
$$
       \big\|\mathbb E(f\mid r,\ z\bmod\bigwedge^2 H)-x\big\|_2=o(1).
                                                                     \tag{3}
$$
Indeed, on $G_h=H\oplus\bigwedge^2H$, any independent set has row densities $d_X$ with $\mathbb E_X(d_X-\lambda_p^\infty)_+=o_{h\to\infty}(1)$ uniformly, for $h=\dim H$. Otherwise a positive fraction of rows exceed $\lambda_p^\infty+\eta$ for a fixed $\eta>0$. Choose $j$ with $\lambda_j<\lambda_p^\infty+\eta$. The high rows contain an affine $j$-space by applying homomorphism counting to all shifts $\sum c_i h_i$ for $c\in\mathbb F_p^j$, then discarding dependent directions of probability $o(1)$. The entire central fibres over this space partition into left cosets of the group on its direction space. Each has density at most $\lambda_j$, a contradiction.

Apply the uniform row bound in every left coset of $G_h$ in $V\oplus Z$. Fixing the row in such a coset fixes exactly the central coset in (3). Thus the positive excess vanishes, and the total mean supplies the negative excess. Boundedness gives (3). For $H=\ker l$, all rank-two frequencies containing the line spanned by $l$ vanish on $\bigwedge^2H$. Apply Parseval and projection at each retained frequency to obtain the asserted uniform bound on $\mu$.

## 3. Multiplication on fixed ranks

At central frequencies $\xi,\eta$ of ranks $2,k$ write $A=L_\xi$ and $D=L_\eta$. In each product the output frequency is $\kappa=\xi+\eta$. We separate three cases.

* If $A\cap D=0$, the output has rank $k+2$ and support $A\oplus D$. At a fixed output there are $O_{p,k}(1)$ possibilities for $\xi$, since it is supported inside $L_\kappa$. Thus Cauchy and Parseval bound this operator on $Q_k$ by a constant depending on $p,k$. In fact $\sup_r\sum_\xi|F_\xi(r)|^2\le p^2\|F\|_2^2$ since each coefficient uses two readings.
* If $A\subseteq D$, the output has rank $k$ or $k-2$. In the former case $D=L_\kappa$ and the same Cauchy estimate gives operator norm $O_{p,k}(\sqrt{\mu(F)})$, because for each input frequency $\eta$ the sum of $\|F_\xi\|_\infty^2$ supported on $D$ is at most $p^2$ times the sum of the line masses there. In the latter case $D=A\oplus L_\kappa$ since $\eta=\kappa-\xi$ has rank $k$. The operator lowering rank is the adjoint of the one raising rank from $k-2$, as $F$ is real.
* If $A\cap D=\ell$ is one-dimensional, the output has rank $k$ with support containing $\ell$, as verified in §4. Write $F_\ell$ for the part of $F$ with support containing $\ell$, and similarly $G_\ell$ for rank-$k$ input $G$. Then $\|F_\ell\|_\infty\le 2p$ by the pencil formula below. Compute the sum of their products projected to rank $k$ and to output supports containing $\ell$, summing over $\ell$. Each output occurs for at most $(p^k-1)/(p-1)$ lines and $\sum_\ell\|G_\ell\|_2^2=((p^k-1)/(p-1))\|G\|_2^2$. Thus this sum has bounded operator norm. It includes the rank-preserving $A\subseteq D$ terms $p+1$ times. The preceding bound controls that overcount even at the scale of (1). No disjoint terms occur.

This proves the claimed operator bound on full $Q_k$. It suffices to prove (1) on the raising and lowering pieces and on the line sum, tolerating that same overcount.

## 4. Pencil coordinates on a general rank

Fix a covector $l$ spanning $\ell$, write $r=ae+X$, $z=e\wedge Y+z_0$ with $l(e)=1$, $X,Y\in H=\ker l$, $z_0\in\bigwedge^2H$. At central frequency $(s,\zeta)$ meaning $s(Y)+\zeta(z_0)$, rank $k$ with support containing $\ell$ is equivalent to
$$
                \operatorname{rank}\zeta=k-2,\qquad s\notin L_\zeta .
$$
Indeed the matrix consists of the alternating form on $H$ bordered by the covector $s$. If $s\in L_\zeta$ the rank stays the old rank and the support misses $\ell$ by elimination. Otherwise two dimensions are added and the support is spanned by $l,s,L_\zeta$ in the split coordinates. This proves the one-line rank assertion of §3, since adding a form $l\wedge s'$ with $s'\notin\operatorname{span}(s,L_\zeta)$ preserves the independence condition.

At fixed $\zeta$ and omitting the common central factor $e_p(\zeta(z_0))$, every $P_k$ input on this pencil has the unique expression
$$
                \sum_b G_{ab}(X_D,Y-bX),\qquad D=L_\zeta,             \tag{4}
$$
where $X_D$ is the list of readings on $D$ and each $G_{ab}$ has Fourier support outside $D$ in its last variable. In fact at $s\notin D$ expand the coefficient in the additional single reading $s(X)$ with frequencies $-b$. The summands are orthogonal. The squared norm is $p^{-1}\sum_{a,b}\|G_{ab}\|_2^2$ on the two indicated independent variables. In (4) the action of $S$ is the transpose
$$
                 G_{ab}\longmapsto S_\zeta G_{ba},                   \tag{5}
$$
with $S_\zeta$ the normalized symplectic transform in $X_D$. Indeed on the step to $be+X'$ the new last argument at index $c$ is $Y-bX+(a-c)X'$. The $X'$-average at frequency $s$ vanishes unless $a=c$ since $s\notin D$. The remaining average in $X'_D$ has the kernel of $\zeta$ and the $b$ average contributes $1/p$, giving exactly (5) after scaling.

In particular $F_\ell=\sum_b h_{ab}(Y-bX)$ with $h_{ab}=\varepsilon h_{ba}$, mean zero and $|h_{ab}|\le2$. The coefficients are $(d_{ab}+\varepsilon d_{ba})/2$, with $d_{ab}$ the projection of $f$ on $a,Y-bX$ minus that on $a$ alone, as in [horizontal pencils §2](horizontal-pencils.md). Their squared norms sum to $p\|F_\ell\|_2^2$.

## 5. The common line

In $F_\ell G_\ell$, at fixed $\zeta$, the terms with identical $b$ in both factors give the array $h_{ab}G_{ab}$ in (4), after dropping frequencies in $D$ in the last argument. Dropping those frequencies is exactly the required output projection in §3. It commutes with the transform in $X_D$. The retained terms are therefore in $P_k$, and (5) takes this array to $\varepsilon h_{ab}S_\zeta G_{ba}$. This is precisely $\varepsilon$ times the identical-index part of $F_\ell(SG)_\ell$.

The terms with distinct indices $b,c$ are small in aggregate. At fixed $a$, the variables $Y-bX,Y-cX$ are independent uniform, and $X_D$ is determined by their $D$-readings. Consequently
$$
 \mathbb E_{X,Y}|h_{ab}(Y-bX)G_{ac}(X_D,Y-cX)|^2
       \le p^{k-2}\|h_{ab}\|_2^2\|G_{ac}\|_2^2 .
$$
For example bound the second factor by its sum over all $p^{k-2}$ possible first arguments before using independence. Sum the squared estimates with Cauchy over the boundedly many indices, then by orthogonality over $\zeta$. For a fixed line the squared error is $O_{p,k}(\mu(F)\|G_\ell\|_2^2)$. After the output projection the bounded line multiplicity of §3 allows summation, giving (1) on the line sum. The estimate applies unchanged to $SG$.

## 6. The two other ranks

For the raising piece the assertion holds with zero error. In each summand the support splits as a direct sum of the two input supports. The output coefficient depends only on that sum, and the symplectic transform factors in these coordinates.

By adjunction, the part of the lowering operator with output projected to $P_{k-2}$ also intertwines the signs exactly. It remains to estimate its output perpendicular to that space. At a fixed central output $\kappa$ of rank $k-2$ take a horizontal frequency $\theta\notin L_\kappa$. Every contributing $\xi$ must have support meeting $L_\kappa+\langle\theta\rangle$ in a nonzero line, since $\theta\in A+L_\kappa$. Hence the sum over possible $\xi$ of $\|F_\xi\|_2^2$ is at most $C_{p,k}\mu(F)$. By two applications of Cauchy,
$$
  \left|\sum_\xi \widehat{F_\xi G_{\kappa-\xi}}(\theta)\right|^2
        \le C_{p,k}\mu(F)\sum_{\xi\ {\rm contributing}}
                                          \|G_{\kappa-\xi}\|_2^2.
$$
For fixed $\eta=\kappa-\xi$ the possible $A$ lie in $L_\eta$, there are at most $p^k$ possible $\theta$, and $\kappa$ is determined by $\xi,\eta$. Thus summing gives the desired squared error. The case $k=0$ has only a raising piece. This finishes (1).

## 7. Products and moments

For a fixed number $j$ of real fields $F_i=P_2^{\varepsilon_i}f_i$ with $|f_i|\le1$ and $\mu(F_i)=o(1)$, put $R=\prod_i F_i$. Then
$$
   \|R\|_2=O_{p,j}(1),\qquad \|(1-P)R\|_2=o(1),\qquad
          \|SR-(\prod_i\varepsilon_i)R\|_2=o(1).                   \tag{6}
$$
Indeed start with the constant one and use (1) inductively on the projected part of each previous product. The error stays on central ranks at most $2j$, so the full $Q_k$ multiplication bounds of §3 propagate the errors in $L^2$. The same induction permits an initial $L^2$-bounded input on finitely many $P_k$, with $S$ applied to that input on the right of the intertwining identity. The product error at fixed $j$ is $O_{p,j}(\sum_i\sqrt{\mu(F_i)})$ in (6). Since $S1=1$, the mean of any such product with negative total sign vanishes in the limit. In particular (2) follows.

For a real polynomial $R$ in finitely many such fields containing only monomials with the same total sign $\varepsilon$, the $T$-quadratic form satisfies
$$
             \varepsilon\langle R,TR\rangle
                =\sum_{k\le2\deg R}p^{-k/2}\|P_kR\|_2^2+o(1).        \tag{7}
$$
The sum includes only even $k$. Thus on even polynomials in a single negative field, after centring, the quadratic form is positive and bounded below by $p^{-\deg R}$ times the variance up to $o(1)$. On odd polynomials the sign reverses. This concerns each fixed polynomial. The estimates here grow with its degree. They do not prove that the sign operator preserves arbitrary nonnegative functions, or that the law of $P_2^- f$ has a unique solution to its moment problem.

## 8. Finite checks

[Integer tests](code/check_codex_horizontal_grading.py) enumerate 729 second forms against a fixed first plane in four dimensions at three, covering all seven transitions indexed by input rank, output rank and intersection dimension. For $p=3,5$ the tests compare cyclotomic counts in the rank-four transpose and the product with a second pencil character, including conflicting scalar indices. The two tails are independent in these examples. There were 16,354 comparisons of each type and 554 distinct-index checks outside the core. The finite work tests the formulas, not the limiting estimates.
