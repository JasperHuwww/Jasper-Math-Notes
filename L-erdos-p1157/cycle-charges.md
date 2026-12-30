# A strip-sensitive six-cycle estimate and the prism ledger

[PROOF, provisional hand proof] In the setting of [linear prism](linear-prism.md), the bound improves to
$$
                     \limsup P\le 1/128-2^{-92}.                 \tag{1}
$$
This is the normalized prism second moment at half density with $N=o(n^3)$. The proof uses the vertex signs already obtained before invoking the six-cycle estimate. In particular we need neither a cut-rate hypothesis nor a size threshold for the hypergraph removal lemma. No occupancy improvement follows here.

## 1. Deleting short lists after the vertex factorization

Use §§1–3 of linear prism up to the loss $L\zeta$, now with
$$
 \zeta=2^{-92},\qquad B=128\cdot4632,\quad C=2B,\quad L=8B+4632.
$$
Assume $P\ge 1/128-\zeta$ on a subsequence and allow additive $o(1)$ in all normalized estimates. The balance error on the six vertex halves is at most $2^{35}\sqrt\zeta=2^{-11}$ by the same argument. The candidate counts are at most $13n/100$ except on negligible mass since $0.51/4<0.13$.

Write $u=m_0/n$, $v=m_1/n$ at one root before and after the deletions. When $v<t=1/14$ we have
$$
    v(1/8-t)\ \le\ u(1/8-u)_+ + t(u-v).                         \tag{2}
$$
Indeed $v/8\le u(1/8-u)_++tu$, using $v\le u$ for $u\le t$ and $v\le t$ otherwise. On $[t,1/8]$ the right side is concave in $u$ with value $t/8$ at both ends. This charges deleted occurrences at a short root only at rate $t$. Summing over the roots, the remaining mass after dropping all short roots and atypical candidates is at least $1/16-T_3\zeta$ where
$$
                  T_3=1544+\frac73 L+\frac{56}3\cdot385 .
$$
Here linear prism (4) and its following display bound the original absolute deviations on occurrences. The reduction from $m_0$ to $m_1$ costs at most $L\zeta$ and is also charged in (2). The retained roots are partial Latin since $2/14>13/100$. To count them use the excess bound of linear prism (4), with factor $14$ instead of $10$. In particular
$$
       \epsilon=90\,000\,000\,\zeta
       \quad\text{dominates}\quad
       \max\{8(T_3+14\cdot192)+C,\ 2(L+T_3)\}\zeta .              \tag{3}
$$
As in [prism constant §2](prism-constant.md), uncovered positions and mixed entry errors each cost at most $\epsilon$. Mixed transfer and the mixed skew with at least one actual cell cost at most $16\epsilon$ and $32\epsilon$. The original host violates the vertex product rule on at most $C\zeta n^2+o(n^2)$ edges.

## 2. A relative test using the other four or five slots

We use the setup of [weighted glue §2](ramsey/weighted-glue.md). Take $D$ to be one whole vertex class in $X$, and fix a single label class in $Y$. There is a symbol class $Z_*$ such that any actual edge with label in this class and symbol in $Z_*$ has row in $D$ unless the vertex product rule fails. Drop labels for which more than $\tau n$ of these rows are outside $D$, where $\tau=2^{-13}$. Over both choices of label class at a fixed $D$ the total dropped is at most $C\zeta n/\tau+o(n)$.

For an arbitrary second partial Latin table on $(p,r)$ with entries $s$ restricted to the remaining labels of the fixed class, let the signs $u_p,v_r$ on $D$ and scalars $\sigma_{pr}$ be arbitrary. The positions satisfying
$$
      \#\{x\in D:f(x,s)\ne \sigma_{pr}u_p(x)v_r(x)\}\le n/960     \tag{4}
$$
have density $o(1)$. The assertion is uniform over the second table and all the signs.

To prove this take precisely the positions in (4), write $B$ for their indicator and $C_6$ for the probability that a random alternating six-cycle has all its positions in $B$. The six vertices are independent, with repetitions allowed. We have $C_6\ge(\mathbb E B)^6$ by the Schatten norm argument of weighted glue. Delete also $o(n)$ labels on which the average of $H(s,z)$ over $Z_*$ is less than $1/2-o(1)$ using the cut, with the vanishing tolerance chosen sufficiently slowly. Each label occurs at most $n$ times. Let $C_6$ now use this last table. Choose a uniform independent symbol $z$ with full denominator $n$ and require $z\in Z_*$. The probability of the cycle and of $H(s_i,z)=1$ at all six slots is at least
$$
                         \frac{0.49}{64}\,C_6-o(1)               \tag{5}
$$
by convexity of the cycle density in the nonnegative position weights, conditioning on $Z_*$ first. At cost $6\tau C_6$ we can insist all six actual rows $T_zs_i$ are in $D$, by fixing the whole cycle before choosing $z$. The fifteen flip errors cost $o(1)$ by the Latin two-slot bound, including coincident labels. The product over the $36$ evaluations is then negative by the flips, whereas the proposed products in (4) have product positive by cancellation. There must be an approximation error.

For a prescribed ordered pair of slots $i,j$ test the error at the argument $T_zs_i$ for the position of $s_j$. The error event depends only on $z$ and the endpoints of slots $i,j$. It includes the requirement $T_zs_i\in D$. In addition to this event keep the full cycle weight and some of the other activations $H(s_l,z)$. Mark the endpoints of $i,j$ as fixed. In each path of remaining slots between fixed vertices omit the activation on one edge, leaving a forest rooted at fixed vertices. A path with no remaining edges contributes nothing. There are exactly $d$ kept edges where $d$ counts free vertices. Thus $d=4$ on the diagonal, $3$ on adjacent slots and $2$ on disjoint slots.

Remove one kept activation at a time starting at a free leaf. With all other vertices fixed, its vertex variable maps injectively to the label $s_l$ whenever this slot is present. Every remaining condition involving the leaf is independent of $z$, including the weights of omitted cycle edges. Every other condition involving $z$ is independent of this leaf. Thus the cut of $H$ replaces this activation by $1/2$ at uniform cost $o(1)$ in the full denominator. The argument does not freeze the leaf for the next step. It removes the factor in the full integral. Iteration leaves the error indicator times the unrestricted cycle weight with coefficient $2^{-d}$. For a fixed cycle this error occurs on at most $n/960$ values of $z$, since $T_zs_i$ visits each argument at most once.

The total error bound from (4) is therefore
$$
            \left(\frac6{16}+\frac{12}8+\frac{18}4\right)
                    \frac{C_6}{960}+o(1)
             =\frac{51}{8\cdot960}C_6+o(1).
$$
Since $6\tau+51/(8\cdot960)<0.49/64$, (5) forces $C_6=o(1)$, proving the assertion. A cut replacement on every other slot without omitting an edge of each path would have no free leaf in general.

## 3. Weighted profiles and the final constant

Consider one list on a fixed pivot class as in [prism constant §3](prism-constant.md), with arbitrary weights in $[0,1]$. Write $q$ for its full mass and $A$ for the weighted full-denominator mismatch on the opposite strip, after any prescribed reorientations. The preceding lemma gives
$$
                     q\le 960 A+8192\epsilon+o(1).               \tag{6}
$$
Indeed drop pairs in which the first cell uses one of the removed labels, at cost at most $C\zeta/\tau+o(1)$. Each fixed label has at most $n^2$ lifts. Among the remaining pairs of mismatch at most $n/960$, split the first label by class and choose the reference cell of largest unweighted degree at each pivot within that list. A positive mass would give a positive-density second table with rows indexed by the pivot and columns by the first symbol, predicting the first label sign as in (4). The pivot factor is the reference profile. This is the choice in weighted glue §3. Charge all other pairs by their mismatch. There is only one label-deletion cost in (6). The same proof works in each orientation.

Use the transfers and activations in [linear prism §4](linear-prism.md), replacing only the profile estimate. In the first pass each of at most eight lists has $A\le800\epsilon$. Thus the same-class skew error including the undefined positions is at most
$$
          \beta=6\,300\,000\,\epsilon,\qquad
          8(960\cdot800+8192)\epsilon+2\epsilon<\beta .
$$
In the second pass the activation cost on each of four lists is at most $2(68\epsilon+64\beta)<129\beta$, hence $A\le8\cdot129\beta$ there. The eligible centre error is at most
$$
   4(960\cdot8\cdot129\beta+8192\epsilon)+4\beta+7\epsilon+64\beta
                  \le4\,000\,000\,\beta .
$$
By [strict prism §2](strict-prism.md),
$$
                 P^2\le96\cdot4\,000\,000\,\beta+o(1)
                      <(1/128-\zeta)^2
$$
for large $n$, proving (1).

## 4. Checks

[DATA] [Finite check](code/check_codex_cycle_charges.py) verifies the free-leaf elimination for all 36 ordered slot pairs, checks (2) on 888,449 pairs of counts, and uses rational arithmetic throughout the budget. The upper bound on the final squared moment before the vanishing errors is about $0.00004396982$, compared with $(1/128-2^{-92})^2$ near $0.00006103516$. The asymptotic arguments are unrefereed.
