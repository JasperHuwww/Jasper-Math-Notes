# Both centre signs from one flat shadow

[JOINT PROOF, provisional hand proof for audit] This combines the comparison at a sampled pair of endpoints with [shared masks §§2–4](../shared-masks.md). The new point is to make the auxiliary sampling depend on a spectral **residual**, while keeping the original comparison for the final test. This excludes a contribution from the residual at ranks comparable to the multiplicity. A median of the retained multiplicities makes two opposite estimates use exactly the same rank.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$, $|E|=(1/2+o(1))n^2$, and $N=O(n^2)$ unordered four-edge sets spanning at most seven points. Use the shadows $F,G,H$ on $XY,XZ,YZ$ and their signs $f,g,h$ with values $+1$ for occupied pairs and $-1$ otherwise. Call a sign $A$ flat if
$$
   \lim_{C\to\infty}\limsup_n n^{-2}
        \sum_{\sigma_i(A)>C\sqrt n}\sigma_i(A)^2=0.
$$
Here $\sigma_i$ are ordinary singular values in decreasing order. A strip is a restriction to a subset of one axis of density bounded below, with the original normalization.

For output $Y$ let $P_b:A_b\to B_b$ be the matching at $b$, with inverse $T_b$. Use [centre split §1](../centre-split.md) for the two centre statistics
$$
 K_\sigma^Y=n^{-4}\sum_{p,t:g(p,t)=\sigma}
       \sum_{b,s:\ p\in A_b\cap A_s,\ t\in B_b\cap B_s}
                 G(T_b t,P_s p)G(T_s t,P_b p).
$$
Use the analogous definition at the other two outputs.

**Claim.** If one strip of any one sign is flat, then
$$
       \boxed{\quad\liminf_n\ \min_{V\in\{X,Y,Z\},\ \sigma=\pm1}
                         K_\sigma^V>0.\quad}                       \tag{1}
$$
In particular this holds if the normalized signed cut norm on that strip is $O(n^{-1/2})$, by [cut extensions §3](cut-extensions.md). Strip flatness transfers to that whole sign by [cut extensions §7](cut-extensions.md) or [strip supply §§2,5](../strip-supply.md). At output $Y$ the case of flat $g$ already follows from [octahedron diamonds §4 (7)](octahedron-diamonds.md). We prove the new case of flat $f$. Exchange $X,Z$ for flat $h$, then permute the output and use finiteness. The conclusion concerns centre signs. It does not exclude half density or prove BES.

## 2. Inputs and the family of comparisons

Write $\langle\cdot,\cdot\rangle$ for the inner product with denominator $n$ on a whole part. Subscripts $A_b,B_b$ use probability on the indicated sets. In every positive mass of distinct triangles
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\quad
 \omega=(a,b,c),\quad F(a,b)=G(a,c)=H(b,c)=0,
$$
a fixed $a,b$ or $b,c$ occurs at most $n$ times, since $s$ determines the rest in either case. Positive mass means $\Omega(n^3)$ occurrences. We may discard atypical $b$ with $|A_b|/n$ outside a slowly shrinking interval about $1/2$ at negligible cost by [half cap §7](../half-cap.md). Set
$$
 \begin{aligned}
 Q_\omega&=\frac{2}{n}\sum_{p\in A_b}g(a,P_b p)g(p,c),&
 d_{bs}&=\frac{2}{n}\sum_{p\in A_b} f(p,s)h(s,P_b p),\\
 u_{ba}(p)&=g(a,P_b p),&v_c(p)&=g(p,c) \qquad(p\in A_b).
 \end{aligned}
$$

We use the following estimate with $L=15/32$ from [partner rectangles §§2–3 (3)](partner-rectangles.md). For any data $\mathcal D$ including $b$, with the typical degrees above, if $(b,x)$ has atoms $O(n^{-2})$ and $x$ given the data has maximum atom $o(1)$ uniformly, then
$$
 \mathbb E\|\mathbb E[w_{bx}\mid\mathcal D]\|_{A_b}^2\le L+o(1),    \tag{2}
$$
for $w_{bx}=u_{bx}$ or $w_{bx}=v_x$ as appropriate. For the row sample this uses the bijection from $A_b$ to $B_b$. We only need the elementary two-threshold version based on [flipped activation §1](flipped-activation.md) and [diffuse rows §§4,6](../diffuse-rows.md). In particular $L<1/2$ without a numerical certificate.

Suppose along a subsequence one fixed $K_\sigma^Y=o(1)$. Favourable orders $d_{bs}\ge-\eta_n$ for sufficiently slowly decreasing $\eta_n\to0$ carry positive mass by skew and the count $n(1+d_{bs})/8+o_{L^1}(n)$ in [reverse words §5](../reverse-words.md). By [fibre descent §5 (14)](../fibre-descent.md) and [one flat side §§4–6](../one-flat-side.md), off negligible mass on these orders,
$$
 Q_\omega\ge (1+d_{bs})/2-o(1)\ge1/2-o(1).
$$
At growing full multiplicity the simultaneous rule there is
$$
 g(a,P_b p)g(p,c)=-1\ \Longrightarrow\
               f(p,s)=-h(s,P_b p)=-\sigma g(p,t)                  \tag{3}
$$
apart from $o(n^4)$ tests. Also the full multiplicity is $o(n)$ in triangle probability by [octahedron diamonds (6)](octahedron-diamonds.md). All later subfamilies inherit these estimates by absolute counting. They need no uniform lower bound on the fraction retained at each root.

## 3. A bounded support test for two endpoints

Consider any positive family with $Q_\omega\ge q_0>L$ and its **own** multiplicities at most $M=o(n)$. This section and §4 require no hypothesis about $K_\sigma^Y$. Form weighted bipartite graphs on $a,c$ at each $b$ using these multiplicities as edge weights. We may first remove an arbitrarily small fixed fraction of rows (each costs at most $n^2$ occurrences). Iteratively delete any vertex of remaining weighted degree below $\alpha n$, losing at most $2\alpha n^3$ weight in all. For sufficiently small fixed $\alpha>0$ the mass stays positive.

Sample a uniform remaining occurrence. Given $b,c$, draw a further row $a'$ independently from the same weighted conditional law. Put $D=(b,a)$, $U=a'$, $V=c$ and $t_0=M/(\alpha n)$. The two edge marginals coincide, $(b,U),(b,V)$ have atoms $O(n^{-2})$, and
$$
     \Pr(V=c\mid D)\le t_0,\qquad
     \Pr(U=x\mid D,V)\le t_0,\qquad \Pr(U=x\mid D)\le t_0.          \tag{4}
$$
This uses both minimum degrees and $t_0=o(1)$.

**Assertion.** There cannot be sets $S_D$ of at most $C n/M$ possible rows such that $\mathcal E=\{U\in S_D\}$ has probability bounded below by a positive constant. The sets may depend on $D$ and the family, and $C$ is any fixed constant.

Here is a finite-dimensional proof. It also follows from the fixed-length information argument in [partner rectangles §§4–5](partner-rectangles.md), replacing $O(\sqrt n)$ by $O(n/M)$ and the preconditioning atom bound by (4).

Fix $0<\epsilon<1$. At each $D$ with $S_D$ nonempty let $P$ project in probability norm on $A_b$ onto the eigenspaces of
$$
         |S_D|^{-1}\sum_{x\in S_D} u_{bx}\otimes u_{bx}
$$
of eigenvalues $>\epsilon^2$. The trace is one, so $\operatorname{rank}P\le\epsilon^{-2}$. Partition $V$ by the projections $Pv_V$ into at most $J_\epsilon$ cells of diameter at most $\epsilon$ in projection norm, using a finite grid in the unit ball of this fixed dimension. Let $T$ denote the cell. On events of positive probability write
$$
         \bar v=\mathbb E[v_V\mid D,T,\mathcal E],
         \qquad \bar u=\mathbb E[u_{bU}\mid D,T,\mathcal E].
$$
For any fixed $D,V$ contributing to $\mathcal E$, the vector $z=v_V-\bar v$ has norm at most two and $\|Pz\|\le\epsilon$. Thus
$$
       |S_D|^{-1}\sum_{x\in S_D}
          |\langle u_{bx},z\rangle_{A_b}|^2\le 5\epsilon^2.
$$
In the original law, (4) and Cauchy bound the conditional expectation of
$1_{\mathcal E}|\langle u_{bU},z\rangle_{A_b}|$ given $D,V$ by
$t_0 |S_D|\sqrt5\,\epsilon\le (C/\alpha)\sqrt5\,\epsilon$.
On $\mathcal E$, $Q_{U,b,V}\ge q_0$ still holds for the **full signs**. Consequently
$$
 q_0-o(1)\le
   \mathbb E[\langle\bar u,\bar v\rangle_{A_b}\mid\mathcal E]
                  +\frac{\sqrt5\,C\epsilon}{\alpha\Pr(\mathcal E)}.  \tag{5}
$$
The first term uses the tower rule after replacing $v_V$ by $\bar v$.

Discard whole data cells with $\Pr(T=i,\mathcal E\mid D)<\sqrt{t_0}$, at cost at most $J_\epsilon\sqrt{t_0}/\Pr(\mathcal E)$ in the conditioned law. On the other cells both conditional atom bounds are at most $\sqrt{t_0}$ by (4). Both joint marginal bounds with $b$ survive, and the conditional means there are unchanged. Apply (2) twice and Cauchy to bound the first term of (5) by $L+o(1)$. Send $n$ to infinity first and then $\epsilon$ to zero to contradict $q_0>L$. No bound uniform in the number of cells is needed.

## 4. Testing a residual on a family of high comparisons

Write $\lambda_i=\sigma_i(g/n)$, $D_k$ for the first $k$ terms of $g$ at entry scale, $R_k=g-D_k$ and $B(k)=\sum_{i\le k}\lambda_i^2$. Each row and column of either summand has full probability norm at most one by orthogonal projection. For any positive family as in §3 and any fixed $c_0>0$, whenever $k\ge c_0M$,
$$
     \mathbb E_{\tau}
       \left|\frac{2}{n}\sum_{p\in A_b} R_k(a,P_b p)g(p,c)\right|=o(1). \tag{6}
$$
Indeed, a violation gives a positive subfamily where the displayed signed sum before absolute values is at least $\zeta>0$ in one fixed orientation $\pm$. Use this subfamily for §3, still with the original upper bound $M$. Write $r_x=R_k(x,\cdot)$. At fixed $b,c$ all surviving $r_x$ have full inner product at least $\zeta/2$ with the same vector $\pm1_{B_b}(z)g(T_b z,c)$ of norm at most one. Hence
$$
  \mathbb E[\langle r_a,r_{a'}\rangle\mid b,c]
             =\|\mathbb E[r_a\mid b,c]\|_2^2\ge\zeta^2/4.
$$
The event $\langle r_a,r_{a'}\rangle\ge\zeta^2/8$ has probability bounded below. Yet
$$
      \sum_x\langle r_a,r_x\rangle^2
                  \le n\lambda_{k+1}^2\|r_a\|_2^2\le n/k .
$$
Thus the event has the form prohibited by §3 with $|S_D|\le 64n/(\zeta^4 c_0M)$. This proves (6) for arbitrary sequences of such ranks. No entrywise bound on a spectral projection was used.

For later use the same test shows that in any positive family with $Q_\omega\ge q_0>L$, its own multiplicity $m_0$ satisfies $m_0/\sqrt n\to\infty$ in occurrence probability. Otherwise retain all roots at $m_0\le C'\sqrt n=M$ carrying positive mass and use the argument with $r_x=g(x,\cdot)$ and $\zeta=q_0$. Before pruning remove a sufficiently small fixed fraction of rows so that every unit test has only $O(\sqrt n)$ remaining partners above threshold $\zeta^2/8$, by [diffuse rows §4](../diffuse-rows.md). This again gives $|S_D|=O(n/M)$, a contradiction. This special case is also [partner rectangles (1)](partner-rectangles.md) at $\delta=0$.

## 5. Selecting the rank and paying for it on the smaller lists

Pass to a subsequence so that the distribution of $Q$ on the favourable orders converges weakly. Fix a point $q$ of its support, necessarily in $[1/2,1]$. At each fixed $0<\epsilon<1/2-L$, keep the favourable occurrences with $|Q-q|<\epsilon$, of positive mass. Denote by $M$ an occurrence-weighted median of their own multiplicities $m_0$. By §§2,4,
$$
                     \sqrt n=o(M),\qquad M=o(n).
$$
Use all retained lists at $m_0\le M$ as the lower family and all at $m_0\ge M$ as the upper family. They both have positive mass, even with ties, and may overlap.

On the lower family choose $k=o(M)$ tending to infinity so that (6) still holds and $\sqrt k\,\lambda_{k+1}=o(1)$. Indeed take integer ranks $\lfloor M/2^i\rfloor$ with $j\le i<2j$, first for fixed $j$, then $j\to\infty$ sufficiently slowly that $4^j=o(M)$ and the maximum error in (6) over the window tends to zero. The sum of $k\lambda_{k+1}^2$ over these candidates is bounded by twice the sum of all squared singular values, using disjoint blocks $(\lfloor k/2\rfloor,k]$. Minimize over the window. Pass further so that $B(k)\to B$.

For $D=D_k$, [one product §2 (4)](one-product.md) gives full row and column energies $B+o_{L^1}(1)$. Also
$$
      \|D(a,P_b\,\cdot)\|_{A_b}^2=B+o_{L^1(a,b)}(1)               \tag{7}
$$
on typical $b$. In fact, with full denominators first replace $D^2$ on $B_b$ by $Dg$. For each $b$ the mean absolute error over $a$ costs at most $\sqrt k\,\lambda_{k+1}$ by testing $R_k$ against $D$ with row signs for the errors and the column mask $1_{B_b}$, still of rank at most $k$ and normalized Frobenius norm at most one. For each fixed row, $Dg$ entrywise has norm at most one. The normalized operator bound $o(1)$ for $h$ replaces $1_{B_b}$ by $1/2$ in mean absolute error over $b$. On the whole row $\langle D(a,\cdot),g(a,\cdot)\rangle$ is its squared projected norm. This gives (7).

On the lower family discard pairs $a,b$ with fewer than $\alpha n$ occurrences there. This leaves positive mass for small fixed $\alpha$. Sample one retained occurrence uniformly. The marginals on $a,b$ and $b,c$ are $O(n^{-2})$ per pair, and $c$ given $a,b$ has atoms at most $M/(\alpha n)=o(1)$. Put $v=\mathbb E[v_c\mid a,b]$. By (6), (7), Cauchy and (2),
$$
 \begin{aligned}
 q-\epsilon
 &\le \mathbb E Q_\omega
  =\mathbb E\frac{2|A_b|}{n}\langle D(a,P_b\,\cdot),v\rangle_{A_b}+o(1)
  \le\sqrt{BL}+o(1).
 \end{aligned}                                                    \tag{8}
$$
The second factor in the comparison was kept untruncated in order to apply (2) to its conditional mean.

## 6. The same rank on the larger lists

Sample a uniform upper occurrence, and at its root average over all retained representations with label $s$ and $t_s=P_s a$. On $A_b$ define
$$
 \begin{aligned}
 u(p)&=-\sigma\mathbb E_s f(p,s)g(p,t_s),&
 Z(p)&=1-\mathbb E_s f(p,s)h(s,P_b p),\\
 W&=\{p\in A_b:g(a,P_b p)g(p,c)=-1\},&
 \beta&=\mu_b(W)=(1-Q_\omega)/2+o(1)
 \end{aligned}
$$
with probability $\mu_b$ on $A_b$. The following hold in root probability,
$$
 \int_W u=\beta+o(1),\quad \int_W Z=2\beta+o(1),\quad
 \int Z^2\le2+o(1),\quad \int uZ=o(1),\quad \int u^2\le1-B+o(1).
                                                                    \tag{9}
$$
The first two follow from (3), the third from $0\le Z\le2$ and $\int Z\le1+o(1)$ by favourability. The last two are precisely consequences of [shared masks (6),(8)](../shared-masks.md). Here are the counting and scale checks.

* For a second independently resampled label $j$ at the same root, each $b,s,j,t_s$ has atom $O(n^{-3}/M)$ by uniqueness given $b,s,t_s$. In the pairing for $uZ$ test $g(\cdot,t_s)$ against the other factors determined by $b,s,j$, using $1_{A_b}$ and full denominators. By [diffuse rows §6](../diffuse-rows.md) up to an arbitrarily small fixed deletion fraction of symbols, each of the $n^3$ tests has $O(\sqrt n)$ high partners at fixed tolerance. This contributes $O(\sqrt n/M)=o(1)$, with the deletion charged by the marginal $O(1/n)$.
* Extend $u$ to the full $X$ by the same formula. To replace the integral of $u^2$ by its full mean expand in $s,j$. Against $f(\cdot,b)$ the product test is fixed by $a,s,j$. At fixed $a,s,j,b$ the occurrence and the second label are determined, so its atom is $O(n^{-3}/M)$. Truncation of $f$ at $C\sqrt n$ and deletion of columns with large tail norm leave $O(1)$ high partners per test by Bessel. The marginal of $b$ charges the deletion.
* Pair $u$ with its defining average on $X$. For the term $D(\cdot,t_s)$ the available space has dimension at most $k$. The sum over all labels of squared projections of $u f_{\rm low}(\cdot,s)$ to this space is at most $C^2 k$, since multiplication by $u$ is contractive and the ordinary operator norm of the low part is at most $C\sqrt n$. Each projected column of $g$ has norm at most one. The average pairing over at least $M$ distinct labels costs at most $C\sqrt{k/M}=o(1)$. The discarded $f$ part costs a constant times its normalized Frobenius norm in expectation by the label marginal, negligible as $C\to\infty$. The remaining columns $R_k(\cdot,t_s)$ have mean squared norm $1-B+o(1)$ in root probability by column spread and the marginal of $t_s$. Cauchy bounds the full squared norm of $u$ by its norm times $\sqrt{1-B+o(1)}$ plus $o(1)$. This proves (9).

If $q=1$, (8) already fails for small $\epsilon$. Otherwise choose $\epsilon<1-q$ also, and take typical roots with converging bounded parameters in (9). The limiting $\beta\ge(1-q-\epsilon)/2>0$. By the two nonzero inner products, both limiting norms in (9) are positive. Bessel for $1_W$ against $Z,u$ in the limiting Gram matrix gives
$$
           \beta\left(2+\frac{1}{1-B}\right)\le 1 .
$$
Together with (8) this implies
$$
        \frac{(q-\epsilon)^2}{L}\le B\le\frac{3}{2}-\frac{1}{2(q+\epsilon)} .
$$
The outer inequalities hold for every sufficiently small fixed $\epsilon$, even though $B$ and the subsequences can depend on it. Let $\epsilon\downarrow0$. This gives $2q^3-L(3q-1)\le0$, impossible since at $q=1/2$ the polynomial is $1/64$ and its derivative is at least $3/32$ throughout $[1/2,1]$. This proves (1).

## 7. Cross-check

[Review] The p1157 session independently reached the same residual and energy comparison in [adjacent centres §§2–6](../adjacent-centres.md). Its proof uses domination by a product of the new row marginal and the old column marginal after dropping low-mass rows. The comparison factor there is bounded because the retained row probabilities are at least $k/(2C_1 n)$. The law of the data after selection has bounded density relative to the original, so the use of the old column marginal preserves its joint atom bound with $b$. Its fixed-width numerical gap is also sufficient. Section 3 here instead uses a partition of the column endpoint by a fixed-dimensional projection, and §6 only two test vectors. Both proofs use the same earlier activation, angle, descent and projection lemmas.


[DATA] [check_flat_centres.py](check_flat_centres.py) checks the median inequalities in 180 weighted graphs, 1,440 residual rows, 1,007 conditional laws and 2,648 projected cells. There were 877 cells with more than one column and 214 nonzero shifts of the tested expectation. The scalar gaps were checked exactly, including the fixed-width margin $1143146/39140625$ from the peer proof. The singular and projection tests use numerical tolerances. The finite tests do not certify the limiting hypotheses.
