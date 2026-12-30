# Two marginal bounds from the same opposite mask

[JOINT PROOF, provisional hand proof for independent audit] Use [row charge](row-charge.md) in the subcubic half setting, $K_+^Y=o(1)$ and $v_*=n/(1+N/n^2)$. The pair of opposite probes at each row has a marginal dominated by a function on the probe symbols independent of the row. The two orientations use functions built from **one** omission mask. Both cannot concentrate on short lists. This permits different coefficients for the two opposite contributions, while all vertex prices still use a common threshold.

## 1. Result

Use the full uniform law on the $M_0=(1/8+o(1))n^3$ occurrences
$$
     \tau=((a,s,t),(r,b,t),(r,s,c))
$$
with all three outer pairs missing. For arbitrary fractional deletion of at most the indicated fraction of $M_0$ the surviving weight at tips with remaining multiplicity above $C_0 v_*^\gamma$ has positive lower limit in units of $M_0$, for each fixed $C_0>0$.

| $\gamma$ | row charge | here |
| --- | --- | --- |
| $10^{-10}$ | $.14143$ | $.141580$ |
| $10^{-6}$ | $.13967$ | $.139823$ |
| $1/40000$ | $.13255$ | $.132685$ |
| $1/10000$ | $.12354$ | $.123675$ |
| $1/2500$ | $.10515$ | $.105303$ (§7) |

These are unscored bounds in the occupied-centre regime. There is no consecutive-path or spectrum assumption. The final row uses the extra pair estimate in §7. This does not give arbitrary quarter survival.

## 2. A common upper bound for the probe marginal at all rows

For now use any occurrence weights $R\in[0,1]$, $D=1-R$ and $e=\mathbb E D$. Everything here is computed before posterior conditioning. Recall the pair measure $\Pi_a$ of [partner probes §1](partner-probes.md) and its marginal $U(a,z)\,dz$ of [opposite charge §2](opposite-charge.md), using uniform $dz$. An opposite occurrence is
$$
           \omega=((k,b,u),(i,s,u),(i,b,w)).
$$
The two symbols charged to it are $u,w$. For each $b,s,z$ let $d^*(b,s,z)$ equal $D_\omega$ if such an occurrence gives this probe and zero otherwise. The two probe types are disjoint and the occurrence is unique if present, by the two bit tests in opposite charge §2. Put
$$
                  L_Z(z)=4\mathbb E_{b,s} H(b,z)d^*(b,s,z).
$$
Then
$$
   \mathbb E_{a,z}(U(a,z)-L_Z(z))_+=o(1),\qquad
   \mathbb E_z h(z)L_Z(z)=
           \mathbb E_\tau D_\tau\frac{h(t)+h(c)}2+o(1)             \tag{1}
$$
uniformly for $0\le h\le1$ in the second identity. The first is also valid under the original row marginal. The analogous function $L_X$ uses $a,r$ in the second identity.

Indeed the original row size is $n^2/8+o(n^2)$ in mean. Drop $R_\tau$ in $U$, and retain only $F(a,s)=1,F(a,b)=0$ among the forward requirements. The key $a,b,s$ gives the majorant
$$
 16\mathbb E_{b,s} F(a,s)(1-F(a,b))H(b,z)d^*(b,s,z)
$$
up to negligible integrated positive error. The very small rows can be discarded since $U\le 2$. At fixed $b,z$ test the cut of $F(a,s)$ with any sign of $a,z$ times $1-F(a,b)$ on the first axis and the remaining weight on $s$. Thus the first factor can be replaced by $1/2$ in $L^1(a,z)$ after averaging. Replace $1-F(a,b)$ in the same way. The majorant becomes $L_Z$. The second identity now follows by *directly* summing over the two probes of $\omega$, which both have $H(b,z)=1$, and $4M_0/n^3=1/2+o(1)$. The mask in the second identity is the original $D$ with the roles of the letters restored. The transpose uses that same mask.

In particular $\mathbb E L_Z=e+o(1)$. For every row-dependent $0\le h\le1$, with $x=\mathbb E_z h(z)$, we get in mean positive excess over rows
$$
   \int h(z)h(z')\,d\Pi_a
        \le \min\{x^2,e,\mathbb E_z h(z)L_Z(z)\}+o(1).            \tag{2}
$$
The first bound is partner probes (1), the last drops one factor and uses (1). Neither the tilted measure nor a product of the two opposite marginals appears on the right.

## 3. A saving in at least one orientation

Assume $e\le e_0+o(1)$ and take fixed $p\in(0,\sqrt{e_0})$ such that
$$
                           3e_0+p^3\le4p^2.                       \tag{3}
$$
For each orientation $J=X,Z$ write $C_J(p)=\sup_{\mathbb E h=p}\mathbb E hL_J$ over functions on that part in $[0,1]$. Then
$$
                  C_X(p)+C_Z(p)\le(3e_0+p^3)/2+o(1).              \tag{4}
$$
Use the top $p$ of the two bounded functions, rounding one vertex in each set at negligible cost, to obtain sets $I\subset X,J\subset Z$. In (1), at most three of $a,r\in I$, $t,c\in J$ hold unless all four do. Bound the latter event by $a,r\in I,\ t\in J$, dropping $D$ there. This triple has probability $p^3+o(1)$ by the tournament cut within the matching at $t$ and concentration of the marked degree of $I$ there by the cut of $G$. No product law of $a,c$ is needed. This proves (4).

Choose an orientation with $C_J(p)\le p^2+o(1)$. For $x\ge p$ use the test $ph/x$ in this supremum. For $x\le p$ use the square in (2). Thus, writing $\lambda_1=\sqrt{e_0}$ for the ordinary orientation and $\lambda_2=p$ for the improved one, both satisfy
$$
         \int hh'\,d\Pi_a\le\min(x^2,\lambda_j x,e_0)+o(1).         \tag{5}
$$
Here $j=1,2$ indexes the two estimates. For the ordinary estimate the middle bound follows from the other two. The choice of improved orientation is made once from the original mask before any posterior selection and may vary with the table. On subsequences one may keep it fixed.

## 4. Paying different coefficients with the same profile prices

Use parameters $z_0,y\in(0,1)$, $g_1,g_2>0$, $g=(g_1+g_2)/2$ and
$$
 \sigma=\frac{32}{(4+y)^2}-1,\quad
 J=\frac{8y^2}{(4+y)^2},\quad
 \alpha=(\sigma-g)(1-z_0)^2/2,\quad \beta=\sigma-\alpha.
$$
Assume $0<\alpha\le.10$, $g_j\le\min(\alpha,.04)$, $\beta-\alpha>g$ and $2g\le z_0(\beta-\alpha)$. At orientation $j$ the pair estimate of [row charge (2)](row-charge.md) now reads
$$
   2\mathbb E_z m U\ge g_j\mathbb E_z U-P_j(\delta_a)-o(1),
   \qquad
   P_j(x)=g_j\min\left((x/.08)^2,\lambda_j x/.08,e_0\right).       \tag{6}
$$
Indeed use $m=\min(m_0,\alpha)$ with the allocation of [pooled charge §§2–3](pooled-charge.md) and $h=(1-m/g_j)_+$. The common profile $u=(v-\alpha)_+$ has deficit $\delta_a=.60-\alpha-\mathbb E_z u$. Pooled charge (2) gives $\mathbb E_z h\le\delta_a/.08+o(1)$, and $m(z)+m(z')\ge g_j(1-h(z)h(z'))$. Now apply (5). As in row charge §2, (6) is applied to the original row measure in a posterior bin, on return from the common row nets. All tests are uniform in the row-dependent $h$. The new $P_j$ are Lipschitz on the fixed bounded range, so binning and rescaling cost vanishing errors. The choice of $g_j$ only enters this estimate. In particular there is no requirement that $\alpha=(\sigma-g_j)(1-z_0)^2/2$ for the separate estimates.

In [row charge (3)](row-charge.md) use the row maximum with $P_j$ and coefficient $-g_j r_{RD}$ in the respective orientations. The charge, $r_R,r_D,r_{RD}$ and $h_D=e-S_D$ are identical across orientations by the matching bijection and opposite charge (1). Thus on averaging the coefficient is $-g r_{RD}$ exactly up to the vanishing errors. The two-order comparison is applied **after** this averaging.

## 5. A lower-tail split and a scalar certificate

Use the vertex constants $B=.2072$, $C=.2432$, $b=.60-\alpha$, $W=b+.20$, $a_0=.6525(1-W)$, $l=2a_0 C$ and $L_0(c)=a_0(c^2-.0485)$ of row charge §3. Require
$$
            0\le b/6-l\le .26(W-b),\qquad 2a_0 C^2/B<b.
$$
For any $r>0$ put
$$
 K^-=\frac{a_0 C^2}{b^2},\quad
 K^+=\max\left(\frac{25(W/6-l)^2}{4a_0},
                \frac{(1+r)K^-b^2}{.36-2\alpha}\right),
 \quad L=\frac{1+1/r}{4}K^-,\quad E_0=B-K^+/2 .
$$
For the same two maximizing profiles and vertex weights $w_i$ the integrated price loss is at most
$$
   \left\langle K^+(w_i-b)_+^2+K^-(b-w_i)_+^2\right\rangle
               \le \frac{K^+}{2}\langle\delta_i\rangle
                                      +L\langle\delta_i^2\rangle . \tag{7}
$$
In row charge (4) increasing $K^+$ is allowed. As there, $2(w_i-b)_+\le(\bar u_i-b)_+$ for the opposite column average $\bar u_i$. For the other tail use
$4(b-w_i)_+^2\le(1+1/r)\delta_i^2+(1+r)(b-\bar u_i)_+^2$.
Jensen on columns and
$$
 K^+(u-b)_+^2+(1+r)K^-(b-u)_+^2
             \le K^+\big((v-.60)^2-2(\alpha-v)_+\big)
$$
give (7) by the same moment constraints. This calculation allows the two row objectives to have different penalties, since the averaging just exchanges the columns and rows of the two arrays.

Require
$$
 E_0\ge2Lb,\qquad
      g_j\lambda_j/.08\le E_0-L\cdot .08e_0/\lambda_j
                         \qquad(j=1,2).                          \tag{8}
$$
For $x\le .08 e_0/\lambda_j$ use the linear bound of (6), and above this point use the constant bound and monotonicity of $E_0x-Lx^2$ on $[0,b]$. Thus $P_j(x)\le E_0x-Lx^2$ throughout that interval. Together with (7) this spends at most $B\langle\delta_i\rangle$, precisely as required in row charge §4. Use $S_D+h_D=e$ and [opposite charge (8)](opposite-charge.md) with $g$. For $b_0=2.867\sqrt\gamma$, $T=\lfloor C_0v_*^\gamma\rfloor$ take $R=\min(1,T/m)$ at the original multiplicities $m$, including $R=1$ on zero fibres. The lower limit of $e$ is at least
$$
       \min\left(e_0,\
       \frac{1/3-Bb+L_0(C)-\alpha/2-b_0}
                          {1+z_0(\sigma-g)+J-b_0}\right)           \tag{9}
$$
for positive denominator. Apply the proof on a subsequence realizing the lower limit if it is at most $e_0$. This mask need not be the adversarial one. The identity $M_0e=\sum_\omega(m(\omega)-T)_+$ and the loss of at most one unit per deleted unit give §1. To obtain the real threshold with fractional survivors, first double the fixed multiplier at the integer cap.

## 6. Parameters

Entries except the first column are in millionths. The last line is an intermediate test with target $.105157$. Its actual bound $.10515718097\ldots$ is below the unrounded $.10515798609\ldots$ of [row charge](check_row_charge.py). Use §7 for an improvement at this exponent.

| $1/\sqrt\gamma$ | $e_0$ | $p$ | $z_0$ | $y$ | $g_1$ | $g_2$ | $r$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 100000 | 141650 | 340800 | 473342 | 736824 | 36230 | 39998 | 864050 |
| 1000 | 139950 | 338700 | 477952 | 739225 | 36224 | 39996 | 929200 |
| 200 | 132900 | 329600 | 497527 | 748871 | 36173 | 39997 | 1010400 |
| 100 | 124000 | 317900 | 524406 | 762243 | 36006 | 39874 | 1303800 |
| 50 | 105160 | 291680 | 546161 | 772912 | 37784 | 37784 | 666280 |

[DATA] [Exact certificates](check_twin_projections.py) compare both sides of (8) with outward rational bounds for the only square root. All five margins in (9) exceed $10^{-7}$. There are 5,010 paired price tests and 2,505 tail tests. On 120 oriented partial Latin boards the script checks 1,244 opposite probes and 8,644 forward enlargements, retaining the actual incidence requirements before the two cut replacements. There are also 570 top-set tests with three independent coordinates in an auxiliary product model. These checks do not prove the asymptotic cut and information estimates or exhibit a half-regime host.

## 7. A coefficient larger than the allocation at one probe

Keep all of §§4–5 except the upper bound on $g_j$, the price in (6) and its scalar verification. In one orientation set $t=\min(g_j,\alpha,.04)$, and require $g_j\le2t$. Keep $m=\min(m_0,\alpha)$ **unchanged**. Use $h=(1-m/t)_+$. Then $m\ge t(1-h)$ and pooled charge (2) gives $\mathbb E_z h\le\delta_a/.08+o(1)$ as before. At a pair of probes,
$$
 (g_j-m-m')_+
     \le(g_j-t)(h+h')+(2t-g_j)hh'
     \le(g_j-t)+t hh'.                                          \tag{10}
$$
After replacing both allocations by their lower bounds, the first inequality follows by separate convexity of the left side and equality at the four corners. The last inequality uses $(1-h)(1-h')\ge0$.

Put $x=\delta_a/.08$ and $Q_j(x)=\min(x^2,\lambda_j x,e_0)$. Each marginal satisfies $\int h\,d\Pi_a\le x+o(1)$, since $U\le C_R$ before clipping in [opposite charge §2](opposite-charge.md), and $C_R\le p_a$ up to vanishing integrated positive excess by [joint profiles §1](joint-profiles.md). Integrate (10) using this marginal estimate, (5) and the mass bound $e_0+o(1)$. Thus (6) holds with
$$
   P_j(.08x)=\min\{2(g_j-t)x+(2t-g_j)Q_j(x),
                              (g_j-t)e_0+t Q_j(x)\}.              \tag{11}
$$
The individual coefficients on the bounds for $h$ and $hh'$ are nonnegative. The new price is Lipschitz on the same bounded interval. No coefficient larger than $\alpha$ is used in the original posterior allocation. There is one change in the violating-bin argument of [partner probes §3](partner-probes.md). For $g_j>\alpha$ the row right side need no longer be nonnegative. It is at least $-g_j p_a$ up to negligible integrated errors, by $U\le C_R$ and the nonnegativity of the other terms. Since $S_{R,a}\le 2p_a$, any fixed violation still forces $p_a$ bounded below on a positive fraction of the violating rows. All subsequent uses of $g$ in the two-order comparison only need the constraints on the average in §4.

Write $F_0(x)=.08(E_0-.08Lx)$. Retain (8), require $.08e_0/\lambda_j<b$, and choose $0<u_*<\lambda_j$ with
$$
 \begin{split}
   2(g_j-t)+(2t-g_j)u_*&\le F_0(u_*),\\
   (g_j-t)e_0/u_*+t u_*&\le F_0(u_*),\\
   (g_j-t)e_0/\lambda_j+t\lambda_j&\le F_0(\lambda_j).
 \end{split}                                                     \tag{12}
$$
For $0<x\le u_*$ divide the first bound of (11) by $x$ and use the first test. For $u_*\le x\le\lambda_j$ use the second bound divided by $x$, a convex function there. The second and third tests suffice. On $[\lambda_j,e_0/\lambda_j]$ it is again convex, now with constant term $t\lambda_j$, and the right endpoint is covered by (8). Above this interval the price is at most $g_je_0$ and the budget $E_0\delta_a-L\delta_a^2$ is nondecreasing. At zero the price is zero. This proves the same (9) with the relaxed allocation restriction.

[DATA] At $1/\sqrt\gamma=50$ the following entries are in units of $10^{-8}$.

| $e_0$ | $p$ | $z_0$ | $y$ | $g_1$ | $g_2$ | $r$ | $u_*$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10532000 | 29190437 | 56326662 | 78183588 | 3674220 | 3963600 | 94984389 | 5412474 |

Here $\alpha=.034453739\ldots$ is smaller than either charge. The [sixth rational certificate](check_twin_projections.py) gives $.10530335046\ldots$ in (9), with 3,362 additional finite tests of (10). The target $.105303$ is strictly above the unrounded older bound.
