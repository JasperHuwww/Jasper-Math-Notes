# Two actual probes and a common responding cell

[PROOF, provisional hand proof] The queries here are required to be actual cells. In [joint shattering](joint-shattering.md) and [triangle shattering](triangle-shattering.md) the queries in different parts were free.

Let $A\subseteq E\subset X\times Y\times Z$ be partial Latin squares of order $n$, $|A|\ge\delta n^2$. Write $F,G,H$ for the projections of $A$ on $XY,XZ,YZ$. A cell $e$ has coordinates $x_e,y_e,z_e$. Between $e$ and another cell $r$ read the six crosses, two in each plane. A one is required in $A$, a zero absent even in $E$. Use zeros only under the assumption $N(E)=o(n^3)$ of [five crosses §3](five-crosses.md).

For a pivot $U$ write $P_U(e,r)$ for the product of the four crosses incident to $U$. For example
$$
 P_X(e,r)=F(x_e,y_r)F(x_r,y_e)G(x_e,z_r)G(x_r,z_e).
$$
A word has type $U$ if at least one of its two bits on the plane opposite $U$ is zero. Types may overlap.

**Claim.** Choose any two parts as allowed types. In the few-four-set setting there are $\Omega_\delta(n^4)$ ordered pairs of probes $e,t$ in $A$ such that **every** pair of allowed words is realized by $\Omega_\delta(n^2)$ responding cells $r$ in $A$, on $(e,r)$ and $(t,r)$ respectively. This gives $60^2$ answers on the same pair. If the three projections of $A$ have cut discrepancy $o(1)$ from their respective means, one can use all three types, giving $63^2$ answers. No rate in the discrepancy is needed.

Sections 5–7 strengthen the unconditional count to 3963 of the 3969 joint answers, including a common alphabet of 62. Sections 8–10 give sufficient criteria for all 3969 and a concentration obstruction.

Both claims allow any fixed number of distinct representatives for each answer, with no extra vertex coincidences among the probes, representatives and required completions. Without the four-set assumption, the corresponding positive prescriptions with zeros left free hold. This does not prescribe six ones. In the unmarked half regime [cross patterns](ramsey/cross-patterns.md) already gives all words at every fixed length.

## 1. Two changes of pivot

Here is a finite-density implication with no cut or scarcity hypothesis. Take any relation $K(e,t)$ on the two probes. On either link $e,r$ or $r,t$ one may impose arbitrary individual cell predicates and arbitrary predicates on two coordinates of different parts, one coordinate from each cell. The predicates are fixed in the course of the implication.

Suppose that $\Omega(n^4)$ triples $e,r,t$ in $A$ pass all these tests and $K$, with
$$
                    x_r=x_e,\qquad y_r=y_t .                      \tag{1}
$$
Then $\Omega(n^6)$ pass them without (1). In particular one may include $P_X(e,r)P_Y(r,t)=1$, automatic in (1). With no additional link predicates the input is exactly $\sum_{e,t\in A} K(e,t)F(x_e,y_t)$.

First fix $z_e$ and use the four free variables $x_r,z_r,x_t,z_t$. Keep $x_r=x_e$, so $e$ is determined by $x_r$ alone at this fixed parameter. The full relation $K$ fits on the face $x_r,x_t,z_t$. Every test on the first link fits on $x_r,z_r$. On the second link the two outputs are in $Y$, hence no test uses both and all tests fit on triple faces. Require the relevant cells defined. On $y_r=y_t$ any three free variables determine the fourth. For $\Omega(n)$ parameters we have $\Omega(n^3)$ such assignments. Partite tetrahedron removal as in [five crosses §1](five-crosses.md) gives $\Omega(n^4)$ assignments per such parameter, now with no $Y$ equality.

Next freeze $t$. The relation $K$ becomes a mark on $e$ and the second link a mark on $r$. Use $y_e,z_e,y_r,z_r$ with the common $X$ output on the diagonal. The same argument gives the conclusion, since the $\Omega(n^5)$ assignments just obtained have at most $n^3$ per fixed $t$ before this last split.

The first face in this proof matters. An arbitrary relation on the endpoints need not be a product of two cell marks. A link predicate reading **both** free cells in full is not covered.

## 2. Bounded predictors and the same pivot

Use counting measures $d\mu(e)=1/n^2$ per cell in $A$ and $1/n$ per vertex. After passage to a subsequence take $[0,1]$-valued predictors $F_0,G_0,H_0$ with cut errors $o(1)$, admitting bounded step approximations in $L^1$ to every fixed accuracy uniformly for large $n$. Use [pattern compression §2](pattern-compression.md) on all three planes. For each shadow $B$,
$$
                     n^{-2}\sum B\,1_{\{B_0<2a\}}\le 3a+o(1)
                         \quad (a>0\text{ fixed}).                \tag{2}
$$
Use a continuous majorant vanishing at $3a$ and approximate by steps before applying the cut estimate.

Define the symmetric kernels and their products
$$
 b_X(e,r)=P_X(e,r)H_0(y_e,z_r)H_0(y_r,z_e),\qquad
 C_{UV}(e,t)=\int b_U(e,r)b_V(t,r)\,d\mu(r),                     \tag{3}
$$
with analogous definitions for $Y,Z$. All these functions lie in $[0,1]$.

For each $U$, the row integral of $b_U$ stays positive in the lower-tail sense on $\mu$. Otherwise a dense cell set with row integrals tending uniformly to zero contradicts the main-term proof in [six at density §2](six-at-density.md), with that set as the inner mark, $A$ as the larger table, and $h=2$. This uses only the main term there, without its spectral hypotheses.

We record two rules about the full independent cell denominator.

* In a fixed simple graph of cell roles with factors $b_U$ on the edges, we can replace one of the two opposite predictors on **each** edge by its actual shadow, at cost $o(1)$ in the integral. Freeze the other roles and the two $U$ coordinates of this edge. All four incident tests are then separate restrictions. The remaining predictor can be approximated by a fixed step matrix, since the full two-coordinate marginal has density at most one. On each step rectangle the two matchings inject into the two tested parts and cut error applies. Use first the limit in $n$, then the step accuracy. Drop the unused predictors for a lower bound. An additional mask on probe pairs is allowed when each replaced edge joins a probe to a private responder, since the other probe is frozen.
* For every fixed continuous $\psi$ on $[0,1]$, the multiplier $\psi(C_{UV}(e,t))$ is admissible against the cut error of any cross of $e,t$, with additional separated bounded marks on $e,t$. Approximate by a polynomial. In each power fix all integrated responders. This gives separated tests and one can sum the cell at each coordinate with weights at most $n$. The same assertion holds with any fixed finite product of these multipliers and with further fixed step tests.

All statements about step approximation use a fixed number of bounded tests before taking the limit. No inverse power of the cut error is allowed.

## 3. Obtaining the mixed products on one family of pairs

Take $X,Y$ as the desired types. Choose $\eta>0$ so that a set $D$ of $\mu$-mass $\ge\delta/2$ has all three row integrals of (3) at least $\eta$. We can use $D$ as a probe restriction. Responders still range over $A$.

Use partitions $\mathcal I,\mathcal J$ of $X,Y$ into boundedly many bins, with relative sizes $p_I,q_J$. For each choice of partitions use the following unnormalized measure on pairs of probes in $D$:
$$
 d\omega(e,t)=\sum_{I,J}
 \frac{1_{\{x_e,x_t\in I,\ y_e,y_t\in J\}}}{p_I q_J}\,
 d\mu|_D(e)\,d\mu|_D(t).                                         \tag{4}
$$
Bins of zero size are omitted. Write $a_{IJ}=\mu(D\cap(I\times J\times Z))\le p_I q_J$. The mass is at most one. For **every** such choice
$$
 \int C_{XX} C_{YY} C_{ZZ}\,d\omega
            \ \ge\ \eta^6\sum_{I,J}\frac{a_{IJ}^2}{p_I q_J}
            \ \ge\ \eta^6\delta^2/4=:c_0.                         \tag{5}
$$
Indeed use the squared norm of the bin integral of $b_X(e,\cdot)\otimes b_Y(e,\cdot)\otimes b_Z(e,\cdot)$ and test against one. This order of choosing $c_0$ avoids any dependence on bin sizes.

Fix small $a>0$, then small $\epsilon>0$. Choose the bins so that averaging $F_0$ on $I\times J$, $G_0$ on $I$ in its first coordinate and $H_0$ on $J$ in its first coordinate gives $L^1$ errors at most $\epsilon$. For these fixed partitions we can drop bins whose limiting size is zero at cost $o(1)$ in (4), after further subselection. The resulting weight relative to $\mu^2$ is bounded independently of $n$.

The following estimates are in the units of (4), with absolute constants. At a mixed diagonal for $X,Y$ put $v=(x_e,y_t,z_v)$ when defined in $A$.

1. The weight where $F_0(x_e,y_t)<a$ is $O(a+\epsilon/a)+o(1)$. Indeed $F_0(x_e,y_e)<2a$ costs at most (2), since the first marginal of (4) is dominated by $\mu$. Replacing $y_e$ by $y_t$ changes $F_0$ by at most $2\epsilon$ in mean absolute difference. Drop cell restrictions and let $x_e,x_t,y_e,y_t$ be uniform subject to (4), with bin masses $p_I q_J$ and independent draws within each bin. Both tested pairs have uniform law.
2. On the actual diagonal $F(x_e,y_t)=1$ the weight where **any** of
$$
      H_0(y_e,z_v),\quad H_0(y_t,z_e),\quad
      G_0(x_t,z_v),\quad G_0(x_e,z_t)                              \tag{6}
$$
is $<a$ is $O(a+\epsilon/a)+o(1)$. For the first compare with $H_0(y_t,z_v)$. Choose the actual cell $v$ first in units $n^{-2}$. Dropping the restrictions on $e,t$ leaves one free $y_e$ in the bin of $y_t$ and one free $x_t$ in the bin of $x_e$, with total remaining weight one. Thus $(y_t,z_v)$ has law dominated by uniform and replacing $y_t$ by an independent draw in its bin costs at most $2\epsilon$. For the second start with $e$, dropping the other cell restrictions, and compare with $H_0(y_e,z_e)$. For the third start with $v$ and for the fourth with $t$. Use (2) each time. This argument uses the two separate inputs in (4). It would not follow by further dividing by a third bin size.
3. For any thresholds $\tau_n\downarrow0$, the weight on the actual diagonal with all four quantities in (6) at least $a$ and $C_{XY}(e,t)\le\tau_n$ is $o(1)$. Otherwise apply §1 with the sublevel relation as part of $K$, retaining the bin restrictions on the probes. On the first link require $P_X$ and both opposite predictors at least $a$, on the second require $P_Y$ and both opposite predictors at least $a$. These are legal link predicates. Equations (1) and (6) give the input. The output contradicts the sublevel bound, since the four predictors contribute at least $a^4$.

To remove the diagonal restriction from the sublevel estimate, majorize the sublevel by a continuous cutoff equal to one up to $\tau_n$, zero above $2\tau_n$, and between zero and one. For the cut replacement this cutoff must be taken **sufficiently slowly**. More explicitly take $\tau=1/j$ fixed, apply §2 to that cutoff, then diagonalize in $j$. For any given vanishing thresholds one may enlarge them to this slow sequence. On the cutoff integral the replacement of $F_0(x_e,y_t)$ by $F(x_e,y_t)$ costs $o(1)$, since the bin weights are now bounded and separated on finitely many rectangles.

A direct division by $a$ in this argument would lose the $O(a)$ error in item 2. Use two different thresholds instead. In item 1 use $a_0$ and in items 2 and 3 use $a_1$. We obtain
$$
 \omega\{C_{XY}\le\tau_n\}
 \ \le\ O(a_0+\epsilon/a_0)+O((a_1+\epsilon/a_1)/a_0)+o(1).         \tag{7}
$$
Choose $a_0$ small in terms of $c_0$, then $a_1$ small in terms of $a_0,c_0$, then $\epsilon$ small enough, so this is below $c_0/8$ eventually. Symmetry gives the same estimate for $C_{YX}$. By (5), on a positive mass all four products for $U,V\in\{X,Y\}$ are bounded below by a fixed positive number. Indeed exclude the two mixed small sets and the set $C_{XX}C_{YY}C_{ZZ}<c_0/4$. If no fixed mixed cutoff worked, a sequence tending to zero would fail. Boundedness of (4) transfers the conclusion to $\mu^2$.

## 4. Positive answers and holes

First assume the conclusion about the products for the chosen set of types. Introduce a private responding cell for each ordered pair of allowed words. For each of its two links choose a permitted type for that word and impose the corresponding kernel $b_U$. The integral of the product is positive in the full denominator, by (3) and independence of the private roles given the probes. Use the first replacement rule of §2 on every link, choosing one of the opposite slots that is to be occupied if there is one. Drop all remaining predictors. This gives all required ones.

To impose a zero in $E$, if a positive mass already realizes it, keep that mass. Otherwise a positive mass has a hit in $E$ and [five crosses §3](five-crosses.md) changes the hit to a hole, retaining all other prescriptions. This applies successively to every zero. The procedure does not retain unreplaced functions of a whole link. The final count is in the full product denominator. Each probe pair has at most $n^2$ choices for each private role. Hence on $\Omega(n^4)$ probe pairs all the individual answer counts are $\Omega(n^2)$. Repetitions of private roles for a fixed answer are allowed in the argument. Discard collisions at the end as in [five crosses §2](five-crosses.md).

For the cut-uniform assertion take constant predictors equal to the three means. Then all mixed products $C_{UV}$ with $U\ne V$ stay positive in probability on $\mu^2$. Apply item 3 and the cutoff replacement of §3 with no bins and thresholds below the means, permuting the parts. Combine with (5) for one bin. This proves the claims. The subsequence arguments give uniform existence constants by contradiction along a sequence with bounds tending to zero.

## 5. All but eighteen joint answers without a cut hypothesis

Keep the $X,Y$ bins in §3. Orient each word from the probe $e$ to the response $r$. Call the following three two-slot sets $L,R,S$, respectively:
$$
 \{H(y_r,z_e),G(x_r,z_e)\},\qquad
 \{H(y_e,z_r),G(x_e,z_r)\},\qquad
 \{F(x_e,y_r),F(x_r,y_e)\}.                                    \tag{8}
$$
In the word at $t$ replace $e$ by $t$. Write $\mathcal R,\mathcal S$ for the three words with a nonempty zero set contained in $R,S$ respectively. Among the $63^2$ joint answers excluding the six-one word on either side, we can require **all 3951 on one family of pairs** after omitting
$$
                \mathcal R\times\mathcal S
                  \ \cup\ \mathcal S\times\mathcal R .            \tag{9}
$$
These are exceptions to the proof. No impossibility is claimed. One may permute the axes beforehand.

For the additional answer pairs we need only a mixed $X,Z$ or $Y,Z$ product in which the first word has a zero in $L$ in the plane opposite the first pivot. Indeed if both words admit $X$ or $Y$, we already have them. If both admit $Z$, use $C_{ZZ}$. In all remaining cases one word belongs to $\mathcal S$ and the other has no zero in $S$. Outside (9) this other word has a zero in $L$.

Use $\widetilde b_X=P_X(e,r)H_0(y_e,z_r)$, omitting the factor $H_0(y_r,z_e)$, and $\widetilde b_Y=P_Y(e,r)G_0(x_e,z_r)$. On the $Z$ side use $b_Z$ unchanged. To estimate $\widetilde C_{XZ}=\int\widetilde b_X(e,r)b_Z(t,r)\,d\mu(r)$ apply §1 with (1) replaced by $x_r=x_e,z_r=z_t$. The initial shadow is $G(x_e,z_t)$. Its predictor can be compared with $G_0(x_t,z_t)$ by the change in the $X$ bin. On the diagonal $v=(x_e,y_v,z_t)$ the three other predictors required are
$$
                 H_0(y_e,z_t),\quad F_0(x_e,y_t),\quad
                 F_0(x_t,y_v).                                  \tag{10}
$$
Compare the first two with values at $t$. In both estimates start at $t$, dropping the restrictions on $e$ as in §3. For the last compare with $F_0(x_e,y_v)$, starting at **$v$**. With $v$ given, choose $x_t$ uniformly in the bin of $x_e$. The pair $x_t,z_t$ determines $t$ if defined. The possible $y_e$ in the bin of $y_t$ use at most the remaining weight one. Thus this comparison also costs $\le2\epsilon$ in mean absolute error. It needs no step approximation of the operation giving $y_v$.

Interchange $X,Y$ for $\widetilde C_{YZ}$. The cut replacement and (7) apply to these two products and their transposes. Choose the small parameters for all six mixed sublevel estimates to cost less than $c_0/2$ in total. Apply (5) and §4. With a one-predictor kernel the only replacement needed is that predictor, and the prescribed unused slot is a zero. This proves the assertion.

## 6. Sufficient conditions for the last answers

The proof of §5 needs one more predictor on each of the two new diagonals to give the entire $63^2$. For the $X,Z$ path it is $H_0(y_v,z_e)$, where $v$ is as in (10). For $Y,Z$ it is $G_0(x_v,z_e)$ with $v=(x_v,y_e,z_t)$. They test a pair using the third coordinate of the **other** probe and the unknown output of the diagonal cell.

Suppose that, after subselection, $G,H$ admit predictors as in §2 with
$$
       \lim_{a\downarrow0}\limsup_n
           \big(\Pr(G_0<a)+\Pr(H_0<a)\big)=0                     \tag{11}
$$
in the uniform product measures. There is **no** condition on $F$. Then all $63^2$ occur on the same probe pairs. For $X,Z$, at any fixed $y_v,z_e$ there are at most $n^2$ initial pairs: choose $x_e$ to get $e,v$, then $t$ has its letter fixed. Thus after **fixing** the bins and removing bins of vanishing size, (4) has bounded density on these two coordinates on the diagonal. Choose a separate small threshold for this final factor, after the ground threshold $a_0$, the first three tests and the bins. By (11) its loss before division by $a_0$ can be made arbitrarily small. The other test is symmetric. This proves the assertion. As usual the hypothesis can be required on a further subsequence of every subsequence. It includes two projections of vanishing cut discrepancy from positive constants, and positive nonconstant limiting predictors with no uniform pointwise floor. The existence constant can depend on the sequence in (11).

If only $H$ has this property, the only missing pairs are the two orders of $\mathcal S$ against the **single** word having just $G(x_e,z_r)$ zero. Use the full $X,Z$ product for any word admitting $X$. This leaves $3963$ joint answers and in particular a common alphabet of $62$ words at both probes.

At general density a dense mark can itself force entire predictor rectangles to vanish. Applying (11) to the ambient projections alone would not ensure that the required occupied positions belong to the mark.

## 7. Normalizing within a column bin

We can remove twelve of (9) **unconditionally** in the setting of §5. In particular we obtain $3963$ joint answers and a common alphabet of $62$ words at both probes without (11). The one excluded word in the alphabet can have its single zero at **any specified slot** by permuting parts so that $Z$ is the part provided by the responding cell in this slot.

Here are the additional estimates. We will prove the full $X,Z$ comparison, including the predictor $H_0(y_v,z_e)$ that was dropped in (10), and still use the one-sided $Y,Z$ comparison. Keep $c_0$ fixed as in (5).

Choose a target loss $\lambda>0$ small compared with $c_0$. All the following losses can be made $<\lambda$ in sum for the new product. In §§3,5 make the previous losses small as well. Choose the $Y$ bins first, approximating $H_0,F_0$ in the $Y$ coordinate with error $\epsilon_Y$ as small as needed. The $X$ bins can be arbitrarily refined afterwards. The two one-coordinate $F_0$ errors bound its full bin error by their sum. Discard $Y$ bins with vanishing limiting size, leaving finitely many bins each of size proportion at least $q_*>0$.

For each remaining $J$, let $G_J(x,z)$ be the $XZ$ projection of the restriction of $A$ to $y\in J$. On a further subsequence take its predictor $g_J$ as in §2. Choose a small $\rho>0$ **after** the $Y$ bins. Choose the $X$ bins sufficiently fine that the $X$-averaging error in $F_0,G_0$ and in each $g_J$ is at most $\epsilon_X$, as small as needed after $\rho$. Write $\bar g_J(x,z)$ for the average over the $X$ bin of $x$ and $d_J(x,z)$ for the same average of $G_J$. Then
$$
      \|d_J-\bar g_J\|_1=o(1),\qquad \|g_J-\bar g_J\|_1\le\epsilon_X .
                                                                    \tag{12}
$$
The first statement uses the cut estimate on each fixed bin, with both signs of the column discrepancy. We can drop vanishing $X$ bins as before.

On (4) give the mixed diagonal $v=(x_e,y_v,z_t)$ the extra weight
$$
                     W=\frac{G_J(x_e,z_t)}{\bar g_J(x_e,z_t)+\rho}.
                                                                    \tag{13}
$$
In particular $y_v$ must belong to $J$. This is a bounded weight for fixed parameters. We verify both comparisons of mass needed below.

### 7.1. Return to the probe-pair law

For any $[0,1]$-valued test $K$ admissible by the second rule of §2,
$$
             \left|\int K(W-1)\,d\omega\right|
       \ \le\ O\left(k_Y\sqrt\rho+
           \frac{k_Y\epsilon_X}{q_*\rho}+\sqrt\rho\right)+o(1),   \tag{14}
$$
where $k_Y$ is the number of retained $Y$ bins. The bound also applies to products with fixed continuous functions of the crossed predictors, by step approximation. For a sequence of cutoffs on $C_{XZ}$ use the slow diagonal convention of §3.

Indeed replace $G_J$ by $g_J$ using the cut estimate. The bounded reciprocal in (13) has bounded step approximations at fixed accuracy, since $\bar g_J$ has finitely many row types. In the new numerator replace $g_J$ by $\bar g_J$. In the $\omega$ law for one $J$, the $(x_e,z_t)$ marginal has density at most $1/q_*$, by dropping the restriction $y_t\in J$ and summing $y_e$ and $x_t$ inside their bins. Thus the loss is at most $k_Y\epsilon_X/(q_*\rho)$. The function $\bar g_J$ is the same at $(x_e,z_t)$ and $(x_t,z_t)$. Outside a mass $O(k_Y(\sqrt\rho+\epsilon_X/\sqrt\rho))+o(1)$ it is at least $\sqrt\rho$, by (2) for $G_J$ at $t$, domination of the $t$ marginal, and (12). There $\bar g_J/(\bar g_J+\rho)\ge1-\sqrt\rho$. This proves (14).

### 7.2. Return to a common row

Let $\Psi(e,v)\in[0,1]$ be arbitrary. When bounding its integral against $W\,d\omega$ from above, drop the mark $D$ on $t$ and sum first in $x_t$. The result is bounded by
$$
 \frac1{n^3}\sum_{\substack{e,v\in A,\ x_e=x_v\\y_e,y_v\in J\text{ for some }J}}
       \frac{\Psi(e,v)}{q_J}\,
       \frac{d_J(x_e,z_v)}{\bar g_J(x_e,z_v)+\rho}
 \ \le\
 \frac1{n^3}\sum_{\substack{e,v\in A,\ x_e=x_v\\y_e,y_v\in J\text{ for some }J}}
       \frac{\Psi(e,v)}{q_J}+o(1).                               \tag{15}
$$
For each $v$ the sum of $1/q_J$ over possible $e$ is at most $n$. Thus the second estimate costs at most $\rho^{-1}\sum_J\|d_J-\bar g_J\|_1$. This step uses no cut test on $\Psi$.

In (15), the bad event $H_0(y_v,z_e)<a$ now costs $O(a+\epsilon_Y/a)+o(1)$, **without** a bin-size loss. Start at $e$, compare with $H_0(y_e,z_e)$ by (2), and draw $y_v$ in its bin. Likewise $F_0(x_e,y_v)<2a$ costs at most $3a+o(1)$ starting at $v$. To compare the latter value with $F_0(x_t,y_v)$, use $W\le1/\rho$. Fix $v$ and choose $x_t$ in the bin of $x_e=x_v$. The column $y_t$ is determined when defined, and $y_e$ uses at most the remaining bin weight. The mean absolute difference costs at most $2\epsilon_X/\rho$.

The two predictors $H_0(y_e,z_t)$ and $F_0(x_e,y_t)$ use the probes only. Apply (14) with a continuous majorant of each low event and use §5 in the original $\omega$ law, costing $O(a+(\epsilon_X+\epsilon_Y)/a)$ and the error of (14). In particular we need no choice of $\epsilon_Y$ after $\rho$.

### 7.3. Thresholds and conclusion

Take a slow sublevel cutoff for $C_{XZ}$ as in §3. Its mass against (13) where all four predictors exceed $a$ tends to zero by §1, since all weights are bounded at this stage. Use (14) and §7.2 to bound its original mass. The order $a$, $\epsilon_Y$, $Y$ bins, $\rho$, $\epsilon_X$, $X$ bins makes each loss arbitrarily small. We can first satisfy the requirements of §§3,5 on the two approximation errors and decrease them further as needed. This proves the claimed upgrade of §5 by the classification at the end of §6.

With this upgrade **just one** of $G,H$ satisfying the corresponding part of (11) suffices for all $63^2$ answers. Arrange that it is $G$, which is used in the remaining $Y,Z$ comparison. Take its final test threshold after fixing the bins. The order of constructing the two partitions in §7 does not in general allow them each to approximate all the restricted projections defined by the other.

## 8. A single rectangle

It suffices in §7 that **one** limiting predictor be positive on some product rectangle of positive measure. More precisely allow arbitrary $X'\subset X,Z'\subset Z$ of positive lower proportions and suppose (11) for $G_0$ conditional on $X'\times Z'$ only. Mark all $A$ cells with $x\in X',z\in Z'$. They still have positive density by the cut estimate. For these cells the $XZ$ predictor is $1_{X'\times Z'}G_0$. The input pairs in §6 on the last $Y,Z$ diagonal all have $x_v\in X',z_e\in Z'$, so its proof applies. This passage uses a restriction on the two ends of the projection in question. Further restricting the remaining part could destroy the assertion about the predictor.

## 9. Three partitions with bounded conditional degrees

Here is a different sufficient condition without a positive rectangle. Use the same predictors as in §2. Suppose for constants $\theta>0,C<\infty$ and every fixed $\epsilon>0$ we can partition the three vertex sets into boundedly many bins, with bounds allowed to depend on $\epsilon$. For each of the six choices of a predictor and one of its axes require $L^1$ error at most $\epsilon$ on averaging in that axis within its bins.

Suppose we can keep a set $D\subset A$ of $\mu$-mass at least $\theta$ with the following property. Let $B=I\times J\times K$ be a box of the partitions and $a_B=\mu(D\cap B)$. In each part $U$, for every vertex $u$ in its bin $B_U$, require
$$
      \frac{\#\{e\in D\cap B:e_U=u\}}{n^2}
                      \le C\frac{a_B}{|B_U|}.                     \tag{16}
$$
This compares degrees to the mean **inside** the box, with no bound on $a_B$ in terms of its volume. The set $D$ may depend on the partitions. The hypothesis gives all $63^2$ answers on common probe pairs.

Use the pair measure
$$
             d\omega_*=\sum_{B:a_B>0}a_B^{-1}
                  1_{\{e,t\in B\}}\,d\mu|_D(e)\,d\mu|_D(t).       \tag{17}
$$
Each marginal equals $\mu|_D$. The diagonal products in (5) again have a common lower integral. Indeed choose $\eta>0$ first so all three row integrals exceed $\eta$ outside a set of $\mu$-mass below $\theta/2$. Integrate only good cells in each tensor square. If their masses are $a'_B$ the lower bound is
$\eta^6\sum_B(a'_B)^2/a_B\ge\eta^6\theta^2/4$.
For any fixed partitions discard boxes of vanishing limiting mass after subselection, so the remaining weights are bounded.

For any nonnegative test of the **whole** $e$ and the single vertex $t_U$, (16) dominates (17) by $C$ times the law with $e$ drawn in $\mu$ and $t_U$ independently drawn in the bin of $e_U$. The reverse comparison with the roles interchanged holds in the same upper-bound direction. These are precisely the marginals needed for every mixed estimate. For example take $U=X,V=Y$ and $v=(x_e,y_t,z_v)$ as before.

* Compare $F_0(x_e,y_t)$ with $F_0(x_e,y_e)$ in the law of $e,y_t$. The mean absolute change is at most $2C\epsilon$.
* For $H_0(y_t,z_e)$ and $G_0(x_e,z_t)$ start at $e$ and $t$, respectively.
* For $H_0(y_e,z_v)$ use the dominated law of $e,y_t$. After dropping the requirement that $(x_e,y_e)$ be occupied, start at $v$ and choose $y_e$ uniformly in the bin of $y_t$. This works because the two bin sizes in the forward and reverse comparison are identical. Use the law of $t,x_e$ for $G_0(x_t,z_v)$.

Consequently (7) holds with constants multiplied by at most $C$. All six orders use the same pair measure. Choose thresholds first and then $\epsilon$, use the analogue of (5), and apply §4.

For instance (16) holds with $C=1$ for any union of box restrictions regular in each part within each box, including boxes of very different positive densities. The hypothesis concerns partitions approximating the predictors to arbitrary fixed accuracy. A partition into singletons depending on $n$ supplies no such conclusion.

A necessary concentration test for any failure follows. Suppose the simultaneous conclusion fails along a sequence, meaning the count in §4 with one private role per answer is $o(1)$ in normalized units. In the full mark $A$ define $d_B(u)$ to be the degree of $u$ in $A\cap B$ and $m_B=|A\cap B|$. For each fixed $L$ and sufficiently accurate bounded partitions as above, all but any prescribed small fixed multiple of $n^2$ cells must have some incident vertex with
$$
                           d_B(u)> L m_B/|B_U|.                   \tag{18}
$$
Indeed, more precisely for each fixed $\xi>0,L\ge1$ there is an accuracy such that fewer than $\xi n^2$ cells can fail (18) on all three parts for all sufficiently large $n$ in any sequence of bounded partitions of that accuracy. If not, keep the low-degree cells only in boxes where they form at least $\xi/2$ of the original cells. At least $\xi n^2/2$ remain. These satisfy (16) with $2L/\xi$. The proof above uses just one sufficiently accurate level depending on $\eta,\theta,C$ and not on the number of bins. This gives the contradiction. The quantifiers here are iterated, and there is no assertion at an arbitrary growing number of bins.

## 10. Concentration on small unions of boxes

In particular a failure forces nearly all the marked table onto a set of arbitrarily small product volume describable by boundedly many vertex sets. Precisely, for each $\xi>0$ there is $k(\xi)$ along the subsequence such that one can cover all but $\xi n^2$ of the cells of $A$ by at most $k(\xi)$ disjoint vertex boxes of total volume at most $\xi n^3$.

Use (18) with $L>3/\xi$. In each box the bad vertices in any one part are at most a $1/L$ fraction by summing degrees. Use the three associated cylinders inside each box and make them disjoint by first offending axis. This costs a volume fraction at most $3/L$ and at most three subboxes per box. Fixed-accuracy partitions of the required size exist by §2. For a fixed loss and volume the bound can also be chosen uniformly in the failure assertion by subselection: if it were unbounded, take tables with failure count tending to zero and the required number of boxes tending to infinity. The preceding argument contradicts that sequence on a further subsequence.

Thus suppose some larger table $T\supset A$ obeys, for each $\zeta>0$, a bound $\xi>0$ such that **every fixed** $k$ has
$$
 \limsup_n\ \sup_{\mathcal B}
     n^{-2}|T\cap\textstyle\bigcup\mathcal B|\le\zeta
 \quad\text{for unions of at most }k\text{ boxes of total volume }
                         \le\xi n^3.                              \tag{19}
$$
This suffices for all $63^2$ on common probe pairs. Take $\zeta<\delta/2$, then use the cover with error less than $\delta/2$ and volume at most $\xi n^3$. For example, an upper bound
$$
    n^{-2}|T\cap(U\times V\times W)|
                 \le C |U||V||W|/n^3+o(1)
$$
uniform over individual boxes implies (19) by summation. The bound is needed only for a container. No lower bound on $A$ inside a chosen box follows, and the argument does not insert a sixth hit.
