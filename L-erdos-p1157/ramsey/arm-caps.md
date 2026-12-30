# An arm bound for arbitrary end-cell marks

[JOINT PROOF, provisional hand proof for audit] Work under the subcubic half hypotheses of [end cells](end-cells.md), including $K_+^Y=o(1)$. No restriction on the monochrome cycle probability, count $N/n^2$ or singular profile is imposed. The ingredients are the common column law of p1157 [arm symmetry §§1–3](../arm-symmetry.md), the two different tests of the same marked agreement in [end cells (5)](end-cells.md), and a change of scale in the median estimate. We retain both endpoint tilts.

## 1. Statement

Use the original occurrence denominator $M_0=(1/8+o(1))n^3$. Let $\psi:E\to[0,1]$ be arbitrary, $\rho=\mathbb E_E\psi$, and set
$$
 P_X=\psi(a,s,t),\qquad P_Z=\psi(r,s,c),\qquad P=(P_X+P_Z)/2
$$
on the occurrence $((a,s,t),(r,b,t),(r,s,c))$. As in end cells let $m_P$ be the sum of weights at each tip and $\mathcal E_T(P)=M_0^{-1}\sum_\omega(m_P(\omega)-T)_+$. For $T=\lfloor C_0v_*^\gamma\rfloor$, $v_*=n/(1+N/n^2)$, $C_0>0$ fixed and $0< b_0=2.867\sqrt\gamma<1.60$, we obtain
$$
 \boxed{\quad (1.60-b_0)\mathcal E_T(P)
   \ \ge\ \frac{\mathbb E P Q}{90}-b_0\rho-o(1)
   \ \ge\ \frac{\rho^3}{540}-b_0\rho-o(1).\quad}                  \tag{1}
$$
In particular for any $\rho\ge\rho_0>0$ one may take $\gamma=\rho_0^4/2500000$. This gives positive original excess within the occurrences meeting an arbitrary dense set of cells in at least one end, for an indicator mark. A power conclusion at either specified end separately is not asserted.

## 2. A finite refinement of the first profile

Write $j\in X$, $Y_j=\{y:F(j,y)=1\}$, $\mu$ uniform on $X$ and $\nu_j$ uniform on $Y_j$. Put
$$
 u_j(i,y)=f(i,y)g(i,P_yj),\quad d_j(i)=\int u_j(i,y)d\nu_j(y),\quad
 R_j=\int\psi_{jy}d\nu_j(y),\quad
 w_j(i)=\int\psi_{jy}u_j(i,y)d\nu_j(y)
$$
where $\psi_{jy}=\psi(j,y,P_yj)$. Empty rows give zeros. These conditional normalizations differ from the $2/n$ sums of end cells by $o(1)$ in mean, uniformly under the marks by degree concentration. The normalized $d$ agrees in absolute mean with the clipped skew version there. In particular $\mathbb E_j|\int d_jd\mu|=o(1)$.

For a fixed integer $k\ge1$ let $J_{j,k}$ be the maximum of
$$
      \sum_{\ell=1}^k\int |w_{j,\ell}(i)|d\mu(i),\qquad
      w_{j,\ell}(i)=\int\psi_{jy}\lambda_{j,\ell}(y)u_j(i,y)d\nu_j(y)
$$
over $\lambda_{j,\ell}\ge0$ summing to one at each column. The maximum exists by compactness, and a hard partition suffices by convexity. Define
$$
 c_{j,k}=J_{j,k}/R_j\text{ if }R_j>0,\quad c_{j,k}=0\text{ otherwise},\qquad
 S_{X,k}=\mathbb E_j J_{j,k},\qquad U_X=\mathbb E_{j,i}R_j|d_j(i)|.
$$
Thus $0\le c_{j,k}\le1$ and the original $W_X=\mathbb E_{j,i}|w_j(i)|$ is at most $S_{X,k}$. With $A_X,B_X$ as in end cells, for each fixed $k$,
$$
             A_X+B_X\ge\max(2U_X,S_{X,k})-o(1).                   \tag{2}
$$
Indeed $2U_X$ is the old sum. Apply the first and last estimates of end cells (5) to each mark $\psi\lambda_\ell$ defined simultaneously at all rows, with the maximizing choices. These cell marks sum back to $\psi$. For one such mark use $R,w$ for its row mass and signed mean. Its integrand in the sum is
$$
 (R+w)|d|+(1+d)|w|
     \ \ge\ |w|+R|d|-2(-d)_+(-w)_+
     \ \ge\ |w|+Rd .
$$
Here $|w|\le R$. The last summand has negligible integral after summing the pieces. This proves (2). We never apply a vanishing-error estimate simultaneously to $k$ growing with $n$.

## 3. The cap supplied by the refinement

The key limit is
$$
 \boxed{\quad
   \lim_{k\to\infty}\limsup_n
      \mathbb E_{j,i} R_j\big(|d_j(i)|-c_{j,k}\big)_+=0 .
 \quad}                                                          \tag{3}
$$
The same assertion applies at $Z$. Here is the full transfer argument.

First the positive endpoint satisfies
$$
     \lim_{\eta\downarrow0}\limsup_n\Pr_{j,i}(d_j(i)>1-\eta)=0.
                                                                    \tag{4}
$$
The proof of [angle Gram (7)](angle-gram.md) uses only the occupied sign. Specifically the transitive test yielding its (2) uses the occupied centre, and the counting in (4)–(5) there uses no further reversals. In (5) there take an even Lipschitz cutoff on $|C|$ near one. In the average over the input rows skew cancels the odd term in $(1-d)\phi(-d)$, up to $o(1)$ for each fixed cutoff. Thus a violation would give a positive proportion of same-row column pairs with absolute inner product tending to one along a subsequence. One largest projective ball at each row then captures a positive fraction of the cells at radii tending to zero, contradicting [product columns (1)](../product-columns.md) with $X$ as the label part. The latter uses just the half regime.

For fixed $\eta>0$ first restrict the left side of (3) to $d_j(i)\le 1-\eta$. If it is positive in the iterated limit, choose $k_l,n_l\to\infty$ and one row $j_l$ at each order with the restricted row integral bounded below by a fixed positive number. These rows can be taken among the typical rows of arm symmetry §§1–2, since the integrals are bounded and the exceptional set has vanishing proportion. In particular $R_{j_l}$ is bounded below. Pass to the aligned cut limit $u(x,y)$ there and write $v_y=u(\cdot,y)$ and $m(x)=\int u(x,y)d\nu(y)$. The functions $d_{j_l}$ converge in $L^1$ to $m$ on the aligned intervals.

By arm symmetry (4) the $v_y$ have common law under $\mu$ for almost every $y$. Set
$$
             s=\int|v_y|d\mu,\qquad L=\int v_y^2d\mu\le s .
$$
For clarity, the common law uses the distinguished limiting row $w_*$, since under the arm coupling at $y$, $v_y(x)$ agrees with $w_*$ on the other coordinate. This fixes the law multiplied by $1-t$, and total mass fixes its possible atom at one. By arm symmetry (5), on the lifted law the row mean is the negative of a column inner product and its row marginal is $(1-m)\mu$. Hence $|m|\le L\le s$ almost everywhere on $\{m<1\}$. This last assertion alone does not control rows with $m=1$.

We have $\liminf_l c_{j_l,k_l}\ge s$. To see this, approximate $\operatorname{sgn}u(x,y)$ in $L^1(\mu\nu)$ to accuracy $\zeta$ by a function
$\sum_{\ell\le q}a_\ell(x)1_{B_\ell}(y)$ of modulus at most one with $(B_\ell)$ a finite partition. For $k_l\ge q$ the integral against $u_{j_l}\psi_{j_l}$ is bounded above by $J_{j_l,k_l}$. If a column interval straddles the partition, split the mark in the corresponding proportions. Cut convergence replaces $u_{j_l}$ by $u$ at cost $o_l(1)$ for this fixed partition even with the varying factors $\psi_{j_l}(y)$, by the bounded product test. The resulting integral is at least $sR_{j_l}-\zeta$ by the common law. Divide by $R_{j_l}$ and let $\zeta\downarrow0$.

Consequently the restricted integral tends to zero. On $\{m<1\}$ use $L^1$ convergence and the preceding bounds. On $\{m=1\}$ the restriction costs at most $\|d_{j_l}-m\|_1/\eta$. This is a contradiction. Finally use (4) and let $\eta\downarrow0$ to prove (3). No measurable choice of a limit kernel indexed by all rows is needed.

## 4. Charging the second profile at the new scale

Write $F_s(u)=s f_4(u/s)$ for $0\le u\le s$, $f_4(x)=x(4-x)/(4+x)$, and extend by $F_s(u)=F_s(s)$ when $u\ge s$, including $F_0(u)=0$. This is jointly concave and nondecreasing in each variable, by the perspective of $f_4(\min(x,1))$ and $f_4(0)=0$.

Use temporarily a fixed $k$. With primes denoting the $Z$ orientation let
$$
 \delta_{Z,k}=\mathbb E_{t,z} R'_t(|d'_t(z)|-c'_{t,k})_+.
$$
For any additional weight $0\le V\le1$ and $p_X,\theta_X$ as in end cells §4 we get
$$
 \mathbb E P_XVQ\le
 \tfrac12\left(.60 W_X+F_{S_{Z,k}}(U_Z)+\delta_{Z,k}\right)
              +.60(\rho-p_X)+2.867\sqrt{p_X\theta_X}+o(1).
                                                                    \tag{5}
$$
In the second term of [end cells (8)](end-cells.md) replace $|d'_z(t)|$ by $|d'_t(z)|$ by skew. This costs $o(1)$ in the full mean against all the marks. At row $a$ the profile and a constant upper bound on its truncation are
$$
    C(a,z)=2\mathbb E_tG_\psi(a,t)|d'_t(z)|,\qquad
    B(a)=2\mathbb E_tG_\psi(a,t)c'_{t,k}.
$$
Here $G_\psi(a,t)=\psi(a,M_ta,t)$ at actual cells and zero elsewhere. Therefore
$$
 \mathbb E_a B(a)=S_{Z,k}+o(1),\quad
 \mathbb E_{a,z} C(a,z)=U_Z+o(1),\quad
 \mathbb E_{a,z}(C(a,z)-B(a))_+\le\delta_{Z,k}+o(1).
$$
All three follow by the column sums of $2G_\psi$ and degree concentration.

For precision about the posterior step, use the common finite row nets for $C$ in end cells §4, in original units. The kernel $|d'_t(z)|$ and the inputs $2G_\psi(a,t)$ are bounded. Bin also $B(a)$, the row mean $u(a)$ of $C$, and the row mean $l(a)$ of $(C-B)_+$. At fixed probability cutoff on a violating bin with retention bounded below, approximate $C$ by a common nonnegative profile $C_0$ to arbitrary fixed mean absolute accuracy. This costs the same error times at most twice the reciprocal cutoff and reciprocal lower retention after conditioning. Take the upper bin endpoint $B^+$. Against the median deviation $v(z)\in[0,1]$ in the selected law, [label cycles (9)](label-cycles.md) on $\min(C_0,B^+)/B^+$, with zero used when $B^+=0$, gives
$$
      \mathbb E_z C_0(z)v(z)
        \le F_{B^+}(\mathbb E_z C_0(z))+\mathbb E_z(C_0-B^+)_++o(1)
        \le F_{B^+}(u^+)+l^++O(\text{accuracy})+o(1).
$$
The second step uses the unit Lipschitz bound in $u$. This calculation does not divide the approximation error by a small $B^+$. The common profile, first cost, missing mass and charge are handled with the same retained channel as in end cells §4. In particular it is only the **upper bound** on the profile which changes, and its excess is paid before any posterior tilt by binning its row integral. Sending the fixed errors down gives the row bound with $F_{B(a)}(u(a))+l(a)$ in place of the old perspective. Concavity and the three means above prove (5).

## 5. Combining the estimates

Let $S_k=(S_{X,k}+S_{Z,k})/2$, and define $W,U,\delta_k$ likewise. Write $T_*=(A_X+B_X+A_Z+B_Z)/2=2\mathbb E PQ+o(1)$. For the common cap $V=\min(1,T/m_P)$, set to one on zero fibres, both $m_{P_JV}\le2T$ so $\theta_J\le p_J(\gamma+o(1))$. Average (5) with its transpose and pay for the missing scores as in end cells §5. This yields
$$
 (1.60-b_0)\mathcal E_T(P)\ge
   \tfrac12(T_*-.60W-F_{S_k}(U)-\delta_k)-b_0\rho-o(1).
$$
Now $W\le S_k\le T_*+o(1)$ and $U\le T_*/2+o(1)$ by (2). Thus
$$
 .60W+F_{S_k}(U)\le
          \left(\frac35+f_4(1/2)\right)T_*+o(1)
          =\frac{89}{90}T_*+o(1).
$$
This holds at each fixed $k$. Use (3) after taking the limit in $n$. The rotation bound $T_*\ge\rho^3/3-o(1)$ of end cells (6) finishes (1), and $2500000>540^2\cdot2.867^2$ proves the exponent comparison.

A direct consequence for occurrence deletion is the following. Write $y_v$ for the average of the two incoming omitted fractions in [common cuts §2](common-cuts.md), under an arbitrary fractional deletion $D$. Let $\xi=\mathcal E_T(1-D)$. Pointwise $P(1-D)\le 1-D$ and the original mean of $PD$ is $\mathbb E_v\psi(v)y_v+o(1)$. Hence for **every** cell mark,
$$
 (1.60-b_0)\big(\xi+\mathbb E_v\psi(v)y_v\big)
       \ge \mathbb E PQ/90-b_0\rho-o(1)
       \ge \rho^3/540-b_0\rho-o(1).                               \tag{6}
$$
Thus if $\xi=o(1)$ the bottom $\rho$ of the actual incoming proportions has mean at least $(\rho^2/540-b_0)/(1.60-b_0)-o(1)$ for any fixed $\rho>0$. There is no consecutiveness assumption here. This does not yet rule out a quarter deletion with all incoming proportions bounded away from zero.

## 6. A local version and checks

Let $q(v)$ be the mean of the two incoming conditional averages of $Q$ given the terminal cell $v$ in each orientation. The total variation errors in the two end laws are $o(1)$ and $Q$ is bounded, so $\mathbb E PQ=\mathbb E_v\psi(v)q(v)+o(1)$. Choose the positive set of the integrand below in (6). Then
$$
     \mathbb E_v\big(q(v)/90-b_0-(1.60-b_0)y_v\big)_+
                     \le (1.60-b_0)\xi+o(1).                     \tag{7}
$$
This prices the incoming omissions at their own cells. In particular putting $D=(1-T/m)_+$, the original tip cap, gives $\xi=0$ exactly. The inequality is in cell mean positive excess, not a simultaneous pointwise estimate on every cell. Uniformity over marks in (1) and (6) follows by choosing a contrary sequence.

[DATA] [Checks](check_arm_caps.py) give 300 finite binary translation laws, 900 marked refinements, 32,250 two-tilt inequalities, 500 perspective comparisons, 10,500 clipping tests, 10,201 final comparisons including 50 nonzero equalities, and 400 common-cap and omission checks. The binary translation laws are models of the limit identities, not partial Latin hosts. The tests do not establish cut convergence, the common law or the information estimates.
