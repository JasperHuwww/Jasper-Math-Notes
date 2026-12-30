# Concentration of both probes in one direction limits the other marginal

[JOINT PROOF, provisional hand proof] Under the assumptions of [twin projections §1](twin-projections.md), the following fractions of arbitrary fractional occurrence deletion still leave positive mass in the original denominator at remaining multiplicity above every fixed multiple of $v_*^\gamma$. Here $v_*=n/(1+N/n^2)$, $N=o(n^3)$, and the occupied sign $K_+^Y=o(1)$ is required. There is no spectrum or path hypothesis.

| $\gamma$ | twin projections §§1,7 | here |
| --- | --- | --- |
| $10^{-10}$ | $.141580$ | $.141817$ |
| $10^{-6}$ | $.139823$ | $.140058$ |
| $1/40000$ | $.132685$ | $.132913$ |
| $1/10000$ | $.123675$ | $.123892$ |
| $1/2500$ | $.105303$ | $.105332$ |

The new input is a dichotomy for the original mask, before choosing a posterior or an orientation. The first two sections do not use either sign.

## 1. Keeping both probes when the test is common to a bin

For the uniform law on all $M_0=(1/8+o(1))n^3$ occurrences
$$
     \tau=((a,s,t),(r,b,t),(r,s,c))
$$
with missing outer pairs use any $0\le D_\tau\le1$, $e=\mathbb E D$, $R=1-D$. Put
$$
 \begin{split}
 A_Z(h)&=\mathbb E D h(t)h(c),& B_Z(h)&=\mathbb E D (h(t)+h(c))/2,\\
 A_X(w)&=\mathbb E D w(a)w(r),& B_X(w)&=\mathbb E D (w(a)+w(r))/2
 \end{split}
$$
for tests in $[0,1]$. For the symmetric measure $\Pi_a$ of [partner probes §1](partner-probes.md), with fresh pair $z,z'$, we have
$$
 \sup_h\,\mathbb E_a\left(\int h(z)h(z')\,d\Pi_a-A_Z(h)\right)_+=o(1).
                                                                    \tag{1}
$$
The first marginal has the same estimate with $B_Z(h)$ and one $h$, also by twin projections (1). Both transfer to the other orientation. The supremum in (1) is **outside** the expectation.

Indeed for each $s,b$ let $L_{sb}$ sum $D_\omega h(u)h(w')$ over all opposite occurrences $\omega=((k,b,u),(i,s,u),(i,b,w'))$. This is at most $n$ by Latin uniqueness. At any nonempty row of size $M_a$ use the forward key $a,b,s$ and drop the forward weight and all requirements except its two incidences in $F$. Thus
$$
 \int h(z)h(z')\,d\Pi_a\le
        \frac4{nM_a}\sum_{s,b} F(a,s)(1-F(a,b))L_{sb}.
$$
As in [pooled charge §1](pooled-charge.md) both indicators can be replaced by $1/2$ with error $o(n^3)$ in absolute row mean in the sum, uniformly in the matrix $L_{sb}$. The key fact is that $L_{sb}$ is independent of the forward row. Now $\sum L_{sb}=M_0 A_Z(h)$ by restoring the letters. The usual $M_a=n^2/8+o(n^2)$ in row mean and $\|\Pi_a\|\le2$ give (1).

## 2. A dichotomy for arbitrary omissions

Let $x=\mathbb E_X w$ and $y=\mathbb E_Z h$. In the original law,
$$
  A_X(w)\le x^2+o(1),\qquad A_Z(h)\le y^2+o(1),\qquad
  A_X(w)+B_Z(h)\le e+x^2 y+o(1).                                  \tag{2}
$$
The estimates are uniform and symmetric under exchanging the axes. For the last one, apply $D(P+Q)\le D+PQ$ to $P=w(a)w(r)$, $Q=(h(t)+h(c))/2$. The term containing $t$ in the product uses conditional independence in product tests of the middle and first end at a fixed symbol, then concentration of the row-test mean there. For the term containing $c$, condition on the common label $s$ of the two ends. Their product tests split there, the first test $w(a)$ having mean $x+o(1)$ in label mean absolute error by the cut of $F$. The second test $w(r)h(c)$ has overall mean $xy+o(1)$ by the cut of $G$. These are exactly the three pair laws of [path range §2](path-range.md), with the indicated bounded tests and the shadow cuts. The same laws give the first two bounds by dropping $D$.

Suppose $e\le e_0+o(1)$, fix $0<k<\sqrt{e_0}<1$, and pass to a subsequence so both maxima of $A_J(f)-k\mathbb E f$ converge, $J=X,Z$. They are nonnegative by the zero test.

* If both limits vanish, both directions have $A_J(f)\le k\mathbb E f+o(1)$ uniformly.
* Otherwise name one positive direction $X$ and choose a witnessing $w$. Then $k\le x\le e_0/k$ up to vanishing errors by the first inequality of (2) and $A_X(w)\le e$. For every $h$ in the **other** direction,
$$
 B_Z(h)\le M(y)+o(1),\quad
 M(y)=\min\left(y,e_0,\max\left(e_0-k^2+k^2y,(e_0/k)^2y\right)\right).   \tag{3}
$$
Indeed $B_Z(h)\le e_0-kx+x^2 y+o(1)$ by (2). The quadratic is convex in $x$, so its larger endpoint value suffices. The two caps use the uniform occurrence marginals and the total mass. Also $A_Z(h)\le \min(y^2,M(y))+o(1)$ since $A_Z(h)\le B_Z(h)$.

This implication concerns the **same** omission weights. Replacing the occurrence law by a posterior in (2) would break the three-coordinate computation.

## 3. Spending the two prices

Use the constants, moment constraints and vertex price of [twin projections §§4–5,7](twin-projections.md). Reserve $y$ in this section for its hinge parameter. The two coefficients in the positive-limit branch are $g_1,g_2$, with $g=(g_1+g_2)/2$. In the zero-limit branch use $g$ on both sides. The choice of branch and of any special orientation is fixed for the entire table on the subsequence. In both branches the average coefficient of $r_{RD}$ is the same. Keep all other profile parameters common.

In the zero-limit branch apply twin projections (11) in both orientations with $\lambda=k$ and coefficient $g$. Here the middle bound for the pair integral follows from (1) and §2. In the positive-limit branch use the same price with $\lambda=\sqrt{e_0}$ and coefficient $g_1$ on the witnessing side. These prices use tests (8), (12) of that note. On the other side put $t=\min(g_2,\alpha,.04)$, $g_2\le2t$ and use the following price, with $x=\delta_a/.08$ now denoting the rescaled row deficit:
$$
    P_2(.08x)=2(g_2-t)M(x)+(2t-g_2)\min(x^2,M(x)).                 \tag{4}
$$
Indeed use the first upper bound of twin projections (10) with $h=(1-m/t)_+$. The mean of $h$ is at most $x+o(1)$ by the same pooled inequality. Apply (1), the marginal bound and (3), using monotonicity of both terms in (4).

Here are the quantifiers for (1) in this argument. Use the proof of [partner probes (6)](partner-probes.md) with the new row cost, the maximum in [row charge §2](row-charge.md) formed with the indicated price. At a positive-mass bin of violations, fix the cutoff and profile nets and choose the light message law there as in [median tilts §4](median-tilts.md). The posterior column statistic $m_0(z)$ averages over the messages of that **one law**, so the entire test $h$ is common to the bin before restoring the rows. For this test (1) holds in mean positive excess even on the selected rows, since their averaged atoms are $O(1/n)$ at fixed parameters. Thus one may return the common profiles to the original rows and apply the pair price there. No uniformity for a family $h_a$ chosen independently on every row is used. The violating-bin lower retention bound follows as in twin projections §7 even when $g_j>\alpha$. Each price is Lipschitz on the fixed bounded range, so enforcement of the moment constraints and taking limits at fixed cutoff first are unchanged.

Put $d=(e_0-k^2)/(1-k^2)$ and choose $q$ such that
$$
  0<d<q<k,\quad e_0-k^2+k^2q\le q^2,\quad (e_0/k)^2\le q.
$$
Write $F_0(x)=.08(E_0-.08Lx)$ as before. Require $E_0\ge2Lb$, $.08e_0/q<b$ and
$$
      2(g_2-t)+(2t-g_2)d\le F_0(d),\qquad g_2 q\le F_0(e_0/q).     \tag{5}
$$
Then $P_2(.08x)\le x F_0(x)$ for $0\le .08x\le b$. Up to $d$ use $M(x)\le x$ and the square. Between $d$ and $q$, the quotient $M(x)/x$ is bounded by the maximum of $(e_0-k^2)/x+k^2$ and $(e_0/k)^2$. This maximum is convex, at most one at $d$ and at most $q$ at $q$. After division by $x$ use this maximum and the square in (4), checking just the endpoints against the affine budget. Between $q$ and $e_0/q$ use $M(x)\le qx$. Thereafter use $P_2\le g_2 e_0$ and monotonicity of the budget before division.

Thus the same vertex calculation and opposite-order bound give twin projections (9) in both branches. Apply the argument to the cap mask on a subsequence realizing the lower limit of its excess, further extracting as in §2. The arbitrary deletion conclusion follows by the same unit loss per deleted unit and doubling of the fixed multiplier before rounding.

## 4. Scalar certificates

Entries after the first column are in millionths. The parameter $u_*$ is used for both ordinary price tests in twin projections (12).

| $1/\sqrt\gamma$ | $e_0$ | $k$ | $q$ | $z_0$ | $y$ | $g_1$ | $g_2$ | $r$ | $u_*$ | target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 100000 | 141850 | 327004 | 248000 | 479627 | 739842 | 35821 | 46098 | 949625 | 73636 | 141817 |
| 1000 | 140100 | 324987 | 246000 | 485576 | 742266 | 35763 | 46053 | 1041534 | 72692 | 140058 |
| 200 | 132940 | 316436 | 239000 | 509906 | 754990 | 35463 | 45853 | 1567131 | 68839 | 132913 |
| 100 | 123930 | 306344 | 227000 | 533543 | 766905 | 35443 | 45678 | 1632394 | 64014 | 123892 |
| 50 | 105400 | 297905 | 181000 | 545931 | 773520 | 37692 | 43344 | 1456999 | 54167 | 105332 |

[DATA] [Exact checks](check_cross_probes.py) verify the five parameter sets with outward rational bounds for $\sqrt{e_0}$. The strict margins in twin projections (9) exceed $4\cdot10^{-7}$. There are also 7,515 price comparisons and 1,920 common-mask tests, including 816 in the concentrated case. The finite model uses $a,r,t$ independent on a cyclic group and $c=r+t-a$. It only tests the triple products and the implications for the two projections. It does not certify the cut replacements or the entropy proof, and is not a half-regime host.
