# Row deficits in the two opposite-probe estimates

[JOINT PROOF, provisional hand proof] This changes the estimate in [pooled charge §§3–4](pooled-charge.md). The inputs through its column inequality remain the same. In the last vertex estimate we use [Gini signs (5)](gini-signs.md) before its scalar reduction. The [round 3 comparison](../literature/round3/arbitrary-deletion.md) checks the older scalar parameters, with a stronger last row. The argument below uses different inequalities for the opposite-pair charge and for the vertex losses.

## 1. Statement

In the unmarked half regime, $N=o(n^3)$ and **occupied** $K_+^Y=o(1)$, use all $M_0=(1/8+o(1))n^3$ occurrences of the triangles with missing outer pairs as in [opposite charge §1](opposite-charge.md). Put $v_*=n/(1+N/n^2)$. After arbitrary deletion, including fractional deletion, of at most the indicated fraction of $M_0$, the surviving weight at tips with **remaining** multiplicity greater than $C_0 v_*^\gamma$ has positive lower limit in units of $M_0$, for each fixed $C_0>0$.

| $\gamma$ | pooled charge (7) | new deletion fraction | $10^6 z_0$ | $10^6 y$ | $10^6 g_0$ |
| --- | --- | --- | --- | --- | --- |
| $10^{-10}$ | .14096 | .14143 | 481608 | 742609 | 35894 |
| $10^{-6}$ | .13924 | .13967 | 482747 | 739397 | 36119 |
| $1/40000$ | .13226 | .13255 | 496575 | 748260 | 36325 |
| $1/10000$ | .12342 | .12354 | 527332 | 763741 | 35960 |
| $1/2500$ | .10489 | .10515 | 546138 | 772359 | 37820 |

The last comparison also improves the $.10510$ obtained by re-optimizing the previous estimates in round 3. No hypothesis on adjacent omissions or on the spectrum is used. This is a result about multiplicity, with no score threshold. A quarter deletion remains open.

## 2. Keep the two bounds on the same pair integral

Use the original occurrence denominator throughout. For a retention mask $R$ let $D=1-R$, $p=\mathbb E R$, $e=\mathbb E D$, $S_R=\mathbb E RQ$, $S_D=\mathbb E DQ$, $h_D=e-S_D$ and $\theta=\mathbb E R\log^+m_R/\log v_*$. Here $m_R$ denotes remaining tip multiplicity. For a row $a$, $\Pi_a$ is the symmetric measure of [partner probes §1](partner-probes.md) obtained from a forward retained occurrence and an opposite omitted one. Its two marginals have density $U(a,z)$ with respect to uniform $z$. We have $\mathbb E_{a,z} U=r_{RD}+o(1)$ in the notation of [opposite charge (1)](opposite-charge.md). Suppose $e\le e_0+o(1)$. For every row-dependent $0\le h\le1$,
$$
     \int h(z)h(z')\,d\Pi_a
           \le\min\{e_0,(\mathbb E_z h)^2\}+o(1) .                \tag{1}
$$
This holds uniformly in mean positive excess by the total mass in pooled charge (1) and the product estimate of partner probes (1).

Let $v\in[0,1]$ be the median deviation profile of pooled charge §2. Use $0<\alpha\le.10$, $0<g_0\le\min(\alpha,.04)$, and
$$
 u=(v-\alpha)_+,\quad b=.60-\alpha,\quad
 \delta_a=b-\mathbb E_z u,\quad
                 G(v)=(v-.60)^2-2(\alpha-v)_+ .
$$
For the actual profile let $m=\min(m_0,\alpha)$ with $m_0$ the pooled median allocation, and $h=(1-m/g_0)_+$. The **same** column inequality as in pooled charge (2) gives
$$
       .16\,\mathbb E_z h\le \mathbb E_z D_z^*+o(1)
                                  \le 2\delta_a+o(1).
$$
Here a posterior in a fixed row bin can be used on each original row in that bin. At each pair $m(z)+m(z')\ge g_0(1-h(z)h(z'))$. Consequently (1) gives
$$
  2\mathbb E_z m U(a,z)\ \ge\
       g_0\mathbb E_z U(a,z)-P(\delta_a)-o(1),\qquad
          P(x)=g_0\min(e_0,(x/.08)^2).                            \tag{2}
$$
This estimate retains the quadratic dependence for small deficits and the constant cap for large ones.

Set $\sigma=32/(4+y)^2-1$, $\beta=\sigma-\alpha\ge0$, $J=8y^2/(4+y)^2$, $0<y<1$. Use $G_0(a,z)=(D_a+D'_z)/2$ for the vertex profile from [joint profiles §1](joint-profiles.md), independent of the omission mask. Define the row maximum
$$
 P_a=\max_v\left\{\mathbb E_z u G_0(a,z)+P(\delta_a)\right\},
 \qquad 0\le v\le1,\quad \mathbb E v\le.60,\quad
               \mathbb E(v-.60)^2\le2(.60-\mathbb E v).
$$
These constraints imply $\mathbb E G(v)\le2\delta_a$ and hence $0\le\delta_a\le b$. The assertion of pooled charge (5) now reads
$$
 S_R\le \mathbb E_a P_a +\alpha r_R+\beta r_D-g_0 r_{RD}
                   +eJ+h_D+2.867\sqrt{p\theta}+o(1).              \tag{3}
$$
Indeed, the only change after its conditional allocation is replacing its (3) by (2) here. The original integrand is bounded by
$\alpha C_R+\beta C_D+uG_0+e_a(v-\sigma)_+-2mU$
there, with the opposite error charged to $h_D$. Keep the original hinge bound $J$ and apply (2) on return to the original row, before taking the maximum. Use $P_a$ among the precomputed row bin costs. The function $P$ is continuous with a fixed Lipschitz bound, so the restoration and profile rescaling errors vanish as before. No averaging of $P$ evaluated at a bin-averaged deficit is needed. The two orientations give (3) with the same terms outside the maximum.

## 3. The lower tail of the vertex price

Use $B=.2072$, $C=.2432$, $W=b+.20$, $\lambda=1-W$, $a_0=.6525\lambda$, $l=2a_0 C$ and $L_0(c)=a_0(c^2-.0485)$. Require
$$
       l\le b/6,\qquad b/6-l\le .26(W-b),\qquad
                         2a_0 C^2/B<b.
$$
With $t=0$ in [Gini signs (5)](gini-signs.md) these give the one-vertex bound
$$
  wD_i-(1-\lambda)\epsilon_i-L_0(c_i)
       \le wB-L_0(C)+K^+(w-b)_+^2+K^-(b-w)_+^2,\qquad
    K^+=\frac{25(W/6-l)^2}{4a_0},\quad K^-=\frac{a_0 C^2}{b^2}.   \tag{4}
$$
The errors vanish in mean positive excess. In detail the scalar $Z(W)$ there is zero, $K(b)\le0$, and both lower-tail coefficients coincide. This use only needs the pointwise price before applying any integrated reserve test.

Take a maximizing profile for every row in both orientations. Average over the two vertex classes and write $\delta_i=b-\mathbb E u_i$ for the own row deficit, $\bar u_i$ for the opposite column mean. Then
$$
 w_i=(b-\delta_i+\bar u_i)/2\in[0,W],\qquad
      \langle w_i\rangle=b-\langle\delta_i\rangle .
$$
This upper bound uses $\bar u_i\le1-\alpha$. The weighted term from $G_0$ averaged in (3) is exactly $\langle w_iD_i\rangle$ up to vanishing marginal errors. The key distinction is that the **own row** enters with its actual deficit, even in the lower tail. Thus
$$
     (w_i-b)_+^2\le(\bar u_i-b)_+^2/4,\qquad
     (b-w_i)_+^2\le(\delta_i^2+(b-\bar u_i)_+^2)/2 .
$$
If $2K^-b^2\le K^+(.36-2\alpha)$, we have
$$
 K^+(u-b)_+^2+2K^-(b-u)_+^2\le K^+ G(v).
$$
For $v\ge\alpha$ use $G(v)=(u-b)^2$ and $.36-2\alpha\le b^2$. Below $\alpha$ use $G(v)\ge .36-2\alpha$. Applying Jensen only to the opposite column terms gives
$$
 \left\langle K^+(w_i-b)_+^2+K^-(b-w_i)_+^2\right\rangle
         \le \frac{K^+}{2}\langle\delta_i\rangle
                       +\frac{K^-}{2}\langle\delta_i^2\rangle.    \tag{5}
$$
Both losses will be paid from the same deficit as (2).

## 4. One scalar inequality and the excess

Put $E_0=B-K^+/2$. Require $E_0\ge K^- b$ and choose
$$
       e_0=\min\left(1,
           \left(\frac{E_0}{g_0/.08+.08K^-/2}\right)^2\right).
$$
Then for $0\le x\le b$,
$$
                      P(x)\le E_0x-K^-x^2/2 .                    \tag{6}
$$
After division by $x>0$ this holds up to $.08\sqrt{e_0}$ by monotonicity and the definition of $e_0$. Above that point $P$ is constant and the right side is nondecreasing. Thus (5) plus the entire charge $\langle P(\delta_i)\rangle$ costs at most $B\langle\delta_i\rangle$. This is precisely the loss available in $B\langle w_i\rangle$ relative to $Bb$.

Now $\langle L_0(c_i)\rangle\le\lambda\langle\epsilon_i\rangle+o(1)$ by Gini signs §3, and $\mathbb E Q=1/3+\langle\epsilon_i\rangle+o(1)$ by [cycle bias §2](cycle-bias.md) in the occupied case. Average (3), use (4)–(6) and $S_D+h_D=e$. This gives pooled charge (6) with $A=1/3-Bb+L_0(C)$. For $0<z_0<1$ take
$$
 \alpha=(\sigma-g_0)(1-z_0)^2/2,\qquad
 M=\beta-\alpha-g_0>0,\qquad 2g_0\le z_0(\beta-\alpha).
$$
Apply [opposite charge (8)](opposite-charge.md) to obtain the same final expression, now with our larger allowed charge $g_0$. For $T=\lfloor C_0v_*^\gamma\rfloor$ cap each tip of original multiplicity $m$ by $R=\min(1,T/m)$. Then $e=M_0^{-1}\sum(m-T)_+$ and $\theta\le p(\gamma+o(1))$. Writing $b_0=2.867\sqrt\gamma$ and requiring a positive denominator gives
$$
 \boxed{\quad\liminf e\ge \min\left(e_0,
            \frac{A-\alpha/2-b_0}{1+M/(2-z_0)+J-b_0}\right).\quad} \tag{7}
$$
Indeed use (1)–(6) on a subsequence giving the lower limit if it is at most $e_0$. The other case is immediate. Deleting mass $x$ lowers the total excess by at most $x$. Even for fractional weights all remaining positive excess at the integer cap is supported on tips of remaining weight **above the integer cap**. For a real comparison with fractional survivors, run the proof with $2C_0$ when $\gamma>0$, so that eventually $\lfloor 2C_0v_*^\gamma\rfloor>C_0v_*^\gamma$. All five exponents are positive. This proves §1.

[DATA] [Numerical exploration](search_row_charge.py) used a fixed seed. [Exact verification](check_row_charge.py) computes every parameter from the six-digit entries, checks all conditions and gives strict margins above $10^{-7}$ in (7). It additionally checks 2,505 pointwise prices and 400 finite profile matrices. These computations certify the scalar part and test the averaging, with the cited asymptotic hand arguments still subject to independent review.

