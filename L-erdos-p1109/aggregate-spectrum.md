# From the same integer population to additive relations between crowded frequencies

2026-12-27. Local research draft, unreviewed. This is a proposed route beyond the list-local obstructions. Section 1 takes the four-cluster estimate of [Theorem L, Steps 0–8](thmL-writeup.md) as input. Sections 2–3 are elementary. No improvement of the exponent for the original problem is claimed.

## 1. A conditional reduction at the edge of the old argument

Write $e(t)=\exp(2\pi i t)$, $\|t\|$ for distance to the nearest integer. Fix $0<u<1/100$, set $v=u/10$, and put
$$
 X=\lfloor N^{1/(15/4-u)}\rfloor,\quad Y=X^{1/4+u},\quad
 \mathcal P=\{p\text{ prime}: X/2<p\le X\}.
$$
Work on the circle with the $N$ half-open bins of length $1/N$. In each bin count **all** fractions $a/p^2$ with $p\in\mathcal P$ and $0<a<p^2$, even those with $p\mid a$. Call the count $t$. Distinct fractions in one bin have distinct primes. Assume
$$
 \sum_{\mathrm{bins}:t\ge4} t^4\le X^{1+4u+o(1)}. \tag{C4}
$$
This follows from the indicated four-cluster bound because $1/N\le Y/X^4$ and $t^4\ll\binom t4$ for $t\ge4$. Each prime occurs only once per bin. This input is independent of the population.

Suppose $A\subseteq[1,N]$, $M=|A|\ge N X^{-1+v}$, and $p^2\nmid i+j$ for **every** $i,j\in A$ and $p\in\mathcal P$, allowing $i=j$. Write
$$
 F(\theta)=M^{-1}\sum_{n\in A} e(n\theta).
$$
Then for all but $o(|\mathcal P|)$ primes one can select a fraction $\alpha_p=a_p/p^2$ with
$$
 p\nmid a_p,\qquad
 X^{v/2}\le t(\alpha_p)\le X^{2u},\qquad
 |\operatorname{Im} F(\alpha_p)|\ge \tfrac12 X^{-2u}. \tag{1}
$$
Here $t$ is computed on the full array of fractions, before selection. The same population supplies every Fourier coefficient.

**Sampling estimate.** For any trigonometric polynomial $G$ of degree at most $2N$,
$$
 \sum_{\mathrm{bins}\ I}\sup_I |G|^2
 \le N\int_0^1 |G|^2+2\int_0^1 |GG'|
 \ll N\int_0^1 |G|^2 . \tag{2}
$$
Bound the supremum by the mean plus total variation in each bin, then use Cauchy–Schwarz and Parseval on the derivative.

**Proof of (1).** Orthogonality gives exactly
$$
 \sum_{a=1}^{p^2-1} F(a/p^2)^2=-1,\qquad
 \sum_{a=1}^{p^2-1}(\operatorname{Im} F(a/p^2))^2
 =1+\sum_{a=1}^{p^2-1}(\operatorname{Re} F(a/p^2))^2 . \tag{3}
$$
By (2) with $G=F$, the total squared mass in bins with $t<X^{v/2}$ is $O(X^{v/2}N/M)=O(X^{1-v/2})$. The fractions with $p\mid a$ lie in separate bins from one another since their reduced denominators are distinct primes or equal primes with distinct numerators. They cost $O(N/M)$. Bins with $t>X^{2u}$ contain at most $X^{-6u}\sum_{t\ge4}t^4\le X^{1-2u+o(1)}$ fractions in total. Thus the loss in (3) is below $1/2$ for all but $o(|\mathcal P|)$ primes.

In the retained bins the total number of fractions is at most $X^{1+4u-3v/2+o(1)}$, again by (C4). Hence all but $o(|\mathcal P|)$ primes have at most $X^{4u}$ retained fractions. A retained imaginary part of the size in (1) follows. This argument uses the sign of the forbidden sum. Ordinary occupancy alone supplies only absolute values.

## 2. Two simultaneous energy requirements

Let $R$ be the set of selected fractions in (1), so $|R|=X^{1-o(1)}$. Define
$$
 E_N(R)=\#\{(\alpha,\beta,\gamma,\delta)\in R^4:
                 \|\alpha+\beta-\gamma-\delta\|\le1/(2N)\}.
$$
Then
$$
 E_N(R)\gg {M\over N}|R|^4 X^{-8u}
             \ge X^{3-8u+v-o(1)}. \tag{4}
$$
In fact the same lower bound holds with the cutoff replaced by the triangular kernel and the summands signed by the product of the four signs $\epsilon_\alpha=\operatorname{sgn}(\operatorname{Im}F(\alpha))$.

To prove this, put $G(n)=\sum_{\alpha\in R}\epsilon_\alpha e(n\alpha)$. Its mean on $A$ has imaginary part at least $|R|X^{-2u}/2$. Thus $\sum_{n\in A}|G(n)|^4\ge M(|R|X^{-2u}/2)^4$. On the circle put $K(t)=(1-2N\|t\|)_+$. Its Fourier coefficients are
$$
 \widehat K(n)={1\over 2N}\left({\sin(\pi n/(2N))\over\pi n/(2N)}\right)^2
$$
with the continuous convention at zero, by convolving two intervals. These coefficients are nonnegative, summable, and $\gg1/N$ for $1\le n\le N$. Expanding $\sum_{n\in\mathbb Z}\widehat K(n)|G(n)|^4$ gives the signed sum, whose absolute upper bound is $E_N(R)$. This proves (4). The same proof works on **every subset** of $R$ with its own cardinality on the right, and therefore also on either sign class.

The additive energy $E(A)=\#\{a+b=c+d:a,b,c,d\in A\}$ must satisfy
$$
 E(A)\ge M^3 X^{-10u+v-o(1)}. \tag{5}
$$
Indeed $R$ occupies at least $|R|X^{-2u}$ bins. By (1) their squared suprema of $G=F^2$ are each at least $X^{-8u}/16$. Now (2) and $\int |F|^4=E(A)/M^4$ give (5). This implication by itself does not control sets with large additive energy.

**A sufficient next estimate.** For some fixed $0<u<1/100$, prove $E_N(R)\le X^{3-8u-\eta}$ for some $\eta>0$ for every selection of one reduced fraction per prime on $(1-o(1))|\mathcal P|$ primes meeting the crowding interval in (1). It would suffice to find an offending subset contradicting the subset form of (4), or to rule out (4) and (5) jointly with (3). The stated estimate would give
$$
 f(N)<N X^{-1+v}\ll N^{11/15-\delta(u)},\qquad
 \delta(u)={1-v\over 15/4-u}-{4\over15}
           ={u\over 6(15/4-u)}>0 . \tag{6}
$$
The arithmetic in the last expression uses $v=u/10$. For example $u=1/1000$ asks for an upper exponent below $2.992$ in (4). The estimate is an open target, not a result of this note.

## 3. A restriction on rational concentration, independent of (C4)

Fix $0<\sigma\le1$ and a fixed $C>0$. For any choice of one reduced fraction $\alpha_p=a_p/p^2$ per prime in a subset of $\mathcal P$, any integer $1\le D\le X^C$, and any real $\beta$, we have
$$
 \#\{p:\|D\alpha_p-\beta\|\le X^{-2-\sigma}\}
       \ll_{C,\sigma} X^{1-\sigma/6}. \tag{7}
$$
This excludes a single translated rational grid with polynomial denominator at the indicated **rescaled** resolution. In particular at width $1/N$ the bound applies when $D\le N X^{-2-\sigma}$. It also excludes a union of $o(X^{\sigma/6}/\log X)$ such grids from containing a positive fraction of the primes. It does not exclude progressions with general real step.

**Proof.** Write $\Delta=X^{-\sigma}$ and $\kappa=\sigma/6$. Discard the $O_C(1)$ primes dividing $D$. Suppose at least $X^{1-\kappa}$ primes remain in the set. All satisfy $\|\beta p^2\|\le\Delta$. Among their consecutive gaps at least half are $O(X^\kappa)$, so there is one $h\ll X^\kappa$ giving $\gg X^{1-2\kappa}$ distinct starts $n$ with
$$
 \|2h\beta n+h^2\beta\|\le2\Delta .
$$
Two of these starts differ by $1\le d\ll X^{2\kappa}$. Put $b=2hd$ and $\lambda=\|b\beta\|\le4\Delta$. We also have $\lambda\ge1/(2X^2)$, since for any retained $p$ the fraction $bD\alpha_p$ has denominator $p^2$ once $b\ll X^{3\kappa}<p$, and $bX^{-2-\sigma}=o(X^{-2})$.

After multiplication by $d$ the starts satisfy $\|\pm\lambda n+dh^2\beta\|\le2d\Delta$ with one fixed sign. A monotone line segment meets $O(1+\lambda X)$ relevant integers and each contributes $O(1+d\Delta/\lambda)$ possible starts. Hence
$$
 X^{1-2\kappa}\ll (1+\lambda X)(1+d\Delta/\lambda).
$$
Here $1+\lambda X+Xd\Delta=o(X^{1-2\kappa})$. Thus $\lambda\ll X^{-1-\sigma+4\kappa}$. Every retained prime now satisfies $\|\lambda p^2\|\le b\Delta$. On $[X/2,X]$ the derivative of $\lambda t^2$ is at least $\lambda X$, so their number is
$$
 \ll(1+\lambda X^2)\left(1+{b\Delta\over\lambda X}\right)
 \ll 1+X^{1-\sigma+4\kappa}=o(X^{1-\kappa}).
$$
This is a contradiction. $\square$

## 4. Keeping the arithmetic data

For each chosen $\alpha_p$ keep three companions in the same bin, their prime and numerator labels and the actual minors $a_i p_j^2-a_j p_i^2$. The small-height part can be discarded under the auxiliary inputs in [Theorem L](thmL-writeup.md). Indeed the dyadic line count $O(H^{4+o(1)})$ and per-line point count $X^{o(1)}$ there, including the scale multiplicity $O(Y/H)$, bound the number of clusters with primitive height at most $Y X^{-2u}$ by $Y^4 X^{-6u+o(1)}=X^{1-2u+o(1)}$. Removing their participating primes loses $o(|\mathcal P|)$ selections. Each retained selection has at least three companions for large $X$ and then every such witness has primitive height above that cutoff. This extra assertion is dispensable for (1)–(7).

The [arithmetic tensor transfer test](../arithmetic-tensor-geometry/applications.md) gives an explicit example in which the projected elliptic curve and height do not recover individual square lifts. Retain the actual columns and the signed residues when studying interactions between four bins. Merely summing the old point bound over four independent lines loses the desired saving.

## 5. A second scale shared by translates of the same population

For this section assume the full squarefree-sum condition, or at least avoidance also in the second prime band below, and take $0<u\le10^{-4}$. Set $A_h=\{x:x,x+h\in A\}$ and $S_h(\theta)=\sum_{x\in A_h}e(x\theta)$. Let $r_+,r_-$ be the ordered representation counts for sums and differences of $A$. Then, identically in $\theta$,
$$
 \sum_h e(h\theta) S_h(\theta)^2=\sum_s r_+(s)^2e(s\theta),
 \qquad
 \sum_h |S_h(\theta)|^2=\sum_d r_-(d)^2e(d\theta). \tag{8}
$$
In the first sum $(x,y,h)$ gives two representations $x+(y+h)=(x+h)+y$. These ordered pairs of representations recover $h$ uniquely. In the second one use $x-y=(x+h)-(y+h)$. In particular $\sum_h |A_h|^2=E(A)$, and $\sum_h |A_h|=M^2$.

Let $\mathcal H=\{h:|A_h|\ge M X^{-10u}\}$. By (5) its complement carries at most $M^3 X^{-10u}=o(E(A))$ in squared size. In particular $|\mathcal H|\ge M X^{-10u+v-o(1)}$, so the zero shift is negligible in count. Put
$$
 u'={76u\over 1+20u},\qquad v'=u'/10,\qquad
 X'=\lfloor N^{1/(15/4-u')}\rfloor=X^{1+20u+o(1)} .
$$
Here $u'<1/100$ and $(1+20u)(1-v')=1+12.4u>1-v+10u$. Thus all fibres in $\mathcal H$ have size above $N(X')^{-1+v'}$ for large $N$.

Assume (C4) at this new scale as well. For each prime $p$ of this second band let $B_p$ be the reduced numerators whose bins have occupancy in $[(X')^{v'/2},(X')^{2u'}]$. These sets depend only on $N$ and the scale. All but a vanishing fraction of primes have $|B_p|\le(X')^{4u'}$. For almost all second-band primes there is one $a\in B_p$ for which with $\alpha=a/p^2$
$$
 -\operatorname{Re}\sum_s r_+(s)^2 e(s\alpha)
      \ \ge\ {E(A)\over 2(X')^{4u'}}. \tag{9}
$$
Indeed at each $p$ the sum of the signed terms on the left over all nonzero numerators is $E(A)$ by avoidance of zero. Their absolute values are bounded by the second sum in (8). For each $h$, apply (2) to $S_h$ and add over $h$. The total error from low bins and nonreduced fractions is $O((X')^{v'/2} N M^2)=o(|\mathcal P'| E(A))$ by (5) and the displayed scale comparison, where $\mathcal P'$ denotes the second band. High bins cost at most $(X')^{1-2u'+o(1)} E(A)$. Markov on the total discarded absolute mass gives (9).

In addition, for each $h\in\mathcal H$, the three shifts $0,h,2h$ of $A_h+A_h$ all avoid zero at each tested prime square. Averaging the three Fourier identities with weights $1/4,1/2,1/4$ gives
$$
 \sum_{a=1}^{p^2-1}
 \cos^2(\pi h\alpha)\operatorname{Re}\big(e(h\alpha)S_h(\alpha)^2\big)
       =-|A_h|^2,\qquad \alpha=a/p^2. \tag{10}
$$
The same deletion bounds as in §1 apply separately to every such $h$, uniformly in the **number** of exceptional primes. Thus for all but $o(|\mathcal P'|)$ primes, a proportion $1-o(1)$ of these shifts by count have some $a\in B_p$ contributing at least $|A_h|^2/(2(X')^{4u'})$ to the negative sum. This follows by double counting bad incidences. In particular, for each such prime one numerator serves at least $(1-o(1))|\mathcal H|/(X')^{4u'}$ shifts. It need not be the same numerator as in (9). The exceptional prime sets can depend on $h$.

The open issue is to exploit these two requirements together. Replacing the terms in (10) by their absolute values discards both the sign and the translate. Simply applying (5) on smaller fibres has a rapidly growing exponent loss, since $u'$ is approximately $76u$.

Finite checks in [the regression script](code/check_aggregate_spectrum.py) use exponent histograms for (8) and verify the congruence exclusions for (3) and (10). They do not prove an asymptotic estimate.

