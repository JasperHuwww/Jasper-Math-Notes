# A quantitative charge on the two multiplicity scales

[JOINT PROOF, provisional hand proof] The inputs are [central residuals §§2–3](central-residuals.md), [two heads §§2–4](two-heads.md), [centre split §2](../centre-split.md) and [tip incidence (16)](tip-incidence.md). We give finite coefficients in a range where the adjacent singular heads may each have only a fraction of the full energy. The same probe error is charged once for the two heads. The low end has an additional saving from centering against the actual score.

## 1. Statement

Use the half regime, $N=o(n^3)$, $K_\sigma^Y=o(1)$ for either fixed sign, with the three shadow signs $f,g,h$. Use normalized singular values $\lambda_i(D)$ of $D/n$, $B_D(v)=\sum_{i\le\lceil v\rceil}\lambda_i(D)^2$ with zero padding. Write the triangles with three missing outer pairs as
$$
          (a,s,t),\quad (i,b,t),\quad (i,s,c).
$$
Keep any list of survivors by arbitrary occurrence deletion. Write $m$ for the surviving multiplicity at $(a,b,c)$, with the full original count $M_0=(1/8+o(1))n^3$ as denominator throughout. On a probe $p\in A_b$ use $z=P_b p$, $X=\sigma g(p,t)$, $W=g(p,c)g(a,z)$ and $Q=(2/n)\sum_{p\in A_b}W$. Put $q=\min(1,Q_+)$.

Take any common separated rank $k$ of $f,h$, i.e.
$k(\lambda_{k+1}(f)^2+\lambda_{k+1}(h)^2)=o(1)$, $1\le k\le n$.
Write $D,L$ for these two leading projections at entry scale. Put
$$
 x=B_f(k),\qquad y=B_h(k),\qquad w=(x+y)/2,\qquad
 e_{bs}=\frac2n\sum_{p\in A_b}D(p,s)L(s,z),\qquad
 \theta_{bs}=\frac{x+y+2e_{bs}}4,\qquad \phi_{bs}=w-\theta_{bs}.
$$
Here and below we may replace $e$ by the skew part clipped to $[-\sqrt{xy},\sqrt{xy}]$. This changes the statistics by $o(1)$ in absolute pair mean and in absolute occurrence mean, by the separated rank estimates. In particular $\phi_{bs}=\theta_{sb}$. Write $\alpha_{bs}=(1+d_{bs})/2$ with the clipped skew version of the full mixed product from [one mask §1](one-mask.md). Then
$$
    0\le\theta_{bs}\le\alpha_{bs}+o_{L^1}(1),\qquad
    0\le\phi_{bs}\le 1-\alpha_{bs}+o_{L^1}(1).                    \tag{1}
$$

For any $A=A_n\to\infty$ define
$$
     b=B_g(Akm),\qquad c_*=B_g(Akn/m),\qquad
     J(v,q)=\left(\sqrt v(1-q)-\sqrt{2q(1-q)(1-v)}\right)_+^2 .
$$
Uniformly over the deletion, in mean positive deficit divided by $M_0$,
$$
 \boxed{\quad
       b\ge q^2+J(\theta_{bs},q),\qquad
       c_*\ge J(\phi_{bs},q),\qquad
       b+c_*\ge q^2+J(w,q).
       \quad}                                                     \tag{2}
$$
In the last inequality the prescribed $k$ may be replaced everywhere by **any** rank $r\ge1$ without assuming separation, with $w=(B_f(r)+B_h(r))/2$. Indeed take a separated $k$ between $r$ and $\lceil A^{1/3}r\rceil$ by summing $k\lambda_{k+1}^2$ over dyadic ranks, stopping at $n$ if necessary. Use multiplier $A^{1/3}$ and monotonicity on both sides. Integer rounding is absorbed by the spare power.

On small-score lists the first two bounds become $b\ge\theta_{bs}$ and $c_*\ge\phi_{bs}$ in these units. In particular on **any** dense small-score list at least one of the two outer heads must contain at least $w/2-o(1)$ energy at almost every occurrence. The two ranks can differ substantially. Bounding only the smaller rank this way is unjustified.

## 2. Probe identities and the two projections

Use brackets for uniform probability on $A_b$. Exceptional matching sizes cost negligible occurrence mass by cut concentration of $F$, and on typical matchings the brackets can equivalently use $2/n$ with vanishing errors for tests of bounded mean absolute value. Below all scalar comparisons can be read in absolute mean or mean positive excess in the original denominator. Put
$$
  V=(f(p,s)+h(s,z))/2,\quad Z=(f(p,s)-h(s,z))/2,\quad
  P=(D(p,s)+L(s,z))/2,\quad R=(D(p,s)-L(s,z))/2 .
$$
Then $\langle V^2\rangle=\alpha+o(1)$ and $\langle Z^2\rangle=1-\alpha+o(1)$. By [two heads §2](two-heads.md),
$$
 \begin{split}
 \langle P^2\rangle&=\langle PV\rangle+o(1)=\theta+o(1),\\
 \langle R^2\rangle&=\langle RZ\rangle+o(1)=\phi+o(1).
 \end{split}                                                       \tag{3}
$$
Indeed subtracting the heads leaves restricted tails, whose pairings with either head vanish in absolute pair mean by the rank bound. These formulas imply (1) by Cauchy. The means of $P,R$ tend to zero in absolute mean by the individual cuts and vanishing operator norms. For any $p,b,s$ probe function of bounded normalized column norm for each $b,s$, multiplying by $X$ gives vanishing bracket in absolute occurrence mean by the cut of $g$ in operator form. Use the distinct $t$ at fixed $b,s$ and test by the signs of the bracket values.

Define the baseline $W_0=V+XZ$, a sign. By [centre split (3)](../centre-split.md) and its baseline counts,
$$
       \langle W_0\rangle=o(1),\qquad \langle W\rangle=q+o(1),
       \qquad \langle W W_0\rangle=1-q+o(1).                       \tag{4}
$$
Indeed the $W_0=1,W=-1$ errors are negligible and the discrepancy in the means therefore counts twice the other mismatches. By (3) and the $X$ test,
$$
       \langle P W_0\rangle=\theta+o(1),\qquad
       \langle XR W_0\rangle=\phi+o(1).
$$

For $s_1=\langle PW\rangle$ and $s_2=\langle XR W\rangle$ we claim
$$
 \boxed{\quad
       |s_1|\le\sqrt{\theta(b-q^2)_+}+o(1),\qquad
       |s_2|\le\sqrt{\phi c_*}+o(1),\qquad q\le b+o(1).
       \quad}                                                     \tag{5}
$$
The last estimate is [tip incidence (16)](tip-incidence.md). Here the first two bounds concern the individual occurrences. To prove the first, bin $b$ into fixed intervals of width $\epsilon$ and use the largest surviving multiplicity $U$ in each bin. If $AkU<n$, choose a separated rank $l$ for $g$ between $\lceil kU\rceil$ and $\lceil AkU\rceil$. Use $G_l$ for its leading projection at entry scale. Replace $W$ in both $\langle PW\rangle$ and $\langle W\rangle$ by $G_l(p,c)g(a,z)$. Indeed at fixed $a,b$ the test in $p,s$ has rank at most $2k$ or one and bounded normalized Frobenius norm, even with arbitrary signed occurrence weights on the columns. The repeated tail has probability operator norm at most $\sqrt U\lambda_{l+1}(g)$. Thus the replacement costs $o(1)$ in absolute occurrence mean. By [pivot transfer (2)](pivot-transfer.md) the new vector has squared norm $B_g(l)+o(1)$ in absolute mean, using the bounded loads of $b,c$. Subtract its mean $q+o(1)$ and use $\langle P\rangle=o(1)$. If $AkU\ge n$, use the full sign directly. In both cases the squared norm used before centering is bounded by the top of the bin up to a vanishing mean error.

For the other test bin $c_*$ and take the smallest surviving multiplicity $T$ in the bin. At fixed $a,b$, the test $RW$ on the selected columns $s$ has rank at most $2kn/T$ and bounded normalized Frobenius norm. Each of the distinct $c$ appearing in the bin had at least $T$ columns before the bin selection. Use the injection $t=P_s a$, and replace $X$ by $\sigma G_l(p,t)$ with a separated rank from $\lceil kn/T\rceil$ to $\lceil Akn/T\rceil$, or the full sign when available. The restricted squared norm now uses $b,t$ and is bounded as before. No centering with $q$ is asserted on this second projection. Let $\epsilon$ go to zero to give (5).

## 3. One error for both scales

There is a point to check for unbounded projections. We need an upper bound $w+o(1)$ for the squared norm of the **joint test** $P+XR$, for which the cross term contains $X D^2$ and $X L^2$. A cut estimate against such weights would require extra justification. Instead truncate each of $P,R$ to zero above absolute value $M$ for a fixed large $M$. The loss in each first moment against a bounded test is $O(1/M)$ on typical matchings by (3) or the separate column bounds. Their squared norms can only decrease. The mixed product of the truncated vectors is bounded, so its pairing with $X$ is negligible in absolute occurrence mean. Taking $M\to\infty$ sufficiently slowly thus produces a joint vector $T$ satisfying
$$
 \langle T\rangle=o(1),\quad \langle T^2\rangle\le w+o(1),\quad
 \langle T W_0\rangle=w+o(1),\quad
 \langle T W\rangle=s_1+s_2+o(1).                                \tag{6}
$$
The rank projections in (5) were tested **before** this truncation. For the individual tests one may use $P$ or $XR$ without truncation in (6), replacing $w$ by $\theta$ or $\phi$.

For any of these three tests write $v$ for its respective energy. By (4) the squared distance of $W$ from $q+(1-q)W_0$ is $2q(1-q)+o(1)$. The squared distance of the test from $v W_0$ is at most $v(1-v)+o(1)$. Subtract these two linear parts before applying Cauchy. This gives
$$
       \langle T W\rangle\ge v(1-q)-\sqrt{2q(1-q)v(1-v)}-o(1).
$$
For the joint test the upper bound from (5) is at most $\sqrt{w((b-q^2)_++c_*)}+o(1)$ by Cauchy. Combine and square to obtain (2), and use the individual bounds the same way. To avoid dividing by a vanishing $v$, pass to limiting tuples of the bounded statistics where all errors vanish. At $v=0$ the claims follow from $q\le b$, and continuity gives the stated comparisons in mean deficit.


## 4. Inverting the low test

For $0\le p\le b\le1/2$ put
$$
     U(b,p)=\left(\frac{\sqrt{b-p^2}
                      +\sqrt{2p(1-b)/(1-p)}}{1+p}\right)^2 .
$$
On any selected occurrences with $b\le b_0<1/2$ and $q\le p_0\le b_0$ up to vanishing mean excess, (2) implies
$$
       \theta\le U(b_0,p_0)+o(1),\qquad
       U(b_0,b_0)=\frac{b_0(\sqrt{1-b_0}+\sqrt2)^2}{(1+b_0)^2}.
                                                                    \tag{7}
$$
This uses the original denominator. In particular $U(b_0,0)=b_0$. With no separate score information take $p_0=b_0$ since $q\le b+o(1)$.

Indeed for fixed $q\le b_0$ solve
$$
             (1-q)\sqrt\theta\le
                        \sqrt{b_0-q^2}+\sqrt{2q(1-q)}\sqrt{1-\theta}.
$$
The equality root on $[0,1]$ is $\theta=U(b_0,q)$, since $b_0\le1/2\le(1-q)^2+q^2$. The left side increases and the right decreases with $\theta$. To check monotonicity of $U(b,p)$ in $p$ at fixed $b$, differentiate its square root in the interior. After clearing positive factors and squaring two nonnegative terms one needs
$$
  (b-p^2)(1-b)(1-p+2p^2)^2-2p(1-p)^3(p+b)^2\ge0.
$$
This is concave in $b\in[p,1/2]$. At its two endpoints the expressions, with $t=1-2p$, are respectively
$$
       t^2(1-t)(1+t)^2(3-t)^2/32,\qquad t^3(3-t)^2/16.
$$
Continuity includes the endpoints. This proves (7).

## 5. Original mass and the cost of truncation

For an arbitrary rank $r\ge1$ and integer $T\ge1$, possibly varying, assume
$$
 \liminf_n(B_f(r)+B_h(r))/2\ge w_0,\qquad
 \limsup_n B_g(A r T)\le b_0<1/2,\qquad
 \limsup_n B_g(A T)\le p_0\le b_0                                  \tag{8}
$$
for some $A\to\infty$. The last condition is automatic at $p_0=b_0$. Set $u_0=U(b_0,p_0)$. If $w_0>2u_0$, then
$$
 \boxed{\quad\liminf_n\frac{1}{M_0}
           \sum_{\omega}(m_{\rm orig}(\omega)-T)_+
                          \ge w_0-u_0 .\quad}                    \tag{9}
$$
Consequently after deleting at most $\delta M_0$ occurrences, at least $(w_0-u_0-\delta-o(1))M_0$ survivors have **remaining** multiplicity greater than $T$. In particular this is a bound on the unscored deletion cost.

Choose a common separated $k$ between $r$ and $\lceil A^{1/3}r\rceil$ as in §1 and use a multiplier $A^{1/3}$. Its $w$ is at least $w_0-o(1)$. On any survivors at $m\le T$, (7) gives $\theta\le u_0$ up to vanishing excess. For the score cutoff use [tip incidence (16)](tip-incidence.md) at the surviving $m$. For a fixed sufficiently small $\epsilon>0$, each unordered pair has at most one order with $\theta\le u_0+\epsilon$ since the two orders sum to $w$. When there is such an order, the other has $\theta\ge w-u_0-\epsilon$, hence $\alpha\ge w-u_0-\epsilon$ up to vanishing errors by (1). In the original law the two orientation weights are $2\alpha,2(1-\alpha)$ relative to uniform ordered pairs by [reverse words §5](../reverse-words.md). Thus even counting all original occurrences on the allowed order gives at most $1-w_0+u_0+\epsilon+o(1)$ of the total mass. The diagonal is negligible. Let $\epsilon$ decrease.

Apply this conclusion to the list obtained by retaining $\min(m_{\rm orig},T)$ entries at every tip, which is an allowed prior deletion. This proves (9). Each subsequent deletion costs at most one unit of excess, even at a partially retained tip. In the case $p_0=0$ one may assume just $B_g(T)=o(1)$ in the last condition by slowing $A$.

**Numerical examples.** If the adjacent heads capture mean energy at least $1/2-o(1)$, and the outer head in (8) is at most $.04+o(1)$, we have $u_0<.212$ even with $p_0=.04$. After arbitrary quarter deletion the remaining multiplicity exceeds $T$ on at least $.038 M_0$ occurrences eventually. For the numerical comparison use $U(1/25,1/25)=(74+40\sqrt3)/676$ with $\sqrt3<1.7321$. If $B_g(T)=o(1)$, the same $w_0=1/2$ allows every $b_0<1/4$, with lower limit at least $1/4-b_0$ after the deletion. These hypotheses require neither adjacent approximation to have vanishing error.

When $k$ itself is separated and its head energies are known separately, a further lower bound is
$$
          \theta,\phi\ \ge\ (\sqrt{x}-\sqrt{y})^2/4.               \tag{10}
$$
Thus if the lower limit in (10) is strictly above $u_0$, (9) holds with right side one at $r=k$ even without $w_0>2u_0$. If also $\limsup B_g(Akn/T)$ is strictly below that lower limit, the high test of (2) forces a fixed strictly positive score above $T$ outside negligible mass. By (10), for example, $x\to1/2$, $y\to0$, $b_0=p_0=.02$ and $\limsup B_g(Akn/T)<1/8$ suffice, since $U(1/50,1/50)=1/9<1/8$. No assertion is made that such spectral profiles are attained.


## 6. A scored version on the selected orders

Keep (8) and $w_0>2u_0$. To restrict (9) to orders with $\alpha\ge d$, take $0<d<\min(1/2,w_0-u_0)$. In the proof choose those orders with $\theta>u_0+\epsilon$ and $\alpha\ge d$. When only one order passes the first threshold it has $\alpha\ge w_0-u_0-\epsilon-o(1)$ outside negligible pairs. When both orders pass that threshold and one fails the second, the other only has the guarantee $\alpha\ge 1-d$. Thus use the lower bound
$$
             \min\{w_0-u_0,1-d\}                                \tag{11}
$$
up to a loss tending to zero as $\epsilon\downarrow0$. This proof concerns the original mass of the selected orders. After deletion of at most $\delta M_0$, subtract $\delta$ and discard the negligible mass with remaining $m\le T$ on the selected orders, by (7).

Suppose also $T\ge c n/v_*^\xi$ with $c>0$, $0<\xi<\Gamma(d)$, $v_*=n/(1+N/n^2)$ and $\Gamma$ as in [equal end reports (1)](../equal-end-reports.md). Then for every tolerance $\epsilon'>0$ some fixed $\eta>0$ gives, uniformly under these deletions, at least
$$
       \big(\min\{w_0-u_0,1-d\}-\delta-\epsilon'\big)M_0
$$
survivors with $\alpha\ge d$, $m>T$ and $Q>\eta$. Indeed the posterior bound there excludes positive original mass failing the last test in the iterated limit. The check of its use with a filter before the entropy calculation in [one mask §7](one-mask.md) applies also at general $d$. In the last convexity step use $2^{1-1/\gamma}<d$ and $((1+d)/2)^{1/\gamma}<d$ from the two branches of $\Gamma$, so both the intercept and the smaller root are below $d$.

For $w_0=1/2$, $b_0=p_0=.04$ as in §5, take $d=7/25$ and $\xi=1/3$. Indeed $(25/16)^3>25/7$ and $2^3>50/7$. Therefore the same $.038 M_0$ conclusion after quarter deletion holds **with a fixed positive score as well** if $T\ge c n/v_*^{1/3}$. Use the strict slack in $u_0<.212$. The extra size condition on $T$ matters. No such score guarantee is asserted by (9) alone.

[DATA] [Checks](check_joint_head_charge.py), seed 562, include the two degree-at-most-seven scalar identities by exact interpolation, 13,029 numerical inversions, 18,278 integer orientation counts, 16,000 Euclidean samples for the projection bound and, on 114 boards, 4,300 centered comparisons, 8,600 corrected baseline identities and 25,800 truncation tests. The asymptotic bounds and the posterior application are hand proofs.

