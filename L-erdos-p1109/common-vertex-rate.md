# A quantitative two-digit estimate for the original integers

> **Later status.** See [the growing-band bound](growing-rank-gap.md) for a stronger asymptotic size estimate. The cyclic tail lemma of §2 here is still an input.

Local proof draft, 2026-12-27. This combines [the common vertex argument](common-vertex-slicing.md) with [the optimized Gaussian tail](sharp-slicing-gaussian-tail.md). The main extra step is a tail estimate for an actual cyclic lift under the optimizing law. It turns qualitative arithmetic alignment into a power bound for the fraction of primes lost. We do not assume any quantitative version of the inverse theorem for the ordering of the Gaussian.

> The current bound is (6) in §5, which improves the remainder in (1).

## 1. Statement

Use $L=\log(2N)$, $\ell=\log L$, $m=8/11$, $c_*=\log(3\sqrt3/4)$, $a=c_*/2$, $K=\tfrac12\log(\pi e)-\log4$, $C_2$ as in [the common vertex estimate, (2)](common-vertex-slicing.md), and $P(u)$ as in [the optimized local threshold](sharp-slicing-gaussian-tail.md). For every nonempty $A\subseteq[1,N]$ occupying at most half the classes modulo every odd prime square, in particular for sets with squarefree sums, we obtain
$$
 \boxed{\quad
 \frac{\log |A|}{\log N}\le
 m-\frac{4c_*}{121\ell}
 -\frac{C_2+(2c_*/121)P(\ell)}{\ell^2}
 +O(\ell^{-11/5}).\quad} \tag{1}
$$
With $T=\log\ell$, $V=\log T$ and $J=\log(4/(c_*\sqrt\pi))$, the expansion begins
$$
 m-\frac{4c_*}{121\ell}
 -\frac{C_2+c_*V/121}{\ell^2}
 -\frac{c_*}{121}\frac{V/2+1+J}{T\ell^2}
 +O\left(\frac{(1+V)^2}{T^2\ell^2}\right).
$$
The implicit form (1) keeps the entire function $P$ to an error smaller than any fixed power of $1/\log\ell$ in the numerator of the order $\ell^{-2}$ term. No matching lower bound is claimed.

## 2. A cyclic tail estimate

Consider optimizing laws as in [the common vertex argument](common-vertex-slicing.md) with $\beta=O(1/\ell)$, $\beta>0$, $r=4/(3-\beta)$, $\delta=r-1$, quadruple law $\Pi$ and marginal $\mu$. Let $Z$ be the absolute value of a centred cyclic lift divided by a positive scale,
$$
 Z(x)=|[a' x-b']_q|/s,
$$
where $[\cdot]_q$ is a centred representative and $a',b'$ are integers. Suppose $Z$ converges in law to the absolute value of a random variable of density $g(x)=\pi^{-1/2}e^{-x^2}$. Then
$$
 \Pr_\mu\!\left(Z\ge (1-o(1))\sqrt{\tfrac12\log\ell}\right)
   \le \ell^{-1/2+o(1)} . \tag{2}
$$
Only the triangular inequality for distance on the circle is needed. It gives $Z_1\le Z_2+Z_3+Z_4$ on the actual quadruples. By the four-linear inequality of [Freiman information, (1)](freiman-information.md), the tail $p_t=\Pr(Z\ge t)$ satisfies
$$
 p_t\le C\max\left(p_{5t/12}^{1/\delta},p_{t/6}^{3/\delta}\right).
$$
Indeed when one slot exceeds $t$, another exceeds $5t/12$ or all three other slots are at least $t/6$. As in §2 there, both $(5/12)^{1.05}/\delta$ and $3(1/6)^{1.05}/\delta$ exceed one by a fixed amount eventually. Tightness permits a sufficiently small starting tail on a fixed interval $[t_0,6t_0]$, so the induction gives $p_t\ll e^{-c t^{1.05}}$. No a priori second moment or rate of convergence in law is required.

Consequently $\Phi(t)=\log\mathbb E_\mu e^{tZ}$ converges uniformly on each bounded interval to the log moment of the absolute Gaussian. For example truncate $Z$ at a large fixed height, then use the uniform tail estimate and a finite mesh in $t$. The limiting log moment is at most $t^2/4+\log2$ for $t\ge0$. Since $rZ_1\le Z_1+\delta(Z_2+Z_3+Z_4)$, the four-linear inequality with exponentials also gives
$$
 \Phi(t)\le(3/\delta)\Phi(\delta t).
$$
Take $t=\sqrt{2\log\ell}$. For fixed large $R$ iterate until $\delta^j t\in[R,4R]$, possible for all large $\ell$ since $\delta\to1/3$. Then $j=O(\log\log\ell)$, $(3\delta)^j=1+o(1)$ and
$$
 \frac{\Phi(t)}{t^2}\le(3\delta)^j
             \left(\frac14+\frac{\log2+o(1)}{R^2}\right).
$$
Let $R\to\infty$ after the upper limit. Markov's inequality at this $t$ proves (2). The absolute value and the circle both matter here. A Taylor expansion at zero of the uncentred $Z$ would have a nonzero linear term.

## 3. Quantifying the common vertex restriction

Write $M=|A|$, $\rho=E(A)/M^3$,
$$
 \widehat\beta_L=\frac{c_*}{2\ell+K-P(\ell)},\qquad
 \beta(b)=\widehat\beta_L+b/\ell^2 .
$$
It suffices to work on sequences with
$$
 \log M=mL+O(L/\ell),\qquad
 \log\rho+\widehat\beta_L\log M\ge-O(L/\ell^2). \tag{3}
$$
Indeed if (1) fails with unbounded positive scaled error, the original three-prime bound gives the first relation, and substituting the violated bound into $11\log M-8\log N-O(\ell)\le\log\rho$ gives the second. This uses $P(\ell)=\tfrac12\log\log\ell+O(1)$.

Take $\beta_+=\widehat\beta_L+\ell^{-3/2}$ and a maximizing probability $\mu_+$ on $A$, using the notation $F_A$ of [the common vertex estimate](common-vertex-slicing.md). Since $\widehat\beta_L-\beta_L=o(\ell^{-2})$ for the earlier $\beta_L$, the same secant argument from $\beta_L-\ell^{-2}$ gives
$$
 H(\mu_+)\ge mL-O(L/\sqrt\ell).
$$
Use $\mathcal P=\{p:L/\ell<p\le L\}$. The first-residue constant primes have total log weight $O(L/\sqrt\ell)$. Indeed reindex by the product of those primes. The new interval has length at least $\exp(H(\mu_+))$, so the three-prime band for it lies above $L$. The resulting support bound gives the stated log weight by subtraction. On all remaining primes the first-residue cap vanishes uniformly by [the prime quotient dichotomy](optimizer-small-primes.md).

Fix a sequence of remaining primes. Put $q=p^2$, $u=\log p$ and let $\sigma$ be the projected law. At exponent $\alpha_+=(3-\beta_+)/4$, the projection bound gives $\mathcal E(\sigma^{\alpha_+})\ge1$. Thus
$$
 W=\mathcal E(\sigma^{3/4})\ge \kappa-O(\ell^{-1/2}),
 \qquad \kappa=e^{-c_*},
$$
by $1\le q^{\beta_+} W^{1-\beta_+/3}$ and $u=\ell+O(\log\ell)$. The sorted profile converges at a scale $s=p^{2-o(1)}=o(q)$ to $g$, and there are a unit $a'$ and a translation $b'$ with $[a'X-b']_q/s$ converging in law to $g$. Here we use [the common-law inverse, §§3–6](sharp-slicing-inverse.md) and [the arithmetic ordering, §§2–4](sharp-slicing-arithmetic.md). Their local hypotheses are half support, vanishing cap, $\beta_+ u\to c_*/2$ and the tilted lower bound above. No reflection property is needed. Both profiles use the same scale.

We need a lower bound for $D=q/(4s)$. The separation proof of [the bounded remainder, §3](sharp-slicing-next-term.md) applies with the same cutoffs. It uses $W\to\kappa$ and sorted profile convergence at $s=p^{2-o(1)}$, hence $o(1)$ mass in the top $p^{8/5}$ places. After the restriction and normalization, the resulting scaled real density $F$ is supported on $[-D,D]$, still converges in $L^1$ to $g$, and satisfies
$$
 \mathcal E_{\mathbb R}(F^{3/4})\ge W-O(u^{-3/2})\ge \kappa-O(\ell^{-1/2}).
$$
Apply [the direct radius proof, §§1–2](sharp-slicing-radius.md) with its large parameter set to $\sqrt\ell$. Its allowed error $\log\log(\sqrt\ell)/\sqrt\ell$ dominates the present one. This gives
$$
 D\ge(1-o(1))\sqrt{\tfrac12\log\ell}.
$$
By (2) we can take as the test $D_p$ the preimage of $|[a'x-b']_q|\le q/4-p$. Its failure probability is at most $\ell^{-1/2+o(1)}$, since $p/s=o(1)$, and each first residue contributes at most $(p-1)/2$ points. All conclusions are uniform by the sequential argument.

Discard vertices failing more than $\ell^{-1/3}|\mathcal P|$ tests among the nonconstant primes. By Markov the retained set $S$ has $\mu_+(S)=1-o(1)$. The same restriction argument as in [the common vertex estimate, (7)](common-vertex-slicing.md) gives simultaneously
$$
 F_S(\beta(b))\ge \log\rho+\beta(b)\log M-o(1)
 \quad(0\le b\le a\log\ell). \tag{4}
$$
For any optimizer on any nonempty subset of $S$ at such a parameter, if it is constant modulo $p$ but not $p^2$, it must fail the test at that prime with probability bounded below by an absolute positive constant. Otherwise along a subsequence a nonconstant second-digit law with vanishing maximum atom would have mass $1-o(1)$ on at most half the field, impossible by [the prime-field argument of §4](common-vertex-slicing.md). This is uniform as $\beta(b)u\to a$ throughout the range. Consequently the log weight of failures of the implication from first to second digit is $O(L\ell^{-1/3})$, including the discarded primes. This deduction uses the pointwise failure count on $S$ and holds separately for every optimizer.

## 4. A uniform prime threshold and integration

For $p\in\mathcal P$, $u=\ell+O(\log\ell)$. By [the local tail estimate, (1)](sharp-slicing-gaussian-tail.md) and the bound there for $P'$,
$$
 \ell^2(\beta_{\rm loc}(p)-\widehat\beta_L)
       =-a\log(p/L)+O(\ell^{-1/5}). \tag{5}
$$
Indeed the quadratic expansion error is $O((\log\ell)^2/\ell)$ and the change in $P$ is $O(1/\ell)$. For a sufficiently large fixed $C$, every prime in the list below $L\exp(-(b+C\ell^{-1/5})/a)$ therefore has $\beta(b)<\beta_{\rm loc}(p)$. Its first residue is constant on the optimizing support, and its second digit is fixed as well apart from the log weight bounded in §3.

We use only $\vartheta(x)=x+O(x/\log^2 x)$, for example from Trudgian, [Updating the error term in the prime number theorem, Theorem 1](https://arxiv.org/pdf/1401.2689#page=3). Uniformly for $0\le b\le a\log\ell$, the log product of the forced prime squares is at least
$$
 2L e^{-b/a}-O\!\left(L e^{-b/a}\ell^{-1/5}+L\ell^{-1/3}\right).
$$
The lower cutoff of the list loses $O(L/\ell)$, and a negative lower bound at the final parameters is harmless. By reindexing at that product, every active entropy divided by $L$ is at most
$$
 m(1-2e^{-b/a})_+
    +O\!\left(e^{-b/a}\ell^{-1/5}+\ell^{-1/3}\right).
$$
For a remaining interval of length $H$ the three-prime bound applies if its band is above $L$, and otherwise $\log H=O(\ell)$ as in [the adaptive estimate, (6)](adaptive-prime-slicing.md). At $b=0$ the product exceeds $N$, so $F_S(\beta(0))=0$.

Integrate as in [the common vertex estimate, §5](common-vertex-slicing.md), now to $b=a\log\ell$. The integrated error is $O(\ell^{-1/5})$ since the first error term retains the exponential weight. The omitted exponential tail is $O(1/\ell)$, and the substitution $\log M/L=m+O(1/\ell)$ from (3) costs $O((\log\ell)/\ell)$. Thus (4) gives
$$
 \log\rho\le -\widehat\beta_L\log M
   -\left(ma(1+\log2)+O(\ell^{-1/5})\right)L/\ell^2.
$$
Now $11\log M\le 8\log N+\log\rho+O(\ell)$. Expanding $1/(11+\widehat\beta_L)$ to the second order leaves error $O((1+P(\ell))^2/\ell^3)$, smaller than the error in (1). This proves the claimed bound.

## 5. Stronger final error

Using [the second stability estimate, (5)](sharp-slicing-gaussian-tail.md), the conclusion strengthens to
$$
 \boxed{
 \frac{\log |A|}{\log N}\le
 m-\frac{4c_*}{121\ell}
 -\frac{C_2+(2c_*/121)P(\ell)}{\ell^2}
 +O_\epsilon(\ell^{-5/2+\epsilon})
 }\tag{6}
$$
for every fixed $\epsilon>0$. It suffices to take $0<\epsilon<1/4$. The same preliminary reduction (3) applies. In §3 use the pointwise failure-count cutoff $\ell^{-1/2+\epsilon/2}|\mathcal P|$ instead of $\ell^{-1/3}|\mathcal P|$. Estimate (2) still makes the discarded vertex mass $o(1)$ and the log weight of exceptional primes becomes $O_\epsilon(L\ell^{-1/2+\epsilon/2})$. In (5) the normalized error becomes $O(\ell^{-1/2}(1+V)^{3/2})$ by the new local threshold, since the elementary expansion and variation of $P$ have smaller errors. The same integration now costs
$$
 O_\epsilon\left(\ell^{-1/2}(1+V)^{3/2}
       +(\log\ell)\ell^{-1/2+\epsilon/2}\right)
   =O_\epsilon(\ell^{-1/2+\epsilon})
$$
in the normalized energy estimate. This proves (6) by the same expansion.
