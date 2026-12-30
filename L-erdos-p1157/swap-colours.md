# Antipodal colours visible on the occupied cells

[PROOF, provisional hand proof] This is a necessary condition on partial Latin tables with vanishing odd reversal probabilities. It uses no box or half-density assumption. Throughout use [stationary reversals](stationary-reversals.md), including the subprobability $\pi(v)=D(v)/n^2$. In particular the directed edge measure is $\pi(v)P(v,w)=\Gamma(v,w)/n^2$. The words have common initial row in $X$, letters in $Z$ and final vertices in $Y$.

## 1. Statement

Suppose $K_j=o(1)$ for every fixed odd $j\ge3$ at density bounded below. For every fixed $h\ge1$ there is a grid colouring
$$
          C:X\times Y\longrightarrow\{0\}\ \cup\ \{-1,1\}^h,\qquad
          L=1_{\{C\ne0\}},
$$
such that
$$
 \mathbb E_v F(v)(1-L(v))=o(1),\qquad
 \mathbb E_v\sum_w\Gamma(v,w)1_{\{C(v)\ne-C(w)\}}=o(1).             \tag{1}
$$
In addition, for each word $u\in\{-1,1\}^h$ and any prescribed bounded real grid mask $W$, one may arrange
$$
 \left\|W(1_{\{C=u\}}-2^{-h} L)\right\|_{\square}=o(1).            \tag{2}
$$
Here products are entrywise and the cut norm uses full probability denominators. A fixed finite family of masks is allowed, chosen before the colouring. In particular with $W=F$ the term $L$ on the right in the difference can be replaced by 1. Thus on every row by column rectangle each word gets its fair share of the actual cells up to $o(n^2)$, even though a swap negates **all** the bits. The colour here has no index $p$. It has a different purpose from the ternary extension of the activation.

It suffices to prove the assertions on a further subsequence of every subsequence by minimizing the sum of the finitely many errors. Extract convergence of all fixed squared normalized singular values of $G$. Choose $k=k_n\to\infty$ sufficiently slowly that
$$
  H=V_k,\quad \|H-H_k\|_2=o(1),\quad
  \sqrt k\,\sigma_{k+1}(G)=o(1),\quad
  \lim_{j\to\infty}\limsup_n \|H-H_j\|_2=0,                         \tag{3}
$$
where $V_k$ is the clipped head of $G$ as in stationary reversals. These conditions follow by a diagonal choice from the fixed-profile estimates there. Write $f_p=B_p(G),\ h_p=B_p(H),\ R_p=f_p-h_p$. All have absolute value at most one. A grid value with index $p$ suppressed is a vector in probability $L^2(X_p)$. Brackets $\langle\ ,\ \rangle$ for whole arrays integrate $p$ uniformly and the grid with $\pi$.

## 2. A local compact contribution

We first show that for **any** sequence $0\le W\le1$ of grid weights with $\liminf\mathbb E WF>0$,
$$
        \liminf \langle W f, P h\rangle
                =\liminf\langle W h,P h\rangle>0 .                 \tag{4}
$$
Indeed, the one-step mixed term costs $o(1)$ uniformly in $W$. Write the arms as in [signed six (1)](signed-six-spectrum.md) so $t=P_s a=P_b r$, $z=P_b p$, $w=P_s p$. Here $M_t$ below denotes the matching at $t$ in the notation of odd extension. At fixed $b,s$, $W(a,b)$ is a row multiplier on the $(t,p)$ rectangle. The two matrices $G-H_k$ at $(a,z)$ and $H_k$ at $(r,w)$ have normalized operator and nuclear norms at most $\sigma_{k+1}$ and $\sqrt k$ respectively. Clipping costs $o(1)$ by contraction. This proves the equality.

For every fixed $\alpha>0$,
$$
          \mathbb E_{a,z} G(a,z)1_{\{H(a,z)\le\alpha\}}
                                   \le2\alpha+o(1).              \tag{5}
$$
Use a continuous piecewise linear majorant with values in $[0,1]$ supported on $[0,2\alpha]$. In its pairing replace $G$ by $H$. This is valid since $G-H$ has operator norm $o(1)$ and $H$ admits bounded row and column step approximations to each fixed $L^2$ accuracy by (3). For instance group the rows of a fixed head into a finite net in its row space, using the row norm bound one, and do the same for columns. Block averaging is contractive, so these partitions approximate $H$. The same statement holds after the fixed Lipschitz function. The pairing with $H$ is at most $2\alpha$.

Choose $\omega>0$ with $\mathbb E F1_{\{W\ge\omega\}}$ bounded below. We have
$$
                 \mathbb E F1_{\{W\ge\omega\}} D\ge c>0
$$
eventually by graph triangle removal as in [internal reversals §2](internal-reversals.md). Use actual cells at these grid positions as edge-disjoint triangles in the three shadows, restricting just the $XY$ side. Thus a positive fraction of $(s,a,b)$ have
$$
    W(a,b)\ge\omega,\quad F(a,b)=F(a,s)=1,\quad
    t=P_s a,\quad r=T_b t\text{ defined}.
$$
Require also $H(a,P_b a)>\alpha$ and $H(r,t)>\alpha$. Each of these actual $XZ$ pairs has at most $n$ preimages by Latin uniqueness. By (5), taking $\alpha$ sufficiently small leaves at least $\zeta n^3$ triples for a fixed $\zeta>0$. Call them good.

For each $s$, partition $A_s$ into boundedly many classes by the row type of $a$ in $H$ and column type of $P_s a$ in $H$. Choose the fixed step approximation accurate enough that, after discarding a small row and column exceptional set, within each class
$$
        \|H(a,\cdot)-H(p,\cdot)\|_1\le\epsilon,\qquad
        \|H(\cdot,P_s a)-H(\cdot,P_s p)\|_1\le\epsilon.
$$
This uses the triangle inequality to the approximant on good rows and columns. Take $\epsilon>0$ small in terms of $\alpha,\zeta$ only. Discard classes of size below $\tau n$ for $\tau>0$ sufficiently small in terms of the resulting class count. At least $\zeta n^3/2$ good triples remain by injectivity at $s$.

Given $s$ and a retained class $I$, sum over $a,p\in I$ and $b\in Y$ with weight $1/(n^3|I|)$. The total mass over all $s,I$ is at most one. By Cauchy the mass where both $(s,a,b)$ and $(s,p,b)$ are good is at least $\zeta^2/4$. On these draws,
$$
 \begin{split}
 H(a,P_b p)&\ge H(p,P_b p)-|H(a,P_b p)-H(p,P_b p)|,\\
 H(r,P_s p)&\ge H(r,P_s a)-|H(T_b t,P_s p)-H(T_b t,P_s a)|.
 \end{split}
$$
Each absolute error costs at most $\epsilon$ in the full weighted sum. At fixed $s,a,p$ sum first over $b$, since both $b\mapsto P_b p$ and $b\mapsto T_b t$ are injective. This is the reason for using both types in the class key. At $\epsilon\le\alpha\zeta^2/32$, mass at least $\zeta^2/8$ has both scores at least $\alpha/2$. In the uniform four-coordinate sum for $\langle W h,P h\rangle$ the weights lose at most a factor $\tau$ from below. This gives (4).

The same lower bound squared works at every longer odd time. For $u_p=(W f_p)(P h_p)$ we have $0\le u_p\le W f_p,P h_p$. Hence
$$
  \langle W f,P^{2i+1}h\rangle\ge\langle u,P^{2i}u\rangle
                                      \ge\langle W f,P h\rangle^2 . \tag{6}
$$
No regularity of $W$ was needed in this section.

## 3. Smoothing with even powers

For an array $J_p(a,b)$ define the column quantity $c_Y(J)$ as the mean over $b$ of the squared normalized operator norm of the matrix $\sqrt{D(a,b)}\,J_p(a,b)$ in $(a,p)$ at that $b$. Define $c_X(J)$ analogously with $a$ fixed. The following limits hold for each fixed $i\ge0$,
$$
 c_Y(P^{2i}R)+c_X(P^{2i+1}R)=o(1),\qquad
          \sup_{0\le W\le1}|\langle W h,P^{2i} R\rangle|=o(1).    \tag{7}
$$
In fact, for the unclipped residual $B_p(G-H_k)$ each $b$ slice has normalized operator norm at most $\sigma_{k+1}(G)$. One step by $\Gamma$ interchanges the controlled slice direction. At fixed $a$, each $t$ with $s=M_t a$ defined takes the input slice at $s$ and reindexes $b\mapsto T_b t$ on its rows, with $p$ unchanged. Here $M_t$ is the matching $X\to Y$ at symbol $t$. Average over $t$ and use the converse at fixed $b$. Truncating $P$ to zero out **departures** from $D<\theta$ multiplies the per-step cost by at most $1/\theta$. For the even pairing on the right, $D W$ is a row multiplier at fixed $b$, and the corresponding slice of $B_p(H_k)$ has normalized nuclear norm at most $\sqrt k$.

The weight $\sqrt D$ on the output costs at most one on every slice. In uniform grid norm the starting positions of very small degree can be numerous. At fixed $l$ the truncation error for the bounded input in squared $L^2(\pi)$ is at most $l\theta$ by the stationary path union bound. The cost of returning to the unclipped input in this norm is $o(1)$ by contraction, also for the truncated steps by domination. Now use (3) at fixed $\theta$, then take $\theta\downarrow0$. This proves (7).

Put
$$
     B=(I+P^2)/2,\quad U=B^m R,\quad V=P U,\quad Z=(U-V)/2 .
$$
Choose $m=m_n\to\infty$ sufficiently slowly. In addition to
$$
 c_Y(U)+c_X(V)=o(1),\qquad
 \max_{0\le i\le m}\left(
 |\langle f,P^{2i+1}f\rangle|+
      \sup_W|\langle W h,P^{2i}R\rangle|\right)=o(1),               \tag{8}
$$
we can arrange that
$$
             m\,\langle U,(I-P^2)U\rangle=o(1).                     \tag{9}
$$
For (8) use convexity, (7) and stationary reversals (3). For (9) first extract convergence at each fixed $m$ of $\langle R,B^m R\rangle$. Write $x$ for a spectral value of $B$, in $[1/2,1]$. Since $m(1-x)x^{2m}\le x^m-x^{2m}$, the left side in (9) is bounded by twice the difference at $m,2m$. The fixed limits decrease and are bounded below by zero. A slow diagonal choice works.

All three vector arrays have norms at most one. Under a stationary step $v\to w$,
$$
 \int \|U(v)-V(w)\|^2\,d(\pi P)=\langle U,(I-P^2)U\rangle .
$$
The reversed identity also holds. In particular
$$
      m\int \|Z(v)+Z(w)\|^2\,d(\pi P)=o(1).                        \tag{10}
$$

## 4. The occupied cells have nonvanishing norms

We claim
$$
 \lim_{\epsilon\downarrow0}\limsup_n
            \mathbb E_v F(v)1_{\{\|Z(v)\|\le\epsilon\}}=0.          \tag{11}
$$
Otherwise extract a subsequence and use a grid weight $W=\psi(\|Z\|)^2$ with $\psi$ equal to one up to $\epsilon$, zero from $2\epsilon$ onwards and linear in between. In (4) the lower bound stays uniform for all sufficiently small fixed $\epsilon$ on which the exceptional mass is bounded below. This follows from the proof with $\omega=1/2$ and the same thresholds, or by diagonal selection of contrary weights.

Write $w=\sqrt W$. By (10), $m\langle w,(I-P)w\rangle_\pi=o(1)$ for each fixed $\epsilon$. For $i\le m$ we have
$$
 \int (w(v)-w(v'))^2\,d(\pi P^{2i})
      \le4i\langle w,(I-P)w\rangle_\pi=o(1)
$$
by $1-x^{2i}\le2i(1-x)$ on $[-1,1]$. Since $|R_p|\le1$,
$$
 \langle W f,P^{2i} R\rangle
    =\langle wR,P^{2i}(wR)\rangle+o(1)\ge-o(1)
$$
uniformly by (8) and Cauchy. On odd powers (6) and (8) give
$$
 \langle W f,P^{2i+1}R\rangle
       \le o(1)-\langle W f,P h\rangle^2 .
$$
Thus $2\langle W f,Z\rangle\ge\langle W f,P h\rangle^2-o(1)$ while the left side is at most $4\epsilon$. Choose a sufficiently small fixed $\epsilon$ to contradict (4). This proves (11).

## 5. Removing correlations even on a common row or column

For a bounded vector field $J$ abbreviate
$$
     A_X(J)=\mathbb E_{a,b,b'}D(a,b)D(a,b')
                  \langle J(a,b),J(a,b')\rangle_p^2 ,
$$
and define $A_Y$ by fixing $b$ instead. For each fixed $a$ the inner quantity integrated in $b,b'$ is a squared Hilbert-Schmidt norm of a Gram operator. It is at most its operator norm times its trace, the latter at most one. Hence (8) gives $A_X(V)+A_Y(U)=o(1)$.

We also have $A_X(U)=o(1)$. Fix $a$, write $U_b=U(a,b)$ and let $I_b(r)$ indicate that $(a,b)$ admits a move to row $r$. Then
$$
 \mathbb E_{b,b'}\langle U_b,U_{b'}\rangle_p^2 D(a,b)D(a,b')
 \le\mathbb E_{r,b,b'}\langle U_b,U_{b'}\rangle_p^2 I_b(r)I_{b'}(r).   \tag{12}
$$
This is Jensen for the squared norm of $\mathbb E_b I_b(r) U_b\otimes U_b$, since $\mathbb E_r I_b(r)=D(a,b)$. Average also in $a$. Replace $U_b$ and $U_{b'}$ at actual moves by $V(r,s),V(r,s')$, with error $o(1)$ from §3 since each single move marginal is dominated by $\pi P$. For fixed $a,r$ the map $b\mapsto s=M_{P_b r} a$ is injective. After substitution the two new grid marginals are dominated by $\pi$. Dropping draws where either has $D<\theta$ costs at most $2\theta$, and the remaining sum is at most $A_X(V)/\theta^2$. Let $\theta\downarrow0$.

For $A_Y(V)$ the argument uses a common destination column $s$ and the injective map $a\mapsto r=T_b P_s a$ at fixed $b,s$, giving $A_Y(V)=o(1)$ as well. The same two bounds follow for $Z$ by the triangle inequality for the Schatten fourth norm in each weighted slice, or by Cauchy for the two mixed Gram kernels. The independent-pair average also tends to zero by Jensen applied to the mean of $D(v)Z(v)\otimes Z(v)$, conditioning first on a row.

## 6. Rounding and colour balance

For a fixed small $\epsilon>0$ discard vertices of $D<\epsilon$, and those of $\|Z\|\le t$ for a threshold $t\in[\epsilon,2\epsilon]$. Use $L$ for the remaining indicator. The first loss on $F$ tends to zero as $\epsilon\downarrow0$ after $n\to\infty$ by the same graph removal argument as in §2. The second does so by (11). The edge mass with just one endpoint retained is at most $2\epsilon+o(1)$ for some such threshold. Indeed the degree discard costs at most $2\epsilon$ at the two ends. For the other discard, average over the threshold and use $|\|Z(v)\|-\|Z(w)\||\le\|Z(v)+Z(w)\|$ with (10).

On retained vertices let $e(v)=Z(v)/\|Z(v)\|$. For each of $h$ independent standard Gaussian vectors in orthonormal coordinates of $L^2(X_p)$ take the bit given by the sign of its scalar product with $e(v)$. Else put $C=0$. On a retained edge the probability of failing to negate a bit is the angle between $e(v)$ and $-e(w)$ divided by $\pi$ (here the circle constant), by rotation symmetry in their span. This is at most $\|e(v)+e(w)\|/2\le\|Z(v)+Z(w)\|/\epsilon$. Thus at fixed $\epsilon$ the further expected edge loss is $o(1)$.

For the cut tests take four corners of an independent uniform ordered grid rectangle, sampled with replacement. Among draws with all four retained, all six off-diagonal entries of the Gram matrix of the four $e$ vectors are $o(1)$ in probability in the full denominator. Indeed each squared error contributes at most $\epsilon^{-6}$ times the corresponding weighted estimate of §5. This includes pairs on one line. Consequently the expected product at the four corners of
$$
                 W(v)\left(1_{\{C(v)=u\}}-2^{-h} L(v)\right)
$$
tends to zero. If any corner is discarded the product vanishes. Otherwise the Gaussian scalar products for each bit have covariance the four-by-four Gram matrix. As it tends to identity their signs converge in law to independent fair signs, for instance by coupling through the positive matrix square root and using zero Gaussian mass at zero. The deterministic mask stays bounded. By two Cauchy applications the rectangle mean bounds the fourth power of the cut norm, so its expectation controls all the finitely many requested tests. Choose a realization by minimizing the sum of these fourth powers and the further edge loss. Let $\epsilon$ decrease sufficiently slowly. This proves (1)–(2).

## 7. A deterministic obstruction and its scope

In particular, on every dense sequence with simultaneous vanishing there must be a positive-density union of disjoint classes paired by the moves, each individual class of size $o(n^2)$, covering almost every occupied position. In fact one may use $h=h_n\to\infty$ slowly and ensure
$$
 \sum_{u}\left\|W(1_{\{C=u\}}-2^{-h}L)\right\|_\square=o(1)
$$
for $W=1,F$ and any given finite list. Use (1)–(2) successively at fixed $h$. Group each antipodal pair into an unoriented class. In full units the total edge mass leaving its unoriented class from any coloured position, summed over all positions and including entry to the discarded region, is $o(1)$. Each class has vanishing maximum density by the full rectangle test with $W=1$.

Hence it suffices to rule out even these unoriented classes on the original grid to get eventual positivity of odd reversals. For example, suppose there are fixed $\alpha,\beta>0$ and marks $A\le F$ of density bounded below such that for every $U$ of size at most $\alpha n^2$,
$$
      \mathbb E_v 1_U(v)\sum_w\Gamma(v,w)1_{U^c}(w)
                  \ \ge\ \beta\,\mathbb E_v 1_U(v) A(v).
$$
A sum over the classes contradicts (1). The same proof allows total mass $o(1)$ of deleted grid edges before this condition. The implication for all sufficiently large fixed odd lengths uses [odd spectrum (7)](odd-spectrum.md) to pass to simultaneous vanishing on a contrary subsequence. With a subcubic box direction these lengths give the distinct signed relation supports counted there.

This argument does not prove such expansion for arbitrary partial Latin tables. It does not give uniformity inside a growing list of masks chosen after the colouring or along pairs of positions specified by a common symbol. In particular (2) alone gives no replacement on the swap edges themselves.

[DATA] [Checks](code/check_codex_swap_colours.py) verify 180 local odd return inequalities, 2,620 good resampled pairs, the smoothing differences and 20,306 common moves in both directions on 60 small boards. Of these moves 15,262 use distinct starting positions. The tests include the exact weight losses. They do not prove the diagonal extractions or the Gaussian limiting argument.

## 8. Endpoint loads after arbitrary path deletion

Here is a further consequence using the unrounded vectors. Write $a_i=\lim_n\sigma_i(G)^2$ along the extracted profile. Allow any integer sequence $1\le j_n\le n$ such that
$$
      \lim_{k\to\infty}\limsup_n
           \sum_{k<i\le j_n}\sigma_i(G)^2=0.                        \tag{13}
$$
Under simultaneous vanishing as in §1, fix $l\ge1$. Consider the paths $v_0,\ldots,v_l$ of $l$ defined moves with at least one occupied grid position on the path. Give each path **any** weight in $[0,1]$. Let $N(v,w)$ be the sum of those weights at the ordered endpoints $v,w$. At each fixed $C<\infty$,
$$
          \frac1{n^{l+2}}\sum_{v,w}N(v,w)
             1_{\{N(v,w)\le C n^{l-2} j_n\}}=o(1).                  \tag{14}
$$
These are weights in the surviving list itself. Neither the path selection nor the rank sequence enters the construction of the vectors. A path is specified by its initial grid position and the symbols of its moves. Its endpoints here are grid positions, not individual vertices or triangle tips.

For a proof put $\Psi(v)=\sqrt{D(v)}\,Z(v)$, with values in probability $L^2(p)$ and uniform domain normalization. Use it also as a matrix with those probability norms, that is, divide its entry array by $n^{3/2}$ when taking ordinary singular values. The sum of its first $j_n$ squared singular values is $o(1)$. Indeed $Z=(I-P)B^m R/2$ acts on the grid side by a contraction in $L^2(\pi)$. Thus the lift bound [signed six (7)](signed-six-spectrum.md) and clipping bound this sum by
$$
             \left(\sqrt{\sum_{k_n<i\le k_n+j_n}\sigma_i(G)^2}
                         +o(1)\right)^2 ,
$$
where $k_n$ is the choice in (3). For any fixed $K$ and $k_n\ge K$, the sum inside is at most the sum from $K+1$ to $K+j_n$. If $j_n$ diverges, use (13) with $K$ large and pay $K/(j_n+1)$ for the extra terms. A bounded $j_n$ costs at most $j_n/(k_n+1)$. This proves the assertion by subsequences.

All unweighted path and position marginals below are taken with the full denominator $n^{l+2}$. Each step has measure dominated by $\pi P$ since $\Gamma$ is doubly substochastic. Hence $Z(v_0)=(-1)^l Z(v_l)+o_{L^2}(1)$ by (10), and the same holds between any two slots with their distance parity. Each position marginal is dominated by $\pi$, so either endpoint having $D<\theta$ costs at most $2\theta$. By (11), the presence of at least one occupied position now gives
$$
  \lim_{\alpha\downarrow0}\limsup_n n^{-l-2}
       \sum_{v,w}N(v,w)
       1_{\{(-1)^l\langle\Psi(v),\Psi(w)\rangle_p\le\alpha\}}=0 .    \tag{15}
$$
Use a union bound over the finitely many possible occupied slots.

To apply (15), write $K(v,w)=\langle\Psi(v),\Psi(w)\rangle_p$. Its expansion as a positive semidefinite kernel on the uniform grid has eigenvalues $\lambda_i=s_i(\Psi)^2$ with sum at most one. Split it at rank $A j_n$ for a fixed positive integer $A$. The head has mean diagonal at most $A\sum_{i\le j_n}\lambda_i=o(1)$ and hence mean absolute value $o(1)$ under the path endpoint law, by endpoint domination and positivity. The tail has squared uniform norm at most $1/(A j_n)$. On the event in (14) the path endpoint density relative to uniform ordered pairs is at most $C j_n$. Thus the tail second moment there is at most $C/A$. Apply (15), first increasing $A$ at fixed $\alpha$, then reducing $\alpha$. This proves (14) uniformly over all prior deletions.

In particular the unweighted endpoint law on paths hitting an occupied position is supported up to negligible mass on $o(n^4/j_n)$ ordered pairs by a slow diagonal choice in (14). The same small set works for all further deletions and can be shared by any fixed finite list of lengths. For $l=2$ these multiplicities are the actual two-step codegrees restricted to surviving paths. In contrast [correlated six](correlated-six.md) only assumes vanishing at length three and yields a positive fraction at a scale which can include a fixed amount of escaping mass. The upper bound on the number of ordered pairs in the present result does not by itself contradict the lower bound above every fixed multiple of $n^3$ in binary six.

[DATA] [Endpoint checks](code/check_codex_correlated_six.py) include 672 filtered endpoint comparisons for lengths one through four, with fractional weights and full path denominators.
