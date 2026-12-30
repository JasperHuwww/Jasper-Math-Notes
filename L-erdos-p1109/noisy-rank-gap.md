# An obstruction to saturation from noisy linear observations and tensor ranks

> **Later status.** [The explicit constant](explicit-rank-gap.md) follows by a finite choice of layers. The [growing-band proof](growing-rank-gap.md) gives a larger asymptotic saving and does not require the nested hypothesis.

Local proof draft for independent checking. This argument uses [the sharp information bound](sharp-freiman-information.md), the [common vertex construction](common-vertex-slicing.md), and the arithmetic lattice method of [lift tensor ranks](lift-tensor-ranks.md). The independent collaboration thread proposed the low-rank quotient which permits high tensor degrees. Both sessions identified the graph of exact lifts and the importance of counting quartet wraps instead of all vertex exceptions. We use correlated noisy measurements of selected directions to control the rest of the Gram matrix.

## 1. Claim and constants

Use $L=\log(2N)$, $\ell=\log L$, $n=L/\ell$, $\Delta=L/\ell^2$, $m=8/11$, $c_*=\log(3\sqrt3/4)$, $a=c_*/2$, and the conventions $K,V,\beta(b),b(t),\Psi$ of [nested supports, §§1–2](nested-prime-laws.md). In particular
$$
 \beta(b)=\frac{c_*}{2\ell-V/2+K}+\frac b{\ell^2},\qquad
 b(t)=-a\log t,\quad
 \Psi(b)=m\int_0^b(1-2e^{-z/a})_+\,dz.
$$
Fix the following constants **before** sending $N$ to infinity:
$$
 k=1024,\qquad \rho=10^{-9},\qquad t=(1-\rho)/2,\qquad
 w=k\rho,\qquad \eta=10^{-28}.
$$
The selected layer has $b_0=b(t)$ and $\beta=\beta(b_0)$. We have
$$
 \Psi(b_0)=ma(-\log(1-\rho)-\rho)\ge ma\rho^2/2>10^{-20}.
$$

We claim that the near-equality hypothesis (1) of the nested note is impossible. Consequently for some absolute $\delta>0$, all sufficiently large $N$ and every nonempty $A\subseteq[1,N]$ occupying at most half the classes modulo every odd prime square, with $C_2$ as in [the common vertex bound, (2)](common-vertex-slicing.md),
$$
 \boxed{\quad
 \frac{\log|A|}{\log N}\le m-\frac{4c_*}{121\ell}
    -\frac{c_* V}{121\ell^2}-\frac{C_2+\delta}{\ell^2}.
 \quad} \tag{1}
$$
This is a non-effective improvement at order $\ell^{-2}$ in the exponent. The claim follows from the asserted impossibility by selecting a sequence with gaps tending to zero if (1) fails for every $\delta>0$. No attainability or fixed improvement of the leading exponent is claimed.

## 2. A simultaneous lift graph at the correct energy scale

Assume the near-equality hypothesis. Use the common vertex set $S$, and a maximizing law $\mu_0$ at $\beta$ on $S$, with positive support $B_0$. Write $\Pi_0$ for its actual quartet law. Then
$$
 F_{B_0}(\beta)=F_S(\beta)=(\Psi(b_0)+o(1))\Delta,\quad
 \log|B_0|=(m\rho+o(1))L,\quad
 \log D_0=(2t+o(1))L ,
$$
where $D_0$ is the difference gcd. These facts use only [nested supports, §§2–3](nested-prime-laws.md).

Take the primes in $(tL,(t+w)L]$ coprime to $D_0$, denoted by $\mathcal P$, with $M=|\mathcal P|=(w+o(1))n$. Only $o(n)$ are omitted by the forced squares up to $(t-\epsilon)L$ and the log gcd, letting $\epsilon\downarrow0$. At each selected prime put $q=p^2$. There are a unit $a_p$, centre $c_p$, and a scale $s'_p\le(1+o(1))s_*(p)$, $s_*(p)=p^2/(4\sqrt{\log\ell})$, such that the centred integer
$$
 Y_p(x)=[a_p x-c_p]_q,\qquad Y_p(X)/s'_p\ \Longrightarrow\ g(z)\,dz,
 \qquad g(z)=\pi^{-1/2}e^{-z^2}
$$
under $\mu_0$, uniformly in the list. We do **not** use the maximal-width argument above $L/2$. Only the one-prime upper bound from [nested supports, §3](nested-prime-laws.md) is needed, valid since $\log p=\ell+O(1)$, the first digit is nonconstant, the cap vanishes and the tilted energy is at least one. The order follows from [arithmetic ordering, §§2–4](sharp-slicing-arithmetic.md). The [cyclic moment argument, §2](common-vertex-rate.md) gives uniformly bounded fourth moments in these units and
$$
 \Pr_{\mu_0}(|Y_p|\ge u\,p^2/4)\le\ell^{-u^2+o(1)}
       \quad\text{for each fixed }u>0 .
$$
Apply the iteration there at parameter $2u\sqrt{\log\ell}$ using the upper bound on $s'_p$. Define the deterministic length
$$
 \lambda=\frac{t^2L^2}{4\sqrt{2\log\ell}}.
$$
The uniform moment convergence gives
$$
 \mathbb E_{\mu_0}\sum_p Y_p^2/\lambda^2
 \le ((1+w/t)^4+o(1))M<1.00002 M . \tag{2}
$$

The graph $\mathcal G$ consists of $(x,(Y_p(x))_p)$ for $x\in B_0$, with ordinary integer vector addition. The lifted quartet under $\Pi_0$ can have a defect $Z_p=(Y_{p,1}+Y_{p,2}-Y_{p,3}-Y_{p,4})/q\in\{-1,0,1\}$. By [the bin argument, §2](prime-support-arcs.md), divide $4|Y_p|/q\in[0,2]$ into bins of length $1/16$. On a defect the four lower endpoints sum to at least $4-4/16$, so the sum of their squares is at least $(4-4/16)^2/4$. The actual four-indicator inequality costs the product of the four marginal masses to power $\alpha=(3-\beta)/4$. Thus $\Pr(Z_p\ne0)\le\ell^{-2.6+o(1)}$, with slack, and the vector $Z$ has entropy $o(\Delta)$ by subadditivity.

Restrict to the vertex event $E$ on which the sum in (2) is at most $1.0001 M$. Its mass is bounded below by a fixed positive number by Markov. Given that the first slot belongs to $E$, the defect entropy is still $o(\Delta)$ by the entropy chain rule. Some prescribed defect therefore has joint probability with that event at least $\exp(-o(\Delta))$. In the graph this is a translated four-linear count with the original normalized input restricted in its first slot. Take absolute values in the Fourier integral and apply Hölder on the dual torus. Since the graph projects injectively to the integers and every graph equation is an integer equation, this probability is at most
$$
 \exp\big(\tfrac14 F_{\mathcal G|E}(\beta)+
                 \tfrac34 F_{\mathcal G}(\beta)-F_{B_0}(\beta)\big),
 \qquad F_\mathcal G(\beta)\le F_{B_0}(\beta).
$$
Here $F$ denotes the log optimal energy in the indicated ambient group, and restricting the first input has norm at most one. Hence
$$
 F_{\mathcal G|E}(\beta)=(\Psi(b_0)+o(1))\Delta. \tag{3}
$$
From now on work with a **new optimizer on this graph**, of positive support $B$, law $\mu$ and quartet $\Pi$. The $Y_p$ and the original integer coordinate $X$ are exact additive functions on $B$ for the graph equation. We identify vertices with their integers for cardinality and congruences only. The graph may have fewer equations.

## 3. Size, dimension and the length floor

Since $F_{\mathcal G|E}(\beta(b))\le F_S(\beta(b))$ for each fixed $b$, its subgradient at $b_0$ after normalizing by $\Delta$ is at least the limiting left secants of $\Psi$, by (3). This subgradient is $H(\mu)/L$. Thus $H(\mu)\ge(m\rho-o(1))L$. By containment in $B_0$,
$$
 H(\mu)=\log|B|+o(L)=(m\rho+o(1))L . \tag{4}
$$
Write $d_B$ for the dimension modulo constants of all real additive functions on $B$ for its graph equation. The rank bound [sharp Freiman information, (2)](sharp-freiman-information.md) gives
$$
 d_B\le (m\rho/2+o(1))n. \tag{5}
$$
Indeed the total correlation of the first three slots is $\beta H(\mu)-F_B(\beta)=(c_*m\rho/2+o(1))n$. If the dimension exceeds the asserted bound by a fixed multiple of $n$, take that many coordinates with dimension still $O(n)$ to satisfy $\beta\log d=O(1)$.

Use the standard deviation norm in the space of additive functions modulo constants. Every nonconstant **integer** additive coordinate has standard deviation at least $(1-o(1))\lambda$, uniformly, by [the integer entropy bound, §§1, 4](freiman-information.md). Specifically
$$
 \operatorname{sd} W\ge (1-o(1))\frac{\exp(c_*/\beta)}{\sqrt{2\pi e}}
       =(1-o(1))\lambda .
$$
Here $c_*/\beta=2\ell-\tfrac12\log\log\ell+K+2\log t+o(1)$. The same floor holds on the positive support of **any** optimizer at this $\beta$ on any nonempty subset of the graph. The proof uses only the optimizing inequality and the integer equation for the chosen coordinate.

All but $o(n)$ of the $Y_p$ on $B$ are nonconstant, and we may discard $o(n)$ indices so that no two remaining lifts agree modulo constants up to sign. Here are details. Every constant index fixes a residue modulo its prime square in addition to the progression of step $D_0$. This forces the conclusion by (4) and [the three-prime bound](upper-eight-eleven.md) on the reindexed progression. For the second assertion, suppose we can choose $\lfloor c n\rfloor$ disjoint pairs with $Y_p=\pm Y_{p'}+\text{constant}$, for some sufficiently small fixed $0<c<\rho/4$. Each pair allows at most $O(L^2)$ joint residue choices. All pairs together impose a product of squares coprime to $D_0$ with log $(4c+o(1))L$, so
$$
 \log |B|\le (2c+m(\rho-4c)+o(1))L,
$$
contradicting (4) since $4m>2$. In these reindexings omit the $O(L)$ prime divisors of the step from the three-prime band, which has polynomial size in $N$ for a fixed positive remaining exponent. A maximal matching of coincident pairs therefore has $o(n)$ edges and removing its endpoints suffices. For each remaining distinct pair this proves
$$
 \|Y_p\pm Y_{p'}\|\ge(1-o(1))\lambda . \tag{6}
$$

## 4. A low-dimensional observation cannot capture much of the trace

Write $v_p=(Y_p-\mathbb E_\mu Y_p)/\lambda$ as a vector in $L^2(\mu)$, with the centred representative of each additive function. By the pointwise restriction $E$,
$$
 \sum_{p\in\mathcal P}\|v_p\|^2\le 1.0001 M .
$$
We claim for **every** subspace $V$ of the centred additive functions of dimension $d\le\eta n$ that
$$
 \sum_{p\in\mathcal P}\|\operatorname{proj}_V v_p\|^2<0.006 M. \tag{7}
$$
Let $W$ be an orthonormal basis of $V$ evaluated at a random vertex. It is isotropic. Use the observation of all four slots $T_i=W(X_i)+0.1G_i$ with the matching Gaussian quartet on the equation as in [the information proof](sharp-freiman-information.md), independent of the vertices. Put $T=(T_i)_i$ and $J=I(X_1;T_1)\le(d/2)\log101$. The Gaussian comparison in §§4–5 there, specifically $D_\tau\ge c_*d$ and the identity in (7) there, gives $I(\mathbf X;T)\le3J$. It holds in every dimension, with no error term.

For a fixed observation $T$ choose any event in the first vertex, possibly depending on $T$, and append its bit $A_1$ to the observation. Let $\nu$ be the conditional law of the four vertices. For any law on compatible graph tuples with marginals $\nu_i$, comparison with the unnormalized array $\prod_i \nu_i^{\alpha}$ and Fourier Hölder gives
$$
 H(\nu)-\alpha\sum_i H(\nu_i)
     \le \tfrac14\sum_i F_{\operatorname{supp}\nu_i}(\beta).
$$
On averaging this left side is at least
$$
 F_B(\beta)-I(\mathbf X;T,A_1)+\alpha\sum_i I(X_i;T,A_1)
 \ge F_B(\beta)-\beta J-\log 2, \tag{8}
$$
using the marginal identities, $I(X_i;T,A_1)\ge J$ and the joint upper bound. Each conditional slot optimum on the right is at most $F_B(\beta)$. If every event fibre with $A_1=1$ has optimum zero, then
$$
 \Pr(A_1=1)F_B(\beta)\le4(\beta J+\log2). \tag{9}
$$

Suppose (7) fails. Given $T_1$, predict $v_p$ by the scalar product of its projection coefficients with $T_1$. Call this prediction $a_p(T_1)$, unrelated to the affine multiplier. The expected sum of squared errors is at most
$$
 (1.0001-0.99\cdot0.006)M=0.99416 M .
$$
Take the bit $A_1$ for the error sum at the actual first vertex being at most $0.997 M$. Its probability exceeds $0.002$ by Markov. At any fixed observation the set of vertices passing this test can have **no** non-singleton optimizing support at $\beta$. Indeed a nonzero difference of two of its vertices is divisible by $D_0$ and by $p^2$ for every coordinate constant on that support. Since all $p$ are coprime to $D_0$, at most $(\rho/2+o(1))n=(1/(2k)+o(1))M$ such coordinates can be constant. On the other coordinates, the integer length floor from §3 holds for that new optimizer. The expectation of the sum of squared errors about **any fixed centres** would therefore be at least
$$
 (1-1/(2k)-o(1))M>0.997 M,
$$
contradicting the event definition. Hence each nonempty event fibre has optimum zero in log units. By (3), $F_B(\beta)\ge10^{-20}\Delta$ eventually. But $4\beta J/\Delta\le 2\eta(\beta\ell)\log101<10^{-26}$ eventually. This contradicts (9), proving (7).

## 5. A quotient lattice and the upper tensor rank

Work in the space of additive functions on the graph modulo constants, with standard deviation norm. Write $\Lambda$ for its lattice of integer additive functions modulo constants. Subtracting values at a base vertex identifies this with the integer points of a rational subspace. Write
$$
 X'=(X-x_0)/D_0,\qquad \|X'\|\le N^{\rho+o(1)}
$$
for $x_0\in B$, with functions viewed modulo constants. We have
$$
 Y_p-u_p X'\in p^2\Lambda,\qquad u_p=a_pD_0\bmod p^2\text{ a unit}. \tag{10}
$$
This follows by subtracting the base values and dividing by $p^2$, which preserves the graph equations.

We will use the following volume estimate. If the span of a rank-$r$ sublattice $\Lambda_1$ separates $B$, then
$$
 \log\operatorname{covol}(\Lambda_1)\ge H(\mu)-O(r)-o(1)
      \ge(m\rho-o(1))L . \tag{11}
$$
It is [the entropy comparison, (6)](lift-tensor-ranks.md). Namely the centred evaluations in an orthonormal basis have covariance identity, entropy $H(\mu)$ and lie in a translate of the dual lattice. Compare them to the Gaussian weights $\exp(-\pi|z|^2)$ there. The sum of the weights is at most $\operatorname{covol}(\Lambda_1)\sum_{v\in\Lambda_1}\exp(-\pi|v|^2)$ by the Fourier series of the periodized Gaussian. The last sum is $1+o(1)$ by ball packing since the squared length floor in §3 is much larger than $r=O(n)$.

The span $V_0$ of the $Y_p$ separates $B$, since the product of the selected prime squares times $D_0$ exceeds $N$. Put $\Lambda_0=\Lambda\cap V_0$, $d=\dim V_0$. As every lift has norm $O(L^2)$ by its range, (5), (11) and Hadamard give
$$
 d=(m\rho/2+o(1))n,\qquad
 \log\operatorname{covol}(\Lambda_0)=(m\rho+o(1))L. \tag{12}
$$
Also $X'\in V_0$. Otherwise its class modulo $\Lambda_0$ would be divisible by $Q=\prod_{p\in\mathcal P}p^2$ by (10) and coprimality. Write $X'=QZ+U$ with $Z\in\Lambda$, $U\in\Lambda_0$. The lattice generated by $Z$ and a basis of $\Lambda_0$ would have rank $d+1$, separate the vertices and have covolume at most
$$
 Q^{-1}\|X'\|\operatorname{covol}(\Lambda_0)
 \le\exp\left((m\rho+\rho-2w+o(1))L\right),
$$
contradicting (11). The congruence (10) now holds in $\Lambda_0$ by saturation.

Choose $b=L^{2-\epsilon_N}$, with $\epsilon_N\downarrow0$ sufficiently slowly. Among saturated sublattices $D\subseteq\Lambda_0$, including zero, minimize
$$
 \log\operatorname{covol}(D)-(\operatorname{rank}D)\log b
$$
and call a minimizer $D_*$. At each fixed rank the nonzero wedge vectors lie in a discrete exterior lattice, so a minimum is attained. Every rank-$j$ such $D$ can be completed in real span by $d-j$ lifts of norm $O(L^2)$. The resulting lattice is contained in $\Lambda_0$, so by (12) we have uniformly in $j$
$$
 \log\operatorname{covol}(D)\ge 2j\ell-o(L).
$$
Here the error includes $O(d)=o(L)$. Choose $\epsilon_N$ so the uniform error is $o(\epsilon_N L)$. Comparison with zero shows $\operatorname{rank}D_*=o(n)$ and $\log\operatorname{covol}(D_*)\le o(L)$. Thus $X'$ does not lie in its real span by (11).

Use the orthogonal quotient lattice $\Gamma=\Lambda_0/D_*$ in $V_0/\operatorname{span}D_*$ and put bars on the images. Every rank-$j$ sublattice of $\Gamma$ has covolume at least $b^j$. Indeed lift its saturation together with $D_*$ and use minimality, since orthogonal quotient covolumes multiply. In the Euclidean tensor norms this implies
$$
 \lambda_1(\Gamma^{\otimes l})\ge b^l\qquad(l\ge1). \tag{13}
$$
For the induction, express a nonzero tensor as $\sum_{i=1}^s u_i\otimes v_i$ with both lists independent in $\Gamma$ and $\Gamma^{\otimes(l-1)}$. Such a representation follows by taking a basis of the subgroup generated by the coefficients in the first factor after expanding in a lattice basis of the second factor. The squared norm is the trace of the product of their Gram matrices, hence at least $s$ times the geometric mean of its eigenvalues. The first list has covolume at least $b^s$ and the second at least $(b^{l-1}/\sqrt s)^s$ by packing a ball of radius $b^{l-1}/2$ in its span and inscribing a cube. The resulting lower bound is $s(b^l/\sqrt s)^2=b^{2l}$. This proves (13).

Let $R$ be the rank of the family $(\bar Y_p^{\otimes k})_p$. We claim
$$
 R\le (2k\rho/3+o(1))n=(2/3+o(1))M . \tag{14}
$$
Choose an independent sublist $J$ of length $r\ge R-1$ whose span omits $\bar X'^{\otimes k}$. Use a basis, dropping a term with nonzero coefficient if necessary. This works since $\bar X'\ne0$. Let $Q_J=\prod_{p\in J}p^2$. By (10), in the quotient of $\Gamma^{\otimes k}$ by the saturated span of the sublist the class of $\bar X'^{\otimes k}$ is divisible by $Q_J$. Subtracting a member of this span and dividing by $Q_J$ gives a lattice vector independent of the sublist. The volume of these $r+1$ vectors satisfies
$$
 \left(\frac{b^k}{\sqrt{r+1}}\right)^{r+1}
 \le Q_J^{-1}\|X'\|^k\prod_{p\in J}\|Y_p\|^k
 \le Q_J^{-1}\exp((k\rho+o(1))L)\,(O(L^2))^{kr}.
$$
The lower bound uses (13) and packing again. Since $\log Q_J=2r\ell+O(r)$, $\log(r+1)\le\ell+O(1)$ and $k$ is fixed, this gives $2r\ell\le k\rho L+r\ell/2+o(L)$, proving (14).

## 6. Lower tensor rank from the trace estimate

Consider the positive operator $A=\sum_p v_p\otimes v_p$ on $V_0$ with centred representatives, using rank-one operator notation. Its trace is at most $1.0001 M$. Let $V$ contain the real span of $D_*$ and the first $\lfloor\eta n/2\rfloor$ eigenvectors of $A$ in decreasing eigenvalue order, taking the span of their union. Its dimension is at most $\eta n$ eventually. Let $P$ be the orthogonal projection away from $V$. Then
$$
 \|PAP\|_{\rm op}\le \frac{1.0001 M}{\lfloor\eta n/2\rfloor+1}
   <10^{23}.
$$
By (7), at most $0.15 M$ indices have removed norm $\|(1-P)v_p\|>0.2$. Since all but $o(n)$ original norms are at least $1-o(1)$ by §3 and the normalized sum of squares is at most $1.0001 M$, at most $(0.0001/(1.02^2-1)+o(1))M$ have original norm greater than $1.02$. Discard these two sets and the $o(n)$ exceptions in (6). The remaining index set $I$ has size at least $0.84 M$ for large $N$.

Write $z_p=Pv_p$ and $u_p'=z_p/\|z_p\|$ on $I$. We have
$$
 0.96-o(1)\le\|z_p\|^2\le1.02^2,\qquad
 \|z_p\pm z_{p'}\|\ge0.6-o(1)\quad(p\ne p').
$$
The second bound follows by the triangle inequality and (6). Thus the absolute off-diagonal correlations of the unit vectors are at most
$$
 \frac{1.02^2-0.6^2/2}{0.96}+o(1)<0.9 .
$$
For each $p$ the sum of the squared correlations over $p'\in I$ is at most $2\cdot10^{23}$ by the compressed operator bound and normalization. For the Gram matrix $G$ of their $k$-th tensor powers, this gives
$$
 \operatorname{tr}G=|I|,\qquad
 \operatorname{tr}G^2\le |I|\left(1+2\cdot10^{23}(0.9)^{2k-2}\right)
 <1.001|I|.
$$
Cauchy on the nonnegative eigenvalues gives rank at least $|I|/1.001>0.83 M$. Since $P$ kills $D_*$, this tensor family is obtained by a further linear projection and nonzero rescaling from the quotient powers used in (14). Its rank cannot exceed $R$. This contradicts (14), proving the claim in §1.

The proof needs only the local laws of the original near-extremal optimizer, not any independence statement for a growing tuple. In particular it does not depend on the predicted two-shift kernels or on a rigidity conjecture for nearly orthogonal systems. The near-equality hypothesis of rows 318–330 is thereby excluded if this proof stands.
