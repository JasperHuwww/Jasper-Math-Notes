# Changing the distinguished arc with a label restriction

[JOINT PROOF, provisional hand proof] We work with $N=o(n^3)$ and $K_+=o(1)$ in the half regime of [cycle bias §1](cycle-bias.md) at output $Y$. The fresh probe and all shadows are those of the original host. The new point is to restrict the label of the **third** vertex of a directed cycle and then change the distinguished arc. At the other arc, an absolute value eliminates the skew part of its endpoint law. This puts the same number on both sides of the comparison between cycle scores and posterior costs.

## 1. Statements

For sets $B,S\subseteq Y$ of densities $\beta_B,\rho_S$ bounded below by a fixed positive number, take the uniform law on all occurrences
$$
      \tau=((a,s,t),(r,b,t),(r,s,c)),\quad
      F(a,b)=G(a,c)=H(b,c)=0,\quad b\in B,\quad s\in S .
$$
Write $\mathcal M_{B,S}$ for this list and $q=\mathbb E Q_\tau$, where
$$
        Q_\tau=\frac2n\sum_{k\in A_b}g(a,P_b k)g(k,c).
$$
For a set $U$ of density $\rho_U$ let
$$
 m_i^U(j)=\frac{2}{\rho_U}\mathbb E_{y}1_U(y)F(i,y)f(j,y)g(j,P_y i),
       \qquad D_X^U=\mathbb E_{i,j}|m_i^U(j)|.
$$
Use $D_Z^U$ for the transposed version. For $0\le w_\tau\le1$ let $p=\mathbb E w_\tau$, $m_w(\omega)=\sum_{\tau\mapsto\omega} w_\tau$ at the outer triple $\omega=(a,b,c)$, and
$$
        \theta=\frac{\mathbb E w_\tau\log^+ m_w(\omega)}{\log v_*},
              \qquad v_*=\frac{n}{1+N/n^2}.
$$
All expectations of occurrences, including the weighted ones, use the original marked list denominator. Define $f_4(d)=d(4-d)/(4+d)$ and $g_4(d)=d-f_4(d)=2d^2/(4+d)$ for $d\in[0,1]$. Arguments are clipped to this interval if needed, at vanishing cost.

We obtain
$$
 \boxed{\quad
   q\ge \frac{\max(D_X^S,D_X^B)+\max(D_Z^S,D_Z^B)}{2}-o(1),
     \qquad
   \mathbb E (1-w_\tau)Q_\tau+.60(1-p)+2.867\sqrt{p\theta}
                                  \ge g_4(q)-o(1).\quad}          \tag{1}
$$
In particular this controls any fixed rectangle of positive lower mean score. For disjoint label sets the argument so far does not force that positivity when all four bias means vanish.

For a common label set $B=S$ of density $\rho\ge\rho_0>0$ the lower score is at least $\rho/3-o(1)$. Put
$$
                        \Delta_0=\frac{2\rho_0^2}{36+3\rho_0}.
$$
Then
$$
 \boxed{\qquad 1.60(1-p)+2.867\sqrt{p\theta}\ge\Delta_0-o(1).\qquad} \tag{2}
$$
Consequently after arbitrary deletion of up to a fixed fraction $\delta<\Delta_0/1.60$ of this marked list, a positive proportion has **remaining** multiplicity greater than any prescribed $C v_*^\gamma$, for fixed $C>0$ and
$$
                  0\le\gamma<
            \left(\frac{\Delta_0-1.60\delta}{2.867(1-\delta)}\right)^2 .
                                                                    \tag{3}
$$
Without deletion, $\gamma=\rho_0^4/3200$ suffices for every fixed $\rho_0>0$. No assumption on the spectrum of the marked projection is needed. The unmarked estimate of [cycle bias §7](cycle-bias.md) has a larger exponent.

## 2. A marked cyclic mean with an unrestricted base arc

Keep the notation $b_i=M_t i$ and $z_{ij}=P_{b_j}i$ in the matching at symbol $t$. Ignore the negligible errors of the tournament rule, missing outer pairs and coincidences as in cycle bias §2. For each arc $i\to j$, complete to $k\to i\to j\to k$ with $b_k\in U$. Use the three signs
$$
        s_1=g(k,z_{ij}),\qquad s_2=g(j,z_{ki}),\qquad s_3=g(i,z_{jk}).
$$
For $\ell=1,2,3$ the marked means satisfy
$$
 \boxed{\quad
       \frac8{\rho_U n}
          \sum_{\substack{k\to i,\ j\to k\\b_k\in U}}s_\ell
                         =m_i^U(j)+o_{L^1(\mathrm{arc})}(1).\quad} \tag{4}
$$
The conditioning in the error is the unrestricted full arc law. Restricting the two shown endpoints to further label sets of positive lower densities preserves the error. The set $U$ may vary with the order and host and is the same at all the arcs for this assertion.

The marked completion count in (4), with all signs replaced by one, is $1+o_{L^1}(1)$ after scaling. One way to see this is to average the common neighbourhood count and its square in each good matching with the chosen set of third vertices. Replace each different arc indicator by $1/2$ by its cut after freezing the other vertices, since each pair of variables is tested at most once. The size of the chosen set is $\rho_U n/2+o(n)$ in matching mean by the $H$ cut.

For the signs first sum $s_1$ on all $j\to k$ with $b_k\in U$. At fixed $t,j$ the scaled sum is negligible in absolute mean over $i$ because $i\mapsto z_{ij}$ is injective and $g$ has vanishing cut norm. On the part where also $i\to k$, the transitive comparison gives $s_1=s_3$ up to $o(n^4)$ errors in the full denominator. This is [centre split (3)](../centre-split.md) applied to $j\to k$ with the extra cell $(i,b_j,z_{ij})$ and occupied centre $(i,t)$. Reindex $k$ by $y=b_k$. The contribution of this transitive part to the scaled sum is therefore
$$
 \frac8{\rho_U}\mathbb E_y
          1_U(y)F(i,y)F(j,y)H(y,t)g(i,P_y j)
                         =m_j^U(i)+o_{L^1(\mathrm{arc})}(1).
$$
At fixed $i,j$ the other factors are a bounded test on $y$ alone. The cut of $H$ removes its factor at cost $o(1)$ in absolute mean over $t$. The arc law on $(i,j,t)$ has bounded density against uniform product. For the last equality expand $f(i,y)$ in $m_j^U(i)$ and discard the linear term using injectivity at $j$ and the cut of $g$. Subtracting the transitive sum gives $-m_j^U(i)=m_i^U(j)$ in mean absolute error by [marked probes §1](marked-probes.md). For clarity the marked skew also follows by flipping $g(i,P_y j)$ at $y$ on the two active rows.

The sum of $s_3$ on all $j\to k$ with the same mark is negligible for the same fixed $t,j$ by injectivity of $k\mapsto z_{jk}$. This proves (4) for $s_3$. For $s_2$ compare with $s_1$ by summing both on all $k\to i$ with $b_k\in U$. Their two sums are negligible at fixed $t,i$ in absolute mean over $j$. On the transitive subset $k\to j$ the signs agree by the occupied comparison at $(k,t)$. Subtracting the same subset from the two sums proves (4) for $s_2$. In particular no cut estimate for the marked row-symbol projection has been used.

## 3. Re-rooting at just one marked endpoint

With the full list and unrestricted cycles, each of the ordered pair conditions $b_i\in B,\ b_j\in S$ has the expected joint mass $\beta_B\rho_S+o(1)$. This follows from the cut of the tournament at each $t$ and concentration of the two label counts there. Thus $|\mathcal M_{B,S}|=(\beta_B\rho_S/8+o(1))n^3$. For the law of cycles with these two restrictions only, put
$$
                q_X=\mathbb E\big| (s_1+s_2)/2\big|.
$$
By [cycle bias (5)](cycle-bias.md), applied before marking and then by bounded domination,
$$
                        q=(q_X+q_Z)/2+o(1).                       \tag{5}
$$
Here $q_Z$ uses the corresponding cycles in the other orientation. The labels of the transposed arc are still $b,s$ in that order. The extra vertex is unrestricted in the definition of $q_X$ and $q_Z$.

Now distinguish $k\to i$ in the same cyclic law. This arc has $b_i\in B$ and $b_k$ unrestricted. Its third vertex $j$ has $b_j\in S$. The three signs are merely rotated, so (4) gives the same signed conditional mean $m_k^S(i)$ for $s_1$ and $s_2$. By the marked completion count the arc marginal is uniform up to $o(1)$ total variation among arcs with the end label in $B$. Jensen gives
$$
                 q_X\ge\mathbb E_{k\to i:\ b_i\in B}|m_k^S(i)|-o(1).
$$
Relative to uniform product on $k,i$ the density in this last law is
$$
 \frac8{\beta_B}\mathbb E_t G(k,t)G_B(i,t)F(k,M_t i)
                         =1+m_i^B(k)+o_{L^1(k,i)}(1),             \tag{6}
$$
where $G_B(i,t)=1$ if the cell exists with its label in $B$. Expand $2F=1+f$. The first term uses the unmarked cut of $G$ at fixed $i$ and the marked degree at $i$. The signed term uses $2G(k,t)=1+g(k,t)$ and the cut of $f$ averaged in $k$ on the marked matching at $i$. It is essential here that $k$ was unrestricted. Since $|m_k^S(i)|$ is symmetric in mean absolute error and $m_i^B(k)$ is skew in the same sense, their product has vanishing mean. Hence $q_X\ge D_X^S-o(1)$.

Alternatively distinguish $j\to k$ with $b_j\in S$ and $k$ unrestricted. The third vertex $i$ has label in $B$. The same argument gives the lower bound $D_X^B-o(1)$ using the density $1-m_j^S(k)+o_{L^1}(1)$ against uniform $j,k$, by the flip at $t$. Apply both in the other orientation and use (5). This proves the first inequality of (1). When $B=S$ the cyclic contribution with all three marks has probability $\rho+o(1)$ in the restricted law and is closed under rotation. At least one of the three rotations agrees. This proves $q\ge\rho/3-o(1)$.


## 4. A common profile for the marked probe cost

Write $G_U(x,z)$ for the marked row-symbol projection in (6) and put $W_U=2G_U/\rho_U$. Its row and column means are $1+o_{L^2}(1)$ by the cuts of $F,H$. Use the profiles
$$
 B_X(a,x)=\min(1,|m_a^S(x)|),\qquad B_Z(z,t)=\min(1,|m_z^{\prime B}(t)|).
$$
The prime denotes transposition. Let
$$
 C(a,z)=\min\left(1,\frac{
       \mathbb E_x B_X(a,x)W_B(x,z)+\mathbb E_t W_S(a,t)B_Z(z,t)}2\right),
 \qquad d_a=\mathbb E_z C(a,z).
$$
The three truncations cost $o(1)$ in mean by the marked degrees. In particular
$$
                  \mathbb E_a d_a=(D_X^S+D_Z^B)/2+o(1)\le q+o(1). \tag{7}
$$
This is where the two alternative choices of distinguished arc are used.

Take a fresh uniform symbol $z$, $L=g(a,z)$, $\chi=H(b,z)$, $x=T_b z$ on activation and $Y=2\chi g(x,c)$. Put $X_\tau(x)=f(x,s)$ when $g(x,t)=1$ and $h(s,z)$ otherwise. Terms containing $x$ are zero at inactivity. In the original marked law,
$$
   \left|\mathbb E[2\chi X_\tau(x)\mid a,z]\right|
                     \le C(a,z)+o_{L^1(a,z)}(1),\qquad
   LY\ge2\chi X_\tau(x)-\operatorname{err},\quad
                  \mathbb E|\operatorname{err}|=o(1).             \tag{8}
$$
Indeed the row counts are $\beta_B\rho_S n^2/8+o_{L^1(a)}(n^2)$ by summing
$G_S(a,t)(1-F(a,b))1_B(b)H(b,t)$ in $t,b$ and using the cut of $H$ and marked degrees. As in [marked medians §2](marked-medians.md), the other two holes cost $o(n^3)$ errors by the angle test. Hence the conditional mean can be computed in the full row denominator after multiplying by $1_S(s)1_B(b)/(\rho_S\beta_B)$, with vanishing mean absolute error. Apply [marked probes (4)](marked-probes.md) to these separate weights. In its first summand the bias uses $S$ and the operator uses $B$, and in the second the roles reverse. Taking absolute values inside both operators gives the stated majorant. The comparison is [centre split (3)](../centre-split.md) by bounded domination. Neither replacement conditions on $w_\tau$.

For each fixed $\zeta>0$ the rows of $C$ have a common finite list of profiles, of size bounded in terms of $\zeta$ and the density floors, such that every row has mean absolute error at most $\zeta$ from one of them. For the first product view $W_B$ as an operator from functions of $x$ to functions of $z$ with probability measures. Its Hilbert–Schmidt norm is bounded and the inputs have norm at most one. Truncating to the first $r$ singular directions thus costs $O(1/\sqrt r)$ in norm **for each input**. Cover the resulting bounded ball by a fixed mesh. For the second use the operator with kernel $B_Z$ and the uniformly bounded inputs $W_S(a,\cdot)$. Average the net elements and clip to $[0,1]$. This proves the assertion even if a later choice of posterior changes the distribution of rows.

## 5. A column weight on the top half of the messages

Let $u$ be any message with conditional row atoms uniformly $o(1/R)$ and averaged row atoms $O(1/n)$, where $R=1+N/n^2$. Use a fresh independent $z$ and $\nu=\mathbb E[L\mid u,z]$. Let $\xi_z$ be a median and $v(z)=\mathbb E_u|\nu-\xi_z|$. Then uniformly over functions $0\le C_0(z)\le1$,
$$
        \mathbb E_z C_0(z)v(z)\le f_4(\mathbb E_z C_0(z))+o(1).
                                                                    \tag{9}
$$
In particular $\mathbb E v\le .60+o(1)$.

Take the top half of the messages separately at each $z$, splitting ties, and thin them independently by $C_0(z)$. Both auxiliary random variables may be adjoined to the message before the probe, so all atom bounds persist. This event $U$ has mass $d/2$ for $d=\mathbb E C_0$. Since $\mathbb E_z|\mathbb E_u\nu|=o(1)$ by the cut of $g$, its signed integral $\mathbb E 1_U\nu$ is $h/2+o(1)$ with $h=\mathbb E C_0 v$. The first inequality of [hidden centres (6)](hidden-centres.md) and Cauchy give
$$
        (d+h)^2/4\le 2\mathbb E1_U(1-\nu^2)+o(1)
                                  \le d-h^2/d+o(1).
$$
When $d$ is bounded below, cancel $d+h$ to get $h\le d(4-d)/(4+d)+o(1)$. When $d\to0$, use $h\le d$. This proves (9) by subsequences. The first activation test is used on the thinned event itself. A bound on the unweighted first and second moments of $v$ alone would not justify (9).

In the original marked row law write $S_a=\mathbb E[w_\tau Q_\tau\mid a]$ and let $p_a,\theta_a$ be the row versions of $p,\theta$ using the same tip weights. We claim
$$
     \mathbb E_a\left[S_a-f_4(d_a)-.60(1-p_a)
                           -2.867\sqrt{p_a\theta_a}\right]_+=o(1). \tag{10}
$$
Here and below the outer row measure may be its original marked marginal. We detail how to use (9) in the posterior argument of [median tilts §§3–4](median-tilts.md).

Suppose there is a positive mass of rows violating the bound by fixed $\epsilon>0$. Discard the negligible rows with fewer than $\beta_B\rho_S n^2/16$ occurrences. As $S_a\le2p_a$, the violating rows have $p_a$ bounded below and $\theta_a/p_a$ bounded above. Bin $d_a,p_a,\theta_a/p_a$ to sufficiently small fixed mesh with endpoints $d^+,p^-,\Theta$ respectively upper, lower, upper. Then throughout each such bin
$$
     S_a/p_a>
       \frac{f_4(d^+)+.60(1-p^-)}{p^-}+2.867\sqrt\Theta+\epsilon/2.
$$
Fix the probability cutoff $\ell>0$ for the opposite sign branch sufficiently small that the omitted probes cost less than $\epsilon/16$, using [hidden centres (7)](hidden-centres.md). Next fix $\zeta$ sufficiently small that $(1+2/\ell)\zeta/p^-<\epsilon/16$ using the common lower bound. Refine by the net from §4 and select a positive-mass bin. On every row there $\mathbb E_z|C(a,z)-C_0(z)|\le\zeta$ for a common profile with $\mathbb E C_0\le d^++\zeta$.

Choose occurrences in this bin proportional to $w_\tau$. Their total weight is $\Omega(n^3)$, and $I(a;b,c)\le\Theta\log v_*+O(1)$ by comparison with uniform product, using the density proportional to $m_w(a,b,c)$. Run [posterior probes (3)–(5)](../posterior-probes.md) exactly as in median tilts §4 with exponent $\alpha<1$, penalty $\gamma'>\Theta/\alpha$ and heavy tolerance $\eta$. Conditioning on an unrewarded message and a light row gives conditional atoms $O(v_*^\alpha/n)=o(1/R)$ and averaged atoms $O(1/n)$. At fixed parameters the selected law is boundedly dominated by the weighted bin law, and the terminal conditional law at the row is unchanged. The mean score still satisfies the displayed strict lower bound. The shift by $\xi_z$ in $\mathbb E(L-\xi_z)Y$ costs $o(1)$ by the cut of $g$ and the bounded density on $(b,c)$ from the key $b,c,s$.

In the weighted conditional row law write $y(a,z)$ for the mean of $Y$. By (8),
$$
       Ly(a,z)\ge-\frac{C(a,z)+1-p_a}{p_a}
                              -\operatorname{err}(a,z).
$$
The error vanishes in integrated absolute value. Indeed before division the subtracted part costs at most $\mathbb E[2\chi(1-w_\tau)\mid a,z]=1-p_a+o_{L^1}(1)$ by the cut of $H$, since the original $b$ atoms in each retained row are $O(1/n)$ by the key $a,b,s$. On the branch opposite the median sign (the sign of $\nu-\xi_z$ with ties split), the baseline term in the shifted identity of median tilts §4 therefore costs at most
$$
       \frac{\mathbb E_z C_0(z)v(z)+.60(1-p^-)}{p^-}
                      +\frac{2\zeta}{p^-\ell}+o(1).
$$
The approximation precedes conditioning on that branch, with a factor $1/\ell$ for conditioning and two for the shift. Apply (9), monotonicity and the unit Lipschitz bound for $f_4$ to pay at most $f_4(d^+)+\zeta+o(1)$ in the first numerator term. For the remaining term the complementary tilt in [median tilts (5)](median-tilts.md) costs at most $2.867\sqrt{\gamma'/(1-\eta)}$ in the limit. The row label atoms after weighting are still $O(1/(np^-))$, so the activation estimate for the original and tilted laws there applies. Send the tilt regularization and $\eta$ to zero, $\gamma'$ to $\Theta/\alpha$ and $\alpha$ to one. This contradicts the bin lower bound and proves (10).

Finally $f_4$ is increasing and concave on $[0,1]$. Apply Jensen to (7), Cauchy to the charge term of (10), and use the original row marginal, which is within $o(1)$ of uniform in total variation. This yields
$$
        \mathbb E w_\tau Q_\tau\le
                   f_4(q)+.60(1-p)+2.867\sqrt{p\theta}+o(1).
$$
Subtract from $q$ to prove the second inequality of (1).


## 6. Consequences and denominators

For a common set of density at least $\rho_0$, use (5) and $g_4(\rho_0/3)=\Delta_0$. The bound $Q_\tau\le2|A_b|/n$ and the marked label atom bound give $Q_\tau\le1$ in mean positive excess up to $o(1)$. This proves (2). For $T=Cv_*^\gamma$ take weights $\min(1,T/m_{\mathcal M_{B,S}}(\omega))$. Now $\theta\le p(\gamma+o(1))$ since $v_*\to\infty$, and in the range of (3)
$$
   \frac{\sum_\omega(m_{\mathcal M_{B,S}}(\omega)-T)_+}
        {|\mathcal M_{B,S}|}
    =1-p\ge \frac{\Delta_0-2.867\sqrt\gamma}{1.60-2.867\sqrt\gamma}-o(1).
                                                                    \tag{11}
$$
This exceeds $\delta$ by a fixed positive quantity. A deletion costs at most one unit per occurrence in the numerator, giving the remaining multiplicity claim. For the simple exponent at $\delta=0$, use $4\cdot3200>(39\cdot2.867)^2$. More generally any positive lower bound $q_0$ for the original mean score in a fixed rectangle allows $g_4(q_0)$ in place of $\Delta_0$. For instance an intersection of density $\lambda$ gives $q_0=\lambda^3/(3\beta_B\rho_S)$ in the limit by keeping the three labels in that intersection.

### 6.1. A fixed number of classes

Let $A(b,s)$ be a zero-one relation constant on ordered pairs of parts of a partition of the labels into a bounded number of classes. Use $d=\mathbb E A(b,s)$ and $t=\mathbb E A(b,s)A(s,u)A(u,b)$ for independent uniform labels. If $d$ is bounded below, on the full list of triangles with $A(b,s)=1$ we have
$$
     q\ge t/(3d)-o(1),\qquad
     \mathbb E(1-w_\tau)Q_\tau+.60(1-p)+2.867\sqrt{p\theta}
                                     \ge g_4(q)-o(1).             \tag{12}
$$
The first bound uses (5) with the joint labels of a cycle. At any good matching their class distribution is the product distribution up to vanishing errors by the cut argument in §2. Keep the cycles passing all three tests, which are closed under rotation. For the second bound pass to a subsequence on which all class sizes divided by $n$ converge. Omit block pairs of vanishing mass. Apply (1) separately to the other block pairs, using the original weights restricted to each block pair. Their tip weights are no greater than the full marked tip weights, so the averaged logarithmic charge is at most the full charge. Apply Cauchy and convexity of $g_4$. If the full charge diverges and $p$ tends to zero, one can still use Cauchy directly on the retained blocks, since their total weighted mass is at most $p$. This proves (12) along every such subsequence.

Thus (3) and (11) hold with $\Delta_0=g_4(q_0)$ whenever $\liminf t/(3d)\ge q_0>0$. By [cycle surplus (1)](cycle-surplus.md) any $d\ge d_0>1/2$ suffices for a bounded number of classes, using $q_0=\max((2d_0-1)^2,3d_0-2)/(3d_0)$. A cut approximation of an arbitrary pair relation would not by itself control the charge or the number of retained occurrences at each tip.

### 6.2. A smaller price for deleted scores at quadratic configuration count

Suppose also $N=O(n^2)$. By [octahedron diamonds (6)](octahedron-diamonds.md), full tip multiplicity is $o(n)$ in triangle probability under $K_+=o(1)$. Hence [activation cap (1)](activation-cap.md) gives
$$
              \mathbb E (Q_\tau-7/9)_+=o(1).
$$
This transfers to each of the positive-density original lists above. Throughout (2), (3), (11) and their extensions in this section one may then replace $1.60$ by $.60+7/9=62/45$. In particular this also applies to the stronger unmarked estimate of [cycle bias §7](cycle-bias.md) with gap $.18838$, since that argument keeps the deleted score through the last step. Its deletion range becomes
$$
             0\le\delta<.18838\cdot45/62
$$
with exponent threshold $((.18838-(62/45)\delta)/(2.867(1-\delta)))^2$. The quadratic assumption here can be replaced by $m/v_*\to0$ in full occurrence probability. Sublinear multiplicity alone does not give that condition at general subcubic count.


## 7. A smaller charge for arbitrary occurrence deletion

This part does not need the marked projection to have small operator norm. We use both the key $a,b,s$ and the law of the *unrestricted* probe. Define
$$
     D_\tau=1-w_\tau,\quad e=\mathbb E D_\tau,\quad
     d_{bs}=\frac2n\sum_{x\in A_b} f(x,s)h(s,P_b x),\qquad
     r=\mathbb E D_\tau(1-d_{bs})/2.
$$
Here $D_\tau$ denotes omitted weight and is unrelated to $D_X^S$. For $0\le r\le e$ put $P(e,r)=e f_4(r/e)$, with $P(0,0)=0$. Negligible errors in this domain may be clipped. The following replacements hold in the second inequality of (1) and also in the unmarked bound of [cycle bias §7](cycle-bias.md) that keeps the deleted score:
$$
 \boxed{\quad
     .60e\quad\text{can be replaced by}\quad
     P(e,r)\ \le\ e f_4(1-e)+o(1)
           \quad\text{for a common label set and }e\le1/4 .
      \quad}                                                     \tag{13}
$$
The replacement by $P(e,r)$ itself holds for either rectangle and the whole range of $e$. It also passes to (12) by concavity of the perspective $P$. The rightmost bound uses symmetry of the label restriction.

### 7.1. Paying the omitted part only on a disagreement

In the original row law at $a$ let
$$
 e_a=\mathbb E[D_\tau\mid a],\qquad
 C_D(a,z)=\mathbb E[2\chi D_\tau 1_{\{f(x,s)\ne h(s,z)\}}\mid a,z],
                         \quad x=T_b z .
$$
Then in absolute integrated error for the additive terms,
$$
  \left|\mathbb E[2\chi D_\tau X_\tau(x)\mid a,z]\right|
       \le C_D(a,z)+o_{L^1}(1),\qquad
  C_D(a,z)\le e_a+o_{L^1}(1),\qquad
  \mathbb E_{a,z} C_D(a,z)=r+o(1).                                \tag{14}
$$
For the first inequality expand $2X=f+h+g(x,t)(f-h)$. At fixed $a,b$ the labels $s$ occur at most once and $D_\tau$ therefore gives a bounded function of $s$. Against any bounded test of $a,z$, both linear terms cost $o(n^2)$ per $a,b$ by the cuts of $f,h$ and the injection $z\mapsto x$ on activation. Apply the triangle count to normalize. The mixed term gives exactly the displayed majorant. The second inequality follows by dropping the indicator and using the cut of $H$ on the omitted $b$ weights at the row, as in §5. For the last equality the fresh integral per occurrence is $|A_b|/n-d_{bs}/2$, with $|A_b|/n=1/2+o(1)$ in occurrence mean absolute error. All assertions use the original denominator and allow $D_\tau$ to depend on the entire occurrence before probing.

Clip $C_D$ to $[0,e_a]$ and write $r_a$ for its clipped mean over $z$. In the original marked row marginal $\mathbb E r_a=r+o(1)$. On rows of size at least $\beta_B\rho_S n^2/16$ the untruncated profile is a bounded matrix product through the pair $(b,s)$. Its first factor is $n^2D_\tau$ divided by the row size on present keys, zero elsewhere. Its second is
$$
                 2H(b,z)1_{\{f(T_b z,s)\ne h(s,z)\}} .
$$
In particular this second factor is independent of $a$. The Hilbert–Schmidt net argument in §4 applies also on the probability space of the $n^2$ pairs. To include clipping use a finite mesh for $e_a$ too. This proves a common finite list at each fixed row tolerance.

In the proof of (10) bin also $r_a$ and use a second common profile for the clipped $C_D$. For bins with $e_a$ bounded below one may approximate $C_D/e_a$ directly, since the normalized first factor stays bounded. Hence (9) pays at most $e_a f_4(r_a/e_a)$ up to arbitrarily small error in the original row denominator. More explicitly, on a bin with $e^-\le e_a\le e^+$ and $r_a\le r^+$, a common normalized profile within $\zeta$ for each row costs at most
$$
       e^+ f_4\big(\min(1,r^+/e^-+\zeta)\big)
             + 2\zeta/\ell+o(1)
$$
before division by $p^-$. The approximation error includes the conditioning on the opposite sign branch. For $e_a$ below a small cutoff the old cost $.60e_a$ suffices up to an arbitrarily small additive error. Choose the cutoff and mesh before the posterior selection and the profile accuracy after fixing the probe cutoff, as in §5. Thus the same contradiction proves (10) with $.60(1-p_a)$ replaced by $P(e_a,r_a)$. For cycle bias (11) use the row bin for its $C_a$ and bound its first cost by the same maximum there. The second, omitted cost is still paid by (9) for the actual median profile. The transpose exchanges $f,h$ and permutes the activity set, preserving $d_{bs}$ exactly. Finally average in the original row law and use concavity of $P$ by Jensen with weights proportional to $e_a$. This proves the claimed replacement before the final relaxation in (13).

### 7.2. The two orders at the same pair

For a common set the label pair law has density $1+d_{bs}+o_{L^1}(1)$ relative to uniform pairs in the square, and $d_{bs}+d_{sb}=o_{L^1}(1)$ by [reverse words §5](../reverse-words.md). Thus for $1/2\le\lambda\le1$,
$$
 r-\lambda e
  \le \mathbb E_{b,s}(1+d_{bs})\big((1-d_{bs})/2-\lambda\big)_+
          +o(1)
  \le (1-\lambda)^2/4+o(1).
$$
Indeed clip to an exactly skew array in $[-1,1]$ in mean absolute error. At most one order contributes. With $u=|d_{bs}|$, the average of both terms is $(1-u)(1+u-2\lambda)_+/4$, maximized at $u=\lambda$. Take $\lambda=1-2e$ for $e\le1/4$ to get $r\le e(1-e)+o(1)$. No skew property of the **deleted** triangle law is required.

### 7.3. Thresholds

For the unmarked list put $A=.18838$. One may also take $A=\Delta_0$ for the marked square. With $c=1$ generally and $c=7/9$ under the extra condition in §6.2, we have
$$
       A\le e\big(c+f_4(1-e)\big)+2.867\sqrt{(1-e)\theta}+o(1),
                                \qquad e\le1/4 .                   \tag{15}
$$
For a prescribed deletion $0\le\delta<1/4$ such that $\delta(c+f_4(1-\delta))<A$, the remaining multiplicity conclusion holds for
$$
         0\le\gamma<
            \left(\frac{A-\delta(c+f_4(1-\delta))}{2.867(1-\delta)}
              \right)^2 .                                         \tag{16}
$$
Indeed cap the weights as in §6. A subsequence with negligible remaining mass beyond $T$ would have $e\le\delta+o(1)$ and $\theta\le(1-e)(\gamma+o(1))$. The expression $e(c+f_4(1-e))+2.867(1-e)\sqrt\gamma$ is increasing on $[0,\delta]$. Its derivative is at least $c-e-2.867\sqrt\gamma>0$ since $2.867\sqrt\gamma<A/(1-\delta)\le .18838/(3/4)$. Continuity contradicts (15) at the endpoint.

Examples in the unmarked case are
$$
 \begin{array}{c|c|c}
 c & \delta & \gamma\\ \hline
 1 & .12 & 1/8600000\\
 1 & .12056 & 1/36000000000\\
 7/9 & .14 & 1/2100000\\
 7/9 & .14132 & 1/96000000000
 \end{array}
$$
This does not reach arbitrary quarter deletion or provide a lower bound for the other centre sign.


## 8. Checks

[DATA] [Finite checks](check_label_cycles.py), seed 1157429, tested 91 partial Latin boards with 118,779 decompositions keeping all flip, transitive, cut and linear corrections. The endpoint load checks covered 36,855 pairs. There were 17,900 square, 22,294 disjoint and 24,858 overlapping marked rotations. The weighted deletion checks compared 10,486 omitted profiles and 808 integrated row identities. The arithmetic tests covered 5,692 median columns (1,917 ties), 800 thinned events, 2,000 cap calculations, 1,000 tangents, 5,151 order bounds, 12,100 perspective comparisons and the four strict margins in §7.3. These checks do not certify the limiting estimates or imply that a finite example satisfies their hypotheses.

