# Symmetry and polarization for two label weights

[JOINT PROOF, provisional] Work in the half regime, $N=o(n^3)$ and $K_+=o(1)$ at output $Y$. This extends [occupied probes](occupied-probes.md). A signed estimate for a marked negative part has a quadratic loss in the proportion of omitted labels. A direct replacement of the marked row-symbol projection by its mean is unnecessary.

## 1. Two bilinear forms

For any uniformly bounded real label weights $A,B$ put
$$
 \begin{split}
 m^A_a(x)&=2\mathbb E_s A(s) F(a,s) f(x,s)g(x,P_s a),\\
 J_B\phi(a,z)&=2\mathbb E_b B(b) H(b,z) f(a,b)\phi(a,T_b z),\\
 U_X(A,B)(a,z)&=-J_Bm^A(a,z).
 \end{split}
$$
In this note $m^A$ is a bias. On the other input use $U_Z(A,B)$ defined by exchanging rows and symbols in all these definitions, and then restoring the original argument order $a,z$. Take $e=(a,d,z)$ uniform among actual cells. Then
$$
 \boxed{\quad U_X(A,B)=U_X(B,A)+o_{L^1(e)}(1),\qquad
       \mathbb E_e U_X(A,B)=\mathbb E_{a,x}m^A_a(x)m^B_a(x)+o(1).\quad} \tag{1}
$$
Both statements apply to $U_Z$ after transposition. The first is a statement at **occupied** probes. The errors are uniform at fixed weight bounds.

For a nonnegative $A$ of mean one, the corresponding $m^A$ is skew in mean absolute error, bounded by one in mean positive excess in absolute value, and $\mathbb E|m^A|\le1/2+o(1)$. For the skew relation expand $f(x,s)$, use the cut of $g$ on the weighted matching at fixed $a$, then apply the flip at $s$ on common rows. For the other statements use [diamond transfer §§3–4](diamond-transfer.md) with the weighted label law. Equivalently, for the last bound split $A$ into upper level sets and use marked tuple domination as in [marked medians §2](marked-medians.md) on the sets of density bounded below. Sets of density less than $\epsilon$ contribute $O(\epsilon)$ before the limit $\epsilon\downarrow0$. The bound on absolute values up to one follows directly by marked degree concentration at $a$.

The matrix $m^A$ has cut norm $o(1)$ also for signed $A$. At fixed $t=P_s a$ and against independent tests of $a,x$, substitute $a=T_s t$ to use the cut of $f(x,s)$. Consequently
$$
 \mathbb E_b B(b)H(b,z)m^A_a(T_b z)=o_{L^1(a,z)}(1).             \tag{2}
$$
Indeed at fixed $z$ the function of $x$ on the actual column is $B(M_z x)$, and the test in $a$ can take the sign of the sum. This also allows restriction to uniform actual probes. Expanding $2G(a,z)=1+g(a,z)$ when taking the actual-cell mean of $-J_Bm^A$, the term with 1 is negligible by the cut of $f$ at fixed $x=T_b z$. The signed term is $-\mathbb E_{a,x}m^A_a(x)m^B_x(a)$ by matching injectivity. Weighted skew gives the second part of (1). Skew for signed weights follows by linearity or by the same expansion.

### 1.1. Symmetry

At an occupied probe take the arms of [arm symmetry §1](../arm-symmetry.md), namely $(x,b)$ with $F(a,b)=1$ and $x=T_b z$ defined. Give each arm mass $4/n$. By (2) we may replace $f(a,b)$ in $-J_Bm^A$ by $2F(a,b)$, so
$$
 U_X(A,B)(a,z)= -\frac4n\sum_{(x,b)} B(b)m^A_a(x)+o_{L^1(e)}(1).
$$
In this expression we may replace $m^A_a(x)$ by
$$
             \frac4n\sum_{(y,s)} A(s) f(x,s)g(x,P_s a).          \tag{3}
$$
To justify the replacement, at fixed $a,x$ the difference is
$2\mathbb E_s A(s)F(a,s)h(s,z) f(x,s)g(x,P_s a)$.
Its absolute mean over $z$ is uniformly small by the cut of $h$. For each $a,x,z$ the outer arm label $b$ and actual probe label $d$ are both determined when defined. Thus this error suffices even after summing over the first arm. The arm comparison
$$
        f(x,s)g(x,P_s a)=f(y,b)g(y,P_b a)
$$
fails on $o(n^4)$ ordered pairs of arms by skew at $z$ and the occupied-centre comparison including its complement. Swapping the two arms now gives (1). Dependence of either label weight on both arms could invalidate (3).

### 1.2. Relation to the marked baseline

Under the original uniform triangle law of [occupied probes §1](occupied-probes.md), weight the triangle by $A(s)B(b)$ and let
$$
     \mathcal B_{A,B}(a,z)=
       \mathbb E[2\chi X_\tau(T_b z) A(s) B(b)\mid a,z].
$$
The conditioning uses the full row denominator. The signed expansion of [marked medians §2](marked-medians.md) gives
$$
   \mathcal B_{A,B}
        =\tfrac12(U_X(A,B)+U_Z(B,A))+o_{L^1(a,z)}(1).             \tag{4}
$$
In the first mixed term $A(s)$ belongs to $m^A$ and $B(b)$ belongs to the operator. Equation (2) handles the constant contribution after expanding $2(1-F(a,b))$. In the second mixed term the roles reverse because $b$ indexes the common-symbol bias and $s$ occurs in the operator. The two cut replacements and the linear terms allow both bounded weights since they are separate factors on the two axes. In particular (1) shows that the baseline changes by $o(1)$ in **actual-cell** absolute mean upon interchanging arbitrary bounded label weights. It also annihilates any bounded linear combination of antisymmetric products of bounded length there.

Use $A=B=\mathbf1_S/\rho$ for a set of density $\rho\ge\rho_0>0$. By the marked row sizes in marked medians §2, (4) then gives the conditional baseline $B_S$ normalized within the marked list, up to $o(1)$ in mean absolute error. All observations still use the full shadows.

## 2. A quadratic penalty for the negative part

Write $\delta=1-\rho$ and $r=\mathbf1_S/\rho-1$. Then
$$
  \boxed{\quad
     \mathbb E_e[-B_S(a,z)]_+ \le 1/16+2\delta^2+o(1).
     \quad}                                                       \tag{5}
$$
This has a larger intercept than the unmarked bound $(\sqrt2-1)/8$ but no linear term in $\delta$. A second estimate with the unmarked intercept is given below.

Work on one input. Write $m=m^1$, $m_S=m^{1+r}$, $\Delta=m^r$ and use the normalized $L^2(a,x)$ norm. We have
$$
       \mathbb E|\Delta|\le\delta+o(1),\qquad
                        \|\Delta\|^2\le2\delta^2+o(1).             \tag{6}
$$
Indeed $\Delta=\delta(m_S-m_{S^c})$ for nonempty complement. For a complement of positive lower density apply the absolute mean and second moment bounds from §1 on both sets. If $\delta\to0$, use the direct uniform bound $\|\Delta\|_\infty\le 4\delta$ from the definition. Subsequences cover both cases.

For the quadratic remainder,
$$
      \mathbb E_e|U_X(r,r)|\le 2\delta\,\mathbb E_{a,x}|\Delta_a(x)|
                                      +o(1)\le2\delta^2+o(1).    \tag{7}
$$
In fact the first upper bound before cut replacements is
$4\mathbb E_{a,x,b}F(x,b)G(a,P_b x)|r(b)|\,|\Delta_a(x)|+o(1)$.
At each $x$ use the cut of $g$ to replace $G$ by $1/2$, since $b\mapsto P_b x$ is injective there. Then use the cut of $f$ on $x,b$ and $\mathbb E|r|=2\delta$.

By (1) the linear terms in the expansion of $U_X(1+r,1+r)$ agree at actual probes. Thus
$$
 U_X(1+r,1+r)(e)=\langle u_e,2m_S(a,\cdot)-m(a,\cdot)\rangle
                         +U_X(r,r)(e)+o_{L^1(e)}(1),              \tag{8}
$$
where $u_e(x)=f(x,d)g(x,z)$. Indeed $U_X(A,1)=\langle u_e,m^A_a\rangle+o_{L^1(e)}(1)$ by the flip and cut in occupied probes §2, also for signed $A$. Crucially the unrestricted label is now in the operator.

Put $u=\|m\|$, $v=\|m_S\|$ and $d=\min(1/2,u)$. For any test $|\alpha(e)|\le1$, the mean squared norm over rows of the row average of $\alpha(e)u_e$ is bounded by the absolute Gram mean $D\le d+o(1)$ of occupied probes §3. Hence by (1), (7), (8) and Cauchy,
$$
 \begin{split}
  2\mathbb E_e[-U_X(1+r,1+r)]_+
   &\le \sqrt d\,\sqrt{2v^2-u^2+2\|\Delta\|^2}
                      -v^2+2\delta^2+o(1)\\
   &\le (d-u^2)/2+\|\Delta\|^2+2\delta^2+o(1)
    \le 1/8+4\delta^2+o(1).
 \end{split}
$$
The exact squared norm in the first line follows from $m_S=m+\Delta$. The second line uses $2xy\le x^2+y^2$ and $d-u^2\le1/4$. The conversion between the two row laws costs $o(1)$ as in occupied probes. Apply this also at the other input and use (4) to get (5).

Alternatively put $\eta=1/\sqrt2$ and use $2xy\le\eta x^2+y^2/\eta$ with $x=\sqrt d$. The upper bound for twice the negative part becomes
$$
 \tfrac12\eta d+(1/(2\eta)-1)u^2+
   (1/\eta-1)(v^2-u^2)+\|\Delta\|^2/\eta+2\delta^2+o(1).
$$
The first two terms together are maximized at $u=1/2$. Also $v^2-u^2\le2\delta+o(1)$ by (6) and $u,v\le1/\sqrt2+o(1)$. This gives the following interpolation, with $c_0=(\sqrt2-1)/8$,
$$
 \mathbb E_e[-B_S]_+\le \min\{1/16+2\delta^2,\ c_0+(\sqrt2-1)\delta+(1+\sqrt2)\delta^2\}+o(1).
                                                                    \tag{9}
$$
No estimate for a marked restriction of the fresh probe is needed.


## 3. A joint variance bound for the marked cuts

Keep both labels in $S$. Use $W=2G_S/\rho$ and a fixed $\lambda\in[0,1]$ such that $\|(W-\mathbf 1)/n\|_{\rm op}\le\lambda+o(1)$. By [marked medians (1)](marked-medians.md) we may always take $\lambda=(1-\rho_0)/\rho_0$ when $\rho\ge\rho_0\ge1/2$. Let $C(a,z)$ denote the nonnegative majorant in marked medians (4). Put
$$
     A_\lambda=(1+\lambda)^2/2,\qquad
                   B_\lambda=A_\lambda-\lambda^2 .
$$
For any weights $v(a,z)\in[0,1]$ of global first and second moments $m,h$,
$$
 \boxed{\quad
     \mathbb E C v\le\frac{A_\lambda}{4 B_\lambda}
            \left(m+\sqrt{m^2+B_\lambda(h-m^2)}\right)+o(1).
 \quad}                                                          \tag{10}
$$
This particular estimate can deteriorate when $\lambda$ is large. The separate estimate in marked medians remains available.

Indeed [marked medians (7)](marked-medians.md) applied to both input biases gives an upper bound by maximizing over two sign functions $\alpha(a),\beta(z)$. Use probability normalization for matrix actions. Write
$$
 b=\mathbb E\alpha,\quad d=\mathbb E\beta,\qquad
 t=W^\top\alpha,\quad u=W\beta,\quad
    Z(a,z)=1-\tfrac12(\alpha(a)t(z)+u(a)\beta(z)).
$$
The resulting bound is $\mathbb E vZ/2+o(1)$ for some such pair. The two sets of variables are independent under the outer product average. We have $\mathbb E Z=r+o(1)$ where $r=1-(b^2+d^2)/2$. The common mixed moment $\gamma=\langle\alpha,u\rangle=\langle\beta,t\rangle$ satisfies
$$
  |\gamma-bd|\le\lambda\sqrt{(1-b^2)(1-d^2)}+o(1)
$$
by centring both signs and using degree concentration. Consequently
$$
 \begin{split}
 \operatorname{Var}Z
   &=\tfrac14(\mathbb E t^2+\mathbb E u^2+2\gamma^2)-(1-r)^2+o(1)\\
   &\le\tfrac12(1-r+\lambda^2 r+(1-r+\lambda r)^2)-(1-r)^2+o(1)\\
   &=r(A_\lambda-B_\lambda r)+o(1).
 \end{split}
$$
The first line keeps the covariance between the two transported tests. Apply Cauchy with $v$ and maximize $mr+\sqrt{(h-m^2)r(A_\lambda-B_\lambda r)}$ on the larger interval $[0,A_\lambda/B_\lambda]$ to get (10).

## 4. Consequences for label squares

Assume $\rho\ge\rho_0$ and use the original shadows and the **marked** occurrence law of marked medians §1. With its definitions of $p,\theta$ we have for the following parameters
$$
 \boxed{\quad
     \mathbb E w_\tau Q_\tau\le c+.66(1-p)+2.967\sqrt{p\theta}+o(1).
 \quad}                                                         \tag{11}
$$
In the table a dash permits the unconditional choice of $\lambda$ above. The five auxiliary parameters are those of [asymmetric shifts §§2–3](asymmetric-shifts.md). The last column gives a valid exponent $1/d_*$ without deletion.
$$
\begin{array}{c|c|ccccc|c|r}
 \rho_0&\lambda&u_0&v_0&k&l&e& c& d_*\\ \hline
 .9092&-&.432&.204&.740&.852&.168&.303030&7000000000\\
 .9095&-&.43&.20&.74&.85&.167&.302985&280000000\\
 .91  &-&.43&.20&.74&.85&.167&.302910&50000000\\
 .92  &-&.44&.20&.73&.86&.166&.301420&325000\\
 .95  &-&.45&.21&.71&.88&.160&.297850&25000\\
 .975 &-&.46&.21&.70&.88&.150&.296090&10600\\
 .90  &.05&.45&.20&.75&.84&.150&.299805&235000000
\end{array}
$$

Here is the proof with the change in parameters made explicit. Determine positive $P,Q_0,T$ by
$$
 \begin{split}
 P(k+2u_0)+Q_0(2u_0-2v_0)&=1,\qquad Q_0(l+2v_0)=1+T,\\
 P(k-u_0^2-1)+Q_0(1-l-u_0^2+2v_0^2)&=-T .
 \end{split}
$$
Use the shift minimizing asymmetric shifts (4) and set
$$
 \begin{split}
 M_0&=Pk^2/2+Q_0(1-l+l^2/2+v_0^2),\\
 D_0&=\max\{(1+T)v_0,((2+T)u_0-T)/2\},\\
 J_0&=\max\{(2+T)^2/(2(P+Q_0)),(1+T)^2/Q_0\},\quad L_0=J_0/(4e),\\
 A_0&=L_0 M_0/(1-e),\quad B_0=(L_0-D_0)/(1-e).
 \end{split}
$$
The tangent calculation there now gives $h+B_0m\le A_0+o(1)$ and the absolute deviation bound $(1-T)M_0+T+o(1)\le .66+o(1)$. In each row maximize $\mathbb E_z C(a,z)v(z)$ subject to the same moment inequality without error and $v\in[0,1]$. For the resulting global moments use (10). Put
$$
 N_0=1/16+2(1-\rho_0)^2,\qquad
 d_0=4B_\lambda(c-TN_0)/A_\lambda.
$$
The [rational tests](check_marked_probes.py) check $0<T<1$, $A_0,B_0>0$, the absolute deviation bound and
$$
   d_0>1,\qquad
 d_0^2-B_\lambda A_0-
             (B_\lambda B_0-2d_0)^2/(4B_\lambda)>0 .
$$
Complete the square to get $m+\sqrt{m^2+B_\lambda(h-m^2)}\le d_0$. Thus the average of these row maxima plus $T$ times the mean actual negative cost in (5) is at most $c+o(1)$.

For the conditional argument use the bins in asymmetric shifts §4 with the marked occurrence law, the actual cost $\mathbb E_z(1+g(a,z))[-B_S(a,z)]_+$, and the marked maxima just defined. Also approximate the whole profile $C(a,\cdot)$ in each bin to the fixed accuracy chosen after the probe cutoff as in [marked medians §4](marked-medians.md). This uses the two products in its (4) and works for any global mask. The row sizes are $\rho^2 n^2/8+o_{L^1(a)}(n^2)$ and the density of retained outer triples is still proportional to $m_w$. The cutoff error from replacing each row profile by a common one of $L^1$ error at most $\zeta$ is at most $2\zeta/(p^-\ell)$ for lower mass endpoint $p^-$ and probe cutoff $\ell$. Each retained row has that bound before changing its posterior probability. The capped portion of the opposite branch is charged at the original marked baseline, before suppressing occurrences, so it uses (5) on the unrestricted probe. The suppression and entropy terms use only the absolute deviation bound, the original incidence keys and the uniform cuts, exactly as in asymmetric shifts §4. This proves (11).

Use $\mathbb E Q_\tau\ge\rho/3-o(1)$ by [cycle surplus (4)](cycle-surplus.md) on the full marked list. For every fixed $C_*>0$ and deletion fraction $\epsilon$ satisfying
$$
       \rho_0/3-c>1.66\epsilon,\qquad
         0\le\beta<
        \left(\frac{\rho_0/3-c-1.66\epsilon}{2.967(1-\epsilon)}\right)^2 ,
$$
a positive proportion of the retained list has **remaining** multiplicity greater than $C_* v_*^\beta$ by the same cap argument as asymmetric shifts §4. In particular this works on every label square with $\rho\ge.9092$ without an extra spectral assumption and with no deletion, uniformly in the choice of labels. The row for $.90$ requires the extra projection estimate. The sign and subcubic hypotheses are unchanged. This gives no missing-centre estimate or strict half gap.

## 5. Checks

[DATA] [Exact checks](check_marked_probes.py), seed 1157425. All seven parameter cases passed with the completion-of-square margin exceeding $16/10^6$ and strict exponent comparisons. The additional $.9092$ row was suggested by the coordinating session and checked here in thousandths. Its gap is $11/300000$ and its square margin exceeds $20/10^6$. At 7,991 occupied probes on 130 partial Latin boards the script checked the conversion to the arm sum with all errors retained, 172,686 ordered pairs of arms and 260 conversions of signed means. There were 66,998 arm disagreements and 14,523 nonzero arm sampling corrections. On 10,912 cut pairs of finite mixtures of a permutation and the constant matrix the covariance term was nonzero 4,816 times. No small error estimate is inferred on these boards. The limiting argument is a hand proof.

