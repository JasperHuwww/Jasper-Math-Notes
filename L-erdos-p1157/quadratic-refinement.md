# Quadratic increments on the six oriented shadows

[PROOF, provisional hand proof for independent audit] We use the padded sampling of [paired refinement §3](paired-refinement.md), a weighted test for the sum of two conditional means, and the total count of both-absent angles as in [shadow transfer (3)](ramsey/shadow-transfer.md). The latter is used **after** making a low-complexity approximation to the signed triangle density. The argument requires all three angle bounds. It gives a shorter recursion for density and for locating exceptional vertices than the two-orientation estimate. The treatment of the density deficit differs from a linear cut estimate.

**Shorter alternative.** [Paired budget §§1–4](paired-budget.md) uses the sampled argument here at a common row vertex, then a late weak approximation with accuracy depending on the stopped class count. It gives (2) and (15) from the two incident counts alone, and a local estimate with leading coefficient one. With all three counts it can also supply (14) by taking subsequent block averages within the height allowance. Sections 4–5 below give a separate proof with the refined one-sided bound (3).

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table with each part size between $n/5$ and $n$. Let $F,G,H$ be the occupied pairs on $XY,XZ,YZ$, and $f,g,h$ their signs with occupied value $+1$. Use probability normalization on the indicated parts. Put $a=|X|,b=|Y|,c=|Z|$. At $z$ write $P_z$ for the matching from $X$ to $Y$. Count
$$
      Q_Z=\sum_{z}\sum_{x,x'\in\operatorname{dom}P_z}
                         F(x,P_z x')F(x',P_z x)
$$
including repetitions, and define $Q_X,Q_Y$ by permutation. Use a parameter $v\to\infty$ with $\sum Q_U=O(n^3/v)$. In particular $v=n/(1+N/n^2)$ works for $N$ sets of four triples spanning at most seven points. Let $t=\log^* v$ with base two and stop at one.

Suppose $\epsilon\downarrow0$, $\log(1/\epsilon)=o(t)$ and
$$
        |\mathbb E f|+|\mathbb E g|+|\mathbb E h|=O(\epsilon).
                                                                    \tag{1}
$$
In each part take any initial partition into at most $m_0$ classes, $\log^* m_0=o(t)$. For any of the six oriented signs $f(x,y)$ let $u(x,y)$ be its mean in the first index over the class of $x$ at the **individual** $y$. Then
$$
 \boxed{\quad \mathbb E u^2=O(\epsilon),\qquad
                  \mathbb E (u_+)^2=o(\epsilon).\quad}            \tag{2}
$$
The sign means in (1) satisfy the stronger one-sided upper bounds
$$
       \max(\mathbb E f,\mathbb E g,\mathbb E h)
                    \le O(\epsilon^{3/2}).                        \tag{3}
$$
In particular the threshold on an equal-sided table improves to
$$
          |E|/n^2\le 1/2+O(\exp(-c_0\log^*v))                      \tag{4}
$$
for an absolute $c_0>0$ when $v=n/(1+N/n^2)$. This last estimate does not require the density hypothesis (1). Indeed on any contrary sequence choose a subsequence with positive excess $\epsilon$ satisfying $\log(1/\epsilon)=o(t)$. The one-orientation qualitative half bound gives $\epsilon\to0$, and (3) contradicts this excess.

## 2. A stage stable in squared norm

Refine each initial partition so that each sign is approximated to cut error at most $\epsilon^3$ by its rectangular block averages, with at most $m_0 2^{O(\epsilon^{-6})}$ classes in any part. Here the cut norm uses indicators and the probability measure. While a failure holds split both involved partitions by the two sides of a witnessing rectangle. The sum of the three normalized squared norms of the block averages increases by at least $\epsilon^6$ by orthogonal projection. It is at most three. On all subsequent refinements the block error stays at most $2\epsilon^3$, since averaging over blocks contracts the cut norm by layer cake.

For a triple of partitions $\mathcal P$ let
$$
             A=A(\mathcal P)=\sum_{\text{six orientations}}\mathbb E u^2,
                    \qquad T=A+\epsilon .
$$
On refinement the gain in $A$ is the sum of the six squared changes of the corresponding one-sided means. With $m$ the maximum number of classes, use the generous next bound
$$
             m^+=\left\lceil 2^{(100m/\epsilon)^{12}}\right\rceil .
$$
After the preliminary cut construction there is a further refinement with $\log^*m=o(t)$ at which **every** refinement of all parts to at most $m^+$ classes each has gain $o(T)$, uniformly along the sequence.

Indeed choose $\eta\downarrow0$ sufficiently slowly that $\eta^{-1}\log(1/\epsilon)=o(t)$. Whenever possible take a refinement increasing $A$ by at least $\eta T$. Then $T$ multiplies by at least $1+\eta$ and is bounded by seven, so at most $O(\eta^{-1}\log(1/\epsilon))$ steps occur. For $r=100m/\epsilon$ the next corresponding bound on $r$ is at most $2^{r^{14}}$ for large $r$, increasing its iterated logarithm by a bounded amount. The initial iterated logarithm is $o(t)$. In particular $m/(\epsilon^C v)\to0$ for every fixed $C$, since $\log^*(m/\epsilon^C)=o(t)$. All estimates below refer to such a stage. Both statements in (2) transfer back to the original partitions by conditional Jensen.

## 3. Stability kills the positive means

Fix the orientation $XY$ and a row class $R$ of size $r$. Write
$$
 u_y=\mathbb E_{x\in R} f(x,y),\quad v_z=\mathbb E_{x\in R}g(x,z),
 \quad A_z=R\cap\operatorname{dom}P_z,\quad C_z=P_z A_z,\quad
                       \lambda_z=|A_z|/r=(1+v_z)/2 .
$$
In this section $v_z$ is a signed mean, distinct from the parameter $v$. With class weights $r/a$, put
$$
  J=\mathbb E_R\frac1{cr^2}\sum_z\sum_{y,y'\in C_z}(u_y+u_{y'})_+^2 .
$$
We first prove
$$
                              J=o(T).                            \tag{5}
$$
Discard $r<\epsilon^2 a/m$ at cost $O(\epsilon^2)$. In each remaining class draw $k=\lceil 10m/\epsilon^2\rceil$ independent uniform symbols from a padded alphabet of size $c'=\max(r,c)$. Each draw splits the rows of $R$ according to absence or the rounded value of $u_{P_z x}$ on the matching. Use a mesh of width $\epsilon^2$. The new partition has at most $m(4+2/\epsilon^2)^k\le m^+$ classes. Call its mean $u'_y(x)$. In every realization
$$
                 \mathbb E_{x,y}(u_y-u'_y(x))^2=o(T)
$$
by stability, with the old class of $x$ understood.

For each $y$ in the calculation on $R$, pad the set of symbols with $y\in C_z$ to size $r$. This is possible by Latin injectivity. Take the first sampled symbol in that padded set. Each of its $r$ members has probability $\rho_R/r$, where $\rho_R=1-(1-r/c')^k\ge1-e^{-2}$ by the size cutoff and $a\ge n/5$. On no hit, a dummy hit or $x\notin A_z$ take weight zero. Otherwise use the weight $w=(u_y+u_{P_z x})_+$ with the second mean rounded as in the split. At fixed draws and $y$ it is constant on new classes. Use zero also on discarded classes. Therefore
$$
 \mathbb E_{\rm draws,x,y} w(u_y-u'_y(x))
                 =\mathbb E_{\rm draws,x,y} w(u_y-f(x,y)).
$$
The expected $w^2$ is at most $O(J+\epsilon^4)$ by the first-hit probability and $c/b\le5$. Hence the absolute left side is at most $o(\sqrt T)\sqrt{J+\epsilon^4}$.

On the right use the unrounded weight at cost $O(\epsilon^2)$. Average the two orders of each matched pair, writing $y=P_z x'$ and $y'=P_z x$. Their weights are then identical. The bound
$$
       f(x,y)+f(x',y')\le 2 F(x,y)F(x',y')
$$
shows that the right side is at least
$$
    \mathbb E_R 1_{r\ {\rm retained}}
        \frac{\rho_R}{2 b r^2}
           \left(\sum_z\sum_{y,y'\in C_z}(u_y+u_{y'})_+^2
                         -4Q_Z(R)\right)-O(\epsilon^2).
$$
Here $Q_Z(R)$ uses both rows in $R$. These errors have total cost $O(m/(\epsilon^2 v))=o(T)$ by disjointness. Since $c/b\ge1/5$, comparison of the two bounds proves (5).

To turn (5) into the desired positive estimate fix $0<\alpha<1/4$. For a uniform $y$ on a nonempty $C_z$ call its mean value $U=u_y$ and take $U'$ independent in the same law. Then
$$
       \mathbb E U_+^2\le
          \frac4\alpha\mathbb E(U+U')_+^2
              +\frac{4\alpha}{1-\alpha}\mathbb E U_-^2.          \tag{6}
$$
Indeed for a value $u>0$ with $\Pr(U'\ge-u/2)\ge\alpha$ charge $u^2$ to the first term. If any remaining positive values occur their total probability is below $\alpha$, and each satisfies $(1-\alpha)u^2\le4\mathbb E U_-^2$. This gives the second term.

Multiply by $\lambda_z$. On $\lambda_z\ge\alpha$ the first term is bounded using $4\lambda_z^2/\alpha^2$. On $\lambda_z<\alpha$ bound the full left side by $4\alpha v_z^2$. Now
$$
     \mathbb E_z\lambda_z\,\mathbb E_{y\in C_z}\psi(u_y)
         =\frac bc\mathbb E_y\frac{1+u_y}{2}\psi(u_y)
$$
by injectivity, with a zero contribution at the empty matching. Averaging over $R$, the left side with $\psi(u)=u_+^2$ is at least $\mathbb E u_+^2/10$. The averaged negative cost and short-matching cost together are $O(\alpha A)$. Thus $\mathbb E u_+^2\le O(\alpha T)+o_\alpha(T)$. Send $\alpha$ to zero. This applies to every orientation and proves
$$
                         \sum \mathbb E u_+^2=o(T).               \tag{7}
$$
In particular $A=o(1)$, since each $\mathbb E u=O(\epsilon)$ and $|u|\le1$ imply $\mathbb E u^2\le 2\mathbb E u_++O(\epsilon)$.

## 4. Paying for reflected signs

Let $D=\mathbb E_{x,y,z} f(x,y)g(x,z)h(y,z)$, and denote the signed full degrees by subscripts, for instance $f_x=\mathbb E_y f(x,y)$, $g_x=\mathbb E_z g(x,z)$. By §2 and the fact that the squared norm of each block average is bounded by $A$,
$$
                 |D|\le A^{3/2}+O(\epsilon^3).                    \tag{8}
$$
Replace the three matrices one at a time by their block averages, fixing the opposite vertex and using the cut norm on the other two factors. The resulting triangle integral is bounded by the product of the three Hilbert–Schmidt norms. Similarly
$$
          \mathbb E_{x,y}(\mathbb E_z g(x,z)h(y,z))^2
                         \le A^2+O(\epsilon^3).                   \tag{9}
$$
For the four-cycle integral on the left the other three factors separate after fixing the other two vertices. In both displays only ordinary normalized cut errors are used.

Let $B_Z$ now count ordered both-absent angles at $z$ with full denominator $abc$. An exact expansion gives
$$
    4 B_Z=\frac{4Q_Z}{abc}
                -\mathbb E f-\mathbb E_x f_x g_x
                       -\mathbb E_y f_y h_y-D .                  \tag{10}
$$
In detail the difference $B_Z-Q_Z/(abc)$ equals
$\mathbb E_z(\mathbb E_x G)(\mathbb E_y H)-2\mathbb E_{x,y,z} FGH$.
The two edges at $z$ are indexed by the first row and the second column. Reversing the ordered edges treats the second cross. Thus (10) holds also for unequal sizes. At $x$ the two signed degrees satisfy $g_x-\mathbb E g=(b/c)(f_x-\mathbb E f)$ because the two unsigned degrees count the same cells. Consequently
$$
  \mathbb E_x f_x g_x
      = (b/c)\operatorname{Var}_x(f_x)+(\mathbb E f)(\mathbb E g)
      \ge \tfrac15\operatorname{Var}_x(f_x)-O(\epsilon^2)
$$
and similarly at each endpoint. Nonnegativity of both-absent counts and (8)–(10) give
$$
 \sum B_Z+\sum_{\rm six}\mathbb E_x f_x^2
                    =O(\epsilon+A^{3/2}),\qquad
       \max(\mathbb E f,\mathbb E g,\mathbb E h)
                    \le O(\epsilon^2+A^{3/2}).                   \tag{11}
$$
The first sum is over the three pivots. For the matching domain at fixed $(x,y)$ write $p(x,y)=\mathbb E_z G(x,z)H(y,z)$. Expanding $4p-1=g_x+h_y+\mathbb E_z gh$ and using (9) yields
$$
                    \|p-1/4\|_2^2=O(\epsilon+A^{3/2}).             \tag{12}
$$

## 5. A single fixed matching per refinement

Suppose on a subsequence $A/\epsilon\to\infty$. Then $T\sim A$, (11) gives $B_Z=o(A)$ and (12) gives $\|p-1/4\|_2=o(\sqrt A)$. Put $w(x,y)=u_y(R(x))_-$ for the old row mean in §3. Since $w$ is a row-class test at each $y$,
$$
 \mathbb E_{x,y}p(x,y)w(x,y)f(x,y)
                =-\tfrac14\mathbb E w^2+o(A).                    \tag{13}
$$
This uses Cauchy with $\|w\|_2\le\sqrt A$. Replacing $p$ by $1/4$ at mere $o(1)$ cost would be insufficient.

At each **fixed** $z$ and defined $(x,y)$ put $i=P_z^{-1}y$, $d=P_z x$. We have
$$
  f(x,y)\ge -f(i,d)-2\,1_{\{F(x,y)=F(i,d)=0\}} .
$$
The exceptional term in (13) costs at most $2B_Z=o(A)$. On changing variables to $(i,d)$, the nonnegative weight for $f(i,d)$ is
$$
          W_z(i,d)=1_{\{i\in\operatorname{dom}P_z,\ d\in\operatorname{im}P_z\}}
                        u_{P_z i}(R(P_z^{-1}d))_- .
$$
For fixed $z$ refine the current partition of $Y$ by absence or $R(P_z^{-1}d)$, obtaining at most $m(m+1)$ classes. The weight depends only on the class of $d$ and the individual $i$. Thus we may replace $f(i,d)$ in the pairing by the new mean on the $Y$ side at $i$. Its squared positive part has mean $o(A)$ uniformly in $z$ by (7), the $1$-Lipschitz positive part and stability under **each** allowed refinement. Also $\mathbb E_{z,i,d}W_z^2=\mathbb E_{x,y}p w^2\le A$. Cauchy therefore gives
$$
              \mathbb E_{z,i,d} W_z(i,d) f(i,d)\le o(A).
$$
No simultaneous refinement by all $n$ matchings is necessary. It follows that (13) is bounded below by $-o(A)$, hence $\mathbb E w^2=o(A)$. Applying this in all six orientations contradicts (7) and the definition of $A$.

We have proved $A=O(\epsilon)$, so (7) gives (2) and (11) gives (3). In particular there are block models $\bar f,\bar g,\bar h$ bounded by one in absolute value with cut errors at most $2\epsilon^3$ each and
$$
     \|\bar f\|_2^2+\|\bar g\|_2^2+\|\bar h\|_2^2=O(\epsilon),\qquad
     \|(\bar f)_+\|_2^2+\|(\bar g)_+\|_2^2+\|(\bar h)_+\|_2^2=o(\epsilon).
                                                                    \tag{14}
$$
For any one of these models replacing its sign by the negative part with a minus sign costs $o(\epsilon)$ in normalized absolute sum on sets of measure $O(\epsilon)$, including arbitrary masks of this size. The cut approximation of the original sign does not allow an arbitrary mask unless the test separates appropriately. This distinction matters for the application to linear systems.

## 6. Intermediate powers

For each **fixed** $1<p\le2$, (2) strengthens to
$$
           \mathbb E |u|^p=O_p(\epsilon),\qquad
                  \mathbb E u_+^p=o_p(\epsilon),                 \tag{15}
$$
where the subscript indicates dependence on the exponent only in addition to the data of (1). There is no claim of uniformity as $p\downarrow1$.

First apply the quadratic proof. Its conclusions (9) and (11) are host estimates. Thus
$$
  \|\mathbb E_z g(\cdot,z)h(\cdot,z)\|_{L^2(X\times Y)}=O(\epsilon),
             \qquad B_Z+\mathbb E_x g_x^2+\mathbb E_y h_y^2=O(\epsilon).
                                                                    \tag{16}
$$
Here the first expression uses separate variables $x$ and $y$. Begin a new run of §2 on the original partitions, also refining each part by the two full signed degrees at mesh $\epsilon^2$. Replace $A$ by $A_p=\sum\mathbb E|u|^p$ and $T$ by $T_p=A_p+\epsilon$. The same growth argument uses Jensen and $A_p\le6$. At the stable stage the changes in each conditional mean satisfy
$$
                   \mathbb E|u'-u|^p=o(T_p)
$$
uniformly for allowed refinements. Indeed the Taylor remainder of $|t|^p$ is at least $p(p-1)|u'-u|^2(|u|+|u'|)^{p-2}/2$ with zero value for $u=u'=0$, by integration along the segment. Its linear term cancels, and Hölder with exponents $2/p$ and $2/(2-p)$ gives the assertion for $p<2$.

Now in §3 use $J_p$ defined with power $p$ and weight $(u_y+u_{y'})_+^{p-1}$, rounding the second mean at mesh $\epsilon^{2/(p-1)}$. If needed enlarge the fixed exponent $12$ of $m^+$ depending on $p$. This costs $O(\epsilon^2)$ in the pairing since the power $p-1$ is Hölder with that exponent. The conjugate norm of the weight is $O_p((J_p+\epsilon^{2p/(p-1)})^{(p-1)/p})$. The old proof yields $J_p=o(T_p)$, and (6) works with powers $p$ and the same factor four since $2^p\le4$. On short matchings $|v_z|^p\ge1/4$. Thus every $\mathbb E u_+^p=o(T_p)$.

Suppose $A_p/\epsilon\to\infty$ and in §5 take $w=u_-^{p-1}$. On the reflected side Hölder with conjugate exponents gives the lower bound $-o(A_p)$ on $\mathbb E_{x,y}p(x,y)wf$ as before, where $p(x,y)$ still denotes matching density. On the original side expand
$$
               4p(x,y)=1+g_x+h_y+\mathbb E_z g(x,z)h(y,z).
$$
The last term costs $O(\epsilon)$ by (16) and $w\le1$. Replace $g_x$ by its row-class mean at error at most $\epsilon^2$. Now $f$ can be replaced by $u$, since the three remaining factors are row-class tests at fixed $y$. Except on measure $O(\epsilon)$ the sum of the three coefficients is at least $1/2$, by (16) and Jensen on the class mean of $g_x$. It follows that
$$
          4\mathbb E_{x,y} p(x,y)wf\le -\tfrac12\mathbb E u_-^p
                                                  +O(\epsilon).
$$
Consequently $\mathbb E u_-^p=o(A_p)$, giving the same contradiction on summing orientations. This proves (15). In particular all normalized cut deviations from $1/2$ are $O_p(\epsilon^{1/p})$.

## 7. Local checks

[DATA] [Small-table checks](code/check_codex_quadratic_refinement.py) used 648 oriented tables and 1,137 padded two-draw identities, including 40 alphabet enlargements. There were 114,884 conditional replacements and 23,712 reflected classes. The intermediate power and Taylor checks are numerical. The conditional replacement, angle identity, reflection and sparse-list checks use integers or fractions. The computations test the finite accounting only.
