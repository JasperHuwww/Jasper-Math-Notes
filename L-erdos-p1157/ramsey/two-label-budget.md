# Two matched label diagonals and the common omission budget

[JOINT PROOF, provisional hand proof for independent audit] We follow up [round 3 A §4](../literature/round3/optimization-frontier.md). We verify the shared mismatch budget, use the actual sink count from R2, the signed both-support identity from R3, and the averaged version of R4. Three further changes are important.

* We project one cell set on **both** its row and its symbol. This bounds both the cost of dropping low-degree cells and the variance cost on all small minorities.
* In the common support of two labels their two actual matchings combine to one matching up to negligible angle errors. A pair of incorrect sign equations at the same occupied position contributes zero to the disagreement of the two predicted signs. Keeping that subtraction gives a quadratic gain on the sink diagonal.
* We price the two retained lists of [end rectangles §4](end-rectangles.md) by separate affine lower bounds. No finite-dimensional optimization or assumed shape of the distribution of label errors is needed.

## 1. Statement

Use the half regime with $N=o(n^3)$ as in [common cuts §1](common-cuts.md), fractional omissions $0\le D\le1$ of mean $e=1/4+o(1)$ in the original occurrence denominator $M_0$, and $h=H_X+H_Z$ the sum of the two consecutive omission products. For the multiplicity conclusion assume $K_+^Y=o(1)$. Put $v_*=n/(1+N/n^2)$, $T=\lfloor C_0 v_*^\gamma\rfloor$ with $C_0>0$ fixed, $b_0=2.867\sqrt\gamma<1.6$, and let $m_R$ count the remaining weight at a tip. For any $0\le r\le1/30$ with $\limsup h\le .36r^2$ we have
$$
 \boxed{\quad \liminf\frac1{M_0}\sum_\omega(m_R(\omega)-T)_+
    \ \ge\ .02267+.00933(.5-r)-.006827-.00760
             -.028052477\cdot .1091-8.1r^2-b_0/1.6 .\quad}        \tag{1}
$$
In particular the lower limits are strictly above the following values.

| upper limit of $h$ | $\gamma$ | lower bound |
| --- | --- | --- |
| $.000400$ | $10^{-10}$ | $.00051$ |
| $.000400$ | $10^{-8}$ | $.00035$ |
| $.000324$ | $10^{-6}$ | $.00048$ |
| $.000144$ | $1/120000$ | $.00124$ |
| $.000009$ | $1/40000$ | $.00063$ |

These rows do not assume any upper bound on the mean score or monochrome cycle probability. The extra condition on the paths is substantial. In particular a constant mask $D=1/4$ has $h=1/8+o(1)$. The bounds in §§2–5 concern only the structural inputs and need no centre assumption. Work on subsequences of converging parameters and suppress vanishing errors in scalar limits. Bounds on individual labels with varying test sets are used in mean positive excess.

## 2. Two orthogonal projections of a cell mark

Let $W$ be any indicator on actual cells. At a uniform actual cell let $a$ and $t$ be its row and symbol. Write $\lambda=\mathbb E W$, $A(a)=\mathbb E[W\mid a]$ and $B(t)=\mathbb E[W\mid t]$. Then
$$
 \mathbb E A^2+\mathbb E B^2\le\lambda+\lambda^2+o(1).             \tag{2}
$$
In fact $\mathbb E A(a)B(t)=\lambda^2+o(1)$ by the **unmarked** cut of the row-symbol projection $G$ and degree concentration. Expand the nonnegative square of $W-A-B+\lambda$. Both marginal laws are within vanishing total variation of uniform, so we may use the two uniform means on the left. No independence of marks on incident cells is required.

Use the actual outgoing omitted fraction $x_v$ and average incoming fraction $y_v=(y_v^X+y_v^Z)/2$ at a cell. In the uniform cell law $\mathbb E x_vy_v=h/2+o(1)$ by the closing-arc cut. As in [minority cuts §2](minority-cuts.md), take the common source set $S=\{x_v\ge y_v\}$ and the two forward cuts from source to sink. Use the mean over the two orientations and the matchings in each. Let $\omega$ be the average omitted mass outside the cuts, $p$ the source fraction within a matching, $V=\mathbb E(p-1/2)^2$ and $\sigma$ the overall source fraction. Then
$$
   (\sigma-1/2)^2\le V\le\omega\le\mathbb E m,\qquad
   m=\min(x_v,y_v),\quad M=\max(x_v,y_v).
$$
Indeed the mean forward mass is $1/4-V$ by the matching cuts, so the mean weight added by the cuts outside $D$ is $\omega-V$. For fractional masks the added weight means $\mathbb E 1_C(1-D)$ for a cut $C$. An omitted arc outside the cut starts at a sink or ends at a source. The union bound on those two events gives the mean of $m$ after averaging. The argument in minority cuts (4) gives $\mathbb E m\le4h$ at a quarter. We now improve this to
$$
                         \mathbb E m\le h/.36\le r^2.             \tag{3}
$$

Put $c=.36$ and mark all cells with $M<c$, of global fraction $l$. We first show $l<.10$. In each matching the full forward outgoing fraction at a source is $1-p$, and the incoming fraction at a sink is $p$, both in integrated absolute error by the tournament cut. On low sources, $x_v<c$, so the deficit from $1/2$ costs at most the matching imbalance in absolute value plus the added outgoing weight. On low sinks use $y_v<c$, taking the average of the two incoming comparisons before using that inequality. Integrating gives
$$
              (.5-c)l\le\sqrt{lV}+2(\omega-V).
$$
Indeed the low mark is the same in both orientations, and each added arc is charged at most once at each end. If $l\ge.10$ the right side is at most $\sqrt{.0016l}$, by monotonicity in $V\le\omega\le4h\le.0016$ of $\sqrt{lV}-2V$. This contradicts $.14^2\cdot .10>.0016$.

Discard low cells in a temporary count. If $q$ is their matching fraction, the full forward cut among the others has mass at most $(1-q)^2/4$ in that matching. By (2) on this same low set, $\mathbb E q^2\le(l+l^2)/2$. The loss from $1/4$ is therefore at least $(3-l)l/8\ge cl$. The omitted mass meeting the low cells is at most $\mathbb E1_{\rm low}(M+m)$ in the two-orientation average. The omitted mass outside the forward cut among the others is at most $\mathbb E1_{\rm high}m$. Consequently
$$
 0\le\mathbb E[1_{\rm high}m+1_{\rm low}(M+m-c)] .
$$
Pointwise $m+\frac12[1_{\rm high}m+1_{\rm low}(M+m-c)]\le(2/c)Mm$. On $M\ge c$ this is immediate. Otherwise test $m=0$ and $m=M$ by linearity, with the latter difference equal to $-(2/c)(M-c/2)^2$. This proves (3). The original common cuts and their source set are unchanged.

## 3. Accounting on the two minority rectangles

Use the sign definitions of [common cut rates §3](common-cut-rates.md). At label $s$ the source and sink counts divided by $n$ are $a_s,b_s$, of sum $1/2$ in mean absolute error. Write $u_s=\min(a_s,b_s)$, $d_s=1/4-u_s$. At an occupied $(i,t)$ the source sign is $c(i,t)=+1$ on the source projection $A$ and $-1$ otherwise. On the support $F(i,s)H(s,t)=1$, let $P_s(i,t)$ be the product of the signs on the two cells at label $s$ in row $i$ and symbol $t$. Here $P_s$ denotes a sign product only. Use full product measure on $(i,t)$ and put
$$
      M_s=\Pr(A=1,\ P_s=-1),\qquad
      \phi_s=\Pr(G=1,\ P_s\ne c).
$$
Only defined products contribute. The counts give
$$
   \mathbb E_s M_s\le r^2/2-V/4,\qquad
   \phi_s=d_s^2+(1/2-\sigma)/8+2M_s+o_{L^1(s)}(1).                 \tag{4}
$$
For the first, $8\mathbb E M_s$ counts source starts with unequal end marks in occurrence units. The two cuts there differ by one, so this is at most the sum of their distances from $D$, namely $4\omega-2V$, up to vanishing angle errors. For the second, count the same-sign $G$ positions by the two rectangles, obtaining $(a_s^2+b_s^2)/2$. Subtract the whole source projection on the support, of mass $\sigma/8$ by the two cuts of $F,H$ as in [minority refinement §3](minority-refinement.md). Add twice $M_s$. This verifies the budget and sign formula in round 3 A, keeping the average variance.

Split the labels into $I=\{u_s<.04\}$, $J=\{u_s\ge t_0\}$, $K$ the remainder, with $t_0=.188$. Put $M_U=\mathbb E_s1_U M_s$ in full label units for each class. Let $\mu=\mathbb E_s1_I u_s$. We claim
$$
       .1425\mu\le M_I+V/4,\qquad
       M_s\ge .00221-o_{L^1}(1)\quad(s\in K).                      \tag{5}
$$
To prove the first, let $m_i^X$ count, divided by $n$, the minority cells in row $i$ of labels in $I$, and use $m_t^Z$ at symbols as well. In both marginal laws the mean is $\mu$. These are **half** the corresponding cell fractions in integrated error by the degrees. The minority cell set has actual-cell density $2\mu$. Thus for $m_*$ denoting the equal mixture of the two profiles, (2) gives
$$
                     \mathbb E m_*^2\le\mu/4+\mu^2/2 .
$$
In this mixture write $\delta=1/2-p$ at the corresponding matching. At label $s$ count all source projection pairs from minority rows to both symbol classes, then subtract the pairs from minority rows to minority symbols, using $A\le G$ on that rectangle. The first count is $\frac14\mathbb E_i1_{R_s^{\rm min}}p_i$ in absolute label mean error, by removing $H(s,t)$ by its cut at fixed $i$ and using the row degrees. The subtracted count is at most $u_s^2/2$ by the cut of $G$. Repeat starting with minority symbols. The two resulting **opposite-sign** rectangles are disjoint. Thus
$$
     M_I\ge\mathbb E_s1_I u_s(1/4-u_s)-\tfrac12\mathbb E\delta m_*
          \ge .21\mu-V/4-\tfrac14(\mu/4+\mu^2/2).
$$
This proves (5) since $\mu\le.04$. The one-sided calculation alone in the orientation with smaller variance gives
$$
                 M_s\ge u_s(1/4-u_s)/2-r\sqrt{u_s}/4              \tag{6}
$$
up to vanishing mean deficit. On $[.04,.188]$ the right side at $r=1/30$ is concave, with second derivative $-1+r/(16u_s^{3/2})<0$. Both endpoint values exceed $.00221$.

## 4. A matching from both labels and the error on its diagonal

Write $\alpha=|J|/n$, $\delta_J=\mathbb E_s1_J b_s$, and $\Phi=\mathbb E_s1_J\phi_s$. For an occupied pair $(i,t)$ define
$$
   e_{it}=\mathbb E_s1_J(s)F(i,s)H(s,t)1_{\{P_s(i,t)\ne c(i,t)\}} .
$$
Use zero off occupied pairs. Let $\mathcal D$ be the set of occupied pairs whose actual cell is a sink with label in $J$. Its area is $\delta_J$. Write $\Phi_{\mathcal D}=\mathbb E_{i,t}1_{\mathcal D}e_{it}$, so $\mathbb E e_{it}=\Phi$. The following strengthens the comparison in common cut rates (6):
$$
 \boxed{\quad
   \alpha\delta_J/4
     \le\Phi_{\mathcal D}+4\alpha\Phi-16\mathbb E e_{it}^2
     \le\delta_J/64+4\alpha\Phi.\quad}                              \tag{7}
$$

For two labels $s,s'\in J$, use their common row and symbol supports. On each support compare the two sign assignments by taking their product. A pair of positions, one on each support, disagrees if the two resulting products are opposite, equivalently $P_s\ne P_{s'}$. The actual cells at **either** label inside these supports form one matching up to a total of $o(n^3)$ collisions over the label pairs. Indeed the only possible row collision requires both symbols at the common row to be active at the other label. This violates its angle flip. The symbol collision is dual, and equal labels cost $O(n^2)$ incidences. Discarding all colliding entries suffices. In particular the actual sink cells on the two diagonals that disagree form such a matching.

For clarity, let $j_{ss'}$ be the number of these disagreeing sink entries divided by $n$, counting both labels. The occupied area of disagreement inside the two common supports is at least $j_{ss'}/16$ in mean deficit. Both support sizes are $n/4+o_{L^1}(n)$. Equalize them by trimming the larger, losing at most the size difference in matching pairs. If the common size is $m$ and the positive row and negative column fractions are $x,y$, a matching of disagreements has at most $m(1-|x-y|)$ pairs. The disagreement proportion is at least $(1-(x-y)^2)/2\ge(1-|x-y|)/2$. The cut of $G$ on the two rectangles supplies half the disagreeing positions to within $o(n^2)$. This proves the claimed factor, including the collision errors.

Average over ordered label pairs in $J$ with full denominators. At each $(i,t)$ the active label mass $q_{it}=\mathbb E_s1_J F(i,s)H(s,t)$ is $\alpha/4+o_{L^1}(1)$ by the two unmarked shadow cuts. The averaged matching count is
$$
      \mathbb E_{s,s'}1_J(s)1_J(s')j_{ss'}
              =2\mathbb E_{i,t}1_{\mathcal D}(q_{it}-e_{it})
              =2(\alpha\delta_J/4-\Phi_{\mathcal D})+o(1).
$$
Indeed at the actual sink label the product of its two signs is positive, while $c=-1$. The other label disagrees with that product exactly when it predicts correctly. Both choices of the actual label are included. Meanwhile the averaged occupied disagreement area is exactly
$$
        2\mathbb E_{i,t}e_{it}(q_{it}-e_{it})
             =\alpha\Phi/2-2\mathbb E e_{it}^2+o(1).
$$
The two label draws are independent in this last sum at a fixed occupied position. Comparing with the matching count divided by $16$ proves the first inequality of (7). For the second, use $x-16x^2\le1/64$ on $\mathcal D$ and drop the nonpositive contribution off it. In particular no division by a small sink fraction is needed.

## 5. The size of the mixed class

Take $D_0=.03845>1/(60\sqrt{t_0})$ and $U_0=1/4-D_0$. By (6), on $J$,
$$
  d_s\le D_0+2M_s/t_0,\qquad
  d_s^2\le D_0^2+2(1/4-t_0+D_0)M_s/t_0
$$
in mean positive excess. For the second bound factor at $D_0$ using $d_s\le1/4-t_0$. Negative $d_s$ have vanishing mean absolute contribution by degrees. Thus by (4)
$$
 \delta_J\ge U_0\alpha-2M_J/t_0,\qquad
 \Phi\le A_0\alpha+B_0 M_J,\quad
 A_0=D_0^2+1/240,\quad B_0=2+2(1/4-t_0+D_0)/t_0.
$$
Since $(\alpha/4-1/64)\delta_J\le4\alpha\Phi$ by (7), we obtain
$$
                         \alpha\le .1091+493M_J .                 \tag{8}
$$
This is automatic for $\alpha\le1/16$. Otherwise insert the lower bound on $\delta_J$, drop the positive contribution $2M_J/(64t_0)$ on the left and divide by $\alpha$. The resulting intercept and slope are $(U_0/64)/(U_0/4-4A_0)$ and $(4B_0+1/(2t_0))/(U_0/4-4A_0)$, respectively. Their common denominator is positive.

Let $B,L$ partition the labels in $I$ according to majority source or majority sink, with densities $\beta,\lambda$. Put $\kappa=|K|/n$. Then
$$
 \beta+\lambda=1-\alpha-\kappa,\qquad
 \beta\ge .5-r-2\mu-.92\kappa-(.5+2D_0)\alpha-4M_J/t_0 .           \tag{9}
$$
In fact the total source fraction is at least $.5-r$. The source contribution in actual-cell units from $B$ is at most $\beta$, from $L$ at most $2\mu$, from $K$ at most $.92\kappa$ by $u_s\ge.04$, and from $J$ at most the last two terms by the estimate on $d_s$. Label degrees suffice to account for the negligible errors.

## 6. Paying for the two protected lists

A forward cell cut inside the union $\{s\in B\text{ or }b\in L\}$ requires a minority at either the sink end in $B$ or the source start in $L$, with $s$ the end label and $b$ the middle label. The arc marginals charge at most $2\mu$ together by disjointness of the label classes. All other omissions in the union cost at most $\omega\le r^2$ on average over orientations, and membership of the union is common to both. As in [end rectangles §§3–4](end-rectangles.md), take the disjoint lists with $s\in B$ and with $b,s\in L$. Their original masses are $\beta,\lambda^2$ up to vanishing errors. Apply that note's gain table to the two lists **before** omission. Disjoint occurrence lists with common tips can be added because positive excess above a nonnegative cap is superadditive on nonnegative arguments. Every unit of deletion lowers the sum by at most one unit. Thus a lower bound for the left side of (1) is
$$
      \frac{g(\beta)+j(\lambda)-b_0}{1.6}-2\mu-r^2,
 \quad
 g(x)=\min(x^3/6,x^2/15),\quad
 j(x)=\frac{x^4}{3}\left(\frac1{4+x}+\frac1{12+x}\right).
$$
Here we used $\beta+\lambda^2\le1$ and relaxed the denominator on nonnegative gains from $1.6-b_0$ to $1.6$. A list of limiting density zero can simply contribute zero.

For $0\le x\le1$ use
$$
           g(x)/1.6\ge .032x-.006827,\qquad
           j(x)/1.6\ge .02267x-.00760 .
$$
For the first part take the tangent to the cubic at $.32$ and complete the square for the quadratic. For the second, $x^4/(a+x)$ is convex for $a>0$, by differentiating twice. The tangent at $.45$ has slope above $.02267$ and intercept above $-.00760$ after division. Write $z=.02267,\ d=.00933$ and $k=z+(.5+2D_0)d=.028052477$. By (9), the linear terms have sum at least
$$
 z+d(.5-r)-2d\mu-(z+.92d)\kappa-k\alpha-4dM_J/t_0 .
$$
Use (8) on the last two terms involving $J$. The variable costs, including the actual minority loss, satisfy
$$
 \begin{split}
  (2+2d)\mu &\le14.2(M_I+V/4),\\
  (z+.92d)\kappa &\le14.2 M_K,\\
  (493k+4d/t_0)M_J &\le14.2 M_J .
 \end{split}
$$
The first two use (5). By (4) the common bill is at most $14.2 r^2/2$. Add the cost $r^2$ for the omissions outside the forward cuts to prove (1). All coefficients have been rounded in the weaker direction. No inference about the large-$h$ range follows from the numerical optimization obstructions for the previous estimates.

## 7. A larger uniform agreement gap, without the path condition

For every mask in the subcubic half regime the auxiliary score $\bar q=(q_X+q_Z)/2$ satisfies
$$
 \boxed{\quad \mathbb E(1-D)\bar q+(\mathbb E D-1/4)_+
                  \ge 1/12+.0000037-o(1).\quad}                  \tag{10}
$$
This strengthens [minority refinement (1)](minority-refinement.md). For $\bar q$ neither centre hypothesis is needed. Under $K_+^Y=o(1)$ we may replace $\bar q$ by $Q_Y$ by [cycle bias (5)](cycle-bias.md). In particular for $e\le1/4+o(1)$ in this case, $\liminf\sqrt{D_4M_R}\ge1/192+.0000037/16$ in the notation of minority refinement (2). The statement is a score bound. It gives no general polynomial scale for $m_R$.

Since $0\le\bar q\le1$, adjust the mask monotonically to mean exactly $1/4$. The new retained score is at most the original left side. Suppose on a subsequence the new retained score tends to $1/12+g$ with $g\le.0000037$. By the product of the three retention weights in [excess covariance §4](excess-covariance.md), $h\le3g$ in the limit. Thus §§2–5 apply with $r=.00556$ since $3\cdot.0000037<.36r^2$. Write $m_0=r^2/2$. By (4) and (5),
$$
       \mu\le m_0/.1425<.000109,\qquad
       \kappa\le m_0/.00221<.007 .
$$
For $J$ keep the first inequality of (7) and drop its negative term. It gives $\alpha\delta_J/4\le(1+4\alpha)\Phi$. Use §5 with $D_0=.00642>r/(2\sqrt{t_0})$, $A_0=D_0^2+r/8$ and $U_0,B_0$ recomputed there. Then
$$
   \alpha(U_0\alpha-2m_0/t_0)/4\le(1+4\alpha)(A_0\alpha+B_0m_0).
$$
The left minus the right has positive leading coefficient, negative constant and value above $.000002$ at $.037$. Thus $\alpha<.037$. We have $\beta+\lambda>.956$, and $\max(\beta,\lambda)\le.5+r+2\mu<.506$ since the majority of each class counts toward its own cell sign. In particular $\min(\beta,\lambda)>.45$.

Use the opposite comparison of minority refinement §4 at $P=B\times L$ and its reverse $P^-$. Write $u=\mathbb E D(1-\bar q)$, and $\pi_X,\pi_Z$ for the probabilities of a monochromatic triple of signs on a cycle. Thus $g=u+(\pi_X+\pi_Z)/3$. The negative-bit injection of [opposite cuts §6](opposite-cuts.md) and [active six-cycles (4)](active-six-cycles.md) give the lower estimate in
$$
 \frac{\beta^2\lambda^2\max(\beta,\lambda)}{84}
 \le\mathbb E 1_P(1-\bar q)+\mathbb E1_{P^-}\bar q
 \le 2u+2r^2+(\pi_X+\pi_Z)/2+4\max(\beta,\lambda)\mu .            \tag{11}
$$
For the upper estimate, in each orientation keep the forward cell cut on $P$ and its reverse on $P^-$. The cost of the remainder of $P$ is at most $2\max(\beta,\lambda)\mu$ in the limit. Indeed at a minority start in $B$ require the end to have its label in $L$, and at a minority end in $L$ require the start to have its label in $B$. In the matching the two counts factor by the tournament cut since each test is a single vertex test. The opposite **label** fraction is $\lambda$ or $\beta$ in mean absolute error over the matchings by the original shadow cuts of $H$ or $F$. This argument uses no per-cell estimate for the ordered label-pair bias. The two minority counts together are at most $2\mu$ in cell units. The same charge applies to $P^-$ outside the reverse cut. Rotate a remaining reverse agreement to the unique forward arc on its cycle. That arc fails or all signs agree. Replace the two forward failure costs by the omitted failure costs plus at most twice the mean added mass $\omega-V\le r^2$. This proves (11).

For fixed sum $s$ and smaller argument $x$ here, $x>2s/5$, so $x^2(s-x)^3$ is nonincreasing up to $s/2$. Hence the left side exceeds $.4775^5/84$, whereas the upper bound is at most
$$
       2\cdot .0000037+2(.00556)^2+4\cdot .506\cdot .000109
                          <.4775^5/84 .
$$
This contradiction proves (10).


## 8. Checks and scope of the comparison

[DATA] [Checks](check_two_label_budget.py) verify the five strict margins by comparison of rational squares, both estimates for the mixed class, the two-label prices, and the score contradiction with margin above $.0000056$. The 130 finite partial Latin boards supply 18,588 label pairs, 2,782 collisions kept as corrections, 16,982 occupied counts, 260 double counts of both diagonals, 1,300 minority comparisons and 260 projection expansions, 259 with nonzero covariance correction. There were 64 reverse rotation and 36 ordered incidence tests. The checks do not prove the cut, flip, posterior or limiting claims.

The numerical obstruction in round 3 A concerns its particular relaxation. The comparison (7) changes the two-label inequality, (3) changes the available budget and §6 prices different lists. We did not use an optimizer certificate from that review. The hand proof of (10) retains the active six-cycle and opposite-arc inputs of minority refinement. There is no inference here that a general deletion satisfies the path assumption of (1), or that either reversal sign must vanish.

