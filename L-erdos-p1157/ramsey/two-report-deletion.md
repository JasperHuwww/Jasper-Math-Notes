# Arbitrary deletion using two representations

[REVIEW AND CONDITIONAL COROLLARY, provisional hand proof] The local score bound is due to the p1157 session, [two representation tests §§2–5](../two-representation-tests.md), received after [symmetric head charge](symmetric-head-charge.md). We check the part used here and combine it with the original order tilt. All conclusions assume the half regime, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one fixed sign, as in [joint head charge §1](joint-head-charge.md). No small-score assumption is imposed on the surviving list.

Write $R_0=1+N/n^2$, $D_4=\sum_j\sigma_j(g/n)^4$, $M_0$ for the original triangle count and $m$ for the surviving multiplicity. For the clipped agreement fraction $\alpha=\alpha_{bs}$ put
$$
              L(a)=\frac{8(a/4)^4}{2+(a/4)^2}
                   =\frac{a^4}{2(32+a^2)}.
$$

## 1. Check of the peer input

For any dense list with $B=o(n^3/R_0)$ distinct tips the needed conclusion is
$$
                          Q_\omega\ge L(\alpha)-o(1)              \tag{1}
$$
in mean positive deficit. It remains applicable after further selection of positive original mass since this does not increase $B$. Here are the checks for (1).

* Trim whole tips below $\ell$ occurrences on the list, with $\ell/R_0\to\infty$ and $\ell B=o(n^3)$. This uses the number of tips on the list, not the multiplicities of any individual filtered sublist. Draw two representations at the same tip as in the peer note. For list size $M=\Omega(n^3)$ the atom of $(b,s,j,u)$ is at most $1/(M\ell)$, since $b,j,u$ reconstruct the second representation and its tip and $s$ then reconstructs the first. The same holds with the second internal row $r'$ replacing $u$ since $P_b$ is a partial bijection. Each of $j,u,r'$ has atom $O(1/n)$.
* In the first comparison the conditional second label at fixed tip and first label has atoms at most $1/\ell$. For the shadow double-positive kernel $e$ with $\sum e=O(nR_0)$ the weighted mean cost is $O(R_0/\ell)$. For the second comparison, conditional on $h=(b,s,j)$, one needs the mean of **square roots** of the conditional costs. Its square is at most $n^3\sum_{h,u,u'}P(h,u)P(h,u')e(u,u')=O(R_0/\ell)$, equally for $r'$. Using a uniform conditional bound at every $h$ would not follow.
* For a representation write $V_{bs}=\{p\in A_b:I_s=J_s=1\}$, $x_{bs}=|V_{bs}|/n$ and $D=\mathbb E x_{bs}$ under the list law. At a fixed tip the two representations are independent. In the comparison forcing $I_j=0$, the first retained input set is $P_s V_{bs}$, outside $B_b$ up to the flip at $p$. For $J_j=0$ it is $T_s P_b V_{bs}$, outside $A_b$ up to the flip at $P_b p$. Each outside size is $(1/2+o(1))n$ in absolute mean by bounded loads, and the total lost flip mass vanishes by the occurrence keys. The two retained input sets at a tip therefore have expected intersection at least $2D^2-o(1)$ in full units, by conditional independence and Cauchy. On each intersection the opposite cells cannot both be positive except for the first cost above. The two one-direction misses, by exchangeability, each have mass at most the respective original absence probability. This gives $A_I,A_J\ge D^2-o(1)$.
* In either second test, the probe set with that first absence is determined by $h$. If it has mass $v$ and miss mass $w$, a single direction with one miss and one activation is bounded by $w-w^2/v$ by averaging the product of the occupation and vacancy probabilities at the probe. The common-input count gives $(v-w)^2\le2(w-w^2/v)+e_h$. When $w<v^2/(2+v)$ the excess on the left factors as $(v-w)(1+2/v)(v^2/(2+v)-w)$ with the first two factors having product at least two. The zero-mass case needs no division. Since $0\le e_h\le1$, its mean is bounded by the mean square-root cost. Convexity of $v^2/(2+v)$ gives mean miss at least $D^4/(2+D^2)-o(1)$ per test.
* The requested activations of the negative predictor are $g(p,u)=\sigma$ on $I_j=0$ and $g(p,u)=-\sigma$ on $J_j=0$. One is already a vacancy, the other uses the flip to $g(r',P_b p)=-1$. They are disjoint up to the flip error. The first predictor is positive on $V_{bs}$. Depending on the common bit $W_\omega$, charge the first positive-to-negative error or the second negative-to-positive error. The two occurrence marginals agree, so the sum of those two directional errors is one full prediction error, not twice that error. By the baseline its mass with uniform probe on all rows is $\mathbb E Q_\omega/4+o(1)$. This proves $\mathbb E Q_\omega\ge8D^4/(2+D^2)-o(1)$. Localize on any dense set of violations by binning $x_{bs}=\alpha/4+o_{L^1}(1)$, yielding (1).

At $N=O(n^2)$ the tip condition holds for the entire list by [positive outputs §2](positive-outputs.md) or §4 of the peer note. At $N=o(n^3)$ one may always use (1) on occurrences with $m>T$ when $T/R_0\to\infty$, since there are at most $M_0/T$ represented tips. This works even if a further order filter leaves singletons.

## 2. Scored deletion at the angular error scale

For all three rows of [symmetric head charge §1](symmetric-head-charge.md), replace the earlier size condition for positive score by
$$
                        T/R_0\longrightarrow\infty .              \tag{2}
$$
At $N=O(n^2)$ no extra lower bound on $T$ is needed for the score assertion. In either case the same liminf fractions $.055,.015,.00005$ of original mass after arbitrary quarter deletion can require **both** $m>T$ and $Q_\omega>1/16416$.

Indeed in [joint head charge §6](joint-head-charge.md) choose the permitted orders with $\alpha\ge .25001$. Their high-multiplicity mass after deletion has lower limit at least $1/2-u-1/4$ in each row. This part of the proof does not use a posterior bound. On this selection use (1) and $L(.25001)>L(1/4)=1/16416$. The strictly positive slack allows the stated score threshold with no fixed loss of fraction. Condition (2) is weaker than $T\ge c n/v_*^{1/3}$ since $v_*=n/R_0\to\infty$. The spectral hypotheses of the three rows remain in force.

## 3. Explicit fractions at quadratic count

For $N=O(n^2)$, $0<a\le1/2$, $0<q<L(a)$ and $\kappa\ge0$, deletion of any $\delta M_0$ or fewer occurrences leaves a fraction in original units with
$$
       \alpha\ge a,\qquad Q_\omega>q,\qquad mD_4>\kappa
$$
of lower limit at least
$$
             1-a-\delta-\frac{32\kappa}{L(a)^2}.                  \tag{3}
$$
On every unordered pair the agreement fractions are complementary. The original weights of the two orders sum to one on the unordered-pair scale and equal the two agreement fractions up to negligible integrated errors by [reverse words §5](../reverse-words.md). Thus at least $1-a-o(1)$ original mass has $\alpha\ge a$. Subtract $\delta$, then apply (1) with score threshold $L(a)-\epsilon>q$. At tips with $mD_4\le\kappa$, the total of $Q_\omega^2$ over these surviving occurrences is at most
$$
           \frac{\kappa}{D_4}\sum_{a',b,c} Q(a',b,c)^2
                  \le4\kappa n^3
$$
by [centre split (3a)](../centre-split.md). Divide by $M_0(L(a)-\epsilon)^2$ and let $\epsilon$ decrease to zero.

For quarter deletion take $a=1/2$, $q=1/1033$ and $\kappa=1/(256\cdot1032^2)$. Since $L(1/2)=1/1032$, the lower limit in (3) is **at least $1/8$**. Also, if $\limsup B_g(AT)<1/1032$ for some $A\to\infty$, at least $1/4$ in liminf have $Q_\omega>1/1033$ and $m>T$, by (1) and [tip incidence (16)](tip-incidence.md) on the same orders. In the latter application compare $B_g(AT)$ with $L(1/2)$, not with the smaller reporting threshold. Neither statement gives a fixed polynomial rate in $n$ without a spectral estimate. Both rely on the vanishing-sign hypothesis. They do not prove the strict half gap.

[DATA] [Checks](check_two_report_deletion.py), seed 572, include exact checks of both score thresholds, (3) at the displayed constants, 10,100 conditional charges, 5,000 tilted pairs and 32 sign assignments. On 114 finite boards the script checks the fourth-moment inequality, with 492 random quarter deletions on the nonempty triangle lists, 1,163 surviving square budgets and 21,700 reconstructions of the second representation. The same script includes 13,684 rank-ratio checks for [two-way switch (12)](two-way-switch.md). These are finite calculations only.
