# An inverse statement at the sharp slicing coefficient

> **Update, rows 340–344.** [The sequential prime argument](sequential-prime-lifts.md) improves the coefficient of $1/\ell$ by an unspecified positive absolute amount. This excludes the earlier first-correction saturation hypothesis. See [the new handoff](HANDOFF-sequential-codex.md) for the scope of the conditional results and the checks.

Local proof draft, 2026-12-27. This uses [the sharp local bound](sharp-slicing.md) and [the three-prime energy alternative](three-prime-energy.md). It concerns a hypothetical sequence approaching the **second term** of a size estimate. The inverse hypothesis has not been shown to hold. The results constrain one probability on actual vertices and one probability on actual additive quadruples, both chosen before the small primes.

## 1. Statement

Use $L=\log(2N)$, $\ell=\log L$, $\kappa=4/(3\sqrt3)$ and $c_*=-\log\kappa$. Suppose that $N\to\infty$ and that $A\subseteq[1,N]$, $M=|A|$, has squarefree sums, including doubles, and
$$
 \log M\ge \left(\frac8{11}-\frac{4c_*}{121\ell}
                           -o(1/\ell)\right)\log N. \tag{1}
$$
There exist a probability $\mu$ on $A$ and a probability $\Pi$ on $X_1+X_2=X_3+X_4$ in $A^4$ with **all four marginals $\mu$**. For any fixed $\delta>0$ the maximum $\mu$-mass of a set of at most $M^{1-\delta}$ vertices tends to zero. For every $Y$ with $Y/L\to\infty$ and $\log Y/\ell\to 1$, the following conclusions hold outside $o(1)$ of the primes $p\in(Y,2Y]$. All but the exceptional-prime estimate hold along any sequence of primes with $\log p/\ell\to1$ and $\max_r\mu(X\equiv r\bmod p)=o(1)$.

* Let $\lambda$ be the law modulo $p$ and $\sigma$ the law modulo $p^2$. There is an absolute $c>0$ such that
$$
 \sum_{r\bmod p}\min(\lambda(r),\lambda(-r))\ge c,
 \qquad \sum_r\lambda(r)\lambda(-r)\ge c^2/p. \tag{2}
$$
In particular opposite first residues persist for two **independent** endpoints, while the actual opposite second digit with carry is missing.
* For every fixed $\epsilon>0$, there are a number tending to infinity of distinct frequencies $a/p^2$ with
$$
 p\nmid a,\qquad
 \left|\mathbb E_\mu e(aX/p^2)\right|>1-\epsilon ,
 \qquad e(t)=\exp(2\pi i t). \tag{3}
$$
In particular a unit multiplier places $1-o(1)$ of the mass in a cyclic interval of length $o(p^2)$. No nonzero frequency modulo $p$ can have modulus tending to one.
* The decreasingly sorted masses of $\sigma$ have an asymptotically Gaussian shape, after scaling at a width $s_p=p^{2-o(1)}=o(p^2)$. More precisely, if $\sigma^*$ is the even decreasing rearrangement on $\mathbb R$ with one unit of length per residue, the scale can be chosen so that
$$
 \left\|s_p\sigma^*(s_p\,\cdot\,)-\pi^{-1/2}\exp(-(\,\cdot\,)^2)\right\|_{L^1(\mathbb R)}
     =o(1). \tag{4}
$$
The order here is by size of mass. No arithmetic progression ordering is asserted in (4).
* Put $\beta=(c_*/2+o(1))/\ell$ as chosen below, and $\alpha=(3-\beta)/4$. The joint law of the four reductions modulo $p^2$ under $\Pi$ differs by $o(1)$ in $\ell^1$ from the following array on compatible tuples:
$$
 1_{r_1+r_2=r_3+r_4}\prod_{i=1}^4\sigma(r_i)^\alpha . \tag{5}
$$
It therefore also differs by $o(1)$ from any pushforward of (5) after taking the same pushforward of the joint law. In particular this describes the common shift $X_1-X_3=X_4-X_2$ and both of its starting points. The individual conclusions (2)–(5) do not require independent primes.

## 2. Choosing a common law by optimization

The energy lower bound in [the energy alternative, (2)](three-prime-energy.md) and (1) imply
$$
 E(A)/M^3\ge M^{-(c_*/2+o(1))/\ell}.
$$
Indeed $11(4c_*/121)/(8/11)=c_*/2$. Take $\xi>0$ tending to zero sufficiently slowly to dominate the errors both here and in [sharp slicing, (2)](sharp-slicing.md), with $\xi L/\ell^2\to\infty$. Put $\beta=(c_*/2+\xi)/\ell$, $\alpha=(3-\beta)/4$ and $r=1/\alpha$. Maximize
$$
 \mathcal C=\mathcal E_{\mathbb Z}(f),\qquad f\ge0,\quad
          \operatorname{supp} f\subseteq A,\qquad\sum f^r=1 .
$$
A maximum exists by compactness, and the constant test $M^{-1/r}1_A$ gives
$$
 \mathcal C\ge M^{(1-o(1))\xi/\ell}.
$$
Here and below the notation $\mathcal C$ refers to the maximum. Set $\mu(x)=f(x)^r$ at a maximizer and use $\mathcal C^{-1}\prod f(x_i)$ on actual compatible quadruples for $\Pi$. The four marginals are equal by the symmetries of the equation. For each $x$ vary its positive weight by a factor $1+t$ and renormalize. Vanishing of the first derivative gives the exact marginal $\mu(x)$, since the four occurrences have the same marginal. The formula is immediate at zero weight.

For a subset $S\subseteq A$ let $\mathcal C_S$ denote the analogous maximum, zero for $S$ empty. Hölder on the four exponential sums, restricting just one slot to $S$, gives
$$
 \mu(S)\le \mathcal C^{-1/4}\mathcal C_S^{1/4}\mu(S)^{1/r}. \tag{6}
$$
For $m=|S|\ge1$, let $\beta_0=c_*/(2\ell)-O(\log\ell/\ell^2)$ be the common energy exponent in the sharp slicing note. For any test $v$ supported on $S$ with $\sum v^r=1$, its levels $S_t=\{v>t\}$ have at most $\min(m,t^{-r})$ elements. Minkowski for the $L^4$ norm of the Fourier sum gives
$$
 \mathcal E_{\mathbb Z}(v)^{1/4}
 \le\int_0^1 |S_t|^{(3-\beta_0)/4}\,dt
 \le (1+\log m)m^{(\beta-\beta_0)/4}.
$$
In the last bound factor out $m^{(\beta-\beta_0)/4}$ and integrate $\min(m^{1/r},t^{-1})$. Thus $\mathcal C_S/\mathcal C\to0$ uniformly at $m\le M^{1-\delta}$ for each fixed $\delta>0$. This proves the claimed spread by (6). In particular $\sum\mu(x)^2=o(1)$, so the usual difference count gives
$$
 \mathbb E_{Y<p\le2Y}\sum_{a\bmod p}\lambda(a)^2
 \le \sum_x\mu(x)^2+O(L/Y)=o(1).
$$
Choose a vanishing threshold slowly enough to discard $o(1)$ of the primes and ensure the desired cap.

## 3. Projections of the optimizing quadruples

For any finite additive quotient with vertex law $\tau$, restrict the four slots to their fibres and apply Fourier Hölder. The energy of the restriction to one fibre is at most $\mathcal C\,\tau(a)^{4/r}$. Hence the projected quadruple law is **pointwise bounded above** by $1_{a+b=c+d}\prod\tau(a_i)^\alpha$. For a quotient of size $q$ we get
$$
 1\le\mathcal E(\tau^\alpha)
  \le q^\beta\mathcal E(\tau^{3/4})^{1-\beta/3}. \tag{7}
$$
For $q=p^2$, the last factor is at most $(\kappa+o(1))^{1-\beta/3}$ by [sharp slicing, (1)](sharp-slicing.md), and $q^\beta\to1/\kappa$. Thus
$$
 \mathcal E(\sigma^{3/4})\to\kappa,\qquad
 \mathcal E(\sigma^\alpha)\to1 .
$$
Pointwise domination now proves (5). For $q=p$ we obtain
$$
 \mathcal E(\lambda^{3/4})\ge\sqrt\kappa-o(1)>\kappa+o(1). \tag{8}
$$

The comparison in [sharp slicing, §§2–5](sharp-slicing.md) also holds on $\mathbb Z/p$ if the support has at most $p/2$ points, with $\nu=\max\lambda$. In that case the fibres used in the transform proof are singletons and every nonzero difference generates the group. By (8) no set of at most $(p-1)/2$ residues can carry $1-o(1)$ mass. Indeed discarding $o(1)$ mass changes the energy of the $3/4$-power by $o(1)$ by ordinary Young and the triangle inequality for the Fourier $L^4$ norm, and renormalization is harmless. The fixed gap gives an absolute positive mass outside each such set. Selecting the heavier residue from each nonzero opposite pair and using $\lambda(0)=o(1)$ proves the first part of (2). The second follows by Cauchy–Schwarz. Likewise a nonzero character modulo $p$ with mean of modulus $1-o(1)$ would place all but $o(1)$ mass in the preimage of an arc of length $1/3$, a contradiction.


## 4. Compactness of the sorted profiles

Write $q=p^2$, $f_p=\sigma^{3/4}$. It follows from (7) of the sharp slicing note and the real bound that the even decreasing rearrangements $f_p^*$ have real energy tending to $\kappa$. Here is a compactness argument, including the scale. The independent audit session also obtained the concentration on $o(q)$ residues by a related compactness argument at the fixed scale $q$.

In the notation of [the dyadic level estimate](sharp-slicing.md), $\sum_j b_j^{4/3}\ll1$. The upper bound $abc$ on the four-set real integral for ordered lengths $a\le b\le c\le d$ gives
$$
 \mathcal E_{\mathbb R}(f_p^*)\ll\sum_j b_j^4 .
$$
Indeed use the factor $2^{-(j_4-j_1)/4}$ there, sum over the common starting index by Hölder with four exponents $4$, then sum over the gaps. Thus some $b_j$ is bounded below. With $s=2^j$ we have $s^{3/4}f_{p,s}^\downarrow\gg1$ where $f_{p,s}^\downarrow$ is the $s$-th largest value. The rescaled functions
$$
 g_p(u)=s^{3/4} f_p^*(s u)
$$
are bounded below by a positive constant on $|u|<1/2$. They have unit $L^{4/3}$ norm and $g_p(u)\le(2|u|)^{-3/4}$ for $u\ne0$. Pass to any subsequence and then a further subsequence converging almost everywhere to a nonzero even decreasing $g$, by taking limits at positive rationals and using monotonicity at continuity points. Set $h_p=g_p-g$, $m=\int g^{4/3}\in(0,1]$.

We have $\int|h_p|^{4/3}=1-m+o(1)$. For instance the absolute value of
$|h_p+g|^{4/3}-|h_p|^{4/3}-|g|^{4/3}$
is at most $\epsilon |h_p|^{4/3}+C_\epsilon |g|^{4/3}$ by the mean value theorem. Apply dominated convergence to the positive part after subtracting the first bound term, then send $\epsilon$ to zero. Moreover $\|g*h_p\|_2=o(1)$. Approximate $g$ in $L^{4/3}$ by a bounded compactly supported function $v$, using Young to control the error. On $|u|\le R$ the $L^1$ norm of $h_p$ tends to zero by the integrable majorant there, and on $|u|>R$ its $L^2$ norm is $O(R^{-1/4})$. Apply convolution with $v$ in $L^2$ and $L^1$ respectively. Evenness gives $\langle g*g,h_p*h_p\rangle=\|g*h_p\|_2^2$, first for bounded compact supports and then by approximation. All mixed terms therefore tend to zero. Since $g_p$ has the same energy as $f_p^*$,
$$
 \kappa\le\mathcal E_{\mathbb R}(g)+\kappa(1-m)^3
 \le\kappa(m^3+(1-m)^3).
$$
Here the real bound extends to all $L^{4/3}$ functions by taking absolute values and approximating in norm. We conclude that $m=1$, $g_p\to g$ strongly and $g$ is an equality case.

For clarity, equality forces a centred Gaussian. In the heat argument of [§5 there](sharp-slicing.md), take the four identical inputs $g((\sqrt3/2)\,\cdot\,)^{4/3}$. They are integrable. Approximate them monotonically by bounded compact truncations. The heat integrals at any fixed positive time are nondecreasing in time and bounded above by the limiting product of masses, by monotone convergence from the truncated statements. At time zero they already attain that bound, by equality and Fatou at zero. Thus their increments between any two positive times vanish. On compact space-time regions away from zero the heat solutions and their first derivatives for the truncations converge uniformly by the heat kernel bounds. The nonnegative frame defect in the proof of (8) there must vanish everywhere, by integrating it first for the truncations and then passing to the limit on each compact region. The vector of logarithmic derivatives lies in the range of the frame, which is the hyperplane with first two coordinates summing to the last two. At any positive time this gives
$$
 \lambda(x)+\lambda(y)=\lambda(z)+\lambda(x+y-z)
$$
for all real $x,y,z$. By continuity $\lambda$ is affine, so the positive integrable heat solution is a Gaussian, centred by evenness. As time decreases to zero the solutions converge in $L^1$ to the input. The limit is a centred Gaussian too, since the width cannot escape to zero or infinity in a nonzero $L^1$ limit.

Rescaling by a fixed further factor on the subsequence now gives (4), since the $4/3$-powers converge in $L^1$. Equivalently, on the full sequence choose $s_p$ to minimize the error up to $1/p$ over positive scales. The subsequence argument shows the error tends to zero. We have $s_p=o(q)$ because the rescaled supports have length at most $q/(2s_p)$ and the limiting Gaussian has unbounded support. Also $s_p\to\infty$ since the largest atom tends to zero.

To prove $s_p=p^{2-o(1)}$, suppose along a subsequence $s_p\le p^{2-\delta}$ for some fixed $\delta>0$. The largest $\lceil p^{2-\delta/2}\rceil$ atoms then carry $1-o(1)$ mass by (4). Truncate $\sigma$ to those atoms, obtaining $\sigma_0$. The discarded part of $\sigma^\alpha$ has $L^{4/3}$ norm $o(1)$, by the bound
$$
 \sum_{a\ {\rm discarded}}\sigma(a)^{1-\beta/3}
 \le q^{\beta/3}\left(\sum_{a\ {\rm discarded}}\sigma(a)\right)^{1-\beta/3}.
$$
The full norm is bounded by the same calculation. In (7) one may replace $q^\beta$ by $|\operatorname{supp}\sigma_0|^\beta$ for the truncated upper bound, since three occupied coordinates determine the fourth. It follows that
$$
 1\le o(1)+\mathcal E(\sigma_0^\alpha)
 \le o(1)+\exp((1-\delta/4)c_*+o(1))(\kappa+o(1))<1 ,
$$
a contradiction.


## 5. Arithmetic information from equality on the levels

Fix any $t$ strictly between zero and the maximum of
$G(u)=(\pi^{-1/2}\exp(-u^2))^{3/4}$. Set
$$
 S(t)=\{a\in\mathbb Z/q:s_p^{3/4} f_p(a)>t\},
 \qquad n=|S(t)| .
$$
We have $n/s_p\to|\{G>t\}|$ by (4) and continuity of the limiting distribution at positive levels. In particular $p=o(n)$ and $n=o(q)$. We claim that
$$
 \mathcal E_{\mathbb Z/q}(1_{S(t)})=(2/3+o(1))n^3. \tag{9}
$$
In the level integration in [sharp slicing, §4](sharp-slicing.md) the integral of the **positive part** of the discrete excess over the interval term is $o(1)$ by the error estimate. The two total energies differ by $o(1)$, so the integral of the absolute difference is also $o(1)$. In the new level variables, this is the fourfold integral of the absolute discrepancy in counts divided by $s_p^3$, by the Jacobian. At the tuple $(t,t,t,t)$ it must tend to zero. Indeed changing all four levels by at most $\delta$ changes any one input by at most $|S(t-\delta)|-|S(t+\delta)|$ points, or the same length for intervals. Changing one input costs at most this amount times $|S(t-\delta)|^2$ since three variables determine the fourth. After division by $s_p^3$ the limsup of the oscillation tends to zero with $\delta$. Any fixed positive discrepancy would persist on a box of fixed positive volume. Since a real interval of length $n$ has energy $2n^3/3$, (9) follows.

For $S=S(t)$ put $r(v)=|S\cap(S+v)|$ and sort this sequence decreasingly as $r_j^\downarrow$. By (5) of the sharp slicing note applied to $S,-S$, every prefix sum is at most that of $u_j=\int_{j-1}^j(n-v/2)_+\,dv$ plus $O(np+1)=o(n^2)$. Summation by parts against $r_j^\downarrow$ gives
$$
 \sum_j(r_j^\downarrow)^2\le\sum_j r_j^\downarrow u_j+o(n^3).
$$
But the left side equals $(2/3+o(1))n^3$, as does $\sum u_j^2$. Therefore $\sum_j(r_j^\downarrow-u_j)^2=o(n^3)$. For every fixed $0<w<1$ define the symmetric set containing zero
$$
 T_w=\{v:r(v)\ge (1-w)n\}.
$$
Comparison at thresholds $(1-w\pm\delta)n$ and then $\delta\downarrow0$ gives
$$
 |T_w|=(2w+o(1))n,\qquad
 \sum_{v\in T_w}r(v)=(2w-w^2+o(1))n^2 . \tag{10}
$$
The second formula follows by summing the sorted profile up to $|T_w|$, with the discrepancy bounded by Cauchy–Schwarz. Also $T_w+T_{w'}\subseteq T_{w+w'}$ when $w+w'<1$, by the triangle inequality for symmetric difference. This information is about the original arithmetic differences in $\mathbb Z/q$.

## 6. Many near-unit coefficients, all primitive at high thresholds

We show that for every fixed $\eta>0$ there is a subset $D\subseteq\mathbb Z/q$ with
$$
 \sigma(D)\ge1-\eta,\qquad \max_{x\in D}\sigma(x)\ll_\eta 1/s_p,\qquad
 |kD|\le C_\eta(k+1)^{C_\eta}s_p \quad(k\ge1). \tag{11}
$$
Choose $t$ in §5 small enough that $S(t)$ carries at least $1-\eta/4$ of the probability for large $p$, by (4). Discarding atoms larger than $C/s_p$ costs at most $\eta/4$ for a sufficiently large $C$, also by (4) (use $L^1$ convergence to a bounded density). Take a small fixed $0<\delta<1/4$, $V=T_{1-\delta}$ and $U=T_{\delta/4}$. By averaging (10), some translate of $V$ contains all but at most $(\delta^2+o(1))n$ members of $S(t)$. Among the retained atoms this costs at most $(\delta^2+o(1))n C/s_p$ in probability. Choose $\delta$ sufficiently small after fixing $t,C$ and let $D$ be the retained part in that translate.

Both $V+U$ and $5U$ have size $O(n)$ by (10), while $|U|\gg_\delta n$. A maximal disjoint family of translates $x+U$ with $x\in V$ has boundedly many centres $X$, and gives $V\subseteq X+2U$ by symmetry. Applying the same argument to $4U$ gives $4U\subseteq B+2U$ with $B$ of bounded size. Hence $kV\subseteq kX+(k-1)B+2U$ by induction. A sum of $k$ terms in a fixed finite set $X$ has at most $(k+1)^{|X|}$ choices by the multiplicities. This proves (11).

Write $\omega=\sigma 1_D/\sigma(D)$, with $\eta<1/2$. For fixed $k$ the normalized character sums $\widehat\omega(a)=\sum_x\omega(x)e(ax/q)$ satisfy
$$
 \sum_a |\widehat\omega(a)|^{2k}
   =q\sum_x(\omega^{*k}(x))^2
   \ge\frac{q}{C_\eta(k+1)^{C_\eta}s_p},
 \qquad \sum_a|\widehat\omega(a)|^2\ll_\eta q/s_p .
$$
The contribution from coefficients at most $1-\eta$ in modulus is $O_\eta((1-\eta)^{2k-2}q/s_p)$. Choose $k$ sufficiently large and fixed. Thus $\gg_\eta q/s_p$ coefficients exceed $1-\eta$ in modulus, and the original $\sigma$ has these coefficients larger than $1-3\eta$ in modulus. Since $q/s_p\to\infty$ we can omit zero. By (8) and the mass bound for half the first residues, all nonzero imprimitive characters are bounded away from one in modulus by an absolute constant. This proves (3) by first taking $\eta$ sufficiently small. A coefficient with modulus $1-o(1)$ places probability $1-o(1)$ in an arc of vanishing length by the mean squared distance to its mean direction. This proves the claimed primitive arc restriction.

## 7. Scope

This provides both a restriction on the high digit and a lower bound for opposite first residues for **the same law**. The first-residue lower bound was an explicit missing input in the [marked-walk criterion, §5](sidon-marked-walks.md). Here the law is weighted, the band is smaller, and the hypothesis (1) is much stronger than the hypothesis of the sparse problem. The comparison does not imply the bounded cell occupancy or the prime-band conditions of that criterion. A narrow arc after a unit multiplier can still avoid its negative. The inverse theorem does not force the zero digit.
