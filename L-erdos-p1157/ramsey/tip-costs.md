# Scored tip costs and quantitative sublist bounds

[JOINT PROOF, provisional hand proof] This checks the local [literature handoff](../literature/for-ramsey.md), [negative results](../literature/negative-results.md) and [adversarial audit](../literature/adversarial-audit/counterexamples.md) on the deletion question. The hypotheses and shadows throughout the applications are those of [sublist centres §1](sublist-centres.md), including the subcubic count $N=o(n^3)$. We give a quantitative form of the proposed C3 estimate without an unknown posterior selection probability. The consequent quarter-deletion statement has a structural alternative.

## 1. What the adversary pays

Take a finite list $\mathcal M$ of $M$ occurrences, partitioned by tip $h$. Fix a set of good occurrences before deletion. At $h$ there are $m_h$ entries, of which $H_h$ are good. The retained multiplicity counts **all** remaining entries at the tip. Use $T=\lfloor T_{\rm real}\rfloor\ge0$ for the strict test that this count exceed a prescribed real threshold. Define
$$
     C_T=\sum_h c_h,\qquad c_h=\min\{H_h,(m_h-T)_+\}.
$$
With a budget $B$ of individual deletions, let $s(B)$ be the minimum number of retained good occurrences whose retained multiplicity exceeds $T$. Then
$$
 (C_T-B)_+\le s(B),\qquad s(B)=0\ \Longleftrightarrow\ B\ge C_T.
                                                                    \tag{1}
$$
This part of CE-1 holds exactly. Deleting $b_h$ entries either kills the tip at a cost at least $c_h$, or leaves at least $H_h-b_h\ge c_h-b_h$ survivors there. To attain zero, at each tip delete all good entries or reduce the total to $T$, whichever is cheaper. Equality in the first lower bound need not hold. For a single tip with $(m,H,T)=(5,5,4)$ and $B=0$ the lower bound is one and five survive.

Here is the extra step needed for the asymptotic converse. At $B<C_T$,
$$
  s(B)\le
      M\frac{C_T-B+\max_h c_h}{C_T}\qquad(C_T>0).                \tag{2}
$$
Indeed keep only tips with positive cost and order these by decreasing $H_h/c_h$. Kill the longest affordable prefix. It spends more than $B-\max_h c_h$. The remaining weighted average of $H_h/c_h$ with weights $c_h$ is no larger than the overall one, at most $M/C_T$. This proves (2). For $B=\lfloor\delta M\rfloor$ with **fixed $0<\delta<1$**, $\max_h m_h=o(M)$ suffices to give
$$
              \liminf s(B)/M>0\quad\Longleftrightarrow\quad
                          \liminf C_T/M>\delta .                  \tag{3}
$$
Use (2) along a subsequence approaching equality from above. In our dense lists $m_h\le n$ by the inner-label key while $M=\Omega(n^3)$. For $\delta=0$ the converse is false in general even with this size bound. At each of many tips take $m_h=H_h=T+1$ with $T\to\infty$. Everybody survives but $C_T/M\to0$. For fixed $T$, one instead has $s(0)\le(T+1)C_T$.

When $H_h=m_h$ the cost ratio is the usual excess $\mathbb E_\tau(1-T/m_h)_+$. For a score threshold $Q_\tau>k$, $Q$ depends only on the tip, so $H_h$ is either zero or $m_h$ and
$$
   \frac{C_T}{M}=\Pr(Q>k)-\frac1M\sum_{h:Q_h>k}\min(m_h,T).
                                                                    \tag{4}
$$
The loss term matters. The claim that almost all good mass must have $m_h\ge T+H_h$ is false. At every good tip that inequality is impossible for positive $T$. For example putting all entries at tips with $H_h=m_h=10T$ gives cost ratio $.9$. For general good entries the loss at each tip is $(H_h-(m_h-T)_+)_+$, which need not equal the mass of that tip.

Likewise the example with good singleton tips in CE-1 does not have diverging multiplicity in probability. For moving $T\to\infty$ it can be repaired in the abstract model by giving good tips multiplicity $\lfloor\sqrt T\rfloor$ and bad ones $T^2$, at fixed respective occurrence proportions $.3,.7$ up to rounding. The unscored excess tends to $.7$ and the scored cost is zero. This illustrates the limitation of separate marginal estimates. It is not a Latin host. In the actual application [centre split (3a)](../centre-split.md) already gives for $k>0$
$$
    \frac{C_T}{M}\ge \Pr(Q>k)-\frac{4n^3D_4 T}{M k^2},
                                                                    \tag{5}
$$
by bounding the number of good tips by the full sum of squared scores divided by $k^2$. Thus a margin on the score quantile suffices at a small fixed multiple of $1/D_4$. This does not generally give a power of $v_*$.

### 1.1. The two orientations can be killed together at half

The proposed interval in CE-2 closes at its upper endpoint. Choose any one total order on $Y$. Keep whichever of $b<s$ and $b>s$ has more occurrences. The labels differ in every triangle. At the symbol matching the arc is $r\to a$ with labels $b\to s$. At the row matching it is $t\to c$ with labels $b\to s$ **in the same order**. The chosen order therefore kills both directed cycle counts simultaneously, keeping at least half the list. This works even on an arbitrary sublist. For the full list and dense label squares [cycle surplus (2)](cycle-surplus.md) rules out any fixed excess over half with zero cycle count in the first orientation alone. Hence the largest simultaneously acyclic proportion there is $1/2+o(1)$. This says nothing about the actual scores on the acyclic list.

### 1.2. Scope of the pooled obstructions

In the unmarked occupied-sign regime the upper-quarter mean, allowing ties to be split, is at least the global mean $1/3-o(1)$ by [cycle bias (1)](cycle-bias.md). Thus the suggested unrestricted upper-quarter target below $.15352$ is impossible. A threshold at each tip in (4) has different quantifiers.

For the pooled law $\nu=\pm3/5$ with equal probabilities, the activation constraints on $\vartheta=(1+\nu)/2$ hold for every event. Split the two masses fractionally. The difference of the squared left side and the linear right side in each constraint of [hidden centres (6)](hidden-centres.md) is convex in these two fractions, so checking the four corners suffices. The first constraint is tight on the upper half, and $\mathbb E|\nu-\xi|\ge3/5$ for every constant shift. The same holds for a shift per column if this law is repeated in every column. This rules out a smaller universal coefficient for a **constant** cost tested only by these moment constraints. [Label cycles (13)](label-cycles.md) uses the profile of the omitted occurrences and its pair sampling law, so the pooled example does not bound that refinement. A lower bound of $1/3$ for the mean by itself is not an upper bound on what stronger host identities might imply.

## 2. A sublist bound with the original row marginal

Assume $K_\sigma=o(1)$ for either fixed sign. For any positive-density list $\mathcal L$ let $d=|\mathcal L|/n^3$ and use the uniform occurrence law of this list with a fresh independent $z$. Use $L=g(a,z)$, $\chi=H(b,z)$, $Y=2\chi g(T_b z,c)$ and $X_\tau$ with sign $\sigma$ as in [sublist centres §2](sublist-centres.md). Define
$$
 B(a,z)=\mathbb E[2\chi X_\tau(T_b z)\mid a,z],\quad
 \beta=\mathbb E |B(a,z)|,\qquad
 \theta=\frac{\mathbb E\log m_{\mathcal L}}{\log v_*}.
$$
With $\Lambda_X=\mathbb E_a\lambda_X(a)$ and $\Lambda_Z=\mathbb E_t\lambda_Z(t)$ in **uniform** measures as in sublist centres (4), set
$$
     \Lambda=\min\{\Lambda_X+\Lambda_Z/2,\Lambda_Z+\Lambda_X/2\},
                        \qquad K=2372/625.
$$
We obtain
$$
 \boxed{\quad \mathbb E_{\mathcal L}Q_\tau
       \le \sqrt{K\beta}+2.82\sqrt{\theta}+o(1)
       \le \sqrt{K\Lambda/d}+2.82\sqrt{\theta}+o(1).\quad}        \tag{6}
$$
In the second comparison choose the orientation realizing the minimum before defining $\beta$. Indeed maximizing over $|T(a,z)|\le1$ in sublist centres (4) gives $d\beta=2\sup|\mathcal B|$ on this list. The flip errors and shadow cuts vanish. The transposed comparison gives the other term and preserves $Q,\theta$.

For completeness the proposed separate cut estimate in [C2](../literature/information-theory/candidate-inequalities.md) is valid with the signed-test norm. For $|J|,|u|,|v|\le1$, $\|Jv\|_2^2=\langle Jv,Jv\rangle\le\nu(J)$ since $Jv$ is an admissible test. Thus $|\langle u,Jv\rangle|\le\sqrt{\mathbb E|u|\nu(J)}$. At the two pivots of sublist centres §2 the mask is on one axis by the keys $a,b,s$ and $t,s,b$. Cauchy over the pivots yields the stated square-root dependence with the mask mass divided by $n^3$. For (6) the ordinary cut bound is sufficient.

### 2.1. Binning before conditioning

Write $Q_a,\beta_a,\theta_a$ for the conditional means at $a$ in the list. In fact
$$
         \mathbb E_a[Q_a-\sqrt{K\beta_a}-2.82\sqrt{\theta_a}]_+
                                  =o(1)                           \tag{7}
$$
in its original row marginal. Suppose a fixed positive mass violates the bound by $\epsilon>0$. Discard rows with fewer than $\xi_0 n^2$ occurrences for sufficiently small fixed $\xi_0$, keeping positive mass. On violating rows $Q_a\le2$ bounds $\theta_a$. Bin by $\beta_a,\theta_a$ to sufficiently small fixed mesh with upper endpoints $\beta^+,\Theta$. In a positive-mass bin every row satisfies
$$
               Q_a>\sqrt{K\beta^+}+2.82\sqrt\Theta+\epsilon/2.
$$
The conditional row channels to $(b,c)$ are unchanged. As in [row tilts §2](row-tilts.md), mutual information in the bin is at most $\Theta\log v_*+O(1)$ by the density against uniform product. For fixed $0<\alpha<1$, $\gamma>\Theta/\alpha$ and small $\eta>0$, use the optimizer of [posterior probes (3)–(5)](../posterior-probes.md) with threshold $v_*^\alpha$. Its unrewarded light event has probability at least
$$
       (1-\eta)\left(1-\frac{\Theta}{\alpha\gamma}\right)-o(1)>0
$$
for all large orders. This follows directly by bounding the rewarded probability in (4) of that note, with bonus fixed before the order limit. Condition once on this event. Given the message the row atoms are $O(v_*^\alpha/n)=o(1/R)$, and the averaged row atoms are $O(1/n)$. Every conditional channel at a row stays the same, preserving the strict lower bound. Also $\mathbb E|B|\le\beta^+$ in the new law. This step avoids any reciprocal survival factor in the leading constant.

The fresh signed mean $\mathbb E_z B(a,z)$ tends to zero in absolute row mean by the baseline count of [centre split §2](../centre-split.md), which gives vanishing fresh mean of $2\chi X_\tau$ in absolute triangle mean. Its error survives bounded domination at fixed parameters. Thus $\mathbb E[-B]_+\le\beta^+/2+o(1)$ under the new law. Since $LY\ge 2\chi X_\tau$ up to negligible integrated positive-part error, writing $y(a,z)=\mathbb E[Y\mid a,z]$ gives
$$
                 \mathbb E[-Ly(a,z)]_+\le\beta^+/2+o(1).          \tag{8}
$$
The same conditional law at a row is needed here as well. Finally $\mathbb E Y=o(1)$ by the cut of $g$ on the sets $A_b$ and the bounded joint load of $(b,c)$, so the lower bound on $Q_a$ transfers to the mean of $(L-\xi)Y$ with $\xi=7/25$.


### 2.2. Fractional events on the opposite sign

On the conditioned law write $\nu=\mathbb E[L\mid u,z]$ with $u$ the message, $s_0=\operatorname{sign}(\nu-\xi)$ with positive tie, $p_-=(1-s_0\nu)/2$, $q_*=\min(p_-,1-p_-)$ and $y_j=\mathbb E[Y\mid u,z,L=j]$. At fixed cutoff $q_*\ge\lambda>0$ the identity is
$$
 \mathbb E[(L-\xi)Y\mid u,z]
   =(\nu-\xi)y_{-s_0}
       +s_0(1-s_0\xi)(1-p_-)(y_{s_0}-y_{-s_0}).                  \tag{9}
$$
The second term has the same upper integral $2.82\sqrt{\gamma/(1-\eta)}$ in the iterated limit as in [sublist centres §3](sublist-centres.md), by the complementary tilt in [row tilts (8)–(11)](row-tilts.md). Indeed on these rows the $b$ atoms are at most $1/(\xi_0 n)$ by the key $a,b,s$. The cut of $H$ gives vanishing mean absolute error in replacing activation by $1/2$ before and after the tilt, whose density is bounded at fixed cutoff. This also bounds $|y_{-s_0}|\le1$ in mean positive excess at cutoff by conditioning on that branch. The omitted probes cost at most $2(1+\xi)(7\lambda+o(1))$.

For $s=\pm1$ set
$$
       T_s=1_{\{q_*\ge\lambda,\ s_0=s\}}\min(1,[s y_{-s}]_+),
       \qquad a_s=\mathbb E p_- T_s,\qquad
       b_s=\mathbb E(1-p_-)T_s.
$$
Only one event is used at each point. Conditional Jensen on $L=-s$ and (8) give $a_++a_-\le\beta^+/2+o(1)$. Test [hidden centres (6)](hidden-centres.md) on the fractional events $T_s$ by adjoining an independent uniform mark to the message. For $s=+1$ use the first inequality and for $s=-1$ the second. Thus
$$
         b_s^2\le c_s\mathbb E T_s p_-(1-p_-)+o(1)
                      \le c_s a_s+o(1),\qquad (c_+,c_-)=(2,4).
$$
The first term of (9) is at most, in integrated positive part,
$$
  \sum_s\big((1-s\xi)b_s-(1+s\xi)a_s\big)+o(1)
  \le \sqrt{\big(2(1-\xi)^2+4(1+\xi)^2\big)\beta^+/2}+o(1)
  =\sqrt{K\beta^+}+o(1).
$$
In the first inequality use $|\nu-\xi|=1-s\xi-2p_-$ on the indicated branch, with the clipping error controlled above. This uses the branch mass itself in the activation test. In particular there is no factor $1/\lambda$ on the main term. Take the order limit first, then the tilt perturbation, cutoff and heavy tolerance down to zero, $\gamma$ down to $\Theta/\alpha$ and $\alpha$ up to one. The bin lower bound is contradicted. This proves (7), and Jensen in the original row law proves (6).

### 2.3. A signed constraint before posterior selection

In the occupied case there is more information than the single scalar $\beta$. In the original list put
$$
   b_j=\mathbb E1_{\{L=j\}}[-B]_+,\qquad
   c_j=\mathbb E1_{\{L=j\}}[B]_+,\qquad
   u_*=\mathbb E_{\mathcal L}(m_r(a)+m'_t(c))/2 .
$$
Here $m_r(a),m'_t(c)$ are the **unmarked input biases** of [cycle bias §1](cycle-bias.md), even when the list is marked. By its signed identity (6) and the fresh mean calculation,
$$
     b_++b_-=\beta/2+o(1),\qquad
     c_j-b_j=-j u_*/2+o(1).                                      \tag{10}
$$
Binning by the two negative parts separately and repeating (9) gives
$$
 \mathbb E_{\mathcal L} Q_\tau
       \le (1-\xi)\sqrt{2 b_-}+(1+\xi)\sqrt{4 b_+}
                                    +2.82\sqrt\theta+o(1).
$$
Indeed $a_s$ costs only the negative part at $L=-s$. Use Jensen on the two square roots separately when averaging the row bounds. The two budgets are measured **before** the optimizer. For example $u_*\ge0$ forces $b_+\ge u_*/2-o(1)$. The identities alone need not improve both upper bounds. One cannot replace $b_j$ by a lower bound to improve a positive cost.

## 3. Coupling the score with remaining multiplicity

Assume now $K_+=o(1)$ and take the list $\mathcal M$ marked by $b,s$ in a common label set of density $\rho\ge\rho_0>0$. Write $d_0=M/n^3=\rho^2/8+o(1)$. Fix $k\ge0$, allowed to depend on $\rho$, and use $Q>k$ for the good property. For $T=\lfloor C v_*^\gamma\rfloor$ with fixed $C>0,\gamma\ge0$ write
$$
              p=1-C_T/M,\qquad t_0=2.82\sqrt\gamma .
$$
Delete the minimum cost of (1) **at the good tips only**, bringing the remaining counts there down to at most $T$. Write $h$ for the fraction of the original list consisting of retained good entries. On this sublist every tip count is at most $T$, so (6) bounds the sum of the scores divided by $M$ by
$$
                  h t_0+\sqrt{K h\Lambda/d_0}+o(1).
$$
For vanishing $h$ this follows directly by boundedness, so the estimate holds without assuming that $h$ has positive lower limit. When $T=0$ the good sublist is empty. The other retained entries have score at most $k$. Applying [cycle surplus (4)](cycle-surplus.md) to all retained entries gives
$$
 \boxed{\quad
   \frac{\rho}{3}\phi(p)
      \le kp+(t_0-k)h+\sqrt{K h\Lambda/d_0}+o(1),
        \qquad 0\le h\le p,\quad
   \phi(p)=\max\{(2p-1)_+^2,3p-2\}.\quad}                         \tag{11}
$$
All score and multiplicity restrictions are on the same adversarial deletion. In particular no independence of score and representation count is assumed.

For any $p_0>1/2$, put $a_0=\rho_0\phi(p_0)/(3p_0)$. If $k$ is fixed, $\max(k,t_0)<a_0$ and
$$
            \limsup\Lambda<
             \frac{\rho_0^2p_0}{8K}(a_0-\max(k,t_0))^2,           \tag{12}
$$
then $\liminf C_T/M>1-p_0$. Indeed on any subsequence with limiting $p\ge p_0$ divide (11) by $p$ and use monotonicity of $\phi(p)/p$. For example at $p_0=3/4$, $k=\rho_0/18$ and $\gamma=\rho_0^2/2600$, it suffices to have
$$
                   \limsup\Lambda<\frac{625}{8197632}\rho_0^4.
$$
Thus the polynomial scored conclusion after arbitrary quarter deletion has a **fixed positive** sufficient threshold on the input cut norms. It is not necessary to assume they tend to zero. A version at a larger score threshold follows next.

### 3.1. Weights at the shared middle cell

Keep the same specific deletion as in (11). At every middle cell use its omitted degree to form $v_\tau\in[0,1]$ as in [cycle transport (1)](cycle-transport.md), and put $k=4\rho/35$. In that inequality $3Q_\tau/\rho-12/35=3(Q_\tau-k)/\rho$. The low-score contribution is nonpositive. Bounding $3+v_\tau$ by four on the positive part yields
$$
 \frac{\rho}{12}\left(\frac9{28000}+\frac{467}{70}(p-3/4)\right)
       \le (t_0-k)h+\sqrt{K h\Lambda/d_0}+o(1).
$$
For $t_0<4\rho_0/35$ the right side is at most $K\Lambda/(4d_0(k-t_0))+o(1)$ by completing a square in $\sqrt h$. Therefore
$$
 \boxed{\quad
  \limsup\Lambda<
      \frac{\rho_0^3}{8}\frac9{28000}
         \frac{4\rho_0/35-t_0}{3K}
      \quad\Longrightarrow\quad
      \liminf C_T/M>1/4 .\quad}                                   \tag{13}
$$
For instance at $\gamma=\rho_0^2/10000$ one may take $\limsup\Lambda\le 3\cdot10^{-7}\rho_0^4$. This exploits the **excess over the threshold** forced by the transport estimate. Just using the count margin $9/186800$ in (6) would give a smaller sufficient threshold at this exponent.

Both (12) and (13) imply positive proportions after every deletion by (1), with the original occurrence denominator and the actual remaining tip count. If the desired tail fails along a subsequence the corresponding lower bound on $\Lambda$ holds on that subsequence. Neither inequality shows that the input products are small. The bounds do not prove an unconditional quarter-deletion tail at a power, a missing-centre score lower bound or the strict half gap.


## 4. A scored polynomial tail without a product or spectral hypothesis

Use the full unmarked list, $N=o(n^3)$ and $K_+=o(1)$. The following is independent of the sufficient cut bounds in §3. For each fixed $C>0$ put $T=\lfloor C v_*^{1/1000000}\rfloor$. For each of the following pairs $(k,\delta)$, after **any** deletion of at most $\delta M$ occurrences, a positive proportion in the original denominator satisfies **both**
$$
             Q_\tau>k,\qquad
             m_{\rm remaining}(a,b,c)>C v_*^{1/1000000}.
                                                                    \tag{14}
$$
The choices are
$$
 \begin{array}{c|c|c}
 k&\delta&\text{alternative }\delta\text{ if }N=O(n^2)\\ \hline
 1/20 &.0508&.0664\\
 1/10 &.0348&.0462\\
 4/35 &.0296&.0396\\
 3/20 &.0156&.0211\\
 9/50 &.0023&.0031
 \end{array}
$$
In particular this addresses the coupling issue of CE-1, at a smaller deletion fraction than the quarter in (13). The unscored result of [label cycles §7](label-cycles.md) has a larger deletion range.

### 4.1. Two uses of the same disagreement

Use weights $w_\tau=\min(1,T/m_h)$ at **every** tip, including the low scores. Write $D_\tau=1-w_\tau$, $e=\mathbb E D_\tau$, $p=1-e$, $q=\mathbb E Q_\tau$, $S_R=\mathbb E w_\tau Q_\tau$ and $S_D=q-S_R$. Let
$$
 r_R=\mathbb E w_\tau(1-d_{bs})/2,\qquad
 r_D=\mathbb E D_\tau(1-d_{bs})/2,\qquad
 P(a,r)=a f_4(r/a),\qquad f_4(x)=x(4-x)/(4+x).
$$
Use the continuous zero extension at $a=0$ and clip errors as in label cycles §7. Put $A=.18838$, $b_0=2.867/1000$. Then
$$
 \boxed{\quad
   S_D\ge q-P(p,r_R)-b_0 p-o(1),\qquad
   S_D\ge A-P(e,r_D)-b_0 p-o(1).
       \quad}                                                     \tag{15}
$$
The second estimate is [cycle bias §7](cycle-bias.md) with the omitted-cost replacement of [label cycles (13)](label-cycles.md), before using any bound on $e$. In both estimates $\theta_w\le p(1/1000000+o(1))$ by the choice of cap.

For the first estimate apply the *profile calculation* of label cycles §7.1 directly to $w_\tau$ in place of its complement. In the original law,
$$
 |\mathbb E[2\chi w_\tau X_\tau\mid a,z]|
       \le C_R(a,z)+o_{L^1}(1),\qquad
 C_R(a,z)=\mathbb E[2\chi w_\tau 1_{\{f(x,s)\ne h(s,z)\}}\mid a,z].
$$
The same cuts of the two linear terms apply to these arbitrary weights. The profile clips at $p_a=\mathbb E[w_\tau\mid a]$ at negligible cost, has mean $r_R+o(1)$ and has common row nets via the pair $b,s$. On the retained channel the conditional comparison therefore gives $Ly(a,z)\ge-C_R(a,z)/p_a$ up to vanishing integrated errors on rows with $p_a$ bounded below. In the contradiction proof of [label cycles (10)](label-cycles.md) use the normalized profile $C_R/p_a$ alone, binning also its mean. Rows violating the proposed inequality by fixed $\epsilon$ have $p_a\ge\epsilon/2$ by $S_a\le2p_a$. The normalized profiles have bounded first factors on those rows. The thinned upper-half estimate there pays $p_a f_4(\mathbb E_z C_R(a,z)/p_a)$ after restoring the original denominator. The complementary tilt and the entropy coefficient are unchanged. Concavity of $P$ and Cauchy give $S_R\le P(p,r_R)+b_0p+o(1)$, proving (15). The two bounds need no common choice of posterior messages. They concern the same weights on the original occurrences.

For orientation, write $V=\mathbb E_{b,s}d_{bs}^2$ in uniform label pairs. By the sampling law $1+d_{bs}$,
$$
          r_R+r_D=(1-V)/2+o(1).
$$
Thus adding (15), using $q\ge1/3-o(1)$, gives
$$
       S_D\ge (1/3+A-f_4(1/2))/2-b_0p-o(1)
                          =59771/900000-b_0p-o(1).
$$
This already forces a fixed score mass on the excess at high multiplicity. We retain the two separate arguments of $P$ to improve the thresholds.

### 4.2. A joint constraint on the two costs

Replace $d_{bs}$ by its clipped skew version at vanishing mean absolute error. Write
$$
     \ell_{bs}=(1+d_{bs})\mathbb E[D_\tau\mid b,s],\qquad
     u=e-2r_D.
$$
Use zero when the pair is empty. Under uniform label pairs, $\mathbb E\ell=e+o(1)$, $\mathbb E \ell d=u+o(1)$ and $0\le\ell\le1+d$. Hence
$$
        \mathbb E(\ell-e)^2\le e(1-e)+u+o(1).
$$
For any fixed $t\in[0,1)$, expand the square of $d-t(\ell-e)$ and use $e(1-e)\le1/4$. With $c=2t-t^2$ this gives
$$
         V\ge c u-t^2/4-o(1),\qquad
       \boxed{\quad r_R+(1-c)r_D\le 1/2+t^2/8-ce/2+o(1).\quad}    \tag{16}
$$
In particular the sum of the two costs cannot use the most favourable bias for each part separately. The coefficient $1+d$ comes from the original occurrence law and cannot be dropped.

### 4.3. Scalar certificate

For $x,y\in(0,1)$ put
$$
  j(x)=f_4'(x)=32/(4+x)^2-1,\qquad h(x)=f_4(x)-xj(x),
  \qquad \lambda=\frac{j(y)}{(1-c)j(x)+j(y)},\qquad \mu=\lambda j(x).
$$
Use weights $\lambda,1-\lambda$ on (15), majorizing the two concave costs by tangents at $x,y$. The slopes after weighting are $\mu,(1-c)\mu$. Apply (16) and $q\ge1/3-o(1)$ to obtain
$$
 S_D-ke\ge
    \frac{\lambda}{3}+(1-\lambda)A-\mu(1/2+t^2/8)
    -\max\big\{\lambda h(x)+b_0,\ (1-\lambda)h(y)+k-\mu c/2\big\}
    -o(1).                                                       \tag{17}
$$
The maximum accounts for the two coefficients of $p,e$ summing with weights $p+e=1$. Denote the constant on the right by $J$. The rational choices below list the three parameters in thousandths.
$$
 \begin{array}{c|rrr|c}
 k&1000x&1000y&1000t&\text{strict lower bound on }J\\ \hline
 1/20&510&463&90&.048327\\
 1/10&540&423&170&.031337\\
 4/35&540&418&200&.026303\\
 3/20&550&382&260&.013296\\
 9/50&560&348&310&.001891
 \end{array}
$$
Finally $Q$ is constant at each tip. With the cap at **all** tips we have exactly $\mathbb E D_\tau 1_{\{Q_\tau>k\}}=C_T/M$ for the scored cost in (4). With $u_0=1$ generally and $u_0=7/9$ under the extra condition in [label cycles §6.2](label-cycles.md), the positive excess above $u_0$ is negligible. Hence
$$
       S_D-ke\le (u_0-k)C_T/M+o(1),\qquad
                  \liminf C_T/M\ge J/(u_0-k).
$$
Each last quantity strictly exceeds the corresponding deletion fraction at (14). Apply (1). In particular we never presume that the score of a deleted occurrence was typical, or that a high original multiplicity automatically remains high.


## 5. Using skew for the unscored cost

The efficient split for the unscored case is in the other direction. Keep $V$ in the two-order inequality of label cycles §7.2. For any $0<z_0<1$ put
$$
          \eta_0=\frac1{2-z_0},\qquad
          a_0=\frac{(1-z_0)^2}{4z_0(2-z_0)},\qquad
          m_0=\frac1{2a_0}.
$$
For $u\in[0,1]$ one has
$$
      (1-u)(1+u-2\eta_0)_+/4\le a_0 u^2 .
$$
Indeed without the positive part, four times the difference of the right side and the left is $(1+4a_0)(u-z_0)^2$. When the positive part vanishes the bound is immediate. The two orders at $|d_{bs}|=u$ thus give $r_D\le\eta_0 e+a_0 V+o(1)$. Since $2(r_R+r_D)=1-V+o(1)$,
$$
          r_R+(1+m_0)r_D\le 1/2+m_0\eta_0 e+o(1).                \tag{18}
$$
Now use (15) at any exponent $\gamma\ge0$ with $b_0=2.867\sqrt\gamma$. Set $\lambda=j(y)/((1+m_0)j(x)+j(y))$ and $\mu=\lambda j(x)$ for the functions of §4.3. Apply (18) to the same weighted tangent estimate and use $S_D\le u_0 e+o(1)$. This gives
$$
  e\,\big(u_0+(1-\lambda)h(y)+\mu m_0\eta_0-\lambda h(x)-b_0\big)
       \ge \lambda/3+(1-\lambda)A-\mu/2-\lambda h(x)-b_0-o(1).
                                                                    \tag{19}
$$
For $\gamma=1/10^{10}$ the coefficient of $e$ is positive in both cases below. Dividing gives the following strict lower bounds on $\liminf e$.
$$
 \begin{array}{c|ccc|c}
 u_0&x&y&z_0&\text{strict lower bound}\\ \hline
 1&.28&.82&.66&.12193\\
 7/9&.30&.80&.60&.14370
 \end{array}
$$
Thus the unscored conclusion of (14) holds through these respective deletion fractions with the exponent in this section, since $e=C_T/M$ for $H_h=m_h$. With the larger exponent $1/4000000$, the same parameters allow $.12109$ and $.14273$. The second rows here and in §4 require the extra upper-tail condition of label cycles §6.2. The two-order argument (18) itself needs only the half regime.


## 6. Checks and limits

[DATA] [Finite checks](check_tip_costs.py), seed 1157430, exhaust 487,361 tip allocations and 37,520 budgets with integer and nonintegral thresholds. They include 9,600 prefix bounds and 840 cases of a good property constant at the tip. On partial Latin boards 528 choices of common order retained 3,662 arcs with no directed triangle in either orientation. Of 2,000 random collections of branch means, 1,844 passed both relaxed activation inequalities and 156 were skipped for that comparison. All 11,016 branch identities were checked. The script also checked 2,000 square completions, 800 joint profiles, 2,002 skew tangents and all fourteen strict margins of §§4–5 with rational arithmetic. The finite profiles do not encode all the simultaneous requirements of a host. The posterior optimizer and asymptotic comparisons remain hand proofs.

This review uses the local deletion statements, not any external inverse theorem. No prior result on the other centre sign or on the strict half gap is inferred from this calculation.


## 7. A simultaneous switch for a mask and its complement

[PROOF, provisional] In the unmarked occupied-sign setting of §4 take *arbitrary* bounded real occurrence functions $D,E$ and form the ordered pair in [opposite centres (5)](../opposite-centres.md),
$$
 \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad
 \rho=((k,b,u),(i,s,u),(i,b,w)).
$$
The second symbol $\rho$ here denotes the opposite triangle. Each pair gives a $10$ test at $i$ and a $01$ test at $k$ on $\tau$, where the two bits are $F(p,s),H(s,P_b p)$. Their reverse tests on $\rho$ are at $a$ and $r$, respectively. These are the two directions of the bijection in [one flat side §5](../one-flat-side.md). It uses only angle flips for this step, so works at subcubic count with $o(n^4)$ errors. Alternatively at fixed $b,s$, the opposite list injects into each of the $10,01$ probe sets by the corresponding hole conditions and the Latin keys. All three cardinalities are $(1-d_{bs})n/8+o_{L^1(b,s)}(n)$ by [reverse words §5](../reverse-words.md). Missing tests thus cost $o(n^4)$ over the first triangles.

Write $L=g(a,P_b p)$, $U=g(p,c)$, $X=X_\tau(p)$ on these tests, and put $J=1_{\{X=-1,\ LU=1\}}$. Use brackets for the integral
$$
     [Z]_{D,E}=\frac2{n M}
       \sum_{\tau,\rho\ \mathrm{opposite}}D(\tau)E(\rho)
                   \big(Z_\tau(i)+Z_\tau(k)\big).
$$
All errors below are uniform for weights of modulus at most one. Define
$$
         \mathcal S(D,E)=2[J]_{D,E},\qquad
         \mathcal A(D,E)=-[LX]_{D,E}.
$$
Then
$$
 \begin{split}
   \mathcal S(D,E)&=\mathcal S(E,D)+o(1),\qquad
   \mathcal A(D,E)=\mathcal A(E,D)+o(1),\\
   \mathcal A(D,1)&=\mathbb E_\tau D(\tau)(m_r(a)+m'_t(c))/2+o(1),\\
   |\mathcal A(D,E)|&\le\mathcal S(D,E)+o(1)
      \le [1]_{D,E}+o(1)\qquad(0\le D,E\le1).
 \end{split}                                                      \tag{20}
$$

To see this put $A=g(i,t), B=g(k,t), C=g(a,w), V_0=g(k,c)$. The two triples $(X,L,U)$ on $\tau$ are
$$
                     (A,C,B),\qquad (-B,-A,V_0)
$$
up to angle errors. Indeed $g(i,c)=-g(r,u)=g(k,t)$ and $g(a,u)=-g(i,t)$. Reversing the pair preserves $X$ and exchanges $L,U$ on each corresponding test, using also $g(r,w)=-g(i,t)$. Each failed flip costs at most $n$ choices of the other label. At fixed $b,s$, each of $A,B,C,V_0$ has negligible integral even against the factors $D,E$ by the cut of $g$. Each coordinate across the table is injective on its own list. This works separately on both tests. By the occupied comparison, $LU\ge X$ except on negligible mass, so $LU-X=2J$ there. Thus $[LX]_{D,E}=-2[LJ]_{D,E}+o(1)$ and the same holds with $U$. On $J=1$ the signs agree. Also $J\le1_{\{X=-1\}}$. This proves the symmetries and the last line. In fact the two $LX$ integrals on the two tests are equal up to $o(1)$, since the first $UX$ is $AB$ and the second $LX$ is $AB$ as well.

For the second line of (20) the remaining equal-bit tests have $X=(f+h)/2$, with opposite-bit contribution to this linear expression zero. The integral of $L(f+h)$ against $D$ vanishes by the cuts at fixed $a,b$ with the key $a,b,s$. Use [cycle bias (6)](cycle-bias.md) on the full tests. The sign of $\mathcal A$ was chosen to give exactly its input bias.

For $0\le D\le1$ put $R=1-D$, $e=\mathbb E D$, $S_D=\mathbb E D Q$ and $S_R=\mathbb E R Q$. Use the $r_D,\ell$ of §4. The integral over the equal-bit successes at $\tau$ is at most $e-r_D+o(1)$, since only $00$ can have $J=1$ and the number of such tests at $b,s$ is $(1+d_{bs})n/8+o_{L^1}(n)$. Here the normalization for $J$ is $4/(nM)$. On the mismatches the part with two $D$ weights costs at most $[1]_{D,D}=\mathbb E_{b,s}\ell_{bs}\ell_{sb}/2+o(1)$ by (20) and the original pair count. The other part costs at most $S_R+o(1)$ by exchange. Consequently
$$
 S_D-S_R\le e-r_D+\tfrac12\mathbb E_{b,s}\ell_{bs}\ell_{sb}+o(1)
                                 \le 2(e-r_D)+o(1).               \tag{21}
$$
The last step uses $\mathbb E\ell^2\le e+u+o(1)$ as in §4. The same holds with the roles reversed. In addition
$$
      \big|\mathbb E D(m_r(a)+m'_t(c))/2\big|
           \le S_R+\tfrac12\mathbb E_{b,s}\ell_{bs}\ell_{sb}+o(1)
$$
by (20). The mixed term here is charged to the **same** retained triangles, without resampling the probe after a posterior tilt. These constraints do not alone sharpen the scalar margins of §4.


### 7.1. A cut on the mixed pairs of the diamond comparison

At the common rows $r,i$ of the two matchings the signs of [diamond transfer §5](diamond-transfer.md) satisfy
$$
      U_b(r,i)U_s(r,i)=g(r,w)g(r,u)=AB
$$
up to the same flips. The rows have opposite types there. Let $\mathcal L$ be any family with $\mathbb E_\tau 1_{\mathcal L}|Q_\tau|=o(1)$ in the original denominator. Then
$$
   \frac1{n^4}\sum_{b,s}
      \max_{|\alpha|,|\beta|\le1}
      \left|\sum_{\substack{\tau\in\mathcal L_{bs}\\\rho\in\mathcal M_{sb}}}
        \alpha(\tau)\beta(\rho) U_b(r,i)U_s(r,i)\right|=o(1).      \tag{22}
$$
Indeed the first $UX$ and second $LX$ agree with $AB$, and the first $LX$ may be replaced by $UX$ as above. Thus the mixed sum at global scale is controlled by (20), splitting signed weights into positive and negative parts. For nonnegative weights supported on these sets the successful mass is bounded by the score on $\mathcal L$ up to vanishing errors. The maxima at all ordered pairs can be realized simultaneously, since $D$ and $E$ are separate functions and the order of the labels is part of each occurrence. Absorb the sign of each sum into its first weight. This proves (22) with the full denominator, including pairs with sparse opposite lists. It does not assert control on the two equal-type blocks.

[DATA] The switch checks in [the same script](check_tip_costs.py) found 168 opposite pairs on the partial boards, of which 160 had at least one of the four flip defects. The other eight pairs passed both tests. These are small bookkeeping checks of signs only.

