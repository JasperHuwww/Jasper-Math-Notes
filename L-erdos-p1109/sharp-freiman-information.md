# A sharp asymptotic information cost for additive coordinates

> **Later status.** [Power error, §§4–6](power-freiman-information.md) gives a quantitative strengthening with error $O(\beta d)$ in the information cost.

Local proof draft. The main new ingredient is the recoverability argument of §3, proposed by the independent collaboration thread after both sessions considered Gaussian smoothing of the four slots on their equation. We supply the finite-dimensional entropy comparisons, the derivatives and the passage to the rank bound. No quantitative stability theorem for a growing-dimensional functional inequality is assumed.

## 1. Statement

Consider a finite space with a law $\mu$ and a joint law $\Pi$ of $(X_1,\ldots,X_4)$ with all four marginals $\mu$. Suppose, for $\beta>0$ tending to zero, $r=4/(3-\beta)$ and all nonnegative functions,
$$
 \mathbb E_\Pi \prod_i f_i(X_i)
 \le \prod_i\left(\mathbb E_\mu f_i^r\right)^{1/r}. \tag{1}
$$
This holds on the positive support of the optimizing laws of [Freiman information](freiman-information.md), in any finite subset of any integer lattice. Suppose $W$ consists of $d$ linearly independent real coordinates modulo constants satisfying
$$
 W(X_1)+W(X_2)=W(X_3)+W(X_4)\quad\Pi\text{-almost surely}.
$$
If $d\to\infty$ and $\beta\log d=O(1)$, then
$$
 \boxed{\quad 3H(\mu)-H_\Pi(X_1,X_2,X_3)
       \ \ge\ (c_*-o(1))d,\qquad c_*=\log(3\sqrt3/4).\quad} \tag{2}
$$
For the integer additive equation the fourth slot is fixed by the first three, so the left side equals $\beta H(\mu)-F$ at an optimizer with log optimum $F$. This improves the coefficient in [the earlier bound, (2)](freiman-information.md). The coefficient is the Gaussian value. The statement concerns the lower bound and does not assert attainability by a sequence of sets with squarefree sums.

We work after centring and whitening, so $\mathbb E W=0$ and $\mathbb E WW^\top=I_d$. Write $e=(1,1,-1,-1)^\top$ and $P=I_4-ee^\top/4$. The matching Gaussian quartet has covariance $(4/3)P\otimes I_d$. Write $R$ for the leading three-by-three block of $(4/3)P$, with eigenvalues $1/3,4/3,4/3$. Thus $-\tfrac12\log\det R=c_*$.

## 2. Preliminary estimates

**Information form of (1).** For any observation $T$ of the four variables, with arbitrary randomization,
$$
 I(\mathbf X;T)\ge r^{-1}\sum_{i=1}^4 I(X_i;T). \tag{3}
$$
For a conditional law $\nu$ of $\mathbf X$ given $T$, use $f_i=(d\nu_i/d\mu)^{1/r}$ in (1). The expected log of their product under $\nu$ is at most $D_{\rm KL}(\nu\Vert\Pi)$ by the log variational inequality, since the $\Pi$ expectation of the product is at most one. Integrate over $T$. Vanishing densities can be treated by restriction to the support of $\nu$ or a positive approximation.

**Correlations.** For any two different slots and centred real functions $f,g$ of variance one we have $|\mathbb E f(X_i)g(X_j)|\le r-1$ by testing $1+u f$ and $1\pm u g$ in (1) at small $u$. This also bounds the expected inner product for centred vectors in the two slots by $(r-1)$ times the product of their root mean squares, by summing in orthonormal coordinates. For every scalar unit direction of $W$, put $w_i=\langle v,W(X_i)\rangle$. Since $\sum_j e_j w_j=0$, for each $i$,
$$
 \sum_{j\ne i} e_i e_j \mathbb E w_i w_j=-1.
$$
Each summand is bounded below by $-(r-1)=-1/3-O(\beta)$, so each equals $-1/3+O(\beta)$. Only the same-direction covariances will be used in the determinant estimate.

**Moment bounds.** For each fixed $C$ there is $K<\infty$ depending only on $C$ and the bound on $\beta\log d$, such that
$$
 \log\mathbb E e^{\langle u,W\rangle}\le K|u|^2
       \quad(|u|\le C\sqrt d\log d),\qquad
 \sup_{|v|=1}\mathbb E|\langle v,W\rangle|^4\ll1. \tag{4}
$$
This is [the scalar moment argument, §2](freiman-information.md), which uses only (1) and the exact equation. Briefly for $\delta=r-1$, $\Phi(t)=\max_\pm\log\mathbb E e^{\pm t\langle v,W\rangle}$ satisfies $\Phi(t)\le(3/\delta)\Phi(\delta t)$ by the equation and (1). The tail induction in that note gives $\Phi(t)\ll t^2$ for $0\le t\le1$ uniformly. Iterating down to that range costs $(3\delta)^{O(\log d)}=O(1)$ in the quadratic coefficient. In particular $\mathbb E|W|^4\ll d^2$.

## 3. An approximately additive vector recoverable through noise

Here is a separate lemma. Suppose $b=b(X)\in\mathbb R^d$ is centred, satisfies (4) with possibly different fixed constants, and
$$
 \mathbb E_\Pi|\textstyle\sum_i e_i b(X_i)|^2=o(d).
$$
Suppose also there is an observation $U$ of a single vertex and an estimator $g(U)$ with
$$
 I(X;U)\le C_0 d,\qquad \mathbb E|b(X)-g(U)|^2=o(d) .
$$
Then $\mathbb E|b|^2=o(d)$. Neither injectivity of $W$ nor linearity of the estimator is required.

Let $G$ denote a standard $d$-dimensional Gaussian independent of everything else, and put $J(\epsilon)=I(X;b(X)+\epsilon G)$. For every fixed $\epsilon>0$,
$$
 J(\epsilon)\le C_0 d+\frac{\mathbb E|b-g(U)|^2}{2\epsilon^2}
       = C_0 d+o_\epsilon(d). \tag{5}
$$
Use the chain rule with $U$ and compare the conditional noisy observation with the Gaussian of mean $g(U)$ and covariance $\epsilon^2 I_d$. The leading constant in (5) is **independent of $\epsilon$**.

Let $(G_1,\ldots,G_4)$ be the matching Gaussian quartet independent of the four vertices. Set $T=(b(X_i)+\epsilon G_i)_{1\le i\le3}$. Its linear combination with coefficients $1,1,-1$ is $b(X_4)+E+\epsilon G_4$, where $\mathbb E|E|^2=o(d)$. It gives
$$
 I(X_4;T)\ge J(\epsilon)-o_\epsilon(d).
$$
Indeed the conditional differential entropy of this combination given $X_4$ is at most $h(\epsilon G)+\mathbb E|E|^2/(2\epsilon^2)$ by the Gaussian reference bound. Its marginal entropy differs from $h(b(X_4)+\epsilon G)$ by $o_\epsilon(d)$. To see this interpolate the centres by $b(X_4)+vE$, $0\le v\le1$. For the resulting density $f_v$ of $Z_v=b(X_4)+vE+\epsilon G_4$,
$$
 \frac{d}{dv}h(Z_v)=-\mathbb E\langle E,\nabla\log f_v(Z_v)\rangle,\qquad
 \nabla\log f_v(Z_v)=-\mathbb E[G_4\mid Z_v]/\epsilon .
$$
The identities follow by differentiating the finite Gaussian mixture and integrating by parts. The absolute derivative is bounded by $(\mathbb E|E|^2d)^{1/2}/\epsilon$. At fixed finite dimension and fixed positive noise all operations have Gaussian tails times polynomial bounds, uniformly on the compact interpolation interval.

Each of the first three individual observations already gives $J(\epsilon)$. Apply (3) and then compare to **independent** noises of size $\epsilon/\sqrt3$. Denote the total correlation of the independently noised first three $b$ values at noise size $s$ by $C(s)$, the divergence of their joint law from the product of their marginals. Since $R-I_3/3$ is positive semidefinite we can add independent-of-input Gaussian noise to these three outputs to obtain $T$. Therefore
$$
 (3-\beta)J(\epsilon)-o_\epsilon(d)
 \le I(\mathbf X;T)
 \le 3J(\epsilon/\sqrt3)-C(\epsilon/\sqrt3). \tag{6}
$$
The upper identity before data processing uses conditional independence of the three separate noise channels. Total correlation is nonincreasing under further independent noise. For $0<\epsilon\le1$, (5)–(6) give
$$
 C(1)\le 3(J(\epsilon/\sqrt3)-J(\epsilon))+o_\epsilon(d).
$$
Sum for $\epsilon=3^{-j/2}$, $0\le j<k$, with $k$ fixed. The upper limit of $C(1)/d$ is at most $3C_0/k$. Let $k\to\infty$. Thus $C(1)=o(d)$.

If $\mathbb E|b|^2\ge c d$ along a subsequence, take the inner product of the approximate equation with $b(X_1)$ and use Cauchy. One of the three pairs of slots $1,j$ has absolute expected inner product at least $cd/4$. Any such pair, including $j=4$, has this same order of mutual information after independent unit noises. For precision, the proof of $C(1)=o(d)$ applies with **any omitted slot**, since changing signs and permuting the three free slots preserves the noise eigenvalues and the approximate reconstruction. Thus all pairs have mutual information $o(d)$. For a lower bound take the independently noised pair $A,B$ and use, conditionally on $A$, the linear log test $\theta\langle A,B\rangle$ on $|A|\le\sqrt d\log d$ and zero otherwise. The fourth moments imply the removed cross expectation is $o(d)$. By (4) and the independent Gaussian component, the integrated log moment under the marginal law of $B$ costs $O(\theta^2 d)$ for $|\theta|\le1$. A sufficiently small fixed $\theta$ with the appropriate sign gives a positive constant times $d$ in the variational lower bound for $I(A;B)$. This contradiction proves the lemma.

## 4. Entropy dissipation of the smoothed quartet

Let $\tau>0$ and put $U_i=W(X_i)+\sqrt\tau G_i$ for the matching Gaussian quartet of §3, with $U$ denoting a single slot. Define
$$
 D_\tau=3h(U)-h(U_1,U_2,U_3),\qquad
 J_\tau=I(X;U).
$$
The same comparison (3) gives
$$
 D_\tau=c_*d+3J_\tau-I(\mathbf X;\mathbf U)
 \le c_*d+\beta J_\tau
 \le c_*d+\tfrac{\beta d}2\log(1+1/\tau). \tag{7}
$$
Here the three free slots determine the fourth, and $J_\tau$ is bounded using Gaussian maximum entropy at the actual covariance.

Let $F(U)=\mathbb E|\nabla\log f_U(U)|^2$ be the trace Fisher information, and $\rho_i=\nabla\log f_U(U_i)$. Identify the equation hyperplane isometrically with $\mathbb R^{3d}$, and write $Y=\sqrt{3/4}\,\mathbf U$ in that space. It has isotropic Gaussian noise of variance $\tau$. The linear maps $A_i$ with $A_i Y=U_i$ satisfy $A_iA_i^\top=I_d$, $\sum A_i^\top A_i=(4/3)I_{3d}$ and $\sum e_i A_i=0$. If $\rho_Y$ is the joint score, then $\mathbb E[A_i\rho_Y(Y)\mid U_i]=\rho_i$ by integrating derivatives on the fibres of the orthogonal projection. It follows that
$$
 \tfrac43 F(Y)-4F(U)
   =\sum_i \mathbb E|A_i\rho_Y(Y)-\rho_i|^2
   \ge\tfrac14\mathbb E|\textstyle\sum_i e_i\rho_i|^2 .
$$
Differentiation of each Gaussian mixture in noise variance gives $\partial_\tau f=\tfrac12\Delta f$, hence $\partial_\tau h=\tfrac12 F$ by integration by parts. The entropy of the first three slots differs from $h(Y)$ by a constant independent of $\tau$. Therefore
$$
 -D_\tau'=\tfrac12(F(Y)-3F(U))
       \ge\tfrac3{32}\mathbb E|\textstyle\sum_i e_i\rho_i|^2. \tag{8}
$$
The limit as $\tau\to\infty$ for each fixed problem is $c_*d$, by (7)'s identity and comparison with the pure-noise law on the three free slots, which costs $O_d(1/\tau)$ in conditional KL. Thus $D_\tau\ge c_*d$. All heat differentiations here are away from zero and apply directly to finite mixtures.

Fix any $s>0$. By (7)–(8), some $\tau\in[s,2s]$ for each problem satisfies
$$
 \mathbb E|\textstyle\sum_i e_i\rho_i|^2=O_s(\beta d)=o(d). \tag{9}
$$

## 5. The single-slot score is asymptotically linear

At this $\tau$, condition first on the four vertices. In the Gaussian noise of a slot expand
$$
 \rho(W(X)+\sqrt\tau G)=a(X)+B(X)G+R(X,G)
$$
by orthogonal projection onto constants and linear functions. Here $G$ is standard and the remaining term has only Hermite degrees $\ge2$ in $G$. For two standard Gaussian vectors of cross covariance $\xi I_d$, the degree-$k$ scalar components in the two noises have cross inner product $\xi^k$ times their Gaussian inner product. This follows by comparing coefficients of the product of the generating functions $\exp(u\cdot G-|u|^2/2)$ and $\exp(v\cdot G'-|v|^2/2)$, with expectation $\exp(\xi u\cdot v)$. The Hermite polynomials are complete since orthogonality to all polynomials makes the Gaussian-weighted Laplace transform vanish by its entire series, hence its Fourier transform vanishes.

Here $|\xi|=1/3$ for different slots. The squared signed sum in (9) splits into three nonnegative contributions by degree. For the remainder, conditional cross terms are bounded in absolute value by $1/9$ times the two conditional root mean squares multiplied together. Hence its contribution dominates $(1-3/9)\sum_i\mathbb E|R_i|^2$. The linear contribution is
$$
 \tfrac13\sum_{i<j}\mathbb E\|B(X_i)-B(X_j)\|_{\rm HS}^2
$$
by the signed covariances $e_i e_j\xi=-1/3$. The pair correlation bound in §2 applied to the centred entries bounds this from below by a fixed positive multiple of $\mathbb E\|B(X)-B_0\|_{\rm HS}^2$, $B_0=\mathbb E B(X)$. Thus
$$
 \mathbb E|\rho(U)-a(X)-B_0G|^2=o(d),\qquad
 \mathbb E|\textstyle\sum_i e_i a(X_i)|^2=o(d). \tag{10}
$$
The sign of the coefficient is fixed by $\rho(U)=-\mathbb E[G\mid U]/\sqrt\tau$. In particular $\|B_0\|_{\rm op}\le1/\sqrt\tau$, since $B_0=\mathbb E[\rho(U)G^\top]$.

Put $b(X)=a(X)-B_0 W(X)/\sqrt\tau$. It is centred and approximately additive by (10). It satisfies (4) uniformly for $\tau\in[s,2s]$, since $a(X)$ has subgaussian linear projections by two applications of conditional Jensen to the Gaussian score identity, and $W$ satisfies (4). Use Cauchy–Schwarz on the exponential of the sum. By (10), $\rho(U)-B_0U/\sqrt\tau$ estimates $b(X)$ with squared error $o(d)$, and $J_\tau=O_s(d)$. The lemma in §3 gives $\mathbb E|b|^2=o(d)$. Consequently
$$
 \mathbb E|\rho(U)-B_0 U/\sqrt\tau|^2=o(d).
$$
Since $\mathbb E[\rho(U)U^\top]=-I_d$ and $\operatorname{Cov} U=(1+\tau)I_d$, the best linear prediction of $\rho(U)$ from $U$ is $-U/(1+\tau)$. Hence the relative Fisher information $\mathbb E|\rho(U)+U/(1+\tau)|^2$ is $o(d)$.

## 6. From a good noise scale to (2)

The entropy shortfall of $U$ from the Gaussian with the same covariance is $o(d)$. To see this without a functional inequality as a black box, add independent Gaussian noise of variance $v$ and write $U_v=U+\sqrt v G'$, $a_0=1+\tau$. The new relative score equals
$$
 \nabla\log f_{U_v}(U_v)+U_v/(a_0+v)
 =\frac{a_0}{a_0+v}
   \mathbb E\left[\rho(U)+U/a_0\mid U_v\right].
$$
This follows by differentiating the convolution and by the Gaussian score formula. Thus the relative Fisher information is at most $(a_0/(a_0+v))^2$ times the original one. The entropy shortfall tends to zero as $v\to\infty$ for fixed dimension by comparison with the noise entropy. Its negative derivative is half the relative Fisher information, so its value at zero is at most $a_0/2$ times the original relative Fisher information. This proves
$$
 h(U)=\tfrac d2\log(2\pi e(1+\tau))-o_s(d).
$$

In particular for **every** fixed $u>0$ the divergence of $W+\sqrt u G$ from $N(0,(1+u)I_d)$ is $o_u(d)$. Choose $s=u/2$ and add independent noise of variance $u-\tau$ to both laws, using data processing.

Finally use **independent** Gaussian channels of this variance on $W(X_1),W(X_2),W(X_3)$. Data processing for total correlation gives a lower bound on the left side of (2) by the total correlation of these three outputs. In each of the $d$ scalar directions of the whitened coordinate basis the triple covariance is $R+\tau I_3+O(\beta)$ by §2. Subadditivity across directions and the Gaussian upper bound give
$$
 3H(\mu)-H_\Pi(X_1,X_2,X_3)
 \ge \tfrac d2\log\left(\frac{(1+\tau)^3}{\det(R+\tau I_3)}\right)-o_s(d).
$$
Take the lower limit first with fixed $s>0$ and then let $s\downarrow0$, using $\tau\in[s,2s]$. This proves (2). The scalar moment argument, heat flow on the quartet, and final independent noises play distinct roles. Independent noises in (8) would not preserve the equation.
