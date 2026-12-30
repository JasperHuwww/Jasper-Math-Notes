# Nested optimizing supports, maximal widths and synchronized prime coordinates

Local proof draft, 2026-12-27. The hypothesis here is approach to the **two-digit** coefficient, not to the weaker integrated coefficient excluded by [the adaptive argument](adaptive-prime-slicing.md). The new point is that one can impose vertex tests before changing the optimizing exponent. Reoptimization on the retained vertices attains the limiting value at every lower parameter. We use this to force a universal width on a whole interval of primes and align the actual arithmetic coordinates on a nested chain.

## 1. Hypothesis and conclusions

Use $L,\ell,V,m,a,K,C_2,\beta_L$ of [the common vertex estimate](common-vertex-slicing.md), with $n=L/\ell$. Consider a sequence of sets satisfying the half-occupancy condition there and
$$
 \log |A|/\log N\ \ge\
 m-\frac{4c_*}{121\ell}
 -\frac{c_*V}{121\ell^2}-\frac{C_2}{\ell^2}-o(\ell^{-2}).\tag{1}
$$
**Later status.** The [rank obstruction](noisy-rank-gap.md) excludes (1), and the [growing-band proof](growing-rank-gap.md) gives a stronger bound. We retain the deductions from (1) as conditional arguments. The one-prime upper width in §3 only uses the stated local inputs. Put
$$
 b(t)=-a\log t,\quad 0<t<1/2,\qquad
 \beta(b)=\beta_L+b/\ell^2,\qquad
 s_*(p)=\frac{p^2}{4\sqrt{\log\ell}}.
$$

For any fixed finite list $0<t_1<\cdots<t_k<1/2$ one can choose nested nonempty subsets of $A$ and on them optimizing probabilities $\mu_i$ at $\beta(b(t_i))$, whose positive supports $B_i$ are themselves nested. The $i$-th optimization is on a subset of the previous support, and need not optimize on all of $A$. With $D_i$ the gcd of the nonzero differences in $B_i$,
$$
 \log |B_i|=H(\mu_i)+o(L)=m(1-2t_i)L+o(L),\qquad
 \log D_i=2t_i L+o(L). \tag{2}
$$
For each $i$, apart from $o(n)$ exceptions in $(L/\ell,L]$, all primes below $t_i L$ have $p^2\mid D_i$ and all primes above $t_i L$ have $p\nmid D_i$. The thresholds refer to the current layer. In particular $D_i\mid D_{i+1}$.

There is one choice of unit multiplier $a_p$ and centre $c_p\bmod p^2$ per prime in $(t_1 L,L/2]$, independent of the active layer, such that outside $o(n)$ primes, for **every** $i$ with $t_i L<p\le L/2$,
$$
 \sum_{x\bmod p^2}\left|
 \Pr_{\mu_i}(X\equiv x\bmod p^2)
  -\frac1{s_*(p)}g\left(\frac{[a_p x-c_p]_{p^2}}{s_*(p)}\right)
 \right|=o(1),\qquad g(z)=\pi^{-1/2}e^{-z^2}. \tag{3}
$$
All errors here can be made uniform outside the exceptional lists. In particular a prime that remains above the threshold in successive layers keeps its normalized arithmetic Gaussian. The upper endpoint $L/2$ is important to the proof. A later threshold can approach a given prime from below only up to this endpoint.

## 2. Passing saturation to smaller supports

Choose the common vertex set $S$ of [the two-digit proof, §4](common-vertex-slicing.md). Its construction is valid under (1) by the three-prime energy alternative. Use the notation $F_T$ there for each nonempty $T\subseteq S$ and set $G_T(b)=\ell^2 F_T(\beta(b))/L$. Define
$$
 \Psi(b)=m\int_0^b(1-2e^{-u/a})_+\,du,\qquad b\ge0 .
$$
For every fixed $0\le b_1\le b_2$ and every sequence $T\subseteq S$,
$$
 \limsup (G_T(b_2)-G_T(b_1))\le\Psi(b_2)-\Psi(b_1),\qquad G_T(0)=0
 \quad\text{eventually}. \tag{4}
$$
Indeed the proof of (8) in the two-digit note works for every such $T$, and the derivative bound integrates on each fixed interval. The set $T$ in (4) is unchanged across the interval.

We have $G_S(b)\to\Psi(b)$ pointwise. To see the lower bound, (1) and the [energy alternative](three-prime-energy.md) give
$$
 \ell^2(\log\rho+\beta_L\log M)/L
 \ge -ma(1+\log2)-o(1).
$$
Hence $G_S(B)\ge mB-ma(1+\log2)-o(1)$ for each fixed $B>b$ by the transferred uniform test (7) of the two-digit proof. Subtract (4) on $[b,B]$, then let $B\to\infty$.

Say $T$ attains the limit at $b$ if $G_T(b)\to\Psi(b)$. Two consequences will be used repeatedly.

* Any such $T$ attains the limit at every $0\le b'\le b$, by (4).
* If $\mu$ is an optimizer on $T$ at $b$ and $U\subseteq T$ has $\mu(U)\ge\exp(-o(L/\ell^2))$, then $U$ also attains the limit at $b$. Indeed the one-slot Fourier Hölder argument of [the common-law inverse, (6)](sharp-slicing-inverse.md) gives
$$
 F_U(\beta(b))\ge F_T(\beta(b))+(1+\beta(b))\log\mu(U).
$$
The exponent is $4-4/r=1+\beta(b)$ for $r=4/(3-\beta(b))$. In particular the positive support itself attains the same value.

This allows conditioning on a single vertex test of even moderately small probability. No probability lower bound for all four vertices passing the same test together is necessary.

## 3. Size, gcd and the range of possible widths

Suppose $T\subseteq S$ attains the limit at $b=b(t)$ for a fixed $0<t<1/2$, and let $\mu$ be any optimizer there with positive support $B$. The subgradient $H(\mu)/L$ is bounded below by the secants from $b-h$, whose limits are those of $\Psi$. Let $h\downarrow0$. This gives the lower bound $m(1-2t)-o(1)$. The upper bound on $\log|B|/L$ follows from the forced prime squares up to $(t-\epsilon)L$ and the three-prime estimate on the indices, for each fixed $\epsilon>0$. Reindexing by the full difference gcd loses at most $O(L)$ prime factors in a band of polynomial size, so the estimate also gives $\log D_B/L\le2t+o(1)$. The forced squares give the reverse inequality. This proves (2). The counts of exceptional primes follow by subtraction of the log product up to $(t-\epsilon)L$ from $\log D_B$, followed by $\epsilon\downarrow0$, since $\log p\sim\ell$ on the tested list.

At all nonconstant primes of $(t L,L/2]$ the first-residue cap vanishes uniformly by [the dichotomy](optimizer-small-primes.md). Write $q=p^2$, $u=\log p$ and $\sigma_p$ for the image law modulo $q$. The hypotheses of [the bounded remainder, §8](sharp-slicing-next-term.md) are met, since the four-indicator bound gives $\mathcal E(\sigma_p^{(3-\beta(b))/4})\ge1$ and $\beta(b)=c_* /(2u-\tfrac12\log\log u)+O_t(u^{-2})$. There is a sorted Gaussian scale $s_p\asymp_t s_*(p)$. In fact
$$
 (tL/p)^2-o(1)\le s_p/s_*(p)\le1+o(1). \tag{5}
$$
Here are details because the projected law need not be a single-prime optimizer. The comparison and density estimates in [the integrated proof, (4)](sharp-slicing-constant.md) apply by the bounded-remainder argument just cited, which requires only the tilted lower bound and cap. The [direct radius and entropy proof](sharp-slicing-radius.md) gives the upper width bound and $H(\sigma_p)\le\log s_p+\frac12\log(\pi e)+o(1)$. To get the needed entropy lower bound, project the quadruple law to this prime square, with joint entropy $H_4$. Its marginals are $\sigma_p$. The four-indicator bound gives $H_4\ge(3-\beta(b))H(\sigma_p)$, and comparison to the probability proportional to $\prod \sigma_p(x_j)^{3/4}$ on the equation gives
$$
 H_4\le 3H(\sigma_p)+\log W,\qquad W=\mathcal E(\sigma_p^{3/4})\le\kappa+o(1/u).
$$
Thus $H(\sigma_p)\ge c_*/\beta(b)-o(1)$. Expand $c_*/\beta(b)=2\ell-V/2+K+2\log t+o(1)$ and subtract $\frac12\log(\pi e)$. This gives (5). By [the arithmetic ordering theorem, §§2–4](sharp-slicing-arithmetic.md) the same scale describes the actual law up to a unit affine map and $o(1)$ in total absolute mass.

## 4. Every active width is maximal outside a vanishing fraction

For any $T,\mu,t$ of §3 we claim
$$
 s_p/s_*(p)=1+o(1)\qquad(t L<p\le L/2)
 \tag{6}
$$
outside $o(n)$ primes. If this fails, pass to a subsequence and a fixed $\delta>0$ with at least $\delta n$ nonconstant primes having $s_p\le(1-\delta)s_*(p)$ (decrease $\delta$ if necessary). Partition $(t,1/2]$ into finitely many intervals $(v,w]$ short enough that $(v/w)^2>1-\delta/3$. Some interval contains $\gg_\delta n$ such primes after passing to a subsequence, denoted by $\mathcal R$.

For each $p\in\mathcal R$ take $I_p$ to be the $\lfloor 2(1-\delta)s_*(p)\rfloor$ largest atoms of $\sigma_p$. By Gaussian convergence in sorted order its mass is at least $G(1)-o(1)$, with $G(z)=\int_{-z}^z g(x)\,dx$. Define
$$
 H(x)=|\mathcal R|^{-1}\sum_{p\in\mathcal R}1_{x\bmod p^2\in I_p}.
$$
For any sufficiently small fixed $\eta>0$, the subset $U\subseteq B$ where $H(x)\ge G(1)-\eta$ has probability bounded below by a positive constant depending on $\eta$, by averaging. Hence $U$ attains the limit at $b(v)\le b(t)$. Optimize on $U$ at $b(v)$. At all but $o(n)$ primes of $\mathcal R$ this new law has a Gaussian scale at least $(1-\delta/3-o(1))s_*(p)$ by (5) with $t=v$. Even the heaviest list of $|I_p|$ atoms has mass at most
$$
 G\big((1-\delta)/(1-\delta/3)\big)+o(1)<G(1).
$$
The proportion of exceptions tends to zero within $\mathcal R$. This contradicts the defining inequality on every vertex of $U$ for small enough $\eta$. This proves (6).

## 5. Aligning the coordinates on successive supports

Start with $T_1=S$. Take an optimizer $\mu_i$ on $T_i$ at $b(t_i)$. For all good primes in $(t_i L,L/2]$ choose an arithmetic representation as in §3, replacing the scale by $s_*(p)$ using (6). The change in total absolute mass is $o(1)$ by Gaussian dilation continuity and the discrete Riemann sums. Denote the multipliers and centres by $a_{i,p},c_{i,p}$.

If $i<k$, let $\mathcal R_i$ be these good primes in $(t_{i+1} L,L/2]$. It has size $(1/2-t_{i+1}+o(1))n$. Use the intervals
$$
 I_{i,p}=\{x:|[a_{i,p}x-c_{i,p}]_{p^2}|\le\lfloor s_*(p)\rfloor\}.
$$
Their average hit probability under $\mu_i$ tends to $G(1)$. Take $T_{i+1}\subseteq B_i$ where the hit fraction is at least $G(1)-\eta_N$, with $\eta_N\downarrow0$ sufficiently slowly that the subset has probability $\ge\exp(-o(L/\ell^2))$. For example take $\eta_N$ at least twice the absolute error of the mean and at least $1/\ell$. By §2 this set attains the limit at $b(t_{i+1})$. Choose the next optimizer as prescribed.

At good primes of both laws in this range, no list of $2\lfloor s_*(p)\rfloor+1$ points has mass more than $G(1)+o(1)$ under $\mu_{i+1}$. On average $I_{i,p}$ achieves this bound up to $o(1)$ by the pointwise condition defining $T_{i+1}$. Therefore outside $o(n)$ primes its individual mass is $G(1)+o(1)$. In the new coordinates $I_{i,p}$ must differ from $I_{i+1,p}$ by only $o(s_*(p))$ points. Indeed if a fixed fraction is missing from the central interval then a positive fraction is missing at distance $\le (1-\epsilon)s_*(p)$ for some fixed $\epsilon>0$. Every replacement outside the interval has strictly lower Gaussian density, with a fixed gap for these inner missing points after multiplication by the scale. This contradicts near-maximal mass.

Two unit progressions of the same length $l=o(p^2)$ tending to infinity with intersection $l-o(l)$ have the same step up to sign. In one ordering at most $j=o(l)$ points are lost. Each integer $1\le h\le l-2j-1$ occurs as the difference of indices of two retained points, by counting the $l-h$ pairs. Thus the centred multiples of the step ratio by all these integers have absolute value at most $l-1$. There is no wrap in successive additions since $3l<p^2$. The centred step ratio is then a nonzero integer of absolute value at most $(l-1)/(l-2j-1)<2$, as claimed. After a sign choice the centres differ by $o(s_*(p))$ modulo $p^2$ by the intersection size. Gaussian translation by that difference changes total absolute mass by $o(1)$. As the chain has fixed finite length, the first layer's coordinates work for every subsequent active layer, proving (3).

This constructs nested populations with aligned **one-prime** laws. It does not assert independence over the full list, equality of optimizers on the unrestricted population, or preservation of a phase once a prime lies below a layer's threshold.
