# Bias thresholds on both incident arcs

[JOINT PROOF, provisional hand proof] Use [vertex signs §§1–2](vertex-signs.md), in the full half regime with $N=o(n^3)$ and $K_+=o(1)$ at output $Y$. We allow the skew sign to be zero below a threshold. This gives an upper integral for the whole distribution of the input bias at each vertex. It improves the moment estimate even though the Gram law is tilted.

## 1. The conditional tail inequality

Retain the clipped skew $d_{ij}$, $D_i=\mathbb E_j |d_{ij}|$, $c_i^2=\mathbb E_j(1-d_{ij})d_{ij}^2$ and $\epsilon_i=\mathbb E[|M|-1/3\mid i]$. We can clip $c_i$ to one with negligible mean error since its square is the local squared Hilbert–Schmidt norm up to vanishing mean error. For $0\le c,p\le1$ define the concave function of $p$
$$
   B_c(p)=\min\left(\frac p3,\,
                  \frac{2p-p^2+c(3p-p^2)/2}{6}\right).
$$
For each fixed $0\le t\le1/3$, in mean positive excess over $i$,
$$
  \boxed{\quad\mathbb E_j (|d_{ij}|-t)_+
         \le \epsilon_i+\max_{0\le p\le1}(B_{c_i}(p)-tp).\quad}     \tag{1}
$$
In particular all tests here are on the full cycle law. We do not rerun the conditional sign comparison on cycles of a thresholded subgraph.

Let $R_{ij}=1_{\{|d_{ij}|>t\}}$, $T_{ij}=R_{ij}\operatorname{sign}(d_{ij})$. Thus $R$ is symmetric, $T$ skew and the entries are $0,\pm1$. Write $p=\mathbb E_j R_{ij}$, $r=\mathbb E_j T_{ij}$ at a given vertex $i$. Use $S_i=\mathbb E_j R_{ij}|d_{ij}|$. In the cycle law the two incident tilts cancel in
$$
      S_i=\mathbb E[M(T_{ki}+T_{ij})/2\mid i]+o_{L^1(i)}(1).
$$
Also $S_i\le p/3+\epsilon_i$ up to the same error by applying conditional Jensen to $(|M|-1/3)_+$ on both arcs and averaging the two tilts. The following identity is exact,
$$
 |T_{ki}+T_{ij}|=R_{ki}+R_{ij}-R_{ki}R_{ij}+T_{ki}T_{ij}.
$$
Use $|M|=1/3+(|M|-1/3)$ and bound the multiplier of the excess by one. The conditional expectation of $R_{ki}+R_{ij}$ is $2p$ up to negligible mean error.

At $i$ let $P_i=\mathbb E_{d\mid i}u_d\otimes u_d$ be the uncentred second moment operator of vertex signs §2.1. In scalar products below $R,T$ stand for the two functions of $j$ at that vertex. By the same closing-arc cut replacement,
$$
   \mathbb E[R_{ki}R_{ij}\mid i]=p^2-\langle R,P_iR\rangle+o_{L^1(i)}(1),
   \quad
   \mathbb E[T_{ki}T_{ij}\mid i]=\langle T,P_iT\rangle-r^2+o_{L^1(i)}(1).
$$
Indeed the incoming mean for the symmetric test is $p+\langle R,u_d\rangle$ and the outgoing one $p-\langle R,u_d\rangle$. For the skew test the incoming mean changes sign. In the first quadratic form replace $R$ by $R-p$ since $\mathbb E_d|\langle\mathbf1,u_d\rangle|=o(1)$ in the actual cell law. All errors are integrated in the full vertex denominator.

Apply Hilbert–Schmidt Cauchy to **one** operator
$(R-p)\otimes(R-p)+T\otimes T$. Its squared norm is
$p^2(1-p)^2+p^2+2r^2(1-p)^2$ since $RT=T$. Hence, with $c=c_i$,
$$
  6(S_i-\epsilon_i)
  \le 2p-p^2+c\sqrt{p^2(1+(1-p)^2)+2r^2(1-p)^2}-r^2
$$
in mean positive excess. When $p\le 3c/(2+c)$ use the linear bound $S_i\le p/3+\epsilon_i$, which gives the smaller term in $B_c$. Above that point $p\ge c$ and $p>0$. Concavity of the square root bounds the increase from $r^2$ inside the root, after multiplication by $c$, by
$c r^2(1-p)^2/(p\sqrt{1+(1-p)^2})\le r^2$.
Finally $\sqrt{1+(1-p)^2}\le1+(1-p)/2$ on the unit interval. This proves $S_i\le B_c(p)+\epsilon_i$ up to the error. Subtract $tp$ and take the supremum to get (1).

## 2. Integrating the tail without dropping the tilt

Define
$$
 F(c)=\frac{16+36c+27c^2-7c^3}{216(2+c)} .
$$
We claim, in mean positive excess, that
$$
 \mathbb E_j\phi(|d_{ij}|)\le F(c_i)+\tfrac23\epsilon_i,
 \qquad
 \boxed{\quad c_i^2\le \tfrac29 D_i+\tfrac13 F(c_i)
                                    +\tfrac43\epsilon_i.\quad}  \tag{2}
$$
Here $\phi(u)=\min(u,1/3)^2+\tfrac23(u-1/3)_+$. Write $p_0=3c/(2+c)$. The right derivative of $B_c$ almost everywhere equals
$$
 b_c(p)=
    \begin{cases}
       1/3 & p<p_0,\\
       (2+3c/2-(2+c)p)/6 & p>p_0 .
    \end{cases}
$$
It is nonnegative and nonincreasing. The maximum in (1) is $\int_0^1(b_c(p)-t)_+\,dp$ by integration up to the last profitable point. Twice the integral of this over $0\le t\le1/3$ equals
$$
   \int_0^1 b_c^2=\frac{p_0}{9}+
       \frac{(2-3c/2)^3-(c/2)^3}{108(2+c)}=F(c).
$$
On the left of (1) the analogous integral at $u=|d_{ij}|$ is exactly $\phi(u)$. The integrated errors vanish by a fixed mesh followed by refinement, since both hinge expressions are uniformly Lipschitz in $t$. This proves the first assertion.

For $d\in[-1,1]$ set $u=|d|$. We use
$$
  (1-d)d^2-\tfrac29 u-\tfrac13\phi(u)+d/9
                  \le \tfrac{10}9(1-d)(u-1/3)_+.                 \tag{3}
$$
With $u^2$ in place of $\phi(u)$, the left side equals $-u(u-1/3)^2$ at $d=u$, and $u(u-1/3)(u+1)$ at $d=-u$. Both suffice through $u=1/3$. Above that point restore $(u-1/3)^2/3$ and divide by $u-1/3$. For the positive sign the gap is $(10/9)(1-u)+(u-1/3)^2$. For the negative sign the gap is $(1-u)(u+11/9)$. Now use the outgoing Jensen inequality of vertex signs §2.2, the negligible signed row mean and the first assertion of (2). The excess coefficient is $10/9+2/9$ as stated. This proves the second assertion.

An unweighted additional consequence, on putting $x^2=\mathbb E_{ij}d_{ij}^2$, is
$$
            x^2\le\mathbb E_i F(c_i)+\tfrac43\mathbb E_i\epsilon_i+o(1).
$$
Indeed $u^2-\phi(u)=(u-1/3)_+^2\le(2/3)(u-1/3)_+$ and the two incident tilts cancel after averaging. The tilted inequality in (2) is local even with arbitrary bounded nonnegative vertex marks.


## 3. Combining the local and global moments

Use the constants
$$
          C=.2546,\qquad B=(1+C)/6=.2091,\qquad
          L(c)=.15(c^2-c/12-1/27).
$$
We have $F(0)=1/27$ and $F'(c)\le1/12$. Indeed $216F'(c)=41-14c-108/(2+c)^2$, bounded above by $69-21(216/14)^{1/3}<18$ by minimizing the two subtracted terms. In the full vertex law $\mathbb E_i c_i^2=x^2+o(1)$ by skew. The last bound in §2 thus gives
$$
                        \mathbb E_i L(c_i)\le .20\mathbb E_i\epsilon_i+o(1).
                                                                    \tag{4}
$$
This charge requires an unrestricted average over the vertices.

Locally, $D_i\le (1+c_i)/6+\epsilon_i$ by [vertex signs (2)](vertex-signs.md). Combining with (2) here gives
$$
    \tfrac{14}9\epsilon_i\ge c_i^2-(1+c_i)/27-F(c_i)/3
$$
up to a vanishing mean error. At $C$ the right side is strictly positive. For $s=c_i-C\ge0$, by the derivative bound it follows that
$$
       \epsilon_i\ge .285s+.64s^2,\qquad
                   D_i\le B+1.59\epsilon_i                        \tag{5}
$$
in mean deficit for the first bound and mean excess for the second. The second bound also holds when $c_i<C$.

Here is the scalar comparison for $0\le w\le.8$,
$$
  wD_i-.80\epsilon_i-L(c_i)
        \le wB-L(C)+.21(w-.60)_+^2+.028(.50-w)_+^2                \tag{6}
$$
up to uniform vanishing mean positive excess. To verify it, put $l=L'(C)=.06388$. After subtracting $wB-L(C)$ the left side is at most
$$
         (w/6-l)s-.15s^2-(.8-w)\epsilon_i.
$$
For $s<0$ this is at most $(l-w/6)_+^2/.60\le.028(.50-w)_+^2$. The ratio of the two linear positive parts on the support of the numerator is largest at zero. For $s\ge0$ use (5). The new linear coefficient $w/6-l-.285(.8-w)$ is negative at $.60$, and at $.8$ it is at most $.348\cdot .20$. Thus its positive part is at most $.348(w-.60)_+$. Drop the additional quadratic loss in (5) and use $.348^2/.60<.21$. This proves (6).

## 4. Transfer to the two profile prices

For $0\le\alpha\le.10$ use the same shifted median profiles $t=(v-\alpha)_+$ as in [joint profiles §3](joint-profiles.md). Set
$$
       g_\alpha(v)=(v-.60)^2-2(\alpha-v)_+\ge0 .
$$
By [vertex signs (5)](vertex-signs.md), $\mathbb E g_\alpha(v)\le2(.60-\alpha-\mathbb E t)$. At every probe
$$
     (t-.60)_+^2\le g_\alpha(v),\qquad
     (.50-t)_+^2\le(25/16)g_\alpha(v).
$$
For the second inequality on $v\ge\alpha$ use $.50+\alpha\le.60$, and below $\alpha$ use $g_\alpha(v)\ge .36-2\alpha\ge .16$.

Let $w_i$ be half the sum of the own row and opposite column means as in joint profiles §3, and let $\bar t$ be its mean in the equal mixture of the two vertex laws. For the upper penalty in (6) use the row cap $.60$ to get a factor $1/4$ before applying Jensen in the column. For the lower penalty use Jensen on the entire price. The sum of both penalties in mixture mean is at most
$$
      2(.21/4+.028\cdot25/16)(.60-\alpha-\bar t)
          \le B(.60-\alpha-\bar t).
$$
Consequently (4) and (6) give, with brackets denoting that mixture,
$$
    \langle w_i D_i-\epsilon_i\rangle
                \le B(.60-\alpha)-L(C)+o(1).
$$
In (4) only the unweighted mean was used. This is why the $.20$ part of the excess is held back in (6).

The remaining steps of [joint profiles (5)](joint-profiles.md) give, for $\beta\ge0$, $\alpha+\beta<1$,
$$
 \boxed{\quad
     S_D\ge A+B\alpha-\alpha r_R-\beta r_D-eJ(\alpha+\beta)
                                -2.867\sqrt{p\theta}-o(1),
     \quad A=1/3-.60 B+L(C)>.208858 .
 \quad}                                                           \tag{7}
$$
At $\alpha=0$, minimizing the cost $\beta r_D+eJ(\beta)$ gives $P(e,r_D)$ by the tangent to $f_4$ at $r_D/e$. For a varying ratio, pass to a subsequence and use a fixed tangent at its limit, approximating price one from below if necessary. At $e\to0$ the term disappears. In particular with no deletion the exponent $1/189$ suffices for positive original mass above any fixed multiple of this power of $v_*$. This follows by the all-tip cap argument of [vertex signs §5](vertex-signs.md), since $189 A^2>2.867^2$. As before $n^{-3}\sum_\omega m(\omega)^2=O(v_*^{1/189})$ therefore forces $\liminf K_+>0$ in the subcubic half regime by increasing the exponent slightly on a contrary subsequence.

For the larger first price of [joint profiles (7)](joint-profiles.md), simply substitute $.2091$ for $.210852$ when $\alpha\ge.39$. The proof there uses (5) here and $1.59(1-.39)<1$. This last change uses only the local part of §3.


## 5. Updated fractions

Under the same assumptions and with the same all-tip cap as in [joint profiles §6](joint-profiles.md), any deletion of at most the tabulated fraction leaves positive original mass with remaining multiplicity above any fixed multiple of $v_*^\gamma$. For the unscored table, use its definitions of $\alpha,\beta,z,y,b_0,u_0$ with $(1000z,1000y)$ below. By (7) and joint profiles (9) the lower bound for the cost fraction is now
$$
      \liminf e\ge
          \frac{A+B\alpha-\alpha/2-b_0}
               {u_0+(\beta-\alpha)/(2-z)+h(y)-b_0}.
$$

| $\gamma$ | parameters | $N=o(n^3)$ | parameters | $N=O(n^2)$ |
| --- | --- | --- | --- | --- |
| $1/10^{10}$ | $527,764$ | $.13749$ | $438,719$ | $.16344$ |
| $1/10^6$ | $533,767$ | $.13577$ | $445,723$ | $.16138$ |
| $1/40000$ | $557,779$ | $.12877$ | $474,737$ | $.15303$ |
| $1/10000$ | $588,794$ | $.11994$ | $510,755$ | $.14251$ |

For the simultaneous condition $Q_\tau>k$, use $\gamma=1/10^6$ and the four affine endpoint tests of joint profiles §6.2 with $B=.2091$. Use the same $(1000x,1000y,10^6s)$ for the first eleven rows as in that table, and $(701,467,98406)$ for the last.

| $k$ | $N=o(n^3)$ | $N=O(n^2)$ |
| --- | --- | --- |
| $1/100$ | $.08561$ | $.11039$ |
| $1/20$ | $.07266$ | $.09485$ |
| $1/10$ | $.05473$ | $.07268$ |
| $4/35$ | $.04924$ | $.06573$ |
| $3/20$ | $.03469$ | $.04697$ |
| $9/50$ | $.02146$ | $.02944$ |
| $49/250$ | $.01380$ | $.01908$ |
| $1/5$ | $.01180$ | $.01635$ |
| $21/100$ | $.00666$ | $.00927$ |
| $11/50$ | $.00129$ | $.00180$ |
| $.221$ | $.00074$ | $.00103$ |
| $.222$ | $.00018$ | $.00026$ |

[DATA] [Checks](check_threshold_signs.py) include 6,001 signed values in (3), 1,001 integral expansions, 360 joint covariance tests of which 269 met the large-mask condition, 2,500 price tests and all eight unscored and 24 scored strict rational margins. The script checks $A=939863033/4500000000$ and $189 A^2-2.867^2=18630895599713623/750000000000000000$. Hand proofs supply the interval bounds and all asymptotic comparisons. The tables make no claim of optimality.

## 6. A second constraint involving the actual deleted score

Use $d_{ij}$ and $q_{ij}$ for the input bias and the conditional probability of agreement of the two signs assigned to the distinguished arc in the first orientation. Let $p_{ij}$ be the conditional probability of three equal signs. Both probabilities condition on the **whole** arc including its matching. In the following inequality the right side is measured in the full arc law, with negligible mean deficit,
$$
            |d_{ij}|\le\min\left(q_{ij},(1-q_{ij})/2+p_{ij}\right).
$$
Indeed for every pair of slots $a,b$ of the cycle the mean of $(s_a+s_b)/2$ on the arc is $d_{ij}$ up to vanishing mean error by [cycle bias (4)](cycle-bias.md). Its modulus is the agreement indicator. The other two agreement probabilities sum to $1+2p_{ij}-q_{ij}$, since exactly one or all three pairs agree.

Multiply the first bound by the retained weight and the second by the omitted weight on the same arc. Average in both orientations, using the full sampling laws and $\langle\Pr(\text{three equal})\rangle=\tfrac32\langle\epsilon_i\rangle$. This yields
$$
      \langle D_i\rangle
          \le S_R+(e-S_D)/2+\tfrac32\langle\epsilon_i\rangle+o(1)
          =1/3+e/2-3S_D/2+\tfrac52\langle\epsilon_i\rangle+o(1).
$$
For example if the original mean tends to $1/3$ and the omitted mass has $S_D=e+o(1)$, the omitted absolute bias vanishes in both orientations. This uses the conditional means before changing the arc law. It is an additional constraint, not used in the numerical tables.

