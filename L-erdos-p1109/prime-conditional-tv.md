# Conditional independence of typical prime residues in total variation

Local proof draft, 2026-12-27. Work under [the two-digit near-equality hypothesis and notation](nested-prime-laws.md), with $n=L/\ell$. This strengthens the fixed-tuple distribution result of [typical prime shifts](typical-prime-shifts.md) to the resolution of individual residues. It uses saturation after restriction rather than an estimate for the decay of Fourier coefficients at increasing frequencies.

> Under the additional nested near-size hypothesis, [the full-pair theorem](two-full-shifts.md) now gives the starting residue law given both complete integer shifts at almost every active prime.

## 1. Statement

Fix $0<t<1/2$. Suppose $T\subseteq S$ attains the limit at $b(t)$ as in [§2 of the nested-law theorem](nested-prime-laws.md). Write $\mu$ for any optimizer there, $X\sim\mu$, and $\sigma_p$ for the law of $X_p=X\bmod p^2$. Use the good primes $\mathcal P$ in $(tL,L/2]$, with $P=|\mathcal P|=(1/2-t+o(1))n$. Let $s_p=s_*(p)=p^2/(4\sqrt{\log\ell})$ and $g(z)=\pi^{-1/2}e^{-z^2}$. All entropies use natural logarithms.

For **any** finite or countable random variable $Y$ jointly distributed with $X$, if $H(Y)=o(L/\ell^2)$ then
$$
 \boxed{\quad\frac1P\sum_{p\in\mathcal P}
 \mathbb E_Y\,\|\mathcal L(X_p\mid Y)-\sigma_p\|_1=o(1).\quad} \tag{1}
$$
The norm here is twice total variation distance. The exceptional primes can depend on the choice of $Y$. In particular $Y$ can include the complete residue data at any $o(L/\ell^3)$ chosen primes of size $O(L)$. It need not be a deterministic function of $X$. Sections 6–7 below allow many more labels with additive structure, including the complete four-endpoint data at any $o(L/\ell)$ other good primes.

For each fixed $d$ and all but $o(P^d)$ ordered distinct tuples $\mathbf p=(p_1,\ldots,p_d)$, the actual vertex and four-slot laws satisfy
$$
 \begin{aligned}
 \mathcal L_\mu((X_p)_{p\in\mathbf p})&=\bigotimes_{p\in\mathbf p}\sigma_p+o_{\ell^1}(1),\\
 \mathcal L_\Pi((X_{i,p})_{1\le i\le4,\,p\in\mathbf p})
     &=\bigotimes_{p\in\mathbf p}\Gamma_p+o_{\ell^1}(1),\\
 \Gamma_p(x_1,x_2,x_3,x_4)
     &=1_{x_1+x_2=x_3+x_4\bmod p^2}\prod_i\sigma_p(x_i)^\alpha,\qquad
 \alpha=(3-\beta(b(t)))/4 .
 \end{aligned} \tag{2}
$$
The last arrays have total mass $1+o(1)$ and can be normalized. The first line holds on average conditionally on any given $Y$ as in (1), with the same **unconditional** product as comparison. The four-slot assertion is unconditional. All statements apply simultaneously to a fixed finite nested chain on the common active interval.

## 2. A bound for optimized lists after any low-entropy partition

For a probability $\sigma$ on $\mathbb Z/p^2$ and $\lambda>0$ define
$$
 U_{p,\lambda}(\sigma)=\sum_j(\sigma(j)-\lambda/s_p)_+
 =\max_{D\subseteq\mathbb Z/p^2}
       \big(\sigma(D)-\lambda|D|/s_p\big),\qquad
 U_\lambda=\int_{\mathbb R}(g(x)-\lambda)_+\,dx .
$$
By [maximal width, §4](nested-prime-laws.md), $U_{p,\lambda}(\sigma_p)=U_\lambda+o(1)$ uniformly at the good primes. This is immediate from the $L^1$ convergence of the rescaled sorted profile and the Lipschitz positive part.

We prove
$$
 \frac1P\sum_p\mathbb E_Y U_{p,\lambda}(\sigma_{p,Y})
        =U_\lambda+o(1),\qquad \sigma_{p,y}=\mathcal L(X_p\mid Y=y).
 \tag{3}
$$
The lower bound follows from convexity. For the upper bound assume a fixed positive excess along a subsequence. By Markov applied to $-\log\Pr(Y=y)$ at a threshold $o(L/\ell^2)$ chosen to dominate its mean, all but $o(1)$ of the mass is on values with probability at least $\exp(-o(L/\ell^2))$. For example take the threshold $\sqrt{(1+H(Y))L/\ell^2}$. Since all the quantities are at most one, some such $y$ satisfies
$$
 P^{-1}\sum_p U_{p,\lambda}(\sigma_{p,y})\ge U_\lambda+2\epsilon
$$
for fixed $\epsilon>0$. Choose for each prime a maximizing list $D_p$ for this $y$ and set
$$
 W(x)=P^{-1}\sum_p
   \big(1_{x\bmod p^2\in D_p}-\lambda |D_p|/s_p\big).
$$
We have $W\le1$ and $\mathbb E(W\mid Y=y)\ge U_\lambda+2\epsilon$. Thus the set of vertices in $T$ with $W\ge U_\lambda+\epsilon$ has conditional mass at least $\epsilon$ and unconditional mass at least $\epsilon\Pr(Y=y)$. This step needs no deterministic dependence of $Y$ on $X$.

By [restriction at fixed parameter](nested-prime-laws.md) this set still attains the limit. Optimize again there. Its new law has the same maximal sorted profile outside $o(n)$ primes, so its expectation of $W$ is at most $U_\lambda+o(1)$ by the defining maximum for each list. This contradicts the vertex condition and proves (3).

## 3. Vanishing convexity gap implies the total variation estimate

Use the convex function $\phi(z)=z^2/(1+z)$ for $z\ge0$. Since $\phi(0)=\phi'(0)=0$ and $\phi''(\lambda)=2/(1+\lambda)^3$, we have
$$
 \frac1{s_p}\sum_j\phi(s_p\sigma(j))
   =\int_0^\infty\frac{2 U_{p,\lambda}(\sigma)}{(1+\lambda)^3}\,d\lambda.
$$
Dominated convergence in (3) and the analogous unconditional formula show that the average Jensen gap for the left side under $Y$ is $o(1)$. Write $v=s_p\sigma_p(j)$ and $z=s_p\sigma_{p,Y}(j)$. The exact identity
$$
 \phi(z)-\phi(v)-\phi'(v)(z-v)
      =\frac{(z-v)^2}{(1+z)(1+v)^2} \tag{4}
$$
shows that
$$
 \frac1P\sum_p\mathbb E_Y\frac1{s_p}\sum_j
             \frac{(z-v)^2}{(1+z)(1+v)^2}=o(1).
$$
The linear term cancels because $\mathbb E_Y z=v$.

For every fixed $\eta>0$ and all large $N$ we can restrict for each $p$ to a set of at most $C_\eta s_p$ atoms with $v\le2$, losing at most $\eta$ of the $\sigma_p$ mass. This follows by truncating the sorted Gaussian at a fixed radius and omitting the atoms where $s_p\sigma_p(j)>2$, of total mass $o(1)$ by $L^1$ convergence to the bounded density $g<1$. On the retained atoms the sum of $(1+z)(1+v)^2/s_p$ is at most $9(C_\eta+1)$ for every $Y$. Cauchy–Schwarz with (4) makes the average $\ell^1$ difference there $o_\eta(1)$. On omitted atoms the mean cost is at most $2\eta$ by the marginal identity. Let $\eta\downarrow0$ to obtain (1).

## 4. Fixed tuples and the four-slot law

For each $i\le d$ apply (1) with the earlier residue coordinates of the tuple adjoined to $Y$. Their extra entropy is $O_d(\ell)$. For any deterministic choice of the earlier primes the error averaged over the next prime is $o(1)$, uniformly in the earlier choices, since otherwise one could select a violating sequence. Deleting the earlier primes from the average has negligible effect. The chain rule for probabilities and telescoping total variation now prove the conditional version of the first line of (2) on average over ordered tuples. Remove a vanishing fraction by Markov. The unconditional version follows directly.

Write $Q=\prod_{p\in\mathbf p}p^2$, $\sigma$ for the joint residue law and $\tau=\bigotimes_{p\in\mathbf p}\sigma_p$. For the retained tuples,
$$
 \|\sigma^\alpha-\tau^\alpha\|_{4/3}^{4/3}
 \le Q^{\beta(b(t))/3}\|\sigma-\tau\|_1^{1-\beta(b(t))/3}=o(1)
$$
by concavity and Hölder. The prefactor is bounded for fixed $d$. Both input norms are bounded by the same calculation. Telescoping the four factors on the componentwise equation and applying Young shows the compatible product arrays built from $\sigma^\alpha$ and $\tau^\alpha$ differ by $o(1)$ in $\ell^1$. The second array is exactly $\bigotimes\Gamma_p$. Each $\Gamma_p$ has mass $1+o(1)$ by [the single-prime projection bound, (7)](sharp-slicing-inverse.md), since the projected first cap vanishes and $\beta(b(t))\log p\to c_*/2$. The first array dominates the true joint projection of $\Pi$ pointwise by [the four-indicator inequality](common-vertex-slicing.md). Since the true projection has mass one, (2) follows. Replacing $\sigma_p$ by its actual arithmetic Gaussian approximation in the arrays is valid by the same argument.

## 5. Scope for actual shifts

By taking images and using conditional total variation, (2) determines the two starts in total variation on average given the **projected** tuple of shifts. For the product comparison array, conditional on shift residues $h_p$, each prime gives two independent starts of law proportional to $\sigma_p(x)^\alpha\sigma_p(x+h_p)^\alpha$. For probability laws $P,Q$ on shifts and starts, the mean $\ell^1$ error of their conditional laws weighted by $P$'s shift marginal is at most $2\|P-Q\|_1$, by the triangle inequality and contraction under projection. Use arbitrary probability kernels at zero-mass shift values. This justifies the claimed transfer after normalizing the product arrays.

The conditioning in (1) also permits any given low-entropy function of the full shift as auxiliary data for a **single vertex** under $\Pi$. The full shift itself is not known to meet that entropy condition. The [conditional midpoint proof](typical-prime-shifts.md) gives weak Gaussian limits given the full shift. The separate [full-shift argument](full-shift-tv.md) uses a diagonal collision estimate to reach total variation given that entire shift.

## 6. More labels when their additive errors carry little information

The collaboration thread suggested using the label equation to increase the entropy allowance by a factor $\ell$. The following version only assumes a small entropy of the error **on the actual optimizing quadruples**. No deterministic bound on the number of possible errors is needed.

Let $Y=y(X)$ be a label in a countable abelian group, put $Y_i=y(X_i)$ under $\Pi$, and let $Z=Y_1+Y_2-Y_3-Y_4$. If
$$
 H(Y)=o(L/\ell),\qquad H_\Pi(Z)=o(L/\ell^2), \tag{5}
$$
then (1) holds for $X=X_1$ with the **entire tuple** $\mathbf Y=(Y_1,Y_2,Y_3,Y_4)$ as conditioning data, including the conditional first line of (2) for typical fixed tuples. All four slots are interchangeable for this conclusion. In particular any additive label of entropy $o(L/\ell)$ qualifies. This permits adjoining the complete residues at any $o(L/\ell^2)$ chosen primes of size $O(L)$. One may further adjoin arbitrary jointly distributed data of entropy $o(L/\ell^2)$ as detailed below.

To prove (3) fix $\lambda>0$. If it fails, choose lists $D_{p,\mathbf y}$ maximizing the expressions at the conditional laws given all four labels, with corresponding functions $W_{\mathbf y}(x)$ as in §2. For some fixed $\epsilon>0$ the event $W_{\mathbf Y}(X_1)\ge U_\lambda+\epsilon$ has probability bounded below because $W_{\mathbf Y}\le1$. Let
$$
 U_{\mathbf y}'=\{x\in T:y(x)=y_1,\ W_{\mathbf y}(x)\ge U_\lambda+\epsilon\}.
$$
For some $\delta>0$ uniformly on all nonempty such sets,
$$
 F_{U_{\mathbf y}'}(\beta)\le F_T(\beta)-\delta L/\ell^2,\qquad \beta=\beta(b(t)). \tag{6}
$$
Otherwise a sequence of them would attain the limit. Reoptimizing there contradicts the displayed pointwise condition by the maximal sorted profile exactly as in §2. This argument also gives (6) for the larger set defined by the inequality on $W_{\mathbf y}$ alone.

By Markov on information content choose at most $K_0=\exp(o(L/\ell))$ labels and $K_1=\exp(o(L/\ell^2))$ errors covering probability $1-o(1)$ for each of the four labels and the error. For fixed labels in that list the probability under $\Pi$ of the specified four labels and $X_1\in U'_{\mathbf y}$ is at most
$$
 \exp(-\delta L/(4\ell^2))\prod_{i=1}^4 w(y_i),
 \qquad w(y)=\Pr(Y=y)^{1/r},\quad r=4/(3-\beta).
$$
Indeed use Fourier Hölder on the four restricted integer inputs, (6) for the first input, and the original optimum for the other three. Restrict $w$ to the retained list. By Young on the label group, the product summed for a fixed error is at most $\|w\|_{4/3}^4\le K_0^\beta\|w\|_r^4\le K_0^\beta$. Hence the first-slot event has probability at most
$$
 o(1)+K_1 K_0^\beta\exp(-\delta L/(4\ell^2))=o(1),
$$
a contradiction. This proves (3), and §§3–4 apply since adding residue coordinates does not change $Z$ except for zero components.

For extra data $V$ of entropy $o(L/\ell^2)$, use lists $W_{\mathbf y,v}$ chosen for the joint conditional laws and retain only $\exp(o(L/\ell^2))$ values of $V$ of total probability $1-o(1)$. For each retained $v$ separately impose $W_{\mathbf y,v}(X_1)\ge U_\lambda+\epsilon$ in the first slot, dropping the condition $V=v$ when upper bounding. Apply the same exponential estimate and union bound over $v$ **after** removing the common exceptional labels and errors. This proves the claim for any coupling of $V$ to the optimizing quadruple, without a label equation for $V$. The deterministic label in (5) remains a function of one vertex.

In particular under the parallelogram parametrization $X_1=x,\ X_2=x+h+k,\ X_3=x+h,\ X_4=x+k$, the conclusion passes by convexity to **both** $h\bmod M$ and $k\bmod M$ together whenever $\log M=o(L/\ell)$. Take $y(x)=x\bmod M$. Thus for any such sequence of moduli the mean conditional total variation from the unconditional starting law tends to zero at almost all tested primes. The exceptional set can include primes dividing $M$. With $M$ depending arbitrarily on the target prime, or with both full shifts supplied, this argument does not give the same conclusion.

## 7. Both shifts modulo a product of any sublinear number of good prime squares

The collaboration thread supplied the following stronger use of the prime-square tests. Fix **any** sequence $\mathcal R\subseteq\mathcal P$ with $|\mathcal R|=o(n)$, where $n=L/\ell$. For $M=\prod_{p\in\mathcal R}p^2$, put $\mathbf Y=(X_i\bmod M)_{1\le i\le4}$. Then
$$
 \frac1P\sum_{p\in\mathcal P}
 \mathbb E_{\mathbf Y}\|\mathcal L(X_1\bmod p^2\mid\mathbf Y)-\sigma_p\|_1=o(1).
 \tag{7}
$$
This permits $\log M=o(L)$ in this family, even when $\log M$ is much larger than $L/\ell$. The conclusion applies in particular given both $h\bmod M,k\bmod M$. The set $\mathcal R$ is fixed before averaging over the target prime. It can contain the exceptional primes for its own prediction problem. The same extension to typical fixed target tuples as in §4 holds by adjoining earlier targets to $\mathcal R$.

To prove (7), identify the single-vertex labels with the product group $G=\prod_{p\in\mathcal R}\mathbb Z/p^2$. The trivial group is allowed. Write $T_0=\log\ell$. For a small fixed $\epsilon>0$ the label at $p$ passes the test
$$
 |[a_p X-c_p]_{p^2}|\le(1+\epsilon)p^2/4
$$
except with probability at most $\ell^{-(1+\epsilon)^2+o(1)}$, uniformly by [the cyclic tail argument](prime-support-arcs.md), (3), at the maximal width $p^2/(4\sqrt{T_0})$. The expected number of failed tests is $o(n/\ell)$. Markov gives a set $U$ of labels of probability $1-o(1)$ such that every element of $U$ fails $o(n/\ell)$ tests, uniformly. Use only labels actually realized on the optimizing support, so each projection still occupies at most half the classes.

Let $F_U^G$ be the log energy maximum with the group equation and counting norms as in [the common vertex proof](common-vertex-slicing.md). We claim
$$
 F_U^G(\beta(b(t)))=o(L/\ell^2). \tag{8}
$$
First take $\beta(0)$. Every first digit is constant on the positive support of any optimizer on $U$ at that parameter. Indeed $\beta(0)<\beta_{\rm loc}(p)$ uniformly for $p\le L/2$ in the tested interval by [the local transition](sharp-slicing-constant.md), since $2\log(p/L)\le-2\log2$. A nonconstant first digit would have vanishing cap by [the prime quotient argument](optimizer-small-primes.md), and the four-indicator bound would contradict that transition. Both the variation and the Fourier Hölder argument apply to the finite group.

For this optimizer on $U$, all but $o(n/\ell)$ second-digit tests have success $1-o(1)$ by averaging the pointwise failure bound and then using Markov. Within a fixed first residue the slightly enlarged arc meets at most $(1+\epsilon)p/2+O(1)$ second residues since its multiplier is a unit. If the second digit is nonconstant, its law $\lambda$ has vanishing maximal atom and energy at exponent $3/4$ at least $\sqrt\kappa-o(1)$ by the quotient and tilted-energy arguments. Yet restricting to the most massive $\lfloor p/2\rfloor$ points of the arc, or all its points if fewer, loses mass at most $\epsilon+o(1)$ by averaging. This changes the energy by at most $4(\epsilon+o(1))^{3/4}$ by telescoping and Young. The restricted energy is at most $\kappa+o(1)$ by [the prime-field comparison](sharp-slicing-inverse.md). Fix $\epsilon$ so small that $\kappa+4\epsilon^{3/4}<\sqrt\kappa$. This proves that the second digit too is constant outside $o(n/\ell)$ exceptions.

The optimizing support on $U$ consequently has log size at most $O(\ell)o(n/\ell)=o(n)$. Young gives $0\le F_U^G(\beta(0))\le\beta(0)o(n)=o(L/\ell^2)$. Increasing the parameter to $\beta(b(t))$ costs at most $b(t)\log|U|/\ell^2=o(L/\ell^2)$ by the norm comparison and $\log|G|=O(\ell|\mathcal R|)=o(L)$. This proves (8).

Finally use the proof of §6 with the exact label equation, restricting the four labels to $U$ before the sum. The cost of this restriction is $o(1)$ in probability by the four marginal identities. Instead of the upper bound $K_0^\beta$, the product of the four weights summed on this equation is at most $\exp(F_U^G(\beta(b(t))))$ since the restricted weight has $\ell^r$ norm at most one. This costs $\exp(o(L/\ell^2))$ by (8), still absorbed by (6). The same proof allows adjoining the extra arbitrary low-entropy data of §6. This is independence on average for the next target, not a simultaneous total variation estimate for a growing product or for two complete integer shifts.
