# Choosing the length of the sign-parity test

[PROOF, provisional hand proof, 2026-12-29] This builds on the sign test and the shorter-segment Schur estimate of [rare strips §§1–3](ramsey/rare-strips.md) and the probability spaces of [weighted glue §1](ramsey/weighted-glue.md). A choice between finitely many lengths gives **any** fixed positive exponent of the strip density for fixed density of the second table. The choice need not depend on the host order. We also give a finite bound on the allowed flip error. The proof does not use a long-segment estimate.

## 1. Statement

There are $n$ labels $t$ and a set $D$ of probe arguments of size $dn$, $0<d\le1$. For a random test $z$ let $A_z$ be a set of active labels with an injective assignment $t\mapsto p_z(t)\in D$. Suppose
$$
      \Pr_z(t\in A_z,\ p_z(t)=p)\le1/n,\qquad
                  g(p_z(t),t)=1
$$
on the assigned pairs, with $g$ a sign matrix. Use the actual error, including repetitions,
$$
  \Delta=\mathbb E_z n^{-2}\#\{t,t'\in A_z:
                         g(p_z(t),t')=g(p_z(t'),t)\}.
$$

On two arbitrary finite probability spaces $I,J$ take nonnegative weights $w_{ij}(t)$ of sum at most one at each $i,j$, satisfying the two caps
$$
       \mathbb E_i w_{ij}(t),\quad\mathbb E_j w_{ij}(t)\le C/n,\qquad C\ge1 .
$$
Let $a=\mathbb E_{z,i,j}\sum_{t\in A_z}w_{ij}(t)>0$. For fixed signs $u_i(p),v_j(p),\sigma_{ijt}$ suppose every positive entry has at most $\varepsilon dn$ errors in
$$
                    g(p,t)=\sigma_{ijt}u_i(p)v_j(p),\qquad p\in D.
$$
For an integer $h\ge1$ put
$$
   l_j=2^{j+2}-2\quad(0\le j\le h),\qquad
   q_h(a)=\tfrac14\left(\prod_{j=1}^h l_j\right)^{-4/h}
                         (a/16)^{2/h}.
$$
Then the following disjunction holds with no asymptotic error:
$$
 \boxed{\quad \varepsilon d>\frac{a q_h(a)}{16C}
           \quad\text{or}\quad \Delta>\frac{a^2 q_h(a)}{64C^2} .\quad}     \tag{1}
$$

For a partial Latin table at half density with subcubic four-set count use $z\in Y$ uniform, $t\in Z$ active for a real cell $(p_z(t),z,t)$ with $p_z(t)\in D\subset X$, and $g=2G-1$. Then $\Delta=o(1)$ by the angle flip. At any fixed lower bound on $d$, if the weight of the approximated entries is at least $\delta>0$ then $a\ge\delta d/3$ for all large orders. Indeed the loads $\mathbb E_{ij}w_{ij}(t)$ are bounded by $C/n$ and we may use the cut of $G$ at fixed $C$. Thus (1) gives
$$
        \varepsilon>\frac{\delta}{48 C}q_h(\delta d/3).           \tag{2}
$$
In the application to a second partial Latin table on two parts of size at most $n$, pad to $n$ and take $C=1$. At fixed $\delta,C$ the right hand side is a constant times $d^{2/h}$. One can also choose $h$ of order $\sqrt{\log(48/(\delta d))}$ to get a lower bound of the form $c_{\delta,C}\exp(-C_0\sqrt{\log(48/(\delta d))})$, for an absolute $C_0$. This last assertion concerns the dependence on fixed densities. For a shrinking $D$ use the actual $a,\Delta$ in (1). The cut and angle hypotheses by themselves do not give the needed rates.

## 2. Prune the flip errors first

Suppose both bounds on the right in (1) fail, write $q=q_h(a)$, and put $m=a/8$ and $\theta=mq/(2C)$. For each test keep only the active entries. Remove those wrong at their own assigned probe, losing at most $\varepsilon d\le\theta$ in mean weight by the assignment atom cap. Also discard all entries at a label with more than $\theta n$ bad flip partners in $A_z$. This costs at most $C\Delta/\theta\le a/4$ in mean. Some test retains weight at least $a/2$. Fix it and repeatedly remove vertices of degree below $m$ on either side, with degrees integrated against the other side's original probability measure. The total additional loss is at most $2m$. Keep the resulting nonempty graph, with labels on its edges and weights denoted by $w'$.

For a fixed tested edge $e=(i,j,t)$ declare another edge with label $t'$ a conflict if the first prediction errs at $p_z(t')$ or if the flip between $t,t'$ is bad. The set of these labels has size at most $(\varepsilon d+\theta)n$ by injectivity. At any one vertex the incident weight of suppliers in conflict with $e$ is at most $C(\varepsilon d+\theta)\le qm$. No bound in the opposite direction is needed. In particular with replacement a repeated label at a different slot counts as a conflict.

## 3. A trace ratio at one of the lengths

Use the disjoint union of the two remaining vertex sets with their original masses $\mu_i$ (sum at most two). Ignore zero-mass vertices. Write $W_{ij}=\sum_t w'_{ij}(t)$ on the two cross blocks, extended symmetrically and zero elsewhere. With $d_i=\sum_j\mu_j W_{ij}$ let
$$
          P_{ij}=\frac{\sqrt{\mu_i\mu_j}\,W_{ij}}{\sqrt{d_i d_j}},
         \qquad T_l=\sum_\alpha|\lambda_\alpha(P)|^l .
$$
The matrix $P$ is similar to random walk, with norm one, and has positive eigenvector $b_i=\sqrt{\mu_i d_i}$. From $W^2_{ij}\le W_{ij}$ entrywise and $d_i\ge m$ we have $T_2\le2/m=16/a$. Even traces count weighted closed walks, each step resolved into its labels with weights proportional to $w'_{ij}(t)$.

Choose a length $l=l_j$, $1\le j\le h$, with
$$
                  l^2\sqrt q\,T_{l_{j-1}}\le T_l/2 .             \tag{3}
$$
Indeed the product over $j$ of the left hand sides divided by $T_{l_j}$ telescopes to
$$
        \left(\prod_{j=1}^h l_j\right)^2 q^{h/2}\,
                         T_2/T_{l_h}\le2^{-h}.
$$
Here $T_{l_h}\ge1$.

For two distinct slots, reverse the walk if needed so that the supplier is at forward distance $s\le l/2$ from the tested edge. This preserves weight and roles since each step carries the same label and prediction under reversal. Let $B$ be the matrix of walks of length $s+1$ weighted by the entries of $P$ and retaining only this ordered conflict on first and last steps. The random walk interpretation gives $Bb\le q b$ by the conflict-degree bound on the last step after exposing the first. Since $B\le P^{s+1}$ entrywise, $B^\top b\le b$. Weighted Cauchy yields $\|B\|_{\rm op}\le\sqrt q$. Thus the closed walk weight paying this conflict is at most
$$
          |\operatorname{tr}(B P^{l-1-s})|
          \le\sqrt q\,T_{l-1-s}
          \le\sqrt q\,T_{l_{j-1}},
$$
because $l/2-1=l_{j-1}$. The first inequality uses the eigenbasis of $P$ and the definition by absolute eigenvalues. All $l(l-1)$ comparisons together cost at most half the trace by (3). There exists a conflict-free closed walk.

On this walk the matrix of signs at probes $p_z(t_i)$ versus labels $t_j$ has positive diagonal and opposite off-diagonal entries across the diagonal. Its total product is $(-1)^{l(l-1)/2}=-1$ because $l\equiv2\bmod4$. Yet all predictions are correct, including the diagonal by pruning. Every vertex sign occurs an even number of times in each probe row around the walk, and the product of the edge scalars occurs $l$ times. The predicted total product is positive. This contradiction proves (1).

## 4. Scope of the test

At $h=5$ this supplies the exponent $2/5$ needed in [rare strips](ramsey/rare-strips.md), with a smaller constant than its 22-step estimate. At $h>5$ the exponent improves. This can rule out any proposed second table of density bounded below with relative error $O(d^\alpha)$ for a fixed $\alpha>0$ and every sufficiently small fixed $d$. First fix $h>2/\alpha$, then the probe density, then take large orders. The test does not on its own supply a strip or a table with accurate predictions.

## 5. Conditional tails at an outer symbol

We give details of the application because it links a relative error on a rare strip to a power of the **original list density**. Assume the half regime and $K_\sigma^Y=o(1)$ for either one sign in [centre split §1](centre-split.md). Use any occurrence weights in $[0,1]$ on the triangles
$$
      (a,s,t),(i,b,t),(i,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $W_c$ for the total weight at the outer symbol $c$. On this list set
$$
 y(c,p)=\mathbb E_{\tau\mid c}2F(p,b)g(a,P_b p),\qquad
 d_c(t_0)=\Pr_{p\ \rm uniform}(g(p,c)y(c,p)<-1+t_0).
$$
Here $P_b p=z$ at a cell $(p,b,z)$. With
$$
 c_h(\rho)=\frac{\rho}{384}\left(\prod_{j=1}^h l_j\right)^{-4/h}
                                   (\rho/96)^{2/h}
$$
one has, for every fixed $\rho,t_0>0$ with $t_0<1$ and fixed $h$,
$$
      d_c(t_0)\le (2t_0/c_h(\rho))^{h/2}+o(1)
      \quad(W_c\ge\rho n^2)                                      \tag{4}
$$
outside $o(n)$ symbols. The exceptional set can depend on the weights and parameters. In particular every limiting conditional tail averaged over such symbols with atoms $O(1/n)$ is smaller than every fixed power of $t_0$ as $t_0\downarrow0$.

For clarity we verify the transfer in [rare strips §4](ramsey/rare-strips.md). Fix $c$. Any two of $b,s,t$ determine the record, since $s,c$ give $i$ and $b,t$ also give $i$. Thus we have a partial Latin table $(b,s)\mapsto t$. On the strip in the definition of $d_c$, of density $d$, the mean of
$$
           2F(p,b)(1+g(p,c)g(a,P_b p))
$$
in the conditional occurrence law and full uniform probe denominator, with the strip indicator, is at most $t_0d+o(1)$. Indeed $2F(p,b)$ alone has conditional mean one up to $o_{L^1(p)}(1)$ by the cut and the load at most $n$ per $b$. Now the pattern $F(p,b)=F(p,s)=1$, $g(p,t)=\sigma$ forces a positive product by [centre split (3)](centre-split.md) outside $o(n^4)$ errors. These cost $o(1)$ conditionally after discarding $o(n)$ exceptional $c$ at $W_c\ge\rho n^2$. The pattern has mass at most $t_0d/4+o(1)$. Expand eight times its indicator as $(1+f(p,b))(1+f(p,s))(1+\sigma g(p,t))$. All the terms of degrees one and two have negligible integral. For a degree-two term freeze one of the two indices and apply the other sign's cut to the remaining index and $p$. Pair injectivity bounds the occurrence multiplier by one. The two remaining terms sum to twice the error indicator for the prediction $g(p,t)=-\sigma f(p,b)f(p,s)$. Thus the mean error in the original probe denominator is at most $t_0 d+o(1)$.

Along a sequence with positive excess in (4), $d$ is bounded below. For any small fixed $\zeta>0$ at least half the conditional weight has relative error at most $2t_0+\zeta$ for large orders. There are at least $(\rho/2)n^2$ distinct entries. Applying (2) at $\delta=\rho/2,C=1$ gives $2t_0+\zeta>c_h(\rho)d^{2/h}$. Let $\zeta$ decrease. This proves (4). In particular $c_8(\rho)\ge2^{-38}\rho^{5/4}$, since $\prod_{j=1}^8 l_j<2^{52}$.

## 6. An explicit estimate for the three scores

The next deduction uses the local posterior estimates [axis probes (1)](ramsey/axis-probes.md), [axis saturation (4)–(6)](ramsey/axis-saturation.md) and [axis stability (2),(4)](ramsey/axis-stability.md). We treat these as provisional inputs. Let $S=|Q_X|+|Q_Y|+|Q_Z|$ at the tip, using the three matching scores in axis probes, and write $v_*=n/(1+N/n^2)$. In the setting of §5, take $0<\xi\le1$ and put
$$
              \eta=2^{-416}\xi^{10},\qquad \gamma=\eta^2.
$$
Then for every fixed $C_0>0$ and arbitrary prior fractional deletion with surviving weights $w_\tau$,
$$
  \boxed{\quad\limsup_n n^{-3}\sum_\tau w_\tau
       1_{\{S\ge1-\eta,\ m_w\le C_0 v_*^\gamma\}}\le\xi.\quad}     \tag{5}
$$
Here $m_w$ is the total surviving weight of the tip of the occurrence. The constants are deliberately small. The result gives no positive lower bound on $S$.

Suppose the contrary. Select this event and then one of eight score sign patterns of weight at least $\xi n^3/8$. The $Y$ score can be taken positive. Indeed the baseline gives $Q_Y\ge-o(1)$ in mean deficit, and the other two absolute scores have sum below $.8$ off negligible weight by axis probes (1) at this $\gamma$. Drop symbols $c$ of weight below $\rho n^2$ here, where $\rho=\xi/16$. This loses at most $\rho n^3$ weight. The resulting list has all symbol atoms at most $1/(\rho n)$, retains the lower bound on $S$, and its own multiplicities cannot increase. Use this same list for $y$ in §5 and all further probabilities.

Apply axis saturation in transposed order at the endpoint $C$ of a random tip, with the initial bin trivial. Let $U$ be the private information at this endpoint and take a fresh independent uniform row $p$. Put
$$
             u=\mathbb E[g(p,C)\mid U,p],\qquad X=(1+u)/2.
$$
In the iterated limiting laws of those estimates the two incident squared mean energies at $C$ have sum $2/3-\lambda$ and
$$
          0\le\lambda\le G_*=26\eta,\qquad
          \mathbb E(y(C,p)-u)^2\le(\sqrt{G_*}+2\sqrt\gamma)^2
                                      \le 4G_*.                  \tag{6}
$$
The order of limits is as in axis saturation. The sign of $Q_Y$ fixes the plus alignment used in (6). The prediction is the conditional mean before the likelihood trimming, which has vanishing cost in the averaged laws. The identity $\Pr(g(p,C)=1\mid X)=X$ passes to the limit by testing with continuous functions. We may take subsequential joint limits including the terminal mean $y$, which is bounded by two and whose law does not depend on the private parameters.

Here is the lower-tail estimate needed from the posterior. Write $\mu$ for the limiting law of $X$, $\nu(dx)=2x\mu(dx)$ and $\beta(dx)=2x\,dx$ on $[0,1]$. By [axis stability (4)](ramsey/axis-stability.md), with $D(t)=\int(t-x)_+\,d(\beta-\nu)(x)$,
$$
                \int_0^1 2t^{-3}D(t)_+\,dt\le\lambda+8\lambda^{1/3}.
$$
This input uses the full inverse moment in the limit and the diffuse posterior cap. We do not infer it from mean energies alone. On $[r/2,r]$ we have $D(t)\ge t^3/3-t\nu([0,r))$. Integration gives
$$
            \nu([0,r))\ge r^2/6-(r/2)(\lambda+8\lambda^{1/3}).
                                                                    \tag{7}
$$
Choose $r=2^{-86}\rho^{5/2}=2^{-96}\xi^{5/2}$, so $G_*\le(r/100)^4$. Then (7) gives at least $r^2/12$. The event $X<r,\ g(p,C)=1$ therefore has probability at least $r^2/24$. Except for probability at most $G_*/r^2$ by (6), the difference between $y$ and $u$ is less than $2r$. On this event $g(p,C)y(C,p)<-1+4r$. The limiting probability of this strict event exceeds $r^2/25$.

By (4) at $h=8,t_0=4r$, the same probability is at most
$$
             (8r\,2^{38}\rho^{-5/4})^4=r^2/256 .
$$
For this upper bound in a weak limit use that the event is open, or enlarge the threshold slightly first. The density cutoff on $c$ was fixed before choosing $r$, so the exceptional set in (4) costs zero in the limit. This contradiction proves (5).

More generally for any $h>4$ choose $r=b_h\rho^{(h+2)/(h-4)}$ with $b_h>0$ sufficiently small that $(8r/c_h(\rho))^{h/2}\le r^2/256$. Then choose $\eta=(r/100)^4/26,\ \gamma=\eta^2$. The same proof gives (5) with this choice. In particular every fixed exponent greater than four can be used on $\xi$ in $\eta$, with a correspondingly smaller constant and with $\gamma=\eta^2$. This quantifies a near-boundary obstruction. It does not show that the obstruction is encountered in every host.

## 7. Checks and provenance

The fixed-symbol argument and the one-sided inverse-moment application in §§5–6 are shared with [rare strips §§4–7](ramsey/rare-strips.md). In that note the fixed 22-step comparison gives score deficit proportional to $\xi^{28}$. The change here is the finite weighted length selection (1) and its effect on that power. I checked the two ranges of (4) in that note, including the case $s=11$ where both return exponents are 20, and the factor of four in the passage from (6) to the forced three-bit event. Its shorter-segment argument suffices for (1) here at every distance.

[Finite tests](code/check_codex_adaptive_parity.py) verify 2,016 conflict trace comparisons at lengths $6,14,30,62$ on 36 graphs with parallel labels and asymmetric conflicts. The tests also check 72 telescoping products and 100 exact density comparisons. These checks do not verify the asymptotic posterior estimates used in §6.

**Subsequent comparison.** [Ordered conflicts §§1–7](ramsey/ordered-conflicts.md) gives another argument keeping a single odd half-length, followed by a sharper minority-event projection. Its stronger dependence on $\xi$ uses additional estimates. The finite proof and constants in §§1–6 here are independent of that refinement.
