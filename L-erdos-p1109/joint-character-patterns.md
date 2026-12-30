# Opposite character patterns among selected integers

Local research draft, 2026-12-27. This addresses the restricted sign-function question in [general sets §3(c)](general-sets-attempt.md). The arguments concern actual integer sets. For a restricted version of the squarefree-sum problem, impose the pattern condition **in addition** to the original exclusions. On regular nonfixed words the table excludes more pairs than the prime-square rule. Ties and zero symbols must be handled separately.

## 1. A two-vertex test with arbitrary choices on ties

Use $L=\log N$, $l=\log L$, $k>1$ fixed and $P=\{p\text{ odd prime}:L^k/l^2<p\le L^k\}$, $m=|P|$. Fix $b\ge2$ distinct positive shifts $C_j\le N$. Their choice may depend on the set being tested. Write
$$
v_p(i)=\left(\chi_p(i-C_j),\chi_p(-i-C_j)\right)_{j=1}^b.
$$
Write $\sigma$ for interchanging the two symbols in every pair. A word is regular if it has no zero symbols. Thus $v_p(-i)=\sigma v_p(i)$. An orientation depending on these symbols alone would never admit both a regular nonfixed word and its opposite. We allow **all** fixed words and all words containing zeros, without any condition on their tie breaking.

**Theorem J.** Let $A\subseteq[1,N]$, $M=|A|\ge N^{(2b-1)/k+\epsilon}$ for a fixed $\epsilon>0$. Uniformly for the shifts and the set, for all but $o(m)$ primes, the empirical pattern masses $\mu_p(w)=M^{-1}\#\{i\in A:v_p(i)=w\}$ satisfy
$$
\sum_{\substack{w\ {\rm regular}\\ w\ne\sigma w}}
  \min(\mu_p(w),\mu_p(\sigma w))\ \ge\ c_b-o(1),
\quad
c_2=1/6,\qquad c_b=1-2^{1-b}-b/(2b-1)>0\quad(b\ge3). \tag{1}
$$
In particular at least $(c_b^2/4^b-o(1))M^2$ **ordered pairs of distinct vertices** have opposite regular nonfixed patterns at each such prime, by Cauchy–Schwarz. This is a joint lower bound even for a Sidon set and does not depend on its additive energy.

Consequently any $A$ admitting a pattern orientation at a positive fraction of the primes has
$$ M\le N^{(2b-1)/k+o(1)}. \tag{2} $$
A pattern orientation here may be a different lookup table at every prime and for every set $A$. At $b=2$ even if the table is allowed to ignore the fixed patterns, zero symbols and an additional fixed fraction less than $1/12$ of all vertices per tested prime, the upper exponent is $3/k$. The result is nontrivial for $k>3$ and beats $11/15$ within this restricted class for $k>45/11$.

The small-prime condition of the original problem only disallows opposite **residues modulo $p^2$**. For any large set as in the theorem satisfying that condition, (1) forces many refinements inside these coarse pattern pairs. An implication from opposite patterns to opposite residues would be false. For $p=17$, $C_1=1$, $C_2=2$, the vertices $5,161$ have words $(1,-1,-1,-1)$ and $(-1,1,-1,-1)$. Their sum is $166=2\cdot83$, squarefree and nonzero even modulo 17.

Conversely the lookup table alone, with ties left free, cannot enforce the prime-square exclusion. For the same shifts at $p=11$, the squarefree vertices $5,237$ both have the fixed regular word $(1,1,1,1)$, yet their sum is $242=2\cdot11^2$. Both vertices are $1\bmod4$.

## 2. Weighted character sums on the selected set

For any subset $T$ of the $2b$ coordinates of size $2\le d\le 2b-1$ let $f_T(i)$ be the product of the corresponding signed linear factors $i-C_j$ or $-i-C_j$. We prove
$$
{1\over m}\sum_{p\in P}\left|{1\over M}\sum_{i\in A}\chi_p(f_T(i))\right|=o(1). \tag{3}
$$
The absolute values lie **inside** the prime average. To prove this take arbitrary signs $\lambda_p$, in particular the signs of the inner sums. For fixed $\delta>0$ the exceptional signed squarefree $D$ of size at most $(2N)^d$ with $|\sum_p\lambda_p\chi_p(D)|>\delta m$ number at most $N^{d/k+o(1)}$. This is precisely [dense §4.1](dense-orientation.md) with $r=\lfloor dL/(kl)\rfloor$, length $N^d$, conductor cutoff $4(2N)^d$, giving the prime tuple the product of its weights. Its absolute coefficient is bounded by the unsigned tuple count, so the same square-pair bound applies. The input is [the quadratic large sieve, equation (2) and §5.1](https://arxiv.org/pdf/2505.09637). The elementary sieve of dense §4 also suffices at the cost of doubling the exponent in the size condition.

For fixed such $D$, the equation $f_T(i)=Dx^2\ne0$ has $N^{o(1)}$ possible $i$. To prove it, remove the overall sign of the polynomial and write its distinct integer roots as $r_1,\ldots,r_d$. Any prime in the signed squarefree part $E$ of $(i-r_1)(i-r_2)$ must divide $D$ or some nonzero difference $r_j-r_h$. Indeed a prime outside all the differences divides at most one factor. Thus there are $N^{o(1)}$ possibilities for $E$, by the elementary divisor bound on a nonzero integer of polynomial size for fixed $b$. For each one solve
$$
(2i-r_1-r_2)^2-E(2z)^2=(r_1-r_2)^2,\qquad
(i-r_1)(i-r_2)=Ez^2 .
$$
The uniform binary quadratic count of [dense §4](dense-orientation.md) applies, with either sign of the first variable allowed, bounding the zero first variable separately. It gives $N^{o(1)}$ choices. This step uses $d\ge2$ essentially.

Apart from at most $d$ roots, removing square factors in $f_T(i)$ changes at most $O_b(L)$ summands. Outside $N^{d/k+o(1)}$ integers the weighted sum therefore has absolute value $\le\delta m+O_b(L)$. Sum over $A$, use the chosen signs, then let $\delta\downarrow0$. This gives (3) without assuming a random set of vertices or shifts.

The mean fraction of vertices having a zero symbol is $O_b(1/M+L/m)$ by the same root and divisor count. By Markov's inequality and the fixed number of subsets, for all but $o(m)$ primes the zero fraction and all regular Walsh moments of orders $2,\ldots,2b-1$ are $o(1)$. The first and last orders need not be small.

## 3. The finite inequality

At a good prime drop the zero words, retaining mass $1-o(1)$. Invert the Walsh transform on $w=(x_j,y_j)_{j=1}^b\in\{\pm1\}^{2b}$. The density relative to uniform has the form
$$
f(w)=1+\sum_j(u_j x_j+v_j y_j)+\theta\prod_j x_j y_j+o(1)
$$
uniformly on the grid, with $|\theta|\le1$. The sum in (1) equals the nonfixed mass minus the uniform average of $|f(w)-f(\sigma w)|/2$. Let $d_j=(x_j-y_j)/2$, $a_j=u_j-v_j$. The subtracted average is
$\mathbb E|\sum a_jd_j|+o(1)$ and the fixed mass is $2^{-b}(1+\theta)+o(1)$.

Nonnegativity with all pairs opposite and their signs chosen against $a_j$ gives
$$
S=\sum_j |a_j|\le 1+(-1)^b\theta+o(1).
$$
With one pair tied, average over the two common signs of that pair, and choose signs of all other pairs against $a_j$. For every $j$ this gives
$S-|a_j|\le1-(-1)^b\theta+o(1)$. Using the smallest coefficient yields $S\le 2b/(2b-1)+o(1)$. For $b\ge3$ the bound $\mathbb E|\sum a_j d_j|\le S/2$ proves (1).

For $b=2$ order the absolute coefficients $a\ge h\ge0$. Since each $d_j$ is zero with probability $1/2$ and otherwise fair on the two signs, the average is $(2a+h)/4$. Thus the overlap in (1) is
$$
(3-\theta-2a-h)/4+o(1).
$$
We have $a+h\le1+\theta+o(1)$, $a\le1-\theta+o(1)$. For $\theta\le1/3$, $2a+h\le2+o(1)$ suffices. For $\theta\ge1/3$, use $2a+h\le3(1-\theta)+o(1)$. Both give at least $1/6-o(1)$. Equality in this finite calculation is possible with $f=1+(2/3)(d_1+d_2)+(1/3)x_1y_1x_2y_2$.

Finally each nonfixed orbit consists of two distinct words. Matching the two sides within an orbit yields exactly the smaller population in disjoint pairs, so any table has to discard at least half the overlap fraction. The ordered pair count follows by summing $\mu_p(w)\mu_p(\sigma w)\ge\min(\mu_p(w),\mu_p(\sigma w))^2$. This proves all assertions. $\square$


## 4. A polylogarithmic special case on polynomial-size primes

Here is a separate argument that avoids controlling the multiplicity of a cubic twist. Use $b=2$, $1\le C_1<C_2\le L^H$ for fixed $H>0$. Take $y=N^\gamma$, $0<\gamma<1/2$ fixed and $P=\{p:y/(\log y)^2<p\le y\}$. Now count the fixed words in the overlap as well, so they contribute their full mass. Suppose for at least $\eta m$ primes, with $\eta>0$ fixed, the population has **no two distinct vertices** in opposite regular patterns, including fixed words. Then
$$
|A|\le(\log N)^{O_{\gamma,H,\eta}(1)}. \tag{4}
$$
This formulation allows one vertex in each fixed pattern. On regular words the hypothesis excludes every actual residue antipode, with additional exclusions for other pairs. Words with zeros remain exempt from the table test.

First we record the quantitative estimates needed. For any weights $\lambda_p=\pm1$ the number of exceptional signed squarefree parts $|D|\le(2N)^4$ with $|\sum_p\lambda_p\chi_p(D)|>\delta m$ is $O_\delta(L^r)$, where $r$ is a fixed integer with $\gamma r>8$. Use the elementary Fourier sieve of [dense §4](dense-orientation.md) on the interval of length $\lfloor y^r\rfloor$. The squared denominator cutoff is $O(N^8)$, so the Gram row bound is $O(y^r+N^8\log N)=O(y^r)$. The weighted tuple coefficients have square sum at most $r!m^r$ and $m\gg y/L$. For products of exactly **two** distinct factors, the bound for $E$ in §2 costs no extra divisor factor because $E$ is determined up to sign by $D$. The binary quadratic count costs at most $O(L^{3H+1})$ per class by bounding the gcd choices by $O(L^H)$, the residue classes by the modulus $O(L^{2H})$, and the unit count by $O(L)$. This gives the weighted pair estimate for every subset of size $\ge L^{r+3H+3}$. Its prime mean absolute error is $o(1)$ by first fixing $\delta$ and then taking it to zero.

Assume $M\ge L^{2r+3H+5}$. Among the four singleton and four triple character products consider their empirical means. If their prime mean absolute values all tend to zero, then for all but $o(m)$ primes the regular density is $1+\theta x_1 y_1 x_2 y_2+o(1)$, by the pair estimate. Its overlap including fixed words is $1-o(1)$ because the main term is invariant. Otherwise along a subsequence some such product has prime mean absolute value bounded below by a positive constant. Use the signs of those means as weights. By averaging over vertices, a positive fraction have weighted character correlation bounded below by a positive constant. Deleting square factors and zeros costs $O(L)$ prime terms per nonroot. Hence by the exceptional-class bound there is a subset $A'\subseteq A$ of size $\gg M/L^r\ge L^{r+3H+3}$ on which the chosen odd product has one fixed signed squarefree part.

On $A'$ all other odd characters except its complement are the chosen character times a two-coordinate product on regular words. The chosen character is constant across these vertices at each prime on regular words. The pair estimate and negligible zero fraction thus give small moments for the other six odd characters. This conditioning does not require the exceptional class itself to have small multiplicity. Interchange the two pairs or the names in a pair as necessary. At all but $o(m)$ primes the density on this subset is
$$
f=1+a x_1+b y_1x_2y_2+\theta x_1 y_1 x_2 y_2+o(1).
$$
On the parity class $s=x_1y_1x_2y_2$ it equals $1+s\theta+(a+sb)x_1+o(1)$. Nonnegativity gives $|a+sb|\le1+s\theta+o(1)$. Within either parity class the uniform variables $x_1,y_1$ are independent fair. The overlap there is therefore $1+s\theta-|a+sb|/2+o(1)$, at least $(1+s\theta)/2-o(1)$. Averaging over both classes gives at least $1/2-o(1)$.

The no-opposite hypothesis passes to every subset, and bounds its overlap including fixed words by $4/|A'|$ (or $4/M$ in the first case). This contradiction proves (4). The subsequence argument is applied to any purported unbounded sequence of counterexamples.

**Why the tie condition changed.** The nonnegative density $(1+x_1)(1+x_1 y_1 x_2 y_2)$ is consistent with the final four-term form. Every opposite intersection for this density is fixed. So the argument of this section alone cannot give (4) with completely arbitrary handling of fixed words. The two-shift bound in §§1–3 does allow that handling.

## 5. Relation to a joint relaxation

For a fixed $p$ and a regular nonfixed orbit $\{w,\sigma w\}$ form the two lists of vertices with these words. The extra pattern rule says the selected population cannot meet both lists. An exact population variable for each list, or the pair products $x_i x_j$ with $v_p(i)=\sigma v_p(j)$, tests this condition directly. The large overlap in (1) counts disjoint opposing pairs by matching the two lists. A collection of local laws that only selects one vertex per component, as in [asymmetric §6](asymmetric-shifts.md), does not encode this population test. The next open issue is quantitative control of how an actual set can split these lists into subclasses modulo $p^2$. Pointwise application of a rule depending just on the two shifts cannot justify any bound for a completely refined table.

