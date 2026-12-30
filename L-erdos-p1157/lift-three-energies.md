# A strict joint bound for the three internal degree variances

[PROOF, provisional hand proof for independent checking] This supplements [lift covariance](lift-covariance.md). It uses the two incident fields at each fibre, and the two ends of each field. No commutativity, intercalate assumption or estimate for an individual internal Latin table is used.

## 1. Setting and conclusion

Take a full Latin base $s=B(i,j)$ with $m$ vertices per part and fibres $X_i,Y_j,Z_s$ of size $b$. The actual partial table has order $n=mb$ and is fully aligned with this base. Its occupied shadows on $XY,YZ,XZ$ are $F,G,H$ with signs $f,g,h$ obtained by doubling and subtracting one. Suppose the density tends to half, and all three pivots have $o(n^3)$ ordered occupied matched squares including repetitions. Assume the three relative cuts, for example
$$
          \sup_{R,S}\mathbb E_{i,j}
            |\mathbb E_{X_i,Y_j}1_R(x)1_S(y)f(x,y)|=o(1),             \tag{1}
$$
where $R,S$ are actual vertex sets. By [universal adjacent §3](universal-adjacent.md) these hold on every group base, as well as over any base family with the analogous three identity comparisons. Fibre sizes and base orders need not grow at comparable rates.

In base cell $(i,j,s)$ write
$$
 r_i(y)=\mathbb E_{X_i} f(x,y)=\mathbb E_{Z_s}g(y,z),\qquad
 a^Y_{ij}=\mathbb E_{Y_j}r_i(y)^2,\qquad \tau_Y=\mathbb E_{i,j}a^Y_{ij}.
$$
The equality holds because both pair counts are counts of the same actual triples. Use cyclic notation for $X,Z$. Each $\tau$ is four times the mean squared unsigned departure from half. We claim that $\eta=4\cdot10^{-10}$ suffices for
$$
                  \sqrt{\tau_X}+\sqrt{\tau_Y}+\sqrt{\tau_Z}
                               \le 3/2-\eta+o(1).                   \tag{2}
$$
In particular at least one signed second moment is below $1/4$ by an absolute margin. The single-variable bound $37/100$ from lift covariance still applies separately. This does not establish that the three moments vanish.

## 2. Two projections of each sign

In each individual fibre choose a partition and let $P_X,P_Y,P_Z$ denote averaging over the corresponding pieces in that variable. We use a sequence with the following simultaneous properties.

* For each sign $f$ we have $\|P_XP_Y f\|_2=o(1)$, with the analogous estimates cyclically. Indeed for any bounded piece count $L$, use the union of the $a$th pieces over all $i$ and of the $b'$th pieces over all $j$ in (1). Summing the $L^2$ bounds gives the $L^1$ estimate for the doubly projected field. Boundedness gives $L^2$.
* For every $l$, let $f_l,g_l$ be the operators from $Y_l$ to the **whole** of $X,Z$ respectively, with kernels $f(x,v),g(v,z)$ and probability normalizations. We can ensure $\|f_l(1-P_{Y_l})\|_{\rm op},\|g_l(1-P_{Y_l})\|_{\rm op}=o(1)$ uniformly, and cyclically. For every fixed accuracy the bounded partition construction in [triangle lift cap §3](triangle-lift-cap.md) applies to these six fields. Then choose the accuracy going to zero slowly enough for the first property.

In particular the partition at one fibre works for both incident sign fields. Put
$$
 p^Y_f(i,l)=\mathbb E_{X_i,Y_l}(P_Y f)^2,\quad
 p^Y_g(l,s)=\mathbb E_{Y_l,Z_s}(P_Y g)^2,\quad
 P_l=\mathbb E_i p^Y_f(i,l),\quad Q_l=\mathbb E_s p^Y_g(l,s).
$$
Use the analogous notation for other axes. In each base cell the two commuting projections and the first property give
$$
                        p^X_f+p^Y_f\le 1+o(1),                      \tag{3}
$$
where here and below an inequality of arrays with $o(1)$ means vanishing mean positive violation. An approximate equality means vanishing mean absolute error unless otherwise indicated. The exact error allowance in (3) is the local mean square of $P_XP_Yf$.

## 3. Reading one matching twice

Draw $i,k,l$ independently uniform. Put $s=B(k,l)$ and choose $j$ with $B(i,j)=s$. We need
$$
 a^Y_{kj}\ \le\
 \mathbb E_{X_i,Z_s}
     \left(\mathbb E_{v\in Y_l}(P_Y f)(x,v)(P_Y g)(v,z)\right)^2
 \ \le\ p^Y_f(i,l)\,p^Y_g(l,s)                                    \tag{4}
$$
up to mean positive error in the first inequality.

Here is the input from [lift covariance §2, equation (3)](lift-covariance.md), before centering either field. For $K_l=f_l g_l^*$ the integral of $K_l(x,z)$ on the actual matching at $y\in Y_j$ from $X_i$ to $Z_s$ equals $-d_i(y)r_k(y)$ in absolute mean, with matching mass $d_i(y)=(1+r_i(y))/2$. This uses the pivot $Z$ and the relative $XZ$ cut, via [lift reflections (5)–(6)](lift-reflections.md). By Cauchy and averaging in $y$, 
$$
 \mathbb E_{Y_j} d_i(y)r_k(y)^2
                \le\mathbb E_{X_i,Z_s} H(x,z) K_l(x,z)^2+o(1).
$$
On the left the error from replacing $d_i$ by half tends to zero by (1) with a test $r_k^2$ on the column part for each fixed $k$, since $i,j,k$ are independent uniform. On the right expand the square at fixed $l$ and two internal samples, then replace $H$ by half by the $XZ$ relative cut since $i,s$ are independent uniform given $l$. The remaining operator error $\|f_l(1-P_{Y_l})g_l^*\|_{\rm HS}$ is $o(1)$ by §2 and $\|g_l\|_{\rm HS}=1$. All kernels are bounded, so the squares change by $o(1)$ in mean. This gives (4), the last step by Cauchy on $Y_l$.

At fixed $l$, both $(k,j)$ and $(i,s)$ are uniform product pairs. Thus
$$
                 \tau_Y\le \|f_l P_{Y_l} g_l^*\|_{\rm HS}^2
                         \le P_l Q_l.                            \tag{5}
$$
Here the positive errors are averaged in $l$. In particular $\mathbb E_l(P_l+Q_l)\ge 2\sqrt{\tau_Y}-o(1)$. Sum over the three choices of $Y$ and use (3) on the three signs to obtain the non-strict bound $3/2$.

## 4. Consequences of equality

Suppose along a subsequence that the sum of square roots tends to $3/2$. Pass to limits for the three scalar moments and denote the limiting square roots by $\omega_X,\omega_Y,\omega_Z$. All three arithmetic-geometric inequalities from (5) are tight in mean. Thus
$$
                 P_l=Q_l=\omega_Y+o(1)
$$
in mean absolute error. Indeed $\sqrt{P_lQ_l}\ge\omega_Y-o(1)$ in mean positive deficit and the nonnegative arithmetic-geometric gap has mean tending to zero. This also handles a zero limit. By (3) any two $\omega$ sum to at most one. Their total forces all three to equal $1/2$. Consequently each field has
$$
 p^X_f(i,l)+p^Y_f(i,l)=1+o(1),
               \qquad f=P_X f+P_Y f+o_{L^2}(1).                    \tag{6}
$$
The second conclusion follows by the projection identity and the negligible common projection. At each axis the two inequalities of (4) are equalities in absolute mean, since the nonnegative part of each loss has vanishing mean in view of (5) and $P_l,Q_l\to1/2$.

For each $l$ there is a real unit vector $v_l$ on $Y_l$ with
$$
       (P_Y f)(x,y)=A_l(x)v_l(y)+o_{L^2}(1),\qquad
       (P_Y g)(y,z)=C_l(z)v_l(y)+o_{L^2}(1).                      \tag{7}
$$
The errors include the average over $l$. The vectors can be taken uniformly bounded by $4$, with coefficients bounded by one. To prove this, write $L=f_l P_{Y_l}$ and $R=g_l P_{Y_l}$. The positive matrices $L^*L,R^*R$ have traces $P_l,Q_l$, and trace of their product $P_lQ_l+o(1)$ by (5). Off a set of $l$ of vanishing fraction the top eigenvalue of $L^*L$ is at least $1/4$ and differs from $P_l$ by $o(1)$, since the product trace is at most that eigenvalue times $Q_l$. Project onto its top unit eigenvector. The remaining trace of $L^*L$ is negligible and so its contribution against $R^*R$ is negligible too. Hence the same vector captures all but $o(1)$ of $Q_l$. The eigenvector equation gives the bound $4$ since $L^*L$ has kernel bounded by one in probability units. Use the constant unit vector on exceptional fibres. Taking coefficients by inner products proves (7). We use $v_i$ on $X_i$ and $v_s$ on $Z_s$ with the part understood. Write $\mu_i=(\mathbb E_{X_i}v_i)^2$, and similarly in other parts.

## 5. The energies are half even in individual cells, in mean

This step uses saturation at all three axes. For fixed $k,l$ average the equality in (4) over $i$. Then $j$ runs uniformly, whereas $s=B(k,l)$ is fixed. It follows that
$$
         \mathbb E_j a^Y_{kj}=P_l p^Y_g(l,s)+o(1)
                             =p^Y_g(l,s)/2+o(1).                 \tag{8}
$$
On the other hand averaging $f$ in the $X_k$ variable is unchanged by $P_X$. Equation (7) for this variable gives
$$
         a^Y_{kj}=\mu_k p^X_f(k,j)+o(1).
$$
Since the mean of $p^X_f(k,j)$ over $j$ is $1/2+o(1)$ in mean over $k$, (8) gives $p^Y_g(l,s)=\mu_k+o(1)$. Interchange $Y,Z$ with $X$ fixed to obtain $p^Z_g(l,s)=\mu_k+o(1)$ at the **same cell**. This use of (4) in the other orientation is allowed by the three pivot assumptions. Now (6) gives $\mu_k=1/2+o(1)$. Repeating for the other parts shows
$$
                      p^Y_g(l,s)=1/2+o(1)                         \tag{9}
$$
for all six choices, in mean over the indicated pair.

## 6. The obstruction from signs

Use $A=P_X f,B'=P_Y f$ as functions on $X\times Y$. Since $f^2=1$, we have $\mathbb E f^2 A B'=\mathbb E A B'=o(1)$. Replace $f$ by $A+B'$ by (6). The terms $\mathbb E A^3B'$ and $\mathbb E A(B')^3$ vanish in the limit because $A^3$ is $P_X$-measurable, $(B')^3$ is $P_Y$-measurable, and $P_XP_Yf$ tends to zero. We get
$$
                             \mathbb E A^2(B')^2=o(1).             \tag{10}
$$

Call a fibre thin if the fraction of points where its unit vector has absolute value at most $1/8$ is at least $1/8$. From (7), in a cell with two thin ends the approximating sum
$$
                     v_i(x)B_i(y)+A_l(x)v_l(y)
$$
has absolute value at most $1/4$ on a fraction at least $1/64$. Here $B_i$ is the coefficient for $P_X f$. The coefficients have absolute value at most one. Since the sum approximates a sign in $L^2$, two thin ends occur with probability $o(1)$.

Conversely, in any cell with both ends not thin and both coefficient mean squares at least $1/3$, the mean of the squared product of the two rank-one terms is at least
$$
 \left(\mathbb E_{X_i}v_i^2 A_l^2\right)
 \left(\mathbb E_{Y_l}v_l^2 B_i^2\right)
                       \ge \big((1/3-1/8)/64\big)^2 .
$$
By (7) and (9) the coefficient mean squares exceed $1/3$ outside a vanishing fraction of cells. Boundedness lets us use (10) also for the approximating product. Hence two ends not thin also occur with probability $o(1)$.

Draw a uniform base triple $i,j,B(i,j)$. Each pair has its uniform law. With probability tending to one the three pairs would all have opposite thinness statuses. Three binary labels cannot do this. This contradicts equality and proves the absolute gap in (2) by the sequential argument. The next section gives a conservative numerical margin.

## 7. An explicit margin

One may take $\eta=4\cdot10^{-10}$. Set $t=1/50000$ and pass to a subsequence with the sum of the three limiting square roots at least $3/2-t^2$. Below inequalities for means, probabilities and norms allow an additive $o(1)$ as the board grows, with $t$ fixed. The previous proof can be quantified as follows.

**Energies.** The sum of the three nonnegative gaps $\mathbb E(P_l+Q_l)-2\omega_Y$ and the three nonnegative projection losses $1-\mathbb E(p_f^X+p_f^Y)$ is at most $2t^2$ in the limit. By (5), individually,
$$
  \mathbb E(\sqrt{P_l}-\sqrt{Q_l})^2\le2t^2,\qquad
  \mathbb E|\sqrt{P_lQ_l}-\omega_Y|\le t^2,\qquad
  \mathbb E|P_l-\omega_Y|\le 2t.
$$
For the last estimate use $|P_l-\sqrt{P_lQ_l}|\le|\sqrt{P_l}-\sqrt{Q_l}|$. Thus any pair of limiting roots sums to at most $1+4t$, so each is at least $1/2-5t$ and at most $1/2+9t$. In particular
$$
  \mathbb E|P_l-1/2|,\ \mathbb E|Q_l-1/2|\le 13t,\qquad
  \|f-P_Xf-P_Y f\|_2\le\sqrt2\,t.
$$
The second bound uses the negligible common projection. The mean gap from $a^Y_{kj}$ to the rightmost term of (4), in absolute value, is at most $2t^2$, since $\mathbb E|P_lQ_l-\omega_Y^2|\le 2t^2$. In particular the nonnegative trace loss $D_l=P_lQ_l-\operatorname{tr}(L^*LR^*R)$ has mean at most $2t^2$.

**One-dimensional approximation.** Off a vanishing fraction of fibres $\sqrt{P_lQ_l}\ge 0.489$. If $\min(P_l,Q_l)<1/4$ this gives $|\sqrt{P_l}-\sqrt{Q_l}|>2/5$, at cost at most $13t^2$ in probability. On the other fibres the top eigenvalue $\lambda$ of $L^*L$ is at least $1/8$ except on mass at most $64t^2$, since $D_l\ge(P_l-\lambda)Q_l$. For a corresponding unit vector $v$ the two squared residuals in (7) are at most $4D_l$ and $8D_l$. Indeed $D_l\ge\lambda(Q_l-\|Rv\|^2)$ by bounding the other eigendirections by their trace times $Q_l$. Also $\|v\|_\infty\le1/\sqrt\lambda$ by Cauchy in $\lambda v=L^*Lv$. With the constant unit vector on exceptions each squared error in (7) has mean at most $(13+64+16)t^2\le100t^2$, and the displayed vector bound of four still holds everywhere. Use the actual projection coefficients in (7), so the coefficient mean squares differ from the corresponding cell energies by a nonnegative residual in the direction energy minus coefficient square.

**Individual cells.** Replacing $a^Y_{kj}$ by $\mu_k p_f^X(k,j)$ costs at most $21t$ in mean absolute error, by Cauchy on the two averaged functions (cost $20t$) and the residual $100t^2$. Thus $\mathbb E_j a^Y_{kj}$ differs from $\mu_k/2$ by at most $34t$ in mean. Its difference from $p_g^Y(l,s)/2$ is at most $13t+2t^2\le14t$ by (8) with its loss retained. Consequently $\mathbb E|p_g^Y(l,s)-\mu_k|\le96t$. The swapped inequality with the same $\mu_k$ and the $2t^2$ projection loss give $\mathbb E|\mu_k-1/2|\le97t$. Hence the mean absolute deviation of each coefficient mean square from half is at most $194t$. The probability either coefficient in one pair has mean square below $1/3$ is at most $2328t$.

**Final test.** With $A,B'$ from §6, use Cauchy in
$$
    2\|AB'\|_2^2=\mathbb E[((A+B')^2-f^2)AB']+o(1)
                  \le 3\sqrt2\,t\|AB'\|_2+o(1).
$$
Replacing both factors by (7) increases the product norm by at most $50t$, using bounds one and four on the unchanged factors. Thus the product of the approximants has norm at most $53t$. The sum differs from the sign in norm by at most $22t$. The probability of two thin ends is therefore at most $22^2t^2\cdot1024/9\le56000t^2$. The probability of neither thin with both coefficient tests passed is at most $(53t\cdot1536/5)^2$, by §6. The union bound on the three pairs is
$$
              3\left(56000t^2+2328t+(53t\cdot1536/5)^2\right)<1 .
$$
This contradicts the deterministic presence of a same-status pair in each base triple, proving the margin.

## 8. Checks

The [checker](code/check_codex_lift_three.py) verifies the rational allowances of §7, with final union bound $447124803/976562500$, the two-projection identities on 8,704 sign arrays with nontrivial piece sizes, and 1,296 base substitutions across the six orientations of the $S_3$ table. It does not formalize the limit or projection approximation arguments.
