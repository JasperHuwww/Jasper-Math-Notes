# Arbitrary weights on the two available tests

[PROOF, provisional hand proof] This combines the [tensor descent](../tensor-descent.md) of the parallel thread with [visible pivots](visible-pivots.md) and [nested rectangles](../nested-rectangles.md). It localizes the slow spectral decay to **every dense collection of active tests** and allows a signed modification on all positions at which either comparison is available.

## 1. Statement

Use the half regime with $N=O(n^2)$ and assume $K_3^Y=o(1)$. Write $A_b$ for the rows at the matching $b\in Y$ and $P_b:A_b\to Z$ for the actual symbol map. Take arbitrary $D_b\subseteq A_b$ with $\sum_b|D_b|\ge\delta n^2$ for some fixed $\delta>0$. For fixed $C\ge1$ let $R_b$ be real matrices on $X\times Y$ satisfying
$$
 \begin{split}
 R_b(p,s)&=0\qquad (p\notin D_b),\\
 R_b(p,s)&=1\qquad (p\in D_b,\ F(p,s)=H(s,P_b p)=0),\\
 |R_b(p,s)|&\le C .
 \end{split}                                                       \tag{1}
$$
There is no sign condition on the free entries. For every fixed $0<\alpha<1$ and $l=\lfloor n^\alpha\rfloor$,
$$
      \liminf_n\,\frac1n\sum_b\sum_{i\le l}
                        \sigma_i(R_b/n)^2>0.                      \tag{2}
$$
Equivalently any fixed bound on the entries and fixed positive test density admit no such sequence with vanishing average energy in the first $l$ directions. For example, on $D_b$ each of
$$
   -f(p,s),\quad -h(s,P_b p),\quad f(p,s)h(s,P_b p)
$$
is admissible. One may also take $1-W_b(p,s)$ where bounded signed weights $W_b$ are supported wherever at least one of the two comparison tests is available. The supports of those tests for $p\in D_b$ are $F(p,s)=1$ and $H(s,P_b p)=1$, respectively. The weights and the test sets may be chosen from the whole square before sampling.

## 2. Positive restricted correlations on sublinear multiplicities

For a uniform triangle
$$
         (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with missing outer pairs use
$$
         w_a(p)=g(a,P_b p),\qquad
       Q_D=n^{-1}\sum_{p\in D_b} g(p,c)w_a(p).
$$
The normalization here is half the usual $Q$ when all rows of $A_b$ are used. For fixed $\tau>0$ and any $M_n=o(n)$,
$$
  \lim_{\eta\downarrow0}\limsup_n
   \Pr_{\rm triangle}\{m\le M_n,\ |D_b|\ge\tau n,\ Q_D\le\eta\}=0.  \tag{3}
$$

To see this suppose there is a positive mass violating the claim at a single vanishing tolerance on a subsequence. On these triangles the fraction of $D_b$ with $F(p,s)=1$ is $1/2+o(1)$ in probability. Indeed the pair $b,s$ has atoms $O(1/n^2)$, and for each fixed $b$ use the cut estimate on $F$ at $D_b$. On that half $g(p,c)w_a(p)=1$ apart from $o(n)$ errors in mean by [reverse words (6)](../reverse-words.md). Thus the sign product must be negative on almost the entire remaining half. Discard negligible mass to get a uniform $o(n)$ upper bound for exceptions to
$$
                    g(p,c)=f(p,s)w_a(p)\quad(p\in D_b).
$$
Freeze a $b$ with $\Omega(n^2)$ of the retained triangles. The table indexed by $a,s$ with entries $c$ satisfies [nested rectangles §2](../nested-rectangles.md) on $D_b$ in place of its set $A$: a column $s$ contains any label at most once, and a row $a$ at most $M_n$ times. The proof in §§3–4 there needs only positive density of the tested row set. In detail the mean number of entries whose label is active at a fresh middle label into $D_b$ is $\Omega(n^2)$ by the cut bound on $G$, since each symbol occurs at most $n$ times. The first and second rectangle counts and the six sign cancellations use only the table entries and this activation. Testing an identity at the row of a specified symbol still costs $o(1)$ by injectivity at that symbol. The repeated top companions cost $O(M_n/n)$, and positive pairs at them cost $O(M_nN/n^3)$. Both vanish. Thus the product of the four top signs would be at once positive by the table identity and negative because exactly the self sign is positive, as in that proof. This gives (3).

By [visible pivots §7](visible-pivots.md) there is a sublinear cutoff $M_n$ at which a positive fraction of all triangles lie over the $b$ satisfying $|D_b|\ge\delta n/2$. Indeed these $b$ carry $\Omega(n^2)$ middle edges, and the number of such triangles per edge divided by $n$ stays away from zero in the iterated lower-tail sense. Thus (3) supplies a positive mass of triangles with $m\le M_n$ and $Q_D\ge\eta$ for a fixed $\eta>0$. Retain them. As usual retain holes $a,b$ with at least $\rho n$ such occurrences for a sufficiently small fixed $\rho>0$. There remain $\Omega(n^2)$ holes. Each occurrence there is determined by $s$.

## 3. Uniform lower bound for the modified test

Suppose (2) fails along a subsequence. At each retained hole keep **any** sublist still of size at least $\rho' n$ for fixed $\rho'>0$. The hole law can be uniform on any fixed positive fraction of retained holes. Conditional on it draw two independent uniform occurrences $(s,c),(s',c')$. For $p\in D_b$ write
$$
        u_s(p)=g(p,c)w_a(p),\qquad q(p)=\mathbb E_s u_s(p).
$$
The two comparisons in [reverse words (6)](../reverse-words.md) say that except on vanishing total mass $u_s(p)=-1$ implies both tests are absent. Therefore
$$
             -R_b(p,s)u_s(p)=1-u_s(p)-R_b(p,s)
$$
up to negligible mean absolute error. This uses (1) when $u_s=-1$; for $u_s=1$ the equality is automatic. We have
$$
          \mathbb E\, n^{-1}\sum_{p\in D_b}
                      |\mathbb E_s R_b(p,s)|=o(1).               \tag{4}
$$
Indeed at each hole the conditional law of $s$ has density at most $1/\rho'$ in uniform measure. Test it against $R_b/n$ using its operator norm, which tends to zero in mean over the diffuse $b$ marginal by the assumed failure of (2). Also the negative part of $q$ is negligible in mean: on $F(p,s)=1$ the sign $u_s(p)$ is positive up to negligible errors, and this test has probability $1/2+o(1)$ in mean over $p$ by the cut estimate on the selected set of $s$ at each hole.

Let $U_s=-R_b(\cdot,s)g_c/C$ (pointwise multiplication) and $V_s=g_c$. Both have norm at most one. By (4) and independence,
$$
     \mathbb E\langle U_s,V_{s'}\rangle
           =C^{-1}\mathbb E\,n^{-1}\sum_{D_b}(1-q)q+o(1).         \tag{5}
$$
The right hand side is bounded below by a positive constant depending only on $\eta,C$ up to vanishing errors. Indeed on $D_b^+=\{p\in D_b:w_a(p)=1\}$ the expectation of the sum of $q$ divided by $n$ is at least $\eta/2-o(1)$. Expand the indicator and use $\sum_{D_b}g(p,c)=o(n)$ in mean over diffuse $b,c$. On $D_b^+$ put $\theta=\Pr_s(G(p,c)=1)=(1+q)/2$. The set $D^*=\{p\in D_b^+:q(p)\ge\eta/4\}$ has mean relative size at least $\eta/4-o(1)$, giving $v=n^{-1}\sum_{D^*}\theta$ with $\mathbb E v\ge\eta/8-o(1)$. The two-draw common-input estimate in [overlay moments §5](overlay-moments.md) gives
$$
         \mathbb E\, n^{-1}\sum_{D^*}\theta(1-\theta)
                                  \ge\eta^2/128-o(1).
$$
Here each symbol has conditional mass $O_{\rho'}(M_n/n)$, with first marginal $O(1/n)$, so repeated draws and the actual positive angle errors cost $o(1)$ in normalized mean. On $D^*$ one has $q(1-q)\ge(\eta/2)\theta(1-\theta)$. The contribution from outside $D^*$ is bounded below by $-o(1)$ using the negative part estimate. Hence (5) is at least $\eta^3/(256C)-o(1)$ independently of the retained fraction.

## 4. Applying tensor descent

For any fixed $\xi>0$, apply the simultaneous covariance selection of [anchor walk §2](anchor-walk.md) to $U_s,V_s$. The preceding lower bound holds on every fixed fraction of roots. Thus on all but a vanishing fraction of roots the selected conditional mixed mean is at least $\eta^3/(512C)$. The conditional variance can be made arbitrarily small at the start by taking both covariance norms sufficiently small. This gives
$$
             \Pr(\langle U_s,g_{c'}\rangle<\eta^3/(1024C))
                                                   \le\xi+o(1).
$$
The same $\eta$ works for all $\xi$.

For arbitrary orthogonal projections $B_c$ of rank at most $l$,
$$
             \mathbb E\|B_c U_s\|^2
               \le O_\xi(1)\,\frac1n\sum_b\sum_{i\le l}
                                      \sigma_i(R_b/n)^2=o(1).
$$
This follows by the atom bound $O_\xi(n^{-3})$ for each $b,s,c$ and the top eigenvalue sum of the uncentred column covariance at each $b$, since multiplication by $g_c$ preserves norms. The hypotheses of [tensor descent §§3–5](../tensor-descent.md) are met with the new threshold. The argument works for each fixed positive threshold: reduce the feature rank from $n$ by factors $\sqrt l$ in a fixed number of steps, having chosen $\xi$ sufficiently small for that number before forming the selected law. At rank one the constant feature contradicts the small conditional mean estimate there. This proves (2).

## 5. A mean-square version and a matrix certificate for common holes

In (1) we may replace the pointwise bound by
$$
                   n^{-3}\sum_{b,p,s} R_b(p,s)^2\le C^2.         \tag{6}
$$
To prove it, first obtain the fixed positive mass at $Q_D\ge\eta$ in §2. Remove triangles with $\|R_b(\cdot,s)\|_2>C'$ for a sufficiently large fixed $C'$. The pair $b,s$ has atoms $O(n^{-2})$, so the loss is at most $O(C^2/(C')^2)$ and can be made smaller than half the retained mass. Then choose the dense holes and their lists. In §3 the identity with $R_b$ still holds in mean: apply Cauchy–Schwarz on the vanishing set of failures, using the uniform column norm bound on the retained occurrences. The operator bound (4) uses the entire matrix as before. In §3 and §4 normalize $U_s$ by $C'$ instead of $C$. All parts of the descent now hold. This gives (2) under (6).

Here is a dual form. For $b$ and $D\subseteq A_b$, put
$$
        Z_0=\{(p,s):p\in D,\quad F(p,s)=H(s,P_b p)=0\},
         \qquad Z_1=(D\times Y)\setminus Z_0 .
$$
Use the normalized matrix norm $\|T\|^2=n^{-2}\sum_{p,s}T(p,s)^2$, and write $1_Z T$ for restriction by entrywise multiplication. For every fixed $\tau>0,C>0,0<\alpha<1$ and fixed mass allowance $\epsilon>0$, there is $\beta>0$ such that at all but $\epsilon n$ indices $b$ for all large $n$, **every** $D\subseteq A_b$ of size at least $\tau n$ admits a matrix $T$ vanishing off $D\times Y$ with
$$
  \operatorname{rank}T\le\lfloor n^\alpha\rfloor,\quad
  \|T\|\le1,\qquad
   n^{-2}\sum_{(p,s)\in Z_0} T(p,s)
                   \ \ge\ \beta+C\|1_{Z_1}T\| .                  \tag{7}
$$
The exceptional mass is fixed first. The statement allows an arbitrarily small fixed mass, and does not give a single uniform $\beta$ as that mass tends to zero.

Indeed choose $l=\lfloor n^{\alpha/2}\rfloor$. For a single $b,D$ minimize
$$
         \mathcal N_l(R)=
                   \left(\sum_{i\le l}\sigma_i(R/n)^2\right)^{1/2}
$$
over matrices $R=1_{Z_0}+W$ where $W$ vanishes off $Z_1$ and $\|W\|\le C$. This is a compact convex feasible set. Except for at most $\epsilon n$ indices, all these minima at $|D|\ge\tau n$ are bounded below by some fixed $2\beta>0$. Otherwise pass to a subsequence with at least $\epsilon n$ failing indices at a slowly vanishing bound. Use a minimizing matrix at each of them and empty $D$ and zero matrix elsewhere. This contradicts (2) at exponent $\alpha/2$ and (6) at bound $\sqrt{1+C^2}$.

For the specified $b,D$ the norm $\mathcal N_l$ is the support function of the convex hull of matrices of rank at most $l$ and norm at most one on $D\times Y$, in the normalized inner product. Indeed projecting $R$ onto any $l$-dimensional column space and applying Cauchy–Schwarz gives the upper bound, and projecting onto the first $l$ left singular directions attains it after normalization. The convex hull is compact in finite dimension. Separating the feasible set from the open $\mathcal N_l$-ball of radius $2\beta$ gives a supporting functional in that convex hull with minimum at least $2\beta$ on the feasible set. Equivalently this is the finite-dimensional minimax identity for the bilinear pairing. For clarity the normalized separating functional belongs to the convex hull because if it did not, separation from that hull would give a vector where it exceeds the support function, contradicting dual norm at most one.

Write this functional as the expectation of a random matrix in the generating set. Its minimum over the feasible set equals the sum on $Z_0$ divided by $n^2$ minus $C$ times its norm on $Z_1$, by minimizing over $W$. The average of $k$ independent generating matrices is within normalized norm $1/\sqrt{k}$ of the functional for some realization, by the mean squared error. The minimum changes by at most $\sqrt{1+C^2}/\sqrt{k}$. Choose $k$ fixed large enough that this is at most $\beta$. The average has norm at most one and rank at most $kl\le\lfloor n^\alpha\rfloor$ eventually. It is the claimed $T$.

In particular the nonnegative weight $T(p,s)^2$ has rank at most $n^{2\alpha}$ by expanding a sum of rank-one matrices. Its mass on $Z_0$ is at least $\beta^2$ in normalized measure and that on $Z_1$ at most $1/C^2$ times the former, by Cauchy–Schwarz in (7). No entrywise bound on this squared matrix is asserted. The positive signed mean in (7), in addition to the norm bound, prevents the conclusion from being witnessed solely on $o(n^2)$ exceptional entries.

## 6. A uniform obstruction on the actual disagreements

The [ordered descent](../ordered-descent.md) can be used after removing high modes **before** the test is selected. This keeps the lower bound independent of the spectral exponent. It also permits a one-sided test only at the actual disagreements of the sampled triangle.

Fix $\eta>0$, $C_0<\infty$ positive, $M_n=o(n)$ and arbitrary $D_b\subseteq A_b$. For any fixed $\alpha>0$, allow **any** family of real matrices $L_{b,j}$ supported on $D_b\times Y$ for dyadic $j$ with
$$
                      \|L_{b,j}/n\|_{\rm op}\le j^{-\alpha}.
$$
At a triangle use $j=2^{\lceil\log_2 m\rceil}$ and define
$$
    B=\{p\in D_b:g(p,c)w_a(p)=-1\}, \qquad
    e=n^{-1}\sum_{p\in B}(1-L_{b,j}(p,s))_+ .
$$
Then the following event has probability $o(1)$:
$$
 m\le M_n,\qquad Q_D\ge\eta,\qquad
 \|L_{b,j}(\cdot,s)\|_2\le C_0,\qquad e\le \eta^3/1024.           \tag{8}
$$
This uses the original uniform triangle measure. The error $o(1)$ can depend on the fixed exponent. The **constant** in (8) does not. On $D_b=A_b$ we may take $\eta=1/10$ at a cost of $o(1)$ on the sublinear branch by [overlay moments §5](overlay-moments.md).

Suppose (8) holds on a positive mass. Keep $m\ge m_0\to\infty$ by [three reversals §1](../three-reversals.md). Select dense roots and dense lists starting with these occurrences. At each root take
$$
       U_s=-L_{b,j}(\cdot,s)g_c/C_0,\qquad V_s=g_c.
$$
Both vectors are in the unit ball. As in §3, consider arbitrary sublists of fixed positive relative size on any fixed positive fraction of roots. With $L_s=L_{b,j}(\cdot,s)$, we have
$$
            \|\mathbb E_s L_s\|_2\le O(1)\sum_{j\ge m_0}j^{-\alpha}
                              =o(1)                             \tag{9}
$$
uniformly at those roots, summing over powers of two. In fact $s$ specifies the occurrence at the root. Split the density of the uniform sublist relative to uniform $s$ by $j$ without renormalizing it. Each piece has bounded $L^2$ norm. This proves (9) by the operator bound.

On $D_b$ use $q=\mathbb E_s u_s$ from §3, whose negative part is $o(1)$ in mean by that same cut test, hence also in mean square. Pointwise,
$$
 -L_s u_s=1-u_s-L_s+2\,1_{\{u_s=-1\}}(L_s-1).
$$
Multiply by $q$ and average. Against $q_+$ the last term is bounded below by $-2e$ after averaging in $p$. Against $q_-$ its absolute contribution is $o(1)$ in mean by the column bound and Cauchy–Schwarz. The term $-L_s q$ costs $o(1)$ by (9). The rest of the argument of §3 used only $Q_D\ge\eta$, the atom bounds and the two-draw activation estimate. Thus
$$
     C_0\,\mathbb E\langle U_s,V_{s'}\rangle
       \ge \eta^3/256-2\eta^3/1024-o(1)=\eta^3/512-o(1).
$$
This bound holds on every fixed positive fraction of the roots, irrespective of how small the retained fixed fraction of the lists is. Applying the covariance selection of §4 with these vectors gives any fixed bad-pair tolerance $\xi>0$ with one common positive comparison threshold, for instance $\min(1/2,\eta^3/(2048C_0))$.

For clarity, the projection step of [ordered descent (3)](../ordered-descent.md) applies directly. Choose $\Delta=1/r$ with $3\Delta<2\alpha$. At fixed $b,c,j$, for any fixed projection of rank at most $\lceil j^{3\Delta}\rceil$, the uniform mean over $s$ of the squared projected norm of $-L_{b,j}(\cdot,s)g_c/C_0$ is at most
$$
              C_0^{-2}\lceil j^{3\Delta}\rceil j^{-2\alpha}.
$$
Multiplication by $g_c$ preserves norms. The selected $(b,s,c)$ law has atoms $O_\xi(n^{-3})$. Even an adaptive choice among $O_\Delta(1+\log j)$ projections fixed at each $c,j$ costs $o(1)$ after summing the geometric tail, since $j\ge m_0$. With the conditional atom bound $O_\xi(m/n)$, all hypotheses of the prefix argument in §§3–5 of that note hold. Choose $\xi$ small enough **before** the selection for its fixed $r$ steps. The constant feature then contradicts the conclusion at rank zero. This proves (8).

### 6.1. Uniform mass in high modes

Take matrices $R_b$ as in (1), allowing instead the mean-square bound (6). In fact only equality to one on $B$ up to vanishing normalized mean absolute error on the triangles under consideration is needed. Under (1) it follows on $B$ from [reverse words (6)](../reverse-words.md), using Cauchy–Schwarz with (6) and $(b,s)$ diffuseness. For fixed $\alpha>0$ put
$$
   W_{b,j}=(R_b)_{>j^{-\alpha}},\qquad L_{b,j}=R_b-W_{b,j}.
$$
The decomposition uses singular values of $R_b/n$ and restores the original scaling. The column bound for $L$ in (8) holds with arbitrarily small fixed mass loss as $C_0\to\infty$, since projection contracts each column. Thus, for each fixed $\eta,\alpha>0$, except on $o(1)$ triangle mass with $m\le M_n$, $Q_D\ge\eta$, one has
$$
       n^{-1}\sum_{p\in B}(W_{b,j}(p,s))_+\ \ge\ \eta^3/2048.
                                                                    \tag{10}
$$
Indeed $e$ is at most the left side plus the normalized absolute error on $B$. Here (10) holds at the **dyadic** threshold. For the column norm one can use the precise multiplicity:
$$
            \|((R_b)_{>m^{-\alpha}})(\cdot,s)\|_2
                                      \ \ge\ \eta^3/2048.          \tag{11}
$$
Use (10) with exponent $\alpha/2$ and $j\le 2m\le m^2$ for $m\ge2$, then monotonicity of the **norm** under enlarging the projection. No pointwise monotonicity is asserted. For $R_b=-1_{D_b} f$ the assertion (11) initially concerns the restricted matrix. The same proof gives (11) for the full $f$ column itself: decompose $-f$ globally and multiply both pieces by $1_{D_b}$ after decomposition, a diagonal contraction. Likewise apply the row injection at $b$ to a decomposition of $-h^\top$. Hence in [ordered descent (1)](../ordered-descent.md) one may take **one positive constant for every fixed exponent**, with error tending to zero for each such exponent, on the whole sublinear branch. This does not give a predetermined rate for a varying exponent.

