# Both prime digits from one common set of vertices

> **Later status.** The [explicit rank gap](explicit-rank-gap.md) and [growing-band argument](growing-rank-gap.md) give stronger asymptotic size estimates.

Local proof draft, 2026-12-27. We strengthen [the integrated size estimate](sharp-slicing-constant.md) and [the adaptive two-branch estimate](adaptive-prime-slicing.md). The latter is not needed as an input. An optimizer chosen above the local transition selects a large common set $S$. At smaller parameters, **every** optimizer on **every subset of $S$** that is constant modulo many first digits must be constant modulo almost all of the corresponding prime squares. We need neither nesting of optimizers nor a union bound requiring simultaneous success at every prime for any one vertex.

> The later [quantitative estimate, (6)](common-vertex-rate.md) keeps the optimized tail function with a smaller remainder.

## 1. Statement

Let $A\subseteq[1,N]$ be nonempty and suppose it occupies at most $p^2/2$ residues modulo every odd prime square. This follows when every sum including each double is squarefree. Let $M=|A|$, $E(A)$ count ordered additive quadruples, and $\rho=E(A)/M^3$. Write
$$
 L=\log(2N),\quad\ell=\log L,\quad V=\log\log\ell,\quad
 m=8/11,\quad c_*=\log(3\sqrt3/4),\quad a=c_*/2,\quad
 K=\tfrac12\log(\pi e)-\log4,\quad
 \beta_L=\frac{c_*}{2\ell-V/2+K}.
$$
Along every sequence with $\log M/L\to m$,
$$
 \log\rho\le -\beta_L\log M
   -\left(ma(1+\log2)+o(1)\right)\frac{L}{\ell^2}. \tag{1}
$$
Consequently for all $A$ as above,
$$
 \boxed{\quad\frac{\log M}{\log N}\le
 m-\frac{4c_*}{121\ell}
 -\frac{c_*V}{121\ell^2}-\frac{C_2+o(1)}{\ell^2},\qquad
 C_2=\frac{2c_*}{121}
    \left(2(1+\log2)-K-\frac{c_*}{11}\right)
   =0.01589826683\ldots .\quad} \tag{2}
$$
We do not claim that this bound can be attained. It still has leading exponent $8/11$.

## 2. Selecting one law above the transition

To prove (1) it is enough to consider sequences with $\log M/L\to m$ and
$$
 \log\rho+\beta_L\log M\ge -O(L/\ell^2). \tag{3}
$$
Indeed a counterexample has this property along a subsequence. Use
$$
 F_T(\beta)=\max_{\mu\text{ probability on }T}
     \log\mathcal E_{\mathbb Z}(\mu^{(3-\beta)/4})
$$
for nonempty $T\subseteq A$. Here $\mathcal E_{\mathbb Z}(f)$ is the sum of $\prod_i f(x_i)$ on $x_1+x_2=x_3+x_4$. We recall the following properties from [the optimizer variation](sharp-slicing-inverse.md) and [the integrated estimate, §5](sharp-slicing-constant.md).

* $F_T$ is convex. At every active probability $\mu$ the entropy $H(\mu)$ is a subgradient. The corresponding quadruple law $\Pi$, proportional to the product on the equation, has all four marginals $\mu$.
* For sets $S_i\subseteq T$,
$$
 \Pi(X_i\in S_i,\ 1\le i\le4)\le\prod_i \mu(S_i)^{(3-\beta)/4}. \tag{4}
$$
In fact apply Fourier Hölder to four restricted functions and use maximality after normalization. The inequality is valid for all fibres of any additive coordinate on the positive support.
* For $\beta'<\beta$, $F_T(\beta)-F_T(\beta')\le(\beta-\beta')\log |T|$. Also $F_A(\beta_L-1/\ell^2)=0$ for large $N$ by [the forced progression argument](sharp-slicing-constant.md), since the product of forced primes then exceeds $N$.

Choose $\beta_+=\beta_L+\ell^{-3/2}$ and a maximizing law $\mu_+$ on $A$. By the uniform test and (3),
$$
 F_A(\beta_+)\ge \ell^{-3/2}\log M-O(L/\ell^2).
$$
The secant from $\beta_L-1/\ell^2$ therefore gives
$$
 H(\mu_+)\ge\log M-O(L/\sqrt\ell)=(m-o(1))L . \tag{5}
$$
Use the primes $\mathcal P=\{p:L/\ell<p\le L\}$, so $|\mathcal P|=(1+o(1))L/\ell$, $\log p/\ell\to1$ uniformly, and $\sum_{\mathcal P}\log p=(1+o(1))L$.

The support of $\mu_+$ is constant modulo only $o(|\mathcal P|)$ primes of this list. Otherwise a product of some of these primes between $N^\delta$ and $N^{2\delta}$ for a fixed sufficiently small $\delta>0$ would force the entire support into a progression. After reindexing the progression, its [three-prime band](upper-eight-eleven.md) is above $L$. Half occupancy is preserved by the affine changes of residues, giving support size at most $N^{m(1-\delta)+o(1)}$, contrary to (5). By [the large prime quotient dichotomy](optimizer-small-primes.md), the first-residue cap therefore tends to zero uniformly on the remaining primes.

## 3. Short lists inside each first residue

For all but $o(|\mathcal P|)$ primes there is a set $D_p\subseteq\mathbb Z/p^2$ with
$$
 \mu_+(X\bmod p^2\in D_p)=1-o(1),\qquad
 \max_{j\bmod p}|D_p\cap(j+p\mathbb Z/p^2)|=o(p). \tag{6}
$$
These statements are uniform over the retained list. One proof is the primitive near-unit peak in [the common-law inverse, §§3–6](sharp-slicing-inverse.md). A unit multiplier puts almost all the mass on $o(p^2)$ consecutive residues, and such an interval has at most $o(p)+1$ points per first residue. The proof uses half occupancy only.

Here is a shorter argument requiring no ordering of the local arithmetic progressions. Let $\sigma$ be the law modulo $p^2$ and $\lambda$ its projection modulo $p$ on a sequence of the remaining primes. With $\alpha_+=(3-\beta_+)/4$, (4) gives $\mathcal E(\sigma^{\alpha_+})\ge1$ and $\mathcal E(\lambda^{\alpha_+})\ge1$. Since $\beta_+\log p\to c_*/2$ and the cap vanishes, [the common-law inverse, §§3–4](sharp-slicing-inverse.md) gives a set $D$ of $o(p^2)$ atoms of $\sigma$ carrying $1-o(1)$ mass. This uses only the single-prime compactness and $s=o(p^2)$, with the hypotheses just checked.

We claim that any $o(p)$ first residues have $\lambda$-mass $o(1)$. Otherwise the largest $k=o(p)$ masses have total bounded below. Enlarge $k$ to $j=o(p)$ with $j\lambda_{j+1}^\downarrow=o(1)$, where the arrow indicates decreasing rearrangement. Indeed minimize $j\lambda_{j+1}^\downarrow$ over $k\le j\le\lfloor\sqrt{kp}\rfloor$ and use the divergent sum of $1/j$ in this interval. Let $H$ denote the top $j$ residues and $D'$ their complement. Every projected mixed tuple with at least one slot of each type has total probability $o(1)$. To see this, bound the tuple probabilities by (4) with first-residue indicators and sum over the projected equation. At exponent $3/4$ pair a heavy and a light slot and use
$$
 \|\lambda_H^{3/4}*(\pm\lambda_{D'}^{3/4})\|_2
 \le \|\lambda_H^{3/4}\|_1\|\lambda_{D'}^{3/4}\|_2
 \le (j\lambda_{j+1}^\downarrow)^{1/4}.
$$
Here the sign denotes optional reflection. Pair the other slots by ordinary Young. At exponent $\alpha_+$ Hölder raises this bound to $1-\beta_+/3$ with a bounded factor $p^{\beta_+}$ from at most $p^3$ tuples. This proves the mixed estimate. If $\lambda(H)=z$, the marginal and (4) now give $z\le z^{3-\beta_+}+o(1)$. Thus $z\to1$. But [the prime-field comparison, (8)](sharp-slicing-inverse.md) forbids even half the field from carrying $1-o(1)$ mass at a vanishing largest atom. This contradiction proves the claim.

Set $\eta=\sqrt{|D|/p^2}$. The first residues containing more than $\eta p$ elements of $D$ number at most $\eta p$. Deleting them costs $o(1)$ in mass by the claim, giving (6). The sequential proof implies uniformity by choosing a worst offending prime if necessary.

## 4. A common vertex set that survives all subsequent choices of weights

Delete the exceptional primes from $\mathcal P$ and call the remaining family $\mathcal P'$. By averaging (6) and Markov there is $S\subseteq A$ with $\mu_+(S)=1-o(1)$ such that **each** vertex of $S$ fails $X\bmod p^2\in D_p$ at most $o(|\mathcal P|)$ times among $p\in\mathcal P'$, with a uniform bound. Since all four marginals of $\Pi_+$ equal $\mu_+$, restricting to $S$ loses only $o(1)$ of the normalized quadruple mass. Renormalization can only improve the restricted test. Thus
$$
 F_S(\beta_+)\ge F_A(\beta_+)-o(1).
$$
For each fixed $b\ge0$ put $\beta(b)=\beta_L+b/\ell^2$. Eventually $\beta(b)<\beta_+$. The norm comparison of §2 on $S$, the uniform test on $A$ and $|S|\le M$ imply
$$
 \boxed{\quad F_S(\beta(b))\ge\log\rho+\beta(b)\log M-o(1).\quad} \tag{7}
$$
In particular the lower bound is retained at smaller parameters even if the maximizing law changes completely.

Let $T\subseteq S$ be nonempty, and take any optimizer $\nu$ on $T$ at $\beta(b)$, with $b$ in a fixed bounded interval. On all but $o(|\mathcal P|)$ of the primes in $\mathcal P'$, the law $\nu$ assigns $1-o(1)$ mass to the test $D_p$. This follows by averaging the pointwise failure bound over $\nu$, then applying Markov. The exceptional set can depend on $\nu$ but its size bound is uniform.

On these good primes, if the positive support is constant modulo $p$, it is also constant modulo $p^2$ for large $N$. Indeed write its points as $x=r+py$. The map $x\mapsto y\bmod p$ is additive on quadruples. If nonconstant, its largest atom tends to zero by [the quotient dichotomy](optimizer-small-primes.md), and (4) gives tilted energy at least one for its law. Just as for $\lambda$ in §3, $\beta(b)\log p\to c_*/2$ gives energy at exponent $3/4$ at least $\sqrt\kappa-o(1)$, where $\kappa=e^{-c_*}$. But (6) puts $1-o(1)$ of this law on $o(p)$ points. Truncating to them changes the energy at $3/4$ by $o(1)$ by Young, and the prime-field sharp comparison gives at most $\kappa+o(1)$. Since $\kappa<\sqrt\kappa$, this is impossible.

In particular for each fixed $b\ge0$ and $0<t<e^{-b/a}$, the local transition (1) of [the integrated proof](sharp-slicing-constant.md) and [the forced first residue](optimizer-small-primes.md) force constancy modulo $p$ at every $p\in\mathcal P$ with $p\le tL$. We have now proved constancy modulo $p^2$ at all but $o(|\mathcal P|)$ of them. The logarithm of the product of those squares is $(2t+o(1))L$. This is a common congruence for the whole positive support, not just for a typical pair.

## 5. Integrating the two-digit restriction

The last result holds for every optimizer on $S$. For $b<a\log 2$ with $b\ge0$, choose $t>1/2$ to force singleton support. Then $F_S(\beta(b))=0$. For $b\ge a\log 2$ take $t<e^{-b/a}$ and reindex the progression of length at most $N^{1-2t+o(1)}$. Using the three-prime bound as in §2 and then increasing $t$ gives, for every optimizer $\nu_b$,
$$
 \limsup H(\nu_b)/L\le m(1-2e^{-b/a})_+. \tag{8}
$$
The endpoint $b=a\log2$ is included by using fixed $t<1/2$ before passage to the limit.

Put $G_S(b)=\ell^2 F_S(\beta(b))/L$. Its derivative is $H(\nu_b)/L$ almost everywhere. Along any sequence the derivatives are bounded by one and the union of the exceptional sets is null. Use the upper-limit form of Fatou's lemma on $[0,T]$, starting with $G_S(0)=0$. For every fixed $T>a\log 2$,
$$
 \limsup G_S(T)
 \le m\int_{a\log2}^T(1-2e^{-b/a})\,db
 =m\left(T-a(1+\log2)+2ae^{-T/a}\right).
$$
By (7) and $\log M/L\to m$, subtract $mT$ and let $T\to\infty$ after taking the upper limit. This proves (1).

The [three-prime energy alternative](three-prime-energy.md) gives $11\log M-8\log N-O(\ell)\le\log\rho$ along any sequence threatening (2), since the original upper bound forces $\log M/L\to m$. Thus
$$
 (11+\beta_L)\frac{\log M}{\log N}
 \le 8-\frac{ma(1+\log2)}{\ell^2}+o(\ell^{-2}).
$$
Expansion as in [the integrated proof, §6](sharp-slicing-constant.md) proves (2). The explicit improvement relative to that proof is $4c_*\log 2/121$.
