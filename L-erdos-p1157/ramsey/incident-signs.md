# Transport from an omitted incoming arc

[JOINT PROOF, provisional hand proof] We work in the unmarked half regime of [cycle bias §1](cycle-bias.md) with $N=o(n^3)$ and $K_+=o(1)$ at output $Y$. The first result keeps the incoming omitted degree at the cell where the next arc starts. The second keeps the two signs used in the vertex projection. All errors are in original denominators.

## 1. Conditional transfer with two masks

Use the $X$ orientation first. Write an ordered cycle at $t$ as
$$
      f=(k\to i),\qquad a=(i\to j),\qquad h=(j\to k).
$$
These letters in subscripts denote arcs, not shadow signs. Set
$$
 s_a=g(k,z_{ij}),\quad s_f=g(j,z_{ki}),\quad s_h=g(i,z_{jk}),
 \qquad J_a=(s_a+s_f)/2,\quad J_f=(s_f+s_h)/2,\quad J_h=(s_h+s_a)/2.
$$
Write $H_a=|J_a|$ and similarly for the other arcs. Let $I$ be the indicator of three equal signs, $\pi=\mathbb E I$, $M=(J_a+J_f+J_h)/3$. Then $H_a+H_f+H_h=1+2I$. The full arc includes $t$. Write $q_a=\mathbb E[H_a\mid a]$. Given $a$ each $J$ has conditional mean $d_{ij}+o_{L^1}(1)$ by [cycle bias (4)](cycle-bias.md), with the clipped skew bias of [vertex signs §2](vertex-signs.md). Use the same rule with any arc distinguished.

For arbitrary functions $U_f,V_a$ of the indicated arcs of modulus at most one,
$$
        \boxed{\quad \mathbb E U_f V_a(J_f-J_h)=o(1).\quad}       \tag{1}
$$
This is stronger than the conditional means with one of those masks absent. Indeed $2(J_f-J_h)=s_f-s_a$. At fixed $t,i$ sum first on all incoming and outgoing pairs with no closing test. Both signs have vanishing cut on this rectangle by the cut of $g$ and injectivity of $j\mapsto z_{ij}$ and $k\mapsto z_{ki}$ respectively. The masks remain separate. On the transitive part $k\to j$, the signs agree outside $o(n^4)$ exceptions by the occupied test of [centre split (3)](../centre-split.md) on $i\to j$ with extra cell $(k,b_i,z_{ki})$. Subtract that part and charge the angle failures as in cycle bias §2. This proves (1), including for choices depending on the common cell. It compares $J_f$ to $J_h$, not to $J_a$.

Let $D$ be arbitrary occurrence weights in $[0,1]$. Write $e=\mathbb E D$, $S_D^X=\mathbb E D_a q_a$, $\pi_D=\mathbb E D_f I$ and let $y_c$ be the incoming omitted proportion at cell $c=(i,b_i,t)$ in its matching, zero for zero indegree. Then
$$
 \boxed{\quad
   \mathbb E_a\left(q_a+2|d_{ij}|+y_c-1\right)_+
                   \le 2(e-S_D^X)+2\pi+\pi_D+o(1).
 \quad}                                                          \tag{2}
$$
The same inequality holds with $3|d_{ij}|$ in place of $q_a+2|d_{ij}|$.

In fact $\mathbb E[D_f\mid a]=y_c+o_{L^1(a)}(1)$ by replacing the closing arc by $1/2$ at fixed $t,i$ against the incoming weight and any outgoing test, then using the degree estimate. Take $U_f=D_f$ in (1) and test by the sign of the outgoing conditional difference. Thus in conditional absolute mean on $a$ we may replace $D_f J_f$ by $D_f J_h$. Using $2d_{ij}$ for the conditional mean of $J_f+J_h$ gives the majorant
$$
 q_a+2|d_{ij}|\le
  \mathbb E\big[(1-D_f)(1+2I)+D_f(H_a+2H_h)\mid a\big]+o_{L^1}(1)
$$
in mean positive excess. The last parenthesis $H_a+2H_h$ is at most $2(1-H_f)+3I$ in the four cases. Subtract $1-y_c$, take the positive part and integrate to get (2). The variant follows from $|d_{ij}|\le q_a$ in mean positive excess. This argument also gives
$$
    \mathbb E_a|\mathbb E[D_f M\mid a]|
                     \le \tfrac23(e-S_D^X)+\pi_D+o(1).           \tag{3}
$$
Thus an incoming arc with high agreement contributes little to the mean of the three signs at the next arc when the monochrome count is small. A restriction on the preceding arc is essential here.

For the other orientation the start cell is the same. Put $S_D=\mathbb E DQ$ and $\epsilon=\mathbb E Q-1/3=(\pi_X+\pi_Z)/3+o(1)$. By convexity and [cycle bias (5)](cycle-bias.md),
$$
 \boxed{\quad
   \mathbb E_\tau\left(
     Q_\tau+|d_{ra}|+|d'_{tc'}|+\tfrac12(y^X_{(r,b,t)}+y^Z_{(r,b,t)})-1
                       \right)_+
            \le 2(e-S_D)+\tfrac92\epsilon+o(1).
 \quad}                                                          \tag{4}
$$
Here the triangle is $((a,s,t),(r,b,t),(r,s,c'))$ and $d'$ is the transposed bias. This is a joint condition on every mask, without any requirement that the two incoming proportions coincide.

## 2. A product-law consequence at saturation

Suppose $e-S_D=o(1)$ and $\epsilon=o(1)$. Each orientation then has $e-S_D^X=o(1)$ and $\pi_X=o(1)$, with the analogous assertions on $Z$. In the following test sample a uniform actual cell $c=(i,b,t)$, then an independent uniform vertex $j\in X$. We have
$$
          \mathbb E_{c,j}(3|d_{ij}|+y_c-1)_+=o(1).               \tag{5}
$$
In particular this does not require $j$ to be active in the matching or to have a specified arc to $i$.

To prove this fix $\eta>0$. If $3|d_{ij}|+y_c>1+\eta$ has positive mass on a subsequence, we may bin $y_c$ on a sufficiently fine fixed mesh. In one bin, with lower endpoint $v$, a positive mass remains with $3|d_{ij}|>1+\eta/2-v$. The bin restricts the position $(i,t)\mapsto b$ of the actual partial Latin table. The other test is a mask on $i,j$ alone. The cut of $G$ at fixed $i$ inserts $G(j,t)=1$ on half the mass up to negligible error. Now [moving glue §1](moving-glue.md) on that position with test point $j$, masks on $i,j$ and $t,j$, inserts $F(j,b)=0$ on positive mass. These records give arcs $i\to j$ outside the negligible angle errors. This contradicts the variant of (2) with the fixed margin $\eta/2$. Integrate by boundedness.

One may sample independent actual cells at both endpoints of a uniform pair and use the larger incoming degree in (5), since the input bias is skew. The replacement of the row marginal costs only a vanishing total variation error. This transfer is qualitative. The positive deficit constants of moving glue can depend on the input mass. In particular (2) with a fixed nonzero error does not transfer at the same constant.


## 3. A quantitative loss in the two-sign projection

In the first orientation use the notation of [vertex signs §2](vertex-signs.md). To distinguish the vertex parameters from the weights and cells, write
$$
     D_i=\mathbb E_j |d_{ij}|,\quad c_i^2=\mathbb E_j(1-d_{ij})d_{ij}^2,
     \quad \epsilon_i=\tfrac23\mathbb E[I\mid i],\quad
     Y_i=\mathbb E_{c\mid i} y_c ,
$$
where $c$ is a uniform cell at the input $i$. Use $i$ for the vertex shared by $f,a$, so $f$ is incoming. Put $\eta_i=\mathbb E[D_f(1-H_f)\mid i]$ and $\pi_{i,D}=\mathbb E[D_f I\mid i]$. Then in mean positive excess,
$$
  \boxed{\quad
     6D_i\le 1+c_i+6\epsilon_i-.27Y_i+
                .52\sqrt{\epsilon_i}+3\eta_i+2\pi_{i,D}.
  \quad}                                                         \tag{6}
$$
This strengthens the projection on vertices with substantial incoming omissions and little accompanying error. In mixture mean over orientations we obtain
$$
       6\langle D_i\rangle\le 1+\langle c_i\rangle
             +9\epsilon-.27e+.52\sqrt{\max(0,\epsilon)}
                                  +3(e-S_D)+o(1).
$$
Use the original bound $6D_i\le1+c_i+6\epsilon_i$ as well.

### 3.1. The omitted terms

Use $A=T_{ki}, B=T_{ij}$ for the two skew signs of vertex signs, choosing opposite signs at off-diagonal ties. In particular $|A+B|=1+AB$. All of the following conditional replacements have negligible mean absolute error over $i$. We have
$$
  6D_i=3\mathbb E[(A+B)M\mid i]+o_{L^1}(1)
$$
by the two opposite tilts. On the part with $D_f$, replace $3BM$ by $B(J_a+2J_h)$ using (1), and $3AM$ by $A(2J_a+J_h)$ using the equality of the three conditional means given $f$. Thus the omitted contribution is at most
$$
 \mathbb E[D_f\{(2A+B)J_a+(A+2B)J_h\}\mid i]
             \le 3\eta_i+6\pi_{i,D}
$$
up to the errors. This is immediate from the support of the two agreements when $I=0$, and the bound six otherwise. On the complement, $3|M|=1+2I$ and $1+AB\le2$. Its contribution is at most
$$
           \mathbb E[(1-D_f)(1+AB)\mid i]+6\epsilon_i-4\pi_{i,D}.
$$
It remains to bound this first term, denoted by $L_i$.

### 3.2. The marked Gram estimate

Put $u_c(j)=f(j,b_i)g(j,t)$ for $c=(i,b_i,t)$, $r_i=\mathbb E_j T_{ij}$ and $b_c=\langle T_{i,\cdot},u_c\rangle$. By vertex signs §2.1 the conditional means at a cell of $A$ and $B$ are $-r_i-b_c$ and $r_i-b_c$ in mean absolute error. Replacing the closing arc by its cut value also works with the incoming factor $D_f A$, whose conditional mean has modulus at most $y_c$ in the full incident law. Thus
$$
 \begin{split}
   L_i&\le 1-Y_i+c_i-r_i^2+|r_i|Y_i+\mathbb E_{c\mid i} y_c|b_c|,\\
   L_i&\le 2(1-Y_i)
 \end{split}
$$
in mean positive excess. Here $\mathbb E_{c\mid i} b_c^2\le c_i$ in that sense by the Hilbert–Schmidt comparison. In the first line we used the unrestricted $AB$ expectation before paying the subtracted part.

For $C(c,c')=\langle u_c,u_{c'}\rangle$, on independent uniform cells at $i$,
$$
    \mathbb E_{c,c'\mid i} (|C(c,c')|-1/3)_+\le\epsilon_i
$$
up to vanishing mean excess. This follows from [angle Gram (5)](angle-gram.md) and outgoing conditional Jensen as in vertex signs §2.2, keeping the factor $1-d_{ij}$. By Cauchy against $T_{i,\cdot}$,
$$
    \left(\mathbb E_{c\mid i} y_c|b_c|\right)^2
    \le \left\|\mathbb E_{c\mid i}y_c\,\operatorname{sign}(b_c)u_c\right\|^2
    \le Y_i^2/3+\epsilon_i
$$
up to the same type of error. The unsquared left side before squaring is also at most $Y_i$. For $Y,\epsilon\ge0$,
$$
   \min(Y,\sqrt{Y^2/3+\epsilon})\le Y/\sqrt3+.52\sqrt\epsilon .
$$
Indeed subtract $Y/\sqrt3$. The maximum occurs at $Y=\sqrt{3\epsilon/2}$ and $(1-1/\sqrt3)\sqrt{3/2}<.52$. Taking square roots preserves vanishing mean error by Cauchy. Now $|r_i|Y_i-r_i^2\le Y_i^2/4$. For $Y_i\le.60$ use $1-1/\sqrt3-.60/4>.27$, and above $.60$ use $2(1-Y_i)\le1-.27Y_i$. This gives
$$
                   L_i\le1+c_i-.27Y_i+.52\sqrt{\epsilon_i}
$$
up to vanishing mean excess, completing (6).


## 4. Using the omission constraints in the score estimate

Here $D$ is the suppressed occurrence weight, $R=1-D$, $p=1-e$, $S_R=\mathbb E RQ$. Use $m_R$ for the sum of retained weights at a tip and $\theta=\mathbb E R\log^+ m_R/\log v_*$ with $v_*=n/(1+N/n^2)$. Keep the notation $j,h,J,r_R,r_D$ from [joint profiles §§1–3](joint-profiles.md). For $0\le\alpha\le.10$, $\beta\ge0$, $\alpha+\beta<1$, those sections give
$$
     S_R\le \langle w_i D_i\rangle+\alpha r_R+\beta r_D+
          eJ(\alpha+\beta)+2.867\sqrt{p\theta}+o(1).
$$
Here $u=(v-\alpha)_+$ at each entry of the two median profiles, $w_i$ averages its own row mean and the opposite column mean of $u$, and $\bar u=\langle w_i\rangle$. Put $b=.60-\alpha$ and $W=b+.20$. The own row mean is at most $b$ by [threshold signs §4](threshold-signs.md), and the column mean is at most $1-\alpha$, so $0\le w_i\le W$. Profiles maximize the two separate bounds before they are averaged.

We include two optional nonnegative multipliers $t,s$. For $t$ use threshold signs §6,
$$
  \langle D_i\rangle\le 1/3+e/2-3S_D/2+5\epsilon/2+o(1).
$$
For $s$ use the mixture inequality in §3 here. Reserve a coefficient $\mu>0$ to absorb $s(.52/6)\sqrt{\epsilon}$ at cost $P=(.52s/6)^2/(4\mu)$, with $\mu=P=0$ allowed for $s=0$. In these estimates $\epsilon$ may be taken to be the nonnegative mixture $\langle\epsilon_i\rangle$ at negligible cost. Set
$$
   C=.2546,\quad B=(1+C)/6=.2091,\quad
   L(c)=\tfrac34\lambda(c^2-c/12-1/27),\quad l=L'(C)
$$
for $\lambda>0$. By scaling [threshold signs (4)](threshold-signs.md), $\langle L(c_i)\rangle\le\lambda\epsilon+o(1)$. Put
$$
 \begin{split}
   w_0&=t+s,\quad Z(w)=1-3t/2-s/2-\mu-\lambda-w,\\
   k(w)&=(w-t)/6-l-.285 Z(w),\qquad d=(s/6-l)^2/(3\lambda),\\
   K_+^{\rm price}&=\frac{(5k(W)_+)^2}{3\lambda+2.56 Z(W)},\qquad
   K_-^{\rm price}=\max\{d/(b-w_0)^2,(Bw_0+d)/b^2\}.
 \end{split}
$$
In this section write $K^+,K^-$ for these two prices, distinct from the reversal counts. The finite sufficient tests are
$$
     Z(W)\ge0,\quad k(b)\le0,\quad l\le(b-t)/6,\quad 2(w_0+d/B)<b,\qquad
     2\max\{K^+/4,K^- b^2/(.36-2\alpha)\}\le B.                  \tag{7}
$$
Under these conditions,
$$
 \boxed{\quad
   (1-3t/2-s/2) S_D\ \ge\
    (1-t)/3-B(b-t)+L(C)-P-
    (t/2+s/2-.27s/6)e-\alpha r_R-\beta r_D
                       -eJ(\alpha+\beta)-2.867\sqrt{p\theta}-o(1).
 \quad}                                                          \tag{8}
$$

To see this first subtract $t+s$ from each price $w_i$ and put the two bounds for $\langle D_i\rangle$ into the missing terms. With the reserved coefficients above, an upper bound on $\langle w_i D_i-\epsilon_i\rangle$ is
$$
 t(1/3+e/2-3S_D/2)+s((e-S_D)/2-.27e/6)+P+
 \left\langle
       (w_i-w_0)D_i+s(1+c_i)/6-Z(w_0)\epsilon_i-L(c_i)
 \right\rangle +o(1).
$$
For $w=w_i$ the expression inside brackets is bounded above by
$$
       (w-t)B-L(C)+K^+(w-b)_+^2+K^-(b-w)_+^2                    \tag{9}
$$
in mean positive excess. In fact at $w\ge w_0$ use $D_i\le(1+c_i)/6+\epsilon_i$. With $x=c_i-C$, after subtracting the affine terms of (9) the upper bound is
$$
       ((w-t)/6-l)x-\tfrac34\lambda x^2-Z(w)\epsilon_i .
$$
For $x\ge0$ use $\epsilon_i\ge.285x+.64x^2$ from threshold signs (5). The new linear coefficient is at most $5k(W)_+(w-b)_+$ by (7) and interpolation to $W=b+1/5$. Complete the square to get the upper-tail penalty. For $x<0$ the ratio $(l-(w-t)/6)_+/(b-w)$ on $w_0\le w<b$ is maximal at $w_0$ by $l\le(b-t)/6$. The coefficient is harmless for $w\ge b$ and completing the square below $b$ costs at most $d(b-w)^2/(b-w_0)^2$. Finally when $w<w_0$ use only $D_i\ge0$ and $\epsilon_i\ge0$. The excess over the affine terms is at most $(w_0-w)B+d$. Its ratio to $(b-w)^2$ is largest at zero by $2(w_0+d/B)<b$. This proves (9).

To integrate the penalties, set $g(v)=(v-.60)^2-2(\alpha-v)_+$. The upper penalty uses just the opposite column, since the own row has mean at most $b$, and thus gets a factor $1/4$. The lower one uses both means by Jensen. After averaging the two orientations it suffices to integrate
$$
     (K^+/4)(u-b)_+^2+K^-(b-u)_+^2\ \le\ B g(v)/2 .
$$
Indeed the two supports are disjoint at this point. Above $\alpha$ we have $g(v)=(u-b)^2$. Below $\alpha$ it is at least $.36-2\alpha$, and $b^2\ge .36-2\alpha$. By threshold signs §4 the mean price loss is therefore at most $B(b-\bar u)$. Substituting (9) and the score identity $S_D+S_R=1/3+\epsilon+o(1)$ proves (8).


## 5. Numerical consequences and limitations

Use $T=\lfloor C_0 v_*^\gamma\rfloor$ with $C_0>0$ fixed and $R_\tau=\min(1,T/m)$ on every tip, before taking any arbitrary occurrence deletions. Then $e=M_0^{-1}\sum_\omega(m(\omega)-T)_+$, $2.867\sqrt{p\theta}\le b_0(1-e)+o(1)$ where $b_0=2.867\sqrt\gamma$. Put $u_0=1$ generally, or $7/9$ under the extra quadratic count by [label cycles §6.2](label-cycles.md). Thus $S_D\le u_0e+o(1)$. Choose $0<z,y<1$ and
$$
      \alpha=j(y)(1-z)^2/2,\qquad \beta=j(y)-\alpha .
$$
By [joint profiles (9)](joint-profiles.md), $\alpha r_R+\beta r_D\le\alpha/2+(\beta-\alpha)e/(2-z)+o(1)$ and $J(\alpha+\beta)=h(y)$. So (8) yields
$$
   \liminf e\ \ge\
   \frac{(1-t)/3-B(b-t)+L(C)-P-\alpha/2-b_0}
        {(1-3t/2-s/2)u_0+t/2+s/2-.27s/6+
                                  (\beta-\alpha)/(2-z)+h(y)-b_0}.
$$
All entries below have positive denominator and $1-3t/2-s/2>0$. Each guaranteed fraction is strictly below this ratio. Parameters are $1000(z,y,t,\lambda)$ with $s=\mu=0$.

| $\gamma$ | parameters | $N=o(n^3)$ | parameters | $N=O(n^2)$ |
| --- | --- | --- | --- | --- |
| $10^{-10}$ | $502,752,95,109$ | $.13808$ | $438,719,0,269$ | $.16373$ |
| $10^{-6}$ | $522,761,90,112$ | $.13622$ | $445,723,0,266$ | $.16166$ |
| $1/40000$ | $549,775,0,241$ | $.12891$ | $474,737,0,258$ | $.15328$ |
| $1/10000$ | $579,789,0,235$ | $.12006$ | $510,755,0,249$ | $.14272$ |

With the hypotheses of §1, after any deletion of at most the tabulated fraction, a positive fraction of the original occurrences survive at tips with **remaining** multiplicity strictly above $T$. Indeed a deletion reduces the integer excess by at most one, as in [tip costs §1](tip-costs.md). This is an unscored result. For a simultaneous score threshold retain the earlier table of threshold signs §5.

The first two subcubic improvements use the omitted bias condition of threshold signs §6. The others in the table use the sharpened price bookkeeping alone. As a check actually using (6), the choice $1000(z,y,t,\lambda,s,\mu)=(502,752,56,120,50,22)$ proves $.13779$ at $10^{-10}$ under subcubic count. It does not improve the $.13808$ above. The loss from the square root of the monochrome excess matters. The conditions (2), (4) and (5) are stronger than an unrestricted mean constraint in some regimes but have not yet been used to beat this table.

[DATA] [Checks](check_incident_signs.py), seed 1157494 for the local Gram tests, give 32 local sign cases, 500 marked Gram comparisons, 2,700 price tests and nine rational interval certificates including the lower-tail slope condition. All nine deletion margins are strictly positive. The margin over $.14272$ is only $3605439853/105145731333000000$, so use the tangent prices as defined. The test script checks finite arithmetic. All cut, posterior and asymptotic comparisons remain hand proofs.

