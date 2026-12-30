# A one-sided test on either arm after arbitrary deletion

[JOINT PROOF, provisional hand proof] This uses the two separate signed prices of [slice cuts](slice-cuts.md), but does not assume vanishing rectangle discrepancies, any degree condition or a prescribed frequency of omitted paths. Keep the subcubic half regime and $K_+=o(1)$ there. The conclusion below is an alternative for arbitrary weights. It leaves the unrestricted polynomial quarter-deletion tail open.

## 1. Statement

Use the full occurrence law, $w,p,e,\theta,m_w,v_*,S,S_X,S_Z$ from [slice cuts §§1–3](slice-cuts.md). Assume $p\ge3/4-o(1)$. Write
$$
 h=e-\mathbb E(1-w)Q_\tau,\quad G_0(a,z)=(D_a+D'_z)/2,\quad
 b_X=\mathbb E_{a,z}[-B_w(a,z)-pG_0(a,z)]_+ .
$$
Here $a,z$ are independent uniform, and $B_w$ is the signed baseline computed at $a$ in the **original** conditional row denominator. Use $b_Z$ for the transposed calculation, with input $c$ and fresh row. Put
$$
 b=\min(b_X,b_Z),\qquad \delta_*=\min(\Delta_a+\Delta_t,\Delta_c+\Delta_r).
$$
Then $h\ge-o(1)$, $b\le 4\delta_*+o(1)$ and
$$
 \boxed{\quad 2.867\sqrt{\theta/p}+\sqrt{24 b/p}\ \ge\
   \frac{778619}{780140160}+\frac{p-3/4}{2}+\frac{19h}{30}-o(1).\quad}    \tag{1}
$$
In the quadratic case $N=O(n^2)$ one may replace the whole right side by $5645599/156028032-o(1)$.

For an arbitrary list retained at fraction $p\ge3/4-o(1)$, if the original mass of the list at tips with **remaining** multiplicity $>Cv_*^\gamma$ tends to zero for fixed $C>0$, then the following strict lower bounds on the lower limits hold.
$$
\begin{array}{c|c|c|c}
 &\gamma& b &\delta_*\\ \hline
 N=o(n^3)& 10^{-8} &1.58\cdot 10^{-8}&3.95\cdot10^{-9}\\
 N=O(n^2)& 10^{-4} &1.76\cdot 10^{-6}&4.40\cdot10^{-7}
\end{array}                                                        \tag{2}
$$
Because of the minima, both ordered arms have to fail the negative-part test and both pairs of slice tests have to fail. In the first line the lower bound is small even compared with the density scale $1/8$ of the full triangle table. This is an explicit test. Its proof will not require cut regularity of either orientation of a deleted subgraph.

## 2. Charging an excess over the common profile

We show
$$
 S\le \frac p2\left(.60D_X+f_4(D_Z)\right)
                +\sqrt{24p b_X}+2.867\sqrt{p\theta}+o(1),             \tag{3}
$$
where $f_4(d)=d(4-d)/(4+d)$. At original row $a$ set $b_a=\mathbb E_z[-B_w(a,z)-pG_0(a,z)]_+$. Use the actual row retention $p_a$, entropy charge $\theta_a$ and unnormalized score $S_a$ as in [median tilts §1](median-tilts.md). The bound before averaging has $D_a$ in place of $D_X$, keeps $p,D_Z$ in the first term, and uses $p_a,b_a,\theta_a$ in the two square roots.

Follow the row-bin proof of [slice cuts (4)](slice-cuts.md), also binning $b_a$ before the optimizer. We give the additional argument since the excess over the majorant need not have common finite row approximants. On a violating bin of positive mass use $p_a\ge p^->0$, $b_a\le b^+$ and the original complementary tilt. Write $Y=2\chi g(T_b z,c)$, $L=g(a,z)$ and $y(a,z)$ for the mean of $Y$ in the weighted channel given $a,z$. The letter $b$ in $T_b$ is the middle label. The occupied comparison gives
$$
 -Ly(a,z)\le \frac{pG_0(a,z)}{p_a}
       +\frac{[-B_w(a,z)-pG_0(a,z)]_+}{p_a} +\operatorname{err},
              \qquad\mathbb E|\operatorname{err}|=o(1).
$$
The fresh mean of the second term is at most $b^+/p^-$ **at every row in the bin**. This persists after the light posterior selection, because the terminal law given the row stays fixed. The first term is paid as in slice cuts, binning $D_a$ and using [label cycles (9)](label-cycles.md) twice. To be precise one may majorize it throughout by $C_0(z)=p(D^++D'_z)/(2p^-)$ with $D^+$ the bin upper endpoint.

Use the median $\xi_z$, branch sign $s$, probe mean $\nu$, opposite probability $p_-=(1-s\nu)/2$ and opposite response $y_{-s}$ of median tilts §§2–4. At fixed cutoff on both branch probabilities, set
$$
 T_j=1_{\{\text{cutoff passed},\ s=j\}}
                 \min\{1,[j y_{-j}-C_0(z)]_+\},\quad
 a_j=\mathbb E p_-T_j,\quad d_j=\mathbb E(1-p_-)T_j,\qquad j=\pm1.
$$
Clipping costs $o(1)$ by the same activation estimate as in [tip costs §2.2](tip-costs.md). Conditional Jensen on $L=-j$ and the last bound give $\sum_j a_j\le b^+/p^-+o(1)$. The factor $p_-$ cancels the opposite conditioning. Applying the two fractional activation tests of tip costs §2.2 to $T_j$ gives
$$
      d_j^2\le c_j a_j+o(1),\qquad (c_+,c_-)=(2,4).
$$
The excess in the first term of the shifted identity there, now with moving median, costs at most
$$
 \sum_j\mathbb E|\nu-\xi_z|T_j
       \le 2\sum_j d_j\le\sqrt{24 b^+/p^-}+o(1),
$$
since $|\nu-\xi_z|=1-j\xi_z-2p_-\le2(1-p_-)$ on $s=j$. The complementary response difference uses precisely [median tilts (5)](median-tilts.md), independently of the size of the baseline error. Remove the cutoffs and refine the bins in the same order as in slice cuts. Multiplying back by the row retention gives the asserted row bound in mean positive excess. Apply Cauchy in the original row law and use its vanishing total variation error from uniform to get (3).

Finally $|B_1|\le G_0$ up to negligible integrated positive excess by [hidden centres (3)](hidden-centres.md). So $b_X$ is at most the integral of the negative part of $B_w-pB_1$ up to the same error. Its signed integral is $o(1)$ since the full fresh baseline at each occurrence has vanishing mean in occurrence absolute average by [centre split §2](../centre-split.md). Hence [slice cuts (3)](slice-cuts.md) bounds $b_X$ by $4(\Delta_a+\Delta_t)+o(1)$. The transpose proves the assertion about $b$.

## 3. Two lines for the bias with the actual omitted score

For one orientation $O=X,Z$ write $x=S_O$, $D=D_O$ the full absolute bias mean, $\epsilon=2\pi_O/3$ with $\pi_O$ the probability of three equal signs, and $h_O=\mathbb E(1-w)(1-q_O)$. Put $t=p-2/3$. Thus
$$
          x=t+\epsilon+h_O+o(1),\qquad (h_X+h_Z)/2=h+o(1).
$$
Every mean here is taken before conditioning on an arc being retained. We claim, with $A=1513/6912$,
$$
 D\le\min\left(\tfrac52 x-\tfrac32t-h_O,\quad
                A+\tfrac54(x-t-h_O)\right)+o(1).                   \tag{4}
$$
For the first line use [threshold signs §6](threshold-signs.md) on this orientation. The absolute bias on an arc is bounded by its designated agreement probability and by half the disagreement probability plus the conditional probability of three equal signs, up to negligible mean excess. Apply the first bound to $w$ and the second to $1-w$. The full arc tilt cancels against the symmetric absolute bias. Thus $D\le x+h_O/2+3\epsilon/2+o(1)$ as needed.

For the other line the **global** second moment $c^2=\mathbb E_i c_i^2$ of [vertex signs §2](vertex-signs.md) equals $\mathbb E_{ij}d_{ij}^2$ since $d$ is skew. The same cancellation and conditional Jensen on $|M|$ there give $\mathbb E_{ij}(|d_{ij}|-1/3)_+\le\epsilon+o(1)$, now without a tilt. Thus
$$
 c^2\le D/3+\epsilon+o(1),\qquad D\le(1+c)/6+\epsilon+o(1)
$$
by $u^2\le u/3+(u-1/3)_+$ on $[0,1]$ and vertex signs (2). Elimination gives $c\le (1+\sqrt{73+1728\epsilon})/36+o(1)$. Use $\sqrt{x}\le(256+x)/32$ to conclude $D\le A+5\epsilon/4+o(1)$. The global removal of the cubic term would not work in an individual vertex law.

## 4. A common intersection and explicit constants

For either $\alpha=.60$ or
$$
      d_0=2A-1/12=1225/3456,\qquad
      \alpha=f_4'(d_0)=155733551/226472401,
$$
the slopes of the two lines in (4) multiplied by $\alpha$ straddle $1/p$ for $3/4\le p\le1$. Their intersection is
$$
    x_*=(4A+t-h_O)/5,\qquad D_*=2A-t-3h_O/2.
$$
This gives
$$
 \frac{x}{p}-\alpha D\ \ge\
   \frac{4A+t}{5p}-\alpha(2A-t)
        +\left(\frac{3\alpha}2-\frac1{5p}\right)h_O-o(1).            \tag{5}
$$
The intersection need not be feasible. The coefficient on $h_O$ is at least $19/30$, and the derivative in $p$ of the first two terms is
$\alpha-(4A-2/3)/(5p^2)\ge1/2$. Apply the first slope to $X$, and the second to $Z$ with the intercept from the upper tangent of $f_4$ at $d_0$. Average using $2S=S_X+S_Z+o(1)$. The gap at $p=3/4,h=0$ is
$$
       \frac{4A+1/12}{5(3/4)}-\frac{.60d_0+f_4(d_0)}2
                          =\frac{778619}{780140160}.
$$
Combining with (3), and also transposing for the other baseline, proves (1). At $N=O(n^2)$ use [label cycles §6.2](label-cycles.md) to get $h\ge2(1-p)/9-o(1)$. The resulting affine bound increases with $p$ and gives the stated improvement at $p=3/4$.

For (2) discard the occurrences above the threshold, which by assumption have negligible total mass. The change in either baseline in integrated absolute value is $o(1)$ by boundedness and the full row degrees. The same applies to the change in $pG_0$, the cut discrepancies and $h$. On the remaining weights $\theta\le p(\gamma+o(1))$. If $d$ is the constant right side used in the corresponding line, (1) gives
$$
        \liminf b\ge \frac1{32}(d-2.867\sqrt\gamma)^2.
$$
Both differences are strictly positive. Use $b\le4\delta_*+o(1)$ for the last column of (2). Alternatively apply (1) directly to the fractional all-tip cap if it has density at least $3/4-o(1)$. The cap is defined on the original list, independently of any later adversarial deletion. This does not show that either deficit has to be small on that particular mask.

## 5. Checks

[DATA] [Exact checks](check_baseline_deficit.py), seed 1157505, verified 15,756 evaluations of the two prices, 1,001 tangents and both strictly positive rational margins in the last column of (2). There were 4,504 opposite branches of 400 synthetic columns. These check conditional Jensen and the combination of two activation budgets when feasible. They are separate from the proof of the activation bounds and posterior selection.
