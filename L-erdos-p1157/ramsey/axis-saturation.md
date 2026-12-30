# A restriction on the representing label near the three-score boundary

[JOINT PROOF, provisional hand proof for independent audit] We combine the signed comparison of [centre split (3)](../centre-split.md) with the private observations of [axis probes](axis-probes.md). Close to equality, each predicted sign must agree with the other prediction along the actual matching. In the direction with a vanishing centre count this bounds the **absolute value of the prediction** by a profile known before the reports. Two angular hinge inequalities then price its second moment.

For the stronger limiting result see [axis boundary](axis-boundary.md). For explicit powers at every fixed positive bias see [axis stability](axis-stability.md). The [joint order test](joint-orders.md) compares two parts on the same list.

## 1. Statement

Use the half regime, $N=o(n^3)$ and $v_*=n/(1+N/n^2)$. In the notation of [axis probes §1](axis-probes.md), take the same occurrences
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all outer pairs missing, and arbitrary weights in $[0,1]$. Assume **one** $K_\sigma^Y=o(1)$ for either fixed sign $\sigma$. Write
$$
 S=|Q_X|+|Q_Y|+|Q_Z|,\qquad
 d_{bs}=\frac2n\sum_{p\in A_b} f(p,s)h(s,P_b p),\qquad
                 \rho_{bs}=(1-d_{bs})/2 .
$$
Here $d_{bs}$ depends on the representation. Clip it to $[-1,1]$ at negligible cost by the matching degrees. All negligible weights below are $o(n^3)$ in original units.

**Boundary.** On any list of weight $\Omega(n^3)$ with its own maximum tip weight $v_*^{o(1)}$ and $S\ge1-o(1)$ we have in mean positive excess
$$
       \boxed{\quad d_{bs}\le \frac{1415147}{9754875}+o(1)
                          < .14508+o(1).\quad}                    \tag{1}
$$
This strengthens the bound obtained by just applying the first estimate of [tip costs (15)](tip-costs.md) at vanishing information charge. Indeed that estimate with mean score $1/3$ needs $f_4(\mathbb E\rho_{bs})\ge1/3$, giving only $\mathbb E\rho_{bs}\ge(11-\sqrt{73})/6$ in the limit, compared to $4169864/9754875$ below.

**With positive powers.** For any fixed $C_0>0$ the joint event
$$
                   d_{bs}\ge d_0,\qquad S\ge1-\eta,\qquad
                         m\le C_0 v_*^\gamma                     \tag{2}
$$
has negligible surviving weight for either row of this table. Here $m$ is the total **remaining** weight at the tip, counting every remaining representation.
$$
\begin{array}{c|c|c}
 d_0&\eta&\gamma\\ \hline
 .15&10^{-9}&10^{-20}\\
 .18&10^{-7}&10^{-17}
\end{array}
$$
The exponents are small. The results are conditional on scores and a vanishing bit. They give no lower bound for the mass of these scores and no unconditional quarter-deletion conclusion.

## 2. A profile at each endpoint

Suppose there is a contrary sublist of positive original weight. For (1) take a sublist violating the proposed inequality with a fixed margin. For (2) keep just the event. In either case fix one sign pattern of the three scores, retaining positive original weight. We may take the sign of $Q_Y$ positive since $Q_Y\ge-o(1)$ in mean deficit by the baseline in [centre split §2](../centre-split.md), and (1) of axis probes bounds the other two scores in sum strictly below $.8$ at the exponents here. Normalize the resulting weights to probability, denoted by $\mathbb P$. All three pair atoms are $O(n^{-2})$ and each endpoint has mutual information with the other two at most $(\gamma+o(1))\log v_*$ by axis probes §4. Use $\eta=\gamma=0$ in the limiting sense for (1).

For a fresh uniform $z$, let $\chi=H(b,z)$, $p=T_b z$ on activation, and put
$$
  L=g(a,z),\qquad Y=2\chi g(p,c),\qquad
  y(a,z)=\mathbb E[Y\mid a,z],\qquad
  C(a,z)=\mathbb E[2\chi\,1_{\{f(p,s)\ne h(s,z)\}}\mid a,z].
$$
Undefined terms are zero. Here the row law is that of the **selected** list. We have
$$
            Ly(a,z)\ge -C(a,z)-\mathrm{err},\qquad
            \mathbb E C=\mathbb E\rho_{bs}+o(1),                 \tag{3}
$$
with mean absolute error $o(1)$, and may clip $C$ into $[0,1]$. This is [label cycles (14)](label-cycles.md) in the selected row law. In detail the baseline sign is one of $f(p,s),h(s,z)$ selected by $g(p,t)$ and $\sigma$. It is at least their average minus the disagreement indicator, and $g(a,z)g(p,c)$ dominates the baseline except on negligible active mass. After weighting, both linear terms have negligible conditional mean in $L^1(a,z)$ by the cuts of $f,h$ at fixed $a,b$ and the key $a,b,s$. Indeed a given $s$ occurs at most once at that pair, and $z\mapsto p$ is injective on activation. The cut of $H$ replaces $\mathbb E[2\chi\mid a,z]$ by one in the same norm, proving the clipping assertion. The mean is the matching size divided by $n$ minus $d_{bs}/2$ averaged over the list, as required.

For every fixed $\zeta>0$ there is a **finite** bin label $D(a)$ and a profile $C_0(D,z)\in[0,1]$ with $\mathbb E|C-C_0|\le\zeta$ for large orders. In fact rows with weight below $\epsilon n^2$ cost $O(\epsilon)$ in selected probability. On other rows the conditional kernel through $(b,s)$ has first factor bounded by $1/\epsilon$ on the uniform pair space and second factor $2H(b,z)1_{\{f(T_b z,s)\ne h(s,z)\}}$. Its Hilbert–Schmidt norm as an operator from that pair space is at most two for the second factor. Truncate this factor to fixed rank and take a finite net on the image of the bounded ball, then clip to $[0,1]$. Choose $\epsilon$ and the accuracy in this order. The number of bins is bounded independently of $n$ for each fixed $\zeta$. Use the corresponding transposed profile at $C$'s endpoint as well, writing the random tip as $(A,B,C_{\rm tip})$ to avoid ambiguity. Both profile means use the same $\rho_{bs}$.

## 3. Near alignment and the cost of the minority branch

Make one private history at each endpoint, using equal mixture of the two incident shadow signs, without multiplying either by a sign. At $A$ and $C_{\rm tip}$ include the respective bin label from §2 **at the start**. The private estimates hold conditional on any bin of limiting positive probability. Alternatively use the original law with its deterministic initial report. Conditional mutual information averaged over the bins is no larger than the original information by the chain rule, since the bin is determined by the input. The likelihood trimming in [private probes §2](private-probes.md) can be run separately in the finitely many bins after passing to a subsequence and dropping bins of vanishing mass. These histories are conditionally independent given the tip. They do not use the inner representation.

For an endpoint $i$ and an adjacent part $j$ write $u_{ij}$ for the conditional mean of its sign vector on the full $j$ space given its history. Put $e_{ij}=\mathbb E\|u_{ij}\|^2$. For the unordered pair $ij$ let $[\,\cdot\,]_{ij}$ use its third matching with the $2/n$ normalization as in private probes §3. Write $x_{ij}$ for the true sign and $x^*_{ij}$ for its conditional mean given the history at $i$ and both other tip vertices, evaluated on that matching. By (2) of axis probes and the private estimates, in limits,
$$
 2e_{ij}+e_{ik}\le1,\qquad
 [u_{ij}^2]_{ij}=e_{ij},\qquad
          [(x^*_{ij}-u_{ij})^2]_{ij}\le 4\gamma .                \tag{4}
$$
For the last bound, the mixture gives a factor two for a single component and dropping the matching mask costs another two. We suppressed the factor $1/((1-\varepsilon^2)\tau)$ by sending the observation parameters to their limits. One may throughout take subsequential scalar limits for fixed parameters and then let these approach their endpoints. All estimates before (4) hold at each such fixed choice.

Let $\epsilon_{ij}$ be the selected score sign at the remaining part, with $\epsilon_{XZ}=1$. By replacing the first input in a score with its private prediction and then the second, the conditional projection identities of private probes §3 and (4) cost at most $4\sqrt\gamma$ per pair. Thus for
$$
 \lambda_i=2/3-e_{ij}-e_{ik}\ge0,\quad
 D_{ij}=[(u_{ij}-\epsilon_{ij}u_{ji})^2]_{ij},\qquad
                   G_*=2(\eta+12\sqrt\gamma)
$$
we have
$$
           \sum_i\lambda_i+\sum_{i<j} D_{ij}\le G_*,
         \qquad \frac{e_{XZ}+e_{ZX}}2\ge1/3-G_* .                 \tag{5}
$$
Indeed the first left side equals two minus twice the sum of the signed predicted products. Also $e_{ij}\ge1/3-2\lambda_i$ by (4) applied with the other component doubled. This proves the second claim.

For $u=u_{XZ}(z)$, let $U$ include the initial row bin and all its subsequent reports. The following comparison uses the full probe norm:
$$
                 \|y(A,z)-u\|_{L^2(A,U,z)}
                       \le \sqrt{G_*}+2\sqrt\gamma+o(1).          \tag{6}
$$
To verify it, first subtract $u$ times $\mathbb E[2\chi\mid A,z]$ instead of $u$. This costs $o(1)$ by the cut in §2. In the conditional average given $A,U,z$, replace $g(p,C_{\rm tip})$ by $x^*_{ZX}(p)$, which is an exact replacement after averaging the history at $C_{\rm tip}$. That history only sees $C_{\rm tip}$ and its private coins, while $U$ adds no information given $A$. Apply conditional Cauchy with mass $\mathbb E[2\chi\mid A,z]$. This mass is at most two and differs from one by $o(1)$ in mean. Since the variables are bounded, the squared norm is at most $[(x^*_{ZX}-u_{XZ})^2]_{XZ}+o(1)$. Now use the triangle inequality, (4) and (5). The transpose has the same estimate.

Write $c=C_0(D(A),z)$ and $q=(1-|u|)/2$. Conditional on $U,z$ the sign $L$ opposes $u$ with probability $q$ when $u\ne0$. Combining (3) and (6) on that event gives
$$
   \|\sqrt q\,(|u|-c)_+\|_2
        \le\sqrt{G_*}+2\sqrt\gamma+O(\sqrt\zeta)+o(1).
$$
All approximation terms are bounded and their $L^1$ errors suffice. In particular we did not condition the original channel on a reported sign of the other endpoint. For fixed $0<l<1/2$, [hidden centres (7)](hidden-centres.md) and integration of its lower-tail estimate give
$$
 \Pr(q<l)\le7l+o(1),\qquad
 \mathbb E 1_{\{q\ge l\}}/q\le 7(1+\log(1/(2l)))+o(1).
$$
The latter also follows by integrating the tail of $1/\max(q,l)$ from $2$ to $1/l$. The posterior estimates apply to the private prefix by the trimming argument of private probes §2, using continuous majorants or slightly enlarging a fixed threshold before passing to the limit. Send $\zeta$ to zero after the fixed-parameter limits. Cauchy now gives
$$
 \limsup\mathbb E(|u|-c)_+
   \le 7l+\sqrt{7(1+\log(1/(2l)))}\,(\sqrt{G_*}+2\sqrt\gamma)
   =:J_l.                                                       \tag{7}
$$
Here and below the notation for limits includes the removal of the fixed bin error. The bound also holds with the other profile and $u_{ZX}$.

## 4. A scalar inequality with a moving cap

Take $t=.552$, $s=.885$, $a=2s/(1+s)$ and $b=(1-t)/(1+s)$, local scalars unrelated to the vertices. Put
$$
  H_t(v)=(1+v)(v-t)_+,\quad
  K(c)=b(1+c)(c-s)_+/c,\quad K(0)=0,\qquad
                    h(c)=t-c+K(c).
$$
For all $0\le c\le1$ and $-1\le v\le1$,
$$
 v^2\le t c+h(c)v+a H_t(v)+bH_s(-v)+(1+t)(|v|-c)_+.             \tag{8}
$$
First suppose $|v|\le c$. Subtract $tc+(t-c)v$ from $v^2$, leaving $(v+c)(v-t)$. For $v\ge0$ only $v>t$ needs checking. Then
$$
       v+c-a(1+v)\le(2-a)(c-s).
$$
If $c>s$ use $(v-t)/v\le 1-t$ and $K(c)\ge2b(c-s)$, since $(2-a)(1-t)=2b$. For $v=-y<0$ we need
$$
     K(c)y-b(1+y)(y-s)_+\le(c-y)(y+t).
$$
When $c\le s$ this is immediate. For $c>s$ and $y\ge s$ the left side equals $b(c-y)(y+s/c)\le2b(c-y)$. For $y<s$ it is at most $2b(c-y)$ since $y\le c$. Use $2b\le t$. Finally $K$ has slopes between zero and $b(1+1/s)<1$, so $h$ is 1-Lipschitz. Increase $c$ to $\max(c,|v|)$ and charge the increase to obtain (8).

Apply this with $v=u$. The term $\mathbb E h(c)u$ is negligible. Indeed $c$ depends only on the initial bin and the independent probe, so one may replace $u$ by $g(A,z)$ here. There are finitely many bin profiles at fixed accuracy, and the marginal atoms of $A$ are $O(1/n)$, so the cut of $g$ applies. This is the reason for including the bin in the history. Use the two full-probe hinge estimates of private probes §2.1 to get
$$
 e_{XZ}\le t\,\mathbb E\rho_{bs}
            +a(1-t)^2/2+b(1-s)^2+(1+t)J_l
$$
in limiting notation. Average with the transpose and apply (5):
$$
 \boxed{\quad
  t\left(\frac{4169864}{9754875}-\mathbb E\rho_{bs}\right)
                 \le G_*+(1+t)J_l .
 \quad}                                                         \tag{9}
$$
The rational number is $(1/3-a(1-t)^2/2-b(1-s)^2)/t$. If $\eta=\gamma=0$, send $l$ down to zero and use $d_{bs}=1-2\rho_{bs}$, proving (1) by the initial sublist choice. For (2) take $l=10^{-6}$, so the square-root coefficient in (7) is less than ten. Indeed $\exp(13.2)>500000$ by the first 31 terms of the exponential series. In the two rows of the table the right side of (9) is below $.00105,.0083$, respectively, while the assumed lower bound on $d_{bs}$ gives left sides above $.00136,.00964$. Both are impossible.


## 5. Checks

[DATA] [Checks](check_axis_saturation.py) include 21,236 rational comparisons for (8), 140 equality cases, the exact boundary fraction and both pairs of strict margins. On 18 small joint input laws the private histories with initial bins gave 2,718 conditional projections with the finite matching mass correction, of which 2,709 had mass different from one. There were 1,273 grouped minority-branch identities, including 157 with positive cost. The checks keep the mask and do not test a limiting half-regime host.

