# One label projection for mixed products after occurrence deletion

[JOINT PROOF, provisional hand proof] Use [mixed output charge (4)](mixed-output-charge.md) at half density with $N=O(n^2)$ and $K_-^Y+|Q_*|=o(1)$. The one-probe sign relation used here is from [missing paths](../missing-paths.md), and correlation on a fixed fibre appears in [fibre descent §2](../fibre-descent.md). [Missing energy](missing-energy.md) already gives full sublinear approximation for the two individual adjacent signs even at subcubic count. Here the label operator is explicit, depends on the surviving occurrences, and works for mixed products of every fixed degree. We also give a short full approximation argument on the unrestricted list.

## 1. Normalizations and deletion

Start with $M_0=(1/8+o(1))n^3$ unmarked triangles $\tau=((a,s,t),(r,b,t),(r,s,c))$ with the three outer holes. Write $\omega=(a,b,c)$, and
$$
 W_\omega^X(p)=1_{A_b}(p)g(p,c)g(a,P_b p),\qquad
 W_\omega^Z(z)=1_{B_b}(z)g(T_b z,c)g(a,z).
$$
All probe spaces use the full uniform measure. Let $F_s=f(\cdot,s)$, $H_s=h(s,\cdot)$ as sign vectors. Then
$$
      \langle F_s,W_\omega^X\rangle
           =(1+d_{bs})/4+o_{L^1(\tau)}(1)
           =\langle H_s,W_\omega^Z\rangle+o_{L^1(\tau)}(1).        \tag{1}
$$
In fact the exact baseline outside $o(n^4)$ tests gives $W=f$ on $g(p,t)=-1$ and $W=h$ on $g(p,t)=1$ inside the matching. For $fW$ the agreement of $f,h$ contributes $(1+d_{bs})/4$ in full units, and on the disagreement set the remaining term has mean absolute error $o(1)$ over occurrences. Use the cut of $g$ on this fixed set at $b,s$, with $t$ injective. For $hW$ the remaining term has opposite sign. Thus by (4) of mixed output charge, both correlations are at least $1/6$ in mean deficit. Both probe norms squared are $1/2+o(1)$ in occurrence mean.

Select **any** surviving list $\mathcal L$ by deletion of individual occurrences, with
$$
       \alpha=|\mathcal L|/n^3,\quad
       m_\omega=\#\{\tau\in\mathcal L:\text{tip }\omega\},\quad
       B=\#\{\omega:m_\omega>0\}.
$$
Thus deleting a fraction $\delta$ from the original list gives $\alpha=(1-\delta)M_0/n^3$. All error terms below use the original full scale. At each surviving tip a label $s$ occurs at most once. Write $a_\omega$ for its zero-one vector of labels. Form the positive semidefinite matrix
$$
                J=n^{-2}\sum_{\omega:m_\omega>0}
                               a_\omega a_\omega^\top/m_\omega.     \tag{2}
$$
Then $J$ is symmetric with row sums at most one by the key $a,b,s$, $\sum_{s,s'}J_{ss'}=\alpha n$, and $\operatorname{tr}J=B/n^2$. The measure $J_{ss'}/n$ is exactly the two-label law obtained by drawing a surviving occurrence with mass $n^{-3}$, then resampling independently at its tip on the surviving list.

Moreover $B=o(n^3)$ uniformly in the deletion. By (4) of mixed output charge the pairs with $d_{bs}<-1/2$ carry negligible original mass. The bounded-own-multiplicity argument of [positive outputs §2](positive-outputs.md) works unchanged for $d_{bs}\ge-1/2$ since it only needs a fixed positive lower bound on $(1+d_{bs})/8$. Thus all tips of bounded multiplicity on the full list carry negligible mass, and there are at most $M_0/K$ tips of multiplicity larger than $K$. This already bounds $B$ on any surviving list. In particular for every fixed $K$, the survivors on tips with **surviving** multiplicity at most $K$ number at most $KB=o(n^3)$.

## 2. A common label projection

For nonnegative integers $i,j$ with $k=i+j\ge1$ put
$$
 D_s=F_s^{\otimes i}\otimes H_s^{\otimes j},\qquad
 V_\omega=(W_\omega^X)^{\otimes i}\otimes(W_\omega^Z)^{\otimes j},
       \qquad c_k=18^{-k}.
$$
Repeated coordinates are allowed. The matrix $D$ has rows $D_s$ and squared norm one averaging also over $s$. For every fixed $k$,
$$
 \boxed{\quad\frac1n\sum_{s,s'}J_{ss'}
              \langle F_s,F_{s'}\rangle^i\langle H_s,H_{s'}\rangle^j
           =\langle D,JD\rangle\ge\alpha c_k-o(1).\quad}           \tag{3}
$$
Indeed, the left side equals
$$
         n^{-3}\sum_{\omega:m_\omega>0} m_\omega
                 \left\|\mathbb E_{s\mid\omega} D_s\right\|^2 .
$$
Test each conditional mean against $V_\omega$. By (1) the correlation is at least $6^{-k}$ in integrated mean deficit and $\|V_\omega\|^2=2^{-k}+o(1)$ in that same measure. One can avoid any small denominator by using $\|v\|^2\ge 2\cdot 3^{-k}\langle v,V_\omega\rangle-3^{-2k}\|V_\omega\|^2$. This gives exactly (3), including odd exponents and all diagonal terms.

Fix $\alpha\ge\alpha_0>0$ and degree budget $q\ge1$. With $t=\alpha_0 c_q/2$ and $\Pi=1_{(t,1]}(J)$,
$$
        \operatorname{rank}\Pi\le B/(tn^2)=o(n),\qquad
        \|\Pi D\|^2\ge\alpha c_k/2-o(1)\qquad(1\le k\le q).         \tag{4}
$$
Use $J\le I$ and the eigenvalue cutoff. This is a single subspace for both sides and every indicated mixed product, determined before choosing the probes or the degree split. The estimate is for **positive energy**, without full approximation at product degrees. The rank must diverge: for $i=1,j=0$, a bounded rank captures $o(1)$ by the cut on $f$. In particular $B/n^2\to\infty$ for dense surviving lists here. For a finite version, Cauchy in the eigenbasis or the singular value bound on $D$ gives
$$
      B/n^2\ \ge\ (\alpha c_k-o(1))/\|D\|_{\rm op}^2               \tag{5}
$$
in probability norms whenever the numerator is positive. For example, any fixed mixed product with squared operator norm $O(1/n)$ is incompatible with the hypotheses. One must not replace the spectral energy of $D$ by a count with independent labels in (3).

## 3. Simultaneous positive neighbours inside the same tip

There is a separate consequence for actual pairs, avoiding cancellation when both single correlations are negative. Fix $0<\lambda<1/18$. At a cost of $o(n^3)$ original occurrences require both correlations in (1) to be at least $1/6-\epsilon$ and both squared probe norms at most $1/2+\epsilon$, with $\epsilon>0$ small enough that
$$
                  c=(1/6-\epsilon)^2/(1/2+\epsilon)>\lambda .
$$
Work inside the good part of each surviving tip. Every nonempty subset of its labels has mean pairwise $F$ inner product at least $c$, by testing its mean vector against $W_\omega^X$. The same holds for $H$. Consequently no set of $r> (1-\lambda)/(c-\lambda)$ distinct labels can have all off-diagonal $F$ correlations below $\lambda$, and likewise for $H$. Join two distinct labels if both correlations are at least $\lambda$. An independent set has fewer than $R(r,r)$ labels by colouring each missing pair by a failed coordinate. This uses only the elementary finite two-colour Ramsey theorem.

In any subset of $l$ vertices the sum of degrees in its induced graph is at least $l^2/R(r,r)-l$ by the independence bound, for example by selecting vertices preceding all their neighbours in a random order. In particular the number with degree below $\eta m_\omega$ is at most $R(r,r)(1+\eta m_\omega)$. Summing gives
$$
 \lim_{\eta\downarrow0}\limsup_n n^{-3}
  \#\{\tau\in\mathcal L:\ \text{fewer than }\eta m_\omega
       \text{ other surviving labels pass both tests}\}=0.         \tag{6}
$$
Indeed $B=o(n^3)$ and discarded occurrences cost $o(n^3)$. This remains true if we require the passing labels to be good as well. The graph of passing pairs has $o(n^2)$ edges globally by the cuts. This statement concerns the locally sampled pairs, with no transfer of an arbitrary global exceptional set to the conditional measure.

## 4. Retaining first-order energy in proportion to surviving mass

Let $r=|\mathcal L|/M_0=1-\delta$. For every fixed $t>0$ there is one explicit orthogonal projection $\Pi$ in label space such that
$$
 \boxed{\quad \operatorname{rank}\Pi\le170 B/(tn^2),\qquad
       \min(\|\Pi F\|^2,\|\Pi H\|^2)
                   \ge r-8\sqrt{t\alpha}-o(1).\quad}               \tag{7}
$$
The matrices $F,H$ here have sign rows $F_s,H_s$ in §1. The same projection satisfies $\|\Pi D\|^2\ge\alpha c_k-t-o(1)$ for every fixed product of §2. In particular, if an adversary deletes a quarter, the first-order energy on **each** side is at least $3/4-\epsilon-o(1)$ at a common rank $O_\epsilon(B/n^2)$ for every fixed $\epsilon>0$. Allowing $t\downarrow0$ slowly gives $3/4-o(1)$ at a common sublinear rank. This is a constraint on the small-score missing-sign regime. It does not force any surviving score to be positive.

**Prediction.** Write $k_{bs}$ for the **original** number of occurrences at $(b,s)$, $l_{bs}$ for the retained count, and $\rho_{bs}=l_{bs}/k_{bs}$ or zero if empty. Put $w_{bs}=\min(13,n/k_{bs})$ or zero if empty. Almost all pairs have $k_{bs}\ge n/13$ since $k_{bs}/n=(1+d_{bs})/8+o_{L^1}(1)$ and the bias cap is $1/3$. For surviving tips set $u_\omega(s)=a_\omega(s)w_{bs}$. Use the bounded predictor
$$
       \widehat F_s(p)=\frac4{n^2}\sum_{\omega}u_\omega(s)W_\omega^X(p)
$$
and similarly $\widehat H$ with $W^Z$. The same label vectors work for both predictions.

For each pair let
$$
 L_{bs}(p)=1_{A_b}(p)\frac{f(p,s)+h(s,P_b p)}2.
$$
This takes values zero and $F_s(p)$. Then
$$
          \widehat F_s(p)=4\mathbb E_b\rho_{bs} L_{bs}(p)
                                      +o_{L^2(s,p)}(1).            \tag{8}
$$
Indeed, the bounded $w_{bs}$ allow the original $o(n^4)$ baseline failures without resampling. At fixed $b,s$, the sum of the $g(p,t)$ terms in [saturated outputs (4)](saturated-outputs.md) now uses the subset of $t$ corresponding to retained occurrences. The sum over $p$ of the absolute row sums on **any** such subset is $o(n^2)$ uniformly by the cut, even if the subset depends on the entire host. The coefficient depending on $p,b,s$ has modulus at most one. Sum first and then normalize. The clipping pairs cost $o(1)$ by boundedness, giving (8). This reasoning permits arbitrary occurrence deletion fixed before the probe, not separate decisions for each test edge.

On the unrestricted list $4\mathbb E_b L_{bs}(p)=F_s(p)+o_{L^2(s,p)}(1)$. For the $f$ term use the row degrees. For the other term,
$$
        \mathbb E_b1_{A_b}(p)h(s,P_b p)=\mathbb E_z G(p,z)h(s,z).
$$
Use the cut of $g$ uniformly for the $h$ row test, and the degree concentration for $h$. In particular the bounded function
$$
               Y(s,p)=4\mathbb E_b\rho_{bs}|L_{bs}(p)|
$$
is nonnegative and at most $1+o(1)$ in mean positive excess. Its mean is exactly the retained fraction up to $o(1)$, since
$$
 \mathbb E Y
    =\mathbb E_{b,s}\rho_{bs}(1+d_{bs})+o(1)
    =8\mathbb E_{b,s}l_{bs}/n+o(1)=r+o(1).
$$
Here $\mathbb E_p|L_{bs}(p)|=(1+d_{bs})/4+o_{L^1(b,s)}(1)$, with the full $p$ denominator. Therefore $\widehat F=F Y+o_{L^2}(1)$ entrywise and
$$
       \langle F,\widehat F\rangle=r+o(1),\qquad
       \|\widehat F\|^2\le r+o(1),\qquad
       \|F-\widehat F\|^2\le\delta+o(1).                           \tag{9}
$$
The same holds for $H$ by transposition of the two inputs. In particular there is no square-root loss on the deleted mass in the squared error.

**Projection.** Put
$$
     J'=n^{-2}\sum_{\omega:m_\omega>0}u_\omega u_\omega^\top/m_\omega.
$$
Let $\Pi$ project orthogonally onto the sum of the two ranges of $1_{(t,1]}(J)$ and $1_{(t,\infty)}(J')$. Its rank is at most the sum of the traces divided by $t$, hence at most $(1+13^2)B/(tn^2)$. It contains the subspace in §2 at threshold $t$ and its orthogonal complement has $J'$ quadratic form at most $t$. No commutation of $J,J'$ is needed.

For ordinary Euclidean matrix coordinates put $U_{s\omega}=u_\omega(s)/(n\sqrt{m_\omega})$ and $Z_{\omega p}=\sqrt{m_\omega} W_\omega^X(p)$. Then $UU^\top=J'$ and $\widehat F=4UZ/n$. Thus
$$
 \|(1-\Pi)\widehat F\|^2
       \le 16t\,\|Z\|_{\rm Frob}^2/n^4\le 16t\alpha .
$$
Use $\|\Pi F\|^2\ge2\langle F,\Pi\widehat F\rangle-\|\Pi\widehat F\|^2$ and (9). This proves (7) for both matrices.

**Quantile form.** Order the original tips by decreasing multiplicity, and let $r_B$ be the fraction of occurrences in the first $B$ tips. Take these as the entire surviving list. For either sign matrix on the label side, the sum of its leading $\lceil170B/(tn^2)\rceil$ squared singular values in probability normalization is at least
$$
                     r_B-8\sqrt{t\,r_B M_0/n^3}-o(1).             \tag{10}
$$
The errors are uniform in $B$. For $B$ beyond the support use all tips. This controls the entire retained-mass profile, including when a bound on the largest multiplicity alone would lose most of the information.

## 5. Multiplicity thresholds in the original denominator

Let $\beta_T$ denote the mass, divided by $M_0$, of any surviving sublist on which each tip has at least $T\ge1$ **surviving** occurrences. For $0<\epsilon<1$ and either sign $D=F,H$,
$$
        (1-\epsilon)\beta_T
           \le \sum_{j\le \lceil 170(1+o(1))n/(\epsilon^2 T)\rceil}
                    \lambda_j(D)^2+o(1),                           \tag{11}
$$
where $\lambda_j(D)$ are singular values of $D/n$. The two sides can again use a common label projection. Indeed if $\alpha>0$ take $t=\epsilon^2\beta_T^2/(64\alpha)$. All the finite projection bounds of §4 hold for moving thresholds, since the only asymptotic errors come before projection. Use $B\le\alpha n^3/T$ and $\alpha=\beta_T M_0/n^3$. The rank is at most $170\cdot64(M_0/n^3)^2n/(\epsilon^2 T)$. The case $\alpha=0$ is immediate. One may discard whole tips below $T$ *after* an adversarial occurrence deletion, applying the claim to the rest.

This is an upper bound on the mass of high multiplicities given a spectral restriction. It gives no unconditional lower bound on the high-multiplicity mass and does not by itself establish the score or the per-tip cost test for arbitrary quarter deletion.

[DATA] [Finite checks](check_tip_incidence.py) tested 266 incidence laws under four selection rules on partial Latin tables, 34,244 predictor entries with explicit flip, cut and clipping remainders, 1,330 mixed Gram expansions and 532 two-space projection inequalities, including 95 surviving tips with repeated representations. Incidence and prediction identities were rational, the projections used numerical Jacobi rotation with residual checks. These are checks of finite algebra, not simulations of the limiting hypotheses.

## 6. Either vanishing sign, arbitrary scores and a charge before conditioning

We now **drop** the global small-score hypothesis and relax to $N=o(n^3)$ with either one fixed $K_\sigma^Y=o(1)$. No cap $|d|\le1/3$ is used in this section. Retain the original $k_{bs}$ and use any fixed $C\ge1$. At each pair choose
$$
      0\le w_{bs}\le\min(C,n/k_{bs})
$$
with weight zero if empty. On any surviving list define
$$
 S_w=n^{-3}\sum_{\tau\in\mathcal L}w_{bs}(Q_\omega)_+,\qquad
 R_w=n^{-3}\sum_{\tau\in\mathcal L}w_{bs}(1+d_{bs}).
$$
For the projection of §4 with these weights and threshold $t>0$,
$$
 \boxed{\quad\min_{D=F,H}\|\Pi D\|^2
             \ge R_w-8S_w-8\sqrt{t\alpha}-o_C(1),\qquad
         \operatorname{rank}\Pi\le(1+C^2)B/(tn^2).\quad}           \tag{12}
$$
Weights may depend on all surviving occurrences. There is still no dependence on the test probe. One can optimize the main term by taking the largest allowed weight where the conditional surviving average of $1+d_{bs}-8(Q_\omega)_+$ is positive and zero elsewhere. A uniform consequence, writing $S=n^{-3}\sum_{\mathcal L}(Q_\omega)_+$ and using the maximal weights everywhere, is
$$
       \min_{D=F,H}\|\Pi D\|^2
          \ge r-8/C-8C S-8\sqrt{t\alpha}-o_C(1).                  \tag{13}
$$
In particular if just the **surviving** score satisfies $S=o(1)$, a common rank $O_\epsilon(B/n^2)$ captures $r-\epsilon-o(1)$ for either vanishing sign. This includes a list selected using scores and a list further thinned by adversarial deletion. The constants for the unrestricted small-score case at quadratic count are better in (7).

**Proof.** On $A_b$ define $W^0_\tau$ by taking $f(p,s)$ if $g(p,t)=\sigma$ and $h(s,P_b p)$ otherwise. Zero-pad outside $A_b$. The baseline test gives $W_\omega^X\ge W^0_\tau$ except for $o(n^4)$ failures. Its positive set has size $n/4+o_{L^1(\tau)}(n)$, hence
$$
           \mathbb E_p|W_\omega^X-W^0_\tau|
                   =(Q_\omega)_+/2+o_{L^1(\tau)}(1).
$$
The transposed statement holds identically after moving the probe along $P_b$. For the prediction in §4 this change therefore costs at most $2S_w+o_C(1)$ in mean absolute error. In $W^0_\tau$ the term with $g(p,t)$ again disappears by the uniform cut estimate on the selected $t$ list. Thus
$$
    \mathbb E_{s,p}|\widehat F_s(p)-F_s(p)Y(s,p)|\le2S_w+o_C(1),
      \qquad Y=4\mathbb E_b(w_{bs}l_{bs}/n)|L_{bs}(p)|.
$$
The coefficient $w_{bs}l_{bs}/n$ lies in $[0,1]$. As in §4, $Y\le1$ in mean excess and $\mathbb E Y=R_w+o_C(1)$. Also $|\widehat F_s(p)|\le4\mathbb E_b 1_{A_b}(p)\le2$ in mean excess by degree concentration. Both quantities are bounded by four everywhere.

For $-2\le x\le2$ and $0\le y\le1$ the scalar bound
$$
                        2x-x^2\ge y-4|x-y|
$$
follows by subtracting $2y-y^2$ and using $|2-x-y|\le4$. Apply it to $x=F_s(p)\widehat F_s(p)$ and $y=Y(s,p)$ after clipping to these ranges at $o(1)$ mean cost. This gives
$2\langle F,\widehat F\rangle-\|\widehat F\|^2\ge R_w-8S_w-o_C(1)$.
Project as in §4 and do the same for $H$. This proves (12). For maximal weights, $R_w=8\mathbb E_{b,s}(w_{bs}k_{bs}/n)(l_{bs}/n)+o_C(1)$. Only pairs with $k_{bs}<n/C$ lose mass relative to $r$, and their total loss is at most $8/C+o_C(1)$. This yields (13).

To see why $B=o(n^3)$ still holds here, fix $\eta>0$. Pairs with $1+d_{bs}<\eta$ have original mass at most $(\eta/8+o(1))n^3$. For the rest the argument in positive outputs §2 applies with a fixed positive lower bound on $11$ density, for either sign. Keep one occurrence per tip if there are positively many distinct tips on that scale. This contradicts the same moving-glue argument. Now send $\eta$ to zero.

**A product test with a wider score range.** In this same setting, on any list with
$$
                       1+d_{bs}-2(Q_\omega)_+\ge\gamma>0           \tag{14}
$$
the proof of (1) with $W^0_\tau$, followed by its $L^1$ error above, gives both correlations at least $\gamma/4$ in integrated mean deficit. Thus (3) holds with $c_k=(\gamma^2/8)^k$, and (6) holds for each $0<\lambda<\gamma^2/8$. No use of (12) is needed here. Condition (14) is a per-occurrence condition on the joint score and bias. It need not survive a change of probability law at individual probes.

This does not turn the occupied-sign mean bound into an upper bound on the highest quarter. The scored multiplicity cost of [tip costs §1](tip-costs.md) still requires a lower bound under the original occurrence law.

[DATA] The same script checks the scalar loss on 2,425 rational pairs, the baseline error on 714 exact partitions with failures restored and 6,555 clipping costs at fixed and varying list sizes.

## 7. A simultaneous inequality for all three singular spectra

Still take just $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either sign. Denote by $B_D(v)$ the sum of the first $\lceil v\rceil$ squared singular values of $D/n$, padding with zeros, for $D=f,g,h$. This notation is separate from the count $B$ of surviving tips. Let $A=A_n\to\infty$ arbitrarily slowly. For **any** surviving list,
$$
 \boxed{\quad
 \frac1{M_0}\sum_{\tau\in\mathcal L}
       \left(1-\frac{8 B_g(A m_\omega)}{1+d_{bs}}\right)_+
       \ \le\ \min_{D=f,h} B_D(A B/n^2)+o(1).
       \quad}                                                     \tag{15}
$$
Use zero for the summand at $d_{bs}=-1$. The same bound holds with $(Q_\omega)_+$ in place of $B_g(A m_\omega)$. This uses the multiplicities of the actual survivors and the original occurrence denominator.

**Score form.** Fix $\eta>0$. Discard the pairs with $1+d_{bs}<\eta$, which cost at most $\eta+o(1)$ in the original law. Keep only the occurrences on which the summand with $(Q_\omega)_+$ is positive. Use (12) on this sublist with $w_{bs}=\min(16/\eta,n/k_{bs})$ and fixed $t>0$. On the kept pairs $w_{bs}=8/(1+d_{bs})+o_{L^1}(1)$ by the original pair counts and the cutoff. Thus $R_w-8S_w$ is exactly the sum of the retained score terms divided by $M_0$ up to $o_\eta(1)$. The number of tips can only decrease in these operations. The rank fits $\lceil A B/n^2\rceil$ eventually and the projected mass is bounded by the singular head by the finite variational principle. Take the upper limit, then $t\downarrow0$, then $\eta\downarrow0$.

**Changing scales in the outer comparison.** Uniformly for the surviving list,
$$
       n^{-3}\sum_{\tau\in\mathcal L}
                  (|Q_\omega|-B_g(A m_\omega))_+=o(1).             \tag{16}
$$
Here is the scale argument. For a list with own multiplicity at most $U$, replace both $g$ factors in $Q$ by the leading $k$ terms of $g$, with $U=o(k)$ and $\sqrt{k}\lambda_{k+1}(g)=o(1)$. The proof of [pivot transfer (1)–(2)](pivot-transfer.md) applies: at fixed $a,b$ the squared sum of the first replacement error over $c$ is at most $4n\lambda_{k+1}(g)^2$, hence the integrated squared error on this list is at most $4U\lambda_{k+1}(g)^2$. Fix $b,c$ for the second replacement. The restricted two norm bounds in (2) there use only the separated rank, [one product (4)](one-product.md) and Latin multiplicity at most $n$ on each of $a,b$ and $b,c$. Therefore the absolute comparison is bounded above by $B_g(k)$ in integrated mean excess. If $AU\ge n$ one can instead use $|Q_\omega|\le2|A_b|/n=1+o_{L^1}(1)$. Otherwise choose $k$ between $\sqrt A\,U$ and $AU$ by dyadic subdivision, since the sum of $k\lambda_{k+1}^2$ over dyadically separated integer ranks is bounded.

Now bin by the **values** of $B_g(A m_\omega)$ in intervals of fixed length $\epsilon$. In each nonempty bin take $U$ equal to the largest surviving multiplicity in that bin. Every occurrence of each tip belongs to the same bin. The preceding argument bounds $|Q|$ by $B_g(AU)$ in mean excess there, and this differs from the desired head by at most $\epsilon$. Sum the bounded number of errors before sending $\epsilon$ to zero. This proves (16). On $1+d\ge\eta$ the loss function is $8/\eta$-Lipschitz. Apply (16) and then let $\eta\downarrow0$ to obtain (15).

For example, restrict after deletion to surviving tips with $T\le m_\omega\le U$, and let $r_{[T,U]}$ be the resulting fraction of the original list. Then
$$
          r_{[T,U]}\le\min_{D=f,h} B_D(A n/T)+8B_g(AU)+o(1).        \tag{17}
$$
Indeed $B\le M_0/T$ and the original tilt cancels $1+d$ in the denominator after cutting it off at $\eta$, at a cost tending to zero with $\eta$. In particular, if $B_g(AU)=o(1)$, **each** adjacent spectrum at rank $\lceil A n/T\rceil$ must carry at least the entire surviving mass of this interval up to vanishing loss. This is a joint restriction across the three axes. For unrestricted spectral profiles its right side can exceed one.

## 8. Separate prices on equal and unequal probes

[JOINT PROOF, provisional hand proof] In §§6–7 one can improve the score loss from $8$ to **$6$** for the smaller of the two adjacent energies and to **$5$** for their average. The projection is the same. In the notation of (12),
$$
 \begin{split}
 \min_{D=F,H}\|\Pi D\|^2
       &\ge R_w-6S_w+4 S_w^2-8\sqrt{t\alpha}-o_C(1),\\
 (\|\Pi F\|^2+\|\Pi H\|^2)/2
       &\ge R_w-5S_w+4 S_w^2-8\sqrt{t\alpha}-o_C(1).              \tag{18}
 \end{split}
$$
This is again subcubic with either vanishing sign and arbitrary occurrence deletions.

At $s,p$ write $y=Y(s,p)$ from §6 and put $\theta_{bs}=w_{bs}l_{bs}/n$. In addition to $y\le1$ in mean excess we have
$$
      4\mathbb E_b\theta_{bs} 1_{A_b}(p)1_{\{f(p,s)\ne h(s,P_b p)\}}
                                    \le1+o(1)
$$
in mean excess, by removing $\theta\le1$ and using the other half of the full coverage identity of §4. Write $c$ for the nonnegative change in the predictor arising from extra positive tests on $00$, and $v$ for the change on unequal types. Explicitly these are the two parts of
$$
       \frac4{n^2}\sum_{\tau\in\mathcal L:\,\text{label }s}
                 w_{bs}1_{A_b}(p)(W_\omega(p)-W^0_\tau(p))_+ .
$$
Here the label $s$ is the representing label. Thus $\widehat F_s(p)=f(p,s)y+c+v$ up to vanishing $L^1$ error by the baseline and its selected cut, and $\mathbb E(c+v)=2S_w+o_C(1)$. Likewise $\widehat H$ has its own $y,c,v$ on $s,z$. Moving $p$ along $P_b$ preserves the total $c$ charge and the total $v$ charge. On the unequal probes the charge seen with positive sign on one side is seen with negative sign on the other. The baseline uses the same $W^0$ in this reindexing.

On $f=+1$ one has $c=0$. On $f=-1$ one has $c\le2y$. In both cases $0\le v\le1$ in mean excess: on a mixed type $W-W^0$ is at most $1-W^0$ and the mean of $W^0$ there is zero up to the selected cut errors at $b,s$. The preceding complementary coverage bound applies. All variables are bounded, so one may clip to these ranges, and to $y\in[0,1]$, at negligible cost. These facts apply also to $H$.

Let $\phi(x)=2x-x^2$ and $x=f\widehat F$. The scalar losses are
$$
 \begin{array}{ll}
 f=+1:& y-\phi(y+v)\le v,\\
 f=-1:& y-\phi(y-c-v)\le \min(3c+3v,\,2c+5v).
 \end{array}                                                       \tag{19}
$$
Indeed the first follows by convexity in $v$ and testing $0,1$. For the second,
$$
 y-\phi(y-c-v)=-y(1-y)+(c+v)(2-2y+c+v).
$$
Use $c\le2y,v\le1$ for the first bound. For the other it suffices to test $c=0,2y$ and $v=0,1$ by convexity. At $(2y,1)$ the difference from $4y+5$ is $(y-1)(y+2)$.

Individually the loss is at most $3\mathbb E(c+v)$. Averaging the two orientations gives both $3\mathbb E c+2\mathbb E v$ and $2\mathbb E c+3\mathbb E v$ as upper bounds by pairing the two signs on mixed probes **before** averaging. Their mean is $(5/2)\mathbb E(c+v)$. This proves the linear terms in (18).

Finally subtract the mean over probes separately in each predictor row $s$. This is a contraction on the right, so the discarded squared mass outside $\Pi$ cannot increase. The tested correlation with the sign changes by $o(1)$ by degree concentration. The squared norm drops by at least the square of the grand mean, which is $4S_w^2+o_C(1)$ by the definition of $Q$ and its negligible negative part. Apply the projection argument of (7) to these centered predictors. This proves (18).

The derivation of (15)–(17) now works with the respective constants $6,5$ in place of $8$ in the score and outer head losses, dropping the nonnegative square. For the averaged version also replace $\min_{D=f,h} B_D$ by $(B_f+B_h)/2$ throughout. This change does not concern the factor eight converting $n^3$ to $M_0$. For sharper small-score conclusions on any dense directed list see [central residuals (1), (9)–(11)](central-residuals.md).
