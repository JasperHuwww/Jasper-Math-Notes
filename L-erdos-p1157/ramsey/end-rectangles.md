# Keeping a whole end-label class and bounding one marked product

[JOINT PROOF, provisional hand proof] The [round 3 structural review §2](../literature/round3/structural-bridges.md) observed that the reverse rectangle survives with the same minority cost. We verify its retention claim. We use a different estimate on the union of three rectangles, keeping the middle label unrestricted. The improvement comes from the full-shadow cut on one factor in [label cycles §4](label-cycles.md). It rules out saturation of the median bound by arbitrary concentrated profiles in this application.

## 1. Statements

Assume the half regime, $N=o(n^3)$, $v_*=n/(1+N/n^2)$ and $K_+^Y=o(1)$. In the list $\mathcal M_{B,S}$ of [label cycles §1](label-cycles.md) the **middle** label $b$ belongs to $B$ of density $\beta$, the two **end** labels equal $s\in S$ of density $\rho$, and all three outer pairs are missing. Both densities have fixed positive lower bounds. Use the uniform law on this original marked list. Write $q_{BS}=\mathbb E Q$, $D^U=(D_X^U+D_Z^U)/2$ for the marked absolute biases, $f_4(x)=x(4-x)/(4+x)$ and $a_\beta=(4-\beta)/(4+\beta)$. For any retention weights $w\in[0,1]$ set $p=\mathbb E w$ and $\theta=\mathbb E w\log^+m_w/\log v_*$ with multiplicity computed on the marked survivors.

Then
$$
 \boxed{\quad \mathbb E wQ\le
       \frac{a_\beta D^S+f_4(D^B)}2
                  +.60(1-p)+2.867\sqrt{p\theta}+o(1).\quad}      \tag{1}
$$
In particular, for a gain $\Delta$ in the following table, write $b_0=2.867\sqrt\gamma<1.60$. For original multiplicity $m$ within the indicated list and $T=\lfloor C_0v_*^\gamma\rfloor$ with $C_0>0$ fixed,
$$
        \frac{\sum_\omega(m(\omega)-T)_+}{|\mathcal M|}
             \ge \frac{(\Delta-b_0)_+}{1.60-b_0}-o(1).           \tag{2}
$$

| List | Available $\Delta$ |
| --- | --- |
| $\mathcal M_{S,S}$ | $\displaystyle \Delta_{\rm sq}(\rho)=\frac{\rho^2}{3}\left(\frac1{4+\rho}+\frac1{12+\rho}\right)$ |
| $\mathcal M_{Y,S}$ | $\min(\rho^2/6,\rho/15)$ |
| $\mathcal M_{Y,S}$, $\rho\ge.4774$ | $.03789$ |

Thus on every square of density parameter at least $\rho_0>0$, the exponent $\rho_0^4/1000$ suffices for positive excess. For only the end label restricted, with density at least $\rho_0\le.4$, the exponent $\rho_0^4/300$ suffices. These follow from the strict inequalities $1000(1/5+1/13)^2/9>2.867^2$ and $300/36>2.867^2$. The previous square gain in label cycles is $2\rho^2/(36+3\rho)$.

**Path-conditional application.** Assume additionally that a fractional omission $D$ in the unrestricted original list has mean $1/4+o(1)$ and that $\limsup(H_X+H_Z)\le1.21\cdot10^{-6}$ with consecutive omission products as in [common cuts §1](common-cuts.md). Let $M_0$ be the original number of occurrences. At each exponent in the table and every fixed multiplier $C_0>0$ the lower limit of
$$
       M_0^{-1}\sum_\omega
           (m_{1-D}(\omega)-\lfloor C_0v_*^\gamma\rfloor)_+
$$
is strictly above the indicated number.

| $\gamma$ | lower bound |
| --- | --- |
| $1/120000$ | .01085 |
| $1/100000$ | .01050 |
| $1/40000$ | .00820 |
| $1/10000$ | .00265 |
| $1/7200$ | .00110 |
| $1/6000$ | .00012 |

This uses the original path tolerance in [minority refinement (3)](minority-refinement.md). The path restriction has not been removed.

## 2. A row bound on the first marked product

For the row endpoint $a$ and uniform symbol $z$ write the two **separate** nonnegative terms inside label cycles (7) as
$$
 \begin{split}
 C_1(a,z)&=\mathbb E_x B_X(a,x)W_B(x,z),\qquad
                  B_X(a,x)=\min(1,|m_a^S(x)|),\\
 C_2(a,z)&=\mathbb E_t W_S(a,t)B_Z(z,t),\qquad
                  B_Z(z,t)=\min(1,|m_z^{\prime B}(t)|).
 \end{split}
$$
Here $W_B=2G_B/\beta$ and $G_B(x,z)$ indicates a cell with middle label in $B$ at the indicated pair. Similarly $W_S=2G_S/\rho$. Each has row and column means one in mean absolute error. Let $d_1(a)=\mathbb E_x B_X(a,x)$, $d_2(a)=\mathbb E_z C_2(a,z)$, clipping $d_2$ to one when necessary. We have
$$
 \mathbb E_z C_1(a,z)=d_1(a)+o(1),\qquad
              C_1(a,z)\le d_1(a)/\beta+o_{L^1(a,z)}(1)           \tag{3}
$$
where the first error is uniform and the second is in mean positive excess. The first follows by integrating the row mean error of $W_B$ against $0\le B_X\le1$. For the second, drop the mark to obtain
$$
       \beta C_1(a,z)\le 2\mathbb E_x B_X(a,x)G(x,z)
                         = d_1(a)+o_{L^1(z)}(1).
$$
Indeed at each $a$ the error is bounded by the cut norm of the **unmarked** sign $g$ against $B_X(a,\cdot)$ and the sign of the error on $z$, uniformly in $a$. We only used nonnegativity in dropping the mark. The same replacement with the marked projection itself is not justified. Also both $C_j$ are at most one up to vanishing integrated positive excess by the column or row means of $W_B,W_S$, and $\mathbb E d_1=D_X^S+o(1)$, $\mathbb E d_2=D_Z^B+o(1)$ by the marked degrees. We may clip both profiles. The first mean after clipping still has vanishing error. Both have separate finite row nets by the two Hilbert–Schmidt arguments of label cycles §4.

In each fixed posterior bin, take the median deviation $v(z)$ of [label cycles (9)](label-cycles.md). Its hinge bound is $\mathbb E(v-j(\beta))_+\le f_4(\beta)-\beta j(\beta)+o(1)$, where $j=f_4'$. This follows by testing (9) on $\{v>j(\beta)\}$ and using the tangent at $\beta$. Multiplying (3) by that hinge, for each row in the bin,
$$
 \begin{split}
  \mathbb E_z C_1(a,z)v(z)
    &\le j(\beta)d_1(a)+\frac{d_1(a)}{\beta}
                       (f_4(\beta)-\beta j(\beta))+o(1)\\
    &=a_\beta d_1(a)+o(1).
 \end{split}                                                       \tag{4}
$$
There is no division by the potentially small $d_1(a)$. Use (9) directly on $C_2$ for the second cost $f_4(d_2(a))+o(1)$.

For details on conditioning, the row law on the marked list differs from uniform by $o(1)$ in total variation as in label cycles §4. In the proof of its (10) bin $d_1,d_2$ separately along with $p_a,\theta_a/p_a$, discarding rows with nonnegligible profile errors. Use the two fixed nets before selecting the posterior and the half sum of their approximants in the conditional signed comparison. This dominates the comparison cost up to the net and clipping errors because the original profile was the clipped half sum. Use the same fixed probability cutoff, then send both net errors down to zero. The first bin cost uses (4) and the second uses (9), with the upper endpoints in each bin. All estimates on the actual rows hold uniformly for a common bin profile by its mean absolute approximation. This changes neither the information nor the shift or deleted part of (10). Average over rows and use concavity of $f_4$ on the second term. The resulting two costs are $(a_\beta D_X^S+f_4(D_Z^B))/2$. Upon interchanging $X,Z$, the middle is still marked by $B$ and both ends by $S$. The corresponding costs are $(a_\beta D_Z^S+f_4(D_X^B))/2$. Average the two inequalities and apply concavity once more to obtain (1).


## 3. Re-rooting and gain

By label cycles (1), $q_{BS}\ge\max(D^B,D^S)-o(1)$. Thus on a square, with $q=q_{SS}\ge\rho/3-o(1)$,
$$
 q-\tfrac12(a_\rho D^S+f_4(D^S))
      \ge \tfrac12((1-a_\rho)q+q-f_4(q))-o(1)
      \ge\Delta_{\rm sq}(\rho)-o(1).
$$
For the end-only list write $q=q_{YS}$ and $D=D^S$. The two constituent rectangles have weights $\rho,1-\rho$ up to vanishing errors. On the square use $q_{SS}\ge\rho/3-o(1)$, and on the complementary rectangle use $q_{Y\setminus S,S}\ge D-o(1)$. Thus
$$
             q\ge\max(D,\rho^2/3+(1-\rho)D)-o(1).               \tag{5}
$$
At $\rho\to1$ the complementary list can simply be dropped with vanishing cost. This also handles oscillating densities by subsequences. Since $D^Y\le q+o(1)$, (1) leaves gain at least $H(q)-.30D-o(1)$ where $H(q)=q-f_4(q)/2=q/2+q^2/(4+q)$. Using only $H(q)\ge q/2$ and minimizing the piecewise linear bound of (5) at $D=0$ or $D=\rho/3$ gives the second row in the gain table.

For $\rho\ge.4774$ take the tangent $H(q)\ge l q-j_0$ at $y=.15$, with $l=1-j(y)/2$ and $j_0=4y^2/(4+y)^2$. Since $l(1-.4774)<.30<l$, the piecewise linear minimum occurs at $D=\rho/3$. Thus the gain is at least $(l-.30)\rho/3-j_0-o(1)>.03789-o(1)$. With these gains apply (1) at $w=\min(1,T/m)$, using $\mathbb E(1-w)Q\le 1-p+o(1)$ and $\theta\le p(\gamma+o(1))$. This proves (2).

## 4. Checking the retention claim and the two densities

Use [minority refinement §§2–3](minority-refinement.md) with $r=2\sqrt{H_X+H_Z}\le .0022$ in subsequential limits. For this section denote the source-majority nonmixed labels by $B$, the sink-majority ones by $L$ and the remaining labels by $J$. Their densities are $\beta,\lambda,\alpha$ respectively. On each cell keep the common source or sink mark. At a label $s$ let $u_s$ be the smaller of the two cell counts divided by $n$, with $\mu=\mathbb E_s1_{s\notin J}u_s\le14r^2$ and $\alpha\le18r$. The source density of cells differs from $1/2$ by at most $r$ in the limit.

On $J$ each mark has count divided by $n$ at most $1/4+16M_s+2r+o_{L^1}(1)$ by the degree bound and the estimate on $(1/4-u_s)_+$ just before minority refinement (7). Thus the contribution from $J$ to either mark's density in **cell** units is at most $\alpha/2+16r^2+4r\alpha$, since $\mathbb E M_s\le r^2/2$. For the source density the $L$ contribution is at most $2\mu$, and the $B$ contribution at most $\beta$. The same reasoning applies to the sink density. Consequently
$$
     \min(\beta,\lambda)\ge 1/2-r-2\mu-\alpha/2-16r^2-4r\alpha
                           \ge 1/2-10r-116r^2>.4774.              \tag{6}
$$

The union protected by the [round 3 retention claim](../literature/round3/structural-bridges.md) is exactly $\{s\in B\text{ or }b\in L\}$. In either orientation, membership in this union and in the forward cell cut requires either a sink end at a label in $B$, or a source start at a label in $L$. The two marginals of the arc are uniform in cell units up to vanishing error. Since the charged label classes are disjoint, the sum of these two costs is at most $2\mu$. The mean over the two orientations of the omitted weight outside the forward cell cut is at most $r^2$ by minority refinement §2. Thus total omission on the union costs at most $29r^2$ in original occurrence units. The argument bounds a union before doing any posterior tests.

Take the two **disjoint occurrence lists** $\mathcal M_{Y,B}$ and $\mathcal M_{L,L}$ within the union, with masses $\beta$ and $\lambda^2$ in the limit by label cycles §3. Apply (2) separately to the two original lists. They may share tips. At a common tip the positive part above a nonnegative cap on the sum of the survivors is at least the sum of their individual positive parts. Deleting mass lowers the latter sum by at most that mass, counted only once. Using (6) and $\Delta_{\rm sq}(.4774)>.02305$ therefore gives the lower bound
$$
 \frac{.4774(.03789-b_0)_++(.4774)^2(.02305-b_0)_+}{1.60-b_0}
                          -29(.0022)^2 .                         \tag{7}
$$
The mean-score minimization over the three individual rectangles in the review is not needed for this proof.

[DATA] [Exact tests](check_end_rectangles.py) give all six margins in §1 by outward rational square roots. The values of (7) exceed $.0108569,.0105121,.0082040,.0026608,.0011100,.0001275$ respectively. Other checks include 10,100 scalar comparisons, 8,076 projection entries, 1,224 finite row comparisons with the full cut and degree corrections, 144 endpoint membership cases and 1,000 shared-tip tests. The finite tests do not establish the asymptotic posterior and cut inputs.

