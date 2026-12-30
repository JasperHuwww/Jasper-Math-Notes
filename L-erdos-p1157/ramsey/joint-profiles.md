# Two disagreement profiles on the same conditional channel

[JOINT PROOF, provisional hand proof] We use [vertex signs](vertex-signs.md) on the full unmarked list, with $N=o(n^3)$ and $K_+=o(1)$ in the half regime. All scores, tips, multiplicities and initial normalizations are as there. This gives another improvement of the scored and unscored bounds. The point is to take a minimum **before** bounding the posterior charge.

## 1. The common profile

For any $0\le w_\tau\le1$ let $R=w_\tau$, $D=1-w_\tau$, $p=\mathbb E R$, $e=\mathbb E D$, $S_R=\mathbb E RQ$, $S_D=\mathbb E DQ$ and $\theta=\mathbb E R\log^+m_w/\log v_*$. Put
$$
     r_W=\mathbb E W(1-d^Y_{bs})/2\qquad (W=R,D).
$$
A subscript $a$ on a probability or score sum uses the original row conditional law. For $z$ fresh uniform put $\chi=H(b,z)$, $x=T_b z$ on activation, and
$$
 C_W(a,z)=\mathbb E_{\tau\mid a} 2\chi W 1_{\{f(x,s)\ne h(s,z)\}},
 \qquad G_0(a,z)=(D_a+D'_z)/2.
$$
Here $D_a,D'_z$ are the absolute bias row means of [vertex signs §2](vertex-signs.md), unrelated to the omitted weight $D$. Clip the two profiles to $[0,p_a],[0,e_a]$ respectively. By [label cycles (14)](label-cycles.md) the errors are negligible in integrated absolute value, and $\mathbb E C_W=r_W+o(1)$ with either original or uniform row marginal. The profiles are formed before conditioning on retention.

At the fresh probe let $B_W$ be the original-row baseline of [square baselines §2](square-baselines.md) with weight $W$. Write $L=g(a,z)$ and $Y=2\chi g(x,c)$. The sign comparison gives
$$
  L\,\mathbb E_{\tau\mid a} RY \ \ge B_R\ \ge
          -\min\{ C_R,G_0+C_D\}
$$
up to negligible integrated negative excess. Indeed $|B_W|\le C_W$ by the two linear cuts of label cycles §7.1, and $B_R=B_1-B_D$ with $|B_1|\le G_0$ up to the errors of [hidden centres (3)](hidden-centres.md). Consequently we may use the single function
$$
                       U(a,z)=\min(C_R,G_0+C_D).                  \tag{1}
$$
Both $C_R,C_D$ have common finite row nets at any fixed $L^1(z)$ precision by label cycles §7.1. The factorization uses the original row denominator and the key $(a,b,s)$, with the second factor indexed by $(b,s),z$ independent of $a$. Restrict to rows having original size at least $n^2/16$, losing a vanishing fraction. The profile $G_0$ only requires a mesh in $D_a$. Thus (1) has the same net property.

For any family $\mathcal V$ containing the median profiles below up to a uniform $o(1)$ rescaling, put
$$
          C_a^*=\sup_{v\in\mathcal V}\mathbb E_z v(z) U(a,z).
$$
We will use closed constraints on $0\le v\le1$. Then
$$
                 S_R\le \mathbb E_a C_a^*
                              +2.867\sqrt{p\theta}+o(1).          \tag{2}
$$
The following specifies the use of the previous tilt proof. As in [label cycles §5](label-cycles.md), prove the row bound in mean positive excess with $\sqrt{p_a\theta_a}$ before averaging. A bin of violators by a fixed margin has $p_a$ bounded away from zero since $S_{R,a}\le2p_a$. Bin $p_a,\theta_a/p_a,C_a^*$ with sufficiently small mesh. At a fixed probability cutoff $\ell$ on the opposite sign branch refine by the row net for $U$ to precision $\zeta$ and take a bin of positive mass. With the original weights restricted to this bin, the row atoms and conditional label atoms are $O(1/n)$, and the relative entropy bound is $\Theta\log v_*+O(1)$ with $\Theta$ the upper endpoint for $\theta_a/p_a$. These use the key and weighted tip bounds of label cycles §5. Its light posterior selection leaves the conditional channel at each row unchanged and has bounded density at fixed parameters. Apply [median tilts §§2–4](median-tilts.md) to that law. The opposite branch cost uses $U(a,z)/p_a$ from (1). Replacing $U$ by its common profile costs at most $2\zeta/(\ell p^-)$ with $p^-$ the lower retention endpoint. The resulting weighted integral with the actual median profile $v(z)=\mathbb E_u|\nu(u,z)-\xi_z|$ costs at most $(\sup_{\rm bin} C_a^*+\zeta+o(1))/p^-$. The complementary tilt, centring by $\xi_z$ and discarded probes are unchanged. Sending parameters to their limits in the same order gives the row bound and hence (2) by Cauchy. In particular $C_R$ and $C_D$ here see the **same** probe weights. No optimizer on the deleted sublist is needed.

## 2. A finite price inequality

Define
$$
     J(t)=\max_{0\le u\le1}(f_4(u)-tu),\quad
     j(u)=f_4'(u)=32/(4+u)^2-1,\qquad h(u)=f_4(u)-u j(u).
$$
For $t=j(u)$ we have $J(t)=h(u)$. Every median profile satisfies
$$
                   \mathbb E_z (v(z)-t)_+\le J(t)+o(1)            \tag{3}
$$
by [label cycles (9)](label-cycles.md) on $\{v>t\}$. This holds jointly for any fixed finite list of prices. We may include (3) without the error in the definition of $\mathcal V$ whenever $0\le t<1$, since $J(t)>0$ and scaling towards zero reduces the positive part at least proportionally. We may include [vertex signs (5)](vertex-signs.md) at the same time.

For $0\le X\le p_0$, $0\le Y_0\le 1-p_0$, $0\le G,v\le1$, prices $\alpha,\beta\ge0$, and $t=(v-\alpha)_+$, $t'=(v-\alpha-\beta)_+$, we have
$$
 \begin{split}
 v\min(X,G+Y_0)-\alpha X-\beta Y_0
    &\le H(G,p_0;v)\\
    &:=\min(G,p_0)t+\min(1-p_0,(p_0-G)_+)t'.
 \end{split}                                                     \tag{4}
$$
Indeed, for a target $s\le\min(X,G+Y_0)$ the two costs at $s=\min(X,G+Y_0)$ are at least $\alpha s+\beta(s-G)_+$. Maximize the resulting piecewise linear expression, paying $t$ on the first segment and $t'$ on the second. In particular $H$ is nondecreasing in $G$ with slope at most $1-\alpha$ for $0\le\alpha\le1$. We apply this with $X=C_R$, $Y_0=C_D$, $G=G_0$ and $p_0=p_a$.

## 3. Small first price

For $0\le\alpha\le .18$, $\beta\ge0$, $\alpha+\beta<1$, we claim
$$
 \boxed{\quad S_D\ge
    1/3-D_*(.60-\alpha) -\alpha r_R-\beta r_D
                - e J(\alpha+\beta)-2.867\sqrt{p\theta}-o(1).\quad} \tag{5}
$$
Indeed $H\le G_0 t+e_a t'$. Use (3) for the second term. For the first use the two separate maximizers from (2) and its transpose, retaining the two profiles $t_X,t_Z$ in the cost for $G_0$. Each satisfies
$$
       \mathbb E (t-.60)_+^2\le 2(.60-\alpha-\mathbb E t).         \tag{6}
$$
To see this use $\mathbb E(v-.60)^2\le2(.60-\mathbb E v)$, and on $v<\alpha$ subtract at least $2(\alpha-v)$ since $(.60-v)^2-2(\alpha-v)=v^2+.8v+.36-2\alpha\ge0$. This also proves $\mathbb E t\le.60-\alpha$.

In the notation of [vertex signs §4](vertex-signs.md) use the row and transposed column averages of $t$ for the vertex price $w_i$. It is at most $.8$ and has mean $\bar t$. By (6), the analogue of (7) there gives $\langle(w_i-.60)_+^2\rangle\le(.60-\alpha-\bar t)/2$. The scalar inequality in that note yields
$$
   \langle w_i D_i-\epsilon_i\rangle
       \le D_*\bar t+(.60-\alpha-\bar t)/8\le D_*(.60-\alpha)+o(1)
$$
up to vanishing errors throughout. Subtract the averaged version of (2) from $1/3+\langle\epsilon_i\rangle+o(1)$ to obtain (5). The prices multiply the same $r_R,r_D$ after transposition by the matching bijection.


## 4. Larger first price

Assume $.35\le\alpha<1$, $0\le\beta<1-\alpha$. Put $B=.210852>D_*$ and define the concave function
$$
     F(p)=\min\left\{pJ(\alpha),\
               B J(\alpha)+\min(1-p,p-B)J(\alpha+\beta)\right\}.
$$
Equivalently this is $\min(p,B)J(\alpha)+\min(1-p,(p-B)_+)J(\alpha+\beta)$. We obtain
$$
 \boxed{\quad S_D\ge 1/3-\alpha r_R-\beta r_D-F(p)
                                       -2.867\sqrt{p\theta}-o(1).\quad} \tag{7}
$$
In fact the tangent inequality $c_i\le c_*+(c_i^2-c_*^2)/(2c_*)$ in [vertex signs (2)](vertex-signs.md) gives
$$
       D_i-D_*\le
       \frac{1+7/(72c_*)}{1-1/(36c_*)}\epsilon_i
                                     \le 1.53\epsilon_i
$$
in mean positive excess. Thus in uniform product measure
$\mathbb E(G_0-B)_+\le1.53\langle\epsilon_i\rangle+o(1)$. By (4), replacing $G_0$ by $B$ in the upper bound costs at most $(1-\alpha)(G_0-B)_+$, uniformly over profiles. Use (3) at both prices and concavity of $F$ to bound the original mean of the remaining term by $F(p)+o(1)$. The extra price $1.53(1-\alpha)\le .9945$ on the vertex excess is absorbed by the same excess in the original mean score. This proves (7) using even one orientation for the posterior. All profile errors were paid before any posterior tilt or in a fixed positive-mass bin.

## 5. The two orders in the label pair

Use the full sampling law of [tip costs §4.2](tip-costs.md). In uniform ordered label pairs write $d=d^Y_{bs}$ clipped and made exactly skew as there, $\ell=(1+d)\mathbb E[D\mid b,s]$, $V=\mathbb E d^2$ and $u=\mathbb E \ell d$. Up to vanishing errors,
$$
  \mathbb E\ell=e,\qquad 0\le\ell\le1+d,\qquad
  2r_D=e-u,\qquad 2(r_D+r_R)=1-V .
$$
For $\alpha\ge\beta$ take $0\le s\le1$ with
$$
           (\alpha-\beta)(1-s)^2\le4(\alpha+\beta)s .
$$
Then
$$
          \alpha r_R+\beta r_D
                \le \alpha/2-(\alpha-\beta)(1-s)e/2+o(1).        \tag{8}
$$
In fact $(\alpha-\beta)(u-se)\le\alpha V$. At $v=|d|$ the paired upper bound on the contribution to $u-se$ is $(1+v)(v-s)_+/2$, since at most one order can have positive coefficient. For $v>s$ the desired inequality follows from
$$
    (\alpha+\beta)v^2-(\alpha-\beta)(1-s)v+(\alpha-\beta)s\ge0
$$
by the discriminant condition. This uses the skew of the unrestricted pair tilt, with no restriction on the two conditional deletion probabilities.

For $\beta>\alpha>0$ use [tip costs (18)](tip-costs.md), in the form
$$
        \alpha r_R+\beta r_D
               \le\alpha/2+(\beta-\alpha)e/(2-z)+o(1),
        \qquad \beta/\alpha=1+2z(2-z)/(1-z)^2,\quad 0<z<1.         \tag{9}
$$
To preserve the intercept $\alpha/2$ use the paired test
$(1-v)(1+v-2/(2-z))_+/4\le (1-z)^2v^2/(4z(2-z))$
of tip costs §5 directly.


## 6. Consequences and exact arithmetic

Use the all-tip cap of [vertex signs §5](vertex-signs.md) with $T=\lfloor C v_*^\gamma\rfloor$ at fixed $C>0$. Put $b_0=2.867\sqrt\gamma$. Then $2.867\sqrt{p\theta}\le b_0p+o(1)$. Again let $u_0=1$ generally and $u_0=7/9$ under the extra condition $N=O(n^2)$ of [label cycles §6.2](label-cycles.md). Each entry in the tables is a deletion fraction of the full unmarked list. After every such deletion a positive original fraction survives with **remaining** multiplicity greater than $T$ and, for the second table, with score above the indicated threshold on those same occurrences.

### 6.1. No score threshold

Set $\alpha=j(y)(1-z)^2/2$ and $\beta=j(y)-\alpha$ in (5) and (9). Using $S_D\le u_0 e+o(1)$ gives
$$
     \liminf e\ \ge\
       \frac{1/3-B(.60-\alpha)-\alpha/2-b_0}
            {u_0+(\beta-\alpha)/(2-z)+h(y)-b_0}.
$$
The choices below have positive divisors and the right side is strictly larger than the listed fraction. Each parameter pair is $(1000z,1000y)$.

| $\gamma$ | parameters | $N=o(n^3)$ | parameters | $N=O(n^2)$ |
| --- | --- | --- | --- | --- |
| $1/10^{10}$ | $531,765$ | $.13612$ | $441,722$ | $.16178$ |
| $1/10^6$ | $535,769$ | $.13439$ | $448,725$ | $.15972$ |
| $1/40000$ | $559,779$ | $.12739$ | $478,738$ | $.15136$ |
| $1/10000$ | $590,794$ | $.11855$ | $514,756$ | $.14083$ |

### 6.2. Simultaneous score threshold and multiplicity

Set $\gamma=1/10^6$, $\alpha=j(x)$, $\beta=j(y)-\alpha$ in (7) and (8). Then
$$
 S_D-ke\ge
    1/3-\alpha/2+(\alpha-\beta)(1-s)e/2
                -F(1-e)-b_0(1-e)-ke-o(1).
$$
The expression is piecewise affine in $e$. Evaluate its minimum $L$ without the error at the four points $0,(1-B)/2,1-B,1$. Use $S_D-ke\le(u_0-k)C_T/M_0+o(1)$ and [tip costs (1)](tip-costs.md). The entries below are strictly smaller than $L/(u_0-k)$ with $(1000x,1000y,10^6s)$ as displayed.

| $k$ | parameters | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- | --- |
| $1/100$ | $776,434,62375$ | $.08523$ | $.10991$ |
| $1/20$ | $746,424,70227$ | $.07232$ | $.09441$ |
| $1/10$ | $746,424,70227$ | $.05442$ | $.07226$ |
| $4/35$ | $746,424,70227$ | $.04893$ | $.06532$ |
| $3/20$ | $746,424,70227$ | $.03441$ | $.04659$ |
| $9/50$ | $737,429,74850$ | $.02121$ | $.02910$ |
| $49/250$ | $723,443,83811$ | $.01357$ | $.01875$ |
| $1/5$ | $720,447,86018$ | $.01157$ | $.01603$ |
| $21/100$ | $709,454,91855$ | $.00644$ | $.00896$ |
| $11/50$ | $699,462,97616$ | $.00108$ | $.00151$ |
| $221/1000$ | $703,467,97725$ | $.00053$ | $.00075$ |

[DATA] [The script](check_joint_profiles.py) tests 5,000 price inequalities, 9,519 hinge comparisons, the eight unscored and 22 scored margins, including all 44 affine endpoints and the exact discriminant checks. An initial choice that rounded $\alpha$ separately from $y$ lost the first strict comparison when using an upper tangent. In §6.1 the slope is now exact by definition. The table bounds are strict rational checks. The posterior estimates and the underlying asymptotic statements remain hand proofs. Neither table reaches the quarter-deletion threshold without additional assumptions.

