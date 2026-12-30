# Separating blocks of prime squares and subpolynomial cardinalities

> **Update, rows 340–344.** [The sequential prime argument](sequential-prime-lifts.md) improves the coefficient of $1/\ell$ by an unspecified positive absolute amount. This excludes the earlier first-correction saturation hypothesis. See [the new handoff](HANDOFF-sequential-codex.md) for the scope of the conditional results and the checks.

Local proof draft. We extend [row 339](growing-rank-gap.md) by replacing the short-block observation argument with a deterministic volume comparison. This avoids a second reoptimization, and makes the argument uniform when the entropy is a vanishing fraction of $\log N$. The one simultaneous graph reoptimization is still needed. The starting ingredients are [the information cost with linear error](power-freiman-information.md), the [growing-band lift and quotient construction](growing-rank-gap.md), and [balanced leverage on a sublist](local-rank-amplification.md).

## 1. Statement

Let $A\subseteq[1,N]$ occupy at most half the classes modulo every odd prime square, write $M=|A|\ge1$, and count ordered additive quadruples by $E(A)$. Set
$$
 L=\log(2N),\qquad \ell=\log L,\quad n=L/\ell,\quad \Delta=L/\ell^2,\quad
 a=\tfrac12\log(3\sqrt3/4).
$$
Fix $0<s\le1/2$ and $\gamma\ge0$ such that
$$
 2\gamma+3s<2.
$$
Write $D_s=\ell^s$ for $s<1/2$ and $D_{1/2}=\sqrt{\ell\log\ell}$. Then for all sufficiently large $N$ there is the uniform bound
$$
 \boxed{\quad \log M\ge \tfrac12 L\ell^{-\gamma}
    \quad\Longrightarrow\quad
 E(A)\le M^{3-a/\ell-c_{s,\gamma}D_s/\ell^2},\qquad c_{s,\gamma}>0.\quad} \tag{1}
$$
The coefficient is independent of the particular set. Sections 7–8 give explicit admissible values. In particular the full order $\sqrt{\log\ell}/\ell^{3/2}$ after the $a/\ell$ saving holds at every fixed $\gamma<1/4$. With a smaller power improvement the range includes every fixed $\gamma<1$. This still requires cardinalities much greater than polylogarithmic ones.

Use $F_A(\beta)$ of [the growing-band note](growing-rank-gap.md), the log maximum of the additive energy on $f=\mu^{(3-\beta)/4}$ for a probability $\mu$ on $A$. We prove that for **every** sequence with
$$
 b=\ell^{s+o(1)},\qquad b=o(D_s),\qquad
 \beta=\frac a\ell+\frac{ab}{\ell^2},\qquad
 \boxed{\quad F_A(\beta)=o\big(\ell^{-\gamma}ab\Delta\big).\quad} \tag{2}
$$
The bound in (2) has no size hypothesis. To deduce (1), a counterexample sequence for every positive coefficient would give
$$
 \log(E(A)/M^3)\ge-(a/\ell+r_N)\log M,\qquad
 0\le r_N=o(D_s/\ell^2).
$$
Choose $b=\sqrt{D_s\max(D_s/\log\ell,r_N\ell^2)}$. This meets (2) and $r_N\ell^2=o(b)$. The uniform test gives $F_A(\beta)\ge(1-o(1))ab(\log M)/\ell^2$, contradicting (2).

## 2. A smaller entropy and a larger list

Suppose (2) fails along a sequence, with $F_A(\beta)\ge\xi \ell^{-\gamma}ab\Delta$ for a fixed $\xi>0$. Choose a small $\epsilon>0$ such that
$$
 v=s+\gamma+3\epsilon<2-2s-\gamma.
$$
Use $C=\ell^v$ and primes $p\in(CL,2CL]$ where the positive support of an optimizer on $A$ at $\beta$ is nonconstant modulo $p$. As in [row 338, (3)](growing-rank-gap.md), the log optimum is zero at $a/\ell$, so the optimizing entropy at $\beta$ is at least $\xi L\ell^{-\gamma}$. The prime divisors of one nonzero difference omit at most $O(n)$ primes, hence the retained list $\mathcal P$ has size $(1+o(1))Cn$.

We record the changes to the lift calculation of [§2 there](growing-rank-gap.md). We still have $\log p=\ell+O(\log\ell)$, $b\gg\log\ell$ and $b=o(\ell)$. Its comparison deficit is $O(b/\ell)$, and applying [radius propagation](sharp-slicing-radius.md) with $u'=\ell/b$ gives $\log u'=(1-s+o(1))\log\ell$. For centred cyclic lifts $Y_p=[a_p X-c_p]_{p^2}$ with $a_p$ a unit, the [cyclic moment argument](common-vertex-rate.md) thus gives
$$
 \Pr(|Y_p|\ge t p^2/4)\le\ell^{-(1-s)t^2+o(1)}
$$
for fixed $t>0$. Use a fixed mesh $1/J_0$ in the quartet defect estimate, choosing $J_0$ large enough that
$$
 v+\gamma+1-s<3(1-s)(1-1/J_0)^2 .
$$
This is possible precisely because $v<2-2s-\gamma$. The four marginal indicators to the power $(3-\beta)/4$ bound the probability of nonzero defect at $p$ by $\ell^{-3(1-s)(1-1/J_0)^2+o(1)}$. Thus the entire defect entropy is
$$
 O(Cn)\ell^{-3(1-s)(1-1/J_0)^2+o(1)}
       =o(\ell^{-\gamma} b\Delta).
$$
Passing to the graph of all these lifts with the original integer coordinate costs at most this much in log optimum by Fourier positivity. Reoptimize on the graph as in [row 338, §2](growing-rank-gap.md), with positive support $B$, entropy $H$ and log optimum $F_B$. Then
$$
 H\ge (\xi-o(1))L\ell^{-\gamma}. \tag{3}
$$
All subsequent additive equations and coordinates refer to this graph. In particular $X$ is injective on $B$, and the $Y_p$ are exact additive functions there.

## 3. Comparing volumes at the actual entropy

Write $V_0$ for the span of the $Y_p$ modulo constants, $d=\dim V_0$, and use the standard deviation metric under the graph optimizer. Let $\Lambda_0$ be the saturated lattice of integer additive coordinates in $V_0$. Set $U=4C^2 L^2$, so $\log U=2\ell+O(\log\ell)$ and $\|Y_p\|\le U$. The full list separates $B$ by CRT and each coordinate takes at most $U$ values. Thus $H/\log U\le d\le|\mathcal P|$ and $\log d\sim\ell$. By [the linear error bound, (13)](power-freiman-information.md),
$$
 (2a-O(\beta))d\le\beta H-F_B\le\beta H,
 \qquad
 H\ge(2\ell-2b-O(1))d .
$$
The latter uses $2a/\beta=2\ell/(1+b/\ell)\ge2\ell-2b$. Hence
$$
 d\asymp H/\ell,\qquad d\gg_\xi n\ell^{-\gamma},\qquad
 0\le d\log U-H\le (2+o(1))bd. \tag{4}
$$
All uses of $o(1)$ allow the fixed parameters $s,\gamma,\epsilon,\xi$.

Every separating sublattice of rank $j=O(d)$ in the full additive lattice has log covolume at least $H-O(d)$ by [the dual lattice comparison](lift-tensor-ranks.md). Here the integer length floor from [Freiman information, §4](freiman-information.md) is $L^{2-o(1)}$ and its square dominates $d$. In particular
$$
 H-O(d)\le\log\operatorname{covol}(\Lambda_0)\le d\log U .
$$
As in [the growing-band proof, §3](growing-rank-gap.md), $X\in V_0$. Otherwise divide its class by $\prod_{p\in\mathcal P}p^2$ in the quotient by $\Lambda_0$ and adjoin the resulting vector. This gives a separating lattice of log covolume at most $d\log U+L-(2+o(1))CL$, a contradiction.

Choose
$$
 k=\left\lceil\frac{256 b}{\epsilon\log\ell}\right\rceil+1,\qquad
 B_* = L^{2-1/(10k)} .
$$
We have $k b/\ell=o(1)$ including $s=1/2$ by $b=o(D_s)$, and $k\log\ell=o(\ell)$. Minimize $\log\operatorname{covol}(D)-(\operatorname{rank}D)\log B_*$ among saturated sublattices of $\Lambda_0$. For any such $D$ of rank $j$, completion by $d-j$ lifts and (4) give
$$
 \log\operatorname{covol}(D)\ge j\log U-(2+o(1))bd .
$$
Thus the minimizer has rank $O(kbd/\ell)=o(d)$ and log covolume at most $o(H)$. Its span $V_*$ does not contain $X$. The quotient, tensor length and divisibility comparison as in [row 338, §3](growing-rank-gap.md) now give
$$
 \dim\operatorname{span}\{\bar Y_p^{\otimes k}:p\in\mathcal P\}=O(kn) \tag{5}
$$
in the orthogonal quotient by $V_*$. Indeed the tensor length lower bound is $B_*^k$, and $\log(|\mathcal P|+1)\le\ell+O(\log\ell)$, giving the same $(1.4-o(1))r\ell\le kL$ after omitting at most one basis power. The scale of this upper bound still uses $n$, while the removed dimension is $o(d)$.

## 4. A deterministic block estimate

Let $E$ contain $V_*$ and the first $\lfloor0.01d\rfloor$ eigenvectors of $\sum_p y_p y_p^\top$ on $V_0$, with $y_p=Y_p/U$, taking the span of their union. Thus $\dim E\le0.02d$ eventually. Write $P$ for projection off $E$ and $z_p=Py_p$. The frame bound for $z_p$ is $O(|\mathcal P|/d)\ll_\xi\ell^{v+\gamma}$ by the trace. Put
$$
 \theta=\ell^{-\gamma-\epsilon},\qquad \tau=e^{-8b},
 \qquad K=\lceil e^{30b}\rceil=o(n).
$$
We claim that after deleting at most $n$ indices, every sublist of size $j\le K$ of the $z_p$ has at least $\lceil\theta j\rceil$ singular values at least $\tau$.

Greedily choose disjoint offending blocks until none are left or the total number $m'$ of chosen columns reaches $n$. In the second case $n\le m'\le n+K$. Enlarge $E$ by the left singular directions at singular values at least $\tau$ on each chosen block. The enlarged subspace $E'$ has dimension
$$
 q\le0.02d+\theta m'\le0.03d
$$
eventually by (4). The sum of squared distances to $E'$ of the selected $y_p$ is at most $m'\tau^2$, by truncating the singular value decomposition in each block. This estimate sums squared errors and never multiplies an individual error by the maximal block size.

The $m'$ selected prime squares already have product exceeding $N$. The corresponding $Y_p$ separate $B$ even if none of the other lifts is used. Take a basis of their real span from this list, of size $r$. Its integer span is a separating lattice. Thus
$$
 r\log U\ge H-O(d),\qquad (1-o(1))d\le r\le d .
$$
Let $T$ be the matrix of the corresponding $r$ normalized columns $y_p$. Its projection onto $E'$ has rank at most $q$. Hence the bottom $r-q$ squared singular values of $T$ sum to at most $m'\tau^2$. For instance the kernel of the projected matrix contains an $(r-q)$-dimensional subspace, where the squared Hilbert-Schmidt norm of $T$ is at most this amount. All the squared singular values together sum to at most $r$. By arithmetic-geometric means, the product of the singular values satisfies
$$
 \prod_{i=1}^{r}\sigma_i(T)
 \le (r/q)^{q/2}
       \left(\frac{m'\tau^2}{r-q}\right)^{(r-q)/2}
 \le \exp\big(-8b(r-q)+O(d\log\ell)\big).
$$
Use one for the first factor if $q=0$. The last bound uses $m'/d\ll_\xi\ell^\gamma$. Returning to the original basis gives
$$
 H-O(d)\le \log\operatorname{covol}(\text{basis lattice})
 \le r\log U-8b(r-q)+O(d\log\ell)
 \le d\log U-7bd
$$
eventually. This contradicts (4). Thus the greedy procedure ends before reaching $n$. No conditional observation channel or additional choice of optimizer was used in this block argument.

## 5. Amplifying a vanishing fraction

On the surviving list, $M'=(1+o(1))Cn$, by the singleton case $\tau\le\|z_p\|\le1$. The unit vectors $u_p=z_p/\|z_p\|$ have frame bound $\mathcal B\le e^{17b}$ by §4, since $\log\ell=o(b)$. Every sublist of size $j\le K$ still has at least $\lceil\theta j\rceil$ singular values at least $\tau$ by diagonal scaling. We give the moving cutoffs for the balancing argument of [local rank amplification, §5](local-rank-amplification.md) because $\theta\to0$.

Suppose the rank of the $u_p^{\otimes k}$ is below $M'\ell^{-\gamma-2\epsilon}$. Take a nonempty sublist of minimum rank divided by size and of shortest length among ties. As in that note, scale its tensor columns with positive weights $w_p$ of maximum one so the orthogonal projection onto their row space has constant diagonal $\alpha<\ell^{-\gamma-2\epsilon}$. This follows by minimizing the log determinant in the column span, where the minimum exists by the greedy basis argument. Choose $i$ attaining $w_i=1$. Put
$$
 t_l=\ell^{-\epsilon l/8},\quad
 S_l=\{p:w_p^{1/(k-1)}|\langle u_i,u_p\rangle|\ge t_l\},
 \quad m_l=|S_l|,\qquad J=\lceil 40b/(\epsilon\log\ell)\rceil .
$$
For $0\le l\le J$ we have $1\le m_l\le\mathcal B/t_l^2\le\exp(27b+o(b))\le K$ eventually. Contract the last $k-1$ slots with $u_i^{\otimes(k-1)}$. The restriction of the resulting column matrix to $S_l$ has at least $\lceil\theta m_l\rceil$ singular values at least $\tau t_l^{k-1}$. On the transpose image of the corresponding left singular subspace under the **full** contracted matrix, every unit vector has norm outside $S_{l+1}$ at most
$$
 \sqrt{\mathcal B}\,\tau^{-1}(t_{l+1}/t_l)^{k-1}
       \le \exp((8.5+8-32)b)=o(1).
$$
This image lies in the balanced row space. Summing the squared norm inside $S_{l+1}$ over its orthonormal basis therefore gives
$$
 (\theta/2)m_l\le\alpha m_{l+1}.
$$
Iteration gives $m_J\ge(\ell^\epsilon/2)^J=\exp(40b+o(b))$ or larger, impossible.

Consequently the tensor span has rank at least $(1+o(1))n\ell^{v-\gamma-2\epsilon}=(1+o(1))n\ell^{s+\epsilon}$. It comes by projection and rescaling from (5), which costs only $O(kn)=n\ell^{s+o(1)}$. This contradiction proves (2) and (1).

## 6. Range and dependencies

The tradeoff has two independent losses. First, the total entropy of the wrap vector costs $Cn\,\ell^{-3(1-s)+o(1)}$ with an arbitrarily small fixed loss in the exponent. The available log energy can be as small as $n\ell^{s-1-\gamma+o(1)}$. Second, balancing loses a factor $\ell^{\gamma+o(1)}$ in the number of columns because the local fraction is of order $d/n$ up to small powers. The rank comparison still needs more than $kn$ powers. The inequalities $s+\gamma<v<2-2s-\gamma$ express both requirements. The restriction $s\le1/2$ comes separately from $kb/\ell=o(1)$ in the quotient. None of these comparisons asserts sharpness.

As in [row 339](growing-rank-gap.md), no three-prime size input is used for (1). The argument uses the one-prime local law, the joint entropy cost and the lifted graph. It controls energy, not the size of an arbitrary low-energy set. In particular for a Sidon set, $E(A)=2M^2-M$, far below the right side of (1) in this range. A separate argument would be needed for such sets.


## 7. A positive multiple of the endpoint scale

We now retain the determinant of the removed lattice in the block estimate and use the frame bound **before normalization** for the leakage. Both changes matter for the constants. Define
$$
 c_\gamma=\sqrt{3(1-4\gamma)/32}\qquad(0\le\gamma<1/4).
$$
For $s=1/2$, (2) also holds with
$$
 b=c\sqrt{\ell\log\ell},\qquad 0<c<c_\gamma . \tag{6}
$$
In the range $s<1/2$ of §1, (2) holds for every $b=c\ell^s$ with fixed $c>0$, directly by §§2–5 since $kb/\ell=o(1)$ there. Here and below (2) refers to the bound on $F_A$, with its original scale conditions replaced as stated.

Choose fixed constants $T>2$, $0<\chi<3/2$, $x>0$, $K_1>0$, $\delta>0$ such that
$$
 2x<1/2-2\gamma-3\delta,\qquad K_1 x>T,\qquad
 2 K_1 c^2<\chi. \tag{7}
$$
They exist by taking $x$ just below $1/4-\gamma$, $T$ near 2 and $\chi$ near $3/2$, since $c^2<3(1/4-\gamma)/8$. Use
$$
 v=1-\gamma-\delta,\qquad k=\lceil K_1 b/\log\ell\rceil+1,
 \qquad B_*=L^{2-\chi/k}.
$$
The only constraint on $v$ for §2 is $v<1-\gamma$ in this case. Thus §§2–3 through (4) still hold under a supposed violation. In particular $b=o(\ell)$, $\log\ell=o(b)$, and $kb/\ell\to K_1 c^2$.

### 7.1. Quotient and volume of a separating list

Use the minimizer $D$ of §3 with this $B_*$ and put $j=\operatorname{rank}D$. Since its objective is at most that of the zero lattice,
$$
 \log\operatorname{covol}(D)\le j\log B_*
 \le j\log U-(\chi/(K_1c^2)+o(1))bj.
$$
Fix $T_0$ with $2<T_0<\min(T,\chi/(K_1c^2))$. Completion by lifts as in §3 gives $j\le(2/T_0+o(1))d$. Hence $\operatorname{span}D$ cannot contain $X$, since then it separates and its log covolume would be at least $H-O(d)=(1-o(1))d\log U$. The same tensor proof gives (5). Indeed after selecting $r_0$ powers independent of the power of $X$ the packing comparison now reads
$$
 (r_0+1)\big((2k-\chi)\ell-\tfrac12\log(r_0+1)\big)
 \le kL+kr_0\log U-2r_0\ell .
$$
Thus $(3/2-\chi-o(1))r_0\ell\le kL$ since $k\log\ell=o(\ell)$.

Choose a fixed $\lambda>0$ so small that $T_0(1-2\lambda)>2$. Use $E$ equal to the sum of $\operatorname{span}D$ and the top $\lfloor\lambda d\rfloor$ spectral directions of the frame in §4. Write $z_p$ for the projections as there, and take
$$
 \theta=\ell^{-\gamma-\delta},\qquad \tau=e^{-Tb}.
$$
For any fixed $K_2>0$ the conclusion of §4 holds through block size $K=\lceil e^{K_2 b}\rceil$. To see this, suppose again that $n\le m'\le n+K$ columns belong to disjoint offending blocks. The enlarged subspace $E'$ contains $\operatorname{span}D$, and its dimension **in excess of** $j$ is
$$
 q\le\lambda d+\theta m'\le 2\lambda d
$$
eventually. The summed squared error is still at most $m'\tau^2$.

Project the selected lifts orthogonally off $\operatorname{span}D$, and take a basis of the projected span from them, of size $r$. Adjoin the corresponding **original** lifts to a lattice basis of $D$. This integer lattice separates, because its real span contains every selected lift, and their moduli have product $>N$. Its volume is exactly the product of the covolume of $D$ and the $r$-volume of the projected basis. In particular $(j+r)\log U\ge H-O(d)$, so $j+r=(1-o(1))d$ and $r>q$ eventually. Apply the singular value comparison of §4 in the quotient to obtain
$$
 \begin{aligned}
 H-O(d)
 &\le \log\operatorname{covol}(D)+r\log U-Tb(r-q)+O(d\log\ell)\\
 &\le d\log U-T_0 b(j+r-q)+O(d\log\ell)\\
 &\le d\log U-(T_0(1-2\lambda)-o(1))bd .
 \end{aligned}
$$
The argument for the error term uses $m'/d\ll_\xi\ell^\gamma$, with $r-q\gg d$. This contradicts (4). In particular the loss in dimension from the minimizer need not be $o(d)$.

### 7.2. Contraction using columns of their original lengths

Keep the surviving $M'=(1+o(1))\ell^v n$ columns. Their norms are between $\tau$ and one. They have frame bound $\mathcal B_z\ll_{\xi,\lambda}\ell^{v+\gamma}$, and their unit normalizations $u_p$ have frame bound $\mathcal B_u\le e^{2Tb+o(b)}$. Suppose their tensor rank is below $M'\ell^{-1/2+\gamma+2\delta}$. Balance on a minimum-ratio sublist **of the columns $z_p^{\otimes k}$** as in §5. Multiply all balancing weights by one common positive number so
$$
 \max_p w_p^{1/(k-1)}\|z_p\|=1
$$
and let $i$ attain this maximum. This does not change the projection, whose diagonal is $\alpha<\ell^{-1/2+\gamma+2\delta}$. Set
$$
 t_l=\ell^{-xl},\quad
 S_l=\{p:w_p^{1/(k-1)}|\langle u_i,z_p\rangle|\ge t_l\},
 \qquad J=\lceil K_3 b/\log\ell\rceil .
$$
Choose $K_3$ so that $K_3(1/2-2\gamma-3\delta-2x)>2T$ and then $K_2>2T+2xK_3$. Since $i\in S_0$ and the quantity in the threshold is at most $|\langle u_i,u_p\rangle|$,
$$
 1\le m_l=|S_l|\le\mathcal B_u/t_l^2
 \le \exp((2T+2xK_3+o(1))b)\le K\qquad(0\le l\le J).
$$
The contracted matrix has columns $z_p w_p\langle u_i,z_p\rangle^{k-1}$. On $S_l$ its good singular values are at least $\tau t_l^{k-1}$ by the local estimate for $z_p$. Outside $S_{l+1}$ its operator norm is at most $\sqrt{\mathcal B_z}t_{l+1}^{k-1}$, since the scalar multiplying $z_p$ is at most $t_{l+1}^{k-1}$ in absolute value. Thus the leakage estimate now costs
$$
 \sqrt{\mathcal B_z}\,\tau^{-1}(t_{l+1}/t_l)^{k-1}
 \le\exp((T-xK_1+o(1))b)=o(1).
$$
As in §5 this forces $\alpha m_{l+1}\ge\theta m_l/2$. Therefore $\log m_J\ge(K_3(1/2-2\gamma-3\delta)+o(1))b$, a contradiction. It follows that the rank is at least $(1+o(1))\ell^{1/2+\delta}n$, contradicting (5). This proves (6).

## 8. Numerical consequences and an entropy consequence

For $0\le\gamma<1/4$, in (1) at $s=1/2$ one can take **any**
$$
 0<c_{1/2,\gamma}<a\sqrt{3(1-4\gamma)/32}.
$$
Indeed, choose $c$ in (6) strictly between $c_{1/2,\gamma}/a$ and $c_\gamma$. The uniform test and $\log M\ge\tfrac12L\ell^{-\gamma}$ absorb the little-oh error in (2). The same proof works with any fixed positive factor in place of $1/2$ in this size condition. As a numerical example, for $\gamma=0$, take
$$
 c=0.3,\quad T=2.02,\quad \chi=1.49,\quad
 x=0.247,\quad K_1=8.2,\quad \delta=0.001,\quad
 T_0=2.01,\quad \lambda=0.001,\quad K_3=2000,\quad K_2=1000.
$$
These satisfy all the strict inequalities, including $T_0 K_1c^2<\chi$. For §2 use $J_0=10000$. Thus $c_{1/2,0}=0.039$ is valid since $a=\tfrac14\log(27/16)>0.13$ (use the first two positive terms of $2\operatorname{arctanh}(11/43)$ for the logarithm).

For the size bound take $\gamma=0$. If $\log M\ge L/2$ and $M\ge N^{7/10} L^4$, the ordinary [three-prime energy alternative](three-prime-energy.md) gives
$$
 11\log M-8\log N-O(\ell)\le\log(E(A)/M^3)
 \le-\left(\frac a\ell+\frac{c_{1/2,0}\sqrt{\log\ell}}{\ell^{3/2}}\right)\log M .
$$
Smaller sets are harmless. Expanding the reciprocal, the $O(1/\ell^2)$ remainder is negligible on the last scale. Writing $c_*=2a$, for any fixed $0<c'<(8a/121)\sqrt{3/32}$ this proves, for all sufficiently large $N$,
$$
 \boxed{\quad\frac{\log M}{\log N}\le
 \frac8{11}-\frac{4c_*}{121\ell}
 -c'\frac{\sqrt{\log\ell}}{\ell^{3/2}}.\quad} \tag{8}
$$
In particular **$c'=0.0025$** works, since $8\cdot0.039/121>0.0025$. The threshold in $N$ is unspecified. This improves the coefficient information in [row 338](growing-rank-gap.md), leaving the leading exponent unchanged.

There is also a uniform consequence for optimizer entropy. Take $b$ as in (6), or $b=c\ell^s$ for $s<1/2$ under §1. For fixed $0<\eta<1$, any optimizer at $0\le\beta'\le a/\ell+(1-\eta)ab/\ell^2$ on any nonempty finite lattice set $T'$ projecting injectively by an additive coordinate into $A$ satisfies
$$
 H(\mu_{\beta'})=o(L\ell^{-\gamma}). \tag{9}
$$
Indeed $F_{T'}(\beta')\ge0$ by the point test, $F_{T'}(\beta)\le F_A(\beta)$ by projection, and the supporting slope is $H(\mu_{\beta'})$. The interval between the two parameters has length at least $\eta ab/\ell^2$. No lower bound on $|A|$ is required here.
