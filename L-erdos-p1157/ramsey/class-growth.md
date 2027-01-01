# Controlling the size of all three classes in one round

[PROOF, provisional, priority independent review] This removes the separate-avoidance limitation in [nearby tips](nearby-tips.md) and [paired rounding §6](paired-rounding.md). It gives a shorter alternative to the scale split for the probability law in [balanced nearby §5](balanced-nearby.md). The cost is a change in the fixed comparison exponent.

## 1. Statement

Let $T$ be a partial Latin table on three $n$-sets. Suppose
$$
          R=1+\min_X n^{-8}\|J_X(T)\|_F^2=o(n).
$$
Use either of the following settings.

* A mark $E_0\subseteq T$ of any fixed positive density, with word distances measured in that mark.
* The half regime $|T|/n^2\to1/2$, $N=o(n^3/R)$ as in nearby tips, with distances measured in $T$.

Fix $\epsilon>0$ and $0<\sigma<1$. One can take the balanced triangle law for the mark, or the half-regime law with two uniform hole marginals, respectively, with its fixed TV tolerances, bound $O(R/n^3)$ on each atom and length $C(1+\log R)^C$. Constants also depend on $\sigma$. Write
$$
                  (a,y,z),\quad (x,b,z),\quad (x,y,c)
$$
for the owners. For each of the three ordered comparison pairs $(x,a),(y,b),(z,c)$, let $U$ denote the random pair and $q$ the random triangle under this law. We can arrange
$$
           \sum_u\max_{q:\ U(q)=u}\Pr(q)
                          \le C n^{-1+\sigma/2}                     \tag{1}
$$
where empty maxima count as zero. In particular at most $n^{1-\sigma}$ arbitrary forbidden triangles per ordered pair on each axis cost $O(n^{-\sigma/2})$ in probability. The loss is uniform, even if the lists are chosen after seeing the law. This statement concerns the loss before conditioning. Conditioning on any one choice of surviving set changes the law by $o(1)$ in TV. No single triangle is required to avoid all choices of the lists.

In both settings the three comparisons can therefore be required to use no relators incident to the four vertices on the other axes, separately for each comparison. In the second setting the two integral assignments and their many disjoint batches in paired rounding §6 can all have these prohibitions.

## 2. Selecting the round

Take a mark $E$ by [nearby cap §4](nearby-cap.md), retaining all but an arbitrarily small fixed fraction of $n^2$ entries in the mark of interest. Use the original distances. This gives initial classes on all three parts of bounded diameter and number at most $m=O(R)$. Write $h=n/m$. Work with [ordered partitions §§2–4](ordered-partitions.md) on $E$. Use its parameters for the law under consideration. Let $\gamma=\sigma/2$ and let $\rho>0$ be a small fixed number.

Recall that in a round the new first classes are $j$, the old second and third classes $i,k$ and their coarsenings $I,K$. For any fixed letter of the second part the total of $\log(|I|/|i|)$ over rounds is at most $\log n$. The analogous statement holds on the third part. Thus across all rounds there are at most $2n/\gamma$ letter visits with
$$
                   |I|> n^\gamma|i|\quad\text{or}\quad
                   |K|> n^\gamma|k|                                 \tag{2}
$$
on the respective part. There are also at most $2/(\tau\xi^2)$ rounds for which the second step decreases the sum of the two four-corner energies by at least $\tau\xi^2$. Run more than $2/(\gamma\rho)+2/(\tau\xi^2)$ rounds. One round passes the energy test and has at most $\rho n$ exceptional letters in total. The number of rounds is fixed before $n$ grows, so the diameter estimate retains the stated form. The preferences and losses of earlier rounds are never imposed on the entries in this round.

Keep the structural set $S$ in that round **unchanged** through the law construction. In particular there is no need to change the high-column tests or recalculate degrees in smaller graphs. For either law a retained triangle has all three entries in $S$, the same cell $B\subseteq j$ in its two lists and
$$
      x,a\in j,\qquad y,b\in I,\qquad z,c\in K.                    \tag{3}
$$
Indeed $I=I(j,z)$ for both arms at $z$ and $K=K(j,y)$ for both arms at $y$. At the first owner $e_0=(a,y,z)$, the preferred groups $j(i,z),j(k,y)$ carry at least $\tau|i|/2,\tau|k|/2$ arms respectively by the last discard rule of ordered partitions §2. The matchings give
$$
                           |i|,|k|\le 2|j|/\tau.                    \tag{4}
$$
For each $y,j$ there is one partition used by all retained arms there, with at most $M$ cells. Thus for $s>0$ at most $Ms n^2$ retained entries have $|B|<s|j|$, by summing $Ms|j|$ at fixed $y,j$. This estimate is additional to the original cutoff $|B|\ge\kappa h$.

## 3. Charging the forbidden lists

First take the original law with errors sufficiently small for the final tolerances. The marked version uses balanced nearby §§1–3 directly on $E$ before the previous avoidance procedure. Its TV comparison with the full mark adds at most the proportion removed in obtaining $E$. The half version uses nearby tips §§2–5. In both cases for constants independent of $n$ the bounds are
$$
       \Pr(q)\le C_0/(n^2|B|),\qquad \Pr(e_0=e)\le C_0/n^2.
$$
The second bound at half follows directly by fixing the first arm in (4) of nearby tips, with at most $|B|$ partners. Constants for these two inequalities can be taken independently of the extra rounds and of $\rho,s$, by the lower bound on total mass and the fixed clipping threshold where used.

Discard triangles for which $e_0$ meets an exceptional letter of (2) or has $|B|<s|j|$. The loss in probability is at most $C_0(\rho+Ms)$ since each letter has degree at most $n$. Choose $\rho,s$ to make this less than any desired fixed tolerance and renormalize. This preserves the required atom bound, and any bounded-test conclusions with sufficiently small initial errors. For a surviving triangle with any one of the classes $D=j,I,K$ from (3), equations (2)–(4) now give
$$
                        \Pr(q)\le C_1 n^{\gamma-2}/|D|.
$$
Each ordered comparison pair lies in a single such class on its axis. Summing its largest atom over all pairs costs at most $C_1 n^{\gamma-2}\sum_D |D|^2/|D|\le C_1 n^{\gamma-1}$. This proves (1).

At a fixed pair $(x,a)$ any one of $y,b,z,c$ specifies the triangle by Latin uniqueness. For example $c$ specifies $y$ at $x$, which gives $z$ at $a$, and then $b$ at $x$. The other cases and axes follow by taking the same owner chain in the appropriate direction. For each comparison pair take any one proof of the required length. Its relators can therefore exclude at most $4C(1+\log R)^C$ triangles at that pair. For sufficiently large $n$ this is below $n^{1-\sigma}$. Retraction removes the prohibited letters from the conjugators as well. This gives the three separate comparisons. Use the law **after** conditioning for §6 of paired rounding. The five marginal and atom hypotheses there are unchanged up to the allowed tolerance.

This proof gives no disjointness of the three comparison proofs from one another. It controls arbitrary lists at the comparison pairs, not at a tip pair on two different axes.

## 4. One more round bounds the third tip pair

For any fixed $0<\sigma<1$, the same law can also satisfy
$$
                   \max_{b,c}\Pr((b,c))\le C n^{-2+\sigma/2}.     \tag{5}
$$
This is an atom bound on the tip pair outside the two controlled by the half-regime TV estimates. It provides no TV estimate for that marginal. It applies also in the marked positive-density setting without a missing-pair requirement.

In the selection of §2 add one test on the **following** first step. Denote the coarsening of $j$ in that step by $J$. There are at most $n/\gamma$ letter visits in total with $|J|>n^\gamma|j|$. Use more than $3/(\rho\gamma)+2/(\tau\xi^2)$ candidate rounds plus one extra. As before all exceptional letter visits in the chosen round cost at most $\rho n$ letters, now including this additional check. The following step coarsens using $I$ at fixed symbol and $K$ at fixed column. In particular apart from at most $2\tau n^2$ entries in $E$ its first letters belong to the preferred class $J(I,c)$ at symbol $c$, by the first preferred-class estimate of matching partitions §2. Here one can use the same cut allowance $\tau^2$ as for a single graph in the chosen round.

Discard triangles with exceptional $x$, or where the arm $e_2=(x,y,c)$ fails this last preference. Their mass is at most $C_0(\rho+2\tau)$ using the individual owner bound (at half use the other pivot for $e_2$). Choose $\tau$ sufficiently small in the original construction. In balanced nearby the clipping threshold and the lower bound on total mass can be fixed before this choice. As in §3 take smaller initial errors to accommodate the drops and renormalization.

Fix $b,c$. By (3) the old class $I$ of $y$ is precisely $I(b)$. Thus **every** remaining first letter $x$ for these tips lies in the same class $J(I(b),c)$, regardless of the possibly different $j$ and $B$. Each $x$ specifies $z$ at $b$, and $y$ at $c$, determining the triangle. For each candidate,
$$
            \Pr(q)\le C_2/(n^2 |j|)\le C_2 n^\gamma/(n^2 |J|).
$$
There are at most $|J|$ candidates, proving (5). This extra step does not use a cut estimate on the tips as a pair.

At the other two tip pairs there is already an atom bound $O(1/n^2)$ for the marked law before this last step. For fixed $a,b$ the class $j$ containing $a$ is fixed, and the arm $(x,b,z)$ determines its partition by $b,j$. Its cell must contain $a$. There are at most $|B|$ choices of $x$ and each determines the triangle. Use the other pivot for $a,c$. This argument assumes the three arms are in $S$, as they are for the laws here.

## 5. Integral loads

At half require the assignments of paired rounding §6. Use (5), multiplied by $|T|$, in the label construction of [paired rounding §8](paired-rounding.md). It gives, for any fixed $0<\sigma<1$, at most $n^\sigma$ uses of **each** third hole $(b,c)$ in a batch for all sufficiently large $n$. In the second assignment this bound applies over all three rounds together. The bound can be imposed simultaneously with the separate prohibitions, using smaller fixed parameters where needed. For the simultaneous three owner roles at arbitrary positive density, the same argument applies with three sets of label vertices to keep the uses of every tip pair at most $n^\sigma$ per batch. These assertions do not assume that $n/R$ grows at any power rate.

## 6. The growth budget depends on $R$

The estimates above have the following stronger forms, simultaneously for each fixed $0<\sigma<1$:
$$
 \sum_u\max_{q:\ U(q)=u}\Pr(q)\le C R^{\sigma/2}/n,\qquad
           \max_{b,c}\Pr((b,c))\le C R^{\sigma/2}/n^2 .            \tag{6}
$$
In particular the number of uses of a third hole in either integral assignment is at most $C_{\epsilon,\sigma}R^{\sigma/2}$ per batch. One can replace $\sigma/2$ by any prescribed fixed positive exponent by starting with a smaller exponent if necessary.

Indeed on any one axis let $D$ range over the initial classes, with $p_D=|D|/n$ and an extra class of omitted letters when needed. The total log growth of class size across **all** letters and rounds on this axis is bounded by
$$
     \sum_D |D|\log(n/|D|)=n\sum_D p_D\log(1/p_D)
                           \le n\log(m+1)
$$
by concavity of the logarithm with weights $p_D$. Thus the bad-letter visit bounds in §§2 and 4 hold with threshold $(m+1)^\gamma$ in place of $n^\gamma$. Now $m=O(R)$ by construction. The proof of (6) is unchanged, and the probability loss for the prescribed lists in §1 is still $o(1)$ as $R=o(n)$. To apply paired rounding §8 take $D$ there equal to the ceiling of a sufficiently large constant times $R^{\sigma/2}$. Its reciprocal is below the fixed codegree tolerance even at bounded $R$, and $D=o(n^2)$. This proves the integral assertion. It gives no guarantee of a single use at bounded $R$.

The powers here are fixed **before** choosing the number of rounds and the comparison exponent. Uniform control of the constants as $\sigma$ tends to zero is not asserted.
