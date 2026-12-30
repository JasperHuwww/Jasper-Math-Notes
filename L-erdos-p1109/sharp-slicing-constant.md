# The constant in the single-prime threshold and an integrated energy bound

Local proof draft, 2026-12-27. The local argument refines [the bounded remainder](sharp-slicing-next-term.md) using [a direct radius estimate](sharp-slicing-radius.md), with an alternative proof via Christ's sharpened Hausdorff–Young inequality. The passage to integers uses [the forced congruences of an optimizer](optimizer-small-primes.md). It exploits the variation of the optimum with its parameter. Merely applying the single-prime estimate once would miss a term of order $(\log\log N)^{-2}$ in the final exponent.

## 1. Statements

Put
$$
 \kappa=\frac4{3\sqrt3},\quad c_*=-\log\kappa,\quad
 g(x)=\pi^{-1/2}e^{-x^2},\quad
 h_g=\tfrac12\log(\pi e),\qquad K=h_g-\log4.
$$
All logarithms are natural. For a large odd prime $p$, set $q=p^2$, $u=\log p$ and $v=\log\log u$. Consider the least $\beta\in[0,1]$ for which a probability $\sigma$ on $\mathbb Z/q$ with at most $q/2$ occupied classes and maximum first-residue mass at most the small fixed $\delta_0$ of [the bounded remainder, §1](sharp-slicing-next-term.md) satisfies $\mathcal E(\sigma^{(3-\beta)/4})\ge1$. Then
$$
 \boxed{\quad\beta_{\rm loc}(p)=\frac{c_*}{2u-v/2+K+o(1)}.\quad} \tag{1}
$$
This holds also with the support required to be disjoint from its negative. Here $K=-0.3139294181\ldots$.

For $A\subseteq[1,N]$ nonempty with all sums squarefree including doubles, let $M=|A|$, $L=\log(2N)$, $\ell=\log L$, $V=\log\log\ell$, and $m_*=8/11$. The consequence for the size problem is
$$
 \boxed{\quad
 \frac{\log M}{\log N}\le
 \frac8{11}-\frac{4c_*}{121\ell}
 -\frac{c_* V}{121\ell^2}
 -\frac{C_{\rm int}+o(1)}{\ell^2},
 \qquad
 C_{\rm int}=\frac{2c_*}{121}\left(2-K-\frac{c_*}{11}\right)
 =0.00990342426\ldots .
 \quad} \tag{2}
$$
The single-prime threshold is matched by local examples. The coefficient in (2) is a one-sided bound. No sharpness is asserted for the original problem.

## 2. At the first transition the exponent derivative is entropy

Take $\beta=\beta_{\rm loc}(p)$ and a maximizing probability at that parameter. The feasible set is compact and the maximum is continuous in the parameter. By [the bounded remainder, (9)](sharp-slicing-next-term.md),
$$
 \beta=\frac{c_*}{2u-v/2}+O(u^{-2}).
$$
Thus the maximum equals one. At any maximizer $\sigma$ the first-residue cap is eventually slack, since the argument of §2 of that note gives a vanishing largest first-residue mass along every such sequence. Keep the positive support fixed. With $\alpha=(3-\beta)/4$, the law on compatible quadruples proportional to $\prod\sigma(x_i)^\alpha$ has all marginals $\sigma$. Indeed vary one positive atom by a factor $1+t$ and renormalize. The first derivative of the log energy is $4\alpha$ times the difference between the corresponding marginal and the atom, which vanishes. Reflection avoidance, when imposed, is unchanged by the variation.

For this fixed law on vertices, $b\mapsto\log\mathcal E(\sigma^{(3-b)/4})$ is convex, being a log sum of exponentials on the positive support. Its derivative at $\beta$ is $H(\sigma)$ by the preceding marginal identity. Writing $W=\mathcal E(\sigma^{3/4})$, the tangent inequality gives
$$
 0\le \log W+\beta H(\sigma). \tag{3}
$$
In particular this does not require a uniform Taylor expansion in the smallest positive atom.

We recall the precise inputs already proved in [the bounded remainder, §§3, 8](sharp-slicing-next-term.md). Pass to subsequences if needed. There are a probability $\bar\tau$ obtained by restricting and normalizing $\sigma$ and a scale $s$ such that
$$
 \begin{gathered}
 \|\bar\tau-\sigma\|_1=O(v/u),\qquad
 q/s\asymp\sqrt{\log u},\qquad F(x)=s\bar\tau^*(sx)\longrightarrow g(x)\text{ in }L^1,\\
 \kappa-O(v/u)\le W\le\mathcal E_{\mathbb R}(F^{3/4})+o(1/u)
 \le\kappa+o(1/u).
 \end{gathered}\tag{4}
$$
The rearrangement assigns unit length to each atom before scaling, in even decreasing order. Thus $F$ and $F_\sigma(x)=s\sigma^*(sx)$ vanish outside $[-D,D]$, $D=q/(4s)$. The factor four uses the half-support condition and the two sides of the rearrangement.

## 3. The sharp leading radius of the missing Gaussian tail

We claim
$$
 D\ge(1-o(1))\sqrt{\log u},\qquad
 H(\sigma)\le\log s+h_g+o(1). \tag{5}
$$
For a direct proof apply [the one-sided variation, (1)–(2)](sharp-slicing-radius.md) with $F$ from (4) and $U=F_\sigma$. The distance $\|U-F\|_1=O(v/u)$ follows by contraction of rearrangement. That proof propagates a Gaussian lower bound from $r/3+2$ to $r$ and uses the tail recursion for the second moment.

Here is an alternative verification. Use Christ, [A sharpened Hausdorff–Young inequality, Theorem 1.1](https://arxiv.org/pdf/1406.1210#page=2) with exponent $4/3$ in dimension one. Plancherel gives $\|\widehat f\|_4^4=\mathcal E_{\mathbb R}(f)$ for the nonnegative input $f=F^{3/4}$, and the sharp fourth power is $\kappa$. By (4) there is a Gaussian probability density $G(x)=(a/\pi)^{1/2}e^{-a(x-b)^2}$ such that
$$
 \|f-G^{3/4}\|_{4/3}=O(\sqrt{v/u}).
$$
Indeed one can take absolute values and normalize with at most a factor two cost in distance. Hence $\|F-G\|_1=O(\sqrt{v/u})$ by Hölder. We have $a\to1$ and $b\to0$ by convergence of the distribution functions to that of $g$. Decreasing rearrangement contracts $L^1$ distance, so $\|F_\sigma-G\|_1=O(\sqrt{v/u})$. Since $D^2=O(\log u)$, comparison on $[-D,D]$ gives
$$
 \int x^2 F_\sigma(x)\,dx\le \int x^2 G(x)\,dx+O(D^2\sqrt{v/u})\le\tfrac12+o(1).
$$
The entropy bound in (5) follows by nonnegativity of the relative entropy of $F_\sigma$ from $g$, since the differential entropy of $F_\sigma$ is $H(\sigma)-\log s$.

To prove the radius bound we need more than the distance to a Gaussian alone. Suppose along a subsequence $D\le(1-\epsilon)\sqrt{\log u}$ for a fixed $\epsilon>0$. Set $I=[D+1,D+2]$ and let $J$ be the four-linear energy with $1_I$ in the first slot and $f$ in the other three. Replacing the three inputs by $G^{3/4}$ changes $J$ by $O(\sqrt{v/u})$ by Young. The resulting integral is
$$
 c(a)\int_I e^{-a(x-b)^2/4}\,dx
 \ge u^{-(1-\epsilon)^2/4-o(1)}
$$
by convolution of three Gaussians, with $c(a)$ bounded above and below by positive constants. Thus $J\ge u^{-(1-\epsilon)^2/4-o(1)}$. The error is smaller even at the endpoint exponent $1/4$.

Add the input $t1_I$ to $f$, $0\le t\le1$. The supports are disjoint, and the sharp real inequality, nonnegativity and symmetry give
$$
 \mathcal E_{\mathbb R}(f)+4tJ
 \le\mathcal E_{\mathbb R}(f+t1_I)
 \le\kappa(1+t^{4/3})^3\le\kappa+7\kappa t^{4/3}.
$$
Since $J\le1$ by Young, take $t=(J/4)^3$. This forces a deficit at least a positive constant times $J^4$, contradicting the $O(v/u)$ upper bound in (4). This proves (5).

Combining (3)–(5) now yields
$$
 c_*\le\beta\big(2u-v/2-\log4+h_g+o(1)\big).
 \tag{6}
$$
Here the $o(1/u)$ additive error in $\log W$ becomes $o(1)$ in the denominator since $\beta\asymp1/u$.

## 4. Matching examples with reflection avoidance

Take $j_0=\lfloor q/4\rfloor$, $r=j_0-1$, $R=\sqrt{\log u+2\log\log u}$ and $s=r/R$. On $|j-j_0|\le r$ take mass proportional to $s^{-1}g((j-j_0)/s)$ and zero elsewhere. For odd squares $q\equiv1\bmod4$, this support is strictly inside $(0,q/2)$, so there is no wrap of sums or overlap with the reflection. The first-residue cap is $O(1/p+1/s)$ by unimodality.

Uniformly for $\beta=c_* /(2u-v/2)+O(u^{-2})$ with $\alpha=(3-\beta)/4$,
$$
 \mathcal E(\sigma^\alpha)
 =s^\beta\big(\mathcal E_{\mathbb R}(g^\alpha)+o(1/u)\big).
$$
In fact the full grid errors in normalization and the three-variable Gaussian integral are $O(1/s)$ by the derivative estimate of [the bounded remainder, §6](sharp-slicing-next-term.md). To restrict to the indicated interval, a removed grid cell has at least one of the four scaled coordinates outside $[-R+3/s,R-3/s]$ throughout the cell. The real integrand is proportional to $\exp(-\alpha\sum x_i^2)$ on $x_1+x_2=x_3+x_4$, and each coordinate has marginal density proportional to $\exp(-4\alpha x^2/3)$. Thus the omitted integral is $O(\exp(-(4\alpha/3)(R-3/s)^2))=o(1/u)$ by a union bound. Normalization has the same error bound.

Direct Gaussian integration gives
$$
 \mathcal E_{\mathbb R}(g^\alpha)=\frac{\pi^{3/2-2\alpha}}{2\alpha^{3/2}},
 \qquad
 \log\mathcal E_{\mathbb R}(g^\alpha)=-c_*+\beta h_g+O(\beta^2).
$$
Hence the log energy is $-c_*+\beta(2u-v/2+K)+o(1/u)$. For every fixed $\epsilon>0$, taking $\beta=c_* /(2u-v/2+K-\epsilon)$ makes it positive eventually. Together with (6) this proves (1) for both support conditions.

## 5. Integrating the support loss over the optimizing parameter

For a fixed nonempty $A$ as in §1 put
$$
 F_A(\beta)=\max_{\mu\text{ probability on }A}
       \log\mathcal E_{\mathbb Z}(\mu^{(3-\beta)/4}).
$$
This is convex as the maximum of convex functions. It is finite and locally Lipschitz for $\beta<3$, since $A$ is finite, all exponents are positive and point masses give value zero. At each differentiability point $F_A'(\beta)=H(\mu)$ for **every** maximizer. Indeed each active log energy touches $F_A$ from below, and its derivative is the entropy by the same variation as in §2. In particular $0\le F_A'(\beta)\le\log M$ almost everywhere. Ordinary Young gives $F_A(0)=0$.

Set
$$
 \beta_L=\frac{c_*}{2\ell-V/2+K},\qquad \beta(b)=\beta_L+b/\ell^2 .
$$
For each fixed $b\in\mathbb R$ and each fixed $0<t<\exp(-2b/c_*)$, all sufficiently large $N$ have
$$
 p_0\le p\le tL \quad\Longrightarrow\quad
 \beta(b)<\beta_{\rm loc}(p).
$$
Indeed $c_*/\beta(b)=2\ell-V/2+K-4b/c_*+o(1)$, whereas the denominator of (1) at $u=\log(tL)$ is $2\ell-V/2+K+2\log t+o(1)$. The function $2u-\tfrac12\log\log u$ is eventually increasing and the error in (1) is uniformly small for sufficiently large $p$. Finitely many smaller primes above $p_0$ have positive thresholds by the lower bound used in [the forced progression, §2](optimizer-small-primes.md), taking $p_0$ sufficiently large.

By [that same result, (1)](optimizer-small-primes.md) every optimizer at $\beta(b)$ is supported in a single progression of difference $\prod_{p_0\le p\le tL}p=N^{t+o(1)}$. If $b<0$ take $t>1$, forcing a point mass and $F_A(\beta(b))=0$. If $b\ge0$, take $t<1$ and reindex this progression. Its interval of indices has length at most $\lceil N/\prod p\rceil=N^{1-t+o(1)}$, so the three-prime band for it is above $tL$ and the half-occupancy condition is preserved. By [the three-prime estimate](upper-eight-eleven.md) we have
$$
 H(\mu)\le\log|\operatorname{supp}\mu|\le\big(m_*(1-t)+o(1)\big)L.
$$
Thus the upper limit of $F_A'(\beta(b))/L$ at differentiability points for fixed $b\ge0$ is at most $m_*(1-e^{-2b/c_*})$, by letting $t$ increase. In this application use the half-support version of (1) throughout.

Fix $T>0$. Integrate from $b=-1$ to $b=T$, using $F_A(\beta(-1))=0$ for large $N$. Along any sequence of sets the exceptional set of $b$ where one of the countably many convex functions fails to be differentiable is null. The derivatives divided by $L$ are bounded by one, so the upper-limit form of Fatou's lemma gives
$$
 \limsup\frac{\ell^2}{L} F_A(\beta(T))
 \le m_*\int_0^T(1-e^{-2b/c_*})\,db
 =m_*\left(T-\frac{c_*}{2}(1-e^{-2T/c_*})\right).
$$
For $\rho=E(A)/M^3$ the uniform test gives $F_A(\beta(T))\ge\log\rho+\beta(T)\log M$. Along every sequence with $\log M/L\to m_*$ we may first take the upper limit and then let $T\to\infty$, obtaining
$$
 \boxed{\quad\log\rho\le -\beta_L\log M
            -\left(\frac{m_*c_*}{2}+o(1)\right)\frac{L}{\ell^2}.\quad} \tag{7}
$$
This gain uses the changing upper bound on the support. No common maximizer for different parameters is assumed. The return to the uniform test is essential.

## 6. Expansion of the size bound

It suffices to treat sequences with $\log M/L\to m_*$, since any counterexample to (2) has this property by the original three-prime upper bound. These sequences meet the size hypothesis of [the energy alternative, (2)](three-prime-energy.md), so $\log\rho\ge11\log M-8\log N-O(\ell)$. Combining with (7) gives
$$
 (11+\beta_L)\frac{\log M}{\log N}
 \le 8-\frac{m_*c_*}{2\ell^2}+o(\ell^{-2}).
$$
The replacements of $L$ by $\log N$ here have negligible cost. Use
$$
 \beta_L=\frac{c_*}{2\ell}+
       \frac{c_*V/8-c_*K/4}{\ell^2}+o(\ell^{-2}).
$$
After division by $11+\beta_L$ the coefficient independent of $V$ at order $\ell^{-2}$ equals
$$
 \frac{2c_* K}{121}+\frac{2c_*^2}{1331}-\frac{4c_*}{121}=-C_{\rm int}.
$$
This proves (2). The proof gives the same conclusion for sets satisfying the half-occupancy assumption modulo all odd prime squares. In that case the ordinary energy alternative, without the imaginary-part variant, is applicable with the same choice of band.
## 7. The support profile if the integrated bound is approached

**Subsequent status.** The hypothesis of this section has been ruled out by [adaptive slicing](adaptive-prime-slicing.md). The profile for the stronger two-digit coefficient is treated in [the nested-law note](nested-prime-laws.md).

Assume a sequence with the reverse inequality to (2) up to $o(\ell^{-2})$, namely
$$
 \log M/\log N\ge m_*-\frac{4c_*}{121\ell}
 -\frac{c_*V}{121\ell^2}-\frac{C_{\rm int}}{\ell^2}-o(\ell^{-2}).
$$
For each fixed $b>0$, set $t_b=e^{-2b/c_*}$ and choose **any** optimizer at $\beta(b)$. Denote its positive support by $B_b$, its law by $\mu_b$ and its difference gcd by $D_b$. Then
$$
 \begin{aligned}
 \frac{\ell^2}{L} F_A(\beta(b))
    &\longrightarrow m_*\left(b-\frac{c_*}{2}(1-t_b)\right),\\
 H(\mu_b)/L,\ \log|B_b|/L&\longrightarrow m_*(1-t_b),\\
 \log D_b/L&\longrightarrow t_b .
 \end{aligned} \tag{8}
$$
In particular for each fixed $\epsilon>0$ the support lies in a single residue modulo every prime in $[p_0,(t_b-\epsilon)L]$. In each fixed band $[t_b L,C L]$ with $C>t_b$, only $o(L/\ell)$ primes can have this property. All other primes in that band have vanishing largest first-residue mass uniformly, by [the prime quotient dichotomy](optimizer-small-primes.md). At these primes the law modulo $p^2$ satisfies the tilted lower bound and has sorted Gaussian width $s_p\asymp p^2/\sqrt{\log\ell}$ by [the bounded remainder, §8](sharp-slicing-next-term.md).

To prove the first line put $G_N(b)=\ell^2 F_A(\beta(b))/L$. The upper limit is already proved in §5. The size assumption and the energy alternative give $\ell^2(\log\rho+\beta_L\log M)/L\ge-m_*c_*/2-o(1)$ by the expansion of §6. The uniform test therefore yields $\liminf G_N(T)\ge m_*(T-c_*/2)$ for each fixed $T>b$. Subtract the upper integral bound of §5 on $[b,T]$ and then let $T\to\infty$. This proves the matching lower limit at $b$.

The limiting function is differentiable. For any active law, $H(\mu_b)/L$ is a subgradient of $G_N$ by the tangent inequality. The two secants to $b\pm h$ and then $h\downarrow0$ give the claimed entropy limit. This argument also covers switching parameters at which there are several optimizers. The bound by the progression size in §5 gives the matching upper bound on $\log|B_b|$. In particular $B_b$ has more than one vertex eventually. We have $\log D_b/L\ge t_b-o(1)$ from forced congruences. For the upper bound reindex by the full gcd. The remaining length is at least $|B_b|$, a positive power of $N$. The new three-prime band loses at most $O(L)$ prime factors of $D_b$, a negligible fraction. Thus $\log|B_b|\le m_*\log(N/D_b)+o(L)$, proving the last limit. The exception count above $t_b L$ follows by subtracting the log product of primes up to $(t_b-\epsilon)L$ and taking $\epsilon$ arbitrarily small. For the width claim, $\beta(b)=c_* /(2u-v/2)+O_{b,C}(u^{-2})$ uniformly in that band.

No nesting of the $B_b$ for different parameters follows from convexity. A possible next step is to test whether equality in this entire support profile is compatible with the same original integer population.
