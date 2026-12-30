# A power error for the additive information bound

Local proof draft. The independent collaboration thread proposed the conditional heat-flow estimate, a fixed number of noise scales, and the change of Gaussian reference channel in §4. This strengthens [the logarithmic rate](quantitative-freiman-information.md), using [the sharp information proof](sharp-freiman-information.md) directly. We retain that logarithmic argument as a separate route.

## 1. Statement and choice of scale

Under the hypotheses of [sharp Freiman information, §1](sharp-freiman-information.md), assume also $\log d\gg 1/\beta$. Then
$$
 \boxed{\quad 3H(\mu)-H_\Pi(X_1,X_2,X_3)
       \ge(c_*-O(\beta^{1/3}))d .\quad} \tag{1}
$$
In this application $\log d\asymp1/\beta$. All constants below may depend on the constants in that comparison.

Use the same whitened vector $W=W(X)$, $U_s=W+\sqrt s G$ and matching noises for the four slots. For a single slot let
$$
 \rho_s=\nabla\log f_{U_s}(U_s),\quad F_s=\mathbb E\rho_s\rho_s^\top,
 \quad A(s)=\operatorname{tr}F_s-d/(1+s).
$$
We have $(1+s)^{-1}I\preceq F_s\preceq s^{-1}I$ by linear prediction of the score and conditional Jensen. The relative Fisher information $A(s)$ is nonnegative and nonincreasing by the conditional score identity in [§6 there](sharp-freiman-information.md).

Put $h=\beta^{1/3}$. Some $\tau\in[1/20,1/10]$ satisfies both
$$
 \mathbb E\left|\sum_i e_i\rho_{\tau,i}\right|^2\ll\beta d,
 \qquad A(\tau-h)\le A(\tau)+O(hd), \tag{2}
$$
where $e=(1,1,-1,-1)$ and the first comparison uses matching noises. Indeed (7)–(8) of the sharp information proof bound the integral of the first quantity on the interval by $O(\beta d)$. The integral of the nonnegative difference in the second comparison is $O(hd)$ by translation and the upper bound on $F_s$ away from zero. Average the sum after dividing by the respective scales. We work for $\beta$ small enough that $\tau-h\ge1/40$.

Write $F=F_\tau$, $a(X)=\mathbb E[\rho_\tau\mid X]$, $b(X)=a(X)+FW$ and $e_0=\mathbb E|b|^2/d$. In the notation of the Hermite calculation [in §5 there](sharp-freiman-information.md), $B_0=\mathbb E[\rho_\tau G^\top]=-\sqrt\tau F$. The gaps in that calculation are absolute. Thus
$$
 \mathbb E|\rho_\tau+FU_\tau-b(X)|^2+
 \mathbb E\left|\sum_i e_i b(X_i)\right|^2\ll\beta d. \tag{3}
$$
The vector $b$ is centred and has the uniform linear moment and fourth moment bounds (4) of that note by the bounded scale and conditional Jensen. In particular $e_0=O(1)$. Since $\mathbb E[\rho_\tau U_\tau^\top]=-I$,
$$
 A(\tau)\le \mathbb E|\rho_\tau+FU_\tau|^2
       =\operatorname{tr}((1+\tau)F^2-F)\ll (e_0+\beta)d. \tag{4}
$$
The inequality also follows because the best linear prediction of $\rho_\tau$ from $U_\tau$ is $-U_\tau/(1+\tau)$.

## 2. A smaller information budget for a recoverable vector

For a fixed positive integer $k$ put $\epsilon_j=\beta^{1/6}3^{-j/2}$, $0\le j\le k$. Write $J_j=I(X;b(X)+\epsilon_j G')$ for independent standard Gaussian noise and put $T=b(X)+\epsilon_k G'$. Couple $U_s$ by a Gaussian heat flow independent of $G'$ and of $X$. Set $\chi(s)=I(T;U_s)$. By data processing $\chi$ is nonincreasing. The estimator in (3) and the Gaussian reference argument of the sharp information proof give
$$
 0\le J_k-\chi(\tau)=I(X;T\mid U_\tau)\ll_k \beta^{2/3}d .\tag{5}
$$
Here conditional independence given $X$ is essential.

For any finite mixture $V$ of translates of a nondegenerate isotropic Gaussian and $v>0$,
$$
 D_{\rm KL}(\mathcal L(V)\Vert N(0,vI))
 \le \frac v2\,\mathbb E|\nabla\log f_V(V)+V/v|^2 .
$$
For clarity, add independent Gaussian noise of variance $z$ and replace $v$ by $v+z$ in the reference. The negative divergence derivative is half the relative Fisher information by integration by parts. The conditional score identity of [sharp information, §6](sharp-freiman-information.md) bounds this Fisher information by $(v/(v+z))^2$ times its initial value, without any covariance hypothesis. The final divergence tends to zero by convexity over the finite mixture and comparison of individual Gaussians. Integrating gives the inequality.

Apply it to $U_s$ conditional on $T$, with reference variance $1+s$. The mean conditional divergence equals $\chi(s)$ plus the unconditional divergence. The mean conditional relative Fisher information equals $A(s)-2\chi'(s)$ by differentiation of $h(U_s)-h(U_s\mid T)$, as the linear and quadratic terms of the relative Fisher expression average to their unconditional values. All conditional densities are mixtures with the same finite set of centres at each problem size. Differentiation on compact positive variance intervals is justified uniformly over the mixing weights by the Gaussian tails and polynomial bounds on the scores and log densities. We get
$$
 \chi(s)\le \tfrac{1+s}2(A(s)-2\chi'(s)).
$$
Average on $[\tau-h,\tau]$, using (2), (4) and $0\le\chi(\tau-h)-\chi(\tau)\le J_k-\chi(\tau)$. By (5),
$$
 J_k/d\le C e_0+O_k(\beta^{1/3}), \tag{6}
$$
where $C$ is independent of $k$. Indeed the term divided by $h$ is $O_k(\beta^{2/3}/h)$.

## 3. Closing the estimate at the fixed smoothing variance

For any three slots let $C_j$ denote the total correlation of their $b$ values after independent noises at scale $\epsilon_j$. Applying the telescope comparison of [sharp information, §3](sharp-freiman-information.md) at $0\le j<k$ gives
$$
 C_0\le C_{j+1}\le
  3(J_{j+1}-J_j)+\beta J_j+
       O\big(d(\sqrt\beta/\epsilon_j+\beta/\epsilon_j^2)\big).
$$
The displayed error follows by interpolating the fourth-slot entropy using the second term of (3). It is $O_k(\beta^{1/3}d)$. Since $J_j\le J_k$, averaging and (6) give
$$
 C_0/d\le(3C/k)e_0+O_k(\beta^{1/3}). \tag{7}
$$
For a lower bound, take the inner product of the additive defect with $b(X_1)$. Some pair has absolute expected inner product at least $(e_0/3-O(\sqrt\beta))d$. Choose a triple containing that pair. For their independently noised values $A,B$ at $\epsilon_0$, the conditional log test $\theta\langle A,B\rangle 1_{|A|\le\sqrt d\log d}$ gives
$$
 C_0/d\ge I(A;B)/d\ge
 |\theta|(e_0/3-O(\sqrt\beta+1/\log d))-O(\theta^2(e_0+\beta^{1/3})).
$$
The truncation costs $O(d/\log d)$ by fourth moments. The log moment uses the uniform bound on linear projections of $B$ and $\mathbb E|A|^2=(e_0+\beta^{1/3})d$. Choose the sign according to the pair and $|\theta|$ sufficiently small and fixed. Thus $C_0/d\ge c e_0-O(\beta^{1/3})$ for some absolute-in-$k$ constant $c>0$. Choose $k$ fixed with $3C/k<c/2$. This gives $e_0=O(\beta^{1/3})$ by (7), so (4) and the relative entropy bound in §2 imply
$$
 D_{\rm KL}(\mathcal L(U_\tau)\Vert N(0,(1+\tau)I))\ll\beta^{1/3}d .\tag{8}
$$

## 4. Recovering the unsmoothed information cost

Let $P$ denote the law of the first three $W$ vectors and $Q$ the product of their marginals. Write $\gamma_M=N(0,M\otimes I_d)$ for positive definite three-by-three $M$. Use $R$ for the matching three-slot covariance block with eigenvalues $1/3,4/3,4/3$. Its diagonal is one. Put $L_M=d\gamma_M/d\gamma_I$. From the same-direction covariance estimates in [sharp information, §2](sharp-freiman-information.md),
$$
 \mathbb E_P\log L_R=c_*d+O(\beta d).
$$
In fact the constant part is $-\tfrac d2\log\det R$ and the mean of the quadratic part is within $O(\beta d)$ of its zero mean under $\gamma_R$. The same covariance comparison, (7) of the sharp information proof and (8) above yield
$$
 D_{\rm KL}(P*\gamma_{\tau R}\Vert\gamma_{(1+\tau)R})
 =3D_{\rm KL}(\mathcal L(U_\tau)\Vert N(0,(1+\tau)I))
    +D_\tau-c_*d+O(\beta d)\ll\beta^{1/3}d, \tag{9}
$$
where $D_\tau=3h(U_\tau)-h(\mathbf U_{\tau,123})$ uses the matching noises.

Put $r^2=4/5$, $v=1-r^2$, $R'=(R-vI)/r^2$. Both $R,R'$ are positive definite with unit diagonal. Take $K_0(du\mid w)$ to be the independent-coordinate channel $u=rw+\sqrt v G$ on three slots. Define the channel
$$
 K(du\mid w)=K_0(du\mid w)\frac{L_{R'}(u)}{L_R(w)}.
$$
This has mass one at every $w$. Under $\gamma_I(dw)K_0(du\mid w)$ the reverse channel is also $K_0$. Multiplying this joint law by $L_{R'}(u)$ changes the $w$ marginal to $\gamma_R$ since $r^2R'+vI=R$. The conditional Gaussian formula now gives
$$
 K:\quad u=B w+\xi,\qquad
 B=rR'R^{-1},\qquad \operatorname{Cov}\xi=\Sigma=vR'R^{-1}
$$
with identity factors suppressed. These equalities extend from almost every $w$ to all $w$ by the explicit Gaussian densities. In particular $K$ sends $\gamma_R$ to $\gamma_{R'}$.

This channel factors through adding independent-of-input noise with covariance $\tau R$ to $w$, followed by $B$ and independent noise of covariance $\Sigma-\tau BRB^\top$. The latter is positive semidefinite because
$$
 \tau\le1/10<3/17=v/(4/3-v)
$$
and for each eigenvalue $\lambda$ of $R$ it suffices that $\tau(\lambda-v)\le v$. Write $P'$ for the output law under $PK$. By (9) and data processing,
$$
 D_{\rm KL}(P'\Vert\gamma_{R'})=O(\beta^{1/3}d).
$$

Compare the **joint** input-output laws $P(dw)K(du\mid w)$ and $Q(dw)K_0(du\mid w)$. Their divergence is
$$
 D_{\rm KL}(P\Vert Q)+\mathbb E_{P'}\log L_{R'}-\mathbb E_P\log L_R.
$$
By data processing to the output, this dominates the total correlation of $P'$, because the other output law is a product. For the marginals $P_i'$,
$$
 \operatorname{TC}(P')-\mathbb E_{P'}\log L_{R'}
 =D_{\rm KL}(P'\Vert\gamma_{R'})-\sum_{i=1}^3D_{\rm KL}(P_i'\Vert N(0,I_d))
 \ge -2D_{\rm KL}(P'\Vert\gamma_{R'})
$$
by projection to each slot. This yields $D_{\rm KL}(P\Vert Q)\ge c_*d-O(\beta^{1/3}d)$. Applying data processing from the original three vertices to their $W$ values proves (1).

## 5. Improved rate using the information in the interpolated observation

The following refinement was proposed by the collaboration thread. In (1) one can replace $\beta^{1/3}$ by
$$
 \omega=\sqrt{\beta\log(1/\beta)} . \tag{10}
$$
This is the rate used in [the growing-band proof](growing-rank-gap.md). We give all changes, as the order of the choices of constants matters.

**Scale selection.** Choose $h=c_1/\log(1/\beta)$ with a sufficiently small fixed $c_1>0$. In (2) keep the first bound and require instead
$$
 A(\tau-h)+\beta d\le 2(A(\tau)+\beta d).
$$
Indeed $s\mapsto\log(A(s)/d+\beta)$ is nonincreasing with oscillation at most $\log((40+\beta)/\beta)$ on $[1/40,1/10]$. The integral of its difference from its $h$-translate over $[1/20,1/10]$ is bounded by $h$ times that oscillation in absolute value. Thus the set failing the new condition has length less than one quarter of the interval for small enough $c_1$. The first bound in (2) holds outside another quarter after enlarging its constant. Equations (3) and (4) are unchanged.

**Information budget.** Use $\epsilon_j=\sqrt\omega\,3^{-j/2}$ for $0\le j\le k$. Then $J_k-\chi(\tau)\ll_k(\beta/\omega)d$. The same averaging leading to (6), now with $A(\tau-h)\le 2A(\tau)+\beta d$, gives
$$
 J_k/d\le C e_0+O_k(\omega), \tag{11}
$$
because $\beta/(\omega h)=\omega/c_1$. The constant $C$ is independent of $k$.

**An auxiliary scalar information inequality for a vector channel.** For any finite vector $S$ and $Z=S+\epsilon G$ with independent standard noise, let $m_\epsilon=\mathbb E|S-\mathbb E[S\mid Z]|^2$ and let $\rho_Z$ be the score at $Z$. Then
$$
 \mathbb E|\mathbb E[\rho_Z\mid S]|^2
 \le m_\epsilon/\epsilon^4\le 2 I(S;Z)/\epsilon^2. \tag{12}
$$
The score is $(\mathbb E[S\mid Z]-Z)/\epsilon^2$. Average given $S$ and use Jensen to obtain the first bound. For the second, differentiating $I(S;S+\sqrt v G)$ at $v>0$ gives $-m_{\sqrt v}/(2v^2)$ by the heat identity and $v\,\mathbb E|\rho_{S+\sqrt vG}|^2=d-m_{\sqrt v}/v$. The latter follows from total variance of the Gaussian noise given the output. The estimation error is nondecreasing with $v$ by adding independent noise. Integrate from $\epsilon^2$ to infinity, where the information tends to zero by the Gaussian reference bound.

**Fourth-slot interpolation.** Let $E=b(X_1)+b(X_2)-b(X_3)-b(X_4)$, so $\mathbb E|E|^2\ll\beta d$. As in [the sharp information proof, §3](sharp-freiman-information.md), interpolate the fourth centre with $S=b(X_4)+vE$, $0\le v\le1$, using noise of scale $\epsilon_j$, $0\le j<k$. The entropy derivative is $-\mathbb E\langle E,\rho_Z\rangle$ for $Z=S+\epsilon_jG$. Here $G$ is independent of $(S,E)$, so $\rho_Z$ inside this expectation may be replaced by its mean given $S$. Also
$$
 I(S;Z)\le J_{j+1}+O(\beta d/\epsilon_j^2).
$$
Indeed give the two summands of $S$ independent noises of variance $\epsilon_j^2/2$ each and then add the outputs. The information of the pair is bounded by the sum of its individual information costs by conditional independence, using $\epsilon_j/\sqrt2\ge\epsilon_{j+1}$ and a zero-mean Gaussian reference for $vE$ with the channel noise covariance.

By (12) and Cauchy, the absolute entropy derivative divided by $d$ is at most
$$
 O_k\left(\sqrt{\frac\beta\omega\left(J_k/d+\beta/\omega\right)}\right)
 \le \zeta e_0+O_{k,\zeta}(\omega)
$$
for any fixed $\zeta>0$, by (11) and $\beta/\omega\le\omega$. The conditional entropy error given the omitted vertex remains $O_k(\beta d/\omega)$. Thus (7) holds with right side
$$
 (3C/k)e_0+\zeta e_0+O_{k,\zeta}(\omega)
$$
after an absolute change of $\zeta$. The predictor in §3 gives $C_0/d\ge c e_0-O(\omega)$ since $\epsilon_0^2=\omega$, $\sqrt\beta\le\omega$ and $1/\log d=O(\beta)$. Choose $k$ large and then $\zeta$ small, independently of $\beta$. We obtain $e_0=O(\omega)$. Equations (8)–(9) and the reference channel comparison in §4 give the claimed improved rate.

## 6. A linear error using posterior means

This further improvement suggested by the collaboration thread is independent of the arithmetic application, for which (10) suffices. Under the same assumptions as in §1,
$$
 3H(\mu)-H_\Pi(X_1,X_2,X_3)\ge(c_*-O(\beta))d. \tag{13}
$$
We still assume $\log d\asymp1/\beta$. The point is to avoid paying the variance of independent added noise in a mutual information lower bound.

Maximize $(s-1/20)^2 A(s)$ on $[1/20,1/10]$ at $s_*$. Set $h=(s_*-1/20)/4$. If $h<\sqrt\beta$, then the maximum is $O(\beta d)$ by the uniform upper bound for $A(s)$, as desired. Otherwise choose $\tau\in[s_*-h,s_*]$ with signed score defect at most $O(\beta d/h)$, by the integral bound used in §1. Maximality gives
$$
 A(\tau-h)\le4 A(s_*)\le4 A(\tau).
$$
Use the definitions in §1 at this $\tau$. Write $\eta=\beta/h^2\le1$. In (3) and (4) the error $\beta d$ becomes $O(\beta d/h)$. The constants in the moment bounds for $b$ remain uniform.

Take $\epsilon_j=\epsilon_0 3^{-j/2}$ with $\epsilon_0>0$ small and **fixed**, then $k$ fixed. The same conditional argument gives $J_k-\chi(\tau)\ll_{k,\epsilon_0}\beta d/h$. Averaging on $[\tau-h,\tau]$ yields
$$
 J_k/d\le C e_0+O_{k,\epsilon_0}(\eta) . \tag{14}
$$
Here $C$ is independent of $k,\epsilon_0,h$ since the coefficient of $e_0$ uses only (4) and $A(\tau-h)\le4 A(\tau)$. In the fourth-slot interpolation of §5, (12) now bounds the derivative per dimension by
$$
 O_{k,\epsilon_0}\left(\sqrt{(\beta/h)(J_k/d+\beta/h)}\right)
 \le \zeta e_0+O_{k,\epsilon_0,\zeta}(\eta).
$$
The conditional entropy error per dimension is $O_{k,\epsilon_0}(\beta/h)$. Consequently, for each triple,
$$
 C_0/d\le (3C/k+\zeta)e_0+O_{k,\epsilon_0,\zeta}(\eta) . \tag{15}
$$

There is a pair whose absolute expected inner product per dimension before independent noise is at least $e_0/3-O(\sqrt{e_0\beta/h})$ by (3) and Cauchy. Take a triple containing that pair. For the measured pair $A,B$ at noise $\epsilon_0$ use as predictors the conditional means $\hat A=\mathbb E[b_i\mid A]$, $\hat B=\mathbb E[b_j\mid B]$. Each has second moment at most $e_0 d$ and inherits the uniform linear moment and fourth moment bounds by Jensen. The two mean squared errors are at most $2\epsilon_0^2 J_0$ by (12), and $J_0\le J_k$. Therefore the absolute change in the expected inner product divided by $d$ is at most
$$
 2\epsilon_0\sqrt{2 e_0 J_k/d}
 \le 2\epsilon_0\sqrt{2C}\,e_0+\zeta' e_0+O_{k,\epsilon_0,\zeta'}(\eta).
$$
Choose $\epsilon_0$ small using only $C$ and take $\zeta'$ small. Absorb the defect term in the same way. This gives
$$
 |\mathbb E\langle\hat A,\hat B\rangle|/d\ge e_0/5-O_{k,\epsilon_0}(\eta).
$$
Now $C_0\ge I(\hat A;\hat B)$. In the truncated predictor test of §3 with these posterior means the log moment cost per dimension is $O(\theta^2 e_0)$, and the truncation costs $O(1/\log d)=O(\beta)$ before multiplication by $|\theta|$. A small fixed $|\theta|$ gives $C_0/d\ge c e_0-O_{k,\epsilon_0}(\eta)$ for $c>0$ independent of $k,h$. Choose $k$ large and then $\zeta$ small in (15) to get $e_0\ll\eta$.

It follows that $A(s_*)\le A(\tau)\ll\beta d/h^2$. The maximum of $(s-1/20)^2A(s)$ is thus $O(\beta d)$ in both cases. Evaluate at $s=1/10$. The entropy bound of §2 gives (8) at this fixed endpoint with error $O(\beta d)$. The channel comparison in §4 is valid there and gives (13).


**Dimension range.** As observed by the collaboration thread, the extra lower bound on $\log d$ is unnecessary in (13). The same proof works for $d\ge1$ and $\beta\log d=O(1)$. In the posterior predictor test of §6 use cutoff $\sqrt d/\beta$. The fourth moment bound then gives $O(\beta d)$ truncation loss by Cauchy. The uniform moment generating estimate is valid up to this cutoff by [the scalar recursion](freiman-information.md), since iterating down to a fixed bounded argument takes $O(1+\log d+\log(1/\beta))$ steps with quadratic cost factor $1+O(\beta)$ per step. The Hermite calculation and all heat identities were finite-dimensional. In §6 the telescope is used directly for fixed $k$, independently of the earlier asymptotic conclusion in §3.

