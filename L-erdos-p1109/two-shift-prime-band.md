# Simultaneous two-shift bias at a logarithmic band of primes

Local proof draft, 2026-12-27. The collaboration thread supplied the common hidden mask, optimization estimates and twisted character test. This extends [the exact one-prime countermodel](two-shift-exact-optimizer.md) to a positive proportion of logarithmic primes. It illustrates the distinction between local avoidance at all primes of a chosen band and global half occupancy at all primes. The latter fails for the construction on its natural scale.

> Under the additional nested near-size hypothesis, [the full-pair theorem](two-full-shifts.md) now gives the starting residue law given both complete integer shifts at almost every active prime.

## 1. Statement

Let $X\to\infty$, $u=\log X$, and take **all** primes $p_j\in(X,2X]$, $1\le j\le m$, so $m\sim X/u$. Put $q_j=p_j^2$, $Q=\prod_j q_j$. Use
$$
 \beta=\frac{c_*}{2u+K-P(u)-u^{-1/10}},\qquad
 r=4/(3-\beta),\quad r'=4/(1+\beta),\quad\alpha=1/r
$$
as in [the exact example, §1](two-shift-exact-optimizer.md). We construct $A\subseteq[1,N]$ with $\log N\sim(2C+2)X$ for the fixed constant $C=10^4$, such that:

* $A\bmod q_j$ is disjoint from its negative for every $j$.
* For every exact nonnegative energy optimizer of counting $\ell^r$ norm one, at **each** visible prime the projected vertex law has an arithmetic Gaussian profile at width $q_j/(4\sqrt{\log\log p_j})$, up to vanishing relative scale error. The corresponding four-slot projection and full single-shift conclusion hold separately at each prime.
* For the actual weighted parallelogram law of that optimizer, uniformly over $j$,
$$
 \mathbb E_{h,k}\mathrm{TV}\big(\mathcal L(x\bmod p_j\mid h,k),
                  \mathrm{Unif}(\mathbb Z/p_j)\big)
 \ge \tfrac12(2/\pi)^4-o(1). \tag{1}
$$

The set has $\log |A|/\log N\to1$ and violates the original all-prime hypothesis by the three-prime bound. In particular it cannot serve as a near-extremal set for the original problem on this natural scale. This result separates the available individual prime inputs even with $m\asymp\log N/\log\log N$ simultaneous primes. Section 7 proves product approximation for every fixed-size tuple. We make no total variation assertion for the full growing tuple of $m$ primes.

## 2. Simultaneous masks

Take a prime $R$ with $\log R\sim C X$ and an integer $B\asymp X$ divisible by four. Put $A_j=B^{j-1}$, $\chi(t)=\operatorname{sign}(\cos(2\pi t))$ on the unit circle, and $\delta=2^{-m}$. For a vector $b\in\{\pm1\}^m$ the mask on $\mathbb Z/R$ is
$$
 S_b=\{y:\chi(A_j y^2/R)=b_j\text{ for every }j\}.
$$
With normalized Fourier coefficients the following statements hold uniformly in $b$ and in each optional twist $e(\pm A_j y^2/R)$, $e(t)=\exp(2\pi i t)$:
$$
 \begin{aligned}
 \mathbb E 1_{S_b} &=\delta(1+o(u^{-10})),\\
 \mathbb E 1_{S_b}(y)e(\pm A_j y^2/R)&=\delta(2b_j/\pi+o(1)),\\
 \max_{\xi\ne0}|\widehat M(\xi)|&\le
      \exp((1-C/2+o(1))X),
 \end{aligned} \tag{2}
$$
where $M$ is the indicator, with or without the twist.

First impose the conditions $\chi(A_j t)=b_j$ for uniform continuous $t\in[0,1)$. Up to a null set each condition restricts just the $j$-th base-$B$ digit to half the alphabet. Thus the probability is $\delta$. Given the conditions the conditional expectation of $e(\pm A_j t)$ is $2b_j/\pi+O(1/B)$ by a Riemann sum over that digit, uniformly in the tail digits. Passing to $t\in R^{-1}\mathbb Z/\mathbb Z$ costs $O(B^m/R)$ in the unnormalized integrals, since the functions have variation $O(B^m)$ and $B^m=\exp((1+o(1))X)$. No grid point is at a sign boundary since $R$ is odd.

On this discrete grid the Fourier $\ell^1$ norm before composition with $y^2$ is at most $(O(\log R))^m=\exp((1+o(1))X)$, by the interval bound applied to each factor and convolution. Multiplication by $A_j$ permutes the field and the optional character twist only translates a Fourier transform. Now substitute $t=y^2/R$. The nonconstant terms of the expansion contribute at most $R^{-1/2}$ times that $\ell^1$ bound at every frequency by the quadratic Gauss estimate. The constant term contributes only at frequency zero. This proves (2), since $\log(1/\delta)=O(X/u)$.

## 3. Restriction and stability with vanishing mask density

Let $D=R^\beta\delta^{1+\beta}$. In counting norm the maximum energy for nonnegative unit $\ell^r$ inputs supported on any one mask is $D(1+o(u^{-10}))$. Near equality within relative $o(1)$ implies $o(1)$ distance in that norm to the normalized mask. Mixed energies of four normalized masks, with arbitrary sign vectors, are $D(1+o(u^{-10}))$.

To check the errors in [the one-prime restriction proof, §2](two-shift-exact-optimizer.md), work first in probability norm. The scale of the target is $\delta^{1+\beta}=\exp(-(\log2+o(1))X/u)$. Dropping coefficients of modulus below $R^{-1/32}$ costs at most
$$
 R^{-(4-r')/32}=\exp(-(C c_*/16+o(1))X/u).
$$
The sparse dual test has at most $R^{1/8}$ modes and its fourth-power restriction error is at most $\exp((1-3C/8+o(1))X)$ by (2). Both are negligible relative to the target, even multiplied by $u^{10}$. The zero-frequency contribution gives the stated value, and the same bounds on nonzero frequencies with Parseval give the mixed estimate. Near equality again forces the dual trigonometric polynomial to have fourth norm tending to one. Its dual coefficients concentrate on one mode by the argument there, independent of the mask density. The other coefficients contribute $o(\delta^{1/r'})$ by the proved upper bound for the full fourth norm of the transform. Thus the mean of a nonnegative near extremizer is at least $(1-o(1))\delta^{1/r'}$. On the mask, rescaling by its density to power $1/r$ gives the same uniform strict Jensen argument on a probability space as before. This proves stability. Rescale to counting norms to obtain the claims of this section.

## 4. Integer encoding and norm factorization

Let $I_j=[1,2\lfloor q_j/4\rfloor-1]\cap\mathbb Z$, $J=[0,R-1]\cap\mathbb Z$, and choose $0<c_j<Q$ with $c_j\equiv1\bmod q_j$ and $c_j\equiv0\bmod q_k$ for every $k\ne j$. For each visible prime choose signs $b^{(j)}$ as in [the one-prime witness, §6](two-shift-exact-optimizer.md), with every distinct-corner derivative mean $O(p_j^{-1/8})$. Encode
$$
 n=\sum_{j=1}^m c_j i_j+Q(y+Rz),\qquad
 i_j\in I_j,\quad y\in S_{b(\mathbf i)}\cap[0,R-1],\quad z\in J,
 \qquad b(\mathbf i)_j=b^{(j)}(i_j\bmod p_j).
$$
Each mask is identified with its representatives. This encoding is injective by CRT. Every integer sum equation forces equality in each visible coordinate because the corresponding sums lie in an interval shorter than $q_j$. Therefore the entire visible linear combination cancels without a carry. The remaining equation is the hidden field equation with one carry in the $z$ variable exactly as before. The visible sum is bounded by $O(Qm X^2)$, so we may take $N=(1+o(1))QR^2$. The prime number theorem gives $\log Q\sim2X$, and (2) gives $|A|=(1+o(1))QR^2\,4^{-m}$ because $\sum 1/q_j=o(1)$.

Write $C_j,C_J$ for the respective integer energy maxima on $I_j,J$. The full optimum is
$$
 \mathcal C=(1+o(u^{-10})) C_J D\prod_j C_j .\tag{3}
$$
The upper bound follows by slicing out $z$, then the hidden variable, then tensorizing the norm on the product of visible intervals. The latter step is exact by repeated Fourier Hölder for the upper bound and product inputs for the lower bound. There are no $m$ separate approximation factors. For the matching lower bound use a product of the visible optimizers, the appropriate unit masks, and the single rearranged top input of [the carry lemma, §3](two-shift-exact-optimizer.md). The $O(1)$ carry loss is negligible relative to $C_J\gg R^\beta$.

For a true optimizer, sum out the $z$ variable using the pointwise upper bound $C_J$ times the product of the $\ell^r$ norms on the four fibres. Then bound the mixed hidden rows by $D(1+o(u^{-10}))$ times the product of their norms. The argument of [the hidden-row proof, §5](two-shift-exact-optimizer.md) and (3) show that the visible and hidden quadruple law is $o(1)$ in total variation from the following procedure. Draw the actual visible quadruple and then the uniform compatible hidden quadruple given its four masks. One modification is essential. In telescoping the four normalized rows use the **restricted** norm bound of §3 on the absolute difference supported in the corresponding mask, plus Fourier Hölder for the four inputs. This gives $o(D)$, whereas the unrestricted bound with $R^\beta/D$ would lose too much.

## 5. Widths at every tested prime

For each $j$ let $\sigma_j$ be the visible marginal on $I_j$ under the actual vertex law. The compatible quadruple law at that coordinate is bounded pointwise by
$$
 (1+o(u^{-10}))(\prod_{k=1}^4\sigma_j(i_k)^\alpha)/C_j .\tag{4}
$$
Indeed, the norm bound on a fibre with $i_j$ fixed is at most $C_J D(1+o(u^{-10}))\prod_{l\ne j}C_l$. Apply Fourier Hölder on the actual integers to the four restricted inputs and divide by (3). Summation gives a tilted local energy of at least $(1-o(u^{-10}))C_j$. With $u_j=\log p_j$ the matching example in [the local tail estimate, §3](sharp-slicing-gaussian-tail.md) gives uniformly
$$
 \log C_j\ge -c_*+\beta(2u_j+K-P(u_j))-O(u^{-3/2})\gg u^{-11/10}.
$$
The parameter is within $O((\log\log u_j)/u_j^2)$ of $a/u_j$ for $a=c_*/2$, and the displayed lower bound follows since $2u_j-P(u_j)$ is increasing. The estimate excludes a constant visible coordinate. A constant first digit is then impossible by the same prime-field argument as in [the one-prime model, §4](two-shift-exact-optimizer.md).

The vanishing cap, tilted lower bound and parameter range give the sorted Gaussian scale $s_j$ and its sharp upper bound as in [nested prime laws, §3](nested-prime-laws.md). For the lower bound, (4) gives projected joint entropy at least $(3-\beta)H(\sigma_j)+\log C_j-o(u^{-10})$. Comparing to the distribution proportional to $\prod\sigma_j(i_k)^{3/4}$ on the equation as before yields
$$
 \beta H(\sigma_j)\ge c_*+\log C_j-o(1/u).
$$
Thus the entropy upper bound $H(\sigma_j)\le\log s_j+\frac12\log(\pi e)+o(1)$ forces
$$
 \log s_j\ge 2u_j-\log4-\tfrac12\log\log u_j-o(1).
$$
This matches the upper bound at every prime, uniformly by the sequential argument. The extra $\log C_j$ in (4) is necessary away from the lower endpoint of the band. The arithmetic Gaussian representation, four-slot approximation and full one-shift conclusion follow individually as in the one-prime model.

## 6. The simultaneous witnesses

For a fixed $j$, the two actual shifts determine all visible differences via CRT by taking the unique small representatives. Subtract their linear combinations, divide by $Q$, and reduce modulo $R$ to obtain the hidden differences $U,V$. Use the four visible signs at $j$ multiplied by
$$
 \cos(2\pi\cdot 2 A_j U V/R).
$$
In the uniform compatible hidden law from §4, the complex exponential for this cosine is the product of four twists of signs $+,-,-,+$ in parallelogram order by the mixed second difference of the quadratic. Their expectation is the ratio of a mixed masked four-linear sum to the untwisted one. By (2) the nonzero frequencies cost $o(\delta^4)$ by two maximal bounds and Parseval. The zero frequencies have ratio $(2/\pi)^4$ times the product of the visible signs plus $o(1)$, uniformly in all sign vectors and the chosen $j$. Thus the real witness has expectation $(2/\pi)^4+o(1)$ under the true law. Replacing the first digit by an independent uniform digit given both shifts has expectation $o(1)$ by the chosen derivative bounds and the asymptotically uniform compatible first-digit quadruple law of §5. This proves (1).

One may also embed this finite set into a squarefree-sum set by preserving all the visible prime squares simultaneously in [the affine transport construction](two-shift-exact-optimizer.md) and neutralizing the other finitely many small primes. That destroys the scale just obtained. No case here satisfies all the original near-equality hypotheses simultaneously.

## 7. Extension to joint visible tuples

The collaboration thread observed that every fixed tuple of visible residues also has product approximation in total variation. In fact for one target coordinate $j$ its conditional distribution given **all** the other visible coordinates is $o(1)$ in mean total variation from its unconditional distribution. This does not claim closeness in total variation of the entire growing vector to its product.

First take any probability $\eta$ on $I_j$ with
$$
 E=\mathcal E_{\mathbb Z}(\eta^\alpha)\ge(1-u^{-6})C_j.
$$
Write $\eta'$ for the common marginal of the law proportional to $\prod\eta(i_l)^\alpha$ on the equation. Then $\|\eta'-\eta\|_1=O(u^{-3})$. Indeed vary the input $\eta^\alpha$ by $1+h1_B$ and normalize in $\ell^r$. The log energy derivative at zero is $4(\eta'(B)-\eta(B))$. Its second derivative is bounded uniformly for $|h|\le1/2$, since the numerator is a positive average of products of four such factors relative to $E$, and the normalizing power uses only $\eta(B)$ and bounded $r$. Comparing at $h=\pm u^{-3}$ to the maximum proves the assertion. By Fourier Hölder on the interval the four-fibre probabilities are at most $(C_j/E)\prod_l\eta(B_l)^\alpha$.

The maximum first-residue mass of $\eta$ must vanish. If it stays bounded below and bounded away from one along a subsequence, apply [the prime quotient argument](optimizer-small-primes.md) with the marginal error just proved and factor $C_j/E=1+o(1)$. At a largest atom of mass $m_0$ it gives $m_0^\beta\le T_b+o(1)$ in that note's notation, since $m_0$ is bounded below. The nonzero translation contradiction is unchanged. If $m_0\to1$, the maximal norm on that fibre alone is one. Indeed its second digit takes at most $(p_j+1)/2$ values. Any nonconstant exact optimizer there would have vanishing maximum atom in the second digit, contradicting the prime-field comparison as in [the one-prime model, §4](two-shift-exact-optimizer.md). In the expansion around the heavy fibre terms with one outside slot vanish modulo $p_j$, while those with at least two outside slots cost $O((1-m_0)^{2\alpha})$ by Fourier Hölder and $C_j=O(1)$ (ordinary Young and $|I_j|^\beta=O(1)$). Thus $E\le m_0^{4\alpha}+O((1-m_0)^{2\alpha})\le1$ eventually, impossible by the test surplus in §5.

Now the tilted lower bound $E>1$, the cap and the parameter range give the sorted Gaussian scale, radius upper bound and the comparison $W\le\kappa+o(1/u)$ at exponent $3/4$. The tangent argument with this possibly nonoptimal input gives
$$
 \log E\le\log W+\beta\sum_i\eta'(i)\log(1/\eta(i)).
$$
The sum is $H(\eta)+o(1)$. On atoms $\eta(i)\ge p_j^{-8}$ use the $\ell^1$ error times $8\log p_j$. On smaller positive atoms use $\eta'(i)\le2\eta(i)^\alpha$, the monotonicity of $x^\alpha\log(1/x)$ for small $x$ and at most $p_j^2$ terms. Zero atoms contribute nothing. Thus the same entropy lower bound as in §5 proves the **same maximal sorted width** for every such $\eta$.

Finally take a true optimizer of the full construction and project to the visible vector. Let $A_{\mathbf i}$ be the $\ell^r$ norm of the whole fibre, so the vertex probability there is $A_{\mathbf i}^r$. Its energy on the visible product is within relative $o(u^{-10})$ of $\prod C_l$ by (3), and its compatible product array divided by $\prod C_l$ approximates the true visible quadruple law in $\ell^1$ to $o(u^{-10})$ by the entrywise upper bound of §4. Split the visible product into coordinate $j$ and the remaining vector $v$. Normalize the rows $A_{v,\cdot}$ to unit $\ell^r$ norm whenever nonzero. The upper array on compatible $v$ tuples is the product of the four row norms divided by $\prod_{l\ne j} C_l$, of mass at most one. The actual visible product array after summing out $j$ multiplies each such entry by the mixed energy of the normalized rows divided by $C_j$. This factor lies in $[0,1]$ by Fourier Hölder. Its integrated deficit is $o(u^{-10})$. If any row energy is less than $(1-u^{-6})C_j$, the mixed relative deficit is at least $u^{-6}/4$. Therefore, with probability $1-o(1)$ under the true $v$ marginal, the conditional vertex probabilities on coordinate $j$ satisfy the preceding near-optimality hypothesis.

The unconditional and typical conditional probabilities thus have identical limiting sorted profiles at the same scale. Apply [the convex gap argument, §3](prime-conditional-tv.md) directly for this one coordinate, since both sides of (3) there converge to the same $U_\lambda$ for every $\lambda>0$. This gives the asserted conditional approximation uniformly in the target $j$. Conditioning on fewer other visible coordinates costs no more by convexity. Telescoping now gives product approximation for every fixed-size tuple. The four-indicator argument of [the joint estimate, §4](prime-conditional-tv.md) then gives the projected four-slot product, and [the full-shift proof](full-shift-tv.md) applies to each such tuple. The discrepancy (1) persists.
