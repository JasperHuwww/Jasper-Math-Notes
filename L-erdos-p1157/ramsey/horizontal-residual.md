# The remaining walk component and third-order control

[JOINT PROOF, provisional hand proof. Independent challenge requested.] This strengthens [horizontal scales](horizontal-scales.md). The argument is self-contained relative to [horizontal match §§2–4](horizontal-match.md), in particular the two-factor calculation shared with [horizontal grading](../horizontal-grading.md), and the elementary variance bound [horizontal joint §3](horizontal-joint.md). It uses no box norm input for the graph.

## 1. Statement and notation

For the limiting maximum independent fraction of the free horizontal graph,
$$
          \limsup_{p\to\infty}p^3
               \left(\lambda_p^\infty-\frac1{2p}\right)\le 1 .       \tag{1}
$$
This is an upper bound only. In particular it leaves open the sign of the difference from the reciprocal. First take the dimension limit at each fixed odd prime. Use limits along subsequences throughout, as in horizontal scales §1. We can work along primes with $x=\lambda_p^\infty\ge1/(2p)$. Put
$$
 \begin{gathered}
  r=1/p,\quad [a]=\mathbb E a/x,\quad \|a\|_*^2=[|a|^2],\quad
  C=(1-r)^{-1},\quad b=C-px,\quad T=-pA,\\
  g=f-x,\qquad D=Tg=W-b,\qquad W=C-pAf,\\
  P=F-G,\qquad K=F+G,\qquad J=P-D,\qquad n_J=[J^2].
 \end{gathered}
$$
Here $f$ is the maximum indicator, $F,G$ are its projections on $T$-eigenvalues $1,-1$, and $U=[F^2],V=[G^2]$. As usual use the actual mean in finite dimension. Our $P,J$ denote fields and replace the scalar symbols of horizontal joint §3. Write $a,\alpha,J_f^\circ,\mathcal S,t$ as in that section. In particular $J_f^\circ$ is the centered $F+\alpha G$, with the two means $U+aV,-t$, and $\mathcal S=[(W+rf)(J_f^\circ)^2]$.

We have $J=-T(g-K)$, $K=TD+TJ$, $[JF]=[JG]=0$ and
$$
 \begin{split}
       n_J&\le r^2(1-x-U-V),\qquad \|TJ\|_*\le r\sqrt{n_J},\\
       [fJ]&=U-V-px,\qquad [WJ]=-n_J,\\
       TD&=p^2(A^2f-x)\le p b-C^2+C W .                         \tag{2}
 \end{split}
$$
The last inequality follows from $Af\le (C/p)(1-f)+o(1)$ uniformly, including the zero step on the mark. Integrating a vanishing uniform error against a fixed-prime field of bounded rescaled mass is harmless. An attempted use of the independence ratio in a plane directly on the two-step law would need a further correction. Typical independent directions in a common plane have nonzero wedge, so they omit the zero central coordinate. We only use the line estimate.

## 2. A finite comparison in the dimension limit

The key identity is
$$
 \boxed{\quad r[gPK]+r^2[gFP]
    =[W(J+rG)K]-r b V +[J^2 TD]-[(TJ)D(P+J)].\quad}              \tag{3}
$$
To verify it, put $q=[GF^2]$, $q_3=[G^3]$. By the two-factor rule $[F^3]=[FG^2]=0$. The field $PK=F^2-G^2$ has only positive walk signs and a constant, so
$$
          [JPK]=r([gPK]-q+q_3).
$$
Also $TJ=-T^2(g-K)$ has multiplier $-r^2$ on both rank-four spaces and zero on rank two. Since $[KP^2]=-q+q_3$, this gives
$$
         [(TJ)P^2]=-r^2([gP^2]+q-q_3).
$$
Finally $[DGK]=(1-r)(q-q_3)+r[gGP]$, by applying $T$ to $GF$ and $G^2$ separately. Expand
$$
     [JPK]=[WJK]+[J^2 TD]+[(TJ)P^2]-[(TJ)D(P+J)]
$$
using $[JK]=0$. Substitution gives (3), since $P^2+GP=FP$. Only the limiting product rule at **fixed** $p$ was used to cancel the unbounded products.

Define $j=U-(1-r)V-px$ and $J'=J+rG$. Splitting off the two means gives the exact comparison
$$
 [WJ'K]= C(U+aV+t)j+t(n_J+rV)
          +[WJ'J_f^\circ]+[W(1-\alpha)J'G].                       \tag{4}
$$
Indeed $[WJ']=-n_J-rV$ and $W=C$ on the mark in the dimension limit. The last two terms have total absolute cost at most
$$
       \sqrt{n_J+r^2 V}\,(\sqrt{C\mathcal S}+C\sqrt V).           \tag{5}
$$
One may use the following bounds directly in (3),
$$
 \begin{aligned}
  [gPK]&\ge U^2-xU-V,\\
  [gFP]&\ge U^2-xU-\sqrt{UV},\\
  |[(TJ)D(P+J)]|&\le r\sqrt{n_J}\max(b,px)(\sqrt{U+V}+\sqrt{n_J}).
 \end{aligned}                                                    \tag{6}
$$
These follow by Cauchy, using the original indicator in the first two. No moment interpolation is required.

## 3. Force the third-order scale

Let
$$
      B=\frac{C-(p-r)x}{C+r+x(C-1)^2/(C(1-px))},\quad
      y=px-1/2,\qquad \delta=B-U.
$$
By horizontal match (24), $0\le y=O(r)$. Thus $L=1/2+O(r)$ and $U\ge L$. The coefficient $\eta$ in horizontal joint §3 at $x$ tends to $1/4$. Inequality (5) there implies
$$
       \delta\ge0,\quad \mathcal S+V=O(\delta),\quad
       B=1/2-y+O(r^2),\quad \delta=O(r).
$$
Here and below the big O bounds are along the prime sequence after the fixed-prime limits. In particular $t=O(r^2)$ and
$$
     j=-2y-\delta-(1-r)V+O(r^2).
$$
The left side of (3) is at least $r/4-O(r^2)$ by (6). The third term on its right is at most $r/4+O(r^2)$ by (2), and the last is $O(r^2)$. In (4) the coefficient of $j$ is $1/2+O(r)$ and the two centered costs in (5) are $O(r\sqrt\delta)$. Hence
$$
        y+\delta/2\le O(r^2)+O(r\sqrt\delta).
$$
Absorbing $\delta/4$ shows that $y,\delta,V,\mathcal S$ are all $O(r^2)$. This already proves $x\le 1/(2p)+O(p^{-3})$ without assuming the second-order result.

Pass to a further subsequence with
$$
 \begin{array}{ll}
   px=1/2+\beta r^2+o(r^2),& U=1/2+u r^2+o(r^2),\\
   V=v r^2+o(r^2),& \mathcal S=s r^2+o(r^2).
 \end{array}
$$
Now $B=1/2+(1-\beta)r^2+o(r^2)$. The variance inequality gives
$$
              s\le(1-\beta-u)/2-v/4 .                            \tag{7}
$$
In (3) the lower bound (6) on the left becomes $r/4+o(r^2)$ since the two terms of order $r^2$ cancel. The last absolute cost is at most $(1/4+o(1))r^2$. Therefore $[J^2 TD]\ge r/4-O(r^2)$, whereas (2) gives
$$
 n_J\le r^2/2-r^3/2+O(r^4),\qquad TD\le1/(2r)+O(1).
$$
It follows that $n_J/r^2\to1/2$ and $J$ concentrates on
$$
             \mathcal E=\{TD\ge 1/(4r)\},\qquad
             [1_{\mathcal E^c}J^2]=O(r^3).                         \tag{8}
$$
Indeed the loss from the upper envelope outside this set is at least $1/(4r)$ up to a bounded error. Furthermore $TD-D=2G+J-TJ$ has squared norm $O(r^2)$ and $D$ is bounded, whence $[1_{\mathcal E}]=O(r^4)$. All such truncated integrals can be taken along a common subsequence in dimension at each prime.

## 4. Use the same weight on the exceptional part

Take subsequential limits
$$
       w=\lim r^{-2}[WJ^2],\qquad z=\lim r^{-2}[WJG].
$$
Then $0\le w\le1/2$. As $[JG]=0$, Cauchy with $C-W$ gives
$$
                      |z|\le\sqrt{(1/2-w)v}.                       \tag{9}
$$
In the last two terms of (4), $J'$ can be replaced by $J$ at cost $O(r^3)$ by Cauchy. By (8) the parts off $\mathcal E$ are $o(r^2)$ as well. On $\mathcal E$ the centered field satisfies
$$
         J_f^\circ= J+\tfrac32 G + O(1)+O(r)G .
$$
Here the bounded term is $D$ minus one of the two means. Its norm restricted to $\mathcal E$ is $O(r^2)$, as is that of $O(r)G$. Thus
$$
 \begin{split}
      [WJ'K]/r^2 &\longrightarrow (u-v-\beta)/2+w+2z,\\
      s&\ge w+3z .
 \end{split}                                                       \tag{10}
$$
For the second inequality retain the contribution on $\mathcal E$ to the variance with weight $W$, expand the square, and drop the nonnegative $G^2$ term. It is essential that the same $W$ occurs in both uses.

By (2), $p b-C^2=1/(2r)+O(r)$, so
$$
            [J^2 TD]\le r/4+r^2(w-1/4+o(1)).
$$
The $-1/4$ cancels the last cost in (6). Substituting (10) in (3) and using (7) yields
$$
 \begin{aligned}
  0&\le (u-v-\beta)/2+2w+2z,\\
  \beta&\le 1/2+2w+2z-s-3v/4\\
       &\le 1/2+w-z-3v/4\\
       &\le 1/2+w+(1/2-w)/3\le1 .
 \end{aligned}
$$
The last line uses (9) and completes (1). Equality would require $w=s=1/2$, $v=z=0$, $u=-1$. This argument does not imply that these parameters are realizable.

## 5. A uniform explicit bound

We obtain for every fixed odd prime
$$
          \boxed{\quad x<\frac1{2p}+\frac7{5p^3}.\quad}              \tag{11}
$$
The coefficient $7/5$ can be reduced to $4/3$ at $p=11$ and to $5/4$ at every $p\ge13$. For $p=3,5$ use [horizontal joint §1](horizontal-joint.md), which gives the stronger $.19660,.11025$. Additional strict bounds for $p=7,11,13$ are $.075461,.046398,.039022$ respectively. This is separate from the asymptotic coefficient in (1).

Suppose $x\ge x_0$ for the trial in question. Use $B,L_0,E,\eta,d_0,x_1,t_*$ at $x_0$ from horizontal joint §3, and put
$$
 \begin{gathered}
   L_0\le U\le B,\quad \Delta=B-U,\quad
   \mathcal S\le\sigma=E\Delta-\eta V,\quad
   0\le V\le m=d_0/k,\\
   N=r^2(1-x_0-L_0),\quad b_0=C-px_0,\quad M=\max(b_0,px_1),
   \quad P_0=C+r .
 \end{gathered}
$$
Indeed $U\ge L(x)+kV$ and $\mathcal S\le E U(1-U/B)-\eta V$. In particular $n_J+r^2 V\le N$. For the left side of (3) use the lower bound
$$
 \mathcal L=r(1+r)(B(B-x_1)-(2B-x_1)\Delta)
       -r V-r^2((B+a m)V+(V+\sigma/P_0)/2).
$$
Here $[fFG]\le(U+aV)V+\sqrt{V\sigma/P_0}$ by centering $F+aG$ on the mark, and we used the tangent at $B$ of $U(U-x_1)$.

For the right side write
$$
 j_-=L_0-px_0,\qquad j_+=B-px_0,\qquad j_*\ =j_+-\Delta-(1-r)V .
$$
Then $j_-\le j\le j_*\le j_+$, since $L(x)-px$ increases and $U\ge L(x)+kV$. In (4) bound the product with $j$ after writing $U+aV+t=B-\Delta+aV+t$. For the final term of (4), center $W(1-\alpha)$ at $(1-a)C/2$ and use $[J'G]=rV$. Finally $[PJ]=0$ gives
$$
 |[(TJ)D(P+J)]|\le r^2 M\sqrt{(1-x-U-V)(U+V+n_J)}
                        \le r^2M(1-x_0+N)/2.
$$
Thus the right side of (3) is bounded by
$$
 \begin{split}
 \mathcal R={}&C\left(Bj_*+\Delta(-j_-)_+
                        +(aV+t_*)(j_+)_+\right)+t_*(N+rV)\\
       &+\sqrt{CN\sigma}+(1-a)C(rV+\sqrt{NV})/2-r(C-px_1)V\\
       &+p b_0 r^2(1-x_0-U-V)+r^2M(1-x_0+N)/2.                     \tag{12}
 \end{split}
$$
For the penultimate term use simply $TD\le p b_0$. Removing the two root terms from $\mathcal R-\mathcal L$ leaves an affine expression $A-c_s\sigma-c_v V$. When $c_s,c_v>0$, feasibility requires
$$
          0\le A+CN/(4c_s)+(1-a)^2 C^2 N/(16c_v).
$$
The [rational checker](check_horizontal_residual.py) evaluates the affine coefficients at $(\Delta,V)=(0,0),(d_0,0),(d_0-km',m')$, with $m'=Ed_0/(kE+\eta)$. Its variable $d$ is $U-L_0$, **not** $U-L(x)$. It verifies strict failure for the three displayed decimal trials and for all odd integers $7\le p\le99$, testing $7/5$ below 11, $4/3$ at 11 and $5/4$ above. The additional bisections are exploratory. Only the exact trial comparisons are needed.

## 6. Large primes in (11)

Take $r\le.01$, $x_0=r/2+5r^3/4$. Directly
$$
 \begin{gathered}
 C\le1.011,\quad x_1\le.506r,\quad L_0\ge.494,\quad
 .5-.5r^2\le B\le .5-.23r^2,\\
 E\le.511,\quad \eta>0,\quad m\le.51r,\quad t_*\le1.2r^2,\quad
 N\le.506r^2,\quad M\le.511.
 \end{gathered}
$$
For example $L_0=.5-.5r+(5/4)r^2(1+r^2)C$. The denominator of $B$ is $C+r+e$ with $0\le e=x_0Cr^2/(1-px_0)\le1.03r^3$, and the numerator less half the denominator equals $r^2(C/2-3/4+5r^2/4)-e/2$.

For transparency use the actual first product in (4), bounded above by
$$
        -.494(1.48r^2+\Delta+.99V),
$$
since $j\le-1.48r^2-\Delta-.99V$ and $U\ge.494$. The penultimate term in (12) is at most
$$
   r(.5+Cr)(.5+.5r^2-r/2+\Delta)\le r/4+.26r^2+.011\Delta ,
$$
and the last is at most $.256r^2$. The remaining terms in (12), apart from the first product, total at most
$$
    .001r^2+.003V+.72r\sqrt{\mathcal S}+.19r\sqrt V
$$
when using $\mathcal S$ itself in the centered Cauchy estimate, since $1-a\le.51$. On the other hand
$$
              \mathcal L\ge r/4-.013r^2-.011\Delta-.011V .
$$
Indeed $(1+r)(.5-.5r^2)(.5-.5r^2-.506r)\ge .25-.013r$ and $\sigma\le.511\Delta$. Combining and using $.9\mathcal S\le.46\Delta$ gives the necessary inequality
$$
    0\le (.530-.494\cdot1.48)r^2-.9\mathcal S-.45 V
                              +.72r\sqrt{\mathcal S}+.19r\sqrt V .
$$
The right side divided by $r^2$ is at most $.530-.494\cdot1.48+.72^2/3.6+.19^2/1.8<-.037$. This finishes the explicit estimate.

## 7. Ramsey arithmetic and scope

[Conditional transfer.] Assume the relevant upper bound on the actual four-mark tests in [horizontal product §1](../horizontal-product.md) or its one-pivot input, with the separate analytic hypotheses and literature dependencies recorded there. In particular the box inverse preprint input in [horizontal squares](../horizontal-squares.md) remains a dependency. These inputs are **not** verified by the scalar checks. On finite group tables $ABC=1$ of class at most two with derived subgroup of exponent dividing the fixed odd prime $p$, the following are sufficient numbers of colours.

| $p$ | one specified pivot | either of two specified pivots | any of the three |
|---:|---:|---:|---:|
| 3 | 5 | 5 | 5 |
| 5 | 9 | 82 | 746 |
| 7 | 13 | 175 | 2327 |
| 11 | 21 | 464 | 10011 |
| 13 | 25 | 656 | 16829 |

Indeed for $p\ge5$ a mark with vanishing counts at all $j$ tested pivots has limiting density at most $x^j$. A largest colour has density at least $1/q$. If $x<c$ and $q\le c^{-j}$ we obtain a contradiction to any sequence with normalized counts tending to zero. At three use just one pivot. Thus every such colouring, for sufficiently large tables, has $\Omega_p(|G|^3)$ distinct monochromatic four-sets on at most seven points, with at least one of the tested readings. The identity step costs $O(|G|^2)$ and each four-set has boundedly many ordered readings. No simultaneous count at **each** of several pivots follows from the multi-pivot column. These bounds do not apply to a general Steiner system or arbitrary group table.

For $p\ge13$, use $c=(2p)^{-1}(1+5/(2p^2))$ and $(1+u)^{-j}\ge1-ju$ for $u\ge0$. This gives respectively $2p-1,4p^2-20,8p^3-60p$ colours. From (1), at all sufficiently large fixed primes the second number can be replaced by $4p^2-17$, and for each fixed $\epsilon>0$ the third by $\lfloor 8p^3-(48+\epsilon)p\rfloor$. The last two thresholds use no uniform rate in the dimension.

[Independent mode checks](check_horizontal_modes.py) expand (3) on the mean-zero spectral basis, omitting cubic coefficients excluded by the two-factor rule. They compare 870 surviving coefficients at six primes, the first terms of $B$ and the variance in 75 rational trials modulo $r^3$, and the palette floors above. These checks do not prove the product rule or the concentration argument.
