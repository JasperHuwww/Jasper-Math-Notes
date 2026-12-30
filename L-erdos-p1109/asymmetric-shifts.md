# Signed coefficients at the orientation threshold

Local research draft, 2026-12-27. No external review or formal verification. See [the orientation dual and the few-group barrier](orientation-width.md), §§7–9. Throughout $L=\log N$ and $l=\log L$. Natural logs.

## 1. A direct asymmetric test and its limitation

Let $k\ge3$ be fixed, $P$ the odd primes up to $y=L^k$, and $m=|P|$. A global orientation $u$ chooses one sign in every nonzero pair $\{a,-a\}\bmod p^2$ for each $p\in P$. Vertex $i$ requires the sign selecting $i$ in its pair at each prime. Use $W$ of odd squarefree $i\le N$ congruent to 1 modulo 4. Let $s_{ip}(u)$ be $+1$ when the sign agrees with $i$, and $-1$ otherwise. Write $E_i$ for the event of complete agreement. For every $i$ consider the candidate
$$
Q_i(u)=\left(\sum_{|A|\le t/2} w_{i,A}\prod_{p\in A}s_{ip}(u)\right)^2,\qquad
\sum_A w_{i,A}=1. \tag{1}
$$
With real coefficients this automatically dominates $[E_i]$. One could tune the weights jointly, allowing prime-specific arithmetic and cancellation between different sets of primes. The following obstruction includes all such weights, even if they depend on the entire arithmetic graph. Its proof works directly on nonnegative scores and uses no sum-of-squares representation.

**Theorem A.** Suppose $t\le c L/l$, where $c>0$ is fixed, $kc\le3.001$. For each $i\in W$ let $Q_i$ be a polynomial of degree at most $t$ in its $m$ agreement signs, optionally using $o(L)$ additional orientation bits per vertex, uniformly in $i$. Assume on the Boolean cube $Q_i\ge[E_i]$. Define
$$
M=\max_u\sum_{i\in W}Q_i(u),\qquad \alpha=(k-1)c.
$$
Then
$$
M\ \ge\ N^{\min(1/2,\,1+1/4000-\alpha/2)-o(1)}. \tag{2}
$$
For $c=2/(k-1)$ the lower exponent is $1/4000$. Even at $c=(2+1/5000)/(k-1)$ it is at least $3/20000$. At $t=\lfloor cL/l\rfloor$ for these two choices of $c$ the independent hash model has a polylogarithmic upper bound from the symmetric certificate, with the endpoint rounding specified in [width §6](orientation-width.md). The constant in (2) is deliberately conservative.

This is a limitation on a class of **upper-bound certificates**. It gives no large stable set. The exact dual in width §7 allows all ambient bits per vertex, so (2) alone gives no lower bound for that full LP. At smaller degrees the uniform-law bound in width §2 can be stronger.

## 2. A short average lemma

For odd $p$ let $\chi_p$ be the quadratic character, extended by zero at zero. For $p\nmid 2i$ write
$$
f_p(z)=-[p\mid z]-\chi_p(z^2-2i).
$$
It has mean zero on $\mathbb F_p$: the equation $(z-a)(z+a)=2i$ has $p-1$ solutions, hence $\sum_z\chi_p(z^2-2i)=-1$. We use $|f_p|\le2$.

**Lemma.** For $Z=\lfloor\sqrt N/2\rfloor$ and any nonempty set $A\subseteq P$ of size at most $c L/l$ with all $p\nmid i$,
$$
\left|{1\over Z}\sum_{1\le z\le Z}\prod_{p\in A} f_p(z)\right|
 \le N^{-1/4000+o(1)}. \tag{3}
$$
All bounds are uniform in $i$ and $A$. The finite-field input is the classical multiplicative Weil bound in [Heath-Brown and Pierce, Lemma 3.1, p. 12](https://arxiv.org/pdf/1404.1677#page=12). We apply it only to a squarefree polynomial of positive degree over an odd prime field and a quadratic character. No incomplete sum estimate is assumed.

**Proof.** Put $q=\prod_{p\in A}p\le N^{3.001}$. For $q<N^{0.07}$ use complete periods and bound the remainder by $q2^{|A|}$. Otherwise take a subproduct $q_0$ greedily with $N^{0.07}\le q_0\le N^{0.07}y$. Split the remainder into $r\le7$ coprime blocks $q_j\le N^{0.425}$ by greedily packing one block until the next prime would exceed this bound. Each closed block except possibly the last has size at least $N^{0.425}/y$. Eight blocks would require $q_0(N^{0.425}/y)^7>N^{3.001}$ for large $N$. We have $q_j q_0\le Z$ for large $N$. If $r=0$ the complete period argument again suffices.

Here are details of the differencing. Normalize the local functions to $g_p=f_p/2$ of modulus at most one. For an interval $I$ of length at most $Z$, a $q_j$-periodic factor $A_j$ bounded by one and any product $B$ of remaining bounded factors, shift the summand $[n\in I]A_j(n)B(n)$ by $q_j v$ and average over $0\le v<q_0$. Cauchy–Schwarz over the union of the shifted intervals, contained in an interval of length $\le 2Z$, gives
$$
\left|Z^{-1}\sum_{n\in I} A_j(n)B(n)\right|^2
\le 2\,\mathbb E_{v,w}
\left| Z^{-1}\sum_{n\in(I-q_jv)\cap(I-q_jw)}
 B(n+q_jv)\overline{B(n+q_jw)}\right|.
$$
In this step discard $|A_j(n)|^2$ **before** expanding the square. There is no discarded boundary term. Translate the inner interval so the relative shift is $h_j=q_j(v-w)$. The factors for the next block still have the required periods. Apply this inequality successively to blocks $1,\ldots,r$ using Jensen on earlier shift averages. The normalized original absolute mean raised to $2^r$ is bounded by a constant depending on $r$ times the expected absolute normalized final sum. It runs over an interval of length $\le Z$, with remaining periodic function
$$
\prod_{p\mid q_0}\prod_{\epsilon\in\{0,1\}^r}
 g_p(z+\epsilon\cdot h).
$$
All factors are real. Replacing the sum by the complete mean times the interval length divided by $Z$ costs $O(q_0/Z)$. Although the interval depends on the shifts, its length factor is at most 1. Each $h_j$ is independently uniform modulo $q_0$, because $v,w$ are fresh and $(q_j,q_0)=1$. By CRT the expectation of the **absolute** complete mean is the product of the local expectations of the absolute means.

For each $p\mid q_0$ the $2^r$ translates of $z^2-2i$ have pairwise distinct roots over $\overline{\mathbb F}_p$ except on a fraction $O_r(1/p)$ of the shifts. For distinct $\epsilon,\epsilon'$ a collision requires $(\epsilon-\epsilon')\cdot h$ to be one of at most three prescribed values, and a coefficient is $\pm1$. Within one translate the roots are distinct by $p\nmid 2i$. On good shifts the character product has complete mean $O_r(p^{-1/2})$ by Weil. The point corrections $[p\mid z+\epsilon\cdot h]$ change the local mean by at most $O_r(1/p)$. On bad shifts bound by 1. Thus the product of expectations is at most $C_r^{\omega(q_0)}q_0^{-1/2}$. This also handles small primes for which all shifts might be bad.

Taking $2^r$-th roots, restoring $2^{|A|}=N^{o(1)}$, the saving exponent is at least $0.035/128>1/4000$. This proves (3). $\square$

## 3. Exact calibration of the shifted orientations

For a common shift $1\le C\le N$ choose bits independently, with conditional expectation of the sign preferring $a$ over $-a$ at $p$ given by
$$
{\lambda\over2}\big(\chi_p(a-C)-\chi_p(-a-C)\big),\qquad 0\le\lambda\le1/2. \tag{4}
$$
The expression is antisymmetric and has absolute value $\le1/2$. This is a valid law including when $p\mid a$ but $p^2\nmid a$. The use of a literal zero character at a root is important.

Fix $i\in W\cap[N/2,N]$. Restrict $C$ to the $Z$ distinct choices $i-z^2$ of §2. For $p\nmid i$ the conditional mean of $s_{ip}$ is
$$
{\lambda\over2}\left(1-[p\mid z]-\chi_p(z^2-2i)\right)
={\lambda\over2}(1+f_p(z)).
$$
The complete mean is **exactly** $\lambda/2$, independent of $p$ and $i$. Conditional on $z$, signs for the different primes are independent. Expand over nonempty subsets and use (3). For every monomial of degree at most $t$ on the primes not dividing $i$,
$$
\mathbb E_{z,u}\prod_{p\in A}s_{ip}
=(\lambda/2)^{|A|}+O(N^{-1/4000+o(1)}). \tag{5}
$$
The constant term is exact. The loss of $2^t$ would be harmless. This moment comparison includes the dependence of all choices on the **same** shift $C$.

## 4. Signed coefficients and the cost of the comparison

Restrict $Q_i$ by fixing any extra bits arbitrarily and all required signs at $p\mid i$ to $+1$. The number of fixed bits is $o(L)$ since $\omega(i)!\le i$. Call the result $R_i$. It is nonnegative, $R_i(\mathbf1)\ge1$, and its fair mean $\mu_i$ is at most $N^{o(1)}$ times the fair mean of $Q_i$. Conditional on any $C,\lambda$, the fixed event has probability at least $4^{-o(L)}=N^{-o(1)}$ and is independent of the remaining bits. This comparison need not hold for a polynomial using arbitrarily many additional bits.

Use the multilinear Fourier expansion $R_i=\sum_A a_A\prod_{p\in A}s_{ip}$. We claim
$$
\sum_A |a_A|\ \le\ N^{\alpha/2+o(1)}\mu_i. \tag{6}
$$
There are at most $\sum_{j\le t}\binom mj\le N^{\alpha+o(1)}$ terms by $m\le L^k$ and $t\le cL/l$. For completeness, on the uniform cube $\|R\|_4\le 3^{t/2}\|R\|_2$. Induct on the variables using $R=A+xB$, with degrees at most $t,t-1$. Averaging over $x$ gives $A^4+6A^2B^2+B^4$, and Cauchy–Schwarz and induction give at most $3^{2t}(\|A\|_2^2+\|B\|_2^2)^2$ after full averaging. Constants start the induction. Interpolating $\|R\|_2\le\|R\|_1^{1/3}\|R\|_4^{2/3}$ gives $\|R_i\|_2\le 3^t\mu_i$ by nonnegativity. Parseval and Cauchy–Schwarz give (6). This step allows arbitrary cancellation and no sign restriction on coefficients.

Put $P_i(x)=\sum_A a_A x^{|A|}$, the expectation on independent signs of mean $x$. It is nonnegative on $[-1,1]$ and $P_i(1)\ge1$. Lagrange extrapolation from $t+1$ equally spaced nodes of $[0,1/4]$ has absolute coefficient sum at most $(4t)^t 2^t/t!\le (8e)^t$ for $t\ge1$. For $t=0$ use just zero. Thus the mean of $P_i(x)$ over the nodes is $N^{-o(1)}$ or larger. Take $\lambda=2x$ with this common distribution.

By (5) and (6) the expectation of $R_i$ on the restricted shifts is at least
$$
N^{-o(1)}-N^{\alpha/2-1/4000+o(1)}\mu_i.
$$
Now choose $C$ uniformly on all $1,\ldots,N$, with the same law of $\lambda$ and bits for every vertex. Restrict its expectation for vertex $i$ to $C=i-z^2$ and the fixed bits above. Since $Z/N=N^{-1/2+o(1)}$, summing over the $\gg N$ eligible $i$ yields
$$
M\ge N^{1/2-o(1)}
 - N^{-1/2+\alpha/2-1/4000+o(1)} M.
$$
Here $\sum_i\mu_i\le N^{o(1)}M$ by averaging the original scores on the uniform cube. Bringing the error term to the left proves (2). The bound remains true on a predetermined $N^{1-o(1)}$ subset of these vertices. $\square$


## 5. More than one pair per prime

We now allow **joint** tests of many vertices and auxiliary signs, with arbitrary arithmetic dependence. The first step is to restrict the orientations, not the vertex set. For a unit modulo $p^2$ always take the orientation on the corresponding pair modulo $p$. For nonzero multiples of $p$ use a single fair bit per prime, selecting $pb$ for $1\le b\le(p-1)/2$ on one outcome and their opposites on the other. Call this the coarse cube. It maps into the original cube by signed coordinate duplication, and substitution preserves the degree bound. It suffices for a lower bound to test on this smaller cube.

Fix an integer $D\ge1$ with $D\le L^{\beta+o(1)}$, $\beta\ge0$ fixed. A score may use any $D$ distinct **unit pairs modulo $p$ per prime** after substitution, and the extra bit for multiples. The set of pairs need not be the same at different vertices. Count the vertex's own pair within the allowance, adjoining it with zero coefficient if necessary. Put
$$
\eta=1/4000,\quad
\zeta=\min(1/2,1+\eta-(k-1)c/2)-\beta c/2.
$$

**Theorem A+.** Under the same conditions on $k,c,t$ as in A, there is a *single* distribution $\nu$ on global orientations such that for every $i\in W\cap[N/2,N]$ and every such degree-$t$ score with $Q_i\ge[E_i]$,
$$ \mathbb E_\nu Q_i\ \ge\ N^{-1+\zeta-o(1)}. \tag{7} $$
In particular $M\ge N^{\zeta-o(1)}$. This includes arbitrary nonnegative polynomials on the indicated bits with $D=L^{o(1)}$ at the same exponent as (2). All errors are uniform in the list of bits, score and vertex.

### 5.1. Complete local model

On the coarse cube use the law (4) for unit pairs with $0\le\lambda\le 1/(2\sqrt D)$. The extra bits are independent fair. For vertex $i$ pin the extra bits at $p\mid i$ in its favour and integrate the remaining extra bits out. This costs a factor $2^{-\omega(i)}=N^{-o(1)}$ in a lower bound. Let $R$ be the resulting polynomial on unit bits. Its fair mean $\mu$ is at most $N^{o(1)}$ times the original coarse fair mean. It is at least 1 whenever all required unit signs agree.

For each prime independently imagine sampling $z$ uniformly modulo $p$ and using $C=i-z^2$ in (4). Call the law of the chosen unit signs $\rho_p$. Compare it to $\pi_p$ under which they are independent fair, except the required unit sign, if present, with mean $\lambda/2$. For a representative $a$ of a chosen unit pair put
$$
b_a(z)=\tfrac12\big(\chi_p(z^2+a-i)-\chi_p(z^2-a-i)\big).
$$
Choose $a=i\bmod p$ for the required unit bit. Each other $a$ avoids $\pm i\bmod p$. Conditional means are $\lambda b_a(z)$. The average of $b_a$ is exactly $1/2$ for the required bit and zero for the others by the conic count of §2. For every set $J$ of $j\ge2$ of these distinct pairs,
$$ \left|\mathbb E_z \prod_{a\in J}b_a(z)\right|\ll (j+1)/\sqrt p. \tag{8}$$
Indeed expand by choosing one of the two quadratics at each label. The sum of absolute coefficients is one. All constant terms are distinct modulo $p$, at most one being zero. Remove the possible factor $\chi_p(z^2)$ at cost $1/p$ and use Weil on the remaining product of at least one quadratic with simple roots. This includes $p\mid i$, when there is no required unit bit.

Write $r_p,\pi_p^*$ for densities of $\rho_p,\pi_p$ relative to uniform. Both are bounded below by an absolute positive constant. For $r_p$, Jensen gives
$$
\log r_p(s)\ge \mathbb E_z\sum_a\log(1+\lambda b_a(z)s_a)
 \ge -\lambda/2-2D\lambda^2,
$$
using $\log(1+x)\ge x-2x^2$ on $[-1/2,1/2]$. Parseval and (8) give
$$
\mathbb E_{\rm fair}(r_p-\pi_p^*)^2
 \ll p^{-1}\sum_{j\ge2}\binom Dj\lambda^{2j}(j+1)^2\ll 1/p.
$$
Since $|\pi_p^*|\le 2$, we have $\mathbb E_{\pi_p}(\pi_p^*/r_p-1)^2\ll 1/p$ and
$\mathbb E_{\pi_p}(\pi_p^*/r_p-1)=\mathbb E_{\rm fair}[(\pi_p^*-r_p)^2/r_p]$. Consequently $\mathbb E_\pi(\pi/\rho)^2\le\prod_{p\le y}(1+O(1/p))=N^{o(1)}$ for the two product laws, even by the harmonic sum.

On the product measure $\pi$ we still have $\|R\|_2\le C^t\|R\|_1$. To check, write $R=A+XB$ with $X$ the centred, variance-one last sign. Its absolute value is $\le2$. Thus $\mathbb E_X(A+XB)^4\le A^4+10 A^2B^2+8B^4$ using $|\mathbb E X^3|\le2$, $\mathbb E X^4\le4$. The induction of §4 gives $\|R\|_4\le5^{t/2}\|R\|_2$, hence the desired inequality with $C=5$. By nonnegativity and Cauchy–Schwarz twice,
$$
(\mathbb E_\pi R)^2
 \le \mathbb E_\rho R\cdot\mathbb E_\pi[R(\pi/\rho)]
 \le \mathbb E_\rho R\cdot N^{o(1)}\mathbb E_\pi R.
$$
This compares scores without assuming that all orientations in the ambient cube have nearly uniform point probabilities.

### 5.2. Returning to a single shift

For a sign monomial with $j_p$ chosen unit variables at $p$, write $j=\sum j_p\le t$. Its expectation under the common $z\in[1,Z]$ and (4) differs from its expectation under $\rho$ by
$$ \le \lambda^j N^{-\eta+o(1)} \quad(j>0). \tag{9}$$
Here are the changes in the proof of (3). For each used prime the local function is $B_p(z)=\prod_{a\in J_p}b_a(z)$. Centre each such function by subtracting its complete mean, then expand into centred and constant terms. A nonempty centred support has complete mean zero. After centring, for the required unit alone the function is $f_p/2$. In all other cases each $B_p$ is a linear combination of characters of monic products of distinct nonzero-constant quadratics, up to point corrections at $z=0$, with total absolute coefficient at most 1. Each product has at least one quadratic. The scalar correction from centring is $O((1+j_p)/\sqrt p)$ by (8) or the first moment. Point corrections are uniformly bounded. Thus after $r$ differencings at $p\mid q_0$ all terms containing a scalar correction or point correction cost $O_r((1+j_p)/\sqrt p)$ in normalized mean: one may telescope the change in each bounded factor. The union of the roots of the possible nonzero-constant quadratics at a single slot has size at most $4j_p$. Collisions across distinct slots exclude at most $O_r(j_p^2/p)$ of the shift tuples by the same linear-equation count as before. Otherwise every expanded product is squarefree of degree at most $2^{r+1}j_p$, with coefficient absolute sum at most one. The local averaged bound is $O_r((1+j_p)^2/\sqrt p)$. Its extra factors cost $\exp(O_r(\sum j_p))=N^{o(1)}$ globally. This proves (9), retaining the $\lambda^j$ from the original monomial. No prime is counted twice in the modulus.

The weighted version of (6), by Cauchy–Schwarz on the fair coefficients of $R$, is
$$
\sum_A |a_A|\lambda^{|A|}
 \le 3^t\mu\left(\sum_{j\le t}\binom{Dm}{j}(4D)^{-j}\right)^{1/2}
 \le N^{\alpha/2+o(1)}\mu.
$$
Indeed the $j$th summand is bounded by $(em/(4j))^j$ for $j>0$. Thus the total comparison error from (9) is independent of $D$ apart from subpower terms.

With $x=\lambda/2$, $\mathbb E_\pi R$ is a nonnegative polynomial in $x$ of degree at most $t$ with value at least one at 1. The interpolation interval is now $[0,1/(4\sqrt D)]$, so the average over the $t+1$ nodes is at least $(8e\sqrt D)^{-t}/(t+1)\ge N^{-\beta c/2-o(1)}$. Combining §§5.1 and 5.2 as in §4 gives, for the law $\nu_s$ using uniform $C$ and the common interpolation nodes,
$$
\mathbb E_{\nu_s}Q_i
 + N^{-1/2+\alpha/2-\eta+o(1)}\mathbb E_{\rm coarse\ fair}Q_i
 \ge N^{-1/2-\beta c/2-o(1)}.
$$
Use the half-and-half mixture of the two laws, dividing by twice the larger coefficient. This proves (7). $\square$

## 6. A local multi-vertex relaxation

Use the following precise weakening of the [whole-test polytope](lsplus-orientations.md). Keep a true common law on all orientation bits. For each vertex set $I$ of size at most $h$ allow a separate law on orientations and legal stable sets. Require shared vertex marginals $x_i$ on $I$, and agreement with the common law on every degree-$t$ moment on a prescribed bit set $B_I$. It includes all bits required by $I$, and may include other bits, provided at most $D$ unit pairs per prime remain after coarse substitution. Require $h\le D$. Tests outside the indicated bit set need not agree. One may impose all admissible choices of $B_I$ with separate local laws.

**Corollary.** For $h\le D$ its objective is at least $N^{\zeta-o(1)}$.

Use $\nu$ of (7). For each $i\in I\cap W\cap[N/2,N]$, the maximum mass on $E_i$ among distributions on the coarse bits of $B_I$ with the prescribed degree-$t$ moments is the minimum $\nu$-expectation of a degree-$t$ majorant of $[E_i]$. This follows by finite LP duality: the variables are the point masses, with a row for normalization and one equality per monomial. The proof of (7) only requires domination on the coarse cube, and therefore this mass is at least $N^{-1+\zeta-o(1)}$. Extend the law to the remaining bits arbitrarily by coarse substitution. In that component choose $i$ alone with the indicated probability within $E_i$. Mixing components with weight $1/h$ and filling with the empty set under $\nu$ gives common marginals $N^{-1+\zeta-o(1)}/h$ on the eligible vertices and zero elsewhere. Use a uniform lower bound and thin the selection if needed. Since $h\le D\le L^{\beta+o(1)}$, summing proves the claim. The component laws satisfy all original edges and even a Sidon condition, because only singletons or the empty set are used.

This argument does not impose a common cardinality lower bound on the selected set in every outcome. It is also not a lower bound for the full $P_{h,t}$, which can read every test bit in each local distribution.


## 7. A second proof via random prime masks. A sparsity criterion on the full dual

There is a useful way to eliminate terms of high local degree by two scalar interpolations. It does not need the local density comparison. It also permits access to every orientation bit as long as a certain part of the Fourier expansion is sparse enough.

Use the same coarse cube and uniform treatment of multiples as in §5. For each vertex, fix the required multiple bits and average the other multiple bits independently fair, giving $R_i$ on unit signs. Write its fair Fourier coefficients as $a_{i,A}$, with $A$ a set of unit bits. Call $A$ transversal if it uses at most one bit at every prime. Put
$$
T_i=\sum_{A\ {\rm transversal},\ A\ne\varnothing}|a_{i,A}|.
$$
There is **no** restriction on the number of ambient signs used in the next inequality. For every $i\in W\cap[N/2,N]$ and $Q_i\ge[E_i]$ of degree $\le t$, under $kc\le3.001$ there is a common law $\nu_m$ with
$$
\mathbb E_{\nu_m}Q_i
 \ge N^{-1/2-o(1)}-N^{-1/2-\eta+o(1)}T_i. \tag{10}
$$
In particular, if a polylogarithmic bound on the worst-case sum exists then
$\sum_i T_i\ge N^{1+\eta-o(1)}$. This is a necessary condition on genuinely dense signed coefficients after a specific restriction. The bound is valid for nonnegative scores of any form, including sums of squares.

**Proof.** Choose parameters $\theta\in[0,1]$ and $\lambda\in[0,1/2]$. Independently at each prime, with probability $\theta$ use law (4), otherwise choose fair bits at this prime. As before, (4) is applied to unit pairs on the coarse cube. In this argument let $P_i(\theta,\lambda)$ be the expectation of $R_i$ for the restricted shift $C=i-z^2$ averaged over $z$. This is a nonnegative bivariate polynomial on the parameter rectangle, of degree at most $t$ in each variable. A monomial on $A$ contributes
$$
a_{i,A}\theta^{\#\{\text{primes in }A\}}\lambda^{|A|}
 \mathbb E_z \prod_{(p,a)\in A} b_a(z),
$$
with $b_a$ from §5.1 interpreted at its prime. Take the linear functional
$$
\mathcal L(P)=\sum_{j=0}^t 2^j [\theta^j\lambda^j]P.
$$
This kills precisely the terms with repeated primes before the average over the shift. On a transversal term every factor has one slot, so (3) and its proof apply to the centred functions. For other unit pairs the two quadratics in §5.1 have nonzero distinct constants, so their difference has mean zero and the same complete correlation estimate. Each required unit bit has complete mean $1/2$. Consequently
$$
\left|\mathcal L(P_i)-\mathbb E_{\rm fair}[R_i\mid
\text{all required unit bits agree}]\right|\le N^{-\eta+o(1)}T_i.
$$
The conditional expectation is at least one, because the required nonunit bits were fixed as well. This step compares a signed functional with a conditional expectation; $\mathcal L$ need not be positive on arbitrary polynomials.

To bound the functional, interpolate $P_i$ on a product grid of $t+1$ equally spaced nodes per parameter in the indicated intervals. For a univariate interval $[0,a]$, $a=1$ or $1/2$, the numerator of each Lagrange basis polynomial has coefficient absolute sum at most $(1+a)^t$, and the absolute denominator at node $j$ is $(a/t)^t j!(t-j)!$. Thus the sum of absolute coefficients over all basis functions is at most $(2e(1+a)/a)^t$. Tensoring and including $2^t$ costs $\exp(O(t))$. Since $P_i$ is nonnegative, the mean of its values on the grid dominates $N^{-o(1)}|\mathcal L(P_i)|$. For $t=0$ take just the origin. Restore all shifts $1\le C\le N$ and fair multiple bits with the same costs as before. This gives (10) with $\nu_m$ defined by uniform grid nodes and uniform shifts.

In particular, if the number of nonzero transversal coefficients is at most $N^{a+o(1)}$ per vertex, Cauchy–Schwarz and §4 give $T_i\le N^{a/2+o(1)}\mu_i$. The half-and-half mixture with the coarse fair law now gives the exponent
$$\min(1/2,1+\eta-a/2).$$
For $D\le L^{\beta+o(1)}$ pairs per prime, $a=(k-1+\beta)c$ works. This proves at least (7), independently of the more elaborate product-law calculation. It also works when different monomials use different lists of auxiliary signs and the union of lists is large. There is no restriction on the number of coefficients of nontransversal terms. $\square$

**Boundary.** Taking all unit pairs in all monomials would allow $a=(2k-1)c$, too large at the model transition. To reach the full dual one must use additional structure of the signs or of the coefficients. Signed cancellation between targeted transversal terms is not eliminated by counting them.


## 8. Many auxiliary bits with a small product of auxiliary primes

The sparsity condition in §7 counts different residue labels separately. The following result removes this part of the cost when the product of the auxiliary primes is small. Work after the same coarse substitution, pinning and fair integration as in §7. A transversal monomial has a set $S$ of primes where it reads the required unit bit and a disjoint set $E$ of primes where it reads another unit bit. At $p\mid i$ all unit bits are auxiliary. Put $q_E=\prod_{p\in E}p$.

**Theorem E.** Fix $0<\epsilon<1/2$. Suppose $k\ge3$, $kc\le3.001$, $t\le c L/l$, and each $Q_i$ is a degree-at-most-$t$ majorant of $[E_i]$ on the whole orientation cube. Assume every nonzero transversal coefficient of $R_i$ satisfies $q_E\le N^{1/2-\epsilon}$. Then for some explicit $\eta_\epsilon>0$ the lower bound (2) holds with $1/4000$ replaced by $\eta_\epsilon$. Thus at the model transition one needs terms with large products of auxiliary primes, even allowing a dense sum over labels and unrestricted nontransversal terms.

**Proof.** For fixed $(S,E)$ put $G_S(z)=\prod_{p\in S} b_{i\bmod p}(z)$ in the notation of §5.1. On every progression $z\equiv v\bmod q_E$ inside $[1,Z]$ its average is
$$
2^{-|S|}+O(N^{-\eta_\epsilon+o(1)}). \tag{11}
$$
Indeed the progression length is $\gg N^\epsilon$. Expand into centred factors as in §3. Apply §2 to the progression index, whose affine coefficient $q_E$ is invertible at all remaining primes. Use $q_0$ between $N^{\epsilon/8}$ and $N^{\epsilon/8}y$ and blocks at most $N^{\epsilon/2}$. The case of smaller total modulus uses complete periods. Otherwise there are at most $R=\lceil 8/\epsilon\rceil$ differencing steps by the greedy argument, and the subproduct times any block fits in the progression. An affine substitution preserves the distinct-root condition and uniformity of the shift differences modulo each prime. The saving
$\eta_\epsilon=\epsilon/(32\cdot 2^R)$ suffices. For $S=\varnothing$ there is no error.

At $p\in E$ let $h_p(v)$ be the vector of all auxiliary label values $b_a(v)$ at this prime. Its complete mean is the zero vector. For any vector of coefficients $w$,
$$
\mathbb E_{v\bmod p}|\langle w,h_p(v)\rangle|^2\le\|w\|_2^2.
$$
Indeed $C=i-v^2$ takes each value at most twice. For uniform $C$ the Gram matrix on the labels has entries
$\sum_C b_p(a,C)b_p(a',C)=\frac p2([a=a']-[a=-a'])$
by expanding the character products. On one representative per nonzero pair only the first diagonal remains. Restricting to auxiliary labels just takes a submatrix. By CRT and tensor products,
$$
\left\|\mathbb E_{v\bmod q_E} f(v)
  \bigotimes_{p\in E}h_p(v)\right\|_2\le \|f\|_{L^2(\mathbb Z/q_E)}. \tag{12}
$$
The norm on the right uses the uniform measure. This follows by duality from the product of the preceding Gram bounds.

For $E\ne\varnothing$ put $f(v)=(q_E/Z)\sum_{z\le Z,\ z\equiv v}G_S(z)-2^{-|S|}$. By (11) this is $O(N^{-\eta_\epsilon+o(1)}+q_E/Z)$ uniformly. The subtracted constant integrates to zero against the tensor. Thus (12) bounds the **entire vector** of errors at $(S,E)$ in Euclidean norm by $N^{-\eta_\epsilon+o(1)}$. If $E$ is empty use (11) directly. The factors $2^{|S|+|E|}$ from the functional in §7 cost $N^{o(1)}$. There are at most $\sum_{j\le t}\binom mj 2^j\le N^{\alpha+o(1)}$ choices of $(S,E)$. Cauchy–Schwarz over the coefficient array and the fair norm estimate of §4 bound the total error by
$$
N^{\alpha/2-\eta_\epsilon+o(1)}\mu_i .
$$
Now repeat the interpolation and mixture proof of §7. $\square$

For larger $q_E$, (12) still gives a norm bound $O(\sqrt{1+q_E/Z})$ by using only $|G_S|\le1$ and the mean of the progression sizes. For $S=\varnothing$, $q_E\gg Z$ and no auxiliary labels removed except as specified, the progression density alone can have squared norm of order $q_E/Z$. A new estimate would have to exploit the contraction in (12), cancellation in the coefficients, or the shape of the interval. See [the dense construction](dense-orientation.md) for a score which actually uses large products.

