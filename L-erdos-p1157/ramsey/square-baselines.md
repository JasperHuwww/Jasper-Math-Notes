# A second moment before the posterior tilt

[JOINT PROOF, provisional hand proof] Use [tip costs §§1–3](tip-costs.md), [angle Gram §§1–2](angle-gram.md) and [sublist centres §2](sublist-centres.md). We pay the squared baseline error at the original row law, keeping the charge when the number of good occurrences per row is small. This gives another sufficient condition for arbitrary quarter deletion.

## 1. Statement

Use the half regime with $N=o(n^3)$, $R=1+N/n^2$ and $v_*=n/R$. Assume $K_+=o(1)$ in [centre split §1](../centre-split.md) with output $Y$. Let $M$ denote the number of triangles
$$
      (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0 .
$$
Use the original uniform triangle law and the score $Q_\tau=2\mathbb E_pF(p,b)g(a,P_b p)g(p,c)$. A tip is the outer triple $(a,b,c)$. Let
$$
 m_a(p)=2\mathbb E_s F(a,s) f(p,s)g(p,P_s a),\qquad
 x^2=\mathbb E_{a,p}m_a(p)^2,\quad d_X=\mathbb E_{a,p}|m_a(p)|.
$$
Use $y^2,d_Z$ for the dual statistics with $X,Z$ interchanged. The new parameter is
$$
                        U=\frac{x+y+\sqrt{d_X}+\sqrt{d_Z}}4 .
$$
For any fixed $C>0$, set $T=\lfloor C v_*^\gamma\rfloor$. For a score threshold $k\ge0$ let $C_T$ be the exact cost of destroying all survivors with $Q_\tau>k$ and remaining tip multiplicity above $T$. Since the score is constant on tips, this cost is the sum of $(m(\omega)-T)_+$ over the good tips. Put $p=1-C_T/M$. For every fixed $L>0$ we obtain
$$
 \boxed{\quad
     \phi(p)/3\le p\max\{k,3.10\sqrt\gamma\}+L U^2+J(L)+o(1),
 \quad \phi(p)=\max\{(2p-1)_+^2,3p-2\}.\quad}                      \tag{1}
$$
Here
$$
 \Psi_L(q)=\max_{0\le t\le1}\{(1-2q)t-Lqt^2\},\qquad
 J(L)=\tfrac72\int_0^{2/7}\Psi_L(q)\,dq .
$$
In particular $\limsup U\le .0102$ suffices for arbitrary deletion of one quarter with $k=1/20$ and $\gamma=1/4000$. A positive fraction of the **original** list then survives with both properties, uniformly over the deletion. The assumption holds for example if $\limsup\max(x,y)\le .0004$. This is a fixed positive tolerance on the input biases. The two smallness assumptions in this paragraph are sufficient only.

## 2. A masked square estimate

For any real occurrence weights $|w|\le1$ let
$$
 \begin{split}
 \chi&=H(b,z),\qquad p_z=T_b z,\qquad L_0=g(a,z),\\
 X_\tau(p_z)&=
   \begin{cases}
     f(p_z,s)&g(p_z,t)=1,\\
     h(s,z)&g(p_z,t)=-1 ,
   \end{cases}\\
 B_w(a,z)&=\mathbb E_{\tau\mid a}[2 w_\tau\chi X_\tau(p_z)] .
 \end{split}
$$
Undefined terms are zero, $z$ is fresh uniform, and the conditional law in $B_w$ is the **unweighted** row law. Take its squared norm over the original row marginal and $z$. We claim
$$
 \|B_w\|_2\le(\sqrt{d_X}+\sqrt{d_Z})/2+o(1) \quad (|w|\le1),\qquad
 \|B_w\|_2\le U+o(1) \quad(0\le w\le1).                             \tag{2}
$$

To see the second bound from the first, use $2B_w=B_1+B_{2w-1}$. By [hidden centres (3)](hidden-centres.md), $|B_1|$ is bounded up to mean positive excess by the half sum of the two absolute bias averages at the endpoints. All terms are bounded and the row marginal differs from uniform by $o(1)$ in total variation, so $\|B_1\|_2\le(x+y)/2+o(1)$ by Jensen.

For the first bound, the triangle count at $a$ divided by $n^2$ is $1/8+o_{L^1(a)}(1)$ as in hidden centres §2. Use the normalization $8/n^2$ and uniform $a$, at negligible cost in $L^2$ by boundedness. Expand $2X=f+h+g(p_z,t)(f-h)$. The two linear terms have negligible $L^1(a,z)$ norm by the proof of [sublist centres (4)](sublist-centres.md), testing by the sign of the sum. They are bounded, so the same holds in $L^2$.

### 2.1. The first product

For $F(a,s)=1$ write $u_{as}(p)=f(p,s)g(p,P_s a)$. The first product term is
$$
 2\mathbb E_b(1-F(a,b))H(b,z)\,V_{ab}(T_bz),\qquad
 V_{ab}(p)=4\mathbb E_s F(a,s)H(b,P_s a)w_{abs}u_{as}(p).
$$
Use the key $a,b,s$ and pad $w$ by zero when the triangle is absent. The outer weights without the 2 sum to $1/4+o_{L^1(a,z)}(1)$ by the cuts. Hence the squared norm is at most
$$
 \mathbb E_{a,b,p}(1-F(a,b))F(p,b)V_{ab}(p)^2+o(1).
$$
Expand the square and average over $p$ **before** bounding the two signed weights. At fixed $a,s,s'$ the replacement of $F(p,b)$ by $1/2$ costs $o(1)$ in mean absolute error over $b$ by the cut of $F$ against $u_{as}u_{as'}$. Bound $|w_{abs}w_{abs'}|$ by one. The new upper bound is
$$
 8\mathbb E_{a,b,s,s'} (1-F(a,b))F(a,s)F(a,s')
    H(b,P_s a)H(b,P_{s'}a)|C_a(s,s')|+o(1),
 \qquad C_a(s,s')=\langle u_{as},u_{as'}\rangle .
$$
At fixed $a,s'$ the cut of $H$ and injectivity in $s$ allow the first $H$ to be replaced by $1/2$. Exchange $s,s'$ for the second replacement. Average $1-F(a,b)$ in $b$ by the degrees. The result is
$\mathbb E_{a,s,s'}F(a,s)F(a,s')|C_a(s,s')|+o(1)=d_X/4+o(1)$ by [angle Gram (5)](angle-gram.md) with the absolute value and global skew of $m$. That formula uses only the occupied comparison.

### 2.2. The other product

After $-g(p_z,t)=g(r,z)$ by the angle at $b$, use the key $a,s,b$ with $t=P_s a$. The integrated error vanishes by the charge in sublist centres. As in its (5), expand $2H(b,z)$ against $g(T_b t,z)$. The term containing no $h(b,z)$ is negligible in $L^2$ by the cut of $g$ at fixed $t,s$, varying $b,z$, and boundedness. With $u'_{tb}(z)=h(b,z)g(T_b t,z)$, the remaining term is
$$
    \mathbb E_s F(a,s)h(s,z)\,V'_{at}(z),\qquad
    V'_{at}(z)=4\mathbb E_b H(b,t)(1-F(a,b))w_{atb}u'_{tb}(z),
$$
where $s=M_t a$ is recovered in $w_{atb}$. Cauchy in $s$ and the row degrees bound the squared norm by
$$
             \tfrac12\mathbb E_{a,t,z}G(a,t)V'_{at}(z)^2+o(1).
$$
Expand, integrate in $z$ and take absolute values as above. The upper bound becomes
$$
  8\mathbb E_{a,t,b,b'}G(a,t)H(b,t)H(b',t)(1-F(a,b))(1-F(a,b'))
                                     |C'_t(b,b')|+o(1).
$$
At fixed $t,b'$ remove the first missing incidence by the cut of $F$, and then remove the second one. Average $G(a,t)$ in $a$. The dual angle Gram gives $d_Z/4+o(1)$. The triangle inequality proves (2). The distinct order of averaging at these two pivots is essential for weights inspecting the full triangle.

## 3. Opposite-sign charge in the original row law

Take $w$ the indicator of any sublist whose tip multiplicities are at most $T$. Write $p_a=\mathbb E[w\mid a]$, $S_a=\mathbb E[wQ_\tau\mid a]$, $U_a^2=\mathbb E_z B_w(a,z)^2$, all before conditioning on membership. At every fixed $L>0$ we have
$$
     \mathbb E_a\left[S_a-3.10p_a\sqrt\gamma-LU_a^2-J(L)\right]_+
                      =o(1).                                      \tag{3}
$$
This symbol $U_a$ here is a scalar. We explain both the conditional estimate and why its division by $p_a$ causes no loss.

On a contrary positive mass of rows violating by a fixed margin, $p_a$ is bounded below by the margin divided by two. Require their original triangle degrees at least $n^2/16$ by typicality. Bin $p_a,U_a^2$ to sufficiently small fixed mesh and take a violating bin of positive mass. In the rest of the proof let $p_0>0$ be a representative bin value of $p_a$. All continuous estimates on this bin may incur an arbitrarily small error by the mesh, chosen at a fixed lower bound for $p_a$. Draw a uniform retained triangle in this bin. Its law given $a$ is the restricted channel to $(b,c)$. The row atoms are $O(1/n)$, and the atoms of $b$ at each row are $O(1/n)$ by the key $a,b,s$. Also $I(a;b,c)\le\gamma\log v_*+O(1)$. Indeed the joint density of $(a,b,c)$ against uniform product is at most a fixed constant times the multiplicity bound. Relative entropy against this product majorizes the mutual information. The case $T=0$ is vacuous.

Use [posterior probes §2 (3)–(5)](../posterior-probes.md) with $K=v_*^\alpha$, $0<\alpha<1$, and penalty $\gamma'>\gamma/\alpha$. At fixed heavy tolerance $\eta$ the unrewarded messages and their light rows have joint probability bounded below by $(1-\eta)(1-\gamma/(\alpha\gamma'))-o(1)>0$. Condition once on this event. Given a message $u$ the light posterior has maximum atom $O(v_*^\alpha/n)=o(1/R)$ and its averaged marginal has atoms $O(1/n)$. Every conditional channel at a row is unchanged. The mean score is now the mean of $S_a/p_a$ in this law, so a strict lower bound on every bin row persists. The squared error at each such row is still exactly $U_a^2/p_a^2$ for the conditional baseline.

For a fresh uniform symbol $z$ let $Y=2\chi g(T_b z,c)$ and use $L_0=g(a,z)$. By [centre split (3)](../centre-split.md) and the angle at $b$,
$$
     L_0\mathbb E[Y\mid a,z]\ge B_w(a,z)/p_a
$$
up to negligible integrated negative excess. The restriction to the bin and light law has bounded density at fixed parameters. All variables are bounded on this bin. Thus
$$
  \mathbb E [-L_0\mathbb E(Y\mid a,z)]_+^2
                         \le\mathbb E_a U_a^2/p_a^2+o(1).           \tag{4}
$$
All expectations here use the new law. The probe remains independent before evaluating these functions.

At each message and probe set $\nu=\mathbb E[L_0\mid u,z]$, $s=\operatorname{sign}(\nu)$ with positive tie, $q=(1-|\nu|)/2$. Write $\bar y=\mathbb E[Y\mid u,z]$ and $y_-=\mathbb E[Y\mid u,z,L_0=-s]$. Use a fixed cutoff $q\ge\lambda>0$. The exact identity
$$
          \mathbb E[L_0Y\mid u,z]=\nu y_-+s(\bar y-y_-)
$$
allows a direct tilt onto the minority. For completeness, if the light mass in the full unrewarded posterior is $l\ge1-\eta$, keep the heavy part and condition just the light part on $L_0=-s$. The input divergence is $l\log(1/q)$. By the contraction of the optimizer and the ternary output map the output divergence is at most $\gamma' l\log(1/q)$. Both old and tilted activations are $1/2+o(1)$ in integrated absolute error, by the cut of $H$ against the bounded-density $b$ law at every row. At cutoff the change of posterior has density at most $1/\lambda$, so the same error bound applies after the tilt. The actual change in output mean is $l(y_--\bar y)$. By conditioning the divergence on activation and applying binary Pinsker, its lower bound is $l^2(y_--\bar y)^2/4$ up to vanishing integrated error. Indeed for activation probabilities $d',d$ the two conditional binary means on the scale $[-1,1]$ are the respective full means divided by $2d',2d$, and the active divergence has coefficient at least $d'/2$ on the square of their difference. Exceptional activations bounded away from $1/2$ have vanishing mass. By [hidden centres (7)](hidden-centres.md) and Cauchy, the second term costs at most
$$
              2\sqrt{2.4\gamma'/(1-\eta)}+o(1).
$$
The discarded probes cost $O(\lambda)+o(1)$. Ultimately the coefficient $2\sqrt{2.4}<3.10$ suffices.

On the retained probes set $t=\min(1,[s y_-]_+)$ and use zero elsewhere. Clipping costs $o(1)$ by the same activation estimate. Conditional Jensen on the minority branch and (4) give
$$
          \mathbb E qt^2\le\mathbb E_a U_a^2/p_a^2+o(1).
$$
The first term therefore costs at most
$$
    \mathbb E (1-2q)t
       \le Lp_0\,\mathbb E_a U_a^2/p_a^2+\mathbb E\Psi_{Lp_0}(q)+o(1).
$$
For any fixed $h>0$ the function $\Psi_h$ is convex decreasing. By [hidden centres (5)–(7)](hidden-centres.md), every event of mass $d$ integrates $q$ to at least $d^2/7-o(1)$. Hence $\mathbb E\Psi_h(q)\le J(h)+o(1)$. In detail, for any $r$, apply the event bound to $q<r$ and maximize $rd-d^2/7$ over $0\le d\le1$. This gives the expectation of $(r-2u/7)_+$ for uniform $u\in[0,1]$. Approximate the convex decreasing function on $[0,1/2]$ by piecewise linear ones, which are constants plus nonnegative sums of these hinge functions. This proves the claim without any tail-density regularity.

Finally $p_0 J(Lp_0)\le J(L)$, since $p_0\Psi_{Lp_0}(q)$ restricts the optimization defining $\Psi_L(q)$ to $0\le t\le p_0$. Multiplying the bin estimate by $p_0$, the first charge becomes at most $L\mathbb E_a U_a^2$ up to the mesh and the remaining charge is at most $J(L)$. Both statistics are binned. Let the order tend to infinity before taking the cutoff and heavy tolerance down to zero, $\gamma'$ down to $\gamma/\alpha$ and $\alpha$ up to one. This contradicts the violation at sufficiently small mesh, proving (3). In particular no averaged conditional energy was estimated by paying a reciprocal survival probability.

## 4. Threshold and constants

Delete the minimum cost only at the tips with score above $k$. The remaining high-score sublist has tip counts at most $T$. Apply (3) just to its indicator and use (2), always paying in the original row measure. Other survivors have score at most $k$. The entire remaining list of fraction $p$ has normalized score sum at least $\phi(p)/3-o(1)$ by [cycle surplus (4)](cycle-surplus.md) on the full label set. This proves (1).

For $q_0=1/(2+2L)<2/7$ the integral is explicit,
$$
 J(L)=\frac72\left[
  q_0-\frac{2+L}{2}q_0^2+
 \frac{\log((2/7)/q_0)-4(2/7-q_0)+2((2/7)^2-q_0^2)}{4L}
               \right].
$$
Indeed the optimizing $t$ is one below $q_0$ and $(1-2q)/(2Lq)$ above it. At $L=160$ we have $J(L)<.02758$. With $U\le .0102+o(1)$, $k=.05$, $\gamma=1/4000$, the right side of (1) at $p=3/4$ is at most $.0375+160(.0102)^2+.02758+o(1)<1/12-.0015+o(1)$. For $p\ge3/4$ the linear bound $\phi(p)\ge 3p-2$ only increases the strict margin. Consequently $\liminf C_T/M>1/4$. The exact deletion bound [tip costs (1)](tip-costs.md) yields the asserted positive proportion after any quarter deletion, with multiplicity counted in the retained list.

By [hole Gram (5)](hole-gram.md), an alternative sufficient condition is that both input orientations satisfy
$$
           \limsup\frac{16}{n^4}\sum_\lambda r_\lambda c(\lambda)
                            \le1.6\cdot10^{-7}.
$$
Indeed in each direction the signed statistic majorizes the bias second moment up to vanishing error. No such numerical bound is presumed on actual half-regime hosts.

### 4.1. Other tolerances and the quadratic case

Let $u_0=1$ generally and $u_0=7/9$ under the extra condition $N=O(n^2)$ as in [label cycles §6.2](label-cycles.md). By the original score lower bound and the bound on the positive excess above $u_0$, the left side in (1) can also be replaced by $1/3-u_0(1-p)$. Use this linear inequality at $p=3/4$. The following four margins are strict. Each row gives the simultaneous score and multiplicity conclusion on the full unmarked list after arbitrary quarter deletion, if $\limsup U$ is at most the indicated bound.

| $u_0$ | $k$ | $\gamma$ | $L$ | bound for $U$ | lower bound for the margin |
| --- | --- | --- | --- | --- | --- |
| $1$ | $1/20$ | $1/4000$ | $160$ | $.0102$ | $.0015$ |
| $1$ | $1/250$ | $1/10^6$ | $90$ | $.019$ | $.004$ |
| $7/9$ | $1/20$ | $1/4000$ | $65$ | $.026$ | $.0015$ |
| $7/9$ | $1/250$ | $1/10^6$ | $45$ | $.035$ | $.007$ |

Indeed $3.10\sqrt\gamma\le k$ in every row. The margin is $1/3-u_0/4-3k/4-LU^2-J(L)$ at the stated bound. Its positive lower bound at $3/4$ gives a lower bound for $\liminf C_T/M-1/4$ by division by $u_0-k$. This also bounds the surviving good mass after a quarter deletion by [tip costs (1)](tip-costs.md). Each conclusion uses $T=\lfloor C v_*^\gamma\rfloor$ with any fixed $C>0$. No count at a larger prescribed exponent is inferred.

### 4.2. Consequences of failure

As an example, suppose a sequence of quarter deletions leaves only $o(M)$ good survivors at $k=1/20$, $\gamma=1/4000$ and some fixed $C>0$. Then $\liminf U>.0102$ by the strict margin, so after extraction at least one of $e_X=x^2,e_Z=y^2$ has lower limit strictly above $1.6\cdot10^{-7}$. In that orientation [hole Gram §2](hole-gram.md) forces positive signed mass on repeated actual rectangle words at scale $1/\Gamma$. Moreover the full octahedral average in [mixed to full §4](mixed-to-full.md) stays positive there. Otherwise its pair-test consequence with factors $f(p,s)$, $F(a,s)$ and the sign of $m_a(p)$ would force $\mathbb E|m_a(p)|=o(1)$ and hence vanishing second moment. Thus [paired survival (25)](mixed-to-full.md) applies on a dense subset of **every** dense label set with that orientation. The paired survival budget is a separate positive fraction, and its scale is $1/D_4$. There is no reason to identify either with the thresholds in the failed quarter statement.

## 5. Checks

[DATA] [Rational tests](check_square_baselines.py) gave lower margins exceeding $.0016124,.0043689,.0015774,.0070804$ respectively. They checked 6,405 envelope comparisons, 900 minority identities and 10,251 hinge bounds. Logarithms in the certificates use a rational series with an upper bound on the remainder. [Finite board checks](check_hole_gram.py) verified the two product expansions over 16,974 row and probe cells with all signed angle corrections retained. No check by enumeration verifies the asymptotic masks or the conditional information argument.
