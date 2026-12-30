# Arbitrary triangle lists by using two different pivots

[JOINT CONSEQUENCE, provisional hand proof] The ingredient from [row tilts §§2–5](row-tilts.md) is the complementary posterior tilt for a hidden label and a ternary output. We give a cancellation on arbitrary sublists using a different matching for each of the two product terms. In particular a terminal mark may depend on the input. This addresses the localization in [signed erasures §6](signed-erasures.md) under a product assumption, and gives a local alternative for either centre without that assumption.

## 1. Statement

Use the half regime of [half cap §7](../half-cap.md), $N=o(n^3)$, $R=1+N/n^2$ and $v_*=n/R\to\infty$. Let $P_b:A_b\to B_b$ be the matching at $b$ with inverse $T_b$. Use projection indicators $F,G,H$ on $XY,XZ,YZ$ and lower case for signs. Take an arbitrary list $\mathcal L$ of distinct triangles
$$
       (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0 .
$$
The first and last cells will be called the arms. Use $m_{\mathcal L}$ for the number of occurrences at the same outer triple $(a,b,c)$ **in this list**, and
$$
 Q_\tau=\frac2n\sum_{p\in A_b}g(a,P_b p)g(p,c).
$$
For a matrix $J$ write $\nu(J)=\sup_{|\alpha|,|\beta|\le1}|\mathbb E_{i,j}\alpha(i)J(i,j)\beta(j)|$ with full denominators. Define
$$
 U_a(p,s)=F(a,s) f(p,s)g(p,P_s a),\qquad
 U'_t(z,b)=H(b,t) h(b,z)g(T_b t,z)
$$
with zeros off the indicated domains, and
$$
 \lambda_X(a)=\nu(U_a),\qquad \lambda_Z(t)=\nu(U'_t),\qquad
 J_\tau=\min\{\lambda_X(a)+\lambda_Z(t),\lambda_X(r)+\lambda_Z(c)\}.
$$

Suppose $K_\sigma=o(1)$ for either one fixed sign at output $Y$ in [centre split §1](../centre-split.md). Assume
$$
                       n^{-3}\sum_{\tau\in\mathcal L}J_\tau=o(1). \tag{1}
$$
Then
$$
 \boxed{\quad n^{-3}\sum_{\tau\in\mathcal L}
      \left[Q_\tau-2.82\sqrt{\log m_{\mathcal L}(\tau)/\log v_*}\right]_+=o(1).\quad} \tag{2}
$$
In particular for $k>0$ fixed the number of occurrences with $Q_\tau\ge k$ and $m_{\mathcal L}\le C v_*^\beta$ is $o(n^3)$ whenever $C>0$ and $\beta<(k/2.82)^2$. This includes $\beta=k^2/8$ because $2.82^2<8$. All estimates allow lists chosen from the data.

A sufficient hypothesis for (1) on every list is $\mathbb E\lambda_X+\mathbb E\lambda_Z=o(1)$ by the incidence keys. At $K_+=o(1)$ the corresponding two bias second moments tending to zero suffice by [angle Gram (2),(6)](angle-gram.md) and [signed erasures (12)](signed-erasures.md). No assertion that these hypotheses follow from a vanishing centre is made.

Without (1) the following exclusion still holds. In any list with $Q_\tau\ge k$ and $m_{\mathcal L}\le C v_*^{k^2/8}$,
$$
            \lim_{\delta\downarrow0}\limsup_n
           n^{-3}\#\{\tau\in\mathcal L:J_\tau\le\delta\}=0 .        \tag{3}
$$
Indeed a contrary diagonal sublist satisfies (1) and retains the upper bound on its own multiplicity. Thus a failure requires a large input cut on **both** arms, possibly in different parts. This does not require either factor on a specified arm to be large individually.

## 2. Cancellation with two pivots

This step makes no centre assumption. For bounded real weights $|w_\tau|\le1$ and a test $|T(a,z)|\le1$ define
$$
 X_\tau(p)=
   \begin{cases}f(p,s)&g(p,t)=\sigma,\\ h(s,z)&g(p,t)=-\sigma,\end{cases}
     \qquad z=P_b p,
 \qquad
 \mathcal B=n^{-4}\sum_{\tau,p\in A_b} w_\tau T(a,z) X_\tau(p).
$$
The sum runs over the full triangle list, allowing arbitrary zero weights. Let $I$ contain all first rows $a$ of nonzero weights and $D$ all their inner symbols $t$. Write $B_Y$ for the number of ordered pairs of cells at a common $b$ with equal cross bits, including the diagonal. Then, on any partial Latin square,
$$
  2|\mathcal B|\le
       \nu(f)+\nu(h)+\mathbb E_a 1_I(a)\lambda_X(a)
       +\tfrac12\big(\nu(g)+\mathbb E_t1_D(t)\lambda_Z(t)\big)
       +2 B_Y/n^3 .                                               \tag{4}
$$
The unrestricted test here is on $(a,z)$. It cannot read $b$ separately.

Expand $2X=f(p,s)+h(s,z)+\sigma g(p,t)(f(p,s)-h(s,z))$. At fixed $a,b$ the label $s$ determines $t=P_s a,r=T_b t,c=P_s r$, so the weights are functions of $s$. Also $p\mapsto z$ is injective. The two linear sums use the cuts of $f,h$ and the first product uses the cut of $U_a$ at that same pair $a,b$. Each bound is on the raw sum divided by $n^2$. Average in $a,b$.

For the other product first use $g(p,t)=-g(r,z)$ by the angle at $b$, at cost at most $2B_Y/n^3$. Indeed each ordered pair at $b$ leaves at most $n$ choices of $s$. **Now fix $t,s$**, so $a=T_s t$ is fixed. Each $b$ gives at most one triangle there. Its entire weight, including any membership condition on $c=P_s T_b t$, is on the $b$ axis. The other test is $T(a,z)h(s,z)$ on the $z$ axis. The matrix joining the axes is exactly
$$
 H(b,t)H(b,z)g(T_b t,z)
       =\tfrac12 H(b,t) g(T_b t,z)+\tfrac12 U'_t(z,b).            \tag{5}
$$
In the first term $b\mapsto T_b t$ is injective. The cuts of $g,U'_t$ at this pivot prove (4). In particular we have not replaced a terminal mark by its average on the $(b,t)$ grid.

For a list with $n^{-3}\sum_{\mathcal L}(\lambda_X(a)+\lambda_Z(t))=o(1)$ this proves $\mathcal B=o(1)$ uniformly on all supported weights and tests. Indeed keep only occurrences with both norms at most $\delta$, use (4) and $B_Y=o(n^3)$, and then let $\delta\downarrow0$. At each fixed $\delta$ the discarded occurrence mass is $o(1)$. For the other arm apply the argument with $X,Z$ interchanged, on
$$
              (c,s,r),\quad(t,b,r),\quad(t,s,a).
$$
The statistic $K_\sigma$ at output $Y$ and the score $Q$ are unchanged. The two selected sign functions agree under $p\leftrightarrow z$ up to the angle error at $b$. The test on the transposed list reads $(c,p)$.


## 3. From cancellation to the occurrence inequality

If (2) fails, there is a positive mass on which the excess exceeds a fixed $\epsilon>0$. Choose the cheaper arm on each occurrence, with a deterministic tie rule. On a subsequence one choice has positive mass. Transpose if needed so that the first sum of norms is the cheaper one. Since $|Q_\tau|\le2$, partition the bounded range of $\sqrt{\log m_{\mathcal L}/\log v_*}$ on this set into intervals of width less than $\epsilon/(4\cdot2.82)$. Keep a bin of positive limiting mass, with upper endpoint $\sqrt\Theta$. On the retained list,
$$
        Q_\tau>2.82\sqrt\Theta+3\epsilon/4,\qquad
                        m_{\rm retained}\le m_{\mathcal L}\le v_*^\Theta. \tag{6}
$$
Remove rows with fewer than $\rho n^2$ remaining occurrences for a sufficiently small fixed $\rho>0$. This costs at most $\rho n^3$ occurrences, preserving positive mass and (6). From now on use the uniform law of this last list. In particular its $a$ marginal is $O(1/n)$ and the atoms of $b$ at fixed $a$ are $O_\rho(1/n)$ by the key $a,b,s$.

Take the input $A=a$, terminal data $C=(b,c)$, independent uniform probe $z$, and
$$
   \chi=H(b,z),\qquad L=g(a,z),\qquad Y=2\chi g(T_b z,c)
$$
with zero at inactive probes. The signed centre tests from [centre split (3)](../centre-split.md) give $LY\ge 2\chi X_\tau(T_b z)$ up to negligible integrated positive-part error. At $g(p,t)=\sigma$ use the first test, and on the complementary sign the second test via the angle at $b$. The errors remain negligible after the restriction by bounded domination. Taking $w$ to be the list indicator in (4) and optimizing $T$ pointwise gives
$$
     \mathbb E_{a,z}\left|\mathbb E[2\chi X_\tau(T_b z)\mid a,z]\right|=o(1),
     \qquad
     \mathbb E_{a,z}[-L\,\mathbb E[Y\mid a,z]]_+=o(1).             \tag{7}
$$
The outer expectation uses the current row marginal and a uniform symbol. The passage from full denominators costs only the reciprocal list density and a factor two. Also $\mathbb E|\mathbb E_z Y|=o(1)$ by the cut of $g$ on the sets $A_b$ and the load at most $n$ per $(b,c)$ by the key $b,c,s$. In particular no restriction on the dependence between $a$ and $c$ is imposed.

For completeness, here are the exact inputs to [row tilts §§2–4](row-tilts.md). The joint density on $(a,b,c)$ against uniform product is $O(v_*^\Theta)$ by (6), so $I(A;C)\le\Theta\log v_*+O(1)$. Choose $0<\alpha<1$, $\gamma>\Theta/\alpha$ and small fixed heavy tolerance $\eta$. At threshold $v_*^\alpha$ the [posterior optimizer](../posterior-probes.md) leaves a positive mass when conditioned on an unrewarded message and a light row, by (4)–(5) of that note. On this law the row atoms given the message are $o(1/R)$ and their averaged atoms $O(1/n)$. At fixed row its terminal law is unchanged. Consequently (7) persists with negligible errors and
$$
       \mathbb E[(L-\xi)Y]\ge 2.82\sqrt\Theta+3\epsilon/4-o(1),
                   \qquad \xi=7/25,                               \tag{8}
$$
since the probe average of $LY$ is $Q_\tau$ and (6) holds on every retained occurrence.

Write $u$ for the message, $\nu_0=\mathbb E[L\mid u,z]$, $s_0=\operatorname{sign}(\nu_0-\xi)$ with positive tie, $p_0=\Pr(L=-s_0\mid u,z)$, $y_j=\mathbb E[Y\mid L=j,u,z]$. When both branch probabilities are at least fixed $\lambda>0$, use
$$
 \mathbb E[(L-\xi)Y\mid u,z]
  =(\nu_0-\xi)y_{-s_0}
    +s_0(1-s_0\xi)(1-p_0)(y_{s_0}-y_{-s_0}).
$$
The first term is at most zero in mean positive excess by (7), paying at most $(1+\xi)/\lambda$ for the branch. This removes the constant $.304$ from the earlier estimate. The second term has integral at most $2.82\sqrt{\gamma/(1-\eta)}+o(1)$ in the iterated limit of [row tilts (9)–(11)](row-tilts.md). In detail, the cut of $H$ and the $b$ cap at each row give mean activation error $o(1)$ for the original law and any tilt on these branches of density at most $1/\lambda$. Changing just the light branch probability to its complement, with the perturbation there near a tie, pays the squared change of the ternary output mean divided by four. The $1.41$ coefficient for the resulting integral uses only the row atom bounds and the fresh probe. The omitted probes cost at most $2(1+\xi)(7\lambda+o(1))$. Take the order limit, the tie perturbation and cutoff down to zero, $\eta\downarrow0$, $\gamma\downarrow\Theta/\alpha$ and $\alpha\uparrow1$. This contradicts (8).

## 4. Marked counts for the occupied sign

Suppose $K_+=o(1)$. Let $D$ be a set of actual cells with density $d=|D|/n^2\ge d_0>0$. Take $\mathcal T_D$ to require the first and middle cells in $D$. Suppose (1) on $\mathcal T_D$, for instance if
$$
           n^{-2}\sum_{(a,s,t)\in D}(\lambda_X(a)+\lambda_Z(t))=o(1).
$$
Each first cell permits at most $n$ choices of middle label. With $d_t$ the marked degree at symbol $t$, the angle count gives
$|\mathcal T_D|=\frac12\sum_t d_t^2+o(n^3)$.
By [centre split (2)](../centre-split.md) the marked cycles at $t$ alone give
$$
  \mathbb E_{\mathcal T_D} Q
           \ge \frac{\sum_t d_t^3}{3n\sum_t d_t^2}-o(1)
           \ge d/3-o(1).
$$
The last inequality follows by positive covariance of $d_t$ and $d_t^2$. If $D$ is all cells with label in $S$, $|S|/n=\rho\ge\rho_0>0$, then both orientations of the cycle estimate apply. Here $\mathcal T_D$ means $s,b\in S$, $d=\rho/2+o(1)$, and the same covariance bound on both sides gives $\mathbb E Q\ge\rho/3-o(1)$.

It follows that for each fixed $C>0$, a positive proportion has
$$
      m_{\mathcal T_D}>C v_*^{d_0^2/72},
       \quad\text{or respectively}\quad
      m_{\mathcal T_D}>C v_*^{\rho_0^2/72}.                         \tag{9}
$$
Indeed use (2), $Q\le2$, and $2.82/\sqrt{72}<1/3$. Any strictly smaller exponent than $(d_0/8.46)^2$, respectively $(\rho_0/8.46)^2$, works. In particular the unmarked exponent $1/72$ in this product regime is larger than $.001$ in signed erasures §6. For dense labels use the cut of $H$ or $F$ to obtain $\sum d_t^2=(\rho^2/4+o(1))n^3$ and its transpose, so both cycle lower bounds use the same list size. The same marked multiplicities work in [entropy centres §7](entropy-centres.md) for all strictly smaller exponents by applying (9) with slack.

The hypothesis in (1) cannot be suppressed by this argument. At a missing centre (2) has no accompanying marked cycle lower bound here. No deduction of the strict half gap is made.


## 5. Two tests independent of the middle label

We can obtain a different obstruction without (1). Suppose $K_\sigma=o(1)$ as before. Fix $0<k\le1$, $0\le\beta<(k/2.82)^2$ and $C>0$. Consider any list satisfying
$$
          Q_\tau\ge k,\qquad m_{\mathcal L}\le C v_*^\beta
                         \qquad(\tau\in\mathcal L).
$$
Put $\Delta=k-2.82\sqrt\beta>0$ and $h_0=\Delta^2/1000$. Then there exist real tests $T(a,z)$ and $S(c,p)$ in $[-1,1]$ such that outside $o(n^3)$ occurrences on the list **both**
$$
 \boxed{\quad
   \frac1n\sum_{p\in A_b} T(a,P_b p) X_\tau(p)\ge h_0/2,\qquad
   \frac1n\sum_{p\in A_b} S(c,p) X_\tau(p)\ge h_0/2.\quad}        \tag{10}
$$
In [signed erasures §5](signed-erasures.md) the two tests could depend separately on $b$ and allowed a larger exponent $.16 k^2$. The feature here is that the same test works across different $b$ on its own probe axis.

To prove this, allow arbitrary weights $0\le w_\tau\le1$ of total $\Omega(n^3)$ supported on this list. Form the weighted occurrence law. It is impossible that at every nonempty row $a$ one has
$$
   \mathbb E_z \left|\mathbb E[\chi X_\tau(T_b z)\mid a,z]\right|
                                  \le h_0 .                       \tag{11}
$$
Indeed discard whole rows of mass below $\rho n^2$ in raw weights for small fixed $\rho>0$. The density bound yielding (5) of row tilts is now $O(v_*^\beta)$ against uniform product, since the total weight at a triple is at most its list multiplicity. The conditional label cap at a retained row still holds since each weight is at most one. Apply precisely the posterior argument of §3 with $\Theta=\beta$. Each row retains its conditional weighted law given the message and light-row selection. Instead of the second bound of (7), the mean negative part is at most $2h_0+o(1)$ by (11) and the centre tests. Therefore for fixed cutoff $\lambda$ we obtain, after taking the other limits of §3,
$$
            k\le 2.82\sqrt\beta+
                 2(1+\xi)(7\lambda+h_0/\lambda).
$$
Take $\lambda=\Delta/80$. Then $2(1+\xi)(7/80+80/1000)<1$, a contradiction.

For fixed $\theta>0$ let the minimizer use weights of total $\theta n^3$ with the same caps. If the set is empty the allowed number of exceptional occurrences already suffices. Against such weights the maximum of the weighted mean of the first score of (10) is the weighted mean of the left side in (11). It must eventually be at least $h_0/2$ uniformly, since otherwise the rows satisfying (11) carry at least half the mass and restricting to those rows contradicts the preceding argument. By finite minimax on the two compact polytopes of weights and tests, some single $T$ achieves this value against every such weighting. Fewer than $\theta n^3$ scores can then be strictly below $h_0/2$, by weighting just those scores. Let $\theta$ decrease sufficiently slowly. For the other test use the same argument with $c$ as input, $(b,a)$ as terminal data, $p$ as probe and the **original** $X_\tau(p)$ throughout. The original signed comparison $g(a,z)g(p,c)\ge X_\tau(p)$ on activation still holds, so no change of the threshold by a flip error is needed. Intersect the two conclusions.

## 6. Four concrete column restrictions

For any positive sequence $\epsilon_n\to0$, let $h_X(i,j)$ be the uniform row-space norm of column $j$ in the part of $U_i$ with singular values above $\epsilon_n$ on $U_i/n$, restored to original scaling. Define $h_Z(v,j)$ using $U'_v$ in the same way. On the list of §5 outside $o(n^3)$ occurrences,
$$
 \boxed{\quad
   h_X(a,s)+\tfrac12 h_Z(t,b)\ge h_0/2,\qquad
   h_Z(c,s)+\tfrac12 h_X(r,b)\ge h_0/2 .\quad}                    \tag{12}
$$
Here $h_X(a,s)$ and $h_Z(c,s)$ use the first and last cells. The terms of coefficient $1/2$ both use the middle cell. These restrictions use neither a spectral rate for $g$ nor the quadratic count hypothesis in [centre descent (3),(11)](../centre-descent.md). They concern a different multiplicity window.

To verify (12), double the first score in (10) and perform the expansion in §2. The two linear terms are negligible in absolute occurrence mean by optimizing their column weights separately in the cut proof. For the first product fix $a,b$ and test column $s$ of $U_a$ against $1_{A_b}(p)T(a,P_b p)$. Its high part costs at most $h_X(a,s)$ by Cauchy. The mean square pairing with the low part over all $s$ is at most $\epsilon_n^2$ by its operator norm, since the test is independent of $s$. This costs $o(1)$ in absolute mean with the $n^3$ denominator. For the second product do the flip and use (5) at fixed $t,s$. The first term there is negligible in absolute occurrence mean by the cut of $g$ with optimized column weights on $b$. The other term tests column $b$ of $U'_t$ against $T(T_s t,z)h(s,z)$, independent of $b$. The same low part estimate applies and the high part costs at most $h_Z(t,b)/2$. The angle errors are negligible in absolute mean. The doubled score is at least $h_0$ except for the allowed exceptions, giving the first inequality with slack. Transpose for the second score, using the agreement of the two sign functions in absolute occurrence and probe mean. All four indices follow from the two changes of pivot. In particular swapping $b$ with $s$ in either middle-cell term would not be justified.


## 7. Finite checks

[DATA] [Integer accounting and numerical projections](check_sublist_centres.py) used seed 1157413 on 122 partial Latin boards with 940 triangles, 307 occurring at nonunique outer triples. There were 1,220 choices of weights and tests, 870 with nonempty support, and 7,338 activated probes. The 4,812 failures of the angle flip were charged explicitly. The exact margin in §5 after dividing by $\Delta$ is $357/625$. A numerical Jacobi check of 1,566 product matrices tested the split and 16,364 low-part inequalities against bounded probes. The row-tilt, entropy-centre and signed-erasure checks passed again. These finite boards need not satisfy the limiting hypotheses. Neither the finite minimax application nor the information argument has been formally verified.

