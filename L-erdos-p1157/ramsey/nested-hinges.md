# Two thresholds of the same median profile

[JOINT PROOF, provisional hand proof] We work in the unmarked half regime at $K_+^Y=o(1)$ and $N=o(n^3)$. We use the notation, occurrence law and tip cap of [Gini signs §§5–6](gini-signs.md). The argument below improves the joint score and multiplicity bound. It also recovers a small amount in the unscored comparison. The common input is a second moment **on each set of fresh probes**, before relaxing to separate upper bounds for two hinges.

## 1. Conditional second moment and a square

With the light message $u$, fresh symbol $z$, posterior sign mean $\nu$ and median $\xi_z$ of [median tilts §2](median-tilts.md), write $v(z)=\mathbb E_u|\nu-\xi_z|$. Let $S$ be any set of fresh symbols, $d=\Pr(S)$, $h=\mathbb E1_S v$ and $q=\mathbb E1_S v^2$. Then, uniformly,
$$
                     q+(d+h)^2/4\le d+o(1).                         \tag{1}
$$
In the proof of [label cycles (9)](label-cycles.md), take the top half of messages separately in each column of $S$, splitting ties. On that event the conditional column mean is $v(z)+\mathbb E_u\nu$. The second summand is negligible in $L^1(z)$ by the shadow cut and the unconditional atom cap. Apply the first activation bound in [hidden centres (6)](hidden-centres.md) and Jensen **within each column**. This gives $(d+h)^2/16\le(d-q)/4+o(1)$. In particular the set can be chosen from the profile itself. The same proof allows fractional thinning.

For fixed $r,m>0$ put
$$
      D=2m+r,\qquad a=(1-r+m^2)/D,\qquad J=r^2/D.
$$
It follows that
$$
       \mathbb E1_S(v-a)\le J-\mathbb E1_S(v-m)^2/D+o(1).           \tag{2}
$$
The exact difference after clearing denominators is
$d-q-(d+h)^2/4+((d+h)/2-r)^2$. No choice of a second posterior is needed. The special choice $m=(4-y)/(4+y)$, $r=2(1-m)$ gives $D=2$, $a=j(y)$, $J=h(y)$ in the notation of Gini signs. The free choice is useful below.

## 2. Two nested thresholds, allowing variable row mass

Let $B=.2072$ and $U_0=(1-B)/2$. Use (2) twice with $(r,m)$ and $(s,n_0)$, denoting the second set of coefficients by $D',a',J'$. Put
$$
     \Delta=\frac{B(n_0-m)^2}{BD'+U_0D},\qquad
     \alpha=a,\qquad \beta=a'-\Delta-a .
$$
Assume $\alpha\ge25/64$, $0\le\beta\le\alpha$, $\alpha+\beta<1$, $0<J'\le J$. For any row retention $p_0\in[0,1]$ set
$$
     X=\min(B,p_0),\qquad Y=\min(1-p_0,(p_0-B)_+).
$$
We claim
$$
    \boxed{\quad X\mathbb E(v-\alpha)_+
                  +Y\mathbb E(v-\alpha-\beta)_+\le XJ+YJ'+o(1).\quad}      \tag{3}
$$
Take $S=\{v>\alpha\}$ and $T=\{v>\alpha+\beta\}\subseteq S$. With weights $X,Y$, (2) on $S,T$ leaves an extra $Y\Delta\Pr(T)$ to pay due to the decrease in the second threshold. On $T$, for $Y>0$,
$$
   \frac X D (v-m)^2+\frac Y {D'}(v-n_0)^2
      \ge \frac{XY(n_0-m)^2}{XD'+YD}\ge Y\Delta .
$$
The last step uses $BY\le U_0 X$, since $X=B$ whenever $Y>0$ and $Y\le U_0$. This proves (3), including the cases of zero mass. The upper bound is concave in $p_0$, with slopes $J,J',-J'$ between $0,B,1-U_0,1$.

Use [joint profiles (4)](joint-profiles.md) with $p_0=p_a$ and costs $\alpha,\beta$. The replacement of the actual $G_0$ by $B$ has positive excess cost at most $(1-\alpha)(G_0-B)_+$ by the slope bound there. The global law pays this by the monochrome excess since [Gini signs (4)](gini-signs.md) gives $(1-\alpha)64/39\le1$. To apply (3) at the posterior step one may include the whole inequality in the profile constraints of joint profiles (2) for the row in question. In fact (3) is equivalent to its three nonzero breakpoint tests by piecewise affinity. They are simultaneous for the actual profile and have positive right sides. Scaling toward zero by $1-o(1)$ removes their vanishing errors. This justifies using a common profile even though different row bins can have different optimizers.

## 3. Scored cost with remaining multiplicity

Let $p$ be the original mean retention of the all-tip cap $R=\min(1,T/m_{\rm tip})$, with $T=\lfloor C_0 v_*^{10^{-6}}\rfloor$ and $C_0>0$ fixed. Set $e=1-p$ and $S_D=\mathbb E(1-R)Q$ with the original occurrence denominator. Choose $0\le l\le1$ with
$(\alpha-\beta)(1-l)^2\le4(\alpha+\beta)l$. Average (3) by concavity, use [joint profiles (8)](joint-profiles.md) and the score identity there. For any score threshold $k_0$ this gives
$$
 \begin{split}
 S_D-k_0 e\ge{}&1/3-\alpha/2+(\alpha-\beta)(1-l)e/2\\
   &-\min(B,p)J-\min(e,(p-B)_+)J'-.002867p-k_0e-o(1).
 \end{split}                                                       \tag{4}
$$
Take the minimum without the error at the four breakpoints in §2. Divide by $1-k_0$ generally or $7/9-k_0$ under $N=O(n^2)$. This is a lower bound on the lower limit of the scored cost fraction by [tip costs (4)](tip-costs.md) and the same upper score estimates as in Gini signs §6.

For every row below, even after arbitrary occurrence deletions up to the stated fraction, a positive fraction of the original list remains with **both** $Q>k_0$ and remaining tip multiplicity $> C_0 v_*^{10^{-6}}$ on those same occurrences. All comparisons are strict. The exact parameters in [the checker](check_nested_hinges.py) are listed as $(k_0,10^6r,10^6s,10^6m,10^6 n_0,10^8l)$ followed by $10^5$ times the two deletion fractions.

| $k_0$ | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- |
| $.01$ | $.08780$ | $.11321$ |
| $.05$ | $.07486$ | $.09771$ |
| $.10$ | $.05699$ | $.07568$ |
| $4/35$ | $.05152$ | $.06877$ |
| $.15$ | $.03703$ | $.05014$ |
| $.18$ | $.02347$ | $.03219$ |
| $.196$ | $.01552$ | $.02145$ |
| $.20$ | $.01345$ | $.01862$ |
| $.21$ | $.00813$ | $.01131$ |
| $.22$ | $.00259$ | $.00362$ |
| $.221$ | $.00202$ | $.00283$ |
| $.222$ | $.00145$ | $.00204$ |
| $.2227$ | $.00106$ | $.00148$ |
| $.223$ | $.00088$ | $.00124$ |
| $.224$ | $.00031$ | $.00044$ |
| $.2245$ | $.00002$ | $.00003$ |
| $.22453$ | $.00001$ | $.00001$ |

The factor $J'$ need not equal $J(\alpha+\beta)$ of joint profiles. Its use is tied to the first cost in (3). In particular dropping that term and keeping the improved second hinge would be invalid.


## 4. A one-sided use of the same square in the unscored price

In the small first price calculation of [Gini signs §§4–5](gini-signs.md) there is a residual coefficient $\eta\ge0$. Fix any $0<\eta_0\le\eta$. With $0<y<1$ put
$$
      m=(4-y)/(4+y),\quad
      \delta=\eta_0(m-.60)^2/(2(1+\eta_0)),\quad
      \sigma=j(y)-\delta .
$$
Choose $\alpha+\beta=\sigma$ with $\alpha\le.10$ and the remaining conditions there. We may use **$h(y)$ in place of $J(\sigma)$** in Gini signs (6).

In fact apply (2) with $r=2(1-m)$ on $\{v>\sigma\}$. The square has coefficient $1/2$. For all $v\in[0,1]$,
$$
      (v-m)^2/2+\eta_0(v-.60)_+^2/2\ge\delta .
$$
This follows by completing the square for $v\ge.60$, and $m\ge.60$ handles the rest. Thus
$$
      \mathbb E(v-\sigma)_+
         \le h(y)+\eta_0\mathbb E(v-.60)_+^2/2+o(1).
$$
Use this bound in the term with row multiplier $e_a\le1$ at the end of [opposite charge §3](opposite-charge.md), retaining the extra quadratic **inside** the profile objective. The row maxima can include $e_a\eta_0\,\mathbb E(v-.60)_+^2/2$ with the same two moment constraints. Bin $e_a$ with the other row parameters as in that proof. Enforcing the exact profile constraints by a vanishing rescaling costs $o(1)$ also on the new Lipschitz term. For $\rho=0$ make this change directly in joint profiles §3 with Gini signs §4 for the price.

Upon averaging, the extra term is paid by
$\eta((v-.60)^2-2(\alpha-v)_+)/2$ on $v\ge.60$, where the opposite term $2\rho v U$ alone pays $g_* U$ by $g_*\le1.20\rho$. Below $.60$ the extra term vanishes, so the whole original reserve remains available there. This partition avoids spending any part of the reserve twice. It preserves (6) with the stated change.

For the label pair comparison set $\alpha=(\sigma-g_*)(1-z)^2/2$, $\beta=\sigma-\alpha$. The identity for $(\beta-\alpha-g_*)/\alpha$ is unchanged. Use the same lower ratio as Gini signs §5 with these new prices and $h(y)$. The resulting improvements are below. Blank positions receive no new bound. The parameters in the checker are the reciprocal square root of the exponent, $10^5(z,y,t,\lambda,\rho,g_*,\eta_0)$ and $10^5$ times the guaranteed fraction.

| $\gamma$ | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- |
| $10^{-10}$ | $.13907$ | $.16518$ |
| $10^{-6}$ | $.13730$ | $.16312$ |
| $1/40000$ | $.13026$ | |

## 5. Checks and limitations

[DATA] [Checks](check_nested_hinges.py), seed 1157514, covered 250 arbitrary event identities, 25,602 square comparisons, 68 affine endpoints and 34 scored rational margins. The unscored refinement has 2,505 profile price tests, 1,505 one-sided reserve comparisons and five strict rational margins. These verify the arithmetic and sample the finite identities. They do not prove the posterior or asymptotic statements. These conclusions retain the occupied-centre assumption. The unrestricted quarter-deletion tail remains open.

