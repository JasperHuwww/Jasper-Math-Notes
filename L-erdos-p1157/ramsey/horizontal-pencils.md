# Ordinary joins, rational pencil forms and the horizontal threshold

[PROOF mod LIT, provisional hand proof. Independent challenge requested.] The basic geometric input in [horizontal ovoids §§2–4](horizontal-ovoids.md) comes from the [global-gap argument](https://itsdavis.com/solved-conjectures/results/tallini-partial-ovoids/global-gap/). Here we use its ordinary-secant inequality and final two-conic argument. We change the passage to arcs. We had seen an indication of a stronger order-$q^{3/2}$ estimate in the [project history](https://itsdavis.com/solved-conjectures/history/) before deriving this argument. That indication is not a proof input. No claim of priority for the exponent or method. The dual interpolation is inspired by the classical Segre envelope reviewed in [Ball and Lavrauw, Planar arcs](https://arxiv.org/pdf/1705.10940#page=10).

## 1. A weighted obstruction to even one trisecant

In the plane over a field of odd order $q$, let $S$ have $s=q+2-t$ points with $t\ge0$. Use $w(0)=0$ and $w(k)=(k-1)(k-2)/2$ for $k\ge1$. Put
$$
     h=\sum_L w(|L\cap S|).
$$
We claim
$$
            h>0\quad\Longrightarrow\quad 3h+3t\ge q.               \tag{1}
$$
Call points of $S$ on no line carrying at least three members clean. For each $a\in S$, let $e_a=\sum_{L\ni a}(|L\cap S|-2)_+$. Then $\sum e_a\le3h$ since $k(k-2)\le3w(k)$ for $k\ge3$. Exactly the clean points have $e_a=0$.

Fix vector representatives and write $X^{[q]}$ for coordinatewise Frobenius **in the polynomial ring**. On the dual pencil $a^*$ of lines through $a$ use the homogeneous rational form
$$
       H_a(a\times X)=
            \frac{\det(a,X,X^{[q]})}
                 {\prod_{u\in S\setminus\{a\}}\det(a,X,u)}.
$$
Both sides of the quotient descend to polynomials on the vector quotient by $a$, identified linearly with the pencil via $X\mapsto a\times X$. In coordinates with $a$ a basis vector the numerator is a scalar times the binary form $YZ^q-ZY^q$. Its zeros are all the rational directions, once each. After cancellation write $H_a=N_a/M_a$, with relatively prime forms of degrees $t+e_a,e_a$. The residual poles are precisely the lines carrying at least three members through $a$.

If $ab$ carries just $a,b$ from $S$, the simple zero cancels and
$$
        H_a(a\times b)=
          \left(\prod_{u\in S\setminus\{a,b\}}\det(a,b,u)\right)^{-1}.
$$
Indeed substitute $X=b+\epsilon c$ with $\det(a,c,b)\ne0$ and take the linear term in the numerator and in the vanishing factor. Interchanging $a,b$ changes the sign by $(-1)^{s-2}$ at their respective representatives. Rescaling the pencil coordinate adds $(-1)^t$ at a common representative. Thus the **squares** agree on that intersection, including their scalar normalizations.

The clean pencils have no triple concurrence. The squares on all of them are restrictions of a single homogeneous polynomial $P$ of degree $2t$ on the dual plane. To see this add one pencil at a time. The difference on the new line vanishes at all earlier intersections, which are distinct. If there are more than $2t$, the difference vanishes identically. Otherwise divide on the line by the product of the preceding line equations, extend the remaining binary form to the plane and correct $P$ by this extension times the product. This includes the first line.

Suppose there are $B>0$ nonclean points. Take one of minimum positive $e_a\le3h/B$. Its pencil meets the clean pencils in $s-B$ distinct ordinary joins. On it $P M_a^2-N_a^2$ cannot vanish identically, since $M_a$ has a root at which $N_a$ is nonzero. Its degree gives
$$
         q+2-3t\le B+2e_a\le B+6h/B\le 3h+2.
$$
The last inequality follows by convexity on $3\le B\le 3h$, using $h\ge1$. This proves (1). In particular no extension of prescribed polynomials across a triple concurrency was assumed.

## 2. Two kinds of ordinary secant at a pole

Retain the notation $n=q^2+1-b$, $D_z,h_z,g_z,B_z,m_z,L_z$ of [horizontal ovoids §§2–3](horizontal-ovoids.md). The number of outside points is $N=q^3+q+b$. Write $S_1=(q+1)^2 b,\ S_2=(q+1)b(2q+b)$ for the first two sums of $D_z$. Let $W_z$ count ordinary secants either through $z$ or in $z^\perp$. Summing the two lists of the ordinary-secant inequality gives
$$
  \sum_z W_z\big(h_z-\tbinom{D_z}2\big)\le0,\qquad
  B_z\le W_z\le q^2,\qquad
  \sum_z W_z h_z\le q^2(S_2-S_1)/2.                              \tag{2}
$$
For the upper bound pair each nonisotropic line through the pole with a line in its polar plane avoiding the pole. Only one of the two can meet the chosen set. For the lower bound note that
$$
    W_z\ \ge\ B_z+n-m_z-L_z-2g_z,\qquad
    B_z\ge \binom{m_z}2-3h_z.                                     \tag{3}
$$
Indeed distribute the $n-m_z$ outside chosen points on the nonisotropic lines through $z$ that meet the set. At most $L_z$ such lines are available. Beyond the first point per occupied line, an ordinary secant contributes one. A line with $k\ge3$ contributes $k-1\le 2(k-2)$. This proves (3). We also have
$$
      \sum g_z\le H=\sum h_z,\qquad g_z\ge2h_z-b-D_z^2+2D_z.       \tag{4}
$$
Finally $S_z=\{z\}\cup(O\cap z^\perp)$ has $q+2-D_z$ points, and lines through $z$ have at most two of them. Therefore its weight in (1) is exactly $h_z$, and
$$
                h_z=0\qquad\text{or}\qquad h_z\ge q/3-D_z.         \tag{5}
$$

## 3. Asymptotic bounds

For partial ovoids in $W(3,q)$ we obtain
$$
 \boxed{\quad \liminf \frac b{q^{3/2}}\ \ge\
   \begin{cases}
     1/4 & \text{over all odd prime powers},\\
     \sqrt{2/3} & \text{over odd primes}.
   \end{cases}\quad}                                              \tag{6}
$$
Suppose along a sequence $b/q^{3/2}\to c$ strictly below the corresponding constant. Then $D_z/\sqrt q\to c$ in mean square by $S_1,S_2$. Also $H=O(q^4)$ since the proof of $(1-16b/q^2)H\le55S_2$ in horizontal ovoids §3 used only (2)–(4) and $h_z\le q^2$ for this step. More explicitly, $D_z\ge q/4$ costs at most $16S_2$ in $H$. For $D_z<q/4,\ h_z\le q^2/16$ use $B_z\ge3q^2/32$ and (2) to lose at most $16S_2/3$. Summing (4) where $h_z>q^2/16$ now gives the asserted bound.

Outside $o(q^3)$ poles we may take $D_z=(c+o(1))\sqrt q$, $h_z+g_z=o(q^2)$ uniformly by Markov and a slow cutoff. Then $L_z=q^2-qm_z+\binom{m_z}2-h_z=(1/2+o(1))q^2$, and (3) gives $W_z=(1-o(1))q^2$. By (2) the sum of $h_z$ over these typical poles is at most $(c^2/2+o(1))q^4$. By (5) at least $(1-3c^2/2-o(1))q^3$ of them therefore have $h_z=0$. This is a positive proportion.

Every resulting $S_z$ is an arc. In the first case use [Segre's theorem on complete arcs](https://arxiv.org/pdf/1805.09984#page=2) after completion, since $q+2-D_z>q-\sqrt q/4+7/4$. In the second use [Ball–Lavrauw, Theorem 3](https://arxiv.org/pdf/1705.10940#page=5), since $q+2-D_z\ge q-\sqrt q+7/2$ for all sufficiently large primes. Thus every such arc is on a nonsingular conic missing only $O(\sqrt q)$ points. Each of these poles has $q-O(\sqrt q)$ joins to chosen points in its arc. There are only $n(q+1)$ isotropic lines meeting the set, so two poles use the same line. As in horizontal ovoids §4 the two matched pencils have at least $q/4-5\sqrt q/4-4$ common finite secant parameters, more than the total missing points. This contradicts admissibility and proves (6).

## 4. Horizontal consequence

Apply [horizontal ovoids §6](horizontal-ovoids.md) with $\alpha=1/2$ and any $c<\sqrt{2/3}$, then increase $c$ to the endpoint. For the limiting maximum independent fraction of the free horizontal graph, taking dimension first, this yields
$$
        \boxed{\quad\liminf_{p\to\infty}
        p^{5/2}\left(\frac1{2p}-\lambda_p^\infty\right)
                         \ge\frac1{\sqrt6}.\quad}                  \tag{7}
$$
Using only the first line of (6) gives $1/8$ in place of $1/\sqrt6$. There is no inverse theorem input to (7). With the separate conditional actual-mark transfer of [horizontal product §1](../horizontal-product.md), at $j$ specified pivots and sufficiently large fixed primes the full-table palette can be
$$
          \left\lfloor (2p)^j\big(1+a p^{-3/2}\big)\right\rfloor,
               \qquad 0\le a<j\sqrt{2/3}.
$$
Alternatively at $(2p)^j$ colours allow any blank set of at most $a p^{-3/2}$ of the cells. Both conclusions follow by $((2p)\lambda_p^\infty)^j\le1-(j\sqrt{2/3}-o(1))p^{-3/2}$, as in [horizontal ovoids §§7,10](horizontal-ovoids.md). The class of groups, normalization, count and the choice of at least one successful tested pivot are unchanged.

## 5. Explicit consequence for primes at least 100

We show $b>2.7q$ for prime $q\ge100$. Suppose otherwise. Write $D,h,g,B$ for local quantities at a pole, with $B=B_z$ now denoting the count in its polar plane. Define
$$
          E_z=(B/q^2)h+(g-h)/50+D^2/25.
$$
This is nonnegative. Indeed by (4) it is at least $(h-b+D^2)/50$. If this is negative, $h<b\le 2.7q$ and $D<\sqrt{2.7q}<q/4$. Thus $B/q^2\ge9/32-8.1/q>1/50$, which suffices by the original formula.

When $D\le5$ and $h>0$ we have $E_z\ge.11q$. For $h\ge10q$ use the previous lower bound. Otherwise $.28q\le h\le 10q$ by (5), and $\binom{m_z}2\ge.45q^2$. Thus
$$
        E_z\ge .43h-3h^2/q^2\ge.11q
$$
by checking the two endpoints. On summing over all poles use (2) and (4) to obtain
$$
  \sum E_z\le .54 S_2-.5 S_1
    =(q+1)b(.58q+.54b-.5)<5.57q^3.
$$
At most $S_1/6<.46q^3$ poles have $D\ge6$. Therefore more than $.03q^3$ poles have $D\le5,\ h=0$. Each has at least $q-4$ chosen points in its arc. By Ball–Lavrauw Theorem 3 each arc is in a conic and lacks at most four conic points. Since $.03q^3(q-4)> (q^2+1)(q+1)$ there are two of these poles using the same isotropic line. In the matched-pencil argument of horizontal ovoids §4 the lower bound $q/4-5\sqrt q/4-4$ exceeds eight. This gives a contradiction.

Use $I=p^2-2.7p$ and the trial $x_0=r/2-r^3/12$. The following details extend [horizontal ovoids §8](horizontal-ovoids.md) slightly beyond its stated range of $c$. Here $B$ returns to the scalar upper bound for $U$ in [horizontal residual §5](horizontal-residual.md). For $r\le.01$,
$$
  L_0=.5-.5r-(1+r^2)Cr^2/12\ge.494,\qquad
  .5+.5r^2\le B\le .5+1.10r^2 .
$$
Indeed the numerator of $B$ less half its denominator is $r^2(C/2+1/2+1/12-r^2/12)-e/2$ with $0\le e\le1.03r^3$. Thus $x_1\le.506r$, $E\le.511$, $\eta>0$, $m\le.511r$ by $k\ge1+2r$, $t_*\le1.2r^2$, $N\le.506r^2$ in scalar notation, and $M\le.511$. In the first product of horizontal residual (4) the positive coefficient lies in $[.494,.51]$ and $j\le1.184r^2-\Delta-.99V$, giving at most $.604r^2-.494\Delta-.489V$. The coefficient replacing $p b_0$ in (12) is nonnegative and at most
$$
     \frac{1/r-2.7}{(1-r)(1-r^2)}-\frac1{2r}+\frac r{12}
             \le\frac1{2r}+1.03-2.7.
$$
Since $x_0+B\ge.5+r/2$, its contribution is at most $r/4+(.275-2.7/2)r^2+.006\Delta$. All other upper and lower bounds used there retain the same constants. Explicitly the last term is at most $.256r^2$, the other costs at most $.001r^2+.003V+.72r\sqrt{\mathcal S}+.19r\sqrt V$, and $\mathcal L\ge r/4-.013r^2-.011\Delta-.011V$. As before $.9\mathcal S\le.46\Delta$. Completing the two squares gives
$$
       0\le .604+.275+.256+.001+.013+.72^2/3.6+.19^2/1.8-2.7/2
                =4727/3600-2.7/2<0 .
$$
This proves $x<x_0$ for every prime $p\ge100$.

## 6. The sixteen primes from 29 to 97

We obtain
$$
                 \boxed{\quad \lambda_p^\infty<1/(2p)-1/(12p^3)
                              \quad\text{for all primes }p\ge29.\quad} \tag{8}
$$
This is a sufficient range. We make no reverse assertion for $p<29$.

Here is the finite proof for $29\le p<100$, with [integer certificate and rational checks](check_horizontal_pencils.py). Set $q=p$ and call a pole good when $h=0,\ D\le4$. Its arc lies in a conic. Indeed $D=0$ is impossible by odd parity. For $1\le D\le4$ apply [Ball–Lavrauw Theorem 1](https://arxiv.org/pdf/1705.10940#page=2) with $t=D$, so the characteristic power is one and the technical inequality is $t+2\le(t+2)(t+1)/2$. In the nonconic case either branch gives two curves without a common component, each of degree at most $t+1$. Bézout gives at most $25$ points whereas the arc has at least $p-2\ge27$. This checks the endpoint 29, where using only the simplified size criterion of Theorem 3 would lose a unit. Such a large arc also excludes a singular conic, which is covered over the algebraic closure by two lines.

Two good poles cannot use the same isotropic line to a chosen point. The two monic squarefree quadratics of horizontal ovoids §4 have at least three simultaneous finite secant parameters. This last assertion is checked at each prime. Under a common affine change of parameter the first quadratic, up to square scaling, can be $X^2-b$ with $b$ one of $1$ and a fixed nonsquare. The second runs over $(X-a)^2-c$, $c\ne0$. Test that the masks of nonzero square values overlap in at least three positions. Either conic lacks at most three points, and to spoil a finite secant entirely requires **two** missing points from that conic. The secants in a pencil are disjoint on the conic since their common centre is off it. Every retained point on them is chosen, since the pole itself lies on the shared line and differs from the pencil centre. Thus at most two parameters in total can fail. The two compatible secants that remain at a surviving parameter violate admissibility. In particular with $G$ good poles,
$$
                        G(p-3)\le n(p+1).                            \tag{9}
$$

For each prime the script finds a positive integer $d$ for which the rational trial in [horizontal residual §5](horizontal-residual.md), with the coefficient from [horizontal ovoids (8)](horizontal-ovoids.md) and $I=p^2-d$, excludes $x\ge1/(2p)-1/(12p^3)$. To justify this chart cap, suppose there is a partial ovoid of size $n=p^2+1-b$ with $b=d-1$. Any larger example has such a subset. Exclusion implies the projective maximum is at most $n-1$, giving **$n-2=p^2-d$** in the chart after removing the extra point.

For $u=\lfloor p^2/10\rfloor$, put $v=h-\binom D2$ and
$$
               \Phi_z=W_z v+u(g-h)+p^2\binom D2.
$$
The script verifies at integers $A>0$ and $0\le C\le A$ the lower bound
$$
           \Phi_z\ge A(5-D)+CD-5A\,1_{\{z\text{ good}\}}.              \tag{10}
$$
It considers $0\le D\le p+1$, $m=p+1-D$, $h=0$ or $\max(1,\lceil p/3\rceil-D)\le h\le\binom m2$ by (5). For $v<0$ use
$$
        W_z\le\min\left(p^2,\binom m2-h+\lfloor(n-m)/2\rfloor\right),
$$
since a rich line in the polar plane consumes at least its weight in pairs and ordinary secants through the pole use disjoint pairs outside the plane. Also take $g\ge g_0=\max(0,2h-b-D^2+2D)$. For $v\ge0$ use
$$
        W_z\ge \max(0,\tbinom m2-3h)+\max(0,n-m-L_z-2g).
$$
The minimum of the resulting piecewise linear expression over integer $g\ge g_0$ occurs at $g_0$ or at one of the rounded breakpoints clipped from below at $g_0$. This covers all pole types, including poles on lines of high multiplicity.

Summing (10), (2) and (4) imply
$$
         A(5N-S_1)+C S_1-p^2(S_2-S_1)/2\le5A G .
$$
For each of the sixteen primes the left side times $p-3$ exceeds $5A n(p+1)$, contradicting (9). At 29 the data are $d=72$, $u=84$, $A=1332$, $C=336$, and the final difference is $126\,273\,330$. The script uses integers for the geometry and rational arithmetic including the final trial. The latter must use the chart cap and the same prime. This completes the proof of (8) under the inputs cited above. In particular the conditional $(2p)^j$ palettes from §4 hold throughout $p\ge29$. More precisely $x^{-j}>(2p)^j(1+j/(6p^2))$ for positive $x$, and the case $x=0$ has no finite restriction. Thus **$8p^3+4p$ colours** suffice with three available pivots. Alternatively at $(2p)^j$ colours allow arbitrary deletion of up to a fraction $1-(1-1/(6p^2))^j$ of all cells. At equality the strict bound in (8) matters. The stronger asymptotic allowance in §4 has no explicit starting prime here.

## 7. Check scope and next question

[Direct pencil tests](check_pencil_forms.py) cancel the factors in binary coordinates, evaluate the remaining forms at ordinary joins, and solve the dual interpolation equations directly over prime fields. In 216 instances through order 29, including 135 nonarcs, there were 22,237 ordinary joins and 6,222 rows of interpolation equations. In 132 instances at least one denominator had degree at least two. The [small spatial checks](check_horizontal_ovoids.py) include both bounds on the actual $W_z$ and the summed first inequality of (2) for 9,060 poles. These tests are separate from the [integer certificate](check_horizontal_pencils.py), which also checks the endpoint comparisons in §5. No finite computation substitutes for the asymptotic argument, the arc theorems or the fixed-prime horizontal projection estimates.

A remaining issue for (6) is the possibility of sections with almost all their points on one trisecant apiece. At $h\sim q/3$, $t=O(\sqrt q)$, and $h>0$, the proof of (1) gives $B=(1-o(1))q$ for the number of nonclean points. Indeed $q-O(\sqrt q)\le B+6h/B$ excludes bounded $B\ge3$, then forces $B/q\to1$. As $\sum e_a\le 3h$, all but $o(q)$ of the points then lie on exactly one rich line, a trisecant. Any improvement using only such a near-equality description still has to rule out the simultaneous occurrence of these sections in a genuine partial ovoid. This observation does not rule them out.
