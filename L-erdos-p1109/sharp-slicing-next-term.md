# Resolving the next term in the local slicing threshold

> **Later status.** The [growing-band estimate](growing-rank-gap.md) further improves the global size bound. The single-prime result here is unaffected.

Local proof draft, 2026-12-27. This strengthens the error term of [the sharp slicing estimate](sharp-slicing.md). The improvement comes from a quantitative obstruction to attaining the real Gaussian constant inside a finite interval. It is also necessary to avoid sending the ratio of the slicing prime to $\log N$ to infinity too quickly. We prove that a sufficiently small **fixed** cap on each first residue is enough.

The final bounded-remainder statements are (9) in §8 for the local threshold and (12) in §9 for the general upper bound.

## 1. Statement

All logarithms are natural. Put $\kappa=4/(3\sqrt3)$, $c_*=-\log\kappa>0$. For a large odd prime $p$ set
$$
 q=p^2,\quad u=\log p,\quad v=\log\log u,\quad
 \beta=\frac{c_*}{2u}+a\frac{v}{u^2},\qquad \alpha=(3-\beta)/4.
$$
Here $a$ is fixed. There is an absolute $\delta_0>0$ with the following property. For every $a<c_*/8$ and every probability $\sigma$ on $\mathbb Z/q$ supported on at most $q/2$ points, if
$$
 \nu=\max_{r\bmod p}\sum_{x\equiv r\bmod p}\sigma(x)\le\delta_0,
$$
then, for all sufficiently large $p$ depending on $a$,
$$
 \boxed{\mathcal E_{\mathbb Z/q}(\sigma^\alpha)<1.} \tag{1}
$$
Conversely for every $a>c_*/8$ there are examples with $\nu=o(1)$ and support disjoint from its negative for which the left side exceeds one. This establishes the threshold to order $v/u^2$, with no assertion at equality. All energy forms use counting measure as in the sharp slicing note.

For squarefree sums, write $L=\log(2N)$, $\ell=\log L$, $V=\log\log\ell$. For every fixed $a<c_*/8$ and large $N$ we obtain
$$
 E(A)\le M^{3-\beta_N},\qquad
 \beta_N=\frac{c_*}{2\ell}+a\frac{V}{\ell^2}.
 \tag{2}
$$
In particular for $M=|A|\ge1$,
$$
 \boxed{
 \frac{\log M}{\log N}\le
 \frac8{11}-\frac{4c_*}{121\ell}
 -\left(\frac{c_*}{121}-o(1)\right)\frac{V}{\ell^2}.
 }\tag{3}
$$
The extra saving is asymptotic, with $V=\log\log\log\log(2N)$ increasing very slowly. The claim of sharpness concerns (1) only.

## 2. A fixed cap suffices at the tilted exponent

Suppose (1) fails on a sequence of primes. We use only $\mathcal E(\sigma^\alpha)\ge1$ at the prime square. For any restriction $\tau$ of $\sigma$ to at most $D$ points, Hölder gives
$$
 \mathcal E(\tau^\alpha)\le D^\beta
        \mathcal E(\tau^{3/4})^{1-\beta/3}. \tag{4}
$$
This uses at most $D^3$ compatible tuples. We have $q^\beta\to1/\kappa$.

Let $\lambda$ be the first-residue law on $\mathbb Z/p$. For four possibly different restrictions $\tau_i$ of $\sigma$ with first-residue measures $\lambda_i$, the mixed four-set form with inputs $\tau_i^{3/4}$ is bounded by the mixed form on $\mathbb Z/p$ with inputs $\lambda_i^{3/4}$. Indeed, condition on the four compatible first residues and apply ordinary Young in the high digits, where the equation includes a fixed translation from the carry. The four $L^{4/3}$ norms there are precisely the four projected masses to power $3/4$. The mixed form with inputs $\tau_i^\alpha$ is bounded by $q^\beta$ times this bound to power $1-\beta/3$, as in (4).

Sort the masses of $\lambda$ decreasingly and pass to a subsequence where each fixed rank converges. Let $t$ be the sum of their limits. We show $t=0$. One may take $k=k(p)\to\infty$ sufficiently slowly that the top $k$ masses have sum $t+o(1)$, $k=p^{o(1)}$, and $k\lambda^\downarrow_{k+1}=o(1)$. Indeed for the decreasing summable sequence of limits $b_i$, $k b_{k+1}\to0$; diagonalize with the first $k+1$ errors below $k^{-2}$. Let $\sigma_H$ be the restriction to those $k$ first residues and $\sigma_D$ the rest.

Every mixed term containing both types at exponent $\alpha$ tends to zero. At exponent $3/4$ on the first residues put $F=\lambda_H^{3/4}$ and $G=\lambda_D^{3/4}$. We have
$$
 \|F*(\pm G)\|_2\le\|F\|_1\|G\|_2
 \le (k\lambda^\downarrow_{k+1})^{1/4}=o(1),
$$
where $\pm G$ means $G(x)$ or $G(-x)$. Pair one slot of each type, allowing reflection in the equation, and use ordinary Young on the two other slots. The preceding mixed estimate then proves the assertion.

If $t>0$, apply the prime-modulus version of [sharp slicing, (1)](sharp-slicing.md) on the first residues to $\lambda_H$ normalized by its total mass. That version uses singleton fibres in the transform proof, since each nonzero difference generates the prime group. As $k<p/2$, the projection estimate and (4) with $D=kp$ give
$$
 \limsup\mathcal E(\sigma_H^\alpha)
 \le \kappa^{-1/2}\big(\kappa t^3+C\delta_0^{3/4}t^{9/4}\big)
 \le c_1 t^{9/4}
$$
with an absolute $c_1<1$ by choosing $\delta_0$ sufficiently small. If $1-t>0$, the normalized diffuse part has vanishing maximum first-residue mass. Applying [sharp slicing, (1)](sharp-slicing.md) directly at the prime square and then (4) with $D=q$ gives
$\limsup\mathcal E(\sigma_D^\alpha)\le(1-t)^3$.
A part of mass $o(1)$ has energy $o(1)$ by (4) and ordinary Young. Consequently $1\le c_1 t^{9/4}+(1-t)^3$ would fail whenever $t>0$. This proves $\nu=o(1)$ along any putative counterexample.

## 3. Locating and separating the scales of the atom sizes

Write $W=\mathcal E(\sigma^{3/4})$. Then
$$
 \kappa-O_a(v/u)\le W\le\kappa+o(1). \tag{5}
$$
This follows from (4) and the vanishing cap. The compactness and width proof in [§4 of the common-law note](sharp-slicing-inverse.md) now applies directly. It needs only $\nu\to0$, $W\to\kappa$, the half-support bound, $\mathcal E(\sigma^\alpha)\ge1$ and $\beta u\to c_*/2$. There is $s=p^{2-o(1)}=o(q)$ with $s\sigma^*(s\,\cdot\,)\to g=\pi^{-1/2}\exp(-(\,\cdot\,)^2)$ in $L^1$, where $\sigma^*$ is the even decreasing rearrangement. In particular any $p^{8/5}$ atoms carry total mass $o(1)$.

We need the upper error in $W$ much smaller than the unspecified $o(1)$. We will produce a restriction $\tau$ of mass $1-o(1)$ whose maximum point mass is at most $p^{-7/5}$. For its normalization $\bar\tau=\tau/\|\tau\|_1$, we claim
$$
 W\le\mathcal E_{\mathbb R}((\bar\tau^{3/4})^*)+o(1/u)
       \le \kappa+o(1/u). \tag{6}
$$

To prove (6), consider thresholds $d_j=p^{-7/5}u^{-12j}$ down to $p^{-8/5}$, keeping all $j$ with $d_j\ge p^{-8/5}$. Write $m_j$ for the mass on atoms $\ge d_j$. All these masses are $o(1)$. If $m_0<u^{-2}$ discard those atoms, changing $W$ by $O(u^{-3/2})$ by Young. In the other case some consecutive pair satisfies
$$
 m_{j+1}\le(1+u^{-4/5})m_j,
$$
since there are $\gg u/\log u$ steps and otherwise the growth from $u^{-2}$ exceeds one. Split into masses $H$ on atoms $\ge d_j$, $D$ on atoms $<d_{j+1}$, and the intervening band. Put $m=m_j$. The band costs $O((m u^{-4/5})^{3/4})=o(m)$ in the four-linear form, using $m\ge u^{-2}$. Every term mixing $H$ and $D$ without the band costs $O(u^{-3})$, by the same pairing estimate as in §2 since $|\operatorname{supp} H|\le1/d_j$ and $\|D\|_\infty\le d_{j+1}$. The all-$H$ term is at most $m^3$. Thus
$$
 W\le \|D\|_1^3\mathcal E((D/\|D\|_1)^{3/4})+m^3+o(m)+O(u^{-3}).
$$
The normalized energy here tends to $\kappa$ since the removed mass is $o(1)$ and $W\to\kappa$. As $\|D\|_1\le1-m$, its normalization gain absorbs $m^3+o(m)$. Take $\tau=D$, or the retained measure in the first case. In either case $\bar\tau$ has first-residue cap $O(p^{-2/5})$ by the point mass bound. Apply [sharp slicing, (7)](sharp-slicing.md) to prove (6). The profile $s\bar\tau^*(s\,\cdot\,)$ still converges in $L^1$ to $g$, since decreasing rearrangement is contractive in $L^1$ by the level-set formula.


## 4. A quantitative price for compact support

An alternative, identified by the independent audit session, is Christ's [A sharpened Hausdorff–Young inequality, Theorem 1.1](https://arxiv.org/pdf/1406.1210#page=2) with exponent $4/3$ in dimension one. Plancherel identifies the fourth power of the Fourier norm with the energy here. For a probability density $F$ this gives
$$
 \kappa-\mathcal E_{\mathbb R}(F^{3/4})
 \gg \mathrm{dist}_{4/3}(F^{3/4},\text{Gaussians})^2.
$$
One can take absolute values and normalize the approximating Gaussians at a cost of at most a factor two in distance. Taking powers $4/3$ then costs a bounded factor from $L^{4/3}$ to $L^1$ by Hölder. Thus (6) and the deficit estimate after §3 give $O_a(\sqrt{v/u})$ distance of the normalized sorted profile to a Gaussian in $L^1$. Under convergence to $g$, the approximating Gaussian parameters converge to those of $g$ (use the distribution functions at two distinct quantiles). Its missing tails on the complement of $[-D,D]$ already imply (7) below. We include a direct proof that does not require the sharpened inequality.

We give a short heat-flow estimate sufficient here. Let $F$ be an even probability density supported on $[-D,D]$, $D\ge2$, along a sequence converging in $L^1$ to the centred Gaussian $g$. Then for all late terms
$$
 \kappa-\mathcal E_{\mathbb R}(F^{3/4})\ge \exp(-C D^2). \tag{7}
$$
In the frame proof of [sharp slicing, §5](sharp-slicing.md) use the identical one-dimensional inputs $F_0(y)=c F(cy)$ for $c=\sqrt3/2$. This gives probability inputs and the initial frame integral is $2c^3\mathcal E_{\mathbb R}(F^{3/4})=\mathcal E_{\mathbb R}(F^{3/4})/\kappa$. The supports are contained in $[-2D,2D]$. The argument below concerns bounded step functions as used here, and extends to general densities by the monotone truncation argument of [the compactness proof](sharp-slicing-inverse.md).

For $1\le t\le2$ let $G_t$ be the heat solution from $F_0$ and let $m_t(x)$ be the expectation of $y$ under the probability proportional to
$$
 F_0(y)\exp(-(x-y)^2/(4t))\,dy .
$$
Then $|m_t(x)|\le 2D$, $m_t(0)=0$ and
$$
 (\log G_t)'(x)=\frac{m_t(x)-x}{2t},\qquad
 m_t'(x)=\frac{\operatorname{Var}_{t,x}(y)}{2t}=O(D^2).
$$
There is an absolute $c_2>0$ with $m_t(1)\ge c_2$ uniformly for late terms. This follows by the $L^1$ convergence of the rescaled inputs to a nondegenerate Gaussian, since the functions of $y$ in numerator and denominator at $x=1$ are uniformly bounded on the time interval and the limiting expectations are strictly positive. Positivity also follows by pairing $y$ and $-y$.

For each such $t$ there is $x\in[1,C_2D]$ with
$$
 |2m_t(x)-m_t(2x)|\ge c_2/2 .
$$
Otherwise iterate from $x=1$ by doubling. At the first power $2^j>4D/c_2$ one would have $m_t(2^j)\ge 2^j c_2/2>2D$, taking $C_2$ sufficiently large. At the frame arguments $(x,x,0,2x)$ the logarithmic derivatives thus violate the linear equation by at least $c_2/8$. The arguments range over the full equation hyperplane by the scaled frame isometry. The violation persists with half that size on a three-dimensional ball of radius $c_3 D^{-2}$ by the derivative bounds. On that ball every heat value is at least $\exp(-C_3D^2)$ by the support bound. The frame defect integrand in [sharp slicing, §5](sharp-slicing.md) equals the product of the heat powers times $3/16$ times the squared violation, by projection onto the unit normal. Integrating on this ball gives at least $\exp(-C_4D^2)$ for each $t\in[1,2]$, absorbing the polynomial volume. The bound on the total heat increment proves (7).

Apply (7) to $F=s\bar\tau^*(s\,\cdot\,)$ with $D=q/s$, using dilation invariance. Its real deficit is at most $O_a(v/u)$ by (6) and the lower bound on $W$. Therefore
$$
 q/s\gg \sqrt{\log u},\qquad
 \log(q/s)\ge \tfrac12 v-O_a(1). \tag{8}
$$

## 5. Retaining the effective width in Hölder

Let $J$ consist of the largest $d=\lceil s v\rceil$ atoms of $\sigma$. By (8) this is $o(q)$, and the mass on $J$ tends to one by the profile convergence. Write $W_0$ for the part of $W$ with all four slots in $J$ and $W_1$ for the remainder. Thus $W_0=\kappa+o(1)$ and $W_1=o(1)$, by the mixed Young bound. Hölder separately on the two parts gives, for $\theta=\beta/3$,
$$
 1\le q^\beta\big(e^{-\Delta}W_0^{1-\theta}+W_1^{1-\theta}\big),
 \qquad
 \Delta=\beta\log(q/d)\ge (c_*/4-o(1))v/u .
$$
Here $\log v=o(v)$, and $\Delta=o(1)$ since $s=p^{2-o(1)}$. For $0\le w\le1$ one has $w^{1-\theta}\le w+O(\theta)$ uniformly as $\theta\downarrow0$, by differentiating in $\theta$. Using (6) and the limit of $W_0$ yields
$$
 1\le q^\beta\left(\kappa-(\kappa c_*/4-o(1))v/u\right)
   =1+\big(2a-c_*/4+o(1)\big)v/u .
$$
This contradicts $a<c_*/8$, proving (1).

## 6. Matching single-prime examples

Let $s=q/(B\sqrt{\log u})$ for a sufficiently large fixed $B$, and centre at $j_0=\lfloor q/4\rfloor$. On the integers $|j-j_0|\le q/5$ take unnormalized mass $s^{-1}g((j-j_0)/s)$, zero elsewhere, and normalize to form $\sigma$. The support is disjoint from its negative and there is no wrap in the sum equation. Each first-residue mass is $O(1/p+1/s)$ by summing a unimodal function with mesh $p/s$. With the same $\alpha$ as above,
$$
 \mathcal E(\sigma^\alpha)
     =s^\beta\big(\mathcal E_{\mathbb R}(g^\alpha)+O(u^{-2})\big)
     =s^\beta(\kappa+O(1/u)).
$$
For details, the infinite-grid normalization error is $O(1/s)$ by monotonicity on each half-line. The three-dimensional summand for the energy is a constant times $\exp(-\alpha(x^2+y^2+z^2+(x+y-z)^2))$. For $\alpha$ near $3/4$ its first derivatives are bounded by $C\exp(-c(x^2+y^2+z^2))$ uniformly. Integrating over the grid cubes gives total Riemann error $O(1/s)$. In the truncated tails at least one of the first three variables exceeds $q/(15s)$ in absolute value. Gaussian integration or summation bounds the total omitted mass by $O(\exp(-c' q^2/s^2))$, absorbed for large fixed $B$. The same bound handles normalization. The real energy is differentiable at $3/4$ by Gaussian domination. Now
$$
 \log\mathcal E(\sigma^\alpha)
   =(2a-c_*/4+o(1))v/u,
$$
which is positive for $a>c_*/8$. These are single-prime measures. They need not arise from one integer set at all the primes.

## 7. Global conclusion

For any given $a<c_*/8$ choose $a'$ strictly between the two numbers. Use primes in $(C_0L,2C_0L]$ for a sufficiently large fixed $C_0$. For every subset of $A$ of size above a sufficiently large fixed constant there is such a prime where the first-residue cap is $\le\delta_0$. As in [sharp slicing, §6](sharp-slicing.md), the mean collision probability is at most the reciprocal of the size plus $O(1/C_0)$. Then $u=\ell+O(1)$ and
$$
 \frac{c_*}{2u}+a'\frac{\log\log u}{u^2}
 \ge \frac{c_*}{2\ell}+a\frac{V}{\ell^2}
$$
eventually, since $V\to\infty$. The local form is nondecreasing as $\beta$ increases. Thus (1) bounds it by one at $\beta_N$ for the chosen prime. The slicing induction and its bounded-size base from the sharp slicing note give (2). Inserting this into the three-prime energy alternative gives $M^{11+\beta_N}\ll N^8 L^{36}$ in its size range. Expanding, the $O(1/\ell^2)$ terms are $o(V/\ell^2)$. Taking $a$ arbitrarily close to $c_*/8$ gives (3). No estimate here forces a fixed gap below $8/11$.


## 8. Bounded remainder and the width at the local threshold

The remainder in (3) can be bounded by $O(1/\ell^2)$. In the local problem the transition in $\beta$ is in fact at
$$
 \boxed{\quad\beta_{\rm loc}(p)=\frac{c_*}{2u-\tfrac12 v}+O(1/u^2).\quad} \tag{9}
$$
Define the transition as the infimum of $\beta\in[0,1]$ for which an allowed measure has $\mathcal E(\sigma^{(3-\beta)/4})\ge1$. The same conclusion holds when support disjointness from the reflection is imposed. The proof below also explains how to pass from the $o(1)$ coefficient error to a bounded one without a quantitative classification of all near-extremizers of real Young.

Work along any sequence with
$$
 \beta=\frac{c_*}{2u}+O(v/u^2),\qquad \mathcal E(\sigma^\alpha)\ge1 ,
$$
under the fixed first-residue cap and half-support hypotheses of §1. The preceding compactness, separation and heat arguments apply up to (8). We first have $\log(q/s)=O(v)$. To see this, use the two parts of §5 with $d=\lceil s v\rceil$. As $W_0\to\kappa>0$ the inequality there and $q^\beta=\kappa^{-1}(1+O(v/u))$ imply $1-e^{-\Delta}=O(v/u)$, giving the assertion. We also have
$$
 \|\sigma-\bar\tau\|_1=O(v/u).
$$
Indeed in the second case of §3 the pure diffuse energy has coefficient $\|D\|_1^3\le(1-m)^3$ and its normalized value is at most $\kappa+o(1/u)$ by the sharp comparison and the small point mass bound. Thus $W\le\kappa-c m+o(1/u)$ for a fixed $c>0$, forcing $m=O(v/u)$. The first case has smaller loss.

Let $F=s\bar\tau^*(s\,\cdot\,)$ as in §4 and write $\epsilon(R)=\int_{|x|>R} F(x)\,dx$. Then
$$
 \epsilon(R)\ll v/u+\epsilon(R/4)^{3/2}. \tag{10}
$$
Indeed the real energy of $F^{3/4}$ is at least $\kappa-O(v/u)$ by (6). The part where all four coordinates are in $[-R,R]$ is at most $\kappa(1-\epsilon(R))^3$. If one coordinate is outside, the real equation forces a second coordinate outside $[-R/4,R/4]$. Sum over pairs and apply ordinary Young, costing $O(\epsilon(R/4)^{3/2})$. This proves (10). Choose a fixed $R_0$ large enough that by the profile convergence the last term in (10), including its constant, is at most $\epsilon(R/4)/2$ for $R\ge4R_0$. Iteration gives $\epsilon(4^jR_0)\ll 2^{-j}+v/u$ for all $j\ge0$. The same bound on mass outside the top $\lceil 2sR_0 4^j\rceil$ entries holds for $\sigma$ by the distance to $\bar\tau$ and rearrangement.

Group the compatible tuples according to the least $j\ge0$ for which all four coordinates lie among these top entries. Let $B_j$ be their share of $W$, so $\sum B_j=W$. Only $j=O(v)$ occur, and
$$
 B_j\ll (2^{-j}+v/u)^{3/4}\qquad(j\ge1)
$$
by applying Young with at least one slot in the previous tail. Thus $\sum (j+1)\sqrt{B_j}=O(1)$, since $v^2(v/u)^{3/8}\to0$. Apply Hölder as in (4) separately to the blocks. Uniformly for $0\le w\le1$ and small $\theta>0$ we have $0\le w^{1-\theta}-w\ll\theta\sqrt w$. Also $(C4^j)^\beta=1+O(\beta(j+1))$ in this range. Therefore
$$
 1\le\mathcal E(\sigma^\alpha)
  \le s^\beta\sum_j (C4^j)^\beta B_j^{1-\beta/3}
  \le s^\beta(W+O(\beta))
  \le s^\beta(\kappa+O(1/u)).
$$
Taking logarithms and using (8) yields
$$
 c_*\le\beta\log s+O(1/u)
 \le\beta(2u-\tfrac12 v)+O(1/u). \tag{11}
$$
In the other direction the examples of §6 have $\log s=2u-v/2-O(1)$ and log energy $\beta\log s-c_*+O(1/u)$. This proves (9). To spell out the uniformity, first confine the transition to $\beta=c_*/(2u)+O(v/u^2)$ using §§1–6. Failure of an absolute lower remainder bound would give a sequence for which $u^2(c_*/(2u-v/2)-\beta)$ tends to positive infinity. Apply the preceding argument along it, passing to subsequences as in the compactness step. Equation (11) gives a bounded upper limit instead. For each fixed prime the allowed measures form a compact set and the energy is continuous for these exponents, so the infimum in this range is attained. The example gives the matching bounded upper remainder.

As a further consequence, if $\mathcal E(\sigma^\alpha)\ge1$ with $\beta=c_* /(2u-v/2)+O(1/u^2)$, inequalities (8) and (11) force $q/s\asymp\sqrt{\log u}$. This conclusion is at the local threshold, under the small fixed cap. It does not apply to arbitrary unconditional vertex laws.

## 9. Final general estimate

Apply (9) with $p$ in the fixed band of §7. Uniformly there $u=\ell+O(1)$, so there is an absolute constant $C$ such that the induction in §7 holds at
$$
 \beta_N=\frac{c_*}{2\ell-\tfrac12\log\log\ell}-\frac{C}{\ell^2}.
$$
Consequently the more precise form of (3) is
$$
 \boxed{\frac{\log M}{\log N}
 \le\frac8{11}-\frac{4c_*}{121\ell}
            -\frac{c_*\,\log\log\ell}{121\ell^2}
            +O(1/\ell^2).} \tag{12}
$$
The local model fixes the two displayed correction coefficients for the local energy induction with the stated hypotheses. It gives no matching lower bound for $M$.
