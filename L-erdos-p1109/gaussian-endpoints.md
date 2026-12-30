# A common-law Gaussian inverse theorem for approximate additive coordinates

Local proof, 2026-12-27. This result is independent of the prime-square rearrangement proof apart from the real sharp Young inequality proved in [sharp slicing, §5](sharp-slicing.md). It works in the wider dense regime of normalized energy $M^{-o(1)}$. It puts joint restrictions on the integer coordinate, the shared shift, and any fixed number of lifted prime coordinates. All convergence statements are along sequences.

## 1. Statement

Let $A$ be finite sets of integers of cardinality $M\to\infty$ such that
$$
 E(A)=M^{3-o(1)} .
$$
There exist probabilities $\mu$ on $A$ and $\Pi$ on actual solutions $X_1+X_2=X_3+X_4$ with all four marginals $\mu$, such that:

1. Every set of size at most $M^{1-\delta}$ has $\mu$-mass $o(1)$ uniformly, for each fixed $\delta>0$.
2. Let $V:A\to\mathbb R^d$, for fixed $d$, be allowed to vary along the sequence. Assume the vertex laws of $V$ are tight and
$$
 V(X_1)+V(X_2)-V(X_3)-V(X_4)=o_{\Pi}(1), \tag{1}
$$
where the convergence is in probability. **Every subsequential weak limit** of the four vectors is jointly Gaussian. More precisely, if the limiting marginal is $N(m,\Sigma)$, allowing degeneracy, the limiting joint mean has all four components $m$ and the block covariance is
$$
 \boxed{\,\tfrac43 P_H\otimes\Sigma,\qquad
 P_H=I-\tfrac14 ee^{\mathsf T},\quad e=(1,1,-1,-1)^{\mathsf T}.\,} \tag{2}
$$
In particular the common shift has limiting covariance $4\Sigma/3$. This is a statement about $\Pi$, not four independent draws.
3. For the actual integer coordinate there exist $b\in\mathbb R$ and $s>0$ depending on $A$ such that $(X-b)/s$ under $\mu$ converges to $N(0,1)$, and (2) holds jointly for the four normalized integers. If $A\subseteq[1,N]$, then $s\ge M^{1-o(1)}$, while the distances of $b$ to both ends of $[1,N]$ divided by $s$ tend to infinity. In particular $s=o(N)$.

For squarefree sums of size $M=N^{8/11-o(1)}$, the energy hypothesis follows from [the three-prime energy lower bound](three-prime-energy.md). For the stronger hypothesis [near the explicit second term](sharp-slicing-inverse.md), the **same optimizing law used there** satisfies the theorem. Thus (2) applies with the normalized integer coordinate and the [actual prime-square lifts](sharp-slicing-arithmetic.md) for any fixed number of good primes simultaneously. The matrix $\Sigma$ may correlate distinct coordinates. We do not infer independence across primes.

## 2. A four-linear inequality on the actual coupling

Take $\beta>0$ tending to zero sufficiently slowly that $-\log(E(A)/M^3)=o(\beta\log M)$ and $\beta\log M\to\infty$. Set $r=4/(3-\beta)$ and maximize $\mathcal C=\mathcal E_{\mathbb Z}(f)$ as in [the common-law construction, §2](sharp-slicing-inverse.md), with $f\ge0$ on $A$, $\sum f^r=1$. The constant test gives $\mathcal C\ge M^{(1-o(1))\beta}$. Again let $\mu=f^r$ and use the law $\mathcal C^{-1}\prod_i f(x_i)$ on compatible tuples for $\Pi$. The marginal assertion follows by differentiating in any nonzero atom. For a nonempty subset $S$ the maximum $\mathcal C_S$ with this restricted support is at most $|S|^\beta$ by ordinary Young and Hölder. The marginal inequality
$$
 \mu(S)^{1-1/r}\le(\mathcal C_S/\mathcal C)^{1/4}
$$
follows by restricting one slot and applying Fourier Hölder. It gives the spread assertion.

The following property holds for **every** maximizer with $r$ as above. For arbitrary nonnegative functions $h_i$ on $A$,
$$
 \mathbb E_\Pi\prod_{i=1}^4 h_i(X_i)
 \le \prod_{i=1}^4(\mathbb E_\mu h_i^r)^{1/r}. \tag{3}
$$
Use Fourier Hölder on the four inputs $f h_i$ and the definition of the maximum on each. In the sharper setting the choice of $\beta$ in [the common-law construction](sharp-slicing-inverse.md) need not dominate the full energy deficit by an unbounded factor. There the sharper bound for $\mathcal C_S$ already gives the same spread and (3) still holds with $r\to4/3$. Only spread, the common marginals, and (3) are used below.

There is an exact shared-shift interpretation. For $R_h=\sum_x f(x)f(x+h)$ extended by zero off $A$, choose $h$ with probability $R_h^2/\mathcal C$. Given $h$, draw $X_3$ and $X_2$ independently with probabilities $f(x)f(x+h)/R_h$ and set $X_1=X_3+h$, $X_4=X_2+h$. This produces precisely $\Pi$.

## 3. Gaussian smoothing on the equation hyperplane

Take a weak limit $\Gamma$ of the joint laws of the four vectors. It is supported on $H_d=\{z:z_1+z_2=z_3+z_4\}$ by (1). Its common marginal is denoted by $\sigma$. Passing to bounded nonnegative continuous tests in (3) gives
$$
 \int\prod_i h_i(z_i)\,d\Gamma(z)
 \le\prod_i\left(\int h_i^{4/3}\,d\sigma\right)^{3/4}. \tag{4}
$$
This holds also for the pushforwards to every one-dimensional linear projection. We first prove the marginal is Gaussian.

For a real projection use the same letters $\Gamma,\sigma$ for the scalar laws. Let $K$ be a centred real Gaussian probability density of variance one. In (4) take $h_i(y)=K(t_i-y)^{3/4}$, then integrate over $t_4=t_1+t_2-t_3$ with measure $dt_1dt_2dt_3$. For fixed $z$ on the equation hyperplane the left integrand is a translate of the product kernel on that same hyperplane. Therefore
$$
 \kappa=\mathcal E_{\mathbb R}(K^{3/4})
 \le\mathcal E_{\mathbb R}((K*\sigma)^{3/4})\le\kappa,
 \qquad \kappa=4/(3\sqrt3).
$$
The second inequality is [the real-line bound](sharp-slicing.md). Its equality argument is given in [§4 of the compactness proof](sharp-slicing-inverse.md). Evenness is unnecessary here. The logarithmic derivative of the positive heat solution is affine, so the solution at each positive time is a translated Gaussian. Equivalently, since the input already equals a convolution with $K$, division of characteristic functions by the nowhere zero Gaussian factor shows that $\sigma$ is Gaussian. The resulting variance is nonnegative because characteristic functions have modulus at most one. This includes point masses.

All scalar projections are Gaussian. Thus the marginal in $\mathbb R^d$ has finite second moments, and its characteristic function is that of $N(m,\Sigma)$ with its actual mean and covariance, by projection onto each test direction.

## 4. Recovering the entire joint law, including different directions

Now use $K_d$, the standard Gaussian density in dimension $d$, in (4) and allow different centres $t_i\in\mathbb R^d$ with $t\in H_d$. The integral of the left side in $dt_1dt_2dt_3$ is $\kappa^d$. The integral of the right side is the same, since $K_d*\sigma=N(m,I+\Sigma)$ and the energy of the $3/4$-power of any nonsingular Gaussian density is $\kappa^d$ by separate integration in orthogonal eigen-coordinates and scaling. The two sides of the pointwise inequality are continuous in $t$, hence agree throughout $H_d$.

For a nonsingular Gaussian density $K_{m,D}$ of covariance $D$, the density on this hyperplane proportional to $\prod_i K_{m,D}(t_i)^{3/4}$ is Gaussian with mean $(m,m,m,m)$ and covariance $\tfrac43 P_H\otimes D$. This follows by restriction of the quadratic form, since $P_H$ commutes with the common covariance action. The chosen measure on the hyperplane differs from Euclidean volume by a constant and the normalizing integral is $\kappa^d$. Dividing the preceding pointwise identity by this integral gives
$$
 \Gamma * N_{H_d}(0,\tfrac43 P_H\otimes I)
 =N_{H_d}((m,m,m,m),\tfrac43 P_H\otimes(I+\Sigma)).
$$
Division of characteristic functions on $H_d$ proves (2). In particular this recovers all cross-covariances between different endpoint slots and different linear coordinates.

## 5. Finding a tight nondegenerate scale for the integers

Use a shortest closed real interval $[l,l+D]$ carrying at least $3/4$ of $\mu$. The largest atom tends to zero by spread, so $D>0$ eventually. Normalize by $Y=(X-l)/D$. Pass to any subsequential joint limit of the four coordinates on the compactification $[-\infty,\infty]^4$ and let $m_0$ be the common probability that a coordinate is finite. We have $m_0\ge3/4$ by the closed interval $[0,1]$. The limiting tuple cannot have exactly three finite coordinates. Indeed the closure of the exact real equation in this compactification contains no such tuple. By (3) the probability of four finite coordinates is at most $m_0^3$, by first passing to continuous cutoff functions and then increasing the cutoffs to the finite-coordinate indicator. Counting the number of finite coordinates gives
$$
 4m_0\le 2+2m_0^3.
$$
This is impossible for $3/4\le m_0<1$, since $m_0^3-2m_0+1=(m_0-1)(m_0^2+m_0-1)$. Thus the normalized laws are tight. A point mass in a limit would put more than $3/4$ mass eventually inside some interval of length below one in the normalized coordinates, contrary to minimality. By §§3–4 every limit is a nondegenerate Gaussian.

In fact the limiting normal law in these coordinates is unique. By continuity its mass on $[0,1]$ is at least $3/4$. Every shorter interval has mass at most $3/4$ and by approximation the same holds for all intervals of length one. For a nondegenerate Gaussian there is a unique maximum-mass interval of length one, centred at its mean. Therefore the mean is $1/2$ and the standard deviation is the unique positive constant $\sigma_0$ for which a centred interval of length one has mass $3/4$. Take $b=l+D/2$ and $s=D\sigma_0$. The entire normalized sequence now has the claimed limit. The spread estimate applied to the original interval gives $D+1\ge M^{1-o(1)}$, and the two boundary distances divided by $s$ tend to infinity by full support of the limiting Gaussian.

The same proof works for a real coordinate whose equation holds **exactly with probability tending to one**, provided no atom has mass at least $3/4$ eventually. In this case even a very small positive normalizing scale is allowed. For (1) with a nonzero error one must separately check that the error is negligible after any new rescaling.

## 6. Consequences and limits

For the common-law result [at the explicit second coefficient](sharp-slicing-arithmetic.md), the lifts $[a_p X-b_p]_{p^2}/s_p$ satisfy (1) at every fixed list of good primes by tightness and the modulus tending to infinity in these units. The integer coordinate with the normalization of §5 may be inserted in the same vector. In particular every joint subsequential limit of the prime lifts and the integer coordinate is Gaussian with the shared-shift block structure (2). This uses the same $f$ for all prime choices. The individual marginals alone would not have implied the joint conclusion.

These claims concern optimizing weights on the given integer set. They do not assert that the uniform measure on that set converges to a Gaussian. The theorem does not apply to a Sidon set of unbounded size, whose normalized additive energy is of order $1/M$.

