# Simultaneous restriction with fourth-degree readings

[PROOF mod LIT, provisional.] This replaces the central restriction in [integer charts §4](ramsey/integer-charts.md) and [central sampling §§3–4](central-sampling.md). The new space can have large codimension. We protect a finite list of means and transfer small nonnegative counts by averaging over its generators. The two successive differences below are essential. The first is for the prescribed central translations and the second is for an auxiliary offset.

## 1. Statement

Use the formal box of [integer charts §3](ramsey/integer-charts.md), with fixed width, dimension tending to infinity, old central space $W$ over a fixed odd prime field and a positive fraction of active cells. Keep the bilinear containment there. For a prescribed new dimension $k$ use exactly the same width, copying each coordinate block into a nonempty common list of variable blocks, with arbitrary fixed row and column letters elsewhere. If the copied directions are $D_1,\ldots,D_k$, write
$$
 K=\operatorname{span}\{B(i,D_s), B(j,D_s), B(D_s,D_t):s,t\le k\}\le W
$$
at any cell $(i,j)$ of the new box. It is the same at all its cells. Put $N=(2M+1)^{2k}$ for the number of cells at width $M$, $k_0=2k+k^2$.

At each old active cell allow at most $b$ polynomials $Q:W^2\to\mathbb F_p$ of total degree at most four, and at most $b$ bounded observables $F:W^a\to[0,1]$ with $1\le a\le b$. They can all be different. For each fixed $\nu>0$ we can make every new cell active, with a single $K\le W'\le W$ satisfying, on all the lists there,
$$
 Q(z+d)=Q(z)\quad(z\in(W')^2,\ d\in K^2),\qquad
 \left|\mathbb E_{(W')^a}F-\mathbb E_{W^a}F\right|\le \nu .         \tag{1}
$$
Real and imaginary parts and rescaling permit other bounded ranges. In addition suppose on each primitive formal square (step nonzero modulo $p$) a nonnegative function bounded by one on $W^3$ has mean $o(1)$, uniformly over the squares. Then on each new primitive square the corresponding function has mean at most $\nu$ on $(W')^3$. This allows a fixed number of lists of such functions. Thus we may have $k\to\infty$ and $\nu\to0$ simultaneously by slow diagonal choice. No assertion about every superspace of a fixed sample is needed.

## 2. Three sampling inputs

Here are the exact inputs from [orbit moments §2](ramsey/orbit-moments.md) and [orbit cubics §§1–3](ramsey/orbit-cubics.md). We recall the proofs to make the dependencies explicit.

* For any subset $A$ of $\mathbb F_p^r$, fixed degree bound $D$ and $\zeta>0$, all but $\zeta p^r$ roots $a_0\in A$ have this property. Every degree-at-most-$D$ polynomial nonzero at $a_0$ is nonzero on at least fraction $\gamma=\gamma(p,D,\zeta)>0$ of the ambient space **inside** $A$. Take $l$ with $\binom{l+D}D<\zeta p^l/2$ and $\gamma=1/(2p^l)$. For each violating root choose a witness. On a random affine image of $\mathbb F_p^l$, conditional on a point hitting such a root, its witness isolates that point on the pulled-back set with probability at least half by pair independence. All isolated points give independent restrictions of polynomials. Taking expectations gives the assertion.
* For any fixed $C,\epsilon>0$ and any $[0,1]$ function on a finite vector space $Y$, with probability tending to one uniformly as $r\to\infty$, a random linear $T:\mathbb F_p^r\to Y$ samples its mean on $t+T\cdot$ within $\epsilon$ except on at most fraction $p^{-Cr}$ of offsets $t$. To check this remove the constant and nonzero Fourier coefficients above $e=p^{-r/4}$. With probability at least $1-p^{-r/2}$ all removed nonconstant terms average to zero at every offset. The residual $h$ has $\|\widehat h\|_\infty\le e,\ \|h\|_2\le1,\ \|h\|_\infty\le3/e$. In the $2s$-th moment over $T,t$, the augmented sample vectors $(1,a_i)$ have rank defect $j$ with probability $O_{s,p}(p^{-rj})$ by counting spanning sublists. The surviving frequency variables are $2s$ linear forms in $j$ free dual vectors. Choose $j$ forms as coordinates and among the remaining ones choose a maximal independent list $Lz$ of length $l\le j$. Push the product of the first $j$ Fourier coefficients forward by $L$ **before taking absolute values**. Its counting $\ell^2$ norm is at most $(3/e)^j$ by inverse transformation, which gives a product of $j$ copies of $h$ at the coordinates of $L^\top x$. Pair with the next $l$ factors of joint $\ell^2$ norm at most one. Bound the other factors, all functions of $Lz$, by $e$ each. This gives at most $3^j e^{2s-3j}$, also valid for an empty list. The total moment is $O_{s,p}(p^{-rs/2})$. Take fixed $s>2C$ and use Markov twice.
* If $|h|\le1$ is real with $\|h\|_{U^3(Y)}$ sufficiently small in terms of $\epsilon,\beta>0$, with probability $\ge1-\beta$ the same sampler has $\|h(t+T\cdot)\|_{U^3}\le\epsilon$ except on fraction $p^{-Cr}$ of offsets. The required initial norm is independent of $C$. Split $r$ into four equal blocks. Restrict the three cube increments each to its own block, increasing the cube mean by conditional Jensen at every restriction (fix the other increments and average the start). For these three blocks the restricted mean is an average over the fourth block of a bounded starting function. Its full mean is nonnegative and has expectation at most $\|h\|_{U^3}^8+3p^{-r/4}$, since nonzero increment coefficients in separate blocks give independent uniform images, and the full start absorbs the shifts. Use Markov and the preceding bullet on the fourth block at exponent $4C$.

We also use strong quadratic decomposition for $0\le c\le1$ on $Y$. Given $\tau>0$ and any positive function $\delta(q)$, write
$$
 c=m+v+h,\quad m=\mathbb E(c\mid P_1,\ldots,P_q),\quad
 \mathbb E|v|\le\tau,\quad \|h\|_{U^3}\le\delta(q),\quad |v|,|h|\le1,     \tag{2}
$$
where $P_j$ are quadratic, $q$ uniformly bounded. Use the [Tao–Ziegler inverse theorem, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=5) for $U^3$ in odd characteristic. From a current coarse factor of length $q$, refine by adjoining detecting quadratics until the fine residual has norm $\le\delta(q)$. The squared projection increases by a fixed amount per step at this fixed tolerance. Promote the fine factor if the gain exceeds $\tau^2$. At most $\tau^{-2}$ promotions occur. The change on the final refinement gives $v$. All spaces here may have dimension zero.

## 3. Treat the generators as a single point

Take $0<\nu<1$ and put $\theta=\nu/(100N)$. Choose a large **fixed** $l$ and put $Y=W^l$. For $y\in Y$ write $y\alpha=\sum_h y_h\alpha_h$ for $\alpha\in\mathbb F_p^l$. At an active cell $s$ let $c_s(y)$ be the maximum over its observable list of
$$
 \left|\mathbb E_{\alpha_1,\ldots,\alpha_a}
                  F(y\alpha_1,\ldots,y\alpha_a)-\mathbb E_{W^a}F\right|.
$$
An empty list gives zero. For uniform $y$ each difference has second moment $O_b(p^{2b-l})$. Indeed in the squared centered mean, $2a$ independent coefficient vectors have full rank except with probability at most $\sum_{j<2a}p^{j-l}$ and full rank gives independent uniform arguments. Choose $l$ so $\mathbb E c_s\le\theta/32$ and $\sum_{j<b}p^{j-l}\le\nu/8$. Also require that the rank failure $\sum_{j<3}p^{j-l}$ for the extra counts in §1 is below $\nu/(100L)$ where $L\ge1$ bounds their total number in the **new** box. All this precedes the sample dimension.

For a proposed box and a cell $s$ there, impose on $y$ the equations
$$
 Q(y\alpha+d_1,y\beta+d_2)-Q(y\alpha,y\beta)=0
       \qquad(\alpha,\beta\in\mathbb F_p^l,\ d_1,d_2\in K).          \tag{3}
$$
Over its $N$ cells these are at most $R=Nb p^{2l+2k_0}$ equations. For fixed box the left sides are polynomials of degree at most **three** on $Y$. The joint solution set is invariant by $K^l$, since all translations in $K^2$ are tested. It gives the first assertion of (1) on $W'=K+\operatorname{span}y$.

Use the first bullet in §2 at $D=2(p-1)R,\zeta=1/8$ to get $\gamma$. Use (2) for $c_s$, with $\tau=\theta\gamma/16$. Choose $\delta(q)$ sufficient for the third bullet at $\epsilon=\tau p^{-q}$ and failure probability $1/8$. Let $q_*$ bound $q$. Choose $C$ so large that for all large $r$
$$
 (p-1)\big[3R+Nq_*(r+2+lk_0)\big]\le(C-1)r.                            \tag{4}
$$
Now choose sufficiently large fixed $r$ divisible by four. By §2 a uniform $T$ works with probability at least $3/4$ at each cell for both
$$
 \mathbb E_a |v_s(t+Ta)|\le 2\tau,\qquad
       \|h_s(t+T\cdot)\|_{U^3}\le\tau p^{-q_s},                   \tag{5}
$$
each with at most fraction $p^{-Cr}$ of exceptional $t$. With an independent uniform $t_0\in Y$, additionally require zero to be a typical root in the first bullet of §2 for
$$
                  A_s=\{a:m_s(t_0+Ta)\le\theta\}.
$$
At any $T$, the probability of missing $A_s$ at zero is at most $1/32$ by the mean bound. The exceptional-root probability is at most $1/8$ by replacing $t_0$ by $t_0+Ta_0$ with uniform $a_0$, translating $A_s$ and its exceptional roots. Thus common $T,t_0$ work on a positive fraction of active cells. Pigeonhole the **whole subset** $A_s$ to a common $A$ on a positive fraction. Its finite description may depend on $r$.

## 4. Enforcing the seed

Use the joint alphabet of [integer charts §4](ramsey/integer-charts.md) with **eight** auxiliary matrices. We specify the equations to be imposed. For every $a$ and each $y=t_0+Ta$ impose (3) at that $y$. Also for every coarse quadratic $P$ of (2) at the cell require
$$
                  P(y+d)=P(y)\qquad(d\in K^l)                     \tag{6}
$$
on the same list. In these equations enumerate $d$ and $d_i$ by all formal combinations of the generators at that cell. At a fixed old cell each left side after subtraction is a polynomial $\psi$ of degree at most eight in the copying matrix modulo $p$, vanishing at zero. Indeed each generator is linear or quadratic in that matrix and takes values in $W$ by the old chart assumption. The number of tests is fixed independently of the old dimension. Pad lists as needed.

To spell out the choice, at a retained cell attach eight uniform matrices with one row per old coordinate and $k$ columns. Colour by every $\psi$ evaluated on each nonempty subset sum of those matrices. One code has positive joint density. Apply [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2) in blocks of $k$ coordinate rows (freeze any remainder by averaging), including both formal box coordinates in the alphabet. On variable blocks copy arbitrary new row and column vectors and choose independently the zero or identity matrix in each of the eight auxiliary positions. The common change is the matrix $H$ copying the identity to each variable block. At any fixed new cell toggling one member in each subset shows $\Delta_H\psi=0$ at every nonempty subset sum of the eight baseline matrices. Its eighth difference is zero. Hence $\Delta_H\psi(0)=0$ too. This proves (3),(6) on the seed at all selected cells. The copied grid preserves primitive differences. Its $K$ is fixed from now on.

## 5. Offsets and the second difference

Write $P$ for each of the coarse readings from the $N$ cells. Take $t$ uniform on the subset $\mathcal S\subseteq Y$ where

* (3) holds at $y=t$ for the whole grid,
* $P(t+Ta)=P(t_0+Ta)$ for all $a$ and every such $P$.

This set contains $t_0$. Each coarse condition is affine in $a$ after subtraction, so we need one equation of degree at most two and $r$ linear ones in $t$. Thus
$$
           \Pr_Y(\mathcal S)\ge p^{-(p-1)(3R+Nq_*(r+2+lk_0))}.          \tag{7}
$$
Indeed the product of Fermat zero tests is a polynomial nonzero somewhere of degree at most the indicated exponent in absolute value. A nonzero polynomial function of degree at most $d$ has support fraction at least $p^{-d}$, by reducing exponents then taking a leading coefficient in a variable on which it depends and inducting.

A detail matters here. The coarse conditions as stated need **not** make $\mathcal S$ invariant under $K^l$ at a translated point. We impose in addition
$$
        D_P(t-t_0,d)=0\qquad (d\in K^l),                           \tag{8}
$$
where $D_P$ is the bilinear polarization. This adds at most $Nq_*lk_0$ linear equations and keeps $t_0$. The term $lk_0$ in (4) and (7) already accounts for this. This change is independent of the old dimension. Equations (6) at $a=0$ and all $a$ imply $D_P(d,d')=0$ for $d,d'\in K^l$ and $D_P(Ta,d)=0$. Now (6),(8) imply that the augmented $\mathcal S$ is $K^l$-invariant. In what follows $\mathcal S$ denotes this augmented set.

For $t\in\mathcal S$ let $D_t$ be the set of $a$ where (3) holds throughout at $y=t+Ta$. It contains zero and is unchanged when $t$ is translated by $K^l$. Each defining polynomial in $a$ is quadratic or lower. Indeed subtract its identically vanishing seed value at $t_0+Ta$ from the cubic of (3). Thus $1_{D_t}$ has degree at most $2(p-1)R$ by Fermat. The typical root at zero gives
$$
                         \Pr_a(A\cap D_t)\ge\gamma.                 \tag{9}
$$
Draw $a$ uniformly from this intersection after drawing $t$. For each cell, on this intersection $m_s(t+Ta)\le\theta$. Outside a fraction at most $2Np^{-r}$ of the $t$ under $\mathcal S$, all estimates (5) hold by (4),(7). For such a $t$ the conditional mean of $c_s(t+Ta)$ is at most
$$
                  \theta+(2\tau+\tau)/\gamma < 2\theta.
$$
Indeed $1_A$ is a function of $q_s$ quadratics at that **single** cell evaluated on the sample. Its character expansion has absolute sum at most $p^{q_s}$. Each defining equation of $D_t$ adds only a quadratic zero test with absolute sum one. Correlation with each resulting phase costs at most the $U^3$ norm in (5) by three differences. There is no charge for the complexity of the other cells' coarse factors.

## 6. Adding back the prescribed space

Keep even the exceptional offsets in the distribution. Write $y=t+Ta$. Then (3) holds, the law of $y$ is invariant by $K^l$, and it is dominated by
$$
                   \gamma^{-1}\Pr_Y(\mathcal S)^{-1}
$$
times uniform on $Y$, by dropping the restrictions on $a,t$ after paying these factors. By taking $r$ sufficiently large the mean of $c_s(y)$ is at most $3\theta$ at every cell. Consequently
$$
         \mathbb E_y\sum_s\mathbb E_{d\in K^l}c_s(y+d)
                                   \le 3N\theta .
$$
For each $y$ and each listed $F$ at $s$, the error of its mean on $W'=K+\operatorname{span}y$ is at most $\mathbb E_{d\in K^l}c_s(y+d)+\nu/8$. Indeed sample independent coefficient columns $\alpha_i$ and add independent uniform $K$ shifts to the $y\alpha_i$. Replacing these shifts by $d\alpha_i$ for a common uniform $d\in K^l$ preserves their law when the coefficient columns have full rank. The rank error was budgeted in §3. Hence with probability greater than $3/4$ all the desired means satisfy (1).

For each extra count on $W^3$ use the same coefficient sampling with fresh independent $K$ shifts, now retaining the bound on the density of $y$ relative to uniform. The rank-three terms have expectation at most this fixed bound times the old mean by surjectivity for each full-rank coefficient list. The remaining terms cost at most $\nu/(100L)$ per count. The old maximum tends to zero and there are at most $L$ new counts. Markov and a union bound give positive probability of meeting all requirements at once. This proves §1.

The dimension $l$ was chosen before the root bound $\gamma$ and the auxiliary rank $r$. In particular no error of order $p^{-l}$ was multiplied by the large domination constant. Only means already tending to zero at the previous stage paid that constant. The conclusion persists through any fixed number of restrictions by retaining earlier observables, choosing the new dimensions to grow sufficiently slowly and the tolerances to decrease sufficiently slowly. The proof uses no inverse theorem for the three-direction box norm.

## 7. Local checks

[Finite checker](code/check_codex_horizontal_product.py) verifies the offset calculation with $W=\mathbb F_5^6$, one generator, $K=\langle e_0\rangle$ and a quartic monomial $x_0x_1x_2x_3$ on each axis. Take the coarse reading $x_0x_4+x_1x_5$ and sample directions $e_1,e_2$. There were 7,625 quadratic difference checks, including 1,620 surviving roots with nonzero mixed coefficient. Dropping (8) left 244 offsets whose unit $K$ shift failed. The checker also tested 625 coefficient matrices and 76,800 summands of the degree-eight toggle calculation. These tests do not address limiting bounds.
