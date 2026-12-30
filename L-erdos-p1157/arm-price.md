# A one-variable certificate for retained high-score triangles

[JOINT CONSEQUENCE, provisional hand proof] The inputs are [arm baselines §§1–4, 6](ramsey/arm-baselines.md), [rotated arms §§1–4](ramsey/rotated-arms.md) and [arm quarter §§1–4, 6–7](ramsey/arm-quarter.md). We change the multiplier in the same-axis calculation and keep the high-vertex penalty inside the integral. The resulting check needs two one-variable maxima. In the entropy step the small scores and the charge for predicting the remaining high scores use disjoint portions of the retained mass.

## 1. Statement

Use the half regime of [centre split §1](centre-split.md), $K_+^Y=o(1)$ and $N=O(n^2)$. Set $v_*=n/(1+N/n^2)$. In the original law of
$$
                 ((a,s,t),(r,b,t),(r,s,c'))
$$
with all three outer pairs missing, write $\omega=(a,b,c')$, let $m(\omega)$ be its multiplicity and use $Q=Q_Y$ from centre split. Write $M_0=\sum m=(1/8+o(1))n^3$. For every fixed $C>0$ the following holds for each row of the table,
$$
  \boxed{\quad \liminf_n M_0^{-1}
      \sum_{\omega:\,Q(\omega)>\kappa}(m(\omega)-C v_*^\gamma)_+>e .\quad}     \tag{1}
$$

| $e$ | $\kappa$ | $\gamma$ |
|---:|---:|---:|
| $1/4$ | $1/480$ | $1/1750000$ |
| $.252$ | $1/1500$ | $1/17000000$ |
| $.2528$ | $1/12000$ | $1/1100000000$ |

In particular after **any** fractional deletion of at most $eM_0$ occurrences, a positive fraction in the original denominator have both $Q>\kappa$ and **remaining** multiplicity $> C v_*^\gamma$. Scores are always computed in the original host. The deletion can also be effected by removing a fraction $d_0$ of host cells if $3d_0-2d_0^2\le e$, by the pair law in arm quarter §7. The little-oh slack in that conversion is harmless.

For $N=o(n^3)$ with the extra assumption $\limsup h\le1/4000$, where $h$ is the mean absolute deviation of the two arm profiles as in arm baselines (8), we get (1) with
$$
                (e,\kappa,\gamma)=(1/4,1/3700,1/10^8).             \tag{2}
$$
Section 6 using the additional completed marginal improves this to $\limsup h\le1/800$ and $\kappa=1/3500$. This does not give (1) for unrestricted subcubic count. No vanishing assumption on $K_-^Y$ enters either conclusion.

## 2. Inputs and the cap

All scalar inequalities below are in subsequential limits. We recall the relevant inputs to specify the scopes of the row and column limits. On axis $X$ the arm at $i$ has entries $f(j,b)g(j,P_b i)$ for $F(i,b)=1$. Denote the signed column average at $j$ by $d_i(j)$, and average the **absolute** values of the slowly refined block model over its columns to obtain $H_i(j)$. Thus $S_i=\mathbb E_j H_i(j)$, $D_i=\mathbb E_j|d_i(j)|$, $\delta_i=\mathbb E_j|H_i(j)-S_i|$. Use primes for the opposite axis $Z$. Row errors in the next comparisons are allowed in vanishing mean positive excess. We have
$$
 |d_i(j)|\le S_i,\qquad |H_i(j)-S_i|\le S_i/2,\qquad
                        d_i(j)+d_j(i)=o_{L^1}(1).
$$
For an axis $J$ set $s_J=\mathbb E_i S_i$, $d_J=\mathbb E_i D_i$, $h_J=\mathbb E_i\delta_i$, $\epsilon_J=2\pi_J/3$ with $\pi_J$ its probability of a monochromatic sign cycle. For independent uniform $i,j$ let $U=S_i,V=S_j,w=|d_i(j)|$. By rotated arms (8)–(9) and arm quarter §§2–3,6,
$$
 \begin{split}
 \mathbb E(U+V+w-1)_+ &\le 3\epsilon_J+2h_J,\\
 D_i-\mathbb E_j d_i(j)|d_i(j)|
                 &\le U^2+\mathbb E_j(H_i(j)-U)^2.                 \tag{3}
 \end{split}
$$
At quadratic count we use the stronger $h_J=0$, $D_i\le U^2$ in these limits. The second line of (3) uses the column Gram law with the weight $1-d_i(j)$. Its replacement by the unweighted form at quadratic count uses the **rowwise** symmetry from [occupied diagonal §8](occupied-diagonal.md).

Here is a check of the additional bridge to $h_J=0$ in arm baselines §6. In each retained limit the positive atom is absent and every odd moment of the row mean vanishes. By [arm symmetry (14)](arm-symmetry.md) every odd tensor of the columns averages to zero under the divided probability $\lambda$. Its density relative to $\nu$ may be unbounded. Average the kernel on a finite row partition first. The tensor identity permits repeated **sets** among its inputs. Consequently the $\lambda$ average of one row average times any even power of another vanishes. Refinement in $L^1(\mu\lambda)$ and even polynomial approximation give zero also for the product with the absolute value of another row. On three independent samples of a divided coupling, the exchange in arm symmetry (3) now gives $\langle v_b,|v_y|\rangle_\mu=0$ for almost every pair under $\lambda^2$ and hence under $\nu^2$. Both marginals are full after division because the positive atom is absent. Rotated arms (8) therefore gives the constant profile in the limit. The row selection and removal of an arbitrarily small exceptional proportion are as in arm baselines §6. This argument needs no evaluation of an almost-everywhere tensor identity at a repeated point.

Suppose (1) fails on a subsequence. Use a fractional omission $D$ of mass $e+o(1)$ deleting the whole indicated excess on high scores, filling up to $e$ arbitrarily if necessary. Put $R=1-D$, $T=\mathbb E RQ$, and $b_X=\mathbb E D S_r$, $b_Z=\mathbb E D S'_t$. Averages over the two axes are denoted by $s,d,h,b,\epsilon$ respectively. Set $x=s_X$, $y=s_Z$ and $B=1/3-e$. With $T_J$ the retained agreement in each orientation, the cycle comparisons and arm baselines (8) imply
$$
 \begin{gathered}
  T=(T_X+T_Z)/2,\qquad T\ge B+\epsilon,\qquad
            T_J\ge\max(B,s_J-b_J-h_J),\\
  T\le .15(s+d+h)+\tfrac12 s f_4((s-b)/s)+\eta,\qquad
  f_4(t)=t(4-t)/(4+t),\qquad
         \eta=(1-e)\max(\kappa,2.738\sqrt{\gamma}).                \tag{4}
 \end{gathered}
$$
Take the perspective to be zero at $s=0$. In the upper bound apply the posterior estimate only to $R'=R1_{\{Q>\kappa\}}$ of mass $p$. Its own multiplicity is at most $C v_*^\gamma$, hence its entropy charge is at most $2.738\,p\sqrt{\gamma}$ in the limit. The other part costs at most $(1-e-p)\kappa$. The first arm price is independent of the mask. The second price can only increase when using $\mathbb E R S'_t$ in place of $\mathbb E R'S'_t$ and similarly on the other axis, by monotonicity on $[0,1]$. This justifies the common $b$ with the lower bound. If $p\to0$, its contribution vanishes directly.

Use the tangent at $z=.41$ and put
$$
 \rho=.15,\quad a=-1/2+16/(4+z)^2,\quad c=.225+4z^2/(4+z)^2,
                  \qquad k=1-c-a .
$$
Substituting $s\le T+b+h$ in the resulting upper estimate gives
$$
       0\le c b+\rho(d-s/2)-kT+(c+a+\rho)h+\eta .                 \tag{5}
$$
For $\ell_J=\mathbb E(U-1/2)_+$ the two inequalities of arm quarter (7) are
$$
        b\le\min(e,e/2+xy/2),\qquad
        b\le e/2+y\ell_X+x\ell_Z.                                \tag{6}
$$
Indeed $2b\le e+\mathbb E(S_r+S'_t-1)_+$, and these last two entries have product law in the limit before deletion. Bound the hinge at $u,v$ by $uv$ or by $2v(u-1/2)_++2u(v-1/2)_+$. No independence within $D$ is used.

## 3. Large means

Let $b_0=2/5$, $K=k-.225>0$. Suppose $\max(x,y)\ge b_0$. Arm quarter (6) at its price $1/2$, with the correction of §6 there, gives
$$
                 d-s/2\le 1.5\epsilon+1.25 h .
$$
For clarity the pair estimate used here is
$$
        (t-1)w+|U-V|w^2\le (t+w-1)_+/2,\qquad t=U+V .
$$
For $t<1$ use $w\le1/2$ and bound by $w(t+w-1)$. For $t\ge1$ and $w\le1/2$ use $|U-V|\le2-t$ and compare at $t=1,2$ by affinity. For $w>1/2$ and $1\le t\le1+w$ use $|U-V|\le1-w$ and compare at $t=1,1+w$. On $1+w\le t\le2$ use $2-t$ and compare at $1+w,2$. Apply this to (3) after multiplying its second line by $2(1-U)$ and using skew. The squared deviation costs at most $h_J/4$ since $U(1-U)\le1/4$.

Set $b_*=\min(e,(e+xy)/2)$. In (5) use $\epsilon\le T-B$ and $T\ge T_*-h$ where
$$
 T_*=\max\{(x+y)/2-b_*,\
        [\max(B,x-e)+\max(B,y-e)]/2\}.
$$
The resulting necessary inequality is
$$
           0\le c b_*-K T_*-.225B+1.25h+\eta .                    \tag{7}
$$
In fact the total coefficient on $h$ before rounding is at most $c+a+\rho+1.25\rho+K<1.25$.

By symmetry take $x\ge b_0$. If $y\ge b_0$ replace $xy$ by $s^2$ and keep only $T_*\ge s-b_*$. The expression is convex in $s$ up to $\sqrt e$ and decreases thereafter. Check just $s=b_0,\sqrt e$. If $y\le b_0$ allow $b_*=(e+xy)/2$ even beyond the cap. The expression is decreasing in $x$ for either of the two lower bounds for $T_*$, since $(c+K)b_0<K$ and $x>1/3$. Set $x=b_0$. In the second lower bound keep only $(b_0-e+B)/2$. The upper bound increases until $y=B/(1-b_0)$ and then decreases, by the same strict slope comparison. Thus only three values are needed.

## 4. Small means

Assume now $x,y\le b_0$. Use the multiplier $2g(U)$ in the second line of (3), with
$$
 \lambda=23/20,\qquad g(U)=(1-\lambda U)_+,\qquad
 A=.86,\qquad P=1+2A-2\lambda=.42 .
$$
Define $M=(\lambda-1)^2/(4\lambda)$ in the quadratic case, and $M=.01205$ for (2). For $t=U+V$ we have
$$
 (1-g(U)-g(V))w+\Delta
       \le M+A(t+w-1)_+-P(t-1)_+,                                \tag{8}
$$
where $\Delta=0$ at quadratic count and $\Delta=|g(U)-g(V)|w^2$ otherwise. Here $0\le w\le\min(U,V)$, with clipping harmless in the limits.

* If $t\le1$, use $1-g(U)-g(V)\le\lambda t-1$ and $|g(U)-g(V)|\le\lambda(t-2w)$. For fixed $w$ the majorant is increasing up to $t=1-w$ and affine thereafter after subtracting the hinge price. We may check $1-w$ and 1 even if $1-w<2w$, using the affine expression itself. At 1 it suffices that $\lambda-1+\lambda/8<A$. At $1-w$ the quadratic-count expression is $(\lambda-1)w-\lambda w^2$. With the correction it is $(\lambda-1)w-3\lambda w^3$, bounded by $2(\lambda-1)^{3/2}/(9\sqrt\lambda)<.01205$.
* If $t\ge1$, the left side is at most $w$, using $w\le1$ and $|g(U)-g(V)|\le g(U)+g(V)$. This suffices when $t-1\ge w/3$ since $(A-P)/3\ge1-A$. Otherwise bound the left side by $w(\lambda-1+\lambda/3+1/(4\lambda))\le Aw$, using $w|g(U)-g(V)|\le w(1-\lambda w)_+$.

After applying (3), the unused part of $d_J$ has exactly the coefficient $1-g(U)-g(V)$ against $w$ by symmetry. The signed term is bounded by $\Delta$ after averaging by skew. The squared deviation again costs at most $h_J/4$. For $u>0$ put
$$
          D(u)=\frac{u+1/2}{2\lambda}
                         -2(u+1/2)^2 g(u+1/2)\ge0 .
$$
We use $2U^2g(U)\le U/(2\lambda)$, retaining the exact loss $D(U-1/2)$ on $U>1/2$. Let $p_J$ be the mass above $1/2$ under the limiting axis distribution. The two independent copies in that law give $\mathbb E(t-1)_+\ge2p_J\ell_J$. Consequently
$$
 d_J\le s_J/(2\lambda)+M+3A\epsilon_J+(.25+2A)h_J
 -\mathbb E[1_{\{U>1/2\}}D(U-1/2)]-2Pp_J\ell_J .                \tag{9}
$$
No convexity of $D$ across the cutoff of $g$ is needed.

Use the second bound of (6) in (5). For $J=X$ let $v=y$, and for $J=Z$ let $v=x$. The terms involving the upper part of this axis contribute at most
$$
 G(v)=\sup_{0<u\le1/2}
      \frac{[cvu-\rho D(u)/2]_+^2}{4\rho P u}.
$$
Indeed, condition on $U>1/2$ and put $u=U-1/2$. The terms are the conditional average of $p_J(cvu-\rho D(u)/2)-\rho P p_J^2 u$. Maximize over $p_J\ge0$ pointwise, with zero contribution from an empty class. We claim
$$
 G(v)\le .000015+\frac{\rho v}{4}(1-1/\lambda)
                +\frac{k-3\rho A}{2}(v-1/3)_+
                 \qquad(0\le v\le b_0).                           \tag{10}
$$
Convexity of $G$ reduces this to $0,1/3,b_0$. The value at zero is zero. For the other two tests put $H(u)=cvu-\rho D(u)/2$. From $1/\lambda-1/2$ upwards $H$ is affine with negative intercept, so that $[H]_+^2/u$ is nondecreasing. Below that cutoff $H$ is cubic with negative constant, quadratic and cubic coefficients. The derivative of $H/\sqrt u$ has the sign of $2uH'-H$, whose coefficients in increasing order are positive, positive, negative, negative. Equivalently dividing this polynomial by $u$ gives a strictly decreasing function. The roots are in the following rational intervals, respectively,
$$
             [.164120,.164121],\qquad [.190981,.190982].
$$
$H$ is increasing on those intervals, so use the right endpoint for the numerator and left for the denominator. The upper bounds for $G$ including the upper endpoint $u=1/2$ are $.001615922$ and $.002995010$. Both suffice.

Finally $k>3\rho A$ and
$$
 T\ge B+\tfrac12\big[(x-1/3)_++(y-1/3)_+\big]-h .
$$
Using $\epsilon\le T-B$, (9)–(10) in (5), the two terms in $v$ cancel. We obtain the necessary inequality
$$
           0\le c e/2-kB+\rho M+.000030+1.25h+\eta .              \tag{11}
$$
The rounded coefficient on $h$ covers $c+a+\rho+\rho(.25+2A)+k-3\rho A$.

## 5. Margins

The following are upper bounds for the right sides **before** adding $1.25h+\eta$.

| case | (7) | (11) | common negative margin used |
|---|---:|---:|---:|
| $e=.25$ | $-.001577$ | $-.001599$ | $.00157$ |
| $e=.252$ | $-.000655$ | $-.000504$ | $.00050$ |
| $e=.2528$ | $-.000286$ | $-.000066$ | $.000065$ |
| (2) | $-.001577$ | $-.000526$ | $.00052$ |

In the last line use $h\le1/4000$ in upper limit. In every row $1.25h+\eta$ is strictly less than the last column. This rules out the failure subsequence.

[DATA] [Exact checks](code/check_codex_arm_price.py) cover the root brackets, prices and strict margins, bounding $\sqrt e$ from below by $.5,.50199,.50279$ respectively in the decreasing expression. There are also 12,341 grid checks of the pair inequalities. The proof of (8) is for continuous variables. The finite computations do not verify the limiting hypotheses or the posterior charge. Neither a signed centre count bounded away from zero without the indicated alternatives nor a strict half gap is claimed.

## 6. Upgrade using the completed marginal

[JOINT CONSEQUENCE] After the preceding calculation [completed arms §§1–4](ramsey/completed-arms.md) gives a stronger input than (3) at **all** subcubic counts. With the same half and occupied-centre hypotheses, (2) now works for
$$
                          \limsup h\le1/800 .                      \tag{12}
$$
In addition, under (12) one may take $\kappa=1/3500$ with the same exponent. This uses the stronger row inequality only. We do not infer $h=o(1)$.

For clarity, the key marginal argument in the new input can be checked directly. In the notation of arm symmetry, for a typical limiting row $x$ consider the law of $(w_x,w_*)$ under $d\nu/(1-w_*)$. On the lift $(x,b)$ at $d$ this is the restriction of the law of $(v_b,v_d)$ under $\mu$ to $v_d<1$. Indeed the original undivided law was tilted by exactly $1-v_d$. Add the missing part of the **first marginal** relative to the common column law $P$ at second coordinate 1. This is a nonnegative correction since the restricted law came from a genuine lift. This recovers the full joint law uniquely as a function of $x$. The lift has row marginal $(1-m)\mu$, equivalent to $\mu$ on the retained limits by the row endpoint estimate [arm caps (4)](ramsey/arm-caps.md). The distinction between the column atom $P\{1\}$ and the row atom $\mu\{m=1\}$ is essential.

For **uniform** $x$, the average of the restricted laws is $P\otimes P|_{[-1,1)}$, with the restriction on the second variable only, since for each typical column the law of $w_x$ is $P$ and the law of $w_*$ under $\nu$ is $(1-t)dP(t)$. Averaging the correction gives $P\otimes P\{1\}\delta_1$. The product moment of each completed law equals $-m(x)$ by arm symmetry (5). Jensen on each law and then integration give $\int|m|\le(\int |t|\,dP)^2$. Thus $D_i\le S_i^2$ in mean excess by the empirical transfer in completed arms §4. This argument does not divide the mass at 1 or assign a value to an undefined conditional law there.

Use this bound with $M=(\lambda-1)^2/(4\lambda)$ and $\Delta=0$ in (8), keeping $h$ in (3)–(5). Both squared-deviation errors $h_J/4$ in the proof may be dropped. In (7) the resulting coefficient of $h$ is $c+a+\rho+\rho+K=1.075$. In (11) it is $c+a+\rho+2\rho A+k-3\rho A=1.021$. Hence the first line of the table in §5 proves the assertion, since
$$
              1.075/800+(3/4)\max(1/3500,2.738/10^4)<.00157.
$$
The weaker signed calculation is retained above as a separate check that does not invoke completion.
