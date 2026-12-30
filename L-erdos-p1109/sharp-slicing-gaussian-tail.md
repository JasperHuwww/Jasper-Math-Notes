# Optimizing the missing Gaussian tail in the local threshold

Local proof draft, 2026-12-27. The independent audit session suggested adding the whole missing Gaussian to the real input, optimizing its tail cost, and retaining the answer implicitly. This yields a power saving in the denominator of [the local transition](sharp-slicing-constant.md). We give the error estimates for both directions here. This refinement uses Christ's stability theorem, whereas the constant-order estimate has [a direct proof](sharp-slicing-radius.md).

> The strongest remainder is (5) in §4. The preliminary form (1) is retained to separate the two stability arguments.

## 1. Statement

Use $u=\log p$ for a large odd prime, $q=p^2$, $T=\log u$, $v=\log T$, $c_*=\log(3\sqrt3/4)$, $\kappa=e^{-c_*}$, $a=c_*/2$, and $K=\tfrac12\log(\pi e)-\log4$. Define
$$
 \beta_0=a/u,\qquad
 \frac{2d_0 e^{-d_0^2}}{\sqrt{\pi}}=\beta_0,\quad d_0>1,\qquad
 P(u)=\log d_0+\frac{\operatorname{erfc}(d_0)}{\beta_0},\quad
 \operatorname{erfc}(d)=\frac{2}{\sqrt\pi}\int_d^\infty e^{-x^2}\,dx .
$$
The root exists uniquely on this branch for large $u$. It minimizes $\log d+\operatorname{erfc}(d)/\beta_0$ over $d\ge1$ by differentiation. For the half-support and small fixed first-residue cap of [the earlier threshold, §1](sharp-slicing-constant.md), also with the optional stronger reflection condition, we have
$$
 \boxed{ \frac{c_*}{\beta_{\rm loc}(p)}
       = 2u+K-P(u)+O(u^{-1/5}). } \tag{1}
$$
In particular, writing $J=\log(4/(c_*\sqrt\pi))$,
$$
 P(u)=\frac v2+
       \frac{v/4+(1+J)/2}{T}
       +O\left(\frac{(1+v)^2}{T^2}\right). \tag{2}
$$
Indeed $d_0^2=T+\frac12\log(d_0^2)+J=T+v/2+J+O((1+v)/T)$. Integration by parts gives $\operatorname{erfc}(d_0)/\beta_0=(2d_0^2)^{-1}(1+O(d_0^{-2}))$. It is useful to retain $P$ itself. Differentiating at its minimizing argument gives $P'(u)=\operatorname{erfc}(d_0)/a=O(1/(u\log u))$.

## 2. First variation using all the missing mass

Set $\beta=\beta_{\rm loc}(p)$ and take an optimizing probability $\sigma$ on the prime square. Let $W=\mathcal E(\sigma^{3/4})$, $\Delta=v/u$. By [the previous proof, (3)–(4)](sharp-slicing-constant.md), we have
$$
 0\le \log W+\beta H(\sigma),\qquad \kappa-O(\Delta)\le W .
$$
For the diffuse normalized restriction $\bar\tau$ and scale $s$ there, write $F(x)=s\bar\tau^*(s x)$, $U(x)=s\sigma^*(s x)$ and $f=F^{3/4}$. Both densities vanish outside $[-D,D]$, $D=q/(4s)\asymp\sqrt T$. Moreover
$$
 \|U-F\|_1=O(\Delta),\qquad W\le\mathcal E_{\mathbb R}(f)+O(u^{-3/2}). \tag{3}
$$
For the latter remainder use [the separation proof, §3](sharp-slicing-next-term.md). In the small discarded mass case the error is $O((u^{-2})^{3/4})$. In the other case the $o(m)$ and $m^3$ losses are absorbed by the gain on normalizing the diffuse restriction, leaving $O(u^{-3})$. Its actual fibre cap is $O(p^{-2/5})$, giving exponentially small comparison error in $u$.

By Christ's [sharpened Hausdorff–Young inequality, Theorem 1.1](https://arxiv.org/pdf/1406.1210#page=2) applied exactly as in [the alternative radius proof](sharp-slicing-constant.md), there is a Gaussian density
$$
 G(x)=(A/\pi)^{1/2}e^{-A(x-B)^2},\qquad A\to1,\quad B\to0,
 \qquad \|f-G^{3/4}\|_{4/3}\ll\sqrt\Delta .
$$
Set $d=\sqrt A\,D$, $r=\int_{|x|>D}G(x)\,dx=o(1)$ and $h=G^{3/4}1_{\{|x|>D\}}$. The centred interval maximizes the mass of a fixed length for an even decreasing density, hence $r\ge\operatorname{erfc}(d)$. The mixed real energy with one $h$ and three $f$ inputs equals
$$
 \kappa r+O(\sqrt\Delta\, r^{3/4}).
$$
Indeed replacing the three $f$ by $G^{3/4}$ costs the indicated error by Young. In the Gaussian energy the normalized marginal is exactly $G$ by direct convolution. Therefore by positivity, disjoint supports and the sharp real inequality,
$$
 \mathcal E_{\mathbb R}(f)+4\kappa r-O(\sqrt\Delta\,r^{3/4})
       \le\kappa(1+r)^3 .
$$
It follows that $r=O(\Delta)$. Absorb $O(r^2)$ into the linear gain and bound $C\sqrt\Delta\,r^{3/4}$ by $\kappa r/4+O(\Delta^2)$. Substituting back gives the coefficient of the entire tail,
$$
 \log W\le -c_*-\operatorname{erfc}(d)+O(\Delta^{5/4}).
$$

By Hölder and (3), $\|U-G\|_1\ll\sqrt\Delta$. Comparing $U$ to $G$ by relative entropy and bounding the quadratic integral on $[-D,D]$, we find
$$
 H(\sigma)\le\log s+\tfrac12\log(\pi e)-\tfrac12\log A+O(T\sqrt\Delta)
          =2u+K-\log d+O(T\sqrt\Delta).
$$
Use the entropy tangent inequality above and divide by $\beta$. The replacement of $\operatorname{erfc}(d)/\beta$ by $\operatorname{erfc}(d)/\beta_0$ costs $O(\Delta v)$ since $1/\beta-1/\beta_0=O(v)$ and $\operatorname{erfc}(d)\le r$. Thus
$$
 c_*/\beta
 \le 2u+K-P(u)+O\big(u\Delta^{5/4}+T\sqrt\Delta+\Delta v\big)
 \le 2u+K-P(u)+O(u^{-1/5}).
$$

## 3. Matching lower construction

Let $j_0=\lfloor q/4\rfloor$, $r_0=j_0-1$, $s=r_0/d_0$ and use the normalized masses proportional to $s^{-1}\pi^{-1/2}\exp(-((j-j_0)/s)^2)$ on $|j-j_0|\le r_0$. As in [the earlier examples](sharp-slicing-constant.md), the residues lie in $(0,q/2)$ and the first-residue cap is $O(1/p+1/s)$. Consider any $\beta=\beta_0+O(v/u^2)$ and $\alpha=(3-\beta)/4$. Before normalization the mass is $1-r_*+O(1/s)$ where $r_*=\operatorname{erfc}(d_0)$. The unrestricted real energy at exponent $\alpha$ equals $\pi^{3/2-2\alpha}/(2\alpha^{3/2})$.

The associated Gaussian law on the equation has coordinate precision $4\alpha/3=1-\beta/3$ in the convention that the density is proportional to $e^{-\mathrm{precision}\cdot x^2}$. The pairwise correlations have absolute value $1/3$, by the orthogonal projection onto the hyperplane. Each slot has probability $r_*+O(\beta d_0 e^{-d_0^2})=r_*+O(u^{-2})$ of leaving the interval. Two slots both leaving have probability
$$
 O\big(e^{-(3/2)(1-\beta/3)d_0^2}\big)=O(u^{-3/2}).
$$
Indeed one of the absolute sum or absolute difference exceeds $2d_0$, and their variances are at most $4/(3(1-\beta/3))$. This proves the bound by a Gaussian tail estimate. The four-slot union has probability $4r_*+O(u^{-3/2})$. The corresponding grid estimate adds $O(1/s)$ by integrating first derivatives on cells as in [the bounded remainder, §6](sharp-slicing-next-term.md), with an extra boundary contribution bounded by four marginal probabilities of strips of width $O(1/s)$.

The log of the normalizing factor contributes $-(3-\beta)\log(1-r_*+O(1/s))=3r_*+O(u^{-2})$. The loss remaining is $r_*$. Including the scale factor gives
$$
 \log\mathcal E(\sigma^\alpha)
  =-c_*+\beta(2u+K-\log d_0)-r_*+O(u^{-3/2})
  =-c_*+\beta(2u+K-P(u))+O(u^{-3/2}).
$$
For the last equality use $r_*=O(1/(uT))$ and $\beta/\beta_0=1+O(v/u)$. At $\beta=c_* /(2u+K-P(u)-u^{-1/5})$ this log energy is positive for large $u$. This proves the other side of (1).

## 4. A stronger remainder by a second stability estimate

The independent collaboration thread suggested reapplying Christ's theorem after adding the missing tail. This improves the remainder in (1) to
$$
 \boxed{ \frac{c_*}{\beta_{\rm loc}(p)}
       = 2u+K-P(u)+O(u^{-1/2}(1+v)^{3/2}). } \tag{5}
$$
In §2 choose the positive normalized Gaussian $G^{3/4}$ with $e=\|f-G^{3/4}\|_{4/3}\le3\,\mathrm{dist}_{4/3}(f,\mathfrak G)$, where $\mathfrak G$ is the cone of Gaussians in [Christ's Theorem 1.1](https://arxiv.org/pdf/1406.1210#page=2). Indeed take a sufficiently close approximant and normalize its absolute value. Distance zero would give equality in sharp Hausdorff–Young and hence a Gaussian, impossible for a nonzero compactly supported input. The first application gives $e=O(\sqrt\Delta)$, so §2 applies with this choice and gives $r=O(\Delta)$.

Now $\mathrm{dist}_{4/3}(f+h,\mathfrak G)\ge(e/3-r^{3/4})_+$. Since the norm of $f+h$ is between one and two, the sharpened estimate after taking fourth powers gives
$$
 \mathcal E_{\mathbb R}(f+h)
 \le\kappa(1+r)^3-c e^2+C r^{3/2}
$$
for absolute $c>0,C>0$. Here $(x-y)_+^2\ge x^2/2-y^2$ for $x,y\ge0$. Use this upper bound in the variation in §2, now keeping the mixed error $O(e r^{3/4})$. Absorb it into $c e^2/2+O(r^{3/2})$. Using (3) and $\log(1+x)\le x$ gives
$$
 \log W\le-c_*-r-c' e^2+O(r^{3/2}+u^{-3/2})
$$
for some $c'>0$. In the entropy bound we have $\|U-G\|_1\ll e+\Delta$, so its additive error is $O(T(e+\Delta))$. In $\log W+\beta H(\sigma)$, the part $O(\beta T e)$ is absorbed by the negative quadratic at cost $O(\beta^2T^2)$. We obtain
$$
 0\le-c_*+\beta(2u+K-\log d)-r+
 O\left(\Delta^{3/2}+u^{-3/2}+\beta^2T^2+\beta T\Delta\right).
$$
Divide by $\beta$, use $r\ge\operatorname{erfc}(d)$ and the same replacement by $\beta_0$ as before. The upper error for $c_*/\beta$ is $O(u^{-1/2}(1+v)^{3/2})$. In §3 choose $\beta=c_* /(2u+K-P(u)-C_0u^{-1/2})$ with $C_0$ sufficiently large. The previously established $O(u^{-3/2})$ error in the example's log energy is then dominated by the positive term $\beta C_0 u^{-1/2}$, proving (5).
