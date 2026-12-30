# Opposite occurrences on the minority branch of the probe

[JOINT PROOF, provisional hand proof] We work in the unmarked half regime of [incident signs](incident-signs.md) with $N=o(n^3)$ and $K_+=o(1)$ at output $Y$. No restrictions on slice cuts or omitted paths are assumed. The gain over the previous arbitrary deletion bounds is small. Its source is that a retained test carrying an opposite omitted triangle can use a **positive** term, and the error on it can be paid with the actual deficit of the omitted scores.

## 1. Statement

Use the full original law on the $M_0=(1/8+o(1))n^3$ occurrences
$$
     \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $v_*=n/(1+N/n^2)$. For every fixed $C_0>0$, after arbitrary deletion of up to the indicated fraction of this list, a positive fraction of the **original** list survives at tips $(a,b,c)$ with **remaining** multiplicity strictly greater than $C_0 v_*^\gamma$.
$$
\begin{array}{c|c|c}
 \gamma &\text{previous subcubic fraction, incident signs §5}
               &\text{new subcubic fraction}\\ \hline
 10^{-10} & .13808 & .13820\\
 10^{-6} & .13622 & .13636\\
 1/40000 & .12891 & .12912\\
 1/10000 & .12006 & .12025
\end{array}
$$
This is an unscored conclusion. The larger fractions under the extra quadratic count in incident signs §5 still apply. The test here spends the slack from deficient omitted scores and is designed for the general subcubic case.

For general $0\le R_\tau\le1$ let $D_\tau=1-R_\tau$, $p=\mathbb E R$, $e=\mathbb E D$, $S_R=\mathbb E R Q_\tau$, $S_D=\mathbb E D Q_\tau$, $h_D=e-S_D$, and $\theta=\mathbb E R\log^+m_R/\log v_*$ where $m_R$ sums the weights at each tip. At zero weight set the summand to zero. The letter $R$ here denotes the mask. We always use the full occurrence denominator.

## 2. A profile determined before tilting

At independent uniform $z$ write $\chi=H(b,z)$, $x=T_bz$ on activation, $L=g(a,z)$, $Y=2\chi g(x,c)$, $W_\tau(x)=g(a,z)g(x,c)$, $Q_\tau=2\mathbb E_{x\in X} F(x,b)W_\tau(x)$. Terms needing $x$ are zero at inactivity. The two bits are $F(x,s),H(s,z)$. Recall the disagreement profiles
$$
 C_R(a,z)=\mathbb E_{\tau\mid a}2\chi R_\tau 1_{\{\text{bits differ}\}},
 \qquad C_D(a,z)=\mathbb E_{\tau\mid a}2\chi D_\tau 1_{\{\text{bits differ}\}}.
$$
These are in the original row law, clipped to their respective row masses $p_a,e_a$ at negligible integrated cost, as in [joint profiles §1](joint-profiles.md). Their means are $r_R,r_D$ up to vanishing errors, where
$$
 d_{bs}=\frac2n\sum_{x\in A_b} f(x,s)h(s,P_b x),\qquad
             r_J=\mathbb E J_\tau (1-d_{bs})/2\quad (J=R,D).
$$

For opposite occurrences take the second one to be
$$
                 \omega=((k,b,u),(i,s,u),(i,b,w)).
$$
The letters $b,s$ agree with those of $\tau$ in reversed order. In the $10$ test take $x=i,z=w$ and in the $01$ test take $x=k,z=u$. At fixed $b,s,z$ at most one such $\omega$ exists, since the type is given by the bits and the Latin keys reconstruct each case. More explicitly, $w=z$ determines $i$ at $b$ and then $u,k$ at $s,b$ respectively. For $u=z$ we obtain $k,i$ at $b,s$ and then $w$ at $b$. Each actual opposite occurrence gives both tests, with disjoint types by the outer holes. Set $d^*(b,s,z)=D_\omega$ on these tests and zero otherwise.

Define
$$
 \begin{split}
 U(a,z)&=\mathbb E_{\tau\mid a}2\chi R_\tau d^*(b,s,z),\\
 E(a,z)&=\mathbb E_{\tau\mid a}2\chi R_\tau d^*(b,s,z)(1-W_\tau(x)),\\
 r_{RD}&=\mathbb E_{a,z} U(a,z).
 \end{split}
$$
Use the original row marginal in this mean. Clip $U$ into $[0,C_R]$ at negligible cost. Then
$$
 \boxed{\quad \mathbb E E(a,z)\le h_D+o(1),\qquad
    r_{RD}=r_D-\tfrac12\mathbb E_{b,s}\ell_{bs}\ell_{sb}+o(1),\quad}        \tag{1}
$$
where $\ell_{bs}=(1+d_{bs})\mathbb E[D\mid b,s]$ with the clipped skew convention in [joint profiles §5](joint-profiles.md).

For the first inequality interchange the two occurrences. The reverse tests are at $a$ and $r$ in order. Their product $W$ agrees with the forward product up to $o(n^4)$ failures by [tip costs §7](tip-costs.md). Indeed $g(i,c)=g(k,t)$ and $g(a,u)=g(r,w)$ by the two flips in each case. At the reverse occurrence the forward choices map injectively into the active tests, so dropping the forward $R$ bounds the mean loss by
$\mathbb E D_\omega(2|A_s|/n-Q_\omega)=h_D+o(1)$. For the second assertion the two tests have total weight $4/(nM_0)$ per opposite pair before masks. The ordered label pair density is $1+d_{bs}+o_{L^1}(1)$ and the reverse density is $1-d_{bs}+o_{L^1}(1)$. Summing first with forward weight one gives $r_D+o(1)$ and subtracting the two-omitted term gives (1). The factors of two come from $4M_0/n^3=1/2+o(1)$.

Write $G_0(a,z)=(D_a+D'_z)/2$ for the absolute bias profile of joint profiles. The two bounds on the retained channel in original row units are
$$
 \begin{split}
 L\mathbb E_{\tau\mid a} RY &\ge -\min\{C_R,G_0+C_D\},\\
 L\mathbb E_{\tau\mid a} RY &\ge -C_R+2U-E(a,z)
 \end{split}                                                        \tag{2}
$$
up to negligible integrated negative excess. The first is joint profiles (1). For the second use the linear contribution $(f(x,s)+h(s,z))/2$ on the equal bits. There $W$ dominates that expression by the occupied comparison, and on the disagreements the linear contribution is zero. Its aggregate is negligible by the linear cuts at fixed $a,b$ even after weighting by $R_\tau$. On a disagreement use
$$
             W\ge -1+2d^*-d^*(1-W)
$$
by $0\le d^*\le1$. This proves (2). The profile $U$ has a common finite list of row approximants at each fixed $L^1(z)$ precision. It factors through $(b,s)$ with second factor $2H(b,z)d^*(b,s,z)$ independent of $a$, exactly as for [label cycles (14)](label-cycles.md). The first factor is bounded on rows of original size at least $n^2/16$ by the key $a,b,s$. No finite list of approximants for $E(a,z)$ is used.

## 3. Allocating a fraction of the opposite response

Take $0<2\rho\le\alpha\le .10$, $\beta\ge0$, $\alpha+\beta<1$, and $k>0$. Use $J$ from [joint profiles §2](joint-profiles.md). For each row maximize
$$
          \mathbb E_z\left[(v-\alpha)_+G_0-2\rho v U\right]           \tag{3}
$$
over $0\le v\le1$ satisfying
$$
 \mathbb E v\le.60,\qquad
 \mathbb E(v-.60)^2\le2(.60-\mathbb E v).
$$
Write $P_a$ for this maximum. Then
$$
 \boxed{\quad S_R\le \mathbb E_a P_a +\alpha r_R+\beta r_D
            +eJ(\alpha+\beta)+k h_D+\frac{12\rho^2}k p
            +2.867\sqrt{p\theta}+o(1).\quad}                       \tag{4}
$$
The same inequality holds after transposition. Both $r_{RD}$ and the bound on the error integral in (1) are unchanged up to vanishing errors by the same label law and symmetry of the score.

Here are the changes in the proof of [joint profiles (2)](joint-profiles.md). First use a row version with the maxima in (3), the row means of $C_R,C_D,E$, the row masses $p_a,e_a$ and charge $\theta_a$. As in [baseline deficit §2](baseline-deficit.md), if a positive mass violates the row inequality by a fixed margin, take positive lower retention and bin all these scalar costs before the optimizer. In particular $P_a\ge0$ by the zero test. Use common row approximants for $G_0,C_R,C_D,U$ at precision chosen after the opposite probability cutoff. All errors in these approximants can be sent to zero in the tilted comparison by taking this precision small at fixed lower retention and cutoff. Use the actual $E$ at each row, keeping only the bin bound for its integral. The light posterior selection, centring by the median and complementary response difference have the same cost as [median tilts §4](median-tilts.md). In particular the row channels to $(b,c)$ are unchanged, and the light posterior atoms permit the activation tests.

At a message and probe let $\nu=\mathbb E[L\mid\text{message},z]$, let $\xi_z$ be the median, and use $s_0=\operatorname{sign}(\nu-\xi_z)$ with balanced ties. Write $V=|\nu-\xi_z|$, $v(z)=\mathbb E_{\rm message} V$, $p_-=(1-s_0\nu)/2$, $q=\min(p_-,1-p_-)$. For the term $V s_0 y_{-s_0}$ in the shifted identity, $y_{-s_0}$ is the output mean conditional on $L=-s_0$. Apply the second line of (2) to weight
$$
                         m=\min(\rho V,kp_-)
$$
and its first line to weight $V-m$. In fact $V s_0 y_{-s_0}$ uses an upper bound on $-LY$ on that branch. When returning to the original row denominator the integrated error from the second line costs at most $k$ times the upper endpoint of the bin of $\mathbb E_z E(a,z)$, up to arbitrarily small bin errors. This follows from $m\le kp_-$ cancelling the conditioning, followed by averaging over the light row law. Divisions by $p_a$ can be replaced by a common reciprocal to arbitrary accuracy on the bin, also for signed terms since the integrands are bounded at fixed lower retention. Outside the probability cutoff the bounded terms cost a vanishing amount as the cutoff decreases by [hidden centres (7)](hidden-centres.md).

For fixed $z$ let $\bar m$ be the message mean of $m$. We have $\bar m\le\alpha$, and for any nonnegative $X,Y_0$,
$$
          \bar m X+(v-\bar m)\min(X,Y_0)
                    \le \alpha X+(v-\alpha)_+ Y_0 .
$$
Use $X=C_R$, $Y_0=G_0+C_D$ and keep the term $-2\bar m U$ from the second line of (2). The scalar $v$ is at most one by the median minimizing absolute deviation. The price for replacing $\bar m$ by $\rho v$ in this negative term is at most
$$
       2p_a \mathbb E(\rho V-kp_-)_+
               \le 12 p_a\rho^2/k+o(1).                            \tag{5}
$$
Indeed $V=1-s_0\xi_z-2p_-\le 2(1-p_-)$, so bound the hinge by $(2\rho-(k+2\rho)q)_+$. If its positive set has mass $u$, the integral of $q$ there is at least $u^2/(6+u)-o(1)$ by [hidden centres §3](hidden-centres.md). Consequently the hinge integral is at most
$$
       \frac{12\rho u-ku^2}{6+u}+o(1)\le 6\rho^2/k+o(1).
$$
This uses $U\le p_a$ in (5), not the smaller average of $U$. Finally $(v-\alpha)_+ C_D\le\beta C_D+e_a(v-\alpha-\beta)_+$. The hinge costs $J(\alpha+\beta)+o(1)$ by [joint profiles (3)](joint-profiles.md). The actual profile satisfies the two constraints of (3) up to vanishing errors by median tilts, and scaling toward zero to enforce them changes the signed cost by $o(1)$. Send the profile precision, cutoff and bin errors to zero as in joint profiles. Average the resulting row bound and use Cauchy and (1) to obtain (4).

## 4. Paying for the variation of the median profile

Use [incident signs §4](incident-signs.md) with $s=\mu=0$ in its price notation. For clarity write all the required parameters here. Let $t\ge0,\lambda>0$ and take $k=1-3t/2>0$. Put
$$
 \begin{split}
 C&=.2546,\quad B=(1+C)/6=.2091,\quad b=.60-\alpha,\quad W=b+.20,\\
 L(c)&=\tfrac34\lambda(c^2-c/12-1/27),\quad l=L'(C),\quad d=l^2/(3\lambda),\\
 Z(w)&=k-\lambda-w,\quad K(w)=(w-t)/6-l-.285 Z(w),\\
 K^+&=\frac{(5K(W)_+)^2}{3\lambda+2.56Z(W)},\qquad
 K^-=\max\{d/(b-t)^2,(Bt+d)/b^2\},\\
 \eta&=B-2\max\{K^+/4,K^-b^2/(.36-2\alpha)\}.
 \end{split}
$$
Require
$$
 Z(W)\ge0,\quad K(b)\le0,\quad l\le(b-t)/6,\quad
 2(t+d/B)<b,\quad \eta>0,
 \qquad 0<g_*\le\min\{1.20\rho-2\rho^2/\eta,\ \eta(.36-2\alpha)/2\}.      \tag{6}
$$
The letter $g_*$ is a scalar gain. We claim
$$
 \begin{split}
 k S_D\ \ge\ &(1-t)/3-B(b-t)+L(C) -te/2
              -\alpha r_R-\beta r_D+g_* r_{RD}\\
       &-eJ(\alpha+\beta)-k h_D-12p\rho^2/k-2.867\sqrt{p\theta}-o(1).
 \end{split}                                                        \tag{7}
$$
To check the substitution, average (4) and its transpose with their separate maximizing profiles. Apply [incident signs (9)](incident-signs.md) with $u=(v-\alpha)_+$ and $w$ the vertex prices there. The added term $-2\rho v U$ is left outside the vertex estimate. As in that proof the two tails of the integrated penalty are supported separately, and together are bounded by
$$
 \frac{K^+}4(u-b)_+^2+K^-(b-u)_+^2
       \le \tfrac12(B-\eta) G(v),\quad G(v)=(v-.60)^2-2(\alpha-v)_+ .
$$
The integrated value of $G(v)$ is at most $2(b-\mathbb E u)$ and $G(v)\ge0$. The linear part of (9) pays $B(\mathbb E u-t)$. Thus relative to the old upper bound $B(b-t)$ there is at least $\eta\mathbb E G(v)/2$ available in addition to the signed gain. Pointwise
$$
                   \eta G(v)/2 + 2\rho v U \ge g_* U .
$$
Above $\alpha$ use $0\le U\le1$ and complete the square at $.60$, paying at most $2\rho^2 U^2/\eta$ against $1.20\rho U$. Below $\alpha$ use $G(v)\ge .36-2\alpha$. The mean of $U$ is $r_{RD}$ in either orientation. All other terms are those of incident signs (8), giving (7). In particular the chosen $k$ makes $k(S_D+h_D)=ke$ exactly.

## 5. The two orders at a label pair

Take $0<z_0,y<1$ and put
$$
 j(y)=32/(4+y)^2-1,\qquad
 \alpha=(j(y)-g_*)(1-z_0)^2/2,\qquad \beta=j(y)-\alpha,\quad
 M=\beta-\alpha-g_*,\quad K=M/(2-z_0).
$$
In addition to the prior tests require $M>0$ and $2g_*\le z_0(\beta-\alpha)$. Then
$$
             \alpha r_R+\beta r_D-g_* r_{RD}
                      \le \alpha/2+K e+o(1).                       \tag{8}
$$
In fact, by (1) and $r_R+r_D=(1-\mathbb E d_{bs}^2)/2+o(1)$, pair the two orders at $v=|d_{bs}|$. Write $a_+=\ell_{bs}$ on the positive order, $a_-=\ell_{sb}$ there, so $0\le a_\pm\le1\pm v$. The required pointwise inequality is
$$
 \frac M4\big((1-v)a_++(1+v)a_-\big)+\frac{g_*}2a_+a_-
                       \le \frac\alpha2 v^2+\frac K2(a_++a_-).
$$
It suffices to check corners by separate affinity. When both orders are full, the left side is $(\beta-\alpha)(1-v^2)/2\le K$. With one order full the more costly excess is on the negative order, since the first term agrees and the mass there is smaller. On that order the right minus the left is
$$
      \frac\alpha2 v^2-\frac M4(1-v)(1+v-2/(2-z_0))
                       =\frac{M+2\alpha}4(v-z_0)^2.
$$
Here $M/\alpha=2z_0(2-z_0)/(1-z_0)^2$. The zero corner is immediate. This step keeps the exact product on opposite omitted occurrences. Bounding it by a sum of squares prematurely would lose part of the improvement.

## 6. Parameters and arbitrary deletion

On the entire original list take $T=\lfloor C_0 v_*^\gamma\rfloor$ and $R_\tau=\min(1,T/m)$ using the full multiplicity $m$ at its tip. Put
$$
     b_0=2.867\sqrt\gamma+12\rho^2/k,\qquad
     h(y)=8y^2/(4+y)^2=J(j(y)).
$$
Then $\theta\le p(\gamma+o(1))$. Apply (7) and (8) and substitute $p=1-e$. With positive denominator the result is
$$
       \liminf e\ \ge\
       \frac{(1-t)/3-B(b-t)+L(C)-\alpha/2-b_0}
            {1-t+K+h(y)-b_0}.                                   \tag{9}
$$
The following rows give $10^5(z_0,y,t,\lambda,\rho,g_*)$ in the order of §1.
$$
\begin{array}{rrrrrr}
50702&75203&8372&12465&364&370\\
51541&75654&7886&12989&388&404\\
54834&77418&0&24062&504&571\\
57938&78947&0&23446&479&545
\end{array}
$$
For each choice the ratio strictly exceeds the displayed new fraction. Exactly $e=M_0^{-1}\sum_\omega(m(\omega)-T)_+$. Each actual deletion reduces this numerator by at most one. Every remaining tip above $T$ contributes at most its remaining multiplicity, proving §1 with the strict test also when the unrounded threshold is an integer. In particular $D$ throughout §§2–5 can be a fractional function on tips different from the subsequent actual adversarial deletion.

## 7. Checks and limits

[DATA] [Checks](check_opposite_charge.py), seed 1157507, verified the four sets of rational parameters, including all margin and slope conditions, with 6,012 variance price tests, 8,016 opposite corners and 1,600 branch mixtures. The strict slack for $.13636$ is about $3.34\cdot10^{-6}$, so the five-decimal parameters above matter. On 95 nonempty partial boards the checks reconstructed both types of mixed probes, verified reverse injectivity and charged the exact difference in the two products. Of 584 mixed probes, 274 had different forward and reverse products, explicitly retained as finite errors. These arbitrary boards are not examples satisfying the asymptotic assumptions.

The argument still has two losses. The profile of the switched errors is used only through its mean in (1). In (5) the hinge sees the whole retained row mass, even though the relevant columns are weighted by $U$. Neither loss can be removed simply by substituting a global average on the opposite branch. No proof of the unrestricted quarter-deletion tail or either general centre gap is claimed.
