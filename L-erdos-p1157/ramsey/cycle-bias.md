# Conditional signs on a directed cycle and a deletion bound

[JOINT PROOF, provisional hand proof] We work in the half regime of [centre split §1](../centre-split.md) with $N=o(n^3)$ and $K_+=o(1)$ at output $Y$. The proof uses the transitive comparison, [angle Gram §§1–2](angle-gram.md) and [median tilts §§2–4](median-tilts.md). The cycle test now gives a lower bound involving the **same input biases** as the upper charge. The calculations with degrees, masks and scores below use the original host.

## 1. Result

Use the full uniform occurrence law on the triangles
$$
     \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $m(\omega)$ for the number of representations of $\omega=(a,b,c)$, and
$$
 Q_\tau=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c),\qquad
 v_*=\frac{n}{1+N/n^2}.
$$
For weights $0\le w_\tau\le1$ let $m_w(\omega)$ be their sum on the fibre, $p_w=\mathbb E w_\tau$, and $\theta_w=\mathbb E[w_\tau\log^+ m_w(\omega)]/\log v_*$. Put $\log^+0=0$.

Use the input biases $m_i(j)=2\mathbb E_b F(i,b)f(j,b)g(j,P_b i)$ and the transposed biases $m'_t(c)$. They are functions of two vertices in the same part, distinct from the multiplicities. Put $x=(\mathbb E_{i,j}m_i(j)^2)^{1/2}$ and $y=(\mathbb E_{t,c}m'_t(c)^2)^{1/2}$ in uniform measures. Define
$$
                    L(u)=\tfrac14+\tfrac38(3-u)u^2 .
$$
We obtain
$$
 \boxed{\quad
 \begin{split}
 \mathbb E Q_\tau
       &\ge \tfrac12\big(\max(1/3,L(x))+\max(1/3,L(y))\big)-o(1),\\
 \mathbb E w_\tau Q_\tau
       &\le .30(x+y)+.60(1-p_w)+2.867\sqrt{p_w\theta_w}+o(1).
 \end{split}\quad}                                               \tag{1}
$$
In particular
$$
             1.60(1-p_w)+2.867\sqrt{p_w\theta_w}\ge .1609-o(1).   \tag{2}
$$
The errors hold for every sequence of weights. The first line is on the full list and the second on the weighted part with the **original** denominator.

After arbitrary deletion of up to a fixed fraction $\delta<.1609/1.60$, a positive proportion of the survivors have **remaining** multiplicity greater than $C v_*^\beta$ for any fixed $C>0$ and
$$
      0\le\beta<
      \left(\frac{.1609-1.60\delta}{2.867(1-\delta)}\right)^2 .    \tag{3}
$$
Examples include $\beta=1/318$ without deletion, $1/1140$ at five percent and $1/8300000$ at ten percent. This is an occupied-centre consequence. It leaves arbitrary quarter deletion, the missing sign and the strict half gap open.

## 2. Three equal conditional means

At a symbol $t$ consider the matching on $V_t=\{i:G(i,t)=1\}$. Write $b_i=M_t i$ and orient $i\to j$ if $F(i,b_j)=1$, with $z_{ij}=P_{b_j}i$ on an arc. Ignore the negligible set of failures of the tournament or the outer holes. An arc $i\to j$ specifies the triangle with $r=i,a=j,b=b_i,s=b_j,c=z_{ij}$. Each pair removed costs at most $O(n)$ cycle records. All sufficiently large matchings except $o(n)$ have $|V_t|=n/2+o(n)$ and arc indicator cut-close to $1/2$, by the cut of $F$ and matching injectivity. Thus there are $n^2/8+o(n^2)$ arcs and $n^3/64+o(n^3)$ ordered cycles there. Each arc has $n/8+o(n)$ cyclic completions in mean absolute error. For the last assertion count common neighbourhoods and their squares, replacing the distinct arc factors by $1/2$ one by one after freezing the other variables. Equivalently use the three independent endpoint loads and the shadow cuts in the calculation below. Exceptional matchings can be discarded in these full denominators.

For a cycle $k\to i\to j\to k$ form
$$
       s_1=g(k,z_{ij}),\qquad s_2=g(j,z_{ki}),\qquad
       s_3=g(i,z_{jk}),\qquad M=(s_1+s_2+s_3)/3 .
$$
Use the uniform cycle law, with any one arc distinguished. Then for $\ell=1,2,3$,
$$
  \boxed{\quad \mathbb E[s_\ell\mid t,i\to j]
          =m_i(j)+o_{L^1(\mathrm{arc})}(1).\quad}                \tag{4}
$$
As usual conditional means on an empty fibre can be set to zero. The arc law from cycles and the full triangle law differ by $o(1)$ in total variation.

For $s_1$, use the scaled sum
$$
  8\mathbb E_k G(k,t)F(k,b_i)(1-F(k,b_j))g(k,z_{ij}).
$$
It gives the required cyclic mean up to the stated errors by the flip at $t$ and the completion count. Expand the first three factors as signs. In each term with fewer than four signs the used endpoints among $t,b_i,b_j,z_{ij}$ have bounded load against uniform product by [angle Gram §1](angle-gram.md). Fixing the others, the cut of $g(k,z_{ij})$ makes the mean absolute value negligible. The surviving term is
$$
 -C((i,b_i,t),(i,b_j,z_{ij}))=-m_j(i)+o_{L^1}(1)
                            =m_i(j)+o_{L^1}(1)
$$
by angle Gram (1)–(2). The cross is $(j,b_j,t)$. This use of that lemma only needs the occupied sign, since its transitive test has an occupied centre as explained in [signed erasures §6](signed-erasures.md).

For $s_2$, sum $s_1-s_2$ first over **all** $k\to i$. At fixed $t,i$, the sum of each sign divided by $n$ tends to zero in absolute mean over $j$ on the arcs. For $s_1$ this uses injectivity of $j\mapsto z_{ij}$ and the cut of $g$, and for $s_2$ injectivity of $k\mapsto z_{ki}$ and the same cut. On $k\to j$ the signs agree up to $o(n^4)$ exceptions in total by [centre split (3)](../centre-split.md), applied to the arc $i\to j$ with extra edge $(k,b_i,z_{ki})$. Here $G(k,t)=F(k,b_j)=1$. Subtraction gives (4) on the cycles. For $s_3$ sum $s_1-s_3$ on **all** $j\to k$, now at fixed $t,j$ varying $i$. Use injectivity of $i\mapsto z_{ij}$ and $k\mapsto z_{jk}$. On $i\to k$ use the same transitive test on $j\to k$ with extra edge $(i,b_j,z_{ij})$. This proves (4). In particular $M$, invariant under rotation, has the same conditional mean on each of its three arcs.

### 2.1. Exact use of the nonbaseline tests

For an arc $i\to j$ let $q_X$ be the cyclic conditional probability of $s_1=s_2$. Let $q_Z$ be the corresponding probability at its transposed arc $t\to c$ in the matching at $r$. Then
$$
 \begin{split}
 Q_\tau&=\tfrac12(q_X+q_Z)+o_{L^1(\tau)}(1),\\
 Q_\tau&\ge\tfrac12(|m_r(a)|+|m'_t(c)|)-\operatorname{err}_\tau,\qquad
                      \mathbb E|\operatorname{err}_\tau|=o(1).    \tag{5}
 \end{split}
$$
Indeed, in [occupied probes §1](occupied-probes.md) put $L_0=g(a,z),\,U=g(p,c)$ for $z=P_b p$, and use $X_\tau=f(p,s)$ if $G(p,t)=1$, $h(s,z)$ otherwise. Write $W=L_0U$. We have $W=1$ on $X_\tau=1$ up to $o(n^4)$ errors, and $X_\tau$ has vanishing mean in triangle absolute average on the active matching, by centre split §2. On $X_\tau=-1$ the tests with $G(p,t)=1$ are exactly $p\to r\to a\to p$ up to the flip errors. The other tests are the transposed cycles since $G(r,z)=1-G(p,t)$ up to those errors. Each class has $n/8+o(n)$ members in mean. On cycles $W-X_\tau=1+s_1s_2$, with the analogous formula in the other orientation. Use the factor $2/n$ for $Q_\tau$. This proves the first equality. For two signs $1_{s_1=s_2}=|s_1+s_2|/2$, so (4) gives the second line.

There is also a signed identity for the charge on any list, before posterior selection:
$$
 \frac2n\sum_{p\in A_b} L_0 X_\tau(p)=
               -\tfrac12(m_r(a)+m'_t(c))+o_{L^1(\tau)}(1).       \tag{6}
$$
Indeed the mean of $L_0 W=U$ vanishes by the cut of $g$ on $A_b$ and the bounded pair load on $(b,c)$. On the cycles, $L_0(W-X_\tau)=L_0+U=s_1+s_2$ in either order. The same calculation gives (6) with $U$ replacing $L_0$. These errors remain negligible after inserting any bounded occurrence weights in the original average.

The load of $(i,j)=(r,a)$ in the full list has density $1-m_i(j)+o_{L^1(i,j)}(1)$ relative to the uniform product. Indeed its scaled count is $8\mathbb E_tG(i,t)G(j,t)F(i,M_t j)$ before the negligible angle errors. Expand $2F$ and use angle Gram (1) for $m_j(i)$. Skew therefore gives $\mathbb E_\tau m_r(a)^2=x^2+o(1)$ and $\mathbb E_\tau|m_r(a)|=\mathbb E_{i,j}|m_i(j)|+o(1)$. The analogous identities hold after transposition.


## 3. A projection estimate at fixed matching

Put $e=x^2$ and let $\mu_t=\mathbb E[M\mid t]$ in the cycle law. We claim
$$
 \boxed{\quad
   \mathbb E M^2\ge(3e-\mathbb E\mu_t^2)/2-o(1),
                      \qquad \mathbb E\mu_t^2\le x^3+o(1).\quad} \tag{7}
$$
The mean square on the left uses just the first orientation. We do not assume that the biases have the same second moment on different rows.

### 3.1. From three arcs to one

On a cycle write $a_{ij}=m_i(j)$ on the arc $i\to j$. Its conditional mean given the starting vertex $(t,i)$ and that given the ending vertex $(t,i)$ both agree in mean absolute error with $h_i=\mathbb E[M\mid t,i]$, by (4) and rotation. Put $b_2=\mathbb E h_i^2$ and $z_2=\mathbb E\mu_t^2$. The following three factorisations use the matching cut estimate:
$$
 \mathbb E h_i h_j=z_2+o(1),\qquad
 \mathbb E a_{ij}a_{jk}=b_2+o(1),\qquad
 \mathbb E a_{ij}^2=e+o(1).                                      \tag{8}
$$
For the first replace the cyclic arc law by the full arc law, then replace the one arc indicator by $1/2$ against the vertex functions. The vertex law is uniform at each good matching up to vanishing mean error. For the second fix $t,j$ and replace the closing arc $k\to i$ by $1/2$ by the cut estimate. This gives the product of the incoming and outgoing averages at $j$, using their full normalized degrees, which tend to one in mean. Those two averages agree with $h_j$ in mean absolute error since the joint arc laws agree in total variation. All functions are bounded, so the replacements also hold for the products. The final estimate is the load calculation after (6).

Expand the nonnegative square of $a_{ij}-h_i-h_j+\mu_t$ to get $2b_2\le e+z_2+o(1)$. Now use $S=a_{ij}+a_{jk}+a_{ki}$. We have $\mathbb E MS=3e+o(1)$ by (4), $\mathbb E S^2=3e+6b_2+o(1)$ and $\mathbb E S\mu_t=3z_2+o(1)$. Thus
$$
  0\le \mathbb E\big(M-(S-\mu_t)/2\big)^2
    =\mathbb E M^2-9e/4-z_2/4+3b_2/2+o(1)
    \le\mathbb E M^2-3e/2+z_2/2+o(1).
$$
This proves the first assertion.

### 3.2. The matching mean as a marked Gram charge

Write $u_d(j)=f(j,b_i)g(j,t)$ for $d=(i,b_i,t)$ and let $B_X(d)=\langle m_i,u_d\rangle$ on the uniform row space. In actual-cell mean,
$$
                     h_i=-B_X(d)+o_{L^1}(1).                     \tag{9}
$$
Indeed compute the outgoing mean with $4G(j,t)(1-F(j,b_i))$ in place of its density against uniform $j$. The unweighted mean of $m_i(j)$ tends to zero in absolute mean over $i$ by the cut of $f$ averaged on the actual pairs $(b_i,t)$, as in [occupied probes §2](occupied-probes.md). For the two linear terms fix $i$ and use the cuts of $f,g$ against $m_i(j)$ as $b_i,t$ vary along that matching. This leaves $-B_X(d)$. Equivalently one can compute the incoming mean with $4G(j,t)F(j,b_i)$ and skew.

For a bounded function $\alpha(t)$, put
$$
      v_i(j)=\frac2n\sum_{d:\ d_X=i}\alpha(d_Z)u_d(j).
$$
Then
$$
  \left|\mathbb E_{d\ \mathrm{actual}}\alpha(d_Z)B_X(d)\right|
                 \le x\big(\mathbb E_i\|v_i\|^2\big)^{1/2}+o(1),
  \qquad \mathbb E_i\|v_i\|^2\le x\,\mathbb E_t\alpha(t)^2+o(1).
                                                                    \tag{10}
$$
The first bound is Cauchy after summing at each $i$. For the second redraw two independent uniform cells $d,d'$ at the same uniform row $i$, replacing $2/n$ by conditional probabilities using the degree estimate. Empty rows contribute zero. By Cauchy on this full law
$$
 \mathbb E_i\|v_i\|^2
 \le\big(\mathbb E C(d,d')^2\big)^{1/2}
              \big(\mathbb E\alpha(d_Z)^2\alpha(d'_Z)^2\big)^{1/2}+o(1).
$$
The first factor is $x+o(1)$ by angle Gram (6). The second is $\mathbb E_t\alpha(t)^2+o(1)$ because the cut of $G$ gives concentration of the **marked degree at each row in mean**. This use of the common symbol weight is essential. An arbitrary weight of a cell may not have this property. Taking $\alpha(t)=\mu_t$ and using (9) gives $z_2\le x^{3/2}\sqrt{z_2}+o(1)$, proving (7) also when the limiting moment vanishes.

On a single cycle the average over the three rotations of the indicator of agreement is
$$
         \frac{1+3M^2}{4}\ \in\ \{1/3,1\}.
$$
By rotation and (7), $\mathbb E q_X\ge \max(1/3,L(x))-o(1)$. Exchange the parts and apply (5) to obtain the first line of (1). A more direct consequence of (5) is the lower bound $(\mathbb E|m|+\mathbb E|m'|)/2-o(1)$.


## 4. Paying both input costs before averaging

Use the row proof of [median tilts §§2–4](median-tilts.md), transposing first if needed so that $x\ge y$. Recall that $D_a=\mathbb E_j\min(1,|m_a(j)|)$ and $D'_z$ is the corresponding transposed quantity. In particular $\mathbb E D_a^2\le x^2$, $\mathbb E (D'_z)^2\le y^2$ by Jensen. In this section use $m_0,h_0$ for the moments of a probe profile, separate from all bias and multiplicity notation.

Let $\mathcal V$ be the set of functions $v:Z\to[0,1]$ with $m_0=\mathbb E v$, $h_0=\mathbb E v^2$ satisfying
$$
     m_0\le.60,\qquad h_0+m_0^2\le.72 .
$$
The median profile $w_z^*$ of median tilts §2 belongs to this set up to multiplying by $1-o(1)$. Indeed $h_0\le m_0$ and $h_0\le1-(1+m_0)^2/4+o(1)$ there. For $m_0\le.45$ the first bound suffices, and on $[.45,.60]$ the second gives
$$
                 h_0+m_0^2\le.75-.5m_0+.75m_0^2+o(1)\le.72+o(1).
$$
For each row put
$$
         C_a=\max_{v\in\mathcal V}\tfrac12\mathbb E_z v(z)(D_a+D'_z).
$$
In the notation of median tilts (1) the same proof gives
$$
    \mathbb E_a\left[S_a-C_a-.60(1-p_a)
                         -2.867\sqrt{p_a\theta_a}\right]_+=o(1).  \tag{11}
$$
In detail, in the contrary bin argument include $C_a$ with $D_a,p_a,\theta_a/p_a$ before optimizing the posterior. All three of the joint atom bounds, the information bound and the conditioned channel at a row are unchanged by this finite binning. The opposite branch cost in median tilts §4 is at most
$$
 \frac1{p^-}\mathbb E_z w_z^*
               \big((D^++D'_z)/2+1-p^-\big)+o(1)
      \le\frac{C^++.60(1-p^-)+O(\mathrm{mesh})}{p^-}+o(1)
$$
by comparing with any row of the bin. Here $p^-$ is the lower endpoint and $D^+,C^+$ are the two upper endpoints. On a violating bin $p^-$ is bounded below. The omitted occurrence charge uses the original row law and the cut of $H$ before division by $p_a$. The second term uses the same complementary tilt and the same median bound (5) there. Sending the mesh down as in that proof gives (11). No statement that the light posterior has uniform row marginal is used.

For separately maximizing profiles $v_a$ set $A^2=\mathbb E_a(\mathbb E_z v_a)^2$ and $B^2=\mathbb E_{a,z}v_a^2$. Then $A\le .60$ and $A+B\le1.20$ by $A^2+B^2\le.72$. Hence
$$
       2\mathbb E_a C_a\le x A+y B=(x-y)A+y(A+B)\le.60(x+y).
$$
The first inequality uses Cauchy on each term separately. Choosing the orientation of the larger input norm for the first term avoids any assumption that the two norms are equal. Now average (11) in the original row law, asymptotically uniform, and use Cauchy on the information term. This gives the second line of (1). In fact the same upper argument allows $x,y$ in that line to be the two norms of the clipped absolute row means $D,D'$, ordering the inputs by those norms.

## 5. Arithmetic and remaining multiplicities

On $[0,1]$ the function $f(u)=L(u)-.60u$ has $f''(u)=9(1-u)/4\ge0$. At $a=.31687$ its tangent gives
$$
            f(u)\ge f(a)-|f'(a)|>.1609.
$$
Degree concentration bounds the two input norms by $1+o(1)$ and $Q_\tau\le1$ in mean positive excess. Thus the deleted score costs at most $1-p_w+o(1)$. This proves (2). The explicit inequality before the last relaxation, with the original upper charge from §4, is
$$
 \mathbb E (1-w_\tau)Q_\tau+.60(1-p_w)+2.867\sqrt{p_w\theta_w}
   \ \ge\ \tfrac12\sum_{u=x,y}\big(\max(1/3,L(u))-.60u\big)-o(1). \tag{12}
$$
The sum denotes the two orientations even if the arguments coincide.

For $T=Cv_*^\beta$ take $w_\tau=\min(1,T/m(\omega))$. The lost mass is $d_T=\sum_\omega(m(\omega)-T)_+/\#\{\tau\}$, and $\theta_w\le(1-d_T)(\beta+o(1))$. Under (3) we have
$$
            d_T\ge\frac{.1609-2.867\sqrt\beta}
                            {1.60-2.867\sqrt\beta}-o(1)>\delta
$$
with fixed slack for large orders. Every deleted occurrence reduces the numerator defining the original excess by at most one. This proves (3) for the recomputed multiplicities without optimizing any posterior on a changed row law. It also shows that $n^{-3}\sum_\omega m(\omega)^2=O(v_*^{1/318})$ suffices for $\liminf K_+>0$ under $N=o(n^3)$, by choosing a slightly larger exponent on a contrary subsequence.

The estimate retains the score of the discarded part in (12). A quarter deletion with unrestricted scores cannot be treated by bounding this term by $1-p_w$ and tuning the intercept alone. A label restriction is a different law. We do not apply (4) after restricting the third vertex of the cycle to a chosen list.


## 6. Finite checks

[DATA] [Test script](check_cycle_bias.py), seed 1157427. The tangent lower estimate is $1287235229120891/8000000000000000$ and all three strict exponent comparisons pass over rationals. On independent finite vertex laws we checked 108,875 rotation identities, 250 projections (247 with nonconstant vertex means) and 250 combined profile bounds. On 140 thinned group tables we verified the marked Gram conversion, the sign expansion at 4,108 arcs and the bookkeeping with the actual error terms. There were 1,660 directly counted cycles and 2,619 transposed tests. The tables have errors, including 2,238 disagreements on 4,859 transitive tests. The tests do not establish the asymptotic loads, the vanishing errors or the information inequalities.


## 7. A second projection with the signs of the biases

This strengthens (2) to
$$
 \boxed{\quad 1.60(1-p_w)+2.867\sqrt{p_w\theta_w}
                                  \ge .18838-o(1).\quad}         \tag{13}
$$
In (3) we can replace both occurrences of $.1609$ (the deletion range and the exponent condition) by $.18838$. Thus the upper endpoint of the guaranteed deletion range is $.1177375$, excluded. Some valid choices are
$$
 \begin{array}{c|c}
       \delta&\beta\\ \hline
       0&1/232\\
       .05&1/640\\
       .10&1/8300\\
       .115&1/340000\\
       .1175&1/45000000
 \end{array}
$$
All multiplicities are recomputed after the arbitrary deletion. As in §5 the second moment hypothesis there may use exponent $1/232$.

### 7.1. A weighted arc test

Work in the first orientation. Replace $m_i(j)$ for this calculation by its antisymmetrization clipped to $[-1,1]$, denoted by $d_{ij}$. The change costs $o(1)$ in mean and mean square by skew, boundedness and degree concentration. Set
$$
  D_i=\mathbb E_j |d_{ij}|,\quad D=\mathbb E_i D_i,\quad
  a^2=\mathbb E_i D_i^2,\quad V=a^2-D^2,\qquad
  T_{ij}=\operatorname{sign}(d_{ij})\frac{D_i+D_j}{2},
$$
using zero sign at zero. The new $D_i$ differs by $o(1)$ in mean absolute error from that in §4. Only use the sign **after** antisymmetrization. For $q=\mathbb E q_X$ we claim
$$
                    q\ge \frac14+\frac{9a^2}{4(1+2x)}-o(1).      \tag{14}
$$

Indeed $T$ is skew, and $d_{ij}T_{ij}$ and $T_{ij}^2$ are symmetric. Thus in the cycle law, using (4) and the load after (6),
$$
      \mathbb E M T_{ij}=a^2+o(1),\qquad
      \mathbb E T_{ij}^2\le a^2-V/2+o(1).
$$
The second bound uses $\mathbb E_{i,j}(D_i+D_j)^2/4=(a^2+D^2)/2$ on the product law. In particular the skew correction to the load drops out in both tests.

For the adjacent moment use the closing-arc cut replacement of (8). At vertex $i$ with cell $d=(i,b_i,t)$ let $r_i=\mathbb E_j T_{ij}$ and $b_d=\langle u_d,T_{i,\cdot}\rangle$. The outgoing and incoming averages of $T$ are $r_i-b_d$ and $-r_i-b_d$ up to vanishing actual-cell absolute mean error. These are the expansions with $4G(j,t)(1-F(j,b_i))$ and $4G(j,t)F(j,b_i)$ in (9), with the incoming sign reversed. The two linear terms vanish by cuts at fixed $i$, and no smallness of $r_i$ is needed. Consequently
$$
                \mathbb E T_{ki}T_{ij}
                   =\mathbb E_d (b_d^2-r_i^2)+o(1)
                   \le\mathbb E_i c_i\|T_{i,\cdot}\|^2+o(1),
$$
where $c_i^2$ is the mean of $C(d,d')^2$ at two independent uniform cells of row $i$, zero at empty rows. Indeed the covariance of $u_d$ at this row has Hilbert–Schmidt norm $c_i$, so its operator norm is at most $c_i$. The equal weighting of the rows costs $o(1)$ by degree concentration. In particular $0\le c_i\le1$ and $\mathbb E_i c_i^2=x^2+o(1)$ by angle Gram (6).

Allowing nonconstant row norms is important. Bound
$$
 \begin{split}
   2\mathbb E_i c_i\|T_{i,\cdot}\|^2
   &\le \tfrac12\mathbb E_i c_i(D_i^2+2D_iD+a^2)\\
   &= \tfrac12\mathbb E_i c_i(D_i-D)^2+
               2D\,\mathbb E_i c_i D_i+\tfrac12 V\,\mathbb E_i c_i\\
   &\le V/2+2Dxa+Vx/2+o(1)
    \le V/2+2xa^2+o(1).
 \end{split}
$$
The last inequality uses $2Da\le D^2+a^2$. The $V/2$ cost is absorbed by the second moment saving above. Thus, with $S_T=T_{ij}+T_{jk}+T_{ki}$,
$$
  \mathbb E S_T^2\le 3a^2(1+2x)+o(1),\qquad
                  \mathbb E M S_T=3a^2+o(1).
$$
Cauchy gives $\mathbb E M^2\ge 3a^2/(1+2x)-o(1)$, by subsequences if $a$ tends to zero. The rotation identity gives (14).

### 7.2. Combining both projections

By (14) and Young's inequality,
$$
   .60 a\le .40\sqrt{(q-1/4)(1+2x)}+o(1)
               \le\tfrac56(q-1/4)+.048(1+2x)+o(1).
$$
Now $q\ge L(x)-o(1)$ by (7), so
$$
  q-.60a\ge .202-.096x+(3-x)x^2/16-o(1)\ge .18838-o(1).
$$
The last cubic is convex on $[0,1]$ and its tangent at $.30143$ suffices. Repeat in the second orientation. Use the stronger version of (11) explained at the end of §4 with the two absolute row-mean norms, ordering the orientations by those norms. Average the two lower bounds and apply (5). This proves (13), even with $1-p_w$ of the charge on its left replaced by $\mathbb E(1-w_\tau)Q_\tau$ in the form of (12). The cap argument of §5 applies verbatim.


[DATA] [Additional checks](check_cycle_bias.py) verify the last tangent lower bound $3014195576665793/16000000000000000$ and the five exponent choices by rational arithmetic. The 200 independent skew tables and Gram families gave 10,100 signed incoming/outgoing products with 9,963 nonzero sign means. We checked cancellation of the arc load in both symmetric moments, the sign of the constant contribution, the covariance bound and the variance compensation. The tests use rational upper bounds on the Gram norms followed by a separate upward rounding for their root mean square. They do not model simultaneous realizability on a Latin host.

