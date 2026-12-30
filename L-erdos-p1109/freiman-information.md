# Information and the dimension of exact additive coordinates

> **Later status.** [Sharp Freiman information](sharp-freiman-information.md) and the [linear error, (13)](power-freiman-information.md) improve the coefficient in (2). The scalar moment and integer width arguments below are inputs to the newer proofs.

Local proof, 2026-12-27. This is a growing-dimensional consequence of the optimizing four-variable law in [Gaussian endpoints](gaussian-endpoints.md). The arguments here are finite inequalities with explicit asymptotic constants. No multivariate normal approximation in growing dimension is assumed.

## 1. The setting and the bounds

Let $B$ be the positive support of a nonnegative maximizer $f$ for the additive energy on a finite set of integers $A$, with
$$
 \sum f^r=1,\quad \beta>0,\quad r=4/(3-\beta),\quad
 \alpha=1/r,\quad \delta=r-1,\qquad
 \mathcal C=\sum_{x_1+x_2=x_3+x_4}\prod_i f(x_i).
$$
We take $\beta\to0$. Use $\mu=f^r$ and the law $\Pi(\mathbf x)=\mathcal C^{-1}\prod_i f(x_i)$ on compatible tuples. By the one-atom variation and Fourier Hölder in [§2 there](gaussian-endpoints.md), every marginal is $\mu$, and
$$
 \mathbb E_\Pi \prod_{i=1}^4 h_i(X_i)
 \le\prod_{i=1}^4(\mathbb E_\mu h_i^r)^{1/r}\quad(h_i\ge0). \tag{1}
$$
Call $V:B\to\mathbb R$ additive on quadruples if it preserves every sum equality on $B$ (a real Freiman homomorphism of order two). We take the dimension of the space of these functions modulo constants. All entropies use natural logarithms. Write
$$
 D=3H(\mu)-H(\Pi)=\beta H(\mu)-\log\mathcal C.
$$
The second equality follows by expanding the four factors of $\Pi$. The first expression is the relative entropy of $(X_1,X_2,X_3)$ against $\mu^{\otimes 3}$, since these three determine $X_4$.

For any $d\to\infty$ independent real additive coordinates modulo constants, if $\beta\log d=O(1)$ then
$$
 \boxed{ D\ge
 \left(\frac29\exp\left(-\frac{2\beta\log d}{3\log3}\right)-o(1)\right)d. }\tag{2}
$$
The estimate also applies to a chosen subspace when the full dimension is larger. Separately, every nonconstant **integer** additive coordinate $W$ satisfies
$$
 \boxed{ H_\mu(W)\ge c_*/\beta-o(1),\qquad
  \operatorname{sd}_\mu(W)\gg \exp(c_*/\beta),\qquad
 c_*=\log(3\sqrt3/4). }\tag{3}
$$
The error in the entropy lower bound tends to zero absolutely. These estimates are about the optimizing support, which can differ from $A$.

## 2. A scalar moment bound uniform in direction

Let $Z$ be any centred, variance-one real additive coordinate under $\mu$. The same variable on slot $i$ is $Z_i$. Put $p_t=\Pr_\mu(|Z|\ge t)$.

For $M_Z(t)=\mathbb E e^{tZ}$ put $\Phi(t)=\max(\log M_Z(t),\log M_Z(-t))$. The exact identity
$$
 Z_1=\frac{1}{r}Z_1+\frac{\delta}{r}(-Z_2+Z_3+Z_4)
$$
allows (1) with four exponentials. Moving the first factor to the left gives
$$
 \Phi(t)\le(3/\delta)\Phi(\delta t). \tag{4}
$$

If $|Z_1|\ge t$ then either another absolute value exceeds $5t/12$, or **all three** other absolute values are at least $t/6$. Indeed if one is smaller than $t/6$ and both others at most $5t/12$ the sum of absolute values is below $t$. Thus
$$
 p_t\le 3 p_t^{1/r}p_{5t/12}^{1/r}+p_t^{1/r}p_{t/6}^{3/r}.
$$
Isolating the larger right-hand term gives
$$
 p_t\le C\max(p_{5t/12}^{1/\delta},p_{t/6}^{3/\delta}).
$$
For all sufficiently small $\beta$, both $(1/\delta)(5/12)^{1.05}$ and $(3/\delta)(1/6)^{1.05}$ exceed one by a fixed amount. With a large enough absolute starting point, Chebyshev and induction give
$$
 p_t\le C_0\exp(-c_0 t^{1.05}) .
$$
For detail, fix a large $K$ so the logarithm of $C$ is smaller than $K$ times either excess. Choose $t_0$ so $2\log t_0\ge K6^{1.05}$. The bound $p_t\le\exp(-K(t/t_0)^{1.05})$ holds on $[t_0,6t_0]$ by Chebyshev and then by the recurrence on successive intervals with endpoint ratio $12/5$. This proves the claimed uniformity, including $\mathbb E |Z|^4\ll1$ and $\Phi(t)\le t^2/2+O(|t|^3)$ for $|t|\le1$.

Iterate (4) down to $\delta^j t\le 1/\log d$ with the smallest such $j\ge0$. For $0\le t\le\sqrt d\log d$,
$$
 \Phi(t)\le (1+o(1))\frac{t^2}{2}(3\delta)^j
 \le (1+o(1))\frac{t^2}{2}
       \exp\left(\frac{2\beta\log d}{3\log3}\right). \tag{5}
$$
Indeed $j\le(\tfrac12\log d+2\log\log d)/\log(1/\delta)+1$, $\log(3\delta)=4\beta/3+O(\beta^2)$ and $\beta\log d$ is bounded. The error is uniform over all centred variance-one coordinates.

## 3. Paying for the coordinates with the same triple of vertices

Whiten the chosen $d$ coordinates in $L^2(\mu)$, obtaining a vector $Y$ of mean zero and covariance $I_d$. This uses independence modulo constants. Denote by $Y_i$ the vector in slot $i$. For a unit vector $v$ apply (1) to two slots with $h_i=1+t\,v\cdot Y$ and $h_j=1\pm t\,v\cdot Y$. Taking $t\to0$ for the individual finite problem gives
$$
 |\mathbb E (v\cdot Y_i)(v\cdot Y_j)|\le r-1=\delta .
$$
In a fixed direction, let $a$ be this signed covariance for slots $1,2$ and $b$ for slots $1,3$. Symmetry and the additive identity imply $1+a=2b$. Hence $-\delta\le a\le2\delta-1$ and $a=-1/3+O(\beta)$ uniformly. The two predictors
$$
 U_2=-Y_1/3,\qquad U_3=(Y_1+Y_2)/2
$$
satisfy
$$
 \begin{aligned}
 \mathbb E\langle U_2,Y_2\rangle &=(1/9+O(\beta))d,
 & \mathbb E|U_2|^2&=d/9,\\
 \mathbb E\langle U_3,Y_3\rangle&=\mathbb E|U_3|^2
  =(1/3+O(\beta))d .
 \end{aligned}
$$
The second line also follows from $\mathbb E(Y_3\mid X_1,X_2)=U_3$ by exchangeability of the last two slots. Truncate each predictor to zero outside $|U_i|\le\sqrt d\log d$. All the displayed expectations change by $o(d)$, since the scalar fourth moment bound implies $\mathbb E|Y_i|^4+\mathbb E|U_i|^4\ll d^2$ by Cauchy–Schwarz.

Let $K=(1+o(1))\exp(2\beta\log d/(3\log3))\ge1$ be the uniform coefficient in (5). By the relative entropy chain rule, $D$ is the sum, for $i=2,3$, of the mean divergence of $X_i$ conditioned on $X_1,\ldots,X_{i-1}$ from $\mu$. For each conditioning use the test $x\mapsto \langle U_i,Y(x)\rangle/K$ with the truncated predictors. Relative entropy bounds the conditional expectation of the test minus the log moment under $\mu$, by nonnegativity of divergence from the exponentially tilted measure. The log moment is at most $|U_i|^2/(2K)$ by (5). Thus
$$
 D\ge \frac1K\sum_{i=2,3}
       \left(\mathbb E\langle U_i,Y_i\rangle-\tfrac12\mathbb E|U_i|^2\right)
 \ge \left(\frac{2}{9K}-o(1)\right)d .
$$
This proves (2). The bound uses the joint law of three actual endpoints. Pairwise covariance alone without the uniform moment bound would not justify the entropy cost.

## 4. Every nonconstant integer coordinate has large width

Let $\eta$ be the law of $W$, and let $m$ be its maximum point mass. For any one atom of mass $t$, the equation implies that if three slots lie there, so does the fourth. By (1), counting slots,
$$
 4t\le 2+2t^{4/r}.
$$
As $4/r\to3$, the strictly convex function $1+t^{4/r}-2t$ is negative at $t=7/10$ and zero at one. Thus $m<7/10$ when $W$ is nonconstant.

We need an elementary strict three-input inequality. For every integer $b$ and every probability $\eta$ of finite support in $\mathbb Z$ with maximum atom at most $7/10$,
$$
 \sum_{b+x=y+z}(\eta(x)\eta(y)\eta(z))^{2/3}\le1-c_0 \tag{6}
$$
for an absolute $c_0>0$. On this equation the three products of the pairs of masses are probabilities, since any pair determines the third. The sum is the integral of their geometric mean. If it tended to one, Hölder applied to two of the probabilities via their square-root affinity and the remaining probability with weights $2/3,1/3$ would force that affinity to tend to one. Thus all three would be pairwise $o(1)$ apart in total variation, by Cauchy–Schwarz on the difference of the square roots times their sum. Comparing $\eta(x)\eta(y)$ with $\eta(x)\eta(z)$, we get
$$
 \mathbb E_{x\sim\eta}\mathrm{TV}(\eta,R_{b+x}\eta)=o(1),
$$
where $R_s$ is reflection about $s/2$. Consequently for two independent $x,x'$ the expected distance from $\eta$ to its translate by $x-x'$ is $o(1)$, by the triangle inequality and composition of the reflections. This is impossible. Let $l,h$ be the least integers where the distribution function reaches $1/10,9/10$ respectively. Then $h>l$ and $(l,h]$ has mass at least $1/10$, since the mass up to $l$ is at most $8/10$. With probability at least $1/100$ we have $x\ge h$ and $x'\le l$. Translation by $x-x'$ changes the distribution function at $h$ by at least $1/10$. This proves (6).

Apply (1) with four atom indicators and sum over compatible tuples with $W_1$ fixed at a largest atom $b$. Since $\alpha>2/3$ for small $\beta$,
$$
 m\le m^\alpha\sum_{b+x=y+z}(\eta(x)\eta(y)\eta(z))^\alpha
 \le (1-c_0)m^{4\alpha-2}.
$$
In particular $m^\beta\le1-c_0$. The discrete energy $E_*=\mathcal E_{\mathbb Z}(\eta^{3/4})$ is at most $\kappa+O(m^{3/4})$, $\kappa=4/(3\sqrt3)$, by [the sharp comparison](sharp-slicing.md) applied modulo a prime larger than twice the diameter plus twice the support size, with singleton fibres. There is no wrap of the sum equation.

Let $\Pi_W$ be the pushforward of the quadruple law. It is pointwise at most $\prod_i\eta(w_i)^\alpha$ by (1). Hence $H(\Pi_W)\ge4\alpha H(\eta)$. On the other hand, comparison with the probability proportional to $\prod_i\eta(w_i)^{3/4}$ on the equation gives
$$
 H(\Pi_W)\le 3H(\eta)+\log E_* .
$$
Thus $\beta H(\eta)\ge-\log E_*\ge c_*-O(\exp(-c_1/\beta))$ for some absolute $c_1>0$. Finally
$$
 H(\eta)\le\frac12\log(2\pi e(\operatorname{Var}_\mu W+1/12)).
$$
Indeed adding independent uniform noise on $[-1/2,1/2]$ gives a density of this variance whose differential entropy is $H(\eta)$, and comparison with the Gaussian of the same variance gives the bound. This proves (3). In particular all nonconstant integer linear combinations, with no bound on their coefficients, obey the same width floor.

## 5. A consequence at general high energy

For a sequence of sets of size $M\to\infty$ with $E(A)=M^3/K$ and $\log K=O(\log M/\log\log M)$, one can take $\beta=C\log(2K)/\log M$ for any fixed $C>1$. The constant test gives $\log\mathcal C\ge\beta\log M-\log K$. Thus $D\le\log K$, and ordinary Young gives $\mathcal C\le|B|^\beta$. Consequently
$$
 |B|\ge M^{1-1/C},\qquad \dim_{\rm Freiman}(B)\ll_C 1+\log K ,
$$
where the implicit constant may also depend on the bound for $\log K\log\log M/\log M$. For the dimension, take a subspace of dimension a sufficiently large constant times $1+\log K$ if available and apply (2) when $\log K$ is unbounded. If $\log K$ stays bounded, an unbounded dimension would allow a subspace of dimension tending to infinity so slowly that $\beta\log d\to0$, also impossible. The scale bound for every nonconstant integer coordinate follows from (3).

This concerns sets with high additive energy. The dimension is the rank of the full space of real additive coordinates modulo constants on a subset. The argument does not assert that a specified low-rank projection is injective.
