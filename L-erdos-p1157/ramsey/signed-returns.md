# A finite lower bound for even intercalates plus failed returns

[Local finite proof, provisional, priority independent review. This strengthens the numerical obstruction of intercalate-cube §1. The proof uses the fitted-label idea of §4 there and the one-step comparison developed in ambient-injective.md.]

**Update.** [Signed eighth](signed-eighth.md) now gives the sharp floor $1/8$ and classifies equality. The earlier estimate is $\delta+\eta>.1157$ in §7, combining the parallel session's rectangle with a common-input bound on the reversed words. Sections 1–6 record the earlier independent argument.

## 1. Statement

In **any full Latin table** of order $n$, put an arbitrary sign on each cell. Write $H_s:X\to Y$ for the bijections defined by the labels, and $f_s(x)\in\mathbb F_2$ for the sign bit at row $x$ on matching $s$. For independent uniform $s,t,x$ let $p=H_s^{-1}H_t$. Put
$$
 \delta=\Pr(p^2 x\ne x),\qquad
 \eta=\Pr\big(p^2x=x,\ f_s(x)+f_t(x)+f_s(px)+f_t(px)=0\big).
$$
Repetitions count. Section 6 proves the stronger bound $\delta+\eta>.0802$. We first show
$$
                            \delta+\eta\ \ge\ 1/14.                     \tag{1}
$$
In the variables of [intercalate cube §1](../intercalate-cube.md) the two random label names are interchanged, with no change of law. The proof is self-contained.

## 2. Lift by one bit

On rows $X\times\mathbb F_2$ and columns $Y\times\mathbb F_2$ take the $2n$ matchings
$$
        \widetilde H_{s,e}(x,u)=(H_s x,u+f_s(x)+e),
             \qquad e\in\mathbb F_2 .
$$
Each is bijective and they partition the full board. Write $Q$ for the involution flipping the extra bit on either part. All these maps intertwine the two flips. In the rest of the proof letters stand for independent uniform **lifted** labels unless specified otherwise, and $H$ stands for the lifted maps. Use normalized Hamming distance $d$ between maps on the same domain. It is unchanged by precomposition or postcomposition with fixed bijections of the appropriate spaces.

Let $\lambda=\delta+\eta$. Directly,
$$
                     \mathbb E d((H_s^{-1}H_t)^2,Q)=\lambda .           \tag{2}
$$
The old coordinate must return, and then the extra bit changes exactly by the sum of the four original sign bits. Both label bits occur twice. Thus the failure of equality in (2) is precisely the union of the two disjoint events in (1).

## 3. Seven comparisons

For a uniform reference label $o$ set $P_s=H_o^{-1}H_s$. All $P_s$ commute with $Q$. In the following comparisons each arrow has **mean** Hamming cost at most $\lambda$, whether or not its error is correlated with the other errors. The three basic replacements are
$$
       P_i \longleftrightarrow QP_i^{-1},\quad
       P_i^{-1}P_j \longleftrightarrow QP_j^{-1}P_i,\quad
       P_iP_j^{-1}\longleftrightarrow QP_jP_i^{-1}.
$$
The first two use (2) for independent labels $o,i$ or $i,j$. For the last, $P_iP_j^{-1}$ is conjugate to $P_j^{-1}P_i$, and $Q$ commutes with the conjugating map.

For $r,j$ independent uniform labels, the first chain gives
$$
    P_r P_j \longrightarrow Q P_r^{-1}P_j
        \longrightarrow P_j^{-1}P_r
        \longrightarrow Q P_jP_r .
$$
Hence $\mathbb E d(P_rP_j,Q P_jP_r)\le3\lambda$. For $W=P_sP_t$ the second chain is
$$
    P_jP_sP_t \longrightarrow QP_jP_s^{-1}P_t
       \longrightarrow P_sP_j^{-1}P_t
       \longrightarrow QP_sP_t^{-1}P_j
       \longrightarrow P_sP_tP_j .
$$
Thus $\mathbb E d(P_jW,WP_j)\le4\lambda$. The inverse in the middle keeps the cost at four.

## 4. Fitting a label at two independent points

Fix $o,s,t$ for the following definition. At each lifted row $x$ let $r(x)$ be the unique lifted label satisfying
$$
                           P_{r(x)}x=Wx .
$$
Now sample $o,s,t,x,j$ independently uniformly. At fixed $o,t,x$, varying $s$ gives every possible $Wx$ once. Thus $(o,x,r(x),j)$ has exactly the product uniform law. We may apply the first chain at $x$ with this fitted label. Applying the second chain at the same $x$ under the original sampling gives
$$
               \Pr\big(P_{r(x)} P_j x=Q WP_j x\big)\ge 1-7\lambda .     \tag{3}
$$
There is no independence assumption on the two successes.

Conditional on $o,s,t,x$, the point $b=P_j x$ is uniform over all lifted rows. In particular $x,b$ are independent uniform given $o,s,t$. Write $\bar r$ for the label obtained by toggling its extra bit. Since $P_{\bar r}=Q P_r$, the equality in (3) means $r(b)=\overline{r(x)}$. For the conditional law $p_r$ of the fitted label this has probability
$$
                \sum_{\{r,\bar r\}}2p_r p_{\bar r}
                    \ \le\ \tfrac12\sum_{\{r,\bar r\}}(p_r+p_{\bar r})^2
                    \ \le\ \tfrac12 .
$$
This proves (1).

## 5. Ramsey consequences and an example

Let $J$ be the normalized count of ambient ordered intercalates including repetitions, so $J=1-\delta$. For a two-colouring let $M_i$ be the probability of a wholly monochromatic occupied square of either colour at pivot $i$, again including repetitions. The finite identity of [line powers §1](../line-powers.md) gives
$$
             \sum_i M_i \ \ge\ \eta/2\ \ge\ (J-13/14)/2.                \tag{4}
$$
Indeed at an even intercalate one of the three pairings splits its four cells into two equal-sign pairs. A monochromatic intercalate works for all three pairings. Nontrivial intercalates have four samples at each pivot and the repeated one has one. At any pivot the equal-pair probability is at most twice the monochromatic probability by expanding the two matching signs against the sum of the two opposite signs. Thus a fixed excess over $13/14$ in $J$ gives an explicit cubic two-colour lower bound, subtracting at most $3/n$ from the sum for repetitions. Ambient criteria using qualitative removal have a wider range. This finite numerical bound needs no removal threshold.

For a separate **one-mark** consequence, at density tending to half with subcubic marked counts on all three pivots the comparison in [intercalate cube §5](../intercalate-cube.md) gives $\eta\le\delta/3+o(1)$ for the mark sign. Thus $\delta\ge3/56-o(1)$ by (1). The asymptotic ambient upper bound $J\le1/8+o(1)$ of [ambient peeling](ambient-peeling.md) under these hypotheses is much stronger.

On the binary addition table of order eight, put the sign bit $f(x,y)$ of [ambient injective §2](ambient-injective.md) on the cell at row $x$, column $y$. Then $\delta=0$, $\eta=1/8$, since every nonzero step gives sum one. The example pulls back to higher binary dimension by projection onto three coordinates. Hence the best universal constant in (1) is between $1/14$ and $1/8$.


## 6. Overlaps among the seven comparisons

We can improve the constant in (1). Put $p=1-\lambda$. Then
$$
             p^4+p^3+p^2-2p\le 1/2,\qquad
             \delta+\eta>401/5000=.0802.                                \tag{5}
$$
In particular replace $13/14$ in (4) by $.9198$. The root bound in (5) is slightly stronger. For the rational value substitute $p=.9198$ and note that the polynomial is strictly increasing from there to one.

Use the lifted labels and let $y_i=H_i x$. For each lifted column $y$ put
$$
         B_{ij}(y)=1_{\{(H_iH_j^{-1})^2 y\ne Qy\}} .
$$
This is symmetric in $i,j$ and invariant under $H_iH_j^{-1}$, since this permutation commutes with $Q$. In particular $B_{ij}(y_i)=B_{ij}(y_j)$. Its mean is $\lambda$ by conjugation and (2). Write $r=r(x)$ in the actual sampling of §4.

The following table gives the seven arrow failures **at the evaluation point $x$** in the two chains of §3. They concern the displayed words, with the original input used for each word.

| First chain | Indicator | Second chain | Indicator |
| --- | --- | --- | --- |
| $A$ | $B_{ro}(y_j)$ | $D$ | $B_{so}(y_t)$ |
| $B$ | $B_{jr}(y_j)=B_{jr}(y_r)$ | $E$ | $B_{js}(y_t)$ |
| $C$ | $B_{jo}(y_r)$ | $F$ | $B_{tj}(y_t)=B_{tj}(y_j)$ |
| | | $G$ | $B_{to}(y_j)$ |

For example the second arrow in the first chain tests $(P_r^{-1}P_j)^2 x=Qx$. Conjugate by $H_j$ to use the column $y_j$. The second arrow in the second chain tests $(P_jP_s^{-1})^2 P_t x=QP_t x$, which conjugates by $H_o$ to the column $y_t$. The outside arrows use the individual squares at the inputs shown by the suffixes. The point for $C$ is $P_r x$ before applying $H_o$.

Consider the following three simultaneous success events.

* $A,B,F,G$ all pass. Conditional on $y_j$, the labels $r,o,j,t$ are independent uniform since $r$ is uniform even at fixed $o,t,j,x$. The four tests are the edges of a four-cycle on $r,o,t,j$ in the symmetric relation $1-B(y_j)$. Thus this event has probability at least $p^4$.
* $D,E,F$ all pass. At $y_t$ the labels $o,s,j,t$ are independent uniform, giving a path of length three. The probability is at least $p^3$.
* $B,C$ both pass. At $y_r$ the labels $r,j,o$ are independent uniform because $(r,j,o,x)$ has product law. This path of length two gives probability at least $p^2$.

For these estimates, first condition on the column. For a relation of density $d$ the four-cycle bound $d^4$ and the two-edge path bound $d^2$ follow by Cauchy. For the three-edge path the count is $d$ times the mean product of endpoint degrees in probability units under a uniform ordered edge. Each endpoint has degree-biased law, so its mean log degree is at least $\log d$ by convexity of $z\log z$. Jensen gives the desired bound $d^3$, with $d=0$ immediate. Finally average over columns by convexity.

Beyond failures on the four-cycle, additional failures of $D,E$ occur only on the part where $F$ passed, costing at most $p-p^3$. Similarly $C$ costs at most $p-p^2$ beyond the cycle since $B$ passed. Hence all seven arrows pass with probability at least $p^4+p^3+p^2-2p$. By §4 that probability is at most $1/2$. This proves (5).

[Exact checker](check_signed_returns.py) verified the lift and the seven individual failure locations on 4,049,152 lifted records from 27 signed boards, including Latin trades, and the cycle, path and scalar comparisons. The order-eight example gave $(\delta,\eta)=(0,64/512)$. These finite tests supplement the proof. Section 7 improves the lower end of the range.

## 7. A joint improvement to .1157

The parallel session's [label transport §§6–7](../label-transport.md) gives a stronger rectangle lower bound and a three-test comparison at one column, already yielding $\lambda>.103$ in §12.753. The following refinement keeps their rectangle and uses a different upper estimate. In particular this supersedes the constants of §§1–6 above.

For every full signed table,
$$
     (1-\delta)^4+(1-\delta-2\eta)^4
                \le 1+3\eta+\tfrac32\delta-2\eta^2.                    \tag{6}
$$
Consequently
$$
          \boxed{\delta+\eta>.1157},\qquad
                   \sum_i M_i>(.1157-\delta)/2 .                       \tag{7}
$$
Here are details including an independent derivation of the rectangle input. Continue to write $H_a$ for a lifted matching. On independent uniform lifted labels $b,o,c$ define two words from rows to columns
$$
         R=H_bH_o^{-1}H_c,\qquad R'=H_cH_o^{-1}H_b .
$$
For each word record the distribution of the actual lifted label at a uniform input row and its output. Write $P$ for the mean dot product of these two distributions, averaged over the three labels.

**Rectangle lower bound from §12.753.** Take a fresh uniform lifted column $x$ and label $a$. Set
$$
      z=H_b^{-1}x,\qquad v=H_o z,\qquad
      u=H_c^{-1}v=R^{-1}x,\qquad y=H_a^{-1}x .
$$
Let $d$ be the label at $(u,x)$. Conditional on $b,o,c$, the rows $u,y$ are independent uniform since $a$ is fresh. Thus $P=\Pr[H_d y=R'y]$.

At a cell $(w,q)$ of label $s$ test
$$
                 H_a H_s^{-1} q= Q H_s H_a^{-1}q.                    \tag{8}
$$
Define $U_a(w,q)$ to be one for agreement in projection onto the old columns and zero otherwise. Define $V_a$ to be $+1$ for exact equality in (8), $-1$ for agreement only in projection, and zero otherwise. Their overall means are $1-\delta$ and $1-\delta-2\eta$, respectively, by the bit lift and the uniform label at a fixed column. At fixed $a$, the rectangle on rows $u,z$ and columns $x,v$ is uniform with replacement by successive use of the fresh labels $b,o,c$.

If the four tests agree in projection, their error bits compare $H_d y$ with $R'y$. Indeed, (8) at $(u,x)$ identifies $H_a u$ with $Q H_d y$ up to its error bit. Starting with $H_a H_c^{-1}H_o H_b^{-1}x$, use (8) at $(u,v)$ to replace $H_a H_c^{-1}v$ by $QH_c H_a^{-1}v$, then at $(z,v)$ replace $H_a^{-1}v$ by $Q H_o^{-1}H_a z$, and finally at $(z,x)$ replace $H_a z$ by $QH_b y$. The result is $QR'y$ up to the other three error bits. All maps intertwine the flip. Thus half the sum of the fourfold products of $U_a$ and $V_a$ is at most the success indicator. This remains true if some test fails in projection, when both products are zero. The rectangle mean of a real function dominates its mean to the fourth power by two Cauchy inequalities. Averaging over $a$ and applying Jensen yields
$$
                 2P\ge(1-\delta)^4+(1-\delta-2\eta)^4 .                \tag{9}
$$

**A common-input upper bound.** At fixed $b,o,c$ use the same uniform input row for the two words. Let $f$ be the probability that their outputs agree exactly. If $p,q$ are the respective lifted label laws, equality of labels in this coupling is exactly equality of outputs. Thus every atom of $(p+q)/2$ is at most $(1+f)/2$, by inclusion-exclusion on that atom. Since the cap is at least half,
$$
    p\cdot q\le\|(p+q)/2\|_2^2
       \le ((1+f)/2)^2+((1-f)/2)^2=(1+f^2)/2\le(1+f)/2.                \tag{10}
$$
The second inequality follows by concentrating mass up to the cap, or bounding by the largest atom when it is below half.

Normalize $P_i=H_iH_o^{-1}$ acting on **columns** in the following computation. At a uniform column $w$, $f$ counts equality of $P_bP_c w$ and $P_cP_bw$. Use the three comparisons of label transport (12),
$$
              P_bP_c w,\qquad QP_bP_c^{-1}w,\qquad
              P_cP_b^{-1}w,\qquad QP_cP_b w .
$$
Consecutive comparisons test the squares on pairs $(c,o),(b,c),(b,o)$ at that very column. In the middle apply $P_bP_c^{-1}$ to both outputs. A projected nonreturn changes the old coordinate. A positive-parity return introduces just the bit discrepancy. This uses the fact that each intervening bijection permutes the old coordinates and intertwines the flip.

Write $i$ for the number of positive-parity returns and $j$ for the number of projected nonreturns in these three tests. If $j=0$ we need $i$ odd to have equality of the two words because the last displayed term has a flip. If $j=1$ the projected endpoints differ, so equality is impossible regardless of the signs. For $j\ge2$ use the bound one. In all cases the equality indicator is bounded by
$$
                         i+j/2-\tfrac23\binom i2 .
$$
Indeed at $j=0$ the four values are $0,1,4/3,1$ in increasing order of $i$. At $j=1$ all values are nonnegative, and at $j\ge2$ they are at least one. At fixed $w$ the positive-parity relation is symmetric on the labels. For each of the three pairs of tests the joint positive-parity probability is a mean square of a degree and hence at least $\eta^2$ after averaging over $w$. Thus $\mathbb E f\le 3\eta+3\delta/2-2\eta^2$. Now (9)–(10) give (6).

**Scalar comparison.** With $\lambda=\delta+\eta$, expand the fourth powers symmetrically at $1-\lambda$. Discard the nonnegative $2\eta^4$ and complete the square in $\eta$ to get the necessary inequality
$$
       2(1-\lambda)^4-1-\tfrac32\lambda
                 \ \le\ \frac{9/16}{2+12(1-\lambda)^2}.
$$
The left side decreases and the right side increases on $[0,1]$. At $1157/10000$ the left exceeds the right by more than $.00004358$. This proves (7) by §5. No optimization claim is intended. In particular the order-eight example leaves a gap to $1/8$.

At $\delta=0$, (6) reduces to the peer's original $(1-2\eta)^4\le3\eta-2\eta^2$. In particular $\eta>.12$ by substitution and monotonicity up to that value. This covers the full elementary abelian two-group case. The improvement in §7 concerns the tradeoff with nonreturns.

[Independent exact checker for §7](check_signed_rectangle.py) verified 305,808 common-input comparisons and 4,317,024 ordered lifted rectangles on 21 signed tables. These include cyclic tables, binary tables, trades and the order-eight twist. The test checks the four actual score locations, the co-incidence bound in (10), all three types of consecutive comparison and the rational slack above. No asymptotic or external theorem is needed for (6).
