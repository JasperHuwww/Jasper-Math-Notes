# Sharp dependence on the individual rates in the binary word model

[Proof, provisional, priority independent review] We determine the optimal **logarithmic** scale up to constant factors at every list of rates. The lower bound on hitting extends to general product channels without a bound on the alphabet sizes. This replaces the fourth-power estimate in [word gradient](word-gradient.md) with an optimized use of the same relative entropy.

## 1. Product channels

Sample $X$ on a product of $k\ge1$ finite probability spaces. Given $X$, draw the coordinates of $Y$ independently by arbitrary channels $K_i(X_i,\cdot)$, possibly with different input and output alphabets. Suppose
$$
          K_i(x,y)\ge b_i K_i(x',y)\qquad(0<b_i\le1)
$$
for all input letters on the support and all output letters. Discard unused letters. Define
$$
    b_*=\min_i b_i,\quad J=\log(e/b_*),\quad
    D(\lambda)=\left(\sum_i\log_+^2(\lambda/b_i)\right)^{1/2}.
$$
For $0<\eta\le1$ let $\lambda$ be the unique solution above $b_*$ to
$$
                            \lambda D(\lambda)=\eta .              \tag{1}
$$
This continuous product starts at zero and increases strictly to infinity. For $\eta=0$ set $\lambda=b_*$. Write $D=D(\lambda)$. We always have $b_*\le\lambda\le e$.

If the sets $A,B$ satisfy $\Pr(Y\in A),\Pr(X\in B)\ge a>0$ with sum at least $1-\eta$, then
$$
       \boxed{\quad\beta=\Pr(Y\in A,X\in B)
                 \ge \exp\big(-C_a(J+\eta D)\big).\quad}           \tag{2}
$$
There is no dimension factor in the logarithmic term $J$.

## 2. A one-sided bound on arbitrary finite products

For $0\le f\le1$ define
$$
   G_f(x)^2=\sum_i \mathbb E_{v\sim\mu_i}
                  (f(x)-f(x^{i\to v}))_+^2 ,
$$
where $\mu_i$ is the input marginal. Then
$$
                      \operatorname{Var} f\le\pi\mathbb E G_f .   \tag{3}
$$
With $E_i$ resampling coordinate $i$ and $T_t=\prod_i(tI+(1-t)E_i)$, differentiation of the commuting factors gives
$$
 \operatorname{Var} f=\int_0^1\sum_i
                     \langle f,(I-E_i)T_t f\rangle\,dt/t .
$$
By interchanging the old and new letters, each summand equals the expectation of the positive drop of $f$ times the signed drop of $T_t f$. Fix $x$ and draw $Z$ from the product with marginals $\nu_i=t\delta_{x_i}+(1-t)\mu_i$. Put $g_i(u)=\mathbb E[f(Z)\mid Z_i=u]$. The sum of $\operatorname{Var}_{\nu_i}g_i$ is at most one by orthogonal projection. The mixture variance formula gives
$$
       \operatorname{Var}_{\nu_i}g_i
          \ge t(1-t)\mathbb E_{\mu_i}(g_i(x_i)-g_i(v))^2.
$$
The corresponding drop in $T_t f$ is $t$ times this difference. Thus the sum of mean squared signed drops of $T_t f$ is at most $t/(1-t)$. Cauchy and integration of $1/\sqrt{t(1-t)}$ prove (3).

## 3. Using the full entropy function

Write $F(x)=\Pr(Y\in A\mid X=x)$ and $H=-\log F$. At fixed $x$, condition the independent outputs on success in $A$. The resulting law has relative entropy $H(x)$ against the original product law. Its marginal divergences $I_i$ sum to at most $H(x)$, since the difference is the divergence against the product of the new marginals.

For each replacement $v$ at coordinate $i$ consider the randomized bit with acceptance probability
$$
                 b_i K_i(v,y)/K_i(x_i,y)
$$
at output letter $y$. This is in $[0,1]$. Before conditioning it has mean $b_i$, and after conditioning its mean is $b_i F(x^{i\to v})/F(x)$ by change of measure. Passing to this bit decreases divergence by the log-sum inequality. Thus with $d=(H(x)-H(x^{i\to v}))_+$ and
$$
                      \Phi(d)=(d-1)e^d+1
$$
we have $I_i\ge b_i\Phi(d)$. For a positive drop this follows from binary divergence by bounding the complement term below by $b_i-b_i e^d$, and a zero drop is automatic. This also handles $b_i=1$ since then every drop vanishes.

For every $\lambda>0$,
$$
        d^2\le 2b_i\Phi(d)/\lambda+\log_+^2(\lambda/b_i).
$$
Indeed the derivative of the left side minus the first term on the right is $2d(1-b_i e^d/\lambda)$. The maximum is reached at $d=\log_+(\lambda/b_i)$ where the subtracted term is nonnegative. Taking the mean over replacements and summing gives the pointwise estimate
$$
                       G_H(x)^2\le 2H(x)/\lambda+D^2 .           \tag{4}
$$
Every single-letter jump in $H$ has absolute value at most $\log(1/b_*)$ by the two ratio inequalities.

## 4. Clipping

Let $L=C'_a(J+\eta D)$ with $C'_a$ large. Suppose $\beta<e^{-3L}$. Use $f=\min(1,(2H/L-1)_+)$. The region $H<L/2$ has probability at least $\Pr(Y\in A)-e^{-L/2}$ by the mean of $F$. The region $H>2L$ has probability at least $\Pr(X\in B)-e^{2L}\beta$. Both probabilities exceed $a/2$, so $\operatorname{Var} f\ge a^2/4$. The region between has probability at most $\eta+2e^{-L/2}$. Every positive drop of $f$ must start there by the jump bound. Equations (3) and (4) yield
$$
             a^2/4\le 2\pi(\eta+2e^{-L/2})
                          \left(2/\sqrt{\lambda L}+D/L\right).
$$
For the $\eta$ term use $\eta^2/\lambda=\eta D\le L/C'_a$. For the exponential term use $\lambda\ge b_*$ and $D\le1/b_*$. Both contributions are arbitrarily small for large enough $C'_a$ uniformly in all parameters except $a$. This contradiction proves (2).

## 5. Sharpness on binary cubes at any rates

Let $X$ be uniform on the sign cube and $Y$ obtained by independent flips of rates $0<p_i\le1/2$. Take $b_i=p_i$ in §§1–4, valid since $p_i/(1-p_i)\ge p_i$. Write $\beta_*$ for the minimum of $\Pr(X\in B,Y\in -B)$ over all marks $B$ of density at least $(1-\eta)/2$, where $(1-\eta)/2\ge a>0$. Then
$$
                  \boxed{\quad -\log\beta_*=\Theta_a(J+\eta D).\quad}   \tag{5}
$$
The same order holds for the minimum over arbitrary pairs with the hypotheses of §1, because the exhibited opposite sets are admissible.

The mark fixing a single bit of rate $b_*$ gives $\beta=b_*/2$. This suffices when $\eta D\le8J$. Otherwise put $u_i=\log_+(\lambda/p_i)$, $Z(x)=\sum u_i x_i$ and $h=\eta D/8$. Thus $\max_i u_i\le J<h$ and $\|u\|_2=D$. The weighted halfspace $B=\{Z>h\}$ has sufficient density. In fact
$$
                \Pr(|Z|\le h)\le 2h\int_{-1/h}^{1/h}
                            \prod_i|\cos(tu_i)|\,dt
                       \le 2\sqrt{2\pi}\,h/D\le\eta .
$$
For the first inequality use
$$
   \left(\frac{\sin(y/(2h))}{y/(2h)}\right)^2
       = h\int_{-1/h}^{1/h}(1-h|t|)e^{ity}\,dt ,
$$
which is at least $1/2$ on $[-h,h]$. For the second, use $|\cos x|\le e^{-x^2/2}$ on $[-1,1]$, by integrating $-\tan x$ and symmetry.

A hit requires $(Z(X)-Z(Y))/2>h$. For $\theta=1/8$ the log moment generating function of this half-difference is
$$
   \sum_i\log(1+p_i(\cosh(\theta u_i)-1))
     \le\frac{\theta^2}{2}\sum_i p_i u_i^2 e^{u_i}
     =\frac{\theta^2}{2}\lambda D^2 .
$$
Here $\cosh x-1\le x^2e^{|x|}/2$ by Taylor's formula, and only positive $u_i$ matter. Markov's inequality and (1) give $\beta\le\exp(-\eta D/128)$. This proves (5).

## 6. Original star words

At the original binary star rates $p_i=1/(2m_i)$, the crossed word pair has the law of $(X,-Y)$. The single-mark four-position hit $Q$ with repetitions satisfies $\beta^4\le Q\le\beta$ by [word sphere §3](word-sphere.md), so its optimal negative logarithm has exactly the order (5) at each pivot. The same holds for two disjoint marks each required to have that density, using $B,-B$ in the examples. The mark need not cover any part of the central interval. Since $\beta$ is defined for a single mark, the two-mark statement follows for the sum by the lower bound on either mark and by the symmetric example for the upper bound. In the single-bit example that sum of crossed probabilities is $b_*\le1/2$. In the halfspace regime one may still use the single bit when $\eta D$ is below a sufficiently large absolute constant to absorb the factor two.

For equal rates $p$ one may describe the solution of (1) without solving an equation. Put $u=\log(\lambda/p)$, so $u e^u=\eta/(p\sqrt k)$. For $x=u e^u$ we have $u\le \log(1+x)\le 2u$ since $1+ue^u\ge e^u$ and $1+ue^u\le(1+u)e^u$. Thus the second term is comparable to
$$
                    \eta\sqrt k\log(1+\eta/(p\sqrt k)).
$$
The general formula keeps the individual rates instead of using only their total reciprocal budget. It is specific to the indicated product experiment, with no conclusion that an arbitrary test in a cyclic section model reduces to these words.


## 7. Numerical checks

[Data] [check_channel_gradient.py](check_channel_gradient.py), seed 11571066, checked (3) on 2,179 input tests and (4), the entropy budget and the jump limit on 48,593 input-output-event pairs. The examples include varying finite input and output alphabets, nonuniform marginals and a binary example with rates $0.001,0.2,0.5$. There were 24 nontrivial halfspace tests at equal rates with dimensions 32,768 through 200,000, using integer binomial counts for the central interval and floating-point checks of the log moment bound. The general upper and lower bounds rely on the analytic arguments.

