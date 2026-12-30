# Restoring the arithmetic order of a near-extremal profile

Local inverse result, 2026-12-27. This strengthens the [sorted-profile and common-law theorem](sharp-slicing-inverse.md). We use the notation and hypotheses of that note. In particular $q=p^2$, $s=s_p=p^{2-o(1)}=o(q)$, and $\sigma$ is the mod-$q$ law of the same integer-valued probability $\mu$ for all primes. Write $[z]_q$ for the representative in $(-q/2,q/2]$. Put $g(u)=\pi^{-1/2}\exp(-u^2)$.

## 1. Statement

There are a unit $a\bmod q$ and $b\bmod q$ depending on the prime such that
$$
 \boxed{\quad \sum_{x\bmod q}
     \left|\sigma(x)-\frac1s g\left(\frac{[a x-b]_q}{s}\right)\right|=o(1).
       \quad} \tag{1}
$$
Consequently
$$
 \sum_{r\bmod p}|\lambda(r)-1/p|=o(1),\qquad
 |[2b]_q|/s\ \longrightarrow\ \infty . \tag{2}
$$
In the second assertion we use disjointness of the support from its negative. For clarity, $a$ and $b$ do not depend on the level of $\sigma$. All the estimates are sequential for primes specified in [§1 of the common-law theorem](sharp-slicing-inverse.md). The common law on actual integer quadruples has a lifted Gaussian limit described in §6 below.

## 2. Straightening the sets of popular differences

Fix a level $0<t<g(0)^{3/4}$. Use $S=S(t)$, $n=|S|$, $r(v)=|S\cap(S+v)|$ and $T_w=\{v:r(v)\ge(1-w)n\}$ as in [§5 there](sharp-slicing-inverse.md). Thus $n\asymp_t s$, $p=o(n)$, and for each fixed $0<w<1$ we have
$$
 |T_w|=(2w+o(1))n,\qquad
 \sum_{v\in T_w}r(v)=(2w-w^2+o(1))n^2.
 \tag{3}
$$
Also $T_w+T_{w'}\subseteq T_{w+w'}$ if $w+w'<1$. By [§6 there](sharp-slicing-inverse.md) some unit multiplier $a_0$ puts $1-o(1)$ of the mass in an arc of size $o(q)$. Since each element of $S$ has mass at least $t^{4/3}/s$, all but $o(n)$ elements of $a_0 S$ are in the arc. Therefore **every** element of $a_0 T_w$ lifts to size $o(q)$, because it occurs as a difference from inside that arc. This is for fixed $w<1$.

For $0<w<1/2$, the centred integer lifts $B$ of $a_0 T_w$ satisfy
$$
 |B+B|=|T_w+T_w|\le |T_{2w}|=(2+o(1))|B|.
$$
There is no wrap in the lift. Here is a direct one-dimensional argument. Translate the minimum of $B$ to zero and divide by the gcd of the differences to give $B'$ of size $m$, minimum zero and maximum $D$. Let $C$ be its projection modulo $D$, of size $m-1$. The sumset $2B'$ contains $B'\cup(D+B')$ of size $2m-1$, above the residues $C$. Thus $|C+C|\le |C|+o(m)$. For any $h\in C-C$ one has $|C\cap(C+h)|\ge 2|C|-|C+C|=(1-o(1))|C|$, by intersecting the two translates of $C$ inside $C+C$. The symmetric difference triangle inequality now shows $(C-C)+(C-C)\subseteq C-C$ for large $m$. Hence $C-C$ is a subgroup, and it is all of $\mathbb Z/D$ since $B'$ has gcd one. Summing the intersection lower bound over $h$ gives $D\le (1+o(1))|C|$.

Undo the normalization. By symmetry of the original lifts and the presence of zero the containing progression is centred at zero, with endpoints the extremes of $B$. Its step divides the positive extreme. Since $m\gg_w n\gg p$ with $n/p\to\infty$ and the progression spans $o(q)$, the step is a positive integer less than $p$. In the original group this proves that $T_w$ is contained in a centred progression of unit step $d_w$ and length $(2w+o(1))n$, missing $o(n)$ of its elements. A unit step here means a step invertible modulo $q$.

We record a uniqueness fact. If all but $o(m)$ points of a progression of $m\to\infty$ terms and unit step $d$ belong to a progression of unit step $d'$ and length $m'\le(2-\epsilon)m=o(q)$, with $m=o(q)$, then $d=\pm d'$ for large $q$. Indeed, if $l=o(m)$ indices are lost, all differences $j$ from $1$ to $m-2l-1$ occur among the remaining indices, by testing the $m-j$ possible pairs. Thus $[j d/d']_q$ has absolute value at most $m'-1$ throughout that range. The first step also has absolute value at most $m'-1$, so by induction these representatives cannot wrap. It follows that $|[d/d']_q|\le(m'-1)/(m-2l-1)<2$, proving the fact.

## 3. One progression for nearly all of each level

Fix the step $d=d_{1/3}$ for $S$. For any fixed $0<\delta<1/4$ take $w=(1-\delta)/3$. Since $T_w\subseteq T_{1/3}$, uniqueness gives $d_w=\pm d$. In the coordinates with this step, $3T_w$ is contained in the centred interval of length $(2(1-\delta)+o(1))n$. Conversely $|3T_w|\ge 3|T_w|-2$ by integer addition along the short progression, using $|U+V|\ge |U|+|V|-1$ on the line. Since $3T_w\subseteq T_{1-\delta}$, (3) implies that all but $o(n)$ differences in $T_{1-\delta}$ have these coordinates of size at most $(1-\delta+o(1))n$.

Each difference has at most $n$ representations. Thus all but $(\delta^2+o(1))n^2$ ordered pairs of $d^{-1}S$ have circular distance at most $n$. Some arc of radius $n$ about a member contains all but $(\delta^2+o(1))n$ elements. Lift this arc to the integers. Trim $\lceil2\delta n\rceil$ elements from each extreme. The remaining diameter is at most $n$ for large $p$, since otherwise every pair across the trimmed extremes would have circular distance greater than $n$ (the arc has length $2n+1=o(q)$). Moving from an interval of $n+1$ integers to $n$ costs at most one more point. Letting $\delta$ decrease to zero proves
$$
 |d^{-1}S\ \triangle\ I|=o(n)
 \tag{4}
$$
for a suitable interval $I$ of $n$ consecutive residues. The step used here is the step fixed before choosing $\delta$.

## 4. Synchronizing the steps and centres

Choose one reference level $t_0$ strictly inside the range and the step $d$ given there. For every other fixed level use (4). The lengths divided by $s$ converge to the continuous positive values $|\{g^{3/4}>t\}|$. For two fixed levels with length ratio less than $3/2$ in the limit, the sets are nested and the smaller progression is contained in the larger up to $o(n)$ terms. The uniqueness fact therefore gives the same step up to sign. Any two fixed levels can be connected by a finite chain with these length ratios. Thus the single multiplier $a=d^{-1}$ works for each fixed level, with the point beyond which it works allowed to depend on the level.

In these coordinates let $b_t$ be a nearest integer to the centre of a best interval at level $t$. For comparable levels $t,t'$ as above we have
$$
 |[b_t-b_{t'}]_q|=o(s). \tag{5}
$$
Indeed their intervals intersect, so their centres differ by $O(s)$ using suitable lifts. Use the mixed tuple of levels $(t,t,t,t')$. The argument of [§5 of the inverse note](sharp-slicing-inverse.md), using continuity at all four levels, shows its additive count differs by $o(s^3)$ from the centred interval integral. Replacing the level sets by their progressions costs $o(s^3)$ since changing one input costs its error times the product of two other sizes. After lifting the intersecting intervals together, all diameters and the centre discrepancy are $O(s)=o(q)$, so there is no wrap in the sum equation.

Pass to a subsequence with the scaled centre difference tending to $h$, and lengths divided by $s$ tending to $l,l'$ respectively. Ordinary Riemann sums show that the limiting count divided by $s^3$ is
$$
 \int_{h-l'/2}^{h+l'/2}(1_{I_l}*1_{I_l}*1_{I_l})(u)\,du,
 \qquad I_l=[-l/2,l/2].
$$
This has a unique maximum at $h=0$ since $0<l'<3l$ and the triple convolution is even and strictly decreasing on $(0,3l/2)$. The latter follows by differentiating the integral of the triangular convolution over the interval of length $l$ centred at $u$. The limiting count equals that maximum. This proves (5), and a finite chain gives the same conclusion relative to $b=b_{t_0}$ for every fixed level.

For any fixed $v>0$ the superlevel sets of $s\sigma(x)$ and $g([a x-b]_q/s)$ now differ by $o(s)$ points. For $0<v<g(0)$ this follows from $t=v^{3/4}$, (4) and (5). For $v\ge g(0)$ it follows from the sorted convergence, since the Gaussian level set at its maximum has measure zero. To justify integration in $v$, the intersection size divided by $s$ converges to $|\{g>v\}|$. Fatou shows that the sum of the pointwise minimum of the two laws in (1) has liminf at least $\int g=1$. Both total masses tend to one by the Riemann sum and $s=o(q)$. This proves (1).


## 5. Both digits and the displacement forced by the missing zero

The model in (1), denoted by $\gamma$, projects modulo $p$ to the uniform law up to $o(1)$ in $\ell^1$. Indeed the multiplier permutes the cosets modulo $p$. In each coset use the translated Riemann sum at mesh $p/s=o(1)$, truncated at distance $(q-1)/(2s)\to\infty$ in both directions. The scaled sums converge uniformly over translations by a mesh fraction, by monotonicity on the two tails. This proves the first assertion of (2).

To retain uniform errors at the finer scale, use the subprobability $\tau(x)=\min(\sigma(x),\gamma(x))$ on the actual residue classes. It has mass $1-o(1)$, is bounded by $g(0)/s$ and is obtained by thinning the vertex probability within each class. Then for **every** $z\bmod q$,
$$
 \boxed{\quad
 (\tau*\tau)(z)=\frac{1}{s\sqrt{2\pi}}
   \exp\left(-\frac{[az-2b]_q^2}{2s^2}\right)+o(1/s).
 \quad}\tag{6}
$$
Indeed the sup norm of the difference from $\gamma*\gamma$ is bounded by $2\|\gamma\|_\infty\|\gamma-\tau\|_1=o(1/s)$. In centred coordinates the discrete circular convolution gives the ordinary Gaussian convolution on the line. To see the uniformity, first restrict both coordinates to $[-Cs,Cs]$, with uniform error $O(s^{-1}\int_{C-1}^\infty g)$ by the supremum bound. For fixed $C$ there is no wrap, and translated sums converge uniformly to the integral after multiplying by $s$, by uniform continuity and the bounded number of boundary cells. Finally send $C$ to infinity. The integral is $(g*g)(u)=(2\pi)^{-1/2}\exp(-u^2/2)$.

The actual independent-endpoint mass $(\sigma*\sigma)(z)$ is at least this thinned mass. Thus all classes with $|[az-2b]_q|\le Cs$ occur for each fixed $C$ and large $p$. At $z=0$ the left side in (6) vanishes identically since the original sum condition forbids this class. This proves the displacement in (2). In particular, of the second digits $j\bmod p$ for which $z=pj$, there are $(2C+o(1))s/p$ in that central range, all nonzero and with mass $\gg_C 1/s$ each. The subprobability used for the uniform formula may depend on $p$. No such change of law is needed for the lower bound. The conclusion forces a structured interval of **populated** digits after the unit multiplier, with the missing digit far outside every fixed central range.

## 6. The actual shift law in the same coordinates

Under $\Pi$ put $U_i=[aX_i-b]_q/s$. With probability $1-o(1)$ we have $U_1+U_2=U_3+U_4$ as real numbers. Indeed this holds modulo $q/s$ and all four coordinates are tight by (1). The joint law of $(U_1,U_2,U_3)$ converges weakly to the probability density
$$
 \kappa^{-1}\prod_{i=1}^4 g(u_i)^{3/4},
 \qquad u_4=u_1+u_2-u_3.
 \tag{7}
$$
Here no thinning is used. In [the projection formula (5)](sharp-slicing-inverse.md), replacing $\sigma$ by $\gamma$ costs $o(1)$ in total absolute mass. In fact
$$
 \|\sigma^\alpha-\gamma^\alpha\|_{4/3}^{4/3}
 \le q^{\beta/3}\|\sigma-\gamma\|_1^{1-\beta/3}=o(1)
$$
by concavity of the power and Hölder. The same norm bounds without the difference are $O(1)$. Expand the difference of products, applying ordinary convolution Young and Cauchy–Schwarz to the compatible sums. On compact sets the result for $\gamma$ is a Riemann sum, since $s^{3-4\alpha}=s^\beta\to1/\kappa$ by $s=p^{2-o(1)}$. The total limiting integral is one by the Gaussian calculation in sharp slicing, or one can use tightness of the actual marginals. This proves (7).

In the orthogonal coordinates on the hyperplane in the sharp slicing note, the limiting law is an isotropic Gaussian with variance $2/3$ per orthonormal direction. The vector $(1,0,-1,0)$ projects onto the hyperplane with squared norm $2-2^2/4=1$. Hence $U_1-U_3=U_4-U_2$ in the limit has variance $2/3$, equal to $4/3$ times the marginal variance $1/2$. Thus the centred lift of the actual common shift, $[a(X_1-X_3)]_q/s$, has this limiting normal law. The start law at the same prime is included in (7).

## 7. Remaining global issue

The assignment $(a,b,s)$ is allowed to vary freely with the prime. For all good primes these formulae are consequences of the same two global probabilities $\mu,\Pi$. The model profiles are strongly displaced from their reflections by (2). An argument forcing the populated second digits to include zero at some prime must use more than the shape at a single prime. None of these implications yields the general polylogarithmic bound.

