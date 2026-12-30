# Typical prime tuples and midpoint laws conditional on the actual shift

Local proof draft, 2026-12-27. Use the hypothesis (1) of [the nested-law theorem](nested-prime-laws.md) and its notation. The conclusions concern typical fixed-length tuples in a growing list, not the entire list jointly. All laws are weighted.

## 1. Statement

Fix $0<t<1/2$, and a subset attaining the limit at $b(t)$ in the sense of §2 of the nested-law theorem. Use any optimizer $\mu$ there and its law $\Pi$ on actual quadruples. Take $\mathcal P$ to be the good primes $tL<p\le L/2$ of [§4 there](nested-prime-laws.md), deleting $o(n)$ primes so that the Gaussian laws with the maximal widths hold uniformly. Put
$$
 Z_p(x)=\frac{[a_p x-c_p]_{p^2}}{s_*(p)},\quad
 s_*(p)=\frac{p^2}{4\sqrt{\log\ell}},\quad
 e=(1,1,-1,-1)^\top,\quad P_H=I-ee^\top/4 .
$$
For each fixed $d\ge1$, outside a proportion $o(1)$ of ordered distinct $d$-tuples of these primes, write $Z=(Z_{p_1},\ldots,Z_{p_d})$. Then in the sense of weak convergence, uniformly after these deletions,
$$
 Z(X)\ \Longrightarrow\ N(0,I_d/2),\qquad
 (Z(X_1),\ldots,Z(X_4))\ \Longrightarrow\
 N(0,\tfrac23 P_H\otimes I_d). \tag{1}
$$
In particular the different prime coordinates have independent Gaussian limits. The four endpoint slots do not have independent limits.

There is also a conditional statement. Write $f=\mu^{(3-\beta(b(t)))/4}$, extended by zero, and let
$$
 R_h=\sum_x f(x)f(x+h),\qquad
 \Pr(h)=R_h^2/\mathcal E_{\mathbb Z}(f),\qquad
 \nu_h(x)=f(x)f(x+h)/R_h
$$
on the nonzero weights. For typical tuples as above, put
$$
 H_h=\left([a_p h]_{p^2}/s_*(p)\right)_{p\ \mathrm{in\ the\ tuple}},
 \qquad C_h(x)=\tfrac12\big(Z(x)+Z(x+h)\big).
$$
Then $H_h\Longrightarrow N(0,2I_d/3)$ and, in probability over the **entire integer shift** $h$,
$$
 (C_h)_*\nu_h\Longrightarrow N(0,I_d/3),\qquad
 (Z+H_h/2)_*\nu_h\Longrightarrow N(0,I_d/3). \tag{2}
$$
In the second formula $Z$ is evaluated at the starting vertex. Thus the conditional starting law is translated by $-H_h/2$ up to vanishing weak error. The index $h$ here is not a residue-class shift.

For a fixed finite nested chain as in [the nested-law theorem, §5](nested-prime-laws.md), (1)–(2) hold on the same typical tuples in any common interval of positive relative size where all layers are active, using their synchronized arithmetic maps. The shift distributions can differ between layers.

## 2. A one-sided large deviation estimate from reoptimization

Let $P=|\mathcal P|$ and set $J_p=\{x:|Z_p(x)|\le 1\}$, $G=\pi^{-1/2}\int_{-1}^1 e^{-x^2}\,dx$. The random variable
$$
 Y(X)=\frac1P\sum_{p\in\mathcal P}1_{J_p}(X)
$$
has mean $G+o(1)$. For every fixed $\epsilon>0$ the upper tail $\mu(Y\ge G+\epsilon)$ is at most $\exp(-c_\epsilon L/\ell^2)$ for some $c_\epsilon>0$ along the sequence. Otherwise pass to a subsequence where the event has probability $\exp(-o(L/\ell^2))$. By §2 of the nested-law theorem the restricted support still attains the limit at the **same** parameter. Its optimizer therefore has the same maximal widths at all but $o(n)$ of these primes by §4 there. Each event $J_p$ uses just $2\lfloor s_*(p)\rfloor+1$ residue classes modulo $p^2$. The new optimizer's mass on each such list is at most $G+o(1)$ at good primes, since its largest atoms have the sorted Gaussian profile there. Averaging contradicts $Y\ge G+\epsilon$ on the restricted support. This proves the assertion. The mean condition and $0\le Y\le1$ now imply
$$
 \operatorname{Var}_\mu(Y)=o(1). \tag{3}
$$
Indeed the mean positive deviation is $o(1)$ and the mean negative deviation differs from it by $o(1)$. No exponential estimate on the lower tail is used.

## 3. From count concentration to independent coordinates

For any fixed number of good primes, even along an exceptional sequence of tuples, $Z$ is tight and its slot equation holds up to $o_\Pi(1)$. The centred residue identity holds modulo $p^2/s_*(p)$ in each coordinate, this period tends to infinity, and the four coordinate laws are tight. By [the Gaussian projection proof, §§2–4](gaussian-endpoints.md), every subsequential weak limit is jointly Gaussian with endpoint covariance $(4/3)P_H\otimes\Sigma$, where the marginal covariance $\Sigma$ has diagonal entries $1/2$. This uses the maximizing-law inequality with $r\to4/3$. The theorem's separate choice of an initial optimizer for a general high-energy set is not needed here.

For clarity, if $U,V$ are two centred Gaussians of variance $1/2$, then
$$
 \operatorname{Cov}(1_{|U|\le1},1_{|V|\le1})\ge0
$$
with equality precisely at zero correlation. For $0<|\rho|<1$ the conditional probability of $|V|\le1$ given $U=u$ is strictly decreasing in $|u|>0$. This follows by differentiating the integral of a symmetric strictly decreasing Gaussian density over a translated interval, since the conditional mean is $\rho u$ and conditional variance is constant. The mean conditional probability is strictly greater inside $|U|\le1$ than outside, giving positive covariance. At $|\rho|=1$ the events coincide. At zero correlation use independence.

Thus the covariances of the indicators for every pair of prime coordinates are bounded below by $-o(1)$ uniformly, by compactness, subsequences and the zero Gaussian boundary masses. Their average tends to zero by (3). Their mean absolute value also tends to zero. Outside $o(P^2)$ ordered pairs the covariance tends uniformly to zero, by choosing a slowly vanishing threshold. For every fixed $d$ a union bound removes $o(P^d)$ ordered tuples with a bad pair. Every subsequential Gaussian limit on the remaining tuples must have diagonal $\Sigma$, so (1) follows. Uniformity here and in (2) may be expressed by taking any sequence among the retained tuples in the corresponding bounded-Lipschitz metric.

One may adjoin any fixed number of tight real coordinates satisfying the approximate additive identity, with the following qualification. The new block can have its own correlated Gaussian limit, but is independent of the typical prime block in each subsequential limit after a further $o(1)$ deletion of tuples. Indeed for any nondegenerate scalar limiting coordinate $U$, use an interval centred at its limiting mean and of radius its limiting standard deviation. Its indicator has covariance $o(1)$ with $Y$ by (3) and Cauchy–Schwarz. The preceding nonnegativity and strictness argument works with different interval radii too, so correlations with all but $o(P)$ primes vanish in the limit. Degenerate coordinates need no argument. To phrase this independently of a chosen limit, if a positive fraction had joint law a fixed distance from the product of the two marginal laws, first pass to a subsequence on which the adjoined block converges and apply the argument there, a contradiction.

## 4. Conditioning on the full shift

Given $h$ of the stated law draw $x,y$ independently with law $\nu_h$ and use the quadruple
$$
 (X_1,X_2,X_3,X_4)=(x+h,y,x,y+h).
$$
This has precisely law $\Pi$ by multiplication of the weights. Under (1) the two midpoint vectors $C_h(x)$ and $C_h(y)$ and the difference $Z(x+h)-Z(x)$ converge to three independent centred Gaussians with covariances $I_d/3,I_d/3,2I_d/3$. Indeed the slot vectors $(1,0,1,0)/2$, $(0,1,0,1)/2$ and $(1,0,-1,0)$ have mutually orthogonal projections under $P_H$ of squared lengths $1/2,1/2,1$. Tightness and the diverging periods imply
$$
 \Pr_{h,x}\big(Z(x+h)-Z(x)\ne H_h\big)=o(1). \tag{4}
$$
This gives the first convergence for $H_h$ and preserves the joint limit.

For any bounded continuous real test $\phi$ on $\mathbb R^d$, write $I_h=\int\phi(C_h(x))\,d\nu_h(x)$, and $I$ for its Gaussian expectation at covariance $I_d/3$. The joint convergence gives $\mathbb E_h I_h\to I$ and, by conditional independence,
$$
 \mathbb E_h I_h^2
  =\mathbb E_{h,x,y}\phi(C_h(x))\phi(C_h(y))\longrightarrow I^2 .
$$
Thus $I_h\to I$ in mean square. This implies weak convergence in probability of the conditional laws. For instance, take a countable convergence-determining class of bounded continuous tests and pass on any subsequence to a further subsequence with simultaneous almost sure convergence of all the tests by diagonal extraction. Equivalently, on a large compact ball take a finite uniform net for bounded Lipschitz tests, using the tight unconditional law to bound the probability of large conditional tail mass. Finally (4) and Markov replace $C_h(x)$ by $Z(x)+H_h/2$ in conditional probability. This proves (2). All statements are about fixed numbers of coordinates. They do not give independent arithmetic digits at the resolution of a single residue.
