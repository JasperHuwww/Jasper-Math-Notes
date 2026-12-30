# Arbitrary marks on the two end cells

[JOINT PROOF, provisional hand proof for independent audit] Use the subcubic half regime of [cycle bias §1](cycle-bias.md) with $K_+^Y=o(1)$. The extra parameter below measures the negative tail of a signed input bias on the mark. Vanishing monochrome cycle probability suffices to remove the tail term. We do not assume that property for a general host.

The obstacle in [label cycles (4)](label-cycles.md) is that a mark at $(k,y,t)$ depends on the very matching symbol $t$ one wants to average out. On the cycle $i\to j\to k\to i$ we put the mark at **$(j,y,P_yj)$** instead. It is the other end cell of the occurrence $j\to k$. It is defined on the whole set $j\to k$, including the transitive part used in the subtraction. This gives two signed conditional means, enough for the agreement at that occurrence. The resulting input bias need not be skew. We pay the two different endpoint densities together.

## 1. Statement

Use the full uniform law on the $M_0=(1/8+o(1))n^3$ occurrences
$$
   \tau=(v_X,v_0,v_Z)=((a,s,t),(r,b,t),(r,s,c))
$$
with all three outer pairs missing. Write $Q=Q_Y$, $v_*=n/(1+N/n^2)$ and $\epsilon=\mathbb E Q-1/3$. For **any** actual cell weights $\psi:E\to[0,1]$ put
$$
    \rho=\mathbb E_{v\in E}\psi(v),\qquad
    P_X(\tau)=\psi(v_X),\quad P_Z(\tau)=\psi(v_Z),\qquad
    P=(P_X+P_Z)/2 .
$$
Each end is asymptotically uniform on the cells in total variation by the arc degrees. Thus $\mathbb E P=\rho+o(1)$. Use $m_P$ for the sum of $P$ at a tip and $\mathcal E_T(P)=M_0^{-1}\sum_\omega(m_P(\omega)-T)_+$. For $T=\lfloor C_0v_*^\gamma\rfloor$ with $C_0>0$ fixed and $b_0=2.867\sqrt\gamma<1.60$ we obtain
$$
 \boxed{\quad (1.60-b_0)\mathcal E_T(P)
       \ge \rho^3/120-.45\epsilon-b_0\rho-o(1).\quad}               \tag{1}
$$
For $0<\rho\le1/2+o(1)$ we may increase the right side by
$$
                  \frac{(\rho^3/6)^2}{4\rho+\rho^3/6}.             \tag{2}
$$
The stronger localized error in §3 can replace $.45\epsilon$. For $\epsilon=o(1)$ and any density floor $\rho_0>0$, every such mark has positive original excess at $\gamma=\rho_0^4/120000$. In particular the set of occurrences with **at least one** end in an arbitrary dense set of cells has large multiplicities within that set of occurrences. Neither a specified end alone nor both ends simultaneously are asserted here.

**Application.** Let $D\in[0,1]$ be an arbitrary omission with mean $1/4+o(1)$ and let $h=H_X+H_Z$ be the sum of consecutive omission products as in [common cuts §1](common-cuts.md). Then
$$
 \boxed{\quad
   \limsup h\le .0005,\quad \limsup\epsilon\le .00012
     \quad\Longrightarrow\quad
   \liminf\mathcal E_T(1-D)>.000014
       \quad(\gamma=10^{-10}).\quad}                               \tag{3}
$$
This avoids the conversion to a label partition. [End rectangles §4](end-rectangles.md) handles much smaller $h$ at larger exponents without the assumption on $\epsilon$. Neither test implies an unrestricted quarter-deletion statement.

## 2. Two signed means with the other end marked

Work first at a symbol $t$, with $b_i=M_t i$, $z_{ij}=P_{b_j}i$ for the arc $i\to j$. Use $q_X$ for the agreement conditional on the distinguished arc in this orientation and $q_Z$ for its transpose, so $Q=(q_X+q_Z)/2+o_{L^1}(1)$ by [cycle bias (5)](cycle-bias.md). At row $j$ write
$$
 \begin{split}
 \psi_{jy}&=\psi(j,y,P_yj)\quad\text{on }F(j,y)=1,\\
 R_j&=2\mathbb E_y F(j,y)\psi_{jy},\\
 w_j(i)&=2\mathbb E_y F(j,y)\psi_{jy} f(i,y)g(i,P_yj),\\
 d_j(i)&=2\mathbb E_y F(j,y) f(i,y)g(i,P_yj).
 \end{split}
$$
Terms at absent cells are zero. Here $d_j(i)$ is the unmarked input bias $m_j(i)$ of cycle bias. Use its clipped skew version at negligible absolute mean cost. We have $|w_j(i)|\le R_j\le1+o_{L^1(j)}(1)$, $\mathbb E_jR_j=\rho+o(1)$ and $\mathbb E_i w_j(i)=o_{L^1(j)}(1)$. For the last estimate the column averages of $f(i,y)g(i,z)$ tend to zero in absolute mean on $(y,z)$ by the cut of $f$ for fixed $z$. The pair $(y,P_yj)$ recovers $j$.

On $i\to j\to k\to i$ use $s_1=g(k,z_{ij})$ and $s_3=g(i,z_{jk})$. These two are exactly the signs compared on **$j\to k$**. With the preceding arc $i\to j$ fixed, for $\ell=1,3$,
$$
  \frac8n\sum_{j\to k,\ k\to i}\psi_{j b_k}s_\ell
                  =-w_j(i)+o_{L^1(\text{arc})}(1).                \tag{4}
$$
Here and below use the original arc denominator. To prove this, first sum either sign on all $j\to k$ with the same mark. At fixed $t,j$ the first sum uses the cut of $g$ against the marked $k$ weights averaged over $i$, since $i\mapsto z_{ij}$ is injective. For the second use the same cut with $k\mapsto z_{jk}$ injective. Both sums after scaling are negligible in absolute arc mean. On the transitive subset $i\to k$ the signs agree apart from negligible mass by [centre split (3)](../centre-split.md) as in label cycles §2. The sum there of the second sign equals
$$
 8\mathbb E_y F(j,y)\psi_{jy}F(i,y)H(y,t)g(i,P_yj)
    =4\mathbb E_y F(j,y)\psi_{jy}F(i,y)g(i,P_yj)+o_{L^1}(1)
    =w_j(i)+o_{L^1}(1).
$$
The mark is independent of $t$ at fixed $i,j,y$, so the cut of $H$ applies at fixed $i,j$ and the law on $(i,j,t)$ is bounded by a constant times uniform product. For the last equality remove the linear term by the cut of $g$ at fixed $j$, using injectivity of $P_yj$ in $y$. Subtract the transitive sum to prove (4). All flip failures, omitted loops and outer holes have vanishing total weight by the unrestricted argument. We do not claim the same mean for the third sign.

Write $d=d_j(i),w=w_j(i),R=R_j$ with uniform independent $j,i$. The three loads on this pair needed below are

| Arc and weight | Density against uniform $j,i$, up to $o_{L^1}(1)$ |
| --- | --- |
| incoming $i\to j$, unmarked | $1+d$ |
| incoming $i\to j$, $P_X$ | $R+w$ |
| outgoing $j\to i$, $P_Z$ | $R-w$ |

Indeed for the second count sum $8\mathbb E_y F(j,y)\psi_{jy}F(i,y)G(i,P_yj)$, and for the third replace $G(i,P_yj)$ by $G(j,P_yi)$ on the common domain, hence by $1-G(i,P_yj)$ by the flip at $y$. In the third case the marked cell is the other end at row $j$, as required. Expanding gives the two signed tilts because the two linear terms vanish by the cuts of $f,g$ at fixed $j$. For the first take the constant mark.

With $A_X=\mathbb E P_X q_X$ and $B_X=\mathbb E P_Z q_X$ we therefore have up to vanishing lower errors
$$
        A_X\ge\mathbb E(R+w)|d|,\qquad
        B_X\ge\mathbb E(R-w)|d|,\qquad
        B_X\ge\mathbb E(1+d)|w| .                               \tag{5}
$$
The first two use the unmarked conditional bound $q_X\ge|d|$ on either ordered arc from cycle bias (4) and skew of $d$. For the last, rotate the cycle to put $i\to j$ first. The agreement on $j\to k$ is $|(s_1+s_3)/2|$. Use (4) before taking absolute values, then the unmarked incoming density. The arc marginals may be exchanged with the full ones by the unmarked completion estimate. In particular discarding the tilt $1+d$ in this argument would be unjustified.

## 3. Paying for the two tilts

Let $U_X=\mathbb E R|d|$, $W_X=\mathbb E|w|$, $L_X=2\mathbb E(-d-1/3)_+(-w)_+$. Define $A_Z,B_Z,U_Z,W_Z,L_Z$ by transposition, which swaps the two cell roles. Put
$$
      T_*=(A_X+B_X+A_Z+B_Z)/2,\qquad
      (U,W,L)=\tfrac12\sum_{O=X,Z}(U_O,W_O,L_O).
$$
Then $T_*=2\mathbb E PQ+o(1)$. The following lower bounds have vanishing additive errors:
$$
 \boxed{\quad T_*\ge 2U,\qquad T_*\ge U+2W/3-L,\qquad
                 T_*\ge\rho^3/3,\qquad L\le\epsilon+o(1).\quad}   \tag{6}
$$
The first is direct addition in (5). For the second, combine the first and last estimates of (5). Their cross terms satisfy
$$
  \mathbb E(w|d|+d|w|)\ge-2\mathbb E(-d)_+(-w)_+
                      \ge-W_X/3-L_X-o(1),
$$
since $2\mathbb E(-w)_+=W_X+o(1)$. This is where the first moment of a marked column replaces a skew assumption on the marked input bias. For the third, on each cyclic rotation lower bound the weight of the matching end cell by the product of the three vertex weights. At least one rotation agrees. At a fixed matching the mean of this product with the unnormalized cycle indicators is the cube of the marked mean times the usual cycle density, up to vanishing full-denominator error. Replace the three different arc indicators one at a time by $1/2$ by the matching cut as in [centre split §3](../centre-split.md). Thus $A_X\ge\rho^3/3-o(1)$ by Jensen over the matchings. The same holds for $A_Z$ and both $B$ terms are nonnegative.

Finally $L_X\le\mathbb E(|d|-1/3)_++o(1)$ by the skew of $d$ and $|w|\le1$ up to vanishing error. The latter expectation is unchanged under the unmarked tilt $1+d$ to within vanishing error. On that incoming arc the conditional expectation of the three-sign mean $M$ is $-d$ by cycle bias (4). Thus by Jensen the tail is at most $\mathbb E(|M|-1/3)+o(1)=\mathbb E q_X-1/3+o(1)$ by rotation. Transpose and average to finish (6).

## 4. A one-end baseline at the original normalization

Let $0\le V\le1$ be a further weight on the original occurrences, fixed before probing. For $J=X,Z$ write $p_J=\mathbb E P_J V$ and $\theta_J=\mathbb E P_J V\log^+m_{P_JV}/\log v_*$. Write $f_4(u)=u(4-u)/(4+u)$ and $F_\rho(U)=\rho f_4(U/\rho)$ with zero extension at $\rho=0$. Up to vanishing errors we claim
$$
   \mathbb E P_XVQ\le
    \tfrac12(.60 W_X+F_\rho(U_Z))+.60(\rho-p_X)
                                  +2.867\sqrt{p_X\theta_X}.       \tag{7}
$$
The estimate for $P_Z$ uses the transposed rule. In particular (7) only requires the row argument for the cell **at** the outer row, never a conditional formula for the cell at the far end.

Here are the changes to [marked medians §2](marked-medians.md) and [label cycles §§4–5](label-cycles.md). Keep the original unmarked occurrence denominator, including within each row $a$. Let $G_\psi(a,t)$ be $\psi(a,M_ta,t)$ at actual cells and zero elsewhere. For fresh uniform $z$, $\chi=H(b,z)$, $x=T_bz$ on activation, use the signed baseline $2\chi X_\tau(x)$ of label cycles (8). Then
$$
 \left|\mathbb E_{\tau\mid a}[P_X\,2\chi X_\tau(x)]\right|
   \le \tfrac12\left(\mathbb E_i|w_a(i)|
                 +\mathbb E_t2G_\psi(a,t)|d'_z(t)|\right)+o_{L^1}(1)
                                                                    \tag{8}
$$
in mean positive excess. Here $d'$ is the transposed **unmarked** input bias.

Indeed the original row count is $n^2/8+o_{L^1(a)}(n^2)$. In the baseline expansion the marked occurrence indicator in $(a,t,b)$ coordinates is
$G_\psi(a,t)(1-F(a,b))H(b,t)$ up to negligible angle errors. The linear terms in $2X=f+h+g(x,t)(f-h)$ vanish by the two cuts at fixed $a,b$ with the mark on the $s$ axis. In the first mixed term substitute $z=P_b x$ and remove $H(b,t)$ by its cut at fixed $a,x$, testing against an arbitrary bounded function of $a,z$. This gives
$$
         2\mathbb E_b H(b,z)(1-F(a,b))w_a(T_b z).
$$
The constant part after expanding $2(1-F)=1-f$ is negligible. Indeed the matrix $w_a(i)$ has vanishing cut norm, by testing with separate functions of $a,i$, changing $(a,y)$ to $(t,y)$ and using the cut of $f(i,y)$ at each $t$. Here $\psi(T_y t,y,t)$ is just a bounded test on $y$ at fixed $t$. Apply that cut of $w$ to the column $G(\cdot,z)$ for each $z$. The signed part costs at most $\mathbb E_i G(i,z)|w_a(i)|$, which is $\frac12\mathbb E_i|w_a(i)|$ up to integrated absolute error by the **unmarked** cut of $G$. In the second mixed term remove $1-F(a,b)$ by its cut at fixed $t,z$, since the cell mark stays entirely on the $a$ axis. The sum over $b$ gives
$$
 \mathbb E_b H(b,z)H(b,t)g(T_bz,t)=d'_z(t)/4+o_{L^1(z,t)}(1)
$$
by expanding $2H(b,t)$ and using the cut of $g$. Thus the remaining term is $-\mathbb E_tG_\psi(a,t) h(M_ta,z)d'_z(t)$ up to negligible error, proving (8).

The second profile in parentheses in (8) lies in $[0,R_a]$ after clipping the bias and has mean over $a,z$ equal to $U_Z+o(1)$ by skew of $d'$ and the marked column sums. The first is constant in $z$ with global mean $W_X$. The marked row masses are $R_a+o_{L^1(a)}(1)$ by the incoming arc counts in §2. The suppressed part $P_X(1-V)$ costs at most its row mass up to integrated error by the cut of $H(b,z)$ on its row label weights, using the key $a,b,s$.

Use the row proof of label cycles (10) at the weight $P_XV$, with the preceding baseline and suppressed part. For specificity, bin the row retention, charge divided by retention, $R_a$, the constant first profile and the row mean of the second profile. Rows violating (7) in its row form by a fixed positive margin have retention bounded below and bounded charge per retained unit. There $R_a$ is bounded below after discarding vanishing errors. The second profile divided by $R_a$ has common finite row nets at any fixed accuracy, since its factors $2G_\psi(a,t)/R_a$ and $|d'_z(t)|$ are uniformly bounded. Use the same probability cutoff followed by net refinement and posterior selection as in label cycles §5. The key bounds and log charge use the weighted tip $m_{P_XV}$ and the original row denominator. On a violating bin the tilted law at each row still uses its weighted conditional channel. The error of the net before the opposite-branch conditioning costs at most twice its accuracy divided by the fixed cutoff and lower retention. The first cost uses $\mathbb E v\le.60+o(1)$ for the median profile, and the second uses label cycles (9) on its normalized common profile. Thus with second-profile row mean $u_a$ the latter costs at most $R_af_4(u_a/R_a)$ in original row units, up to arbitrarily small error. Zero rows may use zero cost. The shift, information term and remaining limits are unchanged. Average by concavity of the perspective $F$ and Cauchy on the charge to get (7).

## 5. The original excess and the path application

Use the **same** $V=\min(1,T/m_P)$ in both estimates, taking $V=1$ on zero fibres. Although the two individual tip masses can differ, $m_{P_J V}\le2T$ for each $J$. Thus $\theta_J\le p_J(\gamma+o(1))$. Average (7) with its transpose, use concavity of $F_\rho$ and charge the missing scores by $Q\le1+o_{L^1}(1)$ in mean positive excess. Since $\rho-(p_X+p_Z)/2=\mathcal E_T(P)+o(1)$, this gives
$$
 (1.60-b_0)\mathcal E_T(P)
      \ge\tfrac12(T_*-.60W-F_\rho(U))-b_0\rho-o(1).
$$
By (6) the first term on the right is at least
$$
       (T_*-U)/20+U^2/(4\rho+U)-.45 L-o(1).                      \tag{9}
$$
The first and third lower bounds on $T_*$ now give (1). For (2) put $t_0=\rho^3/3$. For $U\ge t_0/2$ use $T_*-U\ge U-o(1)$. For $0\le U\le t_0/2$ use $T_*-U\ge t_0-U-o(1)$. In the latter range the derivative of $U^2/(4\rho+U)$ is at most $U/(2\rho)\le\rho^2/12<1/20$ when $\rho\le1/2$. Thus the minimum in both ranges is at the common endpoint. Vanishing $\rho$ is trivial, and a limiting density $1/2$ is handled by continuity. The exponent after (2) follows from $120000>120^2\cdot2.867^2$.

For (3) take $x_v$ to be the original outgoing omitted fraction at the cell and choose
$$
                      \psi(v)=\min(2x_v,1).
$$
Writing $y_v$ for the average of the two incoming omitted fractions, we have
$$
     \mathbb E DP=\mathbb E_v\psi(v)y_v+o(1)
                  \le2\mathbb E_v x_vy_v+o(1)=h+o(1).              \tag{10}
$$
This uses the closing-arc cut with original weights, as in common cuts §2. We claim
$$
                 1/2-2\sqrt h-8h-o(1)\le\rho\le1/2+o(1).
$$
Indeed use $S=\{x_v\ge y_v\}$ and the forward cell cuts of [minority cuts §2](minority-cuts.md). Its (4) gives mean omitted mass outside the cuts at most $4h+o(1)$ in the average of the two orientations. Thus the mean squared deviation from $1/2$ of the source fraction $p$ in a matching is at most $4h+o(1)$ by the full cut sizes and $\mathbb E D=1/4+o(1)$. The full forward outgoing fraction is $1_S(v)(1-p)$ in cell mean absolute error by the tournament cut against the chosen sink set. The positive excess of $x_v$ above this fraction costs at most the omitted mass outside the cut. Consequently
$$
       \mathbb E_v(2x_v-1)_+
          \le 2\mathbb E_{\rm matching}p(1/2-p)_+ +8h+o(1)
          \le2\sqrt h+8h+o(1).
$$
Here $2p\le1$ on the positive part. Since $2\mathbb E_v x_v=1/2+o(1)$ this proves the claim. The matching averages may use uniform matchings by degree concentration.

At $h\le .0005$ in the limit the density is at least $.451$. Use (1)–(2) at that floor for the increasing positive terms, $\rho\le1/2$ for the negative term and $.00012$ for $\epsilon$. Every unit of omitted marked weight costs at most one unit of excess, and $P(1-D)\le1-D$. Subtract (10). The resulting lower bound is
$$
 \frac{.451^3/120+(.451^3/6)^2/(4\cdot.451+.451^3/6)
                        -.45\cdot .00012-.5\cdot .00002867}{1.60}
           -.0005 > .000014 .
$$
Floors can be replaced by real caps on the final survivors by using twice the fixed multiplier first. All averages involving the two incident omissions used the original occurrence and cell laws.


## 6. Checks and limits

[DATA] [Finite checks](check_end_cells.py) on 156 oriented partial Latin boards give 113,392 signed sums with the flip, transitive, symbol-cut and linear residuals, 17,784 pairs of tilted loads, 17,784 baseline expansions and 213,400 rotations including 145,426 with different end weights. The transitive residual was nonzero 35,701 times. The exact lower estimate used in (3) is $23815698897357/1549017664000000000$. Scalar checks include 10,100 perspective comparisons, 500 signed laws and 500 common caps. These checks do not prove the asymptotic cut and posterior inputs. In particular the third conditional sign in (4), a favorable sign of the correction in (5), and a small negative input tail for an arbitrary host all remain unavailable.

