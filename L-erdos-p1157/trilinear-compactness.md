# Common and independent labels in (H)

[PROOF, provisional hand proof] We use only partial Latin tables $T$ on three sets of size $n$. All functions are real here. We give an inverse theorem for a separated trilinear approximation and an exact one-sided test for (H). The input for the last implication to (H) is [one-step signs, Theorem B](one-step-signs.md).

## 1. Statements

Put $\mu=n1_T$ and
$$
 \Lambda(u,v,w)=\mathbb E_{x,y,s}\mu(x,y,s)u(x)v(y)w(s).
$$
Say that $T$ admits **uniform trilinear approximation** along the sequence if at every fixed accuracy $\eta>0$ there are three vertex partitions, each with at most $M(\eta)$ parts independent of $n$, such that
$$
 |\Lambda(u,v,w)-\Lambda(P_Xu,P_Yv,P_Zw)|\le\eta                  \tag{1}
$$
for all tests bounded by one in absolute value. Here $P$ denotes conditional averaging on the specified partition, relative to uniform vertex measure. Partitions can depend on the table. We may ignore finitely many $n$. Equivalently $\mu$ can be replaced by its product-partition average on the indicated tests. There is no upper bound required on the densities of all small atoms.

Let $M_s$ send the matched rows at label $s$ to their matched columns. Define
$$
 C_{s,t}(x,y)=f(x,y)f(M_t^{-1}y,M_s x)
$$
on the domain and zero otherwise. For any matrix $h$ let $b(h)$ be the mean product of its entries over a uniform ordered rectangle with replacement. It is the fourth power of the normalized box norm, nonnegative by Cauchy. For uniformly bounded matrices $b\to0$ is equivalent to vanishing cut norm by two Cauchy applications and by testing a single corner after freezing the two other coordinates. Use
$$
 A(f)=\mathbb E_{s,x,y}C_{s,s}(x,y),\quad
 L(f)=\mathbb E_s b(C_{s,s}),\qquad L_0(f)=\mathbb E_{s,t} b(C_{s,t})
$$
with independent uniform labels in $L_0$. Always $L(f)\ge A(f)^4$.

* If (1) holds then $L_0(f)=o(1)$ for every uniformly bounded cut-small $f$, in each orientation.
* If (1) fails, there is a subsequence on which **in each orientation** one can find balanced signs $f$ on the whole grid with
$$
                  b(f)+L_0(f)=o(1),\qquad A(f)\ge c>0.           \tag{2}
$$
  The orientation can change the signs. The table subsequence is common.
* Consequently (H) in even one orientation implies (1). For a specified orientation, failure of (H) is equivalent to existence on a subsequence of balanced signs with
$$
                  b(f)+L_0(f)=o(1),\qquad L(f)\ge c>0.           \tag{3}
$$
  One can test (H) by requiring $L(f)\le L_0(f)+o(1)$ just for cut-small balanced signs. One may replace $L_0$ in this one-sided comparison by $\mathbb E_{\nu_n} b(C_{s,t})$ for **any** sequence of label laws uniformly absolutely continuous relative to uniform product. In fact (3) gives the same witness against all such comparisons.

Here (H) is the original sequential statement in [one-step signs §1](one-step-signs.md), including passage to subsequences. No host degree floor is needed.

## 2. Approximation kills the independent contribution

Work with $|f|\le1$. For any fixed $l\ge1$ sample a label $s$ and $l$ uniform rows $x_i$, all independently. Use the slices from [array covariance §3](array-covariance.md),
$$
 b_\omega(v)=\prod_i f(v,M_s x_i),\quad c_\omega(y)=\prod_i f(x_i,y),
 \qquad
 \lambda_t(\omega)=n^{-1}\sum_{v\in{\rm dom} M_t}
                         b_\omega(v)c_\omega(M_t v).
$$
Set both functions zero if some image is undefined. For each $\omega$ test (1) with these functions and $w(t)=\operatorname{sgn}\lambda_t(\omega)$. As every vertex has degree at most $n$, the absolute value of the projected term is bounded by $\|P_Y c_\omega\|_1$. Its mean is $o(1)$ at fixed accuracy. In fact for each atom integrate $c_\omega$ on it without normalizing by its size, take absolute values and drop the domain indicator. Freeze all rows but $x_1$ and apply the cut bound on $f(x_1,y)$, testing on $x_1$ by the sign of the sum. There are at most $M(\eta)$ terms. Letting $\eta$ decrease proves
$$
                       \mathbb E_{\omega,t}|\lambda_t|=o(1).      \tag{4}
$$
Integrating the two column variables separately gives $L_0(f)=\mathbb E_{\omega,t}\lambda_t^2$ at $l=2$. This proves the first implication. The same proof allows distinct unit-bounded factors $f_1(v,M_s x_i), f_2(x_i,y)$ with only $f_2$ cut-small.

## 3. Failure of approximation gives many bounded orthogonal tests

For each axis measure the one-axis error of replacing just its test by the conditional mean, uniformly over all three unit-bounded inputs. If all three errors are at most $\eta/3$ then telescoping gives (1). Thus on a subsequence with (1) failing there is one fixed axis, called the first axis for this section, on which **every** partition of size at most $2^m$ has error greater than $\eta/3$, for some fixed $\eta>0$ and $m=m(n)\to\infty$. To see this, take a diverging sequence of complexity thresholds with counterexamples, and pigeonhole the axis.

Starting with one atom, take a violating triple of tests with values in $\{-1,1\}$ by multilinearity. Let $u_i$ equal half the first sign minus half its conditional mean on the current partition. Refine by that sign. In $m$ steps this gives orthogonal $u_i$, bounded by one, and unit-bounded tests $v_i,w_i$ with
$$
                         \Lambda(u_i,v_i,w_i)\ge \tau=\eta/6.
$$
Reverse signs if needed. The first-axis tests are a Bessel family with bound one, in the sense $\sum_i|\langle a,u_i\rangle|^2\le\|a\|_2^2$.

Replace $v_i$ by $v_i'(y)=\mathbb E_{x,s}\mu(x,y,s)u_i(x)w_i(s)$. It is unit-bounded by the degree bound. Then $\Lambda(u_i,v_i',w_i)=\|v_i'\|_2^2\ge\tau^2$. Replace $w_i$ in turn by $w_i'(s)=\mathbb E_{x,y}\mu(x,y,s)u_i(x)v_i'(y)$. The final triple has correlation at least $\tau^4$. **Both new families are Bessel with bound one.** Indeed for any $a(y)$ the matrix
$$
                         H_a(x,s)=\mathbb E_y\mu(x,y,s)a(y)
$$
has squared $L^2$ norm at most $\|a\|_2^2$, by pair uniqueness and the degree bound. Cauchy in $s$ and Bessel on the first axis give
$$
 \sum_i|\langle a,v_i'\rangle|^2
       \le\mathbb E_s\sum_i|\langle H_a(\cdot,s),u_i\rangle|^2
       \le \|a\|_2^2.
$$
The identical computation for $w_i'$ uses $v_i'$ only through its absolute bound. We now have $m$ triples with a fixed positive correlation $\zeta=\tau^4$ and Bessel families **on every axis**. Conversely such triples rule out (1) since the sum of squared norms of projections onto any fixed rank-$M$ partition space is at most $M$ by Bessel, and each projected trilinear term is bounded by any one projected $L^2$ norm.

## 4. A random cell function with a positive common-label mean

Permute the three axes as desired, and denote the three resulting families again by $u_i,v_i,w_i$. Put
$$
 d(x,y)=m^{-1/2}(u_i(x)v_i(y))_{i=1}^m,\quad
 K(p,q)=\langle d(p),d(q)\rangle.
$$
These vectors have norm at most one. For a standard real Gaussian vector $G$ on $m$ coordinates take
$$
          F(p)=\exp((\|d(p)\|^2-1)/2)\sin\langle G,d(p)\rangle .
$$
It is unit-bounded. The Gaussian characteristic function and the product of two sines give the identity
$$
                       \mathbb E_G F(p)F(q)=e^{-1}\sinh K(p,q).
                                                                    \tag{5}
$$
Even repeated cells satisfy (5). For every integer $j\ge1$ the mean of $K((x,y),(M_s^{-1}y,M_s x))^j$ with zero on undefined moves is nonnegative. Expanding, it equals
$$
 \mathbb E_{i_1,\ldots,i_j,s}
 \left(n^{-1}\sum_{x\in{\rm dom} M_s}
          \prod_{a=1}^j u_{i_a}(x)v_{i_a}(M_s x)\right)^2 .
$$
For $j=1$ the mean is at least $\zeta^2$ by Cauchy against $w_i(s)$. Hence the linear term in (5) alone gives
$$
                          \mathbb E_G A(F)\ge e^{-1}\zeta^2.       \tag{6}
$$
All power series here converge absolutely on the relevant compact interval.

## 5. Small fourth and eighth averages

For independent uniform $x,x',y,y'$, each of
$$
 \mathbb E K((x,y),(x',y'))^2,\quad
 \mathbb E K((x,y),(x,y'))^2,\quad
 \mathbb E K((x,y),(x',y))^2
$$
is at most $1/m$. For instance condition on $x,x',y$ and use the synthesis form of Bessel on the $v_i(y')$ with coefficients of absolute value at most $1/m$. This includes $x'=x$. Use the other axis in the remaining case.

For any $q=4,8$ specified positions $p_a$ the exponential expansion of the sines gives
$$
 \mathbb E_G\prod_{a=1}^q F(p_a)
 =\frac{e^{-q/2}}{\mathrm i^q}\,
   \mathbb E_{\epsilon\in\{\pm1\}^q}
   \left(\prod_a\epsilon_a\right)
   \exp\left(-\sum_{a<b}\epsilon_a\epsilon_b K(p_a,p_b)\right).
$$
The constant and linear terms vanish by the sign average. Taylor's inequality bounds the absolute value by $C_q\sum_{a<b}|K(p_a,p_b)|^2$ with absolute $C_q$. This proves $\mathbb E_G b(F)=O(1/m)$ using the preceding three estimates.

For $L_0$ use the eight positions consisting of the ordered rectangle and its movement by independent labels. For each fixed label pair the measure on the moved rectangle is dominated by that on uniform independent rectangle indices by partial injectivity. Pairs within either rectangle therefore cost $O(1/m)$ after averaging. For a pair across the rectangles condition on **all original indices**. The two coordinates of any one moved position, counting only when defined, have joint subprobability dominated by uniform product. Indeed one is obtained from its specified column by the inverse of $M_t$ and the other from its specified row by $M_s$, with independent labels and pair uniqueness. Drop all other definition requirements. This costs $O(1/m)$ on averaging the original indices. We conclude
$$
                  \mathbb E_G[b(F)+L_0(F)]\le C/m.                \tag{7}
$$
This step is specific to independent labels. No estimate of the same kind for $L$ was used.

Select a realization with $A(F)\ge e^{-1}\zeta^2/2$ and $b(F)+L_0(F)=O_\zeta(1/m)$. Such realizations exist by (6), the upper bound one on $A$, nonnegativity in (7) and Markov. Round every entry independently to a sign of its given expectation. As in [one-step signs §2](one-step-signs.md), $b,L_0$ change by $O(1/n)$ on a suitable outcome, simultaneously with the same bound on the change of $A$. For $A$ the expectation error only concerns a fixed point of the move, of mass at most $1/n$, and the variance is $O(n^{-2})$ since changing one cell costs $O(n^{-2})$. This gives signs $f$ for which $b(f)+L_0(f)=O_\zeta(1/m+1/n)$ and the common-label mean is positive by a fixed amount for large $n$.

For balance, the mean of $f$ has absolute value at most $b(f)^{1/4}$. Flip only $o(n^2)$ entries to achieve total sum of absolute value at most one. Every statistic changes by $o(1)$ as every individual slot measure is dominated by uniform. Multiplying by arbitrary row and column signs during this last step could change $A$ and is unnecessary. This proves (2).

## 6. Consequences

If (H) holds in one orientation, (2) contradicts [one-step signs, Theorem B](one-step-signs.md). Thus (1) holds. If (H) fails, take cut-small balanced signs with positive limiting $L$ on a subsequence by that same theorem. Either (1) holds on this subsequence, in which case (4) gives (3) directly, or it fails and we replace the signs by those of (2) on a further subsequence. Conversely (3) contradicts (H). Finally $0\le b(C_{s,t})\le1$ for signs, so its uniform-product mean tending to zero forces the same conclusion under every uniformly absolutely continuous comparison, by splitting at a fixed positive threshold. This proves all assertions in §1.

An additional equivalent test for (1) uses just **one** axis. On $X$ take the set of response functions $x\mapsto\mathbb E_{y,s}\mu(x,y,s)v(y)w(s)$ with $|v|,|w|\le1$. Their $L^2(X)$ covering numbers must be bounded uniformly in $n$ at each fixed radius. Indeed (1) approximates every such response in $L^1$ by a unit-bounded function in the partition space, hence also in $L^2$ at twice the squared tolerance in the sense $\|h-h'\|_2^2\le2\|h-h'\|_1$. Conversely the triples of §3 would force some single net point at radius $\zeta/2$ to have correlation at least $\zeta/2$ with an unbounded number of the first-axis Bessel vectors. This contradicts Bessel. The axis can be chosen arbitrarily by symmetry of the final three families.

This gives a structural consequence in the direction from (H) to (1). The claim that (1) by itself implies (H) is not part of this proof.

## 7. Exact classification on group tables and their dense restrictions

Suppose $T_n$ is **any** restriction of the multiplication table of a group $G_n$ of order $n$, with $|T_n|\ge\delta n^2$ for some fixed $\delta>0$. Relabellings of the parts are allowed. The following are equivalent.

1. (H) holds in at least one orientation.
2. (H) holds in all orientations.
3. Uniform trilinear approximation (1) holds.
4. For each fixed $D\ge1$ the number of equivalence classes of irreducible complex representations of $G_n$ of degree at most $D$ is bounded independently of $n$.

The irreducibles here are taken unitary. We give details, including a quantitative sufficient estimate on full hosts. Write $K_D=\sum_{d_\pi\le D}d_\pi^2$ including the trivial representation, with $d_\pi=\dim\pi$.

**Necessity.** We proved 1 implies 3. If 4 fails, take arbitrarily many distinct irreducibles of degree at most a fixed $D$ on a common subsequence. For each one of degree $d$ the sum
$$
     \sum_{i,j,k}\pi(x)_{ij}\pi(y)_{jk}\overline{\pi(s)_{ik}}=d
                                     \qquad(xy=s)
$$
holds on every retained cell. Taking the real part selects four signed products of real and imaginary parts per index triple. Some product has trilinear mean at least $\delta/(4d^2)$ after a possible sign change. These real families on each axis are Bessel with bound one. For each real test the squared inner product with a real or imaginary part is bounded by the squared modulus of its complex pairing with the coefficient, including when conjugated. Use one coefficient per inequivalent representation and Schur orthogonality. This also handles two representations which are dual to one another. The converse in §3 disproves 3. This argument uses only the actual mass retained, with no assumption that the retained cells are typical.

**Sufficiency.** On the full group table the following bound holds for every real $|f|\le1$ and each $D,E\ge1$:
$$
                 L(f)\le \frac1D+K_D\left(K_E b(f)+\frac1E\right).
                                                                    \tag{8}
$$
First, for the slices in §2 at $l=2$ we have $\lambda_t=(b_\omega*c_\omega)(t)$, convolution with normalized Haar measure. On degrees $>E$, Plancherel gives squared $L^2$ norm at most $1/E$ since the Fourier matrix of $b_\omega$ on degree $d$ has operator norm at most $1/\sqrt d$. The low-degree part has squared norm bounded by the squared norm of the corresponding projection of $c_\omega$. On each complex unit vector $a$ of that space
$$
 \mathbb E_{x_1,x_2}|\langle f(x_1,\cdot) f(x_2,\cdot),a\rangle|^2
   \le \mathbb E_{y,y'} |a(y)a(y')|
               |\mathbb E_x f(x,y)f(x,y')|^2.
$$
For the full projection, sum this last bound over the $K_E$ orthonormal coefficients $\sqrt d\,\pi_{ij}$. By Cauchy their sum of absolute products at each $y,y'$ is at most $K_E$, since the sum of their squared moduli at **every** $y$ equals $K_E$. This proves $L_0(f)\le K_E b(f)+1/E$.

Next let $w_D$ be the central kernel of the orthogonal spectral projection to degrees at most $D$, explicitly $\sum_{d_\pi\le D}d_\pi\chi_\pi$ with $\chi_\pi$ the character. It is real by duality and bounded by $K_D$. Using **with-replacement** rectangles, approximate the common-label walk by the signed operator
$$
                   \mathbb E_{s,t} w_D(s^{-1}t) U_{st}.
$$
Its operator norm error is at most $1/D$. Indeed, as in [array covariance §7](array-covariance.md), fix the relative coordinates on each side, allowing repeats. The first-coordinate action becomes $\mathbb E_u h(u,x^{-1}uy)$, with the other coordinates simply reindexed. The signed average composes this operator with orthogonal projection in its second input coordinate since writing $t=sg$ inserts $g^{-1}$ on the right of $x^{-1}uy$. The discarded channels have operator norm at most $1/D$ by the explicit orthogonal coefficient expansion there. Testing against the rectangle product of $f$ on both sides gives
$$
                     L(f)\le 1/D+K_D L_0(f)
$$
by nonnegativity of each $b(C_{s,t})$. This proves (8).

Under 4 let $n$ tend to infinity for cut-small tests first, then $E$ tend to infinity at fixed $D$, then $D$ tend to infinity. Thus (H) holds by Theorem B. Any permutation of the roles gives a multiplication table after relabellings, by writing $xy s^{-1}=1$, cyclically permuting or inverting and reversing this identity. Finally for any restriction each $C_{s,s}$ is cut down by a row and a column subset. Its box fourth power cannot increase. For a row deletion sum the row pair last as a sum of squares, then interchange roles for column deletion. Hence (8) with the full table's right side suffices for all restrictions. This proves 4 implies 2.

There is a version with no lower density hypothesis. For each $D$ require $|T_n|/n^2\to0$ along every subsequence on which $K_D\to\infty$. This is necessary by the same coefficient argument, and sufficient by restricting a putative failure subsequence to positive density (since $L$ is bounded by the density) and applying (8).

By [one-part counting](one-part-counting.md), or the direct partial-table argument in [return covariance](return-covariance.md), the condition in 4 implies cubic supersaturation on all fixed positive-density marks. Failure of 4 is an obstruction to **this form of mixing**. For example arbitrary abelian tables of growing order violate 4, although they have a separate density argument. For arbitrary full Latin tables (1) alone is insufficient for (H), as [the skew example §§2–3](qh-counterexample.md) has trilinear error tending to zero even with one atom and fails (H).

[DATA] [Local finite checks](code/check_codex_trilinear_compactness.py) include 360 Bessel tests, 108 common-move power identities and 1,008 independent-label domination checks. The sine and exponential comparisons are floating point. The integer tests on $S_3$ comprise 2,304 rectangle restrictions and 64 low-degree projection errors. These tests do not establish the limiting assertions.
