# Paying for the two opposite probes with a single activation test

[JOINT PROOF, provisional hand proof] The standing assumptions are the unmarked half regime, $N=o(n^3)$ and $K_+^Y=o(1)$ as in [partner probes](partner-probes.md). Use its occurrence law and notation. The improvements below are for arbitrary deletions with **unscored** remaining multiplicity. There is no spectral hypothesis. We use the pooled positive activation hinge suggested in [the literature handoff §1(b)](../literature/for-ramsey.md), deriving the needed inequality directly. Its role is to control the response at columns where a small conditional probability is expensive. The test only on the median half of each column loses this information.

## 1. Total mass on each input row

Take $0\le R_\tau\le1$, $D=1-R$, $p=\mathbb E R$, $e=\mathbb E D$, $S_D=\mathbb E DQ$, $h_D=e-S_D$. All means on occurrences use the original denominator $M_0=(1/8+o(1))n^3$. For the two-endpoint measure $\Pi_a$ of [partner probes §1](partner-probes.md), with both marginals $U(a,z)\,dz$ before clipping, we have
$$
      \|\Pi_a\|\le e+o(1),\qquad
      \int h(z)h(z')\,d\Pi_a\le\sqrt e\,\mathbb E_z h(z)+o(1)      \tag{1}
$$
in mean positive excess over rows. The last estimate is uniform over all $0\le h\le1$ depending on the row.

Indeed, let $L_{sb}$ be the total $D$ mass with labels in the order $s,b$. Each forward occurrence $\tau=((a,s,t),(r,b,t),(r,s,c))$ at $a$ is determined by $b,s$, with $F(a,s)=1,F(a,b)=0$. Drop the forward weight and all its remaining requirements. In the notation $M_a$ for the original row count,
$$
  \|\Pi_a\|\le\frac4{nM_a}\sum_{s,b}F(a,s)(1-F(a,b))L_{sb}.
$$
Here $L_{sb}\le n$ by the Latin keys. In this sum replace both row indicators successively by $1/2$ at cost $o(n^3)$ in absolute row mean. To see the first replacement, test by any row sign, freeze $b$ and use the cut of $F$ against the row sign times $1-F(a,b)$ and against $L_{sb}/n$ on $s$. For the second freeze $s$. Thus the sum is $eM_0/4+o_{L^1(a)}(n^3)$. Since $M_a/n^2\to1/8$ in row mean and $\|\Pi_a\|\le2$ by the probe injection, this gives the first assertion. Interpolate the bounds $e$ and $(\mathbb E h)^2$ of [partner probes (1)](partner-probes.md) by taking their minimum. The same proof works in the other orientation. The bound is on the **integral** of the profile at each typical row. We do not assert $U(a,z)\le e$ pointwise.

## 2. A column inequality

Use the light posterior of [median tilts §§2–4](median-tilts.md). The fresh symbol is $z$, the message is $j$, the posterior sign mean is $\nu\in[-1,1]$ and $\bar\nu_z=\mathbb E_j\nu$ has $\mathbb E_z|\bar\nu_z|=o(1)$. Choose the median $\xi_z$ and balanced halves with sign $s_0=\pm1$ as there, splitting ties. Put
$$
 V=|\nu-\xi_z|,\quad v=\mathbb E_j V,\quad
 p_-=(1-s_0\nu)/2,\quad m_0(z)=\mathbb E_j\min(V,p_-).
$$
For $0<\alpha\le .10$ let $u=(v-\alpha)_+$, $b=.60-\alpha$ and
$$
  H(x)=(1+x)(x-.20)_+,\quad
  D_z^*=2\mathbb E_j H(\nu)+.56-2\max(v,\alpha),\quad
  G(v)=(v-.60)^2-2(\alpha-v)_+ .
$$
The letter $D_z^*$ is distinct from an omitted occurrence weight or vertex bias. Then
$$
 \boxed{\quad \mathbb E_z D_z^*\le 2(b-\mathbb E_z u)+o(1),\qquad
 D_z^*\ge\max\{G(v),.16-4m_0(z)\}-O(|\bar\nu_z|).\quad}           \tag{2}
$$

For the first bound, put $\vartheta=(1+\nu)/2$, take the event $J=\{\nu>.20\}$ and set $a_0=\mathbb E1_J\vartheta$ in the joint law. By [hidden centres (6)](hidden-centres.md), $2\mathbb E1_J\vartheta(1-\vartheta)\ge a_0^2-o(1)$. Thus
$$
           \mathbb E H(\nu)\le1.6 a_0-2a_0^2+o(1)\le .32+o(1).
$$
The upper and lower halves at fixed $z$ have conditional means $\bar\nu_z+v$ and $\bar\nu_z-v$. On the upper half use $H(x)\ge(1+x)(x-.20)$ and Jensen, and on the lower half use $H(x)\ge0$. This gives the bound by $G(v)$, which is nonnegative. For $v\le\alpha$ it is at least $.36-2\alpha\ge.16$.

Here is the second pointwise bound for $v>\alpha$. Set $w=\max(.20,\xi_z)$ and denote the cost in a single message by $c=\min(V,p_-)$. On the upper half at $x=\nu$,
$$
   H(x)\ge 2x-.40-(1-x)(w-.20)-2c .
$$
Indeed $(1+x)(x-.20)=2x-.40-(1-x)(x-.20)$ and $(1-x)(x-w)\le2c$ by bounding it both by $2(x-\xi_z)$ and by $1-x$ when positive. On the lower half,
$$
                  H(x)\ge (1+x)(w-.20)-2c .
$$
If $w=.20$ this is immediate. Otherwise $w=\xi_z$, and the required subtraction is at most $(1+x)\min(w-.20,w-x)$, bounded both by $1+x$ and by $2(w-x)$. Add the conditional expectations on the two halves. The terms with $w-.20$ sum to $2\bar\nu_z(w-.20)$. The result is $2\mathbb E_jH(\nu)\ge2v-.40-4m_0-O(|\bar\nu_z|)$, proving (2).

## 3. Application before changing the row law

Suppose $e\le e_0+o(1)$ and choose constants
$$
  0<g_0\le\min(\alpha,.04),\quad 0<\eta\le B=.2072,\qquad
                        g_0\sqrt{e_0}\le .08\eta .
$$
Take $m=\min(m_0,\alpha)$, $h=(1-m/g_0)_+$. Then $D_z^*\ge .16 h-O(|\bar\nu_z|)$ by (2). In fact on $h>0$ we have $m=m_0$ and $.16/g_0\ge4$. For each pair, $m(z)+m(z')\ge g_0(1-h(z)h(z'))$. Apply (1), with the original row and original $\Pi_a$, to obtain
$$
  2\mathbb E_z m U(a,z)
        \ge g_0\mathbb E_z U(a,z)-\frac\eta2\mathbb E_z D_z^*-o(1)
        \ge g_0\mathbb E_z U(a,z)-\eta(b-\mathbb E_z u)-o(1).      \tag{3}
$$
The error from (1) is uniform in $h$ in mean positive excess. The posterior estimates in (2) hold in each fixed bin used in the proof of [partner probes (6)](partner-probes.md). This is why the row cap remains available for a posterior chosen after binning.

More precisely, take $\sigma=j(y)=32/(4+y)^2-1$, $\beta=\sigma-\alpha\ge0$, $J=8y^2/(4+y)^2$ for $0<y<1$. Use as row cost the maximum
$$
 P_a=\max_v\left\{\mathbb E_z u G_0(a,z)+\eta(b-\mathbb E_z u)\right\},
 \qquad G_0(a,z)=(D_a+D'_z)/2,                                   \tag{4}
$$
where $0\le v\le1$, $\mathbb E v\le.60$, $\mathbb E(v-.60)^2\le2(.60-\mathbb E v)$. The last two hold for the actual profile up to vanishing errors by the median activation test. In particular $\mathbb E u\le b$ follows by bounding $G(v)$ below by zero. The charge in (3) uses the **whole** activation deficit. Use the original upper hinge $\mathbb E(v-\sigma)_+\le J+o(1)$ from [joint profiles (3)](joint-profiles.md), without a shift of $\sigma$ or a second spending of the square.

Specifically allocate $M=\min(V,p_-)\min(1,\alpha/m_0)$ with zero value for $m_0=0$ before conditioning on the opposite sign. Its mean is $m$, and $M/p_-\le1$ on that branch. The two bounds of [opposite charge (2)](opposite-charge.md) therefore cost at most $h_D+o(1)$ for the integrated error by the opposite switch. The remaining integrand, with original row normalization restored, is bounded by
$$
  mC_R+(v-m)\min(C_R,G_0+C_D)-2mU
       \le \alpha C_R+\beta C_D+uG_0+e_a(v-\sigma)_+-2mU .
$$
Use (3) in place of partner probes (2). As in its §3, work on a violating row bin with retention bounded below, including (4) and the original integral of the opposite error among the binned scalars. At fixed lower probability cutoff, approximate the profiles $C_R,C_D,U,G_0$ jointly on the bin and return to the original row before (3). The probe law and label atoms, entropy and centring estimates are unchanged. Sending profile precision to zero first and then the cutoff to zero permits (2) in the joint light law, without an assertion of activation at a fixed column. Scaling the actual profile by $1-o(1)$ to enforce the two moment constraints changes (4) by $o(1)$. This gives, in the notation of partner probes §3,
$$
 S_R\le \mathbb E_a P_a +\alpha r_R+\beta r_D-g_0 r_{RD}
                +eJ+h_D+2.867\sqrt{p\theta}+o(1).                 \tag{5}
$$
There is no additive interval error. The same constants apply after transposition.

## 4. Scalar test and deletion fractions

Use the vertex price proof of [Gini signs §4](gini-signs.md) with $t=0$, $k=1$ through its inequality (5). Use the two maximizing profiles of (4), one for each orientation. We do not apply its subsequent opposite allocation with $\rho$. Write
$$
 C=.2432,\quad L_0(c)=.6525\lambda(c^2-.0485),\qquad A=1/3-Bb+L_0(C).
$$
Require the vertex tests there with available reserve at least $\eta$. The integrated price above the affine part is at most $(B-\eta)\mathbb E G(v)/2$ on average over the two profiles. This is at most $(B-\eta)(b-\mathbb E u)$, by the constraints in (4). The other term of (4) spends $\eta(b-\mathbb E u)$ exactly once. Adding $B\mathbb E u$ gives $Bb$. The averaged $L_0$ cost is at most $\lambda$ times the monochrome excess, so as in [partner probes §4](partner-probes.md) it is covered by that excess together with the vertex coefficient $1-\lambda$. Using $S_D+h_D=e$ therefore gives
$$
    e\ge A-\alpha r_R-\beta r_D+g_0r_{RD}
                    -eJ-2.867\sqrt{p\theta}-o(1).                 \tag{6}
$$
In particular (3) does not require adding any new constraints to the maximizing profiles. It has already been used for the **actual** posterior in obtaining (4)–(5).

Take $0<z_0<1$, $\alpha=(\sigma-g_0)(1-z_0)^2/2$, $M=\beta-\alpha-g_0>0$ with $2g_0\le z_0(\beta-\alpha)$. By [opposite charge (8)](opposite-charge.md), the three signed costs in (6) are bounded below by $-\alpha/2-Me/(2-z_0)-o(1)$. Fix $C_0>0$, set $T=\lfloor C_0 v_*^\gamma\rfloor$, $v_*=n/(1+N/n^2)$ and $R_\tau=\min(1,T/m_{\rm tip})$. Then $\theta=\mathbb E R_\tau\log^+ m_R/\log v_*\le p(\gamma+o(1))$. With $b_0=2.867\sqrt\gamma$ and positive denominator, the result is
$$
 \boxed{\quad \liminf e\ge\min\left(e_0,\
       \frac{A-\alpha/2-b_0}{1+M/(2-z_0)+J-b_0}\right).\quad}      \tag{7}
$$
Indeed on a subsequence realizing the lower limit, either it exceeds $e_0$ or the cap assumption of §3 holds. This is a cap on the original excess, not an assumed upper bound on the adversary's deletion.

| $\gamma$ | $10^5 z_0$ | $10^5 y$ | $10^5\lambda$ | $10^5 g_0$ | $10^5\eta$ | $10^5 e_0$ | previous | new fraction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $10^{-10}$ | 53505 | 76757 | 24305 | 2977 | 13975 | 14097 | .13953 | .14096 |
| $10^{-6}$ | 54027 | 77024 | 24165 | 3015 | 14067 | 13925 | .13779 | .13924 |
| $1/40000$ | 56167 | 78085 | 23619 | 3170 | 14414 | 13227 | .13073 | .13226 |
| $1/10000$ | 57256 | 78656 | 23345 | 3319 | 14580 | 12343 | .12183 | .12342 |
| $1/2500$ | 60403 | 78332 | 23208 | 2895 | 11725 | 10490 | .10373 | .10489 |

The right side of (7) strictly exceeds the last entry in its row. By [tip costs §1](tip-costs.md), $M_0 e$ is precisely $\sum_h(m_h-T)_+$ in this unscored case. Deleting any one occurrence lowers the excess by at most one. After arbitrary deletion up to the stated fraction, a positive fraction of the **original** list thus survives at tips with **remaining** multiplicity strictly above $C_0 v_*^\gamma$. Earlier quadratic and scored bounds are separate. No quarter-deletion tail, positivity of the missing sign, or strict half-density gap follows.

[DATA] [Exact checks](check_pooled_charge.py), seed 1157529, gave five strict margins above $10^{-6}$ with rational parameters. They include 2,505 vertex price tests, 6,642 upper and lower pointwise checks, 1,500 median columns, 1,210 row estimates and 482 ordered opposite pairs on 121 partial boards. The empty activation event uses a rational zero. The finite tests retain the row cut corrections. They do not prove the limiting cuts, posterior transfer or asymptotic statements.
