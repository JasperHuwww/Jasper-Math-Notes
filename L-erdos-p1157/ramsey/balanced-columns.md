# A two-sided price for the median tilt

[JOINT PROOF, provisional hand proof] This note changes the entropy coefficient in [median tilts (5)](median-tilts.md). The two activation inequalities are used on opposite tails of a signed posterior. The resulting prices still depend on the sign of that posterior. Within each probe column the two median halves have almost the same directed mean. This gives a scalar optimization over a **common mean** even though the shift can depend on the column.

## 1. The signed activation tests

Use the light posterior hypotheses of [hidden centres §3](hidden-centres.md). Its row law given the message has maximum atom uniformly $o(1/R_0)$, $R_0=1+N/n^2$, and the unconditional row atoms are $O(1/n)$. At a fresh uniform symbol $z$ let $\nu$ be the posterior mean of $g(a,z)$ and $\bar\nu_z$ its mean over the messages. We have $\mathbb E_z|\bar\nu_z|=o(1)$ by the shadow cut. Let $\xi_z$ be a median and $s$ the upper/lower half sign, splitting ties, as in median tilts §2.

Define $H_t(y)=(1+y)(y-t)_+$ for $0\le t\le1$. Then
$$
      \mathbb E H_t(\nu)\le(1-t)^2/2+o(1),\qquad
      \mathbb E H_t(-\nu)\le(1-t)^2+o(1).                         \tag{1}
$$
Indeed, for $y=\nu$ or $-\nu$ put $a=\mathbb E 1_{y>t}(1+y)$. By hidden centres (6), $\mathbb E 1_{y>t}(1-y^2)\ge a^2/c-o(1)$ with $c=2$ and $4$ respectively. Hence $\mathbb E H_t(y)\le (1-t)a-a^2/c+o(1)$, proving (1).

In particular for a convex nondecreasing function $J$ vanishing on $[-1,b]$ and having bounded slopes,
$$
  \mathbb E\big[(1+\nu)J(\nu)+(1-\nu)J(-\nu)\big]
                         \le 3\int_b^1 J(y)\,dy+o(1)              \tag{2}
$$
when $b>0$. This follows by integration of (1) against the second derivative measure, including any atom at $b$, since $\int_t^1(y-t)\,dy=(1-t)^2/2$. Only the joint law of message and probe satisfies these tests.

## 2. Capping the divergent kernel

Use $x=s\nu$, $\xi=\xi_z$, $p_-=(1-x)/2$, $q=\min(p_-,1-p_-)$ and
$$
 K(y)=\sqrt{\log((1+y)/(1-y))/y},\qquad K(0)=\sqrt{2}.
$$
The function $K$ on $(-1,1)$ is even and convex by [median tilts §3](median-tilts.md). The integrand of its (5) on $q\ge\lambda$ is
$$
       (1-s\xi)\psi(p_-)=(1-s\xi)(1+x)K(x)/2 .
$$
Take $b=.998$, $K_b(x)=K(\min(|x|,b))$. The capped expression using $K_b$ may be integrated without a cutoff, since it is nonnegative. The extra cost on the cutoff is at most
$$
         3\int_b^1 (K(y)-K(b))\,dy+o(1).                          \tag{3}
$$
In fact $(1-s\xi)(1+x)/2\le1+|\nu|$. For $\lambda<(1-b)/2$ apply (2) to $J(y)=1_{y>b}(K(y)-K(b))$ continued by its tangent beyond $1-2\lambda$. It is convex with bounded slopes and agrees with the excess on the relevant tail. The complementary probes incur no charge on the left of the cutoff estimate. For larger $\lambda$ there is no extra cost.

On the uniform interval $[b,1]$ Jensen bounds the mean of $K$ by $\sqrt{(\log(2/(1-b))+1)/b}$. The exact checks give an upper bound $2.8150$ and $K(b)>2.6306$. Thus (3) costs at most $.0011064+o(1)$.

## 3. Two concave envelopes at one mean

Let $P(v)=\sum_t c_t^+H_t(v)+\sum_t c_t^-H_t(-v)$ with nonnegative fixed prices. Its expectation is at most
$$
          C_P=\sum_t(c_t^+/2+c_t^-)(1-t)^2                        \tag{4}
$$
up to a vanishing error. Here missing coefficients are zero. Subtract $P(\nu)$ from the capped integrand. At any fixed $\xi$ the function to majorize on each half becomes
$$
       F_s(x,\xi)=(1-s\xi)(1+x)K_b(x)/2-P(sx),
                     \qquad s\xi\le x\le1 .                      \tag{5}
$$
The upper half of the messages has mean $x=v_z+\bar\nu_z$ and the lower half has mean $x=v_z-\bar\nu_z$, where $v_z=\mathbb E[s\nu\mid z]$. Each half has probability exactly $1/2$ at that column.

Use mesh $1/N_g$ with $N_g=1000$. For $j/N_g\le\xi\le(j+1)/N_g$ enlarge the two support intervals to $[j/N_g,1]$ and $[-(j+1)/N_g,1]$. The two conditional distributions now qualify for both endpoint tests in $\xi$, which suffice by affinity in (5). For each endpoint and each half, take upper bounds on (5) at all mesh points of its enlarged support, and let $U_s$ be their least concave majorant, linear between its knots. With interpolation error $\Delta$ as below we get the bound
$$
    \frac12\max_v\big[U_+(v)+U_-(v)\big]+\Delta+O(|\bar\nu_z|)      \tag{6}
$$
on the column average, maximizing over the intersection of supports. Indeed apply Jensen separately to the two halves, then move the smaller of the two means to the larger one. That value is in both intervals and the hull slopes are uniformly bounded over this fixed finite set of arrays. Integrated errors are $o(1)$. The maximum in (6) occurs at a knot of at least one of the hulls, including the endpoints of the intersection.

## 4. Finite certificate

[DATA] The [checker](check_balanced_columns.py) defines all nonzero prices in POS and NEG. A pair $(i,a)$ denotes threshold $i/1000$ and price $a/10^6$ on its indicated sign. The prices came from a floating-point linear optimization on finite distributions, which is not an assumption of the certificate. An exploratory mesh of width $.002$ missed the $.995$ hinge, and its numerical objective was discarded. Here all hinge points and both cap points belong to the certificate mesh.

Let $K_i$ be the certified upper estimates of $K_b$ at $i/N_g$, extended evenly, and $P_*=\max(\sum c_t^+,\sum c_t^-)$. A valid error in (6) is
$$
          \Delta=\frac{\max_i|K_{i+1}-K_i|}{4N_g}
                                  +\frac{P_*}{4N_g^2}.
$$
Indeed on every interval $K_b$ lies below the chord of the upper estimates by convexity on that interval. Multiplying that chord by $1+x$ costs at most the first error relative to interpolation of the product, since $(1-s\xi)/2\in[0,1]$. Each active quadratic in $P(sx)$ has leading coefficient equal to its price, and only one of the price lists is active on each interval. Subtracting the interpolated price thus costs at most the second error.

For each positive grid abscissa $v$ after capping, the upper estimate $u$ is proved by $\sum_{j=0}^{40}(v u^2)^j/j!>(1+v)/(1-v)$. At zero use a square comparison. For the lower estimate of $K(b)$ use $\log 999=\log(999/512)+9\log 2$, retaining the first twenty positive terms of each series for $2\operatorname{atanh}$. For the Jensen estimate in §2 use the same exponential check. All hull ordinates use integer units $1/(2N_g^2\cdot 10^6)$. Removing a middle knot when the adjacent slopes are nondecreasing preserves the upper hull. The two scans check every knot in the common support interval by exact interpolation in the other hull.

The maximum half-sum of hulls is below $.887762366$ over all 4,000 endpoint tests. The error is $.000032872311$ and (4) is $.48007742555$. Adding the tail bound gives
$$
       \frac{820018458899359}{599000000000000}<1.369 .
$$
Thus, for each fixed cutoff,
$$
  \boxed{\quad \mathbb E 1_{q\ge\lambda}(1-s\xi_z)\psi(p_-)
                              \le 1.369+o(1).\quad}               \tag{7}
$$
This replaces $1.4335$ in median tilts (5). The complementary divergence estimate there multiplies this coefficient by two. Hence **$2.738$** can replace $2.867$ wherever that particular median argument is used with the same two atom hypotheses. This does not change the heavy tolerance or the order of the cutoff limits. The checker includes 500 further comparisons of the hull search against enumeration of pairs of knots on small integer arrays.

## 5. A larger exponent in the occupied case

Now assume the half regime, $N=o(n^3)$, $K_+^Y=o(1)$ and the unmarked occurrence law of [Gini signs §5](gini-signs.md). Use a retention mask $R$, complementary weight $D$, $p=\mathbb E R$, $e=\mathbb E D$, $S_D=\mathbb E DQ$, $\theta=\mathbb E R\log^+ m_R/\log v_*$ and $v_*=n/(1+N/n^2)$. We claim
$$
 \boxed{\quad S_D+.60e+2.738\sqrt{p\theta}\ \ge\
           A-o(1),\qquad A=\frac{1579779532609981}{7500000000000000}.\quad} \tag{8}
$$

To see the small gain needed beyond just (7), start at [joint profiles (2)](joint-profiles.md) with its common minimum bounded by $G_0+C_D$. The $C_D$ term costs at most $.60 e$ using the original row caps and the median first moment. As in Gini signs §4 at $\alpha=0$, take maximizing profiles $0\le v\le1$ with row mean at most $.60$ and row mean squared deviation from $.60$ at most twice the row deficit from $.60$. The weighted $G_0$ term averaged over both orientations is $\langle w_i D_i\rangle$, with $D_i$ the vertex bias of Gini signs §1 and $w_i$ the average of the own row mean and opposite column mean of the profiles. Thus $b_1=.60$, $W=.80$, $0\le w_i\le W$. By (7) the resulting estimate is
$$
     \mathbb E RQ\le\langle w_iD_i\rangle+.60e+
                                      2.738\sqrt{p\theta}+o(1).
$$
All brackets average uniformly over vertices and orientations. Write $\epsilon=\langle\epsilon_i\rangle$, so $\mathbb E Q=1/3+\epsilon+o(1)$ in this sign regime.

Subtract the **constant** weight $t=.057$ and apply [column sign budget (1)](column-sign-budget.md) only to the global mean:
$$
  \langle w_iD_i\rangle\le\langle(w_i-t)D_i\rangle
                                +t(.1962+1.991\epsilon)+o(1).
$$
Use $B=.2072$, $C=.2432$, $\lambda_0=1-W-.991t$, $a_0=.6525\lambda_0$, $l=2a_0 C$, $d=a_0 C^2$, $L_0(c)=a_0(c^2-.0485)$. In the local price of Gini signs (5) take $Z(w)=W-w$. The part multiplying $\epsilon_i$ on the left is $Z(t)=W-t=1-1.991t-\lambda_0$. This is a new allocation of the global excess, with no omission price proportional to $t$. Explicitly
$$
 \begin{split}
 (w-t)D_i-(W-t)\epsilon_i-L_0(c_i)
 &\le (w-t)B-L_0(C)+K^+(w-b_1)_+^2+K^-(b_1-w)_+^2,\\
 K^+&=25((W-t)/6-l)^2/(4a_0),\\
 K^-&=\max\{d/(b_1-t)^2,(Bt+d)/b_1^2\}.
 \end{split}                                                     \tag{9}
$$
The inequality holds in mean positive excess. For $w<t$ use $D_i\ge0$ and $2(t+d/B)<b_1$. For $w\ge t$, use $D_i\le(1+c_i)/6+\epsilon_i$, subtract the affine part and write $x=c_i-C$. The remainder is at most $((w-t)/6-l)x-a_0 x^2-(W-w)\epsilon_i$. If $x\ge0$ use $\epsilon_i\ge .26x$ and $0\le(b_1-t)/6-l\le .26(W-b_1)$, then interpolate from $b_1$ to $W$ and complete the square. For $x<0$ drop the excess term and use $(l-(w-t)/6)_+\le l(b_1-w)_+/(b_1-t)$. This proves (9).

The upper squared deviation of $w_i$ costs at most one quarter of the upper square of the column mean, since the own row mean is capped. The lower deviation uses Jensen on the two means. Integrated, the losses in (9) are at most $2\max(K^+/4,K^-)(b_1-\langle w_i\rangle)$, with coefficient strictly below $B$. By Gini signs §3, $\langle L_0(c_i)\rangle\le\lambda_0\epsilon+o(1)$. Thus the total coefficient on $\epsilon$ is exactly one and (8) follows with
$$
               A=1/3-B(b_1-t)-.1962t+L_0(C).
$$

For $T=\lfloor C_0 v_*^{1/169}\rfloor$, $C_0>0$ fixed, retain $R=\min(1,T/m)$ at original multiplicity $m$ and use one at zero. Then $S_D\le e+o(1)$ and $\theta\le p(1/169+o(1))$. The normalized excess $e$ above this cap satisfies
$$
 \liminf e\ge\frac{A-2.738/13}{1.60-2.738/13}
             =\frac{193993084523}{12315000000000000}>.000015 .
$$
Consequently even after arbitrary fractional deletion of $.000015$ of the original mass, positive original mass survives at **remaining** multiplicities above every fixed multiple of $v_*^{1/169}$. Use twice the desired multiplier before integer rounding as in [row charge §4](row-charge.md). The previous exponent $1/186$ in Gini signs (7) was stated without deletion. This is a tail on occurrences and no pointwise lower bound for individual tips is implied.

## 6. Other consequences and checks

In [cross probes §4](cross-probes.md) one can substitute $2.738$ in the entropy term by (7). Here are fresh certificates in the same units, with the last column the admissible deletion fraction in millionths.

| $1/\sqrt\gamma$ | $e_0$ | $k$ | $q$ | $z_0$ | $y$ | $g_1$ | $g_2$ | $r$ | $u_*$ | target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 100000 | 141830 | 326989 | 248000 | 479505 | 739830 | 35824 | 46100 | 850822 | 73625 | 141818 |
| 1000 | 140165 | 325038 | 247000 | 485353 | 742841 | 35758 | 46053 | 1094833 | 72727 | 140138 |
| 200 | 133350 | 316914 | 239000 | 508634 | 754194 | 35475 | 45865 | 1407046 | 69060 | 133316 |
| 100 | 124750 | 306963 | 229000 | 533529 | 767044 | 35330 | 45671 | 1839205 | 64452 | 124709 |
| 50 | 107100 | 296038 | 191000 | 538787 | 768709 | 37822 | 44759 | 2097815 | 55066 | 107030 |

For the either-end mark in [arm caps (1)](arm-caps.md) the two posterior arguments also use (7). Thus $\gamma=\rho_0^4/2200000$ suffices for cell marks of fixed minimum density $\rho_0>0$, since $2200000>540^2\cdot2.738^2$. No arbitrary quarter survival or strict half-density gap follows.

[DATA] The checker verifies (9)'s scalar tests, the rational excess and all five new parameter sets, including the two branches of the common-mask argument. The finite computations certify only the scalar reductions. In particular the asymptotic posterior selection, sign comparisons and cut replacements still rely on the linked hand proofs.

## 7. A uniform second moment and the growing range of edge counts

[CONSEQUENCE] Use the hypotheses of §5 and any of the six pairs $(\gamma,\delta)$ in §§5–6, where $\delta$ is the allowed fraction of the full unmarked list. After arbitrary fractional deletion up to $\delta$, uniformly,
$$
               \frac{1}{n^3 v_*^\gamma}\sum_\omega m_R(\omega)^2
                              \longrightarrow\infty .             \tag{10}
$$
In fact let $c>\delta$ be the lower limit guarantee on original excess at an integer cap $T=\lfloor C_0 v_*^\gamma\rfloor$, using the rational bound in §5 or the corresponding strict lower bound from [cross probes §3](cross-probes.md) with the parameters of §6. The same constant $c$ works for every fixed $C_0$. The surviving excess is at least $(c-\delta-o(1))M_0$. Use $m^2\ge 4T(m-T)_+$ at every nonnegative remaining weight. The lower limit in (10) is therefore at least $C_0(c-\delta)/2$ for every $C_0>0$. No simultaneous estimate for a growing cap multiplier was used.

For §5 alone this also follows from (8) by Jensen under retained occurrence weights. For $p$ bounded below,
$$
 \frac{\log(1+\sum_\omega m_R(\omega)^2/(p M_0))}{\log v_*}
 \ \ge\ \frac\theta p\ \ge\
           \left(\frac{(A-1.60e)_+}{2.738(1-e)}\right)^2-o(1).
$$
Here $\log^+m\le\log(1+m)$, so fractional weights near zero are harmless. At $e\le.000015$ the expression before the vanishing error exceeds $1/169$. In particular $n^{-3}\sum m^2=O(v_*^{1/169})$ on the unmarked list forces $\liminf K_+^Y>0$ under the other half-regime assumptions by passing to a contrary subsequence.

For genuine occurrence sublists $\mathcal L$ the implication from [entropy centres (13) to (14)](entropy-centres.md) now applies at $V=v_*^\gamma$. With $T_j$ counting distinct sets of $j$ edges on exactly $j+3$ vertices obtained from those triangles, $h=\lfloor j/3\rfloor$, one has
$$
     \inf_{\mathcal L,\,j=6\ {\rm or}\ 9\le j\le V}
       \frac{(h-1)!\,T_j(\mathcal L)}{n^3 V^{h-1}}\longrightarrow\infty .
$$
For $j=6$ this includes $\omega(n^3 V)$ prisms. The transfer uses the existing gluing argument for actual lists. No assertion for $j=7,8$ is supplied by (10).
