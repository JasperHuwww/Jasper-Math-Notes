# Two symbol maps at one row map remove a product restriction

[JOINT PROOF, provisional hand proof] This extends p1157 [synchronized support §8](../synchronized-support.md) using the maximal-square reduction of [commuting residuals §§1,4](commuting-residuals.md). The single-position compact kernel of that reduction does not simply tensorize. Here we transport the residual of the product itself and use a Gram kernel on **two single symbols**. One of the two symbol maps uses two angular flips and has the opposite sign from the two-label swap. Their domains are kept separate throughout.

## 1. Statement

Use an admissible sequence, meaning the half regime, $N=o(n^3)$, $|S|/n\to\rho>0$ and $K(S)=o(1)$ as in [commuting residuals §1](commuting-residuals.md). Use $\rho_*$ for the largest attainable limiting density of such a square of labels. Write $G_S$ for the $XZ$ projection of edges with labels in $S$, and $Z_x=\{z:G_S(x,z)=1\}$. Let $h\ge1$ be fixed and form
$$
      A(a,\mathbf z)=\prod_{i=1}^h g(a,z_i),\qquad
                  A_x=A\,1_{\mathbf z\in Z_x^h}.                  \tag{1}
$$
These are matrices on $X\mid Z^h$ with full probability norms on both spaces. Write $T_r$ for the squared error of a best rank-$r$ approximation in probability Frobenius norm. We use positive integer rank budgets.

**Removal of the column restriction.** If $\rho>(1-1/h)\rho_*$, then
$$
       \boxed{\quad \mathbb E_x T_s(A_x)=o(1),\quad s=o(r)
                          \quad\Longrightarrow\quad
                                  T_r(A)=o(1).\quad}              \tag{2}
$$
The dual conclusion holds on $Z\mid X^h$. For $h\ge2$ if the rank conclusion fails on a subsequence satisfying the approximation hypothesis, then for any $\rho<\rho'<h\rho/(h-1)$ one obtains an admissible sequence with label density exceeding $\rho'$ on induced blocks of fixed positive relative order. In this alternative the bound $h\rho/(h-1)\le1$ is necessary. For $h=1$ the result holds at any positive density.

At $\rho=\rho_*$ this works for all fixed powers. In particular with $J\subseteq S$ of density bounded below, write
$$
 L_J=n^{-1}\sum_{j\in J}M_j^{\otimes2},\qquad
       (M_j f)(y)=1_{A_j}(y) f(P_j y),\qquad
       p_J(b)=\#\{i:\sigma_i(L_J)>b\}
$$
using ordinary matrices for these partial permutations and $A_j=\operatorname{dom}P_j$ for matching domains. If $p_J(b)=o(r)$ for each fixed $b>0$, then at maximal density
$$
                          T_r(A)=o(1)                             \tag{3}
$$
for every fixed $h$ simultaneously, in both orientations. This removes hypothesis (16) of synchronized support in this setting. We make no assertion that the common-neighbourhood bound (16) itself holds.

## 2. Residuals and domain averages

For the proof assume $r<n$ and pass to a subsequence on which $T_r(A)$ is bounded below. Write $\widetilde A(z,\mathbf a)=\prod_i g(a_i,z)$ for the dual product. Use normalized singular values, i.e. those of $A/n^{(h+1)/2}$ and likewise for the dual. Choose $s\ll k<r$ with $s/k\to0$, separated for both matrices:
$$
        \sqrt{k}\max(\lambda_{k+1}(A),\lambda_{k+1}(\widetilde A))
                                      =o(1).
$$
Take dyadic ranks between $\sqrt{sr}$ and $r$, since the sum of $k\lambda_{k+1}^2$ over them is bounded for each matrix. Write $A=D+U$ for the head of rank $k$ and residual in entry units, with the analogous tilded notation for the dual. Put
$$
   R_Z(\mathbf z)=\mathbb E_a U(a,\mathbf z)^2
                  =\mathbb E_a U(a,\mathbf z) A(a,\mathbf z),
        \qquad R_X(\mathbf a)=\mathbb E_z\widetilde U(z,\mathbf a)^2 .
$$
Each equality in this column projection formula is exact. The arrays lie in $[0,1]$ and are symmetric in their $h$ coordinates, since the rank truncation acts by projection on the single-vertex axis. In particular repeated coordinates are harmless. We have
$$
  \mathbb E R_Z\to\tau>0,\qquad
             \mathbb E_{x,\mathbf z} R_Z(\mathbf z)
                                \prod_i G_S(x,z_i)=o(1).          \tag{4}
$$
Take a further subsequence for the first limit. For the second, pair $U$ against $A_x$ at each $x$. Its best rank-$s$ truncation costs at most $\sqrt s\lambda_{k+1}(A)$ since it has norm at most one. The error costs at most $\sqrt{T_s(A_x)}$. Use (2)'s premise and column orthogonality.

We will use two elementary transfer rules.

* Consider a comparison of the two product matrices, possibly the same one twice, with a sign, restricted on the single axis and tuple axis by separate partial injections on each side. Suppose the full mean square difference tends to zero averaged over the labels specifying the comparison. The same holds for the residuals. Indeed the compared heads differ by a matrix of rank at most $2k$ and probability norm at most two. Pair this difference against the original difference and against the residual difference, bounding the latter cost by $4\sqrt{2k}$ times the maximum residual operator norm. This proves the assertion first for the heads and then for the residuals. The same argument applies if the tuple injection is a product of different maps.
* For a domain mask $m_\theta$ on a single part, suppose that
$$
       \sup_{\|f\|_2\le1}\mathbb E_\theta
                |\mathbb E_w f(w)(m_\theta(w)-d)|=o(1).           \tag{5}
$$
Here $\theta$ consists of independent uniform labels, with any later restrictions made in the full denominator. This holds for $1_{A_j},1_{B_j}$ with $d=1/2$ by the cuts. It holds with $d=1/4$ for the domains and images of $T_eP_j$ and $P_jT_e$ with $\theta=(j,e)$. For instance $1_{A_j}(a)H(e,P_j a)$ has its second factor replaced at fixed $j$ by the cut operator estimate on $H-1/2$, using injectivity. Then use $F-1/2$ on the first. The other cases exchange or reverse the maps. Products of such masks on different independent variables with the **same** label data can be removed in mean absolute error against any bounded array independent of those labels. Telescope and fix all but the variable under test, keeping the other masks outside that inner average. Any fixed finite number of factors is permitted.

Consequently, when a comparison as above has single-axis source and target masks satisfying (5) with the same $d>0$, it transfers to equality of the column energies on its tuple domain in full mean absolute error. In detail the products $UA$ on the two sides agree there in mean absolute error by Cauchy and cancellation of the two equal signs. Integrate first on the single variable. On the source side remove the single mask with (5), using $\|(UA)(\cdot,\mathbf z)\|_2\le1$ for each fixed tuple, discarding the tuple restriction when bounding the error. On the target side change both variables by their injections before removing the target single mask. Both sides give $d$ times the corresponding column energy up to vanishing mean error. No bound on a fourth moment of $U$ is required.


## 3. Two maps on each symbol

First, at a uniform label $j$, the angular flip on all $h$ coordinates gives
$$
     A(a,P_j\mathbf x)=(-1)^h\widetilde A(P_j a,\mathbf x)
                 \quad(a\in A_j,\ \mathbf x\in A_j^h)
$$
in mean square, with $P_j$ acting on each coordinate. Each scalar error has at most $n^{h-1}$ extensions. By §2,
$$
                        R_X(\mathbf x)=R_Z(P_j\mathbf x)          \tag{6}
$$
up to vanishing full mean absolute error over $j,\mathbf x$ on this domain.

Now fix $j,e\in S$. Use the maps
$$
       C_{je}=T_eP_j,\qquad L_{je}=P_jT_e,\qquad
                                 L_{je}^{-1}=P_eT_j .
$$
Compositions have their natural partial domains. For $a'=C_{je}a$ we have two rules:
$$
 \begin{array}{c|c|c}
   \text{domain of }z &\text{rule}&\text{reason}\\\hline
   z\in B_e,\ T_e z\in A_j&
      g(a,z)=-g(a',L_{je}z)&\text{two-label swap}\\
   z\in B_j,\ T_j z\in A_e&
      g(a,z)=+g(a',L_{je}^{-1}z)&\text{two angular flips}.
 \end{array}                                                       \tag{7}
$$
The first is the scalar comparison at $v=P_j a,x=T_e z$ in [rectangle residuals (3)](../rectangle-residuals.md), which uses $K(S)=o(1)$. For the second,
$$
                 g(a,z)=-g(T_j z,P_j a)=g(T_eP_j a,P_eT_j z).
$$
Errors have full mass $o(n^4)$, since in each angular error the other label is free and the remaining inputs are recovered by partial injections. This argument never imposes the two symbol domains simultaneously on a single symbol.

For each $\delta\in\{1,-1\}^h$ compare $A(a,\mathbf z)$ with $A(C_{je}a,(L_{je}^{\delta_i}z_i)_i)$ on its product domain, with sign $(-1)^{\#\{i:\delta_i=1\}}$. The scalar errors still have at most $n^{h-1}$ extensions. The row map is the **same for every slot**, which makes this a comparison of the form in §2. Hence
$$
        R_Z(\mathbf z)=R_Z((L_{je}^{\delta_i} z_i)_i)              \tag{8}
$$
in full mean absolute error on each indicated product domain, averaged over $j,e\in S$. Mere simultaneous transport by $L_{je}$ in every slot would not give the argument below.

## 4. A Gram kernel on single symbols

Define
$$
      K_Z(z,w)=\mathbb E_{\mathbf t\in Z^{h-1}}
                       R_Z(z,\mathbf t)R_Z(w,\mathbf t)
$$
and likewise $K_X$. For $h=1$ the average is one evaluation. Both kernels are positive semidefinite, bounded by one, and have probability trace at most one. We have
$$
 \begin{split}
         K_X(x,y)&=K_Z(P_j x,P_j y)
                                      &&(x,y\in A_j,\ j\in Y),\\
         K_Z(z,w)&=K_Z(L_{je}z,L_{je}^{-1}w)
                      &&(z\in\operatorname{dom}L_{je},\
                       w\in\operatorname{im}L_{je},\ j,e\in S)
 \end{split}                                                       \tag{9}
$$
in vanishing full mean square. For the first compare two evaluations in (6) on a common tuple of $h-1$ remaining coordinates. For the second use (8) twice, with opposite choices on the first coordinate and the forward choice on every remaining coordinate in both copies. Multiply and integrate. Remove the masks on the remaining variables by (5), on the second side after reindexing all variables. This gives a common factor $(1/2)^{h-1}$ or $(1/4)^{h-1}$, respectively. All products are bounded so the errors also vanish in mean square.

Here are details extracting the actions, since they now go between two coordinate systems and are not assumed involutions. Diagonalize both kernels in probability norm and extract limiting positive eigenvalues $\alpha_i,\beta_l$ and orthonormal coordinates $\xi_i,\zeta_l$ on $X,Z$ respectively. Each retained coordinate is eventually bounded by twice the reciprocal of its limiting eigenvalue. The squared kernel norm after dropping the first $m$ eigenfunctions is at most $1/(m+1)$ by the trace. Handle finite lists by stopping at the last term with positive limit. As in [commuting residuals §3](commuting-residuals.md), take the limiting law of the coupling of these coordinates on a uniform label matching, marked by membership in $S$. The two marginal laws $\mu,\nu$ are fixed almost surely by the cuts. The mixture is the product by the cut of $G$. On two independent draws $(p,q),(p',q')$ from almost every coupling,
$$
                    \sum_i\alpha_i p_i p'_i=\sum_l\beta_l q_l q'_l .
$$
Indeed use the first test of (9) with fixed truncations, then the trace tail bound. Each side in full units is dominated by unrestricted pair sampling before conditioning on the label, and matching-size weights approach $1/4$. The two kernels on the coupling space are identical positive operators. Their nonzero spectra therefore coincide, with equal eigenspaces for each eigenvalue. Thus $q=O p$ in each positive block for orthogonal maps from $X$ coordinates to $Z$ coordinates. For every fixed finite union of blocks the corresponding maps $O_{j,n}$ can again be taken as mixed second moments on the matching. Their mean square transport errors on actual matched points vanish as in commuting residuals §3.

Take independent draws $O_j,O_e$ conditional on selected labels. Set $V=O_j O_e^\top$. In the second comparison of (9) the two new coordinate vectors are $Vq$ and $V^\top q'$ in the limit. On each fixed truncation a matching-coordinate error has at most $n^2$ extensions, by fixing the other label and the other free symbol. The two domain masks have limiting weight $1/16$ together against fixed bounded coordinate moments, by (5) with two variables. Hence $q,q'$ have the independent full law $\nu$ before the transformations in this limit and are independent of the two maps. After the transformations they still have that law conditionally, since each $O$ pushes $\mu$ to $\nu$. Passing through fixed truncations and then the trace tail as above yields
$$
             \sum_l\beta_l q_l q'_l
                   =\sum_l\beta_l (Vq)_l (V^\top q')_l .
$$
On every nonzero block the independent products of coordinate functions form an orthonormal system, so $(V^\top)^2=1$. Fix one selected reference action $O_0$ in the support of the finite-block law. By continuity every pair of selected actions in this support has involutory relative product. The matrices $O O_0^\top$ are orthogonal involutions whose pairwise products are involutions. They commute, hence are simultaneously diagonalizable with diagonal entries $\pm1$.

It follows from [commuting residuals §4](commuting-residuals.md) that each such finite coordinate system has finitely many uniformly distributed atoms on each side. Indeed the selected actions form a finite family on the retained blocks, while the full mixture at a typical source point is the full target law. This forces an atom, and the same bijection argument gives finite uniform marginals on both sides. The unrestricted maps need not be involutions for this step. With $m$ atoms per side we have induced classes $X_i,Z_l$ and $Y_{il}$ of sizes $(1/m+o(1))n$, with
$$
        p_{il}=\lim m|Y_{il}\cap S|/n\le\rho_*,\qquad
            \sum_i p_{il}=\sum_i p_{li}=m\rho
$$
after extraction, and for each fixed $i,l$
$$
    n^{-1}\sum_{z\in Z_l}G_S(x,z)=p_{il}/(2m)+o_{L^1(x\in X_i)}(1).
                                                                    \tag{10}
$$
If the positive coordinate lists are empty take the trivial one-class system.


## 5. Testing a product of column sets

For each $x$ put $f_x(z)=G_S(x,z)$ and let $\bar f_x$ be its averages on the finite symbol classes of §4, using all limiting eigenvalue blocks larger than a fixed positive threshold $\delta$ missing the limiting spectrum. For each fixed retained coordinate $\zeta_l$,
$$
        \sup_x|\langle f_x-\bar f_x,\zeta_l\rangle|=o(1)
$$
by $L^2$ approximation of that coordinate by the values at the nearest atoms. On the orthogonal complement the Gram operator has norm at most $\delta+o(1)$. Thus uniformly in $x$,
$$
  \left\|\mathbb E_z(f_x(z)-\bar f_x(z))R_Z(z,\cdot)\right\|_2^2
       =\langle f_x-\bar f_x,K_Z(f_x-\bar f_x)\rangle
       \le\delta+o(1).
$$
Telescope over the $h$ slots, using symmetry and Cauchy. Replacing $\prod f_x(z_i)$ in (4) by $\prod\bar f_x(z_i)$ costs at most $h\sqrt\delta+o(1)$. The estimate uses no growing-dimensional regularity bound.

By (10), at fixed $\delta$ the latter averaged test equals, up to $o(1)$,
$$
  2^{-h}\,\mathbb E_{\mathbf z} R_Z(\mathbf z)
                   \frac1m\sum_{i=1}^m \prod_{d=1}^h p_{i,l(z_d)} ,
$$
where $l(z)$ is the symbol class. Suppose all entries in all these fixed truncations are at most $p_*$, with $p_*\ge\rho$. For any $l_1,\ldots,l_h$,
$$
          \frac1m\sum_i\prod_d p_{i,l_d}
                \ge p_*^h\big(1-h(1-\rho/p_*)\big)_+ .            \tag{11}
$$
This is the union bound on the factors $p_{i,l_d}/p_*$. With $p_*=\rho_*$ its lower bound is positive under (2)'s density condition. This contradicts (4) by taking $\delta$ arbitrarily small. For the increment take $p_*=\rho'$ in the same argument. It must fail as a common upper bound already on one fixed truncation. Here and above the subsequences for a countable decreasing sequence of thresholds can be taken simultaneously by diagonal selection. This proves (2) and the claim on induced blocks.

## 6. Consequences at a shared rank

For completeness the assumption $p_J(b)=o(r)$ for each fixed $b>0$ permits a rank $s=o(r)$ with $\mathbb E_x T_s(A_x)=o(1)$. Indeed [synchronized support (17)](../synchronized-support.md) applies with $I=S$ and the indicated $J$. Taking the rank-$p_J(b)$ truncation of the paired walk there gives a mean squared error at most $O_{h,|J|/n}(b^2)+o(1)$ at each fixed $b$. Choose $b\downarrow0$ sufficiently slowly. If necessary use rank at least one, since $r\to\infty$ by the constant-vector test on the walk. This proves (3). The argument also allows any dense $J$ with negligible reversal mass on $J\times S$, provided that $K(S)=o(1)$ still holds on the square.

In fact for fixed $h$ in (2)'s density range, write $d_\epsilon^{(h)}$ for the least rank capturing $1-\epsilon$ of the total energy of $A$ for a fixed $0<\epsilon<1$. Then
$$
     \exists\,b,c>0\quad p_J(b)\ge c d_\epsilon^{(h)}
                   \qquad\text{for all sufficiently large orders}. \tag{12}
$$
Otherwise a diagonal sequence has $p_J(b)=o(d_\epsilon^{(h)})$ at every fixed threshold. The constant-vector test forces $d_\epsilon^{(h)}\to\infty$ there. Apply (3)'s argument at rank $d_\epsilon^{(h)}-1$ for a contradiction.

Likewise if $p_J(b)=O_b(s)$ for each fixed $b>0$ with $s\to\infty$, the full power-$h$ energy is tight at scale $s$ by (12), in the sense $\lim_{L\to\infty}\limsup_n T_{\lceil Ls\rceil}(A)=0$. Thus under the extra condition $s(1+N/n^2)=o(n)$ one obtains
$$
                   T_{\lceil cs\rceil}(A)=o(1)\qquad(c>0)       \tag{13}
$$
whenever $\rho>(1-1/(2h))\rho_*$, by applying the tightness statement at degree $2h$ and [tensor slices §§1–3](../tensor-slices.md). That final implication uses the row-packing argument there. The scale bound with $N$ is unnecessary for (2), (3) and (12).

These reductions retain solid restrictions on any maximizing example without establishing that those examples exist, that the needed spectral budgets are small, or that a fixed number of powers suffices to contradict the half regime.


## 7. Checks and continuation

[DATA] [Integer checks](check_mixed_power_swaps.py), seed 1157362, on 50 partial tables including transposes tested 29,008 domain choices in 1,367,040 comparisons with 686,482 actual errors retained, 9,350 orthogonal column projections and 750 Gram telescopes. There were 84 cyclic actions passing the simultaneous forward Gram test but failing the mixed comparison. The script also checked 97,136 finite union bounds. These are checks on the transfer accounting and finite inequalities, not simulations of the limiting hypotheses.

[Continuation] [Entropy powers §§3.3,4](entropy-powers.md) starts a quantitative moment bound at the full degree-$h$ rank under the density condition in (2).

