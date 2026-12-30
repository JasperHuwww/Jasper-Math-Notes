# Two probe symbols from the same opposite occurrence

[JOINT PROOF, provisional hand proof] We work in the unmarked half regime of [opposite charge §§1–3](opposite-charge.md), with $N=o(n^3)$ and $K_+^Y=o(1)$. The estimate in §1 for the two endpoints uses just the half-regime shadow cuts and occurrence counts. In §2 we use both endpoints to charge a low conditional probability on the opposite sign branch. This changes the loss in the subcubic deletion bound. We use [Gini signs §§3–5](gini-signs.md) and [nested hinges §4](nested-hinges.md) for the other terms.

## 1. The endpoint measure

Use the original uniform law on the $M_0=(1/8+o(1))n^3$ loose triangles
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $P_b i=z$ for an actual cell and $T_b$ for the inverse. The letter $g$ denotes $2G-1$. Allow arbitrary weights $R_\tau\in[0,1]$ and $D_\tau=1-R_\tau$, with no restriction to tip masks. Pair $\tau$ with each triangle in the opposite order at the same labels,
$$
                   \omega=((k,b,u),(i,s,u),(i,b,w)).
$$
The two tests of $\tau$ supplied by $\omega$ have probe symbols $w=P_b i$ and $u=P_s i=P_b k$ respectively. Let $M_a$ be the original number of occurrences at input row $a$, and put
$$
 \Pi_a=\frac{2}{nM_a}\sum_{\tau\mid a}\sum_{\omega\ {\rm opposite}}
            R_\tau D_\omega(\delta_{(w,u)}+\delta_{(u,w)}).
$$
Empty rows give zero. Both marginals are $U(a,z)\,dz$ for uniform $dz$ on the full symbol set, with $U$ as in opposite charge (1) before clipping. Indeed the tests have types $10,01$ in that order. The type and $b,s,z$ recover $\omega$ uniquely. In particular $\mathbb E_a\|\Pi_a\|=r_{RD}+o(1)$ in the notation there.

For **every** $h:Z\to[0,1]$, including choices depending on the row, we have
$$
 \boxed{\quad \int h(z)h(z')\,d\Pi_a(z,z')\ \le\
                   \left(\mathbb E_z h(z)\right)^2+o(1).\quad}       \tag{1}
$$
This is uniform in $h$ in mean positive excess over $a$. It also holds with the two input parts exchanged. It is an upper bound on a subprobability up to negligible errors. No assertion about a product law after conditioning on a successful pair is needed.

**Proof.** Each ordered pair on the left is determined by $a,i,b,s$. Enlarge its domain to
$$
 F(i,b)F(i,s)(1-F(a,b))F(a,s)H(b,P_s a)=1
$$
and drop the weights. This keeps only one of the two symbol incidence tests at $b$. For fixed $a,i$ define
$$
 x_i=\mathbb E_b F(i,b)(1-F(a,b))h(P_b i),\quad
 y_i=\mathbb E_s F(i,s)F(a,s)h(P_s i).
$$
Here and throughout, a term requiring an undefined image is zero. In the average over $b,s$, replace $H(b,P_s a)$ by $1/2$ with uniform $o(1)$ error by the cut of $H$, using injectivity in $s$. Thus the enlarged sum divided by $n^3$ is at most
$$
       \tfrac12\mathbb E_i x_i y_i+o(1)
      \le \tfrac18\mathbb E_i (x_i+y_i)^2+o(1)
      = \tfrac1{32}(\mathbb E h)^2+o(1).
$$
For the last equality $x_i+y_i=\mathbb E_z G(i,z)h(z)$, which differs from $(\mathbb E h)/2$ by $o(1)$ in absolute row mean over $i$, uniformly in the chosen $h$. The normalization for the two endpoints is $4n^2/M_a=32+o(1)$ on typical rows by [hidden centres §2](hidden-centres.md). All other rows are harmless since the two tests together inject into at most $n$ probes per $\tau$, and $\|\Pi_a\|\le2$. This proves (1).

A separate sign observation helps identify the two endpoints. On $w,u$ let $L=g(a,z)$ and let $X$ be the selected baseline sign of opposite charge. By [tip costs §7](tip-costs.md),
$$
      X(w)=-L(u),\qquad X(u)=-g(i,c)
$$
outside the usual $o(n^4)$ angle errors. Thus the second prediction $X(u)=-L(w)$ fails only when $W_\tau(i)=-1$ up to these errors. The switch of opposite charge (1) pays this with omitted score loss. We use the two-symbol measure in (1) below without imposing a second prediction or charging the loss twice.

## 2. Sharing the cost of a rare branch

Use the posterior-bin setting of [median tilts §§2–4](median-tilts.md). The message will be denoted by $j$ here. For a fresh uniform symbol $z$ let $\nu=\mathbb E[L\mid j,z]$ under the light law, $\bar\nu_z=\mathbb E_j\nu$, and choose a median $\xi_z$. Let $s_0$ be the balanced top/bottom sign, with ties split. Set
$$
 V=|\nu-\xi_z|,\quad v(z)=\mathbb E_j V,\quad
 p_-=(1-s_0\nu)/2,\quad q=(1-|\nu|)/2 .
$$
We use $\mathbb E_z|\bar\nu_z|=o(1)$ and, for every event of mass $d$ in the joint message and probe law,
$\mathbb E1_{\rm event} q\ge d^2/(6+d)-o(1)$ by [hidden centres §3](hidden-centres.md). In particular this is a bound with both variables averaged.

Fix constants
$$
        \gamma_0=.013,\quad \eta_0=.125,\quad P_0=.00034,
                      \qquad \gamma_0\le\alpha\le.05 .
$$
Write $m_0(z)=\mathbb E_j\min(V,p_-)$ and $m(z)=\min(\alpha,m_0(z))$. The symbol $m$ in this section is a charge, independent of the tip multiplicity notation below. We claim the following for the actual median profile and any row measure from (1), with its uniform error:
$$
 \boxed{\quad 2\mathbb E_z m(z) U(a,z)
       \ge \gamma_0\mathbb E_z U(a,z)
          -\frac{\eta_0}{2}\mathbb E_z G_-(v)-P_0-o(1),
 \qquad G_-(v)=(.60-v)_+^2-2(\alpha-v)_+ .\quad}                  \tag{2}
$$

Use $h=(1-m/\gamma_0)_+$. At two endpoints $m(z)+m(z')\ge\gamma_0(1-h(z)h(z'))$. The marginals and (1) therefore reduce (2) to bounding $\gamma_0(\mathbb E h)^2$. Let $T=\{m_0<\gamma_0\}$, $t=\Pr(T)$, and
$$
     r(v)=\frac{(v-\gamma_0)_+}{1+v},\qquad
                   x=\mathbb E[r(v)\mid T]
$$
with $x=0$ at zero mass. The means on the two halves in each column are $\bar\nu_z\pm v$. Thus $|\xi_z|\le v+|\bar\nu_z|$ and $V\le 1+v+|\bar\nu_z|$. It follows that
$$
 v\le m_0+(1+v+|\bar\nu_z|)\Pr_j(p_-<V).
$$
On $T$ this gives $\Pr_j(p_-<V)\ge r(v)-|\bar\nu_z|$. On the corresponding joint event the cost inside $m_0$ equals $p_-\ge q$. Its mass is at least $tx-o(1)$. Consequently
$$
 \mathbb E h=t-\gamma_0^{-1}\mathbb E 1_T m_0
    \le t-\frac{t^2x^2}{\gamma_0(6+tx)}+o(1)
    \le \left(t-\frac{x^2t^2}{\gamma_0(6+x)}\right)_++o(1).        \tag{3}
$$
In this calculation the first equality uses $\alpha\ge\gamma_0$. No quantile assumption on the omitted score has been made.

Here is a short two-variable rational certificate for the remaining estimate. For $s$ in
$\{.40,.45,.50,.525,.55,.57,.58,.59,.60\}$ take the lines
$$
 A_s(x)=(.60-s)^2-
         2(.60-s)\frac{(1+s)^2}{1+\gamma_0}(x-r(s)),
                    \qquad A(x)=\max_s A_s(x).
$$
Then $G_-(v)\ge A(r(v))\ge0$. Indeed on $v\ge1/15$, $(.60-v)_+^2$ is convex as a function of $r(v)$ since $1+v\ge 2(.60-v)$, and these are its tangents. For $v\le1/15$, $G_-(v)\ge.26$ by $\alpha\le.05$, and all the intercepts are at most $.26$. Jensen on $T$ yields $\mathbb E G_-(v)\ge t A(x)$.

The [exact checker](check_partner_probes.py) verifies on $0\le x\le1/2$, $0\le t\le1$ that
$$
 \gamma_0\left(t-\frac{x^2t^2}{\gamma_0(6+x)}\right)_+^2
             -\frac{\eta_0}{2}tA(x)\ \le\ P_0 .                   \tag{4}
$$
For reproducibility, on a box $[l,r]\times[b,d]$ put $c=l^2/(\gamma_0(6+l))$. Bound the first term by $\gamma_0\max_{[b,d]}(t-ct^2)_+^2$ using the vertex clipped to the interval, or $d$ at $c=0$. Subtract at least $\eta_0 b A(r)/2$. If this does not suffice, bisect the first coordinate at even depth, the second at odd depth, starting at depth zero. All 314 leaves pass with maximum depth 17. This covers the closed domain. Equations (3) and (4) give (2).

## 3. Applying the estimate before maximizing over rows

Use the notation of [opposite charge §§1–3](opposite-charge.md) for all scores, losses, disagreements and label masses. In particular
$$
 \begin{split}
 &p=\mathbb E R,\quad e=1-p,\quad S_W=\mathbb E W_\tau Q_\tau
       \quad(W=R,D),\quad h_D=e-S_D,\qquad
       Q_\tau=2\mathbb E_x F(x,b)g(a,P_b x)g(x,c),\\
 &\theta=\mathbb E R\log^+m_R(a,b,c)/\log v_*,
                \qquad v_*=\frac{n}{1+N/n^2},
 \end{split}
$$
where $m_R$ sums the original weights at the same tip. All means in this display are over the original occurrences except for the uniform probe mean in $Q$. Use $r_R,r_D$ for the means of the two disagreement profiles $C_R,C_D$ up to negligible errors. Their definition in opposite charge §2 is in the original row law. Let $u=(v-\alpha)_+$ and $G_+(v)=(v-.60)_+^2$. Choose $0<y<1$, set
$$
 m_*=(4-y)/(4+y),\quad
 \delta=\eta_0(m_*-.60)^2/(2(1+\eta_0)),\quad
 \sigma=32/(4+y)^2-1-\delta,\qquad
 \beta=\sigma-\alpha\ge0,\quad h_*(y)=8y^2/(4+y)^2 .
$$
For each row let $P_a$ be the maximum of
$$
 \mathbb E_z\left[u G_0(a,z)+
             \frac{\eta_0}2\big(G_-(v)+e_a G_+(v)\big)\right]       \tag{5}
$$
over $0\le v\le1$ with $\mathbb E v\le.60$ and $\mathbb E(v-.60)^2\le2(.60-\mathbb E v)$. Here $G_0(a,z)=(D_a+D'_z)/2$ is the absolute input bias bound of [joint profiles §1](joint-profiles.md), $e_a=\mathbb E[D\mid a]$. Then
$$
 \boxed{\quad S_R\le \mathbb E_a P_a +\alpha r_R+\beta r_D
            -\gamma_0 r_{RD}+e h_*(y)+h_D+P_0
                       +2.867\sqrt{p\theta}+o(1).\quad}            \tag{6}
$$

To see this use the two bounds of opposite charge (2) on the opposite sign branch. In the shifted identity of [median tilts §4](median-tilts.md) use the second bound with coefficient
$$
   M(j,z)=\min(V,p_-)\min(1,\alpha/m_0(z)),
$$
zero at $m_0=0$, and the first with coefficient $V-M$. Thus $\mathbb E_j M=m(z)$, $M\le p_-$ and $0\le M\le V$. In particular the error $E(a,z)$ from the second bound is charged with coefficient at most one **before** the input tilt, as $M/p_-\le1$. In original occurrence units its total cost is at most $h_D+o(1)$ by opposite charge (1). The coefficient $M$ can depend on the probe and message, independent of the actual sample on the selected sign branch.

For the other terms, use the common row approximants of opposite charge for $C_R,C_D,U,G_0$ at the probability cutoff. For a common profile the cost with the original row normalization restored is bounded by the probe integral of
$$
 \begin{split}
  m C_R+(v-m)\min(C_R,G_0+C_D)-2mU
       &\le \alpha C_R+u(G_0+C_D)-2mU\\
       &\le \alpha C_R+\beta C_D+u G_0+
                        e_a(v-\sigma)_+-2mU .
 \end{split}
$$
Here $m\le\alpha$ and $0\le C_D\le e_a$ up to the negligible clipping error. The first line holds also for $v<\alpha$ by using only $C_R$ in the minimum. Use (2) for the integral of the last term. The row version of [nested hinges §4](nested-hinges.md) bounds $\mathbb E(v-\sigma)_+$ by $h_*(y)+\eta_0\mathbb E G_+(v)/2+o(1)$. This gives exactly (5) plus the scalar charges. The two parts of the square in (5) have disjoint support.

For clarity, these replacements give an upper estimate in row mean positive excess. With the terms on the right of (6) taken at a row, use the original integral of $E(a,z)$ in place of $h_D$, and $\sqrt{p_a\theta_a}$ for the entropy term. The right side is nonnegative up to clipping errors since $\alpha\ge\gamma_0$ and $U\le C_R$. On a violating bin of positive mass, $p_a$ is bounded below. Bin all row scalars, including $P_a$ and the error integral. Remove rows on which the uniform error of (1) is large, at vanishing cost. Refine by the common nets at any fixed opposite probability cutoff. The light posterior selection of [joint profiles §1](joint-profiles.md) preserves the terminal law at each row. Transfer the common profiles back to each row in the bin before applying (2), with cost tending to zero with the net precision at fixed cutoff. In particular (1) uses the **original** $\Pi_a$ at that row, with the function $h$ from the bin posterior. There is no conditional product estimate under a tilted pair law. Discarding $q$ below the cutoff changes the bounded proxy terms by a quantity tending to zero by [hidden centres (7)](hidden-centres.md). The complementary response term and the centring by $\xi_z$ are unchanged. The two constraints of (5) hold up to vanishing errors by [median tilts §2](median-tilts.md), and scaling toward zero by $1-o(1)$ enforces them exactly at a vanishing Lipschitz cost. This proves the claimed row estimate by the same order of limits as in joint profiles. Averaging uses the original row marginal, Cauchy on the entropy term and the switch on the error integral. This proves (6).

## 4. Original excess at a polynomial cap

Use [Gini signs §4](gini-signs.md) with $t=0$, $k=1$, and its vertex price tests with $\eta\ge\eta_0$. No old opposite allocation parameter $\rho$ is used. Write
$$
 C=.2432,\quad B=.2072,\quad b=.60-\alpha,\quad
 L_0(c)=.6525\lambda(c^2-.0485),\qquad A=1/3-Bb+L_0(C).
$$
Averaging (6) and its transpose, evaluate (5) at the two respective maximizing profiles. Their first terms together give $\langle w_i D_i\rangle$ as in [incident signs §4](incident-signs.md). By Gini signs (5) the cost remaining after paying the affine terms is at most $(B-\eta)\mathbb E(G_-+G_+)/2$. The new terms add at most $\eta_0\mathbb E(G_-+G_+)/2$, since $e_a\le1$. The sum is at most $B(b-\mathbb E u)$ by the two constraints of (5). More explicitly, $G_-+G_+=(v-.60)^2-2(\alpha-v)_+$, and $\mathbb E u=\mathbb E v-\alpha+\mathbb E(\alpha-v)_+$. The global $L_0$ charge is at most $\lambda\epsilon+o(1)$ with $\epsilon=\mathbb E Q-1/3+o(1)$ the monochrome excess, so the two maxima in average cost at most $Bb-L_0(C)+\epsilon+o(1)$, as in Gini signs. The means $r_R,r_D,r_{RD},h_D$ are the same in both orders up to vanishing errors.

Since $S_R+S_D=1/3+\epsilon+o(1)$ and $S_D+h_D=e$, this yields
$$
          e\ge A-\alpha r_R-\beta r_D+\gamma_0 r_{RD}
                -e h_*(y)-P_0-2.867\sqrt{p\theta}-o(1).             \tag{7}
$$
Take $0<z_0<1$, $\alpha=(\sigma-\gamma_0)(1-z_0)^2/2$ and $M=\beta-\alpha-\gamma_0>0$, with $2\gamma_0\le z_0(\beta-\alpha)$. Then [opposite charge (8)](opposite-charge.md) bounds $\alpha r_R+\beta r_D-\gamma_0 r_{RD}\le\alpha/2+M e/(2-z_0)+o(1)$. This step uses both orders of the label pair, with the actual reciprocal product of the omitted counts.

For any fixed $C_0>0$ take $T=\lfloor C_0 v_*^\gamma\rfloor$ and $R_\tau=\min(1,T/m_{\rm tip})$ at all tips, where $m_{\rm tip}$ is the original multiplicity. Then $\theta\le p(\gamma+o(1))$. With $b_0=2.867\sqrt\gamma$ the result is
$$
        \liminf e\ge
          \frac{A-\alpha/2-b_0-P_0}{1+M/(2-z_0)+h_*(y)-b_0}.      \tag{8}
$$
The denominators are positive for the following parameters. The right side strictly exceeds the listed fraction. Each deletion reduces the integer excess $\sum_{\rm tips}(m_{\rm tip}-T)_+=M_0 e$ by at most one. Hence after **any** deletion up to that fraction a positive fraction of the original occurrences survives with its **remaining** multiplicity strictly above $C_0 v_*^\gamma$.

| $\gamma$ | $10^5 z_0$ | $10^5 y$ | $10^5\lambda$ | guaranteed fraction |
| --- | --- | --- | --- | --- |
| $10^{-10}$ | 51000 | 75098 | 25359 | .13953 |
| $10^{-6}$ | 51625 | 75412 | 25196 | .13779 |
| $1/40000$ | 54078 | 76636 | 24582 | .13073 |
| $1/10000$ | 57215 | 78219 | 23853 | .12183 |
| $1/2500$ | 63528 | 81457 | 22574 | .10373 |

[DATA] The [checker](check_partner_probes.py) uses seed 1157521. It checks all five strict rational margins and the interval certificate in (4), 2,505 vertex price cases, 2,505 split costs, 1,200 finite median columns and 1,656 rooted tests with 1,032 ordered opposite pairs on 144 partial Latin boards. The finite board checks keep the cut error and the actual normalization. These do not certify the limiting arguments. No stronger quadratic or scored conclusion is claimed here. The occupied-centre assumption remains essential in the use of (6), and this does not prove a quarter-deletion tail.
