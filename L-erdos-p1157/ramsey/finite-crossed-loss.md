# Finite penalties for simultaneous crossed counts

[PROOF, provisional hand proof.] The finite inequality and monotonicity below are elementary. The mixed-prime limit in §3 uses the relative crossed coset bound in [mixed pivots §5](mixed-pivots.md). The implication for **actual four-position marks** additionally depends on the earlier analytic arguments including [mixed four](mixed-four.md) and [horizontal factorization](../horizontal-factorization.md).

## 1. Statement

Use odd $m>1$ and the graphs $P_k$ of [paired centres](paired-centres.md). At each vertex average in the fibre $H_k=3Z_k$ at fixed row and residue. For any $0\le U\le1$ let
$$
 \begin{split}
   J_2(U)&=\mathbb E_{r,\bar z}|\mathbb E_t U(r,z+t)|^2,\\
   J_3(U)&=\mathbb E_{r,\bar z}\sum_{\xi\in\widehat H_k}
                               |\widehat{U(r,z+\cdot)}(\xi)|^3,
 \end{split}
$$
where $t$ is uniform in $H_k$. The representative $z$ is immaterial. Denote the respective maxima on independent indicators in $P_k$ by $S_{j,k}(m)$ and the decreasing limits by $S_j(m)$. Thus $S_{2,k}=L_{m,k}$ and $S_2=\Gamma_2$ by paired centres. We make **no** analogous identification of $S_3$ with $\Gamma_3$.

Let $D_k=m^k\prod_{p\mid m}(1-p^{-k})$, the degree of $P_k$. For one common mark $f\in[0,1]$ in the class of [ring charts §1](ring-charts.md), let $\mathcal C_d(f)$ be its crossed probability at pivot $d$. For any $j=2,3$ specified pivots and every $k\ge1$ we have the finite bound
$$
        \boxed{\quad\mathbb E f\le S_{j,k}(m)+
              \sum_{d}\sqrt{D_k\,\mathcal C_d(f)/2}.\quad}            \tag{1}
$$
In particular $\Gamma_3(m)\le S_3(m)\le S_2(m)$. Each $S_j$ is also the supremum of limiting $J_j$ for indicators with vanishing horizontal count as $k\to\infty$.

## 2. Transfer of a moment and proof of (1)

At pivot $d$ take the cover and coordinates of [ternary descent §§2,5](ternary-descent.md). Write $p=\mathbb E(f\mid q,r,z)$ where $z$ is twice the full central sum. This has horizontal count exactly $\mathcal C_d(f)$, including the average over the conserved coordinate $q$. Only this paragraph's single-pivot notation is used for the next construction.

Draw $q$ uniformly. At this $q$ draw the pullback (5) of paired centres with source $P_k$. Let $p_i$ be the pulled-back value at source vertex $i$. For **each** edge mark its endpoint of lower value for deletion, breaking ties in a fixed order. The indicator $U$ on the unmarked vertices is independent. With $i$ independent uniform on the source, let $Y=(q,r,z)$ be its target image. This is uniform. Set $u(Y)=\Pr(U(i)=1\mid Y)$. By summing the charge for each removed vertex at least once,
$$
     \mathbb E p(Y)^2(1-u(Y))
          \le |P_k|^{-1}\sum_{ab\in E(P_k)}\mathbb E(p_a p_b)
          = D_k\mathcal C_d(f)/2 .                                 \tag{2}
$$
Here $|P_k|$ denotes the vertex count. Thus $\mathbb E f(1-u)\le\sqrt{D_k\mathcal C_d(f)/2}$. Counting a vertex many times on the right causes no problem, and the denominator is the full vertex count.

We claim $J_j(u)\le S_{j,k}(m)$ on the target, averaging also over $q$. Indeed condition on the random map and the source low vertex. These data determine the target low vertex $v=(q,r,\bar z)$. The target fibre variable in a chosen section is
$$
                            t=b+D t_0,
$$
where $D:H_k\to 3Z$ is the induced map, $b$ is the offset and $t_0$ is uniform on the source fibre. Let $U_0$ be the surviving function of $t_0$ at this source low vertex. Conditional on $v$, the Fourier coefficient of $u$ at $\xi$ is exactly
$$
              \mathbb E\big[\overline{\xi(b)}\,
                                  \widehat U_0(D^*\xi)\mid v\big] . \tag{3}
$$
For $j=2$ only the trivial coefficient is used, so Jensen suffices. For $j=3$ different target characters may pull back to the same character. Condition also on all data except $b$ and $t_0$ in the construction of the map, keeping the source low vertex fixed and leaving the central translate uniform over its residue. Then $b$ is uniform on $3Z$, and **the surviving function may depend on $b$**. For one fixed source character $\eta$, the inner averages in (3) at $\xi$ satisfying $D^*\xi=\eta$ are distinct Fourier coefficients of the single function $b\mapsto\widehat U_0(\eta)$. Hence the sum of their absolute cubes is at most
$$
               \left(\mathbb E_b|\widehat U_0(\eta)|^2\right)^{3/2}
                        \le \mathbb E_b|\widehat U_0(\eta)|^3
$$
by Parseval and the power mean inequality. Sum in $\eta$ and apply convexity to the remaining conditioning in (3). This proves the claim without requiring surjectivity of the centre map or independence of the deletion decisions from the translate.

Use one such $u_d$ for each pivot. By (2) and the union bound the left side in (1) is at most the sum of the stated losses plus $\mathbb E\prod_d u_d$. Conditional on a common projected cell and residue, use the affine relations of [paired centres §2](paired-centres.md). For $j=2$ we have the product of means, bounded by the mean square averaged over the two pivots. For $j=3$ apply [three centres (5)](three-centres.md), valid also for fractional functions. In both cases each target contribution is at most $S_{j,k}$. This proves (1).

For monotonicity, embed the source by coordinate inclusion into a larger dimension with a uniform left translation, and pull back an independent target set. It is already independent, so omit the deletions and use its actual indicator as $U$. Its conditional survival function is the target indicator. The proof of (3) applies verbatim. To compare with scarce indicators on growing free models, use their actual pullbacks, deleting endpoints of occupied edges only. The resulting $u$ differs from the target indicator in $L^1$ by at most $D_k\epsilon/2$ at target horizontal count $\epsilon$, by (2). The $J_j$ are continuous uniformly in dimension in this metric on $[0,1]$ inputs. For $J_3$ telescope three factors in the absolute cube and use Cauchy and Parseval to bound the difference by $3\|u-f_{\rm target}\|_2$. Send the target dimension to infinity at fixed $k$, then $k\to\infty$. Conversely the nonprimitive mass tends to zero, proving the vanishing characterization.

## 3. Separating a nonternary component

Let $m=3^lD$ with $l\ge1$, $D>1$ coprime to six. Write
$$
          a=\chi_{3,l},\qquad L=L_{3^l},\qquad b=\Lambda_D,
                 \qquad c=b^{j/2}.
$$
We obtain
$$
 S_j(m)\ \le\ \max_{0\le t\le1}
      \min\big\{a+(c^2-a)t,\ L+2(c-a)_+t\big\}.                    \tag{4}
$$
In particular $S_2(m)=L$ if $b\le a$, since one may lift from the ternary factor. For either $j$, if $a>\max(\lambda,b^j)$, this upper bound is strictly below $a$. Indeed at $t>0$ the first entry suffices, and at $t=0$ the second is $L<a$ by [ternary descent](ternary-descent.md). Compactness gives strict loss. One may replace $L$ on the right by $B_\lambda(a)$ for this conclusion.

We prove (4). The CRT decomposition gives the product of the ternary horizontal walk $M$ and the remaining horizontal walk $N$. Use a sequence of independent indicators $F$ maximizing $J_j$. Its full product count tends to zero. Write $X,Y,W$ for the split in [mixed pivots §3](mixed-pivots.md) applied directly to $F$, so $F=X+Y,\ 0\le X\le W,\ 0\le Y\le1-W$. We have
$$
 \mathbb E X\le a\mathbb E W+o(1),\qquad
 e_M(X)+2\langle MX,1-W\rangle+e_N(Y)+2\langle NY,W\rangle=o(1).
                                                                    \tag{5}
$$
This follows by [soft products (2)](soft-products.md) on the first slices and the two-degree comparison there. The slices use the full walks, including the negligible nonprimitive steps. Write $P$ for the nonternary centre. At each full ternary point and nonternary row, let $Q$ denote averaging over cosets of a subgroup of $P$ cut out by a bounded number of characters. The subgroup can depend on these data. The relative bound of [mixed pivots (4) and §5](mixed-pivots.md) gives
$$
                        \mathbb E(QY-b(1-QW))_+=o(1).              \tag{6}
$$
For clarity, on each nonternary slice augment $Y$ by $WO$ with $O$ any translate of the near-maximal independent indicator on that walk. The second charge in (5) bounds the added cost along with $e_N(O)$. Use the relative coset cap on the positive excess event in (6) and average the translates, for which the pointwise mean of $O$ tends to $b$. The horizontal walk used here is precisely the one in mixed pivots §5 with no conserved coordinate needed.

Let $v$ consist of both rows and the ternary residue. For $j=3$ take all Fourier coefficients above a fixed $\epsilon$ in magnitude on the entire fibre $3Z_{\rm ternary}\times P$ of $F$ at each $v$. Use their $P$ restrictions, at most $\epsilon^{-2}$ characters, in $Q$, using the **same** subgroup over all ternary lifts of that $v$. Thus $QF$ retains every such coefficient and all discarded absolute cubes together cost at most $\epsilon$ by Parseval. For $j=2$ take $Q$ to average over $P$. With $x=\mathbb E(X\mid v)$ and $w=\mathbb E(W\mid v)$, we get
$$
 \begin{split}
 J_j(F)&\le \mathbb E\big(\mathbb E[(QF)^{j/2}\mid v]\big)^2+\epsilon\\
       &\le \mathbb E(x+c(1-w))^2+\epsilon+o(1).                    \tag{7}
 \end{split}
$$
For the first line at $j=3$ use the finite Fourier inequality $\|\widehat g\|_{\ell^3}\le\|g\|_{L^{3/2}}$ on the fibre, by interpolation of the triangle and Parseval bounds. For the second line replace $QY$ from above by $b(1-QW)$, with average error $o(1)$ by (6) and bounded Lipschitz constants. Apply convexity of the power to the combination of $1,b,0$ with weights $QX,1-QW,QW-QX$, then average over the fibre. All limits at fixed $\epsilon$ precede sending it to zero.

First bound the square in (7) by $x+c^2(1-w)$ by convexity. Equation (5) gives the first term of (4) with $t=\mathbb E(1-w)$. For the other term augment $X$ on every ternary slice by $(1-W)O'$ where $O'$ is a translate of a maximizing ternary primitive independent indicator for **ordinary density**. Its mean tends to $a$. The ternary count averaged on slices is $o(1)$ uniformly in the translate by (5). By §2 for $j=2$ the squared fibre moment averaged on slices is at most $L+o(1)$, by selection or by (3) with the deletion bound. Now average first over translates and the nonternary centre inside the square, using Jensen. This gives
$$
                       \mathbb E(x+a(1-w))^2\le L+o(1).
$$
Both quantities being squared are in $[0,1]$. Increasing $a$ to $c$ costs at most $2(c-a)_+t$, proving (4).

## 4. A finite certificate of strict loss for four actual positions

Use the unrefined four-mark assumptions at $j$ pivots of [mixed four](mixed-four.md) and let $\sigma=\max(a,b^j)$. In the pure ternary case set $b=0$ and use the single-pivot relative cap at $a$. By [horizontal factorization §1](../horizontal-factorization.md), $\mathcal C_d(f)\le2(\sigma-\mathbb E f)+o(1)$ at every tested pivot. Apply (1) at fixed $k$. With $s=(\sigma-S_{j,k}(m))_+$ this proves
$$
 \boxed{\quad
     \Delta_j(m)\le \sigma-
       \left(\frac{2s}{\sqrt{j^2D_k+4s}+j\sqrt{D_k}}\right)^2 .
       \quad}                                                       \tag{8}
$$
Indeed any limiting deficit $y\ge0$ satisfies $y+j\sqrt{D_k y}\ge s$. This is a quantitative implication given **one** finite upper bound smaller than $\sigma$. Such a $k$ exists whenever $a>\max(\lambda,b^j)$ by (4), or in the pure case by $S_3\le S_2=L<a$. Neither the dimension required nor the size of the difference from the unknown $\sigma$ is made effective here. A concentration or coverage conclusion for arbitrary finite type rules would require a replacement for the linear crossed loss at those rules.

## 5. Checks and subsequent results

[Checker](check_finite_crossed_loss.py), seed 11571168. It checked the conditional Fourier formula with arbitrary dependence on the translate in 480 tests. The absolute cube bound was strict in 476. Omitting the offset character in (3) broke the inequality in 155. It also checked 2,160 exact graph deletion charges and 15,379 rational points of the two allocation estimates. The degree enters only through the averaged edge count in (2).

The subsequent [paired four](paired-four.md) gives a stronger result than (8) for two pivots under additional analytic inputs. At three one can now take the better relative bound as described in [three centres §4](three-centres.md). The finite estimates on the crossed probabilities in (1) require neither transfer.
