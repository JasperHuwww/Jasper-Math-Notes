# Spectral mass at complementary scales for the three-step statistic

[PROOF, provisional hand draft for audit] Assume the one-colour half regime with $N=O(n^2)$ actual configurations and $K_3^Y=o(1)$. Write a uniform triangle as
$$
           (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with missing outer pairs, and let $m=m(a,b,c)$ be the number of representations of the outer triple. Use $F,G,H$ for the projections on $XY,XZ,YZ$, and $f,g,h$ for their signs. Put $A_b=\{p:F(p,b)=1\}$, $P_b p=L(p,b)$ on this set and
$$
       Q=\frac2n\sum_{p\in A_b}g(p,c)g(a,P_b p).
$$

By [active gap](active-gap.md), [reverse words (18)](reverse-words.md), [activation cap §1](ramsey/activation-cap.md) and [overlay moments §§4–5](ramsey/overlay-moments.md), for some $m_0\to\infty$ and $M=o(n)$ the event
$$
       \mathcal T=\{m_0\le m\le M,\quad 1/5\le Q\le4/5\}           \tag{1}
$$
has probability bounded below. For the lower multiplicity cutoff use [three reversals §3](three-reversals.md). Indeed disagreement has positive mean and is negligible at each fixed linear multiplicity scale. On sublinear multiplicities the upper bound is $7/9+o(1)$ and the lower bound is $0.21075\ldots-o(1)$ in probability. Use diagonal selection. The parallel thread's [visible pivots §7](ramsey/visible-pivots.md) gives a stronger localization at almost every middle edge.

## 1. Four local spectral mass bounds

For a sign matrix $J$ use the singular values $\lambda_i(J)$ of $J/n$. Its normalized squared Frobenius mass is $\sum_i\lambda_i^2=1$. Write $J_{>\sigma}$ for the projection retaining modes with $\lambda_i>\sigma$, in the original sign-matrix scaling. Use normalized $\ell^2$ on the entries of an individual row or column, writing $J^a$ for a row and $J_c$ for a column. Then
$$
\begin{split}
 \lim_{\eta\downarrow0}\limsup_n\Pr_\tau\Big(\mathcal T,\ \min\big\{
      &\|(f_{>\eta\sqrt{m/n}})_s\|_2,\ \|(h_{>\eta\sqrt{m/n}})^s\|_2,\\
      &\|(g_{>\eta/\sqrt m})_c\|_2,\ \|(g_{>\eta/\sqrt m})^a\|_2
                    \big\}<1/40\Big)=0 .                           \tag{2}
\end{split}
$$
The cutoffs follow the multiplicity of the **sampled triangle**. No dyadic loss is needed.

For the first two bounds fix the outer triple. On (1) the set $U\subset A_b$ where $g(p,c)\ne g(a,P_b p)$ has size at least $(1/20-o(1))n$ apart from a negligible set of triples in the triangle law, by degrees. For $s$ a uniform representation, both $F(\cdot,s)$ on $U$ and $H(s,\cdot)$ on $P_b U$ have $o(n)$ positive entries in mean by [reverse words (6)](reverse-words.md). For fixed $a,b,c$, each $s$ occurs at most once. Outside a negligible set, therefore, the scalar product of $f_s$ with $1_U$ is at most $-1/20+o(1)$, and likewise on the other side. If the high projection has norm less than $1/40$, the low part then has scalar product of magnitude at least $1/50$. With $\sigma=\eta\sqrt{m/n}$ one has
$$
       \sum_s|\langle (f_{\le\sigma})_s,1_U\rangle|^2
                      \le n\sigma^2=\eta^2 m .
$$
Thus the conditional fraction of these small-norm failures, excluding the previous errors, is at most $2500\eta^2$. The proof for $h$ is identical.

For $g_c$ fix $a,b$. The vector $w=1_{A_b}g(a,P_b\cdot)$ has norm at most one. For each eligible $c$ the scalar product with $g_c$ is $Q/2\ge1/10$. For $m$ in the range $m_1\le m\le 2m_1$ a simple cutoff estimate would give a loss for each dyadic range. Observe that the failure $\|(g_{>\eta/\sqrt m})_c\|_2<1/40$ implies
$$
        \left|\left\langle g_c,\Pi_{\le\eta/\sqrt m}w
                  \right\rangle\right|\ge 3/40 ,
$$
where $\Pi$ is left singular projection. We give a summable version of this estimate below.


Take $d=1,2,4,\ldots$ and use the same test for $d\le m<2d$ with the larger cutoff $\eta/\sqrt d$, since the high projection can only shrink. Let $u_i$ be the left singular vectors normalized in the uniform measure. The total weighted count of failures at fixed $a,b$ is at most
$$
 \begin{aligned}
 \sum_{\text{failing } c}m(a,b,c)
 &\le 2(40/3)^2 \sum_d d\sum_c
                |\langle(g_{\le\eta/\sqrt d})_c,w\rangle|^2\\
 &=2(40/3)^2 n\sum_{\lambda_i>0}
       \lambda_i^2 |\langle u_i,w\rangle|^2
                 \sum_{d\le\eta^2/\lambda_i^2}d\\
 &\le 4(40/3)^2 n\eta^2.
 \end{aligned}
$$
In the last line the inner sum is over powers of two. Sum over $a,b$ and divide by the triangle count. The other side uses fixed $b,c$ and the inverse matching on $B_b$. This proves (2).

## 2. A joint spectral obstruction

Take $m_*$ to be a median of $m$ on $\mathcal T$. For some fixed $\eta,\delta>0$ the spectral tails
$$
       \mathcal E_J(\sigma)=\sum_{\lambda_i(J)>\sigma}\lambda_i(J)^2
$$
satisfy
$$
       \min\{\mathcal E_f(\eta\sqrt{m_*/n}),
              \mathcal E_h(\eta\sqrt{m_*/n}),
              \mathcal E_g(\eta/\sqrt{m_*})\}\ge\delta             \tag{3}
$$
for all large $n$. Indeed choose $\eta$ so the errors in (2) cost less than a quarter of the mass in (1). For $f,h$ keep the upper half of multiplicities, and for $g$ keep the lower half. Relax the cutoffs by monotonicity. The triangle marginals in $s,c,a$ each have atoms $O(1/n)$, so the individual squared norm lower bounds imply (3) by averaging.

In particular, for either $J=f$ or $J=h$, let $\Lambda_J,\Lambda_g$ be independent draws from the singular values of $J/n,g/n$ respectively, with probabilities their squares. Then
$$
      \Pr(\sqrt n\,\Lambda_J\Lambda_g>\eta^2)\ge\delta^2 .          \tag{4}
$$
Even the event $\sqrt n\,\min(\Lambda_f,\Lambda_h)\Lambda_g>\eta^2$ has probability at least $\delta^3$ for independent draws. All three sampled singular values in these lower bounds may also be required to exceed $L/\sqrt n$ for any fixed $L$ once $n$ is sufficiently large, by $m_0\to\infty$ and $M=o(n)$.

Thus convergence of either product to zero **in probability** suffices for $\liminf K_3^Y>0$ in this regime. This strengthens the sufficient criterion using $nD(J)D(g)=o(1)$ in [nested rectangles §5](nested-rectangles.md), since the latter is convergence of its second moment to zero. A sufficient condition is that just one of $f,g,h$ has
$$
       \lim_{L\to\infty}\limsup_n \mathcal E_J(L/\sqrt n)=0 .
$$
No tail hypothesis on the other two matrices is needed. This last assertion also follows from (4) and the vanishing normalized operator norms of all three sign matrices. The per-triangle statement (2) gives more than (3), locating all four energy tests on the same records even for widely varying multiplicities.


## 3. A mixed trace which must stay positive at all fixed cutoffs

Use ordinary Euclidean matrices and put
$$
     C_F=ff^\top/n,\quad S=(gg^\top/n)^{1/2},\quad
     M=FF^\top/n .
$$
Here $M$ in the rest of the note denotes the active-pair matrix, distinct from the upper multiplicity cutoff in §1 which we now call $M_n$. Use $S_L$ for $S$ restricted to eigenvalues above $L$, and $C_{F,K}$ for $C_F$ on eigenvalues above $K^2$. Then
$$
    \inf_{L,K\ge 1}\liminf_n
          \frac1n\sum_{p,p'} S_L(p,p')^2 M(p,p') C_{F,K}(p,p')>0.  \tag{5}
$$
There is a dual version with $g^\top,h^\top,H^\top$ in place of $g,f,F$. Both apply with just $K_3^Y=o(1)$ and the half assumptions at $N=O(n^2)$. The point of the active factor is that the spectral test of [mixed spectrum](mixed-spectrum.md) can be used without an odd extension of all signs to the holes. The positive lower bound at sublinear multiplicity uses the activation obstruction, as follows.

### 3.1. A measured list at an outer pair

Keep the triangles of (1). Discard holes $a,b$ with fewer than $\rho n$ retained triangles, for $\rho>0$ small enough to leave $\Omega(n^3)$ triangles. Choose a remaining hole uniformly and take two independent retained triangles there. Call their internal indices $s,s'$ and outer symbols $c,c'$. Any $s$ specifies the triangle given the hole. The law of either triangle has atoms $O(n^{-3})$. At fixed hole the conditional law of $c$ has atoms at most $M_n/(\rho n)=o(1)$. Put
$$
       w(p)=g(a,P_b p),\qquad q(p)=w(p)\mathbb E_s g(p,c)
                          \quad(p\in A_b).
$$
All expectations at a fixed hole in this paragraph use the conditional list. By the comparison [reverse words (6)](reverse-words.md), $w(p)g(p,c)=1$ on $F(p,s)=1$ apart from negligible total mass. Thus
$$
   w(p)\mathbb E_s f(p,s)g(p,c)=1-q(p)+o_{L^1}(1),\qquad
                   q(p)\ge -o_{L^1}(1) .
$$
Indeed $u=w(p)g(p,c)$ satisfies $u+f(p,s)u=1+f(p,s)$ unless the comparison fails. The mean sign of $f(p,s)$ on the list is negligible in mean absolute value over $p$ by cut discrepancy at each fixed list. Errors here use the uniform row measure, restricted to $A_b$, and the outer hole law.

Let $A^+=\{p\in A_b:w(p)=1\}$. Then
$$
     \mathbb E\frac1n\sum_{p\in A^+}q(p)
                    =\tfrac14\mathbb E Q+o(1)\ge1/20-o(1).
$$
This follows by expanding the indicator, since $\sum_{A_b}g(p,c)=o(n)$ in mean by cut discrepancy at fixed $b$ and the $O(n^{-2})$ bound on $(b,c)$. The set $D=\{p\in A^+:q(p)\ge1/40\}$ therefore has positive mean density.

Write $\theta(p)=\Pr_s(G(p,c)=1)$. At these positions $\theta=(1+q)/2$. For fresh uniform $y$, the probability $T_y c\in D$ at the hole equals $v=n^{-1}\sum_{p\in D}\theta(p)$. Thus $\mathbb E v$ is bounded below. For two independent samples the probability of joint activity at the same $y$ is at least $\mathbb E v^2$. As in [activation cap §1](ramsey/activation-cap.md), repetitions cost $o(1)$ and two occupied crosses on distinct symbols cost $O(M_n N/n^3)=o(1)$, since the pair atoms are $O(M_n/n^2)$. Dropping one activity for each direction bounds the probability of a missing cross from the other by $\mathbb E n^{-1}\sum_{D}\theta(1-\theta)$. Consequently
$$
  \mathbb E v^2 \le 2\mathbb E\frac1n\sum_{D}\theta(1-\theta)+o(1).
$$
On $D$, $q(1-q)\ge(1/40)(1-q)\ge\theta(1-\theta)/20$. Elsewhere on $A_b$ the negative part of $q(1-q)$ is negligible in mean. We conclude that
$$
   \mathbb E_{a,b,s,s'}\frac1n\sum_{p} F(p,b) f(p,s)g(p,c)g(p,c')
       =\mathbb E_{a,b}\frac1n\sum_{A_b}q(p)(1-q(p))+o(1)
       \ge \kappa>0 .                                             \tag{6}
$$
The equality uses the independent resampling and the identity for $u$ above.

### 3.2. The trace estimate

Write $\mathcal G=g/n$, $D_{bs}=\operatorname{diag}(F(p,b)f(p,s))$ and
$$
                     B_{bs}(c,c')=n^3\Pr(b,s,c,c').
$$
All row and column sums of $B_{bs}$ are bounded. Indeed $b,s,c$ determine the first triangle. For $b,s,c'$ sum first over the second triangle with prescribed $b,c'$ (at most $n$ choices) and use the fresh bound $1/(\rho n)$ for $s$. Also each entry is $O(M_n/n)$ by the bound on $c'$ given the first triangle. Thus $\|B_{bs}\|_{\rm op}=O(1)$ and $\|B_{bs}\|_{\rm Frob}=O(\sqrt{M_n})$.

The left side of (6) is the uniform mean over $b,s$ of
$$
         \operatorname{tr}(B_{bs}^\top\mathcal G^\top D_{bs}\mathcal G).
$$
Replacing both copies of $\mathcal G$ by their high part at singular value $L/\sqrt n$ costs $O(L\sqrt{M_n/n})=o(1)$ for fixed $L$ by the Frobenius bounds, using the low operator norm and $\|\mathcal G\|_{\rm Frob}=1$. By [mixed spectrum (5)](mixed-spectrum.md) the nuclear norm of the remaining middle product is bounded by
$$
         \left(\frac1n\sum_{p,p'} S_L(p,p')^2
                 D_{bs}(p,p)D_{bs}(p',p')\right)^{1/2}.
$$
For clarity the polar decomposition gives the norm as $n^{-1}\|S_LD_{bs}S_L\|_*$. Against any orthogonal matrix $U$, apply Frobenius Cauchy–Schwarz to $S_L^{1/2}US_L^{1/2}$ and $S_L^{1/2}D_{bs}S_L^{1/2}$. The first squared norm is at most $\operatorname{tr}(S_L^2)\le n$, giving the bound. Average and use Cauchy–Schwarz once more. This proves (5) with $C_F$ in place of $C_{F,K}$, uniformly in the choice of fixed $L$ after the limit.

Now $S_L\circ S_L\circ M$ is positive semidefinite by the Schur product theorem, with diagonal at most $1/L^2$ since $(S^2)_{pp}=1$. Removing $C_F-C_{F,K}$ therefore costs at most $K^2/L^2$ in the normalized trace. For given $L,K$ do this first at a fixed $L'\ge L$ sufficiently large compared with $K$. Returning to $L$ can only increase the trace, since
$$
 S_L\circ S_L-S_{L'}\circ S_{L'}
             =(S_L-S_{L'})\circ(S_L+S_{L'})
$$
is positive semidefinite. This proves (5).

One consequence is that a positive fraction of the $S_L(p,p')^2/n$ mass lies on pairs with $\langle f^p,f^{p'}\rangle$ above a fixed positive threshold, uniformly for arbitrarily large fixed $L$. Use the untruncated $C_F$ bound, $0\le M(p,p')\le1$ and total mass at most one. Every single pair has weight at most $1/(nL^2)$ and both one-point marginals are bounded by $1/n$. This is a joint obstruction on the row geometry of $f$ and $g$. [Moment transport](moment-transport.md) therefore applies to this biased pair law through a fresh independently sampled matching, but does not permit substituting the original correlated middle label from (6).


## 4. Escape above every fixed multiple of the product scale

**Update.** The selection argument of the parallel Ramsey thread in [balanced scales §§2,5–6](ramsey/balanced-scales.md) applied to (6) substantially strengthens §§1–2. In particular its local partner estimate implies the following stronger spectral statements. For every fixed $L>0$,
$$
  \Pr_\tau\Big(\mathcal T,\ \min\{\|(g_{>L/\sqrt m})_c\|_2,
                          \|(g_{>L/\sqrt m})^a\|_2\}<1/400\Big)=o(1).
                                                                    \tag{7}
$$
Consequently with the independent singular-value draws of §2,
$$
 \inf_{L>0}\liminf_n
   \Pr\big(\sqrt n\,\min(\Lambda_f,\Lambda_h)\Lambda_g>L\big)>0 .  \tag{8}
$$
In particular **tightness** of this random variable at quadratic configuration count forces positive lower limit of $K_3^Y$. This strengthens the divergence test on the second moment $n\min(D(f),D(h))D(g)$, since an unbounded mean square alone may be due to a vanishing amount of mass.

Here is a verification including the selection step. Let $\gamma=1/200$ and
$$
          d_c=\#\{c':\langle g_c,g_{c'}\rangle\ge\gamma\}.
$$
We first show, following the parallel argument, that
$$
        \Pr_\tau(\mathcal T,\ m d_c\le Cn)=o(1)                  \tag{9}
$$
for every fixed $C$. If the event has positive mass on a subsequence, use just these triangles at the start of §3.1, retaining dense holes as there. At each hole the unit vectors $g_c$ on the resulting list have scalar product at least $1/10$ with $1_{A_b}w$. Select a constant fraction of the list at each hole, so independent samples have scalar product below $\gamma$ with probability at most a fixed $\xi>0$. The constant may depend on $\xi$.

For completeness let $\mu$ be the current average. If the selection requirement fails, then for independent list vectors $u,v$,
$$
   \mathbb E(\langle u,v\rangle-\|\mu\|_2^2)^2\ge\xi\gamma^2 ,
$$
since $\|\mu\|_2^2\ge1/100$. Expand the difference as $\langle u-\mu,v\rangle+\langle\mu,v-\mu\rangle$. Some direction of norm at most one has projection variance at least $\xi\gamma^2/4$. Split by the sign of that centred projection. Its mean absolute value is at least $\xi\gamma^2/8$ since its absolute value is bounded by two. Each side has mass at least $\xi\gamma^2/32$ by centring. The weighted mean of the squared norms of the two new averages increases by at least $(\xi\gamma^2/8)^2$, by projection onto this direction and Cauchy–Schwarz. Keep a side with at least this gain. Iteration terminates at a bounded depth since squared norm is at most one.

Retain the uniform hole law and the uniform law on each selected list. For every fixed $\xi$, (6) holds with a lower bound independent of $\xi$ after passing to large enough $n$. Indeed the marginal and atom constants may deteriorate only in the vanishing errors. In §3.1 the mean density of $D$ is at least $1/40-o(1)$, so $\mathbb E v\ge1/80-o(1)$ and the lower bound in (6) is at least $1/(40\cdot80^2)-o(1)$. Choose $\xi=10^{-7}$. In the mean on the left of (6), low-correlation pairs cost at most $\xi$. For the other pairs we have
$$
          \Pr(b,s,c,c')\le C_\xi/(n^3 d_{c'}).
$$
Indeed $b,s,c$ specify the first triangle, and the fresh conditional probability of $c'$ is at most a fixed multiple of $m(a,b,c')/n$. The defining restriction of (9) gives the bound including when $d_{c'}$ varies. At fixed $b,c,c'$ the sum over $s$ of
$$
             \left|\mathbb E_p F(p,b)f(p,s)g(p,c)g(p,c')\right|
$$
is $o(n)$ uniformly by the cut estimate on $F$. For each $c'$ the $d_{c'}$ possible $c$ cancel the denominator, leaving $o(1)$ contribution overall. This contradicts (6). The same proof works with rows in place of columns by duality.

Now suppose the column norm in (7) is less than $1/400$. For every high partner $c'$, Cauchy–Schwarz gives
$$
     \big|\langle (g_{\le L/\sqrt m})_c,g_{c'}\rangle\big|\ge1/400 .
$$
Summing squares over $c'$ gives at most $nL^2/m$ since the first vector lies in the low left singular space and has norm at most one. Thus $m d_c\le 400^2 L^2 n$, ruled out by (9). The row statement follows identically. This proof works simultaneously over disparate multiplicities without any union bound in $m$.

For (8) use the same median $m_*$ of (1). By (7) on the lower half of multiplicities,
$$
        \inf_{L>0}\liminf_n \mathcal E_g(L/\sqrt{m_*})>0
$$
with a positive constant independent of the fixed $L$. Use the unchanged $f,h$ bounds of (3) on the upper half, and independence of the three spectral draws. This proves (8). For example if the singular-value draws of $f,g$ multiplied respectively by $n^\alpha,n^{1/2-\alpha}$ are both tight for some fixed $\alpha\in[0,1/2]$, the product is tight as well, even with no control of their second moments. The same criterion uses $h$ in place of $f$.


## 5. A local product of three spectral scales

The parallel thread observed that in the last step one can bound the number of $s$ passing a fixed positive test by a partner bound for $f$, giving a further power of $D(f)$. See [balanced scales §7](ramsey/balanced-scales.md) for the corresponding local result with reciprocal partner degrees from a random independent set. The two arguments both use ordering before the mixed test. We give a spectral version in which the cutoffs may depend on the individual columns. It combines an ordered choice of the two samples with the weighted dyadic estimate of §1.

Fix $\zeta=10^{-10}$. For a sign matrix $J$ and a column $i$, define
$$
      r_J(i)=\min\{\sigma\ge0:\|(J_{>\sigma})_i\|_2\le\zeta\}.
$$
It is a positive singular value of $J/n$ and at least $\zeta^2$ of the local squared mass lies on singular values **at least** $r_J(i)$, by the definition at the jump. The squared mass strictly above it is at most $\zeta^2$. Set
$$
        R_s=\min\{r_f(s),r_{h^\top}(s)\},\qquad
        T_c=r_g(c),\quad T'_a=r_{g^\top}(a).
$$
We claim
$$
   \lim_{\eta\downarrow0}\limsup_n
        \Pr_\tau\big(\mathcal T,\ m\,r_f(s)^2 T_c^2\le\eta\big)=0,   \tag{10}
$$
and dually with $r_{h^\top}(s),T'_a$. In particular on $\mathcal T$ the quantity $nR_s^4\max(T_c,T'_a)^2$ is bounded away from zero in probability, since (2) gives $R_s\ge\eta\sqrt{m/n}$ outside arbitrarily small losses. The two outer scales need not be the same.

### 5.1. A weighted count for one test

For any unit-ball vector $v$ and any $\lambda>2\zeta$,
$$
  \sum_{i:\,|\langle J_i,v\rangle|\ge\lambda}
                       \frac1{r_J(i)^2}\le\frac{32n}{\lambda^2}.  \tag{11}
$$
Group the indices by $d/2<r_J(i)\le d$ for $d=1,1/2,1/4,\ldots$. The contribution of the part above $d$ to the tested scalar product is at most $\zeta$. Thus the left side is at most
$$
    \frac{16}{\lambda^2}\sum_d d^{-2}
         \sum_i|\langle (J_{\le d})_i,v\rangle|^2
    =\frac{16n}{\lambda^2}\sum_{\lambda_j>0}
         \lambda_j^2|\langle u_j,v\rangle|^2\sum_{d\ge\lambda_j}d^{-2}.
$$
The last dyadic sum is at most $4/(3\lambda_j^2)$, proving (11). Also for every $c'$,
$$
          \#\{c:\langle g_c,g_{c'}\rangle\ge\gamma\}
                  \le 4n T_{c'}^2/\gamma^2,\qquad \gamma=1/200,   \tag{12}
$$
by truncating the single column $c'$ as in (7).

### 5.2. Two ordered sublists

If (10) fails take $\eta=\eta_n\to0$ on a positive mass of (1). Keep only those occurrences. At each retained hole select a dense sublist with low pair probability at most $\xi=10^{-9}$ by §4, using $Q\ge1/5$. All the lower bounds on retained densities can depend on that fixed choice and the positive mass. In each selected list draw the first triangle uniformly in its lower half in increasing order of $r_f(s)$, and the second independently in its upper half, breaking ties arbitrarily. The conditional low pair probability is now at most $9\xi$ since each marginal increases by a factor at most three. We have
$$
                         r_f(s)\le r_f(s').
$$
The means $q_1,q_2$ defined as in §3.1 for the two laws separately still have negligible negative parts. The mixed test on the left of (6) equals
$$
              \mathbb E\,n^{-1}\sum_{p\in A_b}(1-q_1(p))q_2(p)
                           +o(1).
$$
This has a fixed positive lower bound even though the lists need not coincide. Use $D=\{p\in A^+:q_2(p)\ge1/40\}$ of mean density at least $1/40-o(1)$ as before. On $D$ write $\theta_1=(1+q_1)/2$. The mean of $v_1=n^{-1}\sum_D\theta_1$ is at least $1/80-o(1)$ since $(q_1)_-$ is negligible. Apply the activation argument with **two independent first-half draws** at this same $D$. It gives
$$
       \mathbb E n^{-1}\sum_D \theta_1(1-\theta_1)
                                    \ge 1/(2\cdot80^2)-o(1).
$$
On $D$, $(1-q_1)q_2\ge\theta_1(1-\theta_1)/20$. Elsewhere the negative part has negligible mean. Hence the lower bound is $1/(40\cdot80^2)-o(1)$.

### 5.3. Summing without a logarithmic loss

On the second draw, each retained representation of $c'$ has
$$
                m(a,b,c')\le\eta_n/(r_f(s')^2 T_{c'}^2)
                            \le\eta_n/(r_f(s)^2 T_{c'}^2).
$$
The number of such representations is bounded by the **full** multiplicity even though only some may be retained. As $b,s,c$ specify the first triangle, the joint atom bound is
$$
          \Pr(b,s,c,c')\le
                       \frac{C_0\eta_n}{n^4 r_f(s)^2 T_{c'}^2} .   \tag{13}
$$
Discard pairs below $\gamma$ in column correlation, costing at most $9\xi$ in the bounded mixed test. Also discard tests of absolute value below $\lambda=10^{-7}$, costing at most $\lambda$. At fixed $b,c,c'$ use (11) on $v=1_{A_b}g_cg_{c'}$ to sum (13) over the remaining $s$. For fixed $b,c'$ the number of possible $c$ is bounded by (12), cancelling the denominator $T_{c'}^2$. The total remaining mass over $b,c'$ is $O_{\xi,\lambda,C_0}(\eta_n)=o(1)$. Since $9\xi+\lambda<1/(40\cdot80^2)$, this is a contradiction. This proves (10).

### 5.4. Consequences for independent spectral draws

There is a constant $\kappa>0$ such that
$$
        \Pr\big(n\min(\Lambda_f,\Lambda_h)^4\Lambda_g^2
                                      \ge\kappa\big)\ge\kappa       \tag{14}
$$
eventually. Indeed a positive mass of (1) has $nR_s^4\max(T_c,T'_a)^2$ bounded below by some fixed positive constant. The marginal of $s$ is diffuse. Choose a median $\sigma$ of $R_s$ on this mass so that at least half the mass has $R_s\ge\sigma$ and at least half has $R_s\le\sigma$. On the first part at least a fixed amount of the squared singular mass of $f$ and $h$ lies at or above $\sigma$ by the local definition and the diffuse $s$ marginal. On the second part the maximum of the two outer scales is at least a fixed multiple of $1/(\sqrt n\,\sigma^2)$. At least one of the two sides carries at least half this second part. Its diffuse vertex marginal gives a fixed positive squared mass of $g$ at or above that threshold. Use independence, decreasing the constant if necessary. This argument allows the side of $g$ used to change with $n$.

In particular $\liminf n\min(D(f),D(h))^2D(g)>0$, by independence and lower quantiles (or by Markov on each squared draw before taking the product). More strongly, convergence to zero in probability in (14) suffices for positive lower limit of $K_3^Y$. The same implication holds if the normalized draws multiplied by powers $n^{\alpha_f},n^{\alpha_h},n^{\alpha_g}$ respectively are tight and $2\max(\alpha_f,\alpha_h)+\alpha_g>1/2$. This does not exclude mass on the boundary of this last inequality.

