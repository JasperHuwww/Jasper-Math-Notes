# Conditional total variation on prime squares given the entire integer shift

Local proof draft, 2026-12-27. The independent p1109 collaboration thread supplied the diagonal collision and trimming argument, including its extension to the joint prime squares. We apply it to the actual optimizing law using [the joint residue estimate](prime-conditional-tv.md). It upgrades [the weak conditional limit](typical-prime-shifts.md) to the resolution of single residue tuples.

## 1. Statement

Use the notation of [the joint residue estimate](prime-conditional-tv.md), with an active optimizing probability $\mu$ and $f=\mu^\alpha$ on the actual integers, $\alpha=(3-\beta)/4$, $\beta=\beta(b(t))$. Write
$$
 \mathcal C=\mathcal E_{\mathbb Z}(f),\qquad
 R_h=\sum_x f(x)f(x+h),\quad d_h=R_h^2/\mathcal C,\qquad
 \nu_h(x)=f(x)f(x+h)/R_h
$$
for $R_h>0$. For fixed $d$ take any retained typical tuple $p_1,\ldots,p_d$ of distinct active primes with the vertex conclusion of [the joint estimate, (2)](prime-conditional-tv.md). When $d=1$ all good primes in [the nested-law theorem, (3)](nested-prime-laws.md) work without further deletion. Put
$$
 q_i=p_i^2,\quad s_i=s_*(p_i),\quad S_*=\prod_i s_i,\qquad
 \mathcal G=\prod_i\mathbb Z/q_i,\qquad \pi(x)=(x\bmod q_i)_i,
$$
and for $j\in\mathcal G$ define
$$
 Z(j)_i=\frac{[a_{p_i}j_i-c_{p_i}]_{q_i}}{s_i},\qquad
 H(h)_i=\frac{[a_{p_i}h]_{q_i}}{s_i}.
$$
Use the densities $g_d(z)=\pi_{\rm circ}^{-d/2}\exp(-|z|^2)$ and $\varphi_d(z)=(3/(2\pi_{\rm circ}))^{d/2}\exp(-3|z|^2/2)$, where $\pi_{\rm circ}$ is the circle constant. Then
$$
 \boxed{\quad \sum_h d_h
    \sum_{j\in\mathcal G}\left|
      (\pi_*\nu_h)(j)-S_*^{-1}\varphi_d(Z(j)+H(h)/2)
    \right|=o(1).\quad} \tag{1}
$$
This specifies the conditional law even when the conditioning includes the full integer $h$. The discrete Gaussian on the right can be normalized with an additional $o(1)$ in the same mean. After reduction to the first digits, the conditional law is $o(1)$ in mean total variation from the uniform probability on $\prod_i\mathbb Z/p_i$.

## 2. Trimming and the conditional collision

Write $\sigma=\pi_*\mu$ and $G(j)=S_*^{-1}g_d(Z(j))$. We have $\|\sigma-G\|_1=o(1)$ by the joint estimate and the arithmetic Gaussian profiles. Delete the exceptional residues with $\sigma(j)>(1+\epsilon)G(j)$ for $\epsilon\downarrow0$ sufficiently slowly. Indeed their total mass is at most $(1+1/\epsilon)\|\sigma-G\|_1=o(1)$. Write $D$ for the remaining residues. For each shift let $\eta_h$ be the **subprobability** obtained by keeping starts $x$ with both $\pi(x)$ and $\pi(x+h)$ in $D$, without renormalizing, and projecting to $\mathcal G$. By the two endpoint marginals,
$$
 \sum_h d_h\|\pi_*\nu_h-\eta_h\|_1=o(1). \tag{2}
$$

Given $h$ draw $x,y$ independently with law $\nu_h$. The tuple $(x+h,y,x,y+h)$ has law $\Pi$. The event that the retained starts have equal images forces equality of the two end images as well. Hence by the four-indicator bound for the actual maximizing law,
$$
 \begin{aligned}
 \sum_h d_h S_*\sum_j\eta_h(j)^2
 &= S_* \sum_{j,k\in D}
      \Pr_\Pi\big((\pi(X_1),\pi(X_2),\pi(X_3),\pi(X_4))=(k,j,j,k)\big)\\
 &\le S_*\left(\sum_{j\in D}\sigma(j)^{2\alpha}\right)^2\\
 &\le (1+o(1))S_*\left(\sum_j G(j)^{2\alpha}\right)^2
   = C_d+o(1), \tag{3}
 \end{aligned}
$$
where
$$
 C_d=\left(\frac{\sqrt3}{2\sqrt{\pi_{\rm circ}}}\right)^d
   =\int_{\mathbb R^d}\varphi_d(z)^2\,dz.
$$
For the last identity in (3), the grid mesh in coordinate $i$ is $1/s_i$ and its period tends to infinity. Thus the expression tends to $\kappa^{-d}(\int g_d^{3/2})^2$, since $S_*^{3-4\alpha}=S_*^\beta\to\kappa^{-d}$ and $\int_\mathbb R g_1^{3/2}=\sqrt{2/3}\,\pi_{\rm circ}^{-1/4}$. It is important to use the pointwise upper bound on this diagonal, as unscaled total variation alone need not control a probability of order $1/S_*$.

## 3. Identification of the collision constant

Write $Q_h(j)=S_*^{-1}\varphi_d(Z(j)+H(h)/2)$. Under $h\sim d_h$, $x\sim\nu_h$ the unconditional laws of $Z(\pi(x))$ and $H(h)$ are tight, and $Z(\pi(x))+H(h)/2$ converges in law to the density $\varphi_d$. One way to see this is [the midpoint calculation](typical-prime-shifts.md). Equivalently [the joint four-slot product](prime-conditional-tv.md) gives the Gaussian law on the equation by Riemann summation on compact boxes. Tightness follows from the vertex marginals, and the difference lift agrees with the actual normalized difference except with probability $o(1)$ because each period diverges. The midpoint has covariance $I_d/3$.

By (2) and the bounded continuous test $\varphi_d$,
$$
 \sum_h d_h S_*\sum_j\eta_h(j)Q_h(j)\longrightarrow C_d.
$$
Also $\sum_h d_h S_*\sum_j Q_h(j)^2\to C_d$. Indeed this is a translated Gaussian Riemann sum uniformly for bounded $H(h)$, while for arbitrary translations the sums are bounded by extending each grid to the whole line and using the uniform bound on the sums of a unimodal Gaussian. Tightness removes the remaining shifts. Expanding the square in (3) therefore gives
$$
 \sum_h d_h S_*\sum_j|\eta_h(j)-Q_h(j)|^2=o(1). \tag{4}
$$
On $|Z(j)|\le R$ there are $O_{R,d}(S_*)$ grid points. Cauchy–Schwarz turns (4) into vanishing expected $\ell^1$ error there. The $\eta_h$ tails are bounded on average by the tight vertex law. For $Q_h$ use tight $H(h)$ and Gaussian tails on translated grids, with the same uniform bound for the exceptional shifts. Letting $R$ tend to infinity proves (1) by (2).

## 4. Consequences and limits

Given a fixed first-residue tuple, the transformed grid in coordinate $i$ has spacing $p_i/s_i\to0$, since the multiplier is a unit. For bounded $H(h)$ the $Q_h$ mass of this tuple is $(1+o(1))/\prod_i p_i$ uniformly by translated Riemann sums, and tightness handles the other shifts. Summing and applying (1) gives the asserted first-digit result. Likewise conditional on $h$ the two independent starts have joint residue law close to the product of two normalized $Q_h$ laws in expected total variation by telescoping the products. The endpoints are then determined by the actual shift modulo the corresponding squares.

All the conclusions hold for the same tuple across any fixed nested chain in its common active interval, with the individual shift weights at each layer. They concern a random shift sampled according to $R_h^2$, not every shift. A vanishing total variation error need not control a particular forbidden residue of vanishing mass. In particular this is not a solution of the zero-digit problem.
