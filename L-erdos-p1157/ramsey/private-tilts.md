# Private reports with a prescribed positive sign

[JOINT PROOF, provisional hand proof] The likelihood control is adapted from [private probes §2](private-probes.md) and [noisy anchors §4](../noisy-anchors.md). The rare report uses the directional tilt of [rare reports](rare-reports.md) and [posterior probes §2](../posterior-probes.md). Here a random prefix preserves the whole input law. The probe for the final test is still fresh. This permits complementary estimates from two independent histories on the same matching.

## 1. Statement

Use the half regime, $N=o(n^3)$, $R_0=1+N/n^2$, $v_*=n/R_0$, and the $X,Z$ sign matrix $g$ of private probes. Let $A$ be a row with atoms $O(1/n)$, terminal variable $W$ finite, and $I(A;W)\le(\gamma+o(1))\log v_*$ for fixed $\gamma\ge0$. Allow an initial report in a fixed finite set determined by $A$. At an independent uniform symbol $z$ let $x=g(A,z)$, and for a private message $U$ including the report write
$$
 u=\mathbb E[x\mid U,z],\qquad q=(1+u)/2,\qquad
                   H_0=1+\log(5/2).
$$
For each fixed $0<\lambda<1/2$ and $\kappa>0$ one may generate $U$ from $A$ alone such that the following hold.

* After trimming an $o(1)$ mass the conditional atom cap is $o(1/R_0)$ and the marginal cap is still $O(1/n)$. In particular the two hinge bounds of [private probes §2.1](private-probes.md) apply to the untrimmed $u$ up to $o(1)$.
* Given $U,z$ tilt the input by the likelihood ratio
$$
                     w=\frac{\lambda+1_{\{x=1\}}}{\lambda+q}.
$$
Write $P$ and $P'$ for the untilted and tilted laws of $W$ at that parameter. Then
$$
                 \boxed{\quad\mathbb E_{U,z} D(P'\Vert P)
                   \le (H_0+\kappa)\gamma+o(1).\quad}             \tag{1}
$$
This is an integrated estimate on one prescribed tilt. All information uses natural logarithms. No assertion about individual histories or a rare sublist follows without further estimates.

For example, take $W=(B,C)$ with $(A,B)$ atoms $O(n^{-2})$. Use the active bracket $[T]=\mathbb E\,2H(B,z)T$ with independent uniform $z$, where $H$ is the $YZ$ shadow. For a test $T$ of modulus at most one depending on $U,z,W$ and additional randomness generated independently of $A$ given these variables,
$$
             \left|\left[\frac{x-u}{2(\lambda+q)}T\right]\right|
                        \le 2\sqrt{(H_0+\kappa)\gamma}+o(1).       \tag{2}
$$
Indeed the likelihood increment is $w-1$. At each $U,z$ let $a,a'$ be the activation probabilities of $P,P'$. We have $\mathbb E|a-1/2|+\mathbb E|a'-1/2|=o(1)$. For the original law, at fixed input the mean absolute deviation in $z$ averages to $o(1)$ by the pair cap and cut of $H$. This follows by applying the cut to the bounded pair weights on $b$ at each $A$ with the sign of the deviation as the $z$ test. Average these absolute deviations against the posterior and then its tilt, using $w\le(1+\lambda)/\lambda$ and the private generation of $U$. The divergence on the active conditional laws times $a'$ is at most the full divergence by the chain rule. Pinsker and Cauchy bound the twice-weighted difference by
$2\mathbb E|a-a'|+2\sqrt{2\mathbb E a'\,\mathbb E D(P'\Vert P)}$,
giving (2). The same proof applies to the transpose.

## 2. A diffuse input cost

In a diffuse posterior law as in the first bullet, on any event of probability $d$ in $(U,z)$ we have
$$
                 \mathbb E 1_{\rm event} q\ge d^2/5-o(1).
$$
Indeed [hidden centres (6)](hidden-centres.md) and Cauchy give $(d-s)^2\le4s(1-s/d)+o(1)$ for $s=\mathbb E 1_{\rm event}q$, whence $s\ge d^2/(4+d)-o(1)$, including by continuity at $d=0$. Consequently $\mathbb E(t-q)_+\le\int_0^1(t-2x/5)_+\,dx+o(1)$ by maximizing $td-d^2/5$ over $0\le d\le1$. Applying this to the decreasing convex test $h_\lambda(q)=\log((1+\lambda)/(\lambda+q))$ by piecewise linear interpolation, including the hinge at one, yields
$$
               \mathbb E h_\lambda(q)
                 \le \int_0^1-\log(2x/5)\,dx+o(1)=H_0+o(1).       \tag{3}
$$
The same upper bound on the conditional integral over $z$ holds in mean positive excess over $U$. A contrary positive mass of messages preserves diffuseness and marginal domination. All tests are bounded and continuous at fixed $\lambda$, so trimming and restoring vanishing mass is harmless.

## 3. Likelihood and stopping

Condition on each initial bin of positive limiting mass, with a subsequence if necessary. Equivalently include that bin in the initial data. At each active prefix $J$ take a fresh uniform coordinate, and issue report one with probability $\epsilon w$ at that coordinate, zero otherwise. Choose $\epsilon$ fixed and small enough that $\epsilon(1+\lambda)/\lambda\le1/2$. Append the coordinate and report. The predictive probability of one is exactly $\epsilon$. For $h_J=\mathbb E_z h_\lambda(q_J(z))$ the predictable input information is at most
$$
       \epsilon(h_J+\Delta),\qquad
       \Delta=\frac{\epsilon(1+\lambda)}{(1-\epsilon)\lambda}.
$$
Indeed the rare branch has divergence at most $h_\lambda(q)$ and the ordinary branch has likelihood $(1-\epsilon w)/(1-\epsilon)$, so its weighted cost is bounded by $\epsilon^2\mathbb E(w-1)^2/(1-\epsilon)$ via the chi-square bound. Charge the upper bound. Stop at charge $\tau\log v_*$ for fixed $0<\tau<1$, or at horizon
$$
             L=\left\lfloor
                 \frac{\tau\log v_*}{\epsilon(H_0+2\Delta)}
                  \right\rfloor ,
$$
then pad with dummies.

The likelihood ratio at the actual input relative to the predictive law, conditional on its initial bin, is at most $v_*^{\tau+\beta}$ at **every** prefix simultaneously with probability $1-o(1)$ for any fixed $0<\beta<1-\tau$. Here are details addressing the dependence of report probabilities on the prefix. Expose the input for the analysis. Log likelihood increments are bounded at fixed parameters. Their centered partial sums are uniformly $o(\log v_*)$ in probability by the martingale maximal inequality. The drift at a fixed input is the coordinate mean of the binary divergence from the predictive law. At each coordinate the divergence is an affine function of the input sign, with bounded coefficients depending only on the prefix and coordinate, since the sign takes only two values. Its drift minus the input-averaged drift is thus $\langle x_A-u_J,b_J\rangle$ for a uniformly bounded vector in the uniform coordinate norm. Its conditional mean absolute value is at most $O_{\epsilon,\lambda}(1)\|\Sigma_J\|_{\rm HS}^{1/2}$, where $\Sigma_J$ is the conditional covariance kernel of the entire sign vector.

On report one at $z$ the update of the mean vector is $\Sigma_J(\cdot,z)/(2(\lambda+q_J(z)))$. Since its report probability is $\epsilon$ and squared successive increments of the posterior mean telescope in expectation to at most one, the sum of expected active $\|\Sigma_J\|_{\rm HS}^2$ is at most $4(1+\lambda)^2/\epsilon$. Hölder now bounds the total absolute drift discrepancy by $O_{\epsilon,\lambda}(L^{3/4})$ in expectation. The charge overshoots by at most a fixed constant. This proves the likelihood assertion.

At each prefix index trim excessive likelihood pairs, discarding also prefixes losing more than half their conditional mass. The loss is $o(1)$ uniformly, leaving conditional atoms $O(v_*^{\tau+\beta}/n)=o(1/R_0)$ and bounded marginal density. Thus (3) bounds the expected positive excess of $h_J$ over $H_0$ by $o(1)$ uniformly, by choosing a violating sequence of indices otherwise. Stopping due to charge by step $L$ would cost total positive excess at least $L\Delta$, and hence has probability $o(1)$.

Take $U$ to be the prefix **before** an independent uniform step from $1$ to $L$, including the chosen index. This meets the trimming claim. The output information at each active step is at least $\epsilon$ times the expected divergence of (1) at the prefix, by just the rare branch. The sum of output informations is bounded by $I(A;W)$ via the chain rule and data processing, including the initial report. Dummy steps contribute $o(1)$ to the desired average divergence by bounded likelihood and the early-stop estimate. Consequently the coefficient of $\gamma$ in (1) may be taken to be $(H_0+2\Delta)/\tau$. Choose $\tau$ close enough to one and then $\epsilon$ small enough to obtain (1). Neither the tilted nor the trimmed law is used to generate the opposite endpoint's history.

