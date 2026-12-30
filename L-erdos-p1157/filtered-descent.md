# Unweighted discrepancies by filtering the second sample

**Later result.** [Step transfer](ramsey/step-transfer.md) and [discrepancy products](discrepancy-products.md) now give multiplicity-scale estimates on arbitrary lists satisfying the two tests with $N=o(n^3)$.

**Update.** [Fresh flip](fresh-flip.md) now rules out the joint hypotheses $K_3^Y=o(1)$ and $N=O(n^2)$ at half density. The conditional arguments below are retained for their methods. Statements at arbitrary density or with weaker count hypotheses have separate scope.

[PROOF, provisional hand proof] Assume the half regime, $N=O(n^2)$ and $K_3^Y=o(1)$ as in [rotation weights](rotation-weights.md). The uniform lower tail for the multiplier there makes it possible to use one of the exact comparisons on a second draw. A variant of [tensor descent](tensor-descent.md) allows this draw to carry additional information of small dimension at each fixed symbol. We do not multiply two unbounded approximants.

## 1. Conclusion

Use the full family of triangles $\tau=((a,s,t),(r,b,t),(r,s,c))$ with missing outer pairs. At the root $H=(a,b)$ write
$$
      w_H(p)=g(a,P_b p)\quad(p\in A_b),\qquad
      B_\omega=\{p\in A_b:g(p,c)\ne w_H(p)\}.
$$
Extend $w_H$ by zero. Write $\Pi$ for the entry restriction to $p\in A_{b(\tau)}$ on arrays indexed by $p,\tau$. Put
$$
         \|J\|^2=n^{-4}\sum_{p,\tau}|J(p,\tau)|^2,\qquad
         \mathcal C_\nu(J)^2=n^{-1}\sum_c
               \|J^c/n^{3/2}\|_\nu^2,                              \tag{1}
$$
where $J^c$ has all occurrences at $c$ as columns and all $n$ rows. Each block has at most $n^2$ columns. Here $\nu$ may be the operator or nuclear norm, the latter denoted by $*$. This is the notation of the parallel [two fibres](ramsey/two-fibres.md).

There are arrays $C$ with
$$
       \|w-\Pi C\|=o(1),\qquad
       \mathcal C_*(C)\le n^{o(1)},\qquad
       \max_c \operatorname{rank} C^c\le n^{o(1)},                \tag{2}
$$
where $w(p,\tau)=w_H(p)$. The same holds for the **unweighted** array $1_{B_\omega}(p)$ since on active rows this is $(1-g(p,c)w_H(p))/2$. A sign change on rows at a fixed $c$ preserves both norms. There is also a dual conclusion using $a$ in place of $c$ after parametrizing the test by $z=P_b p$.

In (2) there is no summand of low rank at the root and no restriction on the multiplicity. For any weights $|\theta_\tau|\le1$ and any $i(\tau)\in[n]$ injective given $b,c$, the matrices
$$
   W_b(p,i)=n^{-1}\sum_{\tau:\ b(\tau)=b,\ i(\tau)=i}
                            \theta_\tau 1_{B_\omega}(p)          \tag{3}
$$
are approximable in normalized mean square over $b,p,i$ by rank $n^{o(1)}$ per $b$, uniformly in those choices. In particular this holds for $i=s$ with all weights one, giving the original $W$ of [variable tests §5](variable-tests.md) in place of its minorant. This is a result on the actual discrepancy measure. Full unweighted approximation of $f$ is a separate issue.

## 2. A nearly uniform filter supported on actual cells

For each fixed $0<\epsilon<1$ we can pass to a further subsequence and find a fixed $K\ge1$ and approximable $0\le D\le K F$ with the following property. Outside at most $\epsilon n$ exceptional labels $s$, every set $S$ of the other labels of size at least $\zeta n$ satisfies
$$
                   \left\||S|^{-1}\sum_{s\in S}D_s-1\right\|_2
                                    \le\epsilon+o_\zeta(1) .     \tag{4}
$$
Here $D_s$ denotes a column. This holds for every fixed $\zeta>0$ with the **same** $D,K$ and exceptional set. Only the vanishing error depends on $\zeta$.

Start with $T=FV$ supplied by [rotation weights §1](rotation-weights.md). It is approximable by addition and scalar multiplication, and $0\le T\le F$. Take nested rectangular vertex partitions for $T$ at successive fixed cut tolerances $1/j$ and let $P_j$ be the block means. The numbers of parts are bounded for fixed $j$. For completeness, if the cut discrepancy from the current conditional mean is above $1/j$, refine both sides by the witnessing sets. The squared norm of the mean increases by at least $1/j^2$ by orthogonality. This proves termination at bounded size even when starting from the previous partition. Pass to a subsequence so that $\|P_j\|_2^2$ has a limit $e_j$ at each $j$. Choose $j(n)$ increasing sufficiently slowly that the number of blocks is $n^{o(1)}$ and $\|P_{j(n)}\|_2^2\to e_\infty=\sup_j e_j$. Write $P=P_{j(n)}$.

For any fixed $\eta>0$,
$$
       D=T/(P\vee\eta),\quad Q=P/(P\vee\eta),\qquad
                  \|D-Q\|_{\rm cut}=o(1).                        \tag{5}
$$
Indeed replace the multiplier by $1/(P_j\vee\eta)$ at fixed $j$, costing at most $\eta^{-2}\|P-P_j\|_2$ in $L^1$ since $|T-P|\le1$. The cut contribution for this block multiplier tends to zero by the bounded number of blocks at $j$ and $\|T-P\|_{\rm cut}\to0$. Then let $j$ increase, using $\lim_n\|P-P_j\|_2^2=e_\infty-e_j$. The matrix $D$ is approximable, since the multiplier is a sum of $n^{o(1)}$ bounded rectangle terms and has pointwise bound $1/\eta$.

Choose $\eta$ so small that $\Pr(P<\eta)<\epsilon^3/8$ eventually. To justify this choose $\kappa>0$ with $\Pr(F=1,T<\kappa)<\epsilon^3/100$ eventually. At any fixed $j$, on the union of blocks with $P_j<2\eta$, the mass of $F=1$ is half the area up to $o(1)$ by the cut bound on $F$. It is at most $\epsilon^3/100$ plus $2\eta/\kappa$ times the area by the definition of $P_j$. Use $\eta<\kappa/16$, and then choose $j$ so large that $\Pr(|P-P_j|>\eta)<\epsilon^3/16$ eventually. This proves the claimed choice.

Consequently, deleting at most $\epsilon n$ columns suffices to have $\|1-Q_s\|_2\le\epsilon$ at every remaining column. The cut estimate in (5) gives a vanishing $L^1$ error for all the column means over $S$ from their counterparts for $Q$, uniformly at fixed $\zeta$. Boundedness gives $L^2$ as well. This proves (4), with $K=1/\eta$.

## 3. Descent with an additional index of small dimension

Here is the abstract extension of [tensor descent §§3–5](tensor-descent.md). Take a random root $H$ and a draw $d$ conditional on $H$, with unconditional law $\pi$. The draw has at most $n^B$ possible values for fixed $B$ and a coarse label $c(d)$. Let $U=U(H,d)$ and $Z_d$ be vectors of norm at most one in the same Hilbert space. Assume
$$
 \begin{split}
 &\sup_c \dim\operatorname{span}\{Z_d:c(d)=c\}\le n^{o(1)},\\
 &\sup_{(B_c)}\mathbb E\|B_{c(d)} U\|^2=o(1)                     \tag{6}
 \end{split}
$$
where $B_c$ range over orthogonal projections of rank at most $l=\lfloor n^\alpha\rfloor$ with $\alpha>0$ fixed. For conditionally independent $d,d'$ at the same root, and any fixed $\lambda>0$, the estimate
$$
              \Pr(\langle U,Z_{d'}\rangle<\lambda)
                                      \le\xi+o(1)                \tag{7}
$$
is impossible for sufficiently small fixed $\xi>0$ depending only on $\lambda,B,\alpha$. The projection condition in (6) only uses the coarse label of the first draw.

Use $\mathcal P Y=\mathbb E(Y_d\mid H)$ on arbitrary unit-ball features $Y_d$. At ranks $k$ use the following approximation assertion with error $e$. For every feature $X_d$ of dimension $n^{o(1)}$ **within each coarse label**, there exist coefficients $L(H,d)$ with
$$
       \left\|\mathcal P X-\sum_d\pi(d)L(\cdot,d)X_d\right\|_2
                    \le e,\qquad
       \mathbb E_H\sum_d\pi(d)L(H,d)^2\le k .                     \tag{8}
$$
All assertions may be read sequentially for any such sequence of features. To make dimension bounds uniform one may start at the last step with the constant feature and allow the bound $r\mapsto r^2\sup_c\dim\operatorname{span}(Z|_c)$ at each preceding step. Only a fixed number of steps is used. At $k_0=\lceil n^B\rceil$ the assertion holds with zero error by the projection formula in [tensor descent (6)](tensor-descent.md).

Set $k'=\lceil k/\sqrt l\rceil$. For a feature $Y$ of the permitted dimension $r=n^{o(1)}$ within each label, assume its second moment operator $\Sigma=\sum_d\pi(d)Y_d\otimes Y_d$ has operator norm at most $1/k'$. Let $Q_c$ project onto the span of $Y$ at $c$. Replace the operator $W_c$ in [tensor descent §4](tensor-descent.md) by
$$
       W_c=\sum_e\pi(e)\|Q_c Y_e\|^4 Z_e\otimes Z_e,\qquad
         \operatorname{tr} W_c\le\operatorname{tr}(Q_c\Sigma)
                                         \le r/k'.               \tag{9}
$$
Use the scalar
$$
                 I=\mathbb E\langle U,Z_{d'}\rangle
                                         \langle Y_d,Y_{d'}\rangle^2 .
$$
By (7), $I\ge\lambda\|\mathcal P Y\|_2^4-(1+\lambda)\xi-o(1)$. Project $U$ off the leading $l$ directions of $W_{c(d)}$ at cost $o(1)$ by (6), writing the result $U'$. Apply (8) to $X_e=Z_e\otimes Y_e\otimes Y_e$ against $U'\otimes Y_d\otimes Y_d$. This costs at most $e$ in the notation of (8). Since $|\langle Y_d,Y_e\rangle|\le\|Q_{c(d)}Y_e\|$, the remaining absolute value is at most
$$
       \sqrt{k\mathbb E\langle U',W_{c(d)}U'\rangle}
                     \le\sqrt{kr/(k'l)}=o(1).
$$
This is Cauchy–Schwarz in the coefficients, followed by (9). Thus
$$
          \|\mathcal P Y\|_2\le
          \left(((1+\lambda)\xi+e)/\lambda\right)^{1/4}+o(1).
$$
Project any new feature off the top $k'$ directions of its second moment operator. The residual still has at most the original dimension at each coarse label, and its operator norm condition follows from trace at most one. The displayed estimate for this residual gives (8) at $k'$ with that new error by the same orthonormal expansion as in [tensor descent §3](tensor-descent.md). Starting at $k_0$, stop when $k'=1$, within a fixed number of steps depending on $B,\alpha$. The constant feature has conditional norm one, whereas for sufficiently small fixed $\xi$ the last displayed upper bound is below $1/2$. This proves the assertion.


## 4. One operator bound suffices

For fixed $\alpha>0$ take any $L=\Pi L$ with $\|L\|\le1$ and $\mathcal C_{\rm op}(L)\le n^{-\alpha}$. We claim uniformly
$$
      n^{-3}\sum_\tau |\langle L(\cdot,\tau),w_H\rangle_X|=o(1),  \tag{10}
$$
where the scalar product averages the $n$ rows. Otherwise a positive fraction on the $n^3$ scale has column norm at most a fixed $C\ge1$ and absolute inner product at least a fixed $\delta>0$. This follows by cutting off the upper tail of the column norms using their bounded second moment. Put $U=\pm L(\cdot,\tau)/C$ with sign making the inner product positive. Write $\lambda_0=\delta/C$.

Use §2 with $\epsilon<\lambda_0/8$ sufficiently small that deleting triangles with exceptional $s$ leaves a positive fraction. Indeed each $s$ occurs in at most $n^2$ triangles. Keep dense lists of occurrences at a positive fraction of holes. At each retained hole $H=(a,b)$ take the uniform conditional law on any fixed positive fraction of this list. Each internal $s$ occurs at most once there. Use the symbol $c$ as coarse label and $d=\tau$ as full draw. First define
$$
                        \widetilde Z_d=K^{-1} D_s g_c .
$$
Here products are entrywise. By [reverse words (6)](reverse-words.md), $g(p,c)=w_H(p)$ on $p\in A_b$ whenever $F(p,s)=1$, except on $o(n^4)$ records. This is precisely where $D_s$ may be nonzero. Therefore on the active rows the conditional mean of $\widetilde Z_d$ differs from $w_H/K$ by at most $\epsilon/K+o(1)$ in normalized $L^2$, averaged over any fixed positive fraction of retained holes. Indeed (4) applies on every selected list and the comparison exceptions have vanishing mean since the law on occurrences has atoms $O(n^{-3})$. With $K$ fixed, this comparison does not require the loss in (4) to depend on the fraction chosen.

Let $E_0$ be the column space of a rank $n^{o(1)}$ approximant of $D$. Define $Z_d$ by orthogonally projecting $\widetilde Z_d$ onto $\operatorname{diag}(g_c)E_0$. This gives the first property of (6), and costs $o(1)$ in mean squared norm for every selected law by the $O(1/n)$ atoms on $s$. This handles unbounded entries of the approximant without performing any further entrywise multiplication on it.

On any such lists and any fixed positive fraction of holes, two independent draws now satisfy
$$
        \mathbb E\langle U,Z_{d'}\rangle
                  \ge (\lambda_0-\epsilon)/K-o(1).
$$
Here $U$ is supported on active rows, has norm at most one, and has inner product with $w_H$ at least $\lambda_0$ on every draw. At each hole select a constant fraction by the simultaneous covariance selection of [tensor descent §2](tensor-descent.md) applied to $U,Z_d$, with fixed variance tolerance as small as needed. Apart from a vanishing fraction of holes the conditional mixed mean is then at least $\lambda_0/(2K)$, by the bound on every fixed positive fraction of holes. The conditional variance is at most twice the covariance tolerance. This supplies (7) for $\lambda=\lambda_0/(4K)$ and arbitrarily small fixed $\xi>0$. The filter was fixed before choosing this tolerance.

For the other condition in (6), any projections of ranks at most $l=\lfloor n^\alpha\rfloor$ give
$$
       \mathbb E\|B_c U\|_2^2
             \ \le\ O_\xi(1)n^{-4}\sum_c\|B_c L^c\|_{\rm Frob}^2
             \ \le\ O_\xi(1)l\,\mathcal C_{\rm op}(L)^2=o(1).
$$
The Frobenius norm inside the sum is unnormalized. We used the occurrence atom bound. This contradicts §3 with $B=3$, proving (10). In particular no estimate on the norm of the matrix formed by the occurrences at a fixed root is needed. The assertion allows $L$ to depend arbitrarily on the full triangle.

## 5. Duality and projections

For completeness the duality step is the one-constraint version of [two fibres §3](ramsey/two-fibres.md). In the normalized pairing the dual of $\mathcal C_{\rm op}$ is $\mathcal C_*$ by block singular-value duality and Cauchy–Schwarz. On the active subspace the support function of the convex hull of
$$
       \{\Pi J:\|J\|\le1\}, \qquad
       \{\Pi C:\mathcal C_*(C)\le n^\alpha\}
$$
is $\max(\|L\|,n^\alpha\mathcal C_{\rm op}(L))$. By (10) the vector $w$ is in $\epsilon_n$ times this hull for some $\epsilon_n=o(1)$, by separation. Thus $w$ differs from $\Pi C$ in norm by at most $\epsilon_n$ with $\mathcal C_*(C)\le\epsilon_n n^\alpha$. Truncating each block of $C$ at $\lceil n^{2\alpha}\rceil$ costs at most $\epsilon_n$ in norm before applying $\Pi$. Let $\alpha$ decrease sufficiently slowly to prove (2).

To get (3), write $C$ for the approximating array for the discrepancy indicator. The averaging in (3) is contractive in the stated normalized norms by Cauchy–Schwarz and the bound of $n$ occurrences per $b,i$. At a fixed $b$ the image of $\Pi C$ is an average over $c$ of the blocks $C^{bc}$ restricted to $A_b$, with column permutations, signed contractions and zero padding. Its squared nuclear norm after division by $n$, averaged over $b$, is at most
$$
       n^{-4}\sum_{b,c}\|C^{bc}\|_*^2
              \le n^{-4}\sum_c\|C^c\|_*^2=\mathcal C_*(C)^2 .
$$
For the inequality write a singular expansion of $C^c$ and apply the triangle inequality in $\ell^2(b)$ to the norms of the restrictions of each right singular vector. Truncation at a sufficiently large subpolynomial rank proves (3). These estimates are uniform since the same $C$ works in all projections. Averaging over $b$ preserves approximability, as in [variable tests §6](variable-tests.md).

This also allows relabelling by $a$ after **first** averaging over the representations of each fixed $a,b,c$ with conditional weights of absolute sum at most one. For the unaveraged count an injectivity or bounded-load hypothesis is needed, since $m(a,b,c)$ may be large.

