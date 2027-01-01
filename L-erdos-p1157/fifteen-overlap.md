# A finite overlap test with an adjustable posterior cutoff

[PROOF, provisional hand proof] This sharpens the first bound of [fifteen power (12)](fifteen-power.md). It distinguishes two statistics of the actual table. The first is a common mass of two laws on a split cube with its first corner. The second measures the concentration of posterior transitions. The latter can be tested after discarding low-weight keys.

## 1. Quantities and bounds

For each choice of output axis, written first, define
$$
      I_X=\frac1{n^5}\sum_{(x,y,z)\in T}\sum_s
                          \min(G_7(s,y,z),J_{xs}/n),\qquad
      I=\max_X I_X .                                             \tag{1}
$$
This uses the raw closed-page pair counts $J$ at that axis. Relative to [fifteen pins (1)](fifteen-pins.md) the second experiment chooses a uniform input on the entire part and discards undefined entries. Let $K=\mathcal N/n^4$, $R=1+K$, $\Delta=(1/2-d)_+$, $U=U_{15}$. With an absolute constant,
$$
        \boxed{\quad I^2\ll \Delta+\sqrt{K/n}+(KU/n^3)^{1/3}.\quad} \tag{2}
$$
In the other direction, at $d\ge1/3$,
$$
        I_X\gg 1/D_7,\qquad
        D_7=1+n^{-7}\sum_{s,y,z} G_7(s,y,z)^2\le R.               \tag{3}
$$
In fact the total raw mass is at least $d^8$. Discard $J_{xs}<c n^3$ and $G_7(s,y,z)>C D_7 n^2$ at costs at most $c$ and $1/C$. Use the pointwise minimum on the remainder. The upper bound on $D_7$ is [five and seven (2)](five-seven.md).

For example if $\Delta=o(I^2)$ and $K/n=o(I^4)$ then $U\gg I^6 n^3/K$. Using (3) recovers the first bound in fifteen power (12), and allows $D_7$ to replace $R$ in all but one factor of the powers there. A small sixth trace as in [fifteen pins (7)](fifteen-pins.md) suffices to bound $D_7$.

## 2. A more local form

Fix any $\gamma\in(0,1)$ for the active vertices in (2) of fifteen power. Use its laws $\lambda_D$, masses $b_D$ and normalized laws $\pi_D$. For each axis choose $0\le\tau\le1$ and put
$$
      B_X=\mathbb E_D 1_{\{b_D\ge\tau,\ b_D>0\}}\,
                                  b_D\pi_D\pi_D^\top .
$$
Thus the retained key distribution uses mass $b_D/n^3$ and the two draws have law $\pi_D$. Use ordinary unnormalized matrix trace and Frobenius norm. Set
$$
      \beta=\max_X(1-\textstyle\sum_{x,s} B_X(x,s)),\qquad
      e_0=\max_X\operatorname{tr} B_X,\qquad
      r=\max_X n^2\|B_X\|_{\rm Frob}^2 .
$$
The discarded mass includes the inactive vertices. We claim the finite estimate
$$
                    I^2\ll_\gamma
             \Delta+\beta+e_0+\sqrt{rU/n^3}.                       \tag{4}
$$
In particular at a fixed positive overlap and vanishing $\Delta,\beta,e_0$ it is enough to use $r$ in place of $K$ in the denominator of the lower count. All tests are in the unaltered table. The constants need not be uniform as $\gamma\downarrow0$.

## 3. Proof of (4)

Denote the right expression by $v$. It suffices to consider $v\le 1$. Complete the missing marginal of $B_X$ to $1/n$ by private singleton keys. This is possible entrywise by (2) of fifteen power. The one-shift success in this probability mixture is at most $v$ by including the diagonal, the private mass, and Frobenius Cauchy against $W$ from fifteen power restricted to the missing targets. The latter term is at most $\sqrt{rU/n^3}$. Its transported versions with one and two moves satisfy the same bound for the retained mixture. Indeed the pair matrix is averaged over simultaneous partial injections. This contracts both its Frobenius norm and its diagonal sum. The cost is at most thirteen.

By (4) of fifteen power the global normalized degree deviations from half have squared means $O(v)$. The mean absolute signed degrees at zero moves are $O(\sqrt v)$ and the two-draw opposite-sign failure at a real entry costs $O(v)$ as in (7) there. These estimates apply on retained keys. They also apply to uniform keys with weights $\lambda_D$ and both draws from that law, up to constants depending on $\gamma$. For the squared degrees and the failure use $b_D^2\le b_D/\gamma$ on **all** ordinary keys. To see the bound even on discarded keys, restore them first in the original normalized experiment. Their success costs at most $\beta$, and the marginal on the inactive vertices can still be filled privately. After one or two transports use the signed expansion of (5) there and the $O(\sqrt v)$ mean absolute global degree deviation. This gives mean squared signed degree $O(\sqrt v)$ on the retained transported laws.

Use uniform $D$ with $\lambda_D$ on $X$ and the retained posterior **key weights** on $Y$ with $\pi_E$ on the vertices. Write $B=B_Y$. The mass of a defined open path $z=P_Dy$ for a fixed pair of keys is $m=\pi_E(\operatorname{dom}P_D)$. By the three successive transports $\mathbb E(m-1/8)^2=O(\sqrt v)$ in this key measure. For the three-owner test on $(s,t,z)$, $s\sim\lambda_D$, $y,t\sim\pi_E$, the fixed-$z$ array is the matrix in §5 of fifteen power with this $B$. Its squared Frobenius norms sum to $O_\gamma(r/n^3)$ as there. Hence the missing successes cost $O_\gamma(v)$. The actual successes cost at most
$$
            \frac{\operatorname{tr}(J^Y B)}{\gamma n^4}
                         \le e_0/\gamma .
$$
Indeed, remove the $a_s$ denominator by its bound and close the $Y$-page. Both $J^Y,B$ are positive semidefinite and $\|J^Y\|_{\rm op}\le n^4$. This avoids a square root on the actual contribution.

Each lower sign moment in the expansion of this success costs $O_\gamma(\sqrt v)$ as in §5 of fifteen power, since the retained marginal is bounded by $1/n$. Thus the negative sign in (9) there has error $O_\gamma(\sqrt v)$. The same product approximation using $m\ge1/16$, and charging the remaining keys by the squared path-mass error, gives the positive sign in (10) with error $O_\gamma(\sqrt v)$. Its weights are now $A(x,s)B(y,t)$, $A=\mathbb E_D\lambda_D\lambda_D^\top$. Hence the two weights in (11) there with the new $B$ have common mass $O_\gamma(\sqrt v)$.

Sum the common mass first over $t$. At active $x,s$ it dominates the summand of (1) including its normalization, times $n\sum_t B(y,t)$. This factor lies in $[0,1]$ and has mean at least $1-\beta$. The marginal in $y$ in (1) is bounded by $1/n$ from the first weight. The same holds for $x,s$, so the inactive vertices cost at most $2\beta$. This proves (4).

## 4. Optimizing without an extra regularity hypothesis

For $\tau>0$ the elementary estimates are
$$
 r\le K/(\gamma^2\tau),\qquad e_0\le\sqrt{K/n}/\gamma .
$$
For the first use maximum row sum $1/n$ and trace at most $K/(\gamma^2 n\tau)$, by the ordinary second moment of $\lambda_D$. For the second use the diagonal estimate of fifteen power §7. At fixed $\gamma=\alpha/200$ with $\alpha=1/100$ we need also to bound the inactive mass.

If the expression $v_0=\Delta+\sqrt{K/n}+(KU/n^3)^{1/3}$ tends to zero, then $u=o(1)$ in §3 of fifteen power since $K$ stays bounded below near half. Thus every inactive vertex has degree below $\alpha n$ for all late terms. In the **full** posterior experiment (3) there with the true diagonal separated as in §7 gives nonprivate success $O(v_0)$. Absorb private rows by exactly the same coefficient as in §3. Hence the three degree errors in mean square and the inactive fractions are $O(v_0)$. Now $\beta\le O(v_0)+\tau$. Take $\tau=(KU/n^3)^{1/3}$ in (4), using $\tau=0$ and zero missing term if $U=0$. This gives (2) on every sequence with $v_0\to0$, with a uniform constant for late terms. Since $I\le1$, failure of any uniform constant would yield such a sequence. This proves (2).

## 5. A lower test on the Gram matrix alone

Write $d_s=J_{ss}$ just in this section and omit vanishing denominators. One has the finite comparison
$$
      \left(\frac1{n^5}\sum_{x,s}\frac{J_{xs}^2}{\sqrt{d_xd_s}}\right)^2
                  \le 8 I_X.                                     \tag{5}
$$
This strengthens the qualitative test [fifteen pins (5)](fifteen-pins.md) when combined with (2) or (4).

By symmetry it suffices to bound the sum on $d_x\ge d_s$ and multiply by two. At each $(x,s)$ expand one $J_{xs}$ by summing $G=G_7(s,y,z)$ over the entries $(x,y,z)$. Apply Cauchy with weight $\min(G,J_{xs}/n)$. The first factor squared is at most $n^5 I_X$. The second is bounded in square by the sum of
$$
             \left(G+\frac{nG^2}{J_{xs}}\right)
                         \frac{J_{xs}^2}{d_xd_s}.
$$
The first term costs at most $n^5$ by the Gram bound and the total page-pair count. In the second term $J_{xs}/(d_xd_s)\le 1/d_s$ in this order. Hence the cost is at most $n\sum_s n^3=n^5$ by [fifteen pins (4)](fifteen-pins.md). This proves (5). In particular (5) uses no maximal-load assumption and does not treat the pin law as symmetric in the corner.
