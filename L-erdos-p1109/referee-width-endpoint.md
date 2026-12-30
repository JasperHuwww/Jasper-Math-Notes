# Sharper atom bounds at the orientation width threshold

Local follow-up to the independent review of [orientation-width.md](orientation-width.md), §§2–3 and 6. This is a new derivation. It has not itself received independent review or formal verification. Sections 1–3 concern the **base** polytope. Section 4 gives a separate improvement after lifting. There is no claim of novelty relative to the literature on limited independence.

## 1. The atom of a fair law with limited independence

Let $B_m$ be the binomial law with parameters $(m,1/2)$ and set
$$
K_{m,a}=\sum_{j=0}^a\binom mj.
$$
Write $\rho_{m,t}$ for the maximum probability of a prescribed word under a law on $m$ bits whose restrictions to at most $t$ bits are uniform. For $0\le t<m$ write $t=2a+e$, $e\in\{0,1\}$, $M=m-e$ and
$$
r=\sqrt{\frac{a}{M-a+1}},\qquad \delta=\frac{2r}{1-r}.
$$
Then
$$
\frac{1-\delta}{2^e K_{M,a}}\le \rho_{m,t}\le\frac{1}{2^e K_{M,a}}. \tag{1}
$$
In particular $\delta=o(1)$ for $t=o(m)$, and $K_{m-1,a}/K_{m,a}=1+O(a/m)$ by comparing the summands. The potential negative lower bound at large $t$ is harmless. Only $t=o(m)$ will be used.

**Finite LP and contact points.** Symmetrize in the match indicators. Conditional on $j$ matches, a fixed pattern requiring $b$ matches and $c$ mismatches has probability $(j)_b(m-j)_c/(m)_{b+c}$, with falling factorials. Hence matching moments through degree $t$ suffices, and necessity follows by expanding the falling factorials of the number of matches. Finite LP duality therefore gives
$$
\rho_{m,t}
=\min\{\mathbb E_{B_m}P:\deg P\le t,\ P(m)\ge1,\ P(j)\ge0\ (0\le j<m)\}. \tag{2}
$$
Indeed the primal has one nonnegative mass for each $j=0,\ldots,m$ and equality constraints for the moments of orders $0,\ldots,t$.

At optimality $P(m)=1$ by rescaling. Choose an extreme point of the minimizing face. The face is compact since each grid value is bounded by the objective divided by its strictly positive binomial weight, and interpolation at any $t+1$ points bounds the coefficients. There must be at least $t$ distinct zeros in $0,\ldots,m-1$. Otherwise a nonzero polynomial of degree at most $t$ vanishing on those zeros and at $m$ allows small perturbations in both directions. Both perturbations would still be feasible and therefore optimal by linearity, contradicting extremality.

These are exactly $t$ simple roots. Each run of consecutive integer roots with a grid point on both sides has even length, by positivity at the two neighboring grid points. Only the initial run starting at $0$ may have odd length. Pair adjacent roots, removing an initial root $0$ if $t$ is odd. With $p$ monic of degree $a$ having the lower member of each pair as its roots, the resulting polynomial is
$$
P(x)=\left(\frac{x}{m}\right)^e\frac{p(x)p(x-1)}{p(m)p(m-1)}.
$$
The denominator is positive. Write $q(y)=p(y+e)$. By $jB_m(j)/m=B_{m-1}(j-1)/2$ for $j\ge1$ in the odd case,
$$
\mathbb E_{B_m}P
=2^{-e}\frac{\mathbb E_{B_M} q(Y)q(Y-1)}{q(M)q(M-1)}. \tag{3}
$$

**One-step translation.** In $L^2(B_M)$ take the polynomials
$$
H_j(y)=[z^j](1+z)^y(1-z)^{M-y}.
$$
Coefficients are defined via formal binomial expansions for every real $y$, including $y=-1$. They have degree at most $j$ and are orthogonal with squared norms $\binom Mj$ by taking the expectation of the product of two generating functions, which gives $(1+zw)^M$. In particular $H_0,\ldots,H_a$ span the relevant polynomial space. On the count grid $|H_j(y)|\le\binom Mj$ by coefficientwise triangle inequality. Thus $|q(y)|^2\le K_{M,a}\|q\|_2^2$ on the grid, bounding the denominator of (3).

Translation $Tq(y)=q(y-1)$ multiplies the generating function by $(1-z)/(1+z)$, so
$$
(T-I)H_j=2\sum_{d=1}^j(-1)^d H_{j-d}.
$$
In the orthonormal basis the term at distance $d$ has coefficients of absolute value $2\sqrt{\binom M{j-d}/\binom Mj}\le 2r^d$. For each fixed $d$ this is a weighted shift and has norm at most $2r^d$, since its nonzero images are orthogonal. Summation gives $\|T-I\|\le\delta$, hence $\langle q,Tq\rangle\ge(1-\delta)\|q\|_2^2$. This proves the lower bound in (1) when $\delta<1$. Otherwise use nonnegativity.

For the upper bound take the feasible polynomial
$$
P(x)=\left(\frac{x}{m}\right)^e
\left(\frac{\sum_{j=0}^a H_j(x-e)}{K_{M,a}}\right)^2 .
$$
It equals $1$ at $m$ since $H_j(M)=\binom Mj$, and its expectation is $1/(2^e K_{M,a})$ by orthogonality using the same change of variables. This proves (1).

## 2. Consequences for the base polytope

Let $m=\pi((\log N)^k)-1$ and $t=\lfloor c\log N/\log\log N\rfloor$ with fixed $k>1$ and $c>0$. In the deterministic model the singleton mixture from §2 of the width manuscript gives
$$
\operatorname{opt}(P_{h,t})\ \ge\ |V|\rho_{m,t}/h,
$$
since a maximizing law exists and can be extended by independent fair bits. In the model of independent labels, $|V|\gg N$ with probability tending to one. The upper bound from §3 of that manuscript follows from the bounded square score of degree $2a$, so (1) gives with high probability
$$
\frac{c_0 N}{h K_{m,a}}\le\operatorname{opt}(P_{h,t})\le C_0\left(\frac{N}{K_{m,a}}+(\log N)^{3k}\right)
$$
for absolute positive constants $c_0,C_0$. Consequently for $2\le h\le(\log N)^{O(1)}$ the random base objective is polylogarithmic with high probability exactly when $N/K_{m,a}$ is polylogarithmic. An unrestricted $h=N^{o(1)}$ may lose too much for the converse at criticality.

The atom law can also replace the seed in (4) of [lsplus-orientations.md](lsplus-orientations.md). Apply the law to all $m$ required bits and marginalize to the free ones. The full prescribed word is an event of mass $\rho_{m,t}$ on which all remaining required bits agree, independent of any outside bits. Its complement gives the residual law, for reserve $J=1/\rho_{m,t}$. This observation **does not** reduce the active Gram diagonal, whose bound still includes $K_{m,t}$.

## 3. Elementary endpoint ranges

Take $c=2/(k-1)$, $L=\log N$ and $y=L^k$. Define
$$
A=\frac{\log 2}{2}+\frac{\log 3}{3}+\frac{\log 5}{5}-\frac{\log 30}{30}
=0.921292\ldots,\qquad A'=6A/5.
$$
At this value of $c$ the random model upper bound of §6 in the width manuscript extends to
$$
k\ge\frac{\mathrm e A}{\mathrm e A-1}=1.664747\ldots
$$
for every $h\ge1$ and even after lifting, by nesting. For $1< k<\mathrm e A'/(\mathrm e A'-1)=1.498703\ldots$ and $\log h=o(L/\log L)$ the **base** objective is superpolylogarithmic with high probability in the model and deterministically on the integer set $W$.

Here is an elementary prime count giving the constants. Write $F(x)=\log(\lfloor x\rfloor!)$, $\psi(x)=\sum_{p^j\le x,\,j\ge1}\log p$, and
$$
S(x)=F(x)-F(x/2)-F(x/3)-F(x/5)+F(x/30).
$$
Integral comparison gives $S(x)=Ax+O(\log(2x))$ for $x\ge1$. Expanding factorials over prime powers shows that $S$ weights $\log p$ at $p^j$ by $f(x/p^j)$, where
$$
f(u)=\lfloor u\rfloor-\lfloor u/2\rfloor-\lfloor u/3\rfloor-\lfloor u/5\rfloor+\lfloor u/30\rfloor .
$$
This has period 30 and equals one when $\lfloor u\rfloor$ modulo 30 is in $\{1,2,3,4,5,7,8,9,11,13,14,17,19,23,29\}$ and zero otherwise. Thus $S(x)\le\psi(x)\le S(x)+\psi(x/6)$, whence
$$
Ax-O(\log(2x))\le\psi(x)\le A'x+O(\log^2(2x)).
$$
The higher powers contribute at most $\sqrt x\log x$. For $\theta(x)=\sum_{p\le x}\log p$ use
$$
\pi(x)=\frac{\theta(x)}{\log x}+\int_2^x\frac{\theta(u)}{u\log^2 u}\,du.
$$
The error from the higher powers is $O(\sqrt x)$, and integrating the linear term once by parts gives
$$
\frac{A x}{\log x}\left(1+\frac{1}{\log x}-O(\log^{-2}x)\right)
\le\pi(x)\le
\frac{A' x}{\log x}\left(1+\frac{1}{\log x}+O(\log^{-2}x)\right).
$$

For $a=L/((k-1)\log L)+O(1)$, elementary factorial bounds give
$$
\log K_{m,a}=a(\log(m/a)+1)+O(\log(2a)+a^2/m),
$$
using $\binom ma\le K_{m,a}\le(a+1)\binom ma$ when $a<m/2$. The error and the rounding loss $O(\log L)$ are $o(a/\log L)$ for each fixed $k>1$. Substituting the lower prime count yields
$$
\log K_{m,a}-L\ge a\left(1+\log\!\left(\frac{A(k-1)}{k}\right)
+\frac{1}{k\log L}+o(1/\log L)\right).
$$
The analogous upper bound uses $A'$. The positive second term of the prime count covers equality at $\mathrm e A/(\mathrm e A-1)$. In the lower range of $k$ the upper estimate gives $N/K_{m,a}\ge\exp(\Omega(L/\log L))$, proving the claimed lower bound by (1).

More generally, **conditional on the stronger input** $\pi(x)=x/\log x+x/\log^2 x+o(x/\log^2 x)$, exactly the same substitution with both constants replaced by one gives the split at $k=\mathrm e/(\mathrm e-1)$, with equality on the polylogarithmic side and the same restriction on $h$ for the superpolylogarithmic side. The elementary argument above does not require that input.

## 4. A larger parameter range after lifting

The atom estimate improves the reserve for the two normalized columns of Theorem O. To obtain an improved exponent, one must also balance the cost of the retained Gram supports against the new tail reserve.

Fix $k>1$, $t=\lfloor c\log N/\log\log N\rfloor$ with fixed $c>0$, $h=N^{\delta+o(1)}\ge2$ with $\delta\ge0$, and $r\le\lfloor\log N\rfloor$. Define
$$
\alpha=c(k-1),\qquad g=\max(\alpha,\delta+\alpha/2),\qquad
\beta=\frac12-\frac g2-\frac\alpha4 .
$$
For $\beta>0$ the same lifted objective as in Theorem O satisfies
$$
\max_{(x,z)\in N_+^r(P_{h,t})}\sum_i x_i\ \ge\
\begin{cases}
N^{\min(2/5,\beta)-o(1)} & \text{on the integers},\\
N^{\beta-o(1)} & \text{in the independent hash model with high probability}.
\end{cases} \tag{4}
$$
In particular the integer exponent $2/5$ survives for $\alpha\le2/15$ and $\delta+\alpha\le1/5$. For $h=N^{o(1)}$ the model objective is still polynomial at $\alpha<2/3$. These are lower bounds for the relaxation. They do not locate the sharp lifted threshold.

**Proof.** Use the notation of [Theorem O](lsplus-orientations.md), replacing $J_0$ by the real number $J=1/\rho_{m,t}$. There is no need for a power of two. At any current pins use the law of §2 on the remaining required bits with auxiliary bits completing the prescribed word. The full prescribed event of mass $1/J$ pins all of these bits, and other free bits remain independent fair. Its complement gives the test vector $w_i$ of Theorem O, whose formula (4) now holds with $J$. The selected and excluded branch identities of that paper only require this decomposition and a legal component with marginal $1/J$. All mass and box arguments therefore remain valid.

Put
$$
G=\max(K_{m,t},hJ),\qquad H=\sqrt{NJ/G},\qquad
X_0=\begin{cases}N^{3/5}&\text{integers},\\\sqrt N&\text{model},\end{cases}
\qquad X=\max(X_0,\sqrt{NJG}).
$$
Here $J=N^{\alpha/2+o(1)}$ by (1) and $G=N^{g+o(1)}$. Thus $1\le H\le\sqrt N$ for large $N$ since $\beta>0$, and
$$
HG=JN/H=\sqrt{NJG}\le X. \tag{5}
$$
For every $q\le H$ we need simultaneous bounds
$$
A_q(i)\le C_N X_0/q,\qquad T_q\le C_N N/(qH),\qquad C_N=N^{o(1)}. \tag{6}
$$
For the integer case the variance proof in [Theorem II](lsplus-transfer.md), §3, gives the first up to $q=N^{2/5}$ on the same retained vertex set. For larger $q$ each witness is one of at most $2N/q^2$ other vertices, with $N^{o(1)}$ choices of support by the divisor bound on $|i-j|(i+j)$. Thus $A_q(i)\le1+N^{o(1)}N/q^2\le N^{o(1)}N^{3/5}/q$. The second bound is (5) in [the finite lift](lsplus-fibres.md). As in Theorem II an arbitrarily small fixed power loss can be taken to zero at the end.

For the model the original proof at cutoff $\sqrt N$ already supplies the first bound of (6), since $A_q$ counts all supports independently of the cutoff. For the second, count equality extensions $qe>H$ per row and state. As in §4 of the finite lift, truncate each pair separately when $R_{ij}>N^4$, before any concentration argument. Conditional on $V,h(i)$ the counts over $j\ne i$ are independent, each at most $\max_{n\le N^4}\tau(n)=N^{o(1)}$, with sum of means
$$
\ll \frac{N}{q^2}\sum_{e>H/q} e^{-2}\ll \frac{N}{qH}.
$$
The same exponential chord bound and union bound over $i,q$ cost an additional $N^{o(1)}$ times $\log N$, absorbed since $N/(qH)\ge1$. Intersect with the high probability event of no truncation and the first bound of (6).

Finally (5) and (6) give $hJ,K_{m,t}\le X/q$ and $A_q(i),JT_q\le C_N X/q$. Thus the choice $L(q)=C_N' X/q$ in Theorem O dominates all its required terms, including the factor $2^t=N^{o(1)}$ on oversize test extensions. In the other test branch the weight ratio $D_{r-1}(k)/D_{r-1}(q)\le q/k$ for $q\mid k$ uses only that $L$ is proportional to $1/q$. This also survives the altered cutoff. The chain estimate and initial pinning now give the objective $N^{1-o(1)}/X$, proving (4).
