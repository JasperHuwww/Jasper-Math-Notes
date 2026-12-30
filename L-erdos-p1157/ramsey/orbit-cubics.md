# Cubic tests through a typical point of the sample

[PROOF mod the earlier action, word and inverse results, provisional, priority independent review.] In [orbit moments (1)](orbit-moments.md) the polynomial maps may have degree at most **three**, for every fixed odd prime $p$. This concerns the arbitrary retained indicator on a partial Latin lift. Its complexity in the central coordinate is unrestricted. In particular at density tending to half the maximum correlation in (2) there tends to zero also for ordinary cubic phases.

There are two new costs. We keep the auxiliary quadratic factor fixed under translation of the sample, at a cost that is exponential in the sample dimension. We leave the remaining equations from the original cubic test on the sample variable. The density loss for those equations must be independent of the complexity of the auxiliary factor.

## 1. Typical roots against bounded-degree equations

Let $A\subseteq\mathbb F_p^r$ be arbitrary. Fix $D$ and $\zeta>0$. There is $\gamma=\gamma(p,D,\zeta)>0$ such that, apart from at most $\zeta p^r$ points $a_0\in A$, **every** polynomial $P$ of degree at most $D$ with $P(a_0)\ne0$ satisfies
$$
                   \Pr_a\{a\in A,\ P(a)\ne0\}\ge\gamma.            \tag{1}
$$
This includes any system of equations with sum of degrees at most $D/(p-1)$ by taking the product of their Fermat indicators.

Choose a fixed $L$ so large that $\binom{L+D}{D}<\zeta p^L/2$, and take $\gamma=1/(2p^L)$. At each exceptional point fix one violating polynomial. Pull back by a uniform affine map from $\mathbb F_p^L$ with independent uniform offset and columns, without requiring injectivity. For a fixed preimage point landing on an exceptional root, the image of each different point is still uniform. With conditional probability at least half the pulled-back polynomial is therefore nonzero at this root and zero on every other point of the pulled-back $A$. If there are more than $\zeta p^r$ exceptional roots, the expected number of these isolated preimage points exceeds $\zeta p^L/2$. Yet their polynomials restrict to independent functions on the pulled-back set, contrary to the displayed dimension bound. This proves (1).

## 2. Sampling a small uniformity norm with a small exceptional set

Let $d\ge1$ be fixed, $h:Z\to[-1,1]$ and $Z$ any finite $\mathbb F_p$-space. Given $C>0$, $0<\lambda,\beta<1$, assume $\|h\|_{U^d(Z)}$ sufficiently small in terms of $d,\lambda,\beta$. Take a uniform linear map $T:\mathbb F_p^r\to Z$ with $r=(d+1)l$ sufficiently large. With probability at least $1-\beta$,
$$
      \Pr_{t\in Z}\{\|a\mapsto h(t+Ta)\|_{U^d(\mathbb F_p^r)}
                                  >\lambda\}\le p^{-Cr}.           \tag{2}
$$

Split $T$ into independent blocks $T_0,\dots,T_d$ of $l$ columns each. In the cube average for the norm on the left, restrict its $i$th increment to block $i$, leaving the start uniform. Each restriction can only increase the cube average. Indeed after fixing all other increments the unrestricted average is the square of a mean, and the restricted one is a mean of squares of coset means. The resulting average has the form
$$
                         \mathbb E_{a_0} H(t+T_0 a_0),
$$
where $H$ averages the product on the cube starting at $z+\sum_{i=1}^d T_i a_i$ with increments $T_i b_i$ over independent uniform $a_i,b_i\in\mathbb F_p^l$, $1\le i\le d$. This real function is bounded by one and is independent of $T_0$.

For each choice of blocks $\mathbb E_z H(z)$ is nonnegative, by the same square calculation using a uniform start in $Z$. Its expectation over the blocks is at most $\|h\|_{U^d(Z)}^{2^d}+d p^{-l}$. Indeed the uniform start absorbs all shifts, and conditional on all $b_i\ne0$ the increments are independent uniform after averaging the blocks. Choose the initial norm and then $l$ so the last upper bound is at most $\beta\lambda^{2^d}/4$. By Markov the mean of $H$ is at most $\lambda^{2^d}/2$ except with probability at most $\beta/2$. Conditional on the increment blocks, use [orbit moments (3)](orbit-moments.md) at tolerance $\lambda^{2^d}/2$ and exponent $(d+1)C$ for the starting block. This proves (2). The hypothesis on the initial norm is independent of $C$.

## 3. Quadratic decomposition with two accuracies

We use the following direct consequence of the finite-field $U^3$ inverse theorem cited in [orbit moments §5](orbit-moments.md). Given $\tau>0$ and positive requirements $\delta(k)$, any $g:Z\to[-1/2,1/2]$ admits
$$
            g=m+v+h,\qquad
            m=\mathbb E(g\mid Q_1,\dots,Q_k),\qquad
            \mathbb E|v|\le\tau,\qquad \|h\|_{U^3}\le\delta(k),      \tag{3}
$$
where the $Q_i$ are quadratic, $|v|,|h|\le1$ and $k$ has a bound depending only on the requirements and $p$. Start with no readings. At a given partition with $k$ readings refine by adding quadratics until the residual has $U^3$ norm at most $\delta(k)$, keeping the threshold fixed during this refinement. At each addition the mean square of the projection increases by a positive amount bounded below in terms of $p,\delta(k)$ by the inverse theorem. If the total gain of this refinement exceeds $\tau^2$, start again at the finer partition. This can happen at most $1/\tau^2$ times. Otherwise take $m$ the old projection, $v$ the change and $h$ the final residual. Orthogonality gives (3). There are boundedly many possible complexities by the finite recursion. Only the **coarse** readings will enter the common translation equations.

## 4. Parameter order and the good points

Use $s,e(P),Z$ and the word and action conventions of [orbit moments §§1,3](orbit-moments.md). Suppose for a positive density of points $P$ there are degree-three maps $F_P:Z\to\mathbb F_p^s$ and indicator weights $W_P$ for which
$$
            g_P(k)=e(P+k)W_P(F_P(k)),\qquad \mathbb E g_P\ge\eta>0 .
$$
Indicators suffice by linearity. Choose the action samplers at excess $\eta/4$, with $N$ word pairs. Choose (1) at $D=2(p-1)sN$ and $\zeta=\eta/4$, giving $\gamma$. Set $\tau=\eta\gamma/128$.

Apply (3) to each $g_P$, requiring $\delta(k)$ small enough in (2) at $d=3$, $\lambda_k=\eta\gamma/(64p^k)$ and failure probability $\beta=1/16$. This does not depend on the eventual sample rank or on the exponent $C$. Denote the common bound on $k$ by $K$. Choose $C$ so large that for large $r$
$$
           (p-1)N(K(r+2)+3s)-Cr\le-r .                            \tag{4}
$$
Now choose sufficiently large fixed $r$ divisible by four. For each of these points a uniform linear $T:\mathbb F_p^r\to Z$ has probability at least $3/4$ of satisfying all the following, each with at most $p^{-Cr}$ exceptional offsets $t$:
$$
 \begin{split}
 \|h_P(t+T\cdot)\|_{U^3}&\le\lambda_k,\\
 \mathbb E_a |v_P(t+Ta)|&\le2\tau,\\
 \mathbb E_a m_P(t+Ta)&\ge 3\eta/4 .
 \end{split}                                                       \tag{5}
$$
Use (2) and the bounded-function sampler twice, recalling $\mathbb E m_P=\mathbb E g_P$. All the functions were selected before sampling $T$.

Take a uniform independent offset $t_0$. For fixed successful $T$ and uniform $t_0$, the set
$$
             A_P=\{a:m_P(t_0+Ta)\ge\eta/2\}
$$
has density at least $\eta/2$ with probability at least $1-p^{-Cr}$ by (5) and $m_P\le1/2$. Moreover with probability at least $(1-p^{-Cr})\eta/2-\zeta$, zero is a root satisfying (1) **and belongs to $A_P$**. To see this, first draw an independent uniform $a_0$, then replace $t_0$ by $t_0+Ta_0$. This translates the set by $-a_0$, preserves the offset law and transports every polynomial test of degree at most $D$.

By averaging fix a common $T,t_0$ working on a positive fraction of the points, including the root condition and (5) as bounds on exceptional sets. Keep a positive-density set $E_0$ on which the two sets of sample points
$$
                A=A_P,\qquad B=\{a: W_P(F_P(t_0+Ta))=1\}
$$
are identical across points. The two sets need not equal each other. Their number of possibilities is bounded in terms of $r,p$. In particular zero is a typical root of $A$.

## 5. Selecting the shifts and keeping the root

At $P\in E_0$ allow translations $b$ preserving the values of **every coarse quadratic** at $t_0+Ta$ for all $a$, and preserving $F_P$ at **just** $t_0$. Denote this set by $D_P$. Its definition uses a bounded tuple of polynomial tests of degree at most three. Apply [central words §7](central-words.md) with those tests and discrete tolerance less than one to hit the enlargement $\bigcup_{P\in E_0}(P+D_P)$ simultaneously at all the desired word pairs. This costs a fixed positive probability. Write the slots of a good draw as $P_j+b_j$ with $b_j\in D_{P_j}$.

Draw $t$ uniformly from $\mathcal S=\bigcap_j(D_{P_j}-b_j)$. This set contains zero. Polarization of the coarse quadratics and the polynomial support bound of [orbit moments §4](orbit-moments.md) give
$$
         \Pr(\mathcal S)\ge p^{-(p-1)N(K(r+2)+3s)} .              \tag{6}
$$
Hence, writing $u_j=t_0+b_j+t$, all the estimates (5) at all offsets $u_j$ hold except with probability at most $3N p^{-r}$ by (4). Restrict $t$ further to these successes at cost at most two.

For this $t$ define the common subset
$$
    D_t=\{a:F_{P_j}(u_j+Ta)-F_{P_j}(t_0+Ta)=0
                                         \ \text{for all }j\}.
$$
Each difference is a polynomial of degree at most **two in $a$**. Zero belongs to $D_t$ by the choice of $\mathcal S$. Its indicator is a polynomial of degree at most $D$ over $\mathbb F_p$. By (1),
$$
                          \Pr_a(A\cap D_t)\ge\gamma.               \tag{7}
$$
Crucially $D$ does not count the coarse readings. Their values were preserved by (6).

## 6. The common distribution

On $A\cap D_t$ each $m_{P_j}(u_j+Ta)$ equals its original sample value and is at least $\eta/2$. The indicator of $A\cap D_t$ is a function of $k$ coarse quadratics at slot $j$, multiplied by the indicators of the $sN$ zero differences. Its correlation with $h_{P_j}(u_j+T\cdot)$ is bounded by $p^k\lambda_k$. Indeed expand the function on the $k$-dimensional target into additive characters with total absolute coefficient at most $p^k$. Each zero indicator expands with total absolute coefficient one. Every product phase is quadratic and correlation is bounded by the $U^3$ norm by three applications of Cauchy–Schwarz. This expansion uses the individual $k$ of the slot, not the upper bound $K$. The $v$ error is at most $2\tau$ by (5). Thus for every slot
$$
 \begin{aligned}
 \mathbb E_a 1_{A\cap D_t}(a)1_B(a)\, e(P_j+u_j+Ta)
   &=\mathbb E_a 1_{A\cap D_t}(a)\,g_{P_j}(u_j+Ta)\\
   &\ge (\eta/2)\Pr_a(A\cap D_t)-2\tau-p^k\lambda_k\\
   &\ge (\eta/4)\Pr_a(A\cap D_t).
 \end{aligned}                                                     \tag{8}
$$
Here $1_B$ is common by the definition of $D_t$ and the freezing in §4. It has not been used as a quadratic test on the residual. In particular $A\cap D_t\cap B$ is nonempty. Draw $a$ uniformly from this last set. The mean in (8) after normalization is at least $\eta/4$.

Use the common translation $t_0+t+Ta$ in the starting box at every slot. Although the law of $a$ depends on $t$, this translation law is dominated by $2p^r$ times the reciprocal of (6) times uniform on $Z$: sum over all possible $a$ and bound its conditional probability by one. This is a fixed loss. The argument of [orbit cap §7](orbit-cap.md) now gives the contradiction. In particular the sampler failure probability was paid **before** choosing $a$, while the loss $p^r$ enters only in the unrestricted score bound. This proves the cubic assertion.


## 7. Consequence and tests

[PROOF mod LIT] For $p\ge5$ at saturation, the conclusion implies $\mathbb E_P\|k\mapsto e(P+k)\|_{U^4(Z)}=o(1)$ by [Tao–Ziegler, Theorem 1.9](https://arxiv.org/pdf/0810.5527#page=4) at $d=4$. The ordinary phase description follows by taking the symmetric third derivative of a cubic phase, removing the polynomial given by one sixth of its diagonal and proceeding in the same way at degree two. For $p=3$ we have only tested ordinary cubic phases so far. The proof of the relative statement used only the inverse theorem at $d=3$.

[DATA] [Checker](check_orbit_cubics.py), seed 11571027, checked 300 successive increment restrictions, of which 297 strictly increased the normalized cube average. On 120 finite restricted monomial systems it identified 259 individually isolatable rows. In 300 shifted systems over $\mathbb F_3$ it checked all 1,422 permitted shifts by quadratic interpolation on the sample plane. There were 973 nonconstant differences. The checks do not certify the inverse theorem or the asymptotic parameter recursion.

## 8. The nonclassical case at three

[PROOF mod LIT] In fact the $U^4$ conclusion of §7 holds also at $p=3$. The point is that our tests permit a function of **several** ordinary cubics, not only one ordinary phase. Here is a direct conversion.

Let $\phi:Z\to\mathbb R/\mathbb Z$ have all fourth additive differences zero. Subtract its constant. For $D=\Delta_h$ we have $3D+3D^2+D^3=0$ since translation by $3h$ is trivial. Applying $D$ twice to this identity on $\phi$ gives $3D^3\phi=0$, then applying it once gives $3D^2\phi=0$. Hence $3D\phi=-D^3\phi$ is constant as a function of the starting point. Thus $3\phi=\ell/3$ for an ordinary linear form $\ell:Z\to\mathbb F_3$. The lift $\widetilde\ell/9$ using representatives $0,1,2$ has degree at most three. On the cyclic group of order three the second difference with unit increment of the integer representative is divisible by three, and $D^4=-3D^2-3D^3$ for that increment. All other differences factor through that unit difference. Subtracting the lift leaves $q/3$ for an $\mathbb F_3$-valued polynomial $q$ of degree at most three. Indeed a reduced polynomial in coordinates with each exponent at most two and total degree greater than three would have a nonzero iterated difference of that top degree: differentiate in the multiplicities of a top monomial, whose factorial factors are units.

Consequently any phase of additive degree at most three is, up to a constant, a bounded function of these two ordinary readings. Use the same nonnegative cosine weights as in [orbit cap §8](orbit-cap.md) on the joint readings. [Tao–Ziegler, Theorem 1.11 and Conjecture 1.10](https://arxiv.org/pdf/1101.1469#page=4) at $s=3$ now gives mean $U^4$ uniformity at saturation. This argument uses no high-characteristic assumption at three.

Without saturation, repeat the conditional expectation refinement of [orbit moments §5](orbit-moments.md) using the $U^4$ inverse theorem and adjoining up to two ordinary readings at each step. This gives a nonpositive model with $o(1)$ mean $U^4$ error at every fixed odd prime. In particular the averaged four-dimensional central cube occupancy is at most $2^{-16}+o(1)$ with independent internal draws, by the four face splittings. At saturation each prescribed occupied/unoccupied pattern has probability $2^{-16}+o(1)$. Again these orbit cubes are not matched squares.
