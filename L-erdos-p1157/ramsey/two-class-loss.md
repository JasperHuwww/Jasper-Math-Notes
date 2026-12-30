# Spectral loss on two different label classes

[JOINT PROOF, provisional hand proof] We quantify the cost of predicting an angle on a *rectangle* of labels. The two orientations of the rectangle share the same sign matrix. This is relevant to [common cut rates](common-cut-rates.md), where the two classes can be disjoint, so a bound on dense squares does not apply directly. Compare [pair walk spectrum §§3,8](../pair-walk-spectrum.md), [band quotient](../band-quotient.md) and [two-end bands](../two-end-bands.md). We estimate a positive error at specified ranks, without passing to a vanishing-error pair family, and do not require common separated cutoffs.

## 1. Statement

Use the half regime with $N=o(n^3)$ of [half cap §7](../half-cap.md). Write $f,h$ for the signs of $F(i,b),H(b,t)$ and $P_b i=t$ on a cell. For the moment take any two label sets $B,L$ of densities $\beta,\lambda\ge1/4$. Use
$$
      d_{bs}=\frac2n\sum_{i\in A_b} f(i,s)h(s,P_b i),\qquad
      \delta=\mathbb E_{b\in B,s\in L}(1-d_{bs}^2).
$$
In estimates up to $o(1)$ one may replace $d$ by its skew symmetrization clipped to $[-1,1]$ by [tournament cuts §2](tournament-cuts.md). From now on use this replacement. There is **no** centre-count hypothesis.

For a real matrix $P$ on two finite parts let $P_r$ be a leading rank-$r$ singular projection in entry units, zero padding as necessary. Use uniform probability norms on its two parts. Put $p_P(r)=\|P_r\|_2^2$, so the squared singular values summed here are divided by the product of the two part sizes. Write $f_C,h_C$ for the sign matrices on $X\times C,Z\times C$ respectively, transposing the second. For any choice $U\in\{f_L,h_L\}$, $V\in\{f_B,h_B\}$, and integers $1\le r\le t$,
$$
  \boxed{\quad p_U(r)(1-p_V(t))
                   \le16\delta+32(r/t)^{1/4}+o(1).\quad}           \tag{1}
$$
This works in both orders. There is no restriction on the number of ranks considered as long as each individual error is measured in the full matrix normalization. The $o(1)$ is uniform over the displayed choices.

For a **partition** $Y=B\sqcup L$, take any two whole matrices $U,V\in\{f,h^\top\}$. For arbitrary integer ranks $1\le r=o(t)$ we obtain
$$
       \boxed{\quad p_U(r)(1-p_V(t))\le 26\delta+o(1).\quad}       \tag{2}
$$
In particular either an internal spectral split in just one sign, or a gap between the two signs at distant ranks, certifies an explicit positive mean loss on every such rectangle. The coefficient can be replaced by $32-32\beta\lambda$. Section 5 gives an application to the score before any tilt.

## 2. A column estimate with linear dependence on the loss

Let $R$ be the $B\times L$ sign matrix of $d_{bs}$ with arbitrary values at zero. In the opposite order use exactly $-R^\top$, including at ties. Use the measure
$$
           \int=\frac{2}{n|B||L|}
                \sum_{(i,b,t)\in E,\ b\in B}\ \sum_{s\in L}.
$$
Its total mass is $1+o(1)$. For $U=f_L$ take $x=i$ and $H_*=h_L(t,s)$ in the following notation. For $U=h_L$ take $x=t$ and $H_*=f_L(i,s)$. Then
$$
     \int 1_{\{U(x,s)R(b,s)\ne H_*\}}
          = \frac{1-\mathbb E_{B,L}|d_{bs}|}{2}+o(1)
          \le\delta/2+o(1).                                      \tag{3}
$$
The joint marginal of $x,b,s$ has density at most two relative to the independent product, equal to twice the corresponding shadow.

For each sign matrix $P$, define $p_P(r;s)=\mathbb E_x P_r(x,s)^2$. This also equals $\mathbb E_x P_r(x,s)P(x,s)$ by column projection. In particular these numbers are in $[0,1]$, and $1-p_P(r;s)$ is the column energy of the residual. Let $(P,Q)$ be **either order** of $U,R$, on their respective row axes with common column $s$. For integers $1\le r\le k$ put
$$
      A=\mathbb E_{s\in L}p_P(r;s)(1-p_Q(k;s)).
$$
We claim
$$
            \boxed{\quad A\le4\delta+8\sqrt{r/(k+1)}+o(1).\quad}   \tag{4}
$$
Indeed, writing $Q^{>k}=Q-Q_k$,
$$
      A=\int P_r Q^{>k} P Q+o(1).
$$
At each fixed $s$ the two column weights have normalized $L^2$ norm at most one. To replace the shadow by $1/2$, truncate each column at a fixed height, use the cut estimate on the two row axes and then let the height grow. The discarded product has uniformly small first moment by domination by the independent product. On that same independent product the squared norm of $P_r Q^{>k}$ is **exactly $A$**. Hence by (3), replacing $PQ$ by $H_*$ costs at most $2\sqrt{\delta A}+o(1)$ by Cauchy. The factor involving $A$ is needed for linear loss.

For the remaining integral fix the coordinate on which $H_*$ depends besides $s$. The two row axes are now joined by a partial matching. Pull $P_r$ to the row axis of $Q$ by that matching, pad by zero, and multiply its columns by $H_*$. Rank stays at most $r$. If the row sizes of $P,Q$ are $m_P,m_Q$, the normalized Frobenius norm is at most $\sqrt{m_P/m_Q}$ after pullback. The normalized operator norm of the residual is at most $1/\sqrt{k+1}$. The factor converting its probability pairing to the integral on this slice is $2m_Q/|B|$. Thus
$$
          \left|\int P_r Q^{>k} H_*\right|
                  \le \frac{2}{\sqrt\beta}\sqrt{r/(k+1)}.
$$
Now $2\sqrt{\delta A}\le A/2+2\delta$ proves (4). In the other order of the classes the same proof uses $\lambda$ and the transposed signed matrix.

## 3. Matching the two ends of the same matrix

Choose the rank-$k$ projection of $-R^\top$ to be $-R_k^\top$, including on repeated singular values. Put $a_s=p_U(r;s)$ and $b_j=1-p_V(t;j)$ for $j\in B$. By (4) first on $L$, then on $B$ with the order of the sign matrices reversed,
$$
 \begin{split}
 \mathbb E_{j,s} a_s (R-R_k)_{js}^2
                 &\le4\delta+8\sqrt{r/(k+1)}+o(1),\\
 \mathbb E_{j,s} b_j (R_k)_{js}^2
                 &\le4\delta+8\sqrt{k/(t+1)}+o(1).
 \end{split}                                                       \tag{5}
$$
In independent product measure the desired product of masses equals $\mathbb E a_s b_j R_{js}^2$. Split $R$ at $k$, use $(x+y)^2\le2x^2+2y^2$, and drop one of the weights in each term. Taking $k=\lfloor\sqrt{rt}\rfloor$ proves (1). This passage uses both projections of one common matrix. The two orientations need not be estimated by two unrelated reference tournaments.

For two signs on the **same** label set and $r=o(t)$, insert a sign on the other set at rank $k=\lfloor\sqrt{rt}\rfloor$. For $a,b,c\in[0,1]$,
$$
                        a(1-c)\le a(1-b)+b(1-c)
$$
by expanding the difference as $a c(1-b)+b(1-a)(1-c)$. Consequently the upper bound is $32\delta+o(1)$ in the same-class case. To include $R$ as one endpoint at distant ranks, use $p_R(r)\le p_U(k)+4\delta+o(1)$ or $1-p_R(t)\le1-p_U(k)+4\delta+o(1)$ from (4), with $U$ on $L$ and the remaining comparison on $B$ when possible. The transposed matrix has the same head mass. This costs at most $20\delta+o(1)$ against a restricted sign.

## 4. Restoring whole signs

The head mass of a whole sign at rank $r$ is at most the convex combination of the two restricted masses at $r$, using the common left subspace of its own head. Its tail mass at $t$ is at most the convex combination of the two restricted tail masses at $\lfloor t/2\rfloor$, by concatenating the two approximations. The product is bounded by the weighted sum of the four estimates of §3. Since $r=o(t)$, this gives
$$
          p_U(r)(1-p_V(t))\le
           \big[32(\beta^2+\lambda^2)+32\beta\lambda\big]\delta+o(1).
$$
This proves (2). In these arguments the cut estimates, degree errors and skew estimates are uniform over all large subsets in their original units. The small error assertion can equivalently be read along arbitrary sequences of choices.

In particular, suppose the whole signs do not both have their squared mass concentrated around a common multiplicative rank scale, in the following quantitative sense. Let $r_n$ be the median energy rank of $f$. If for some $t_n/r_n\to\infty$ the tail of either sign at $t_n$ has mass at least $u$, then $\delta\ge u/52-o(1)$. The same holds for head mass at least $u$ at $t_n=o(r_n)$, using $r_n-1$ for the upper cutoff. The median tends to infinity by cut discrepancy. This measures a multiscale obstruction and allows all energy near one scale.


## 5. An explicit score margin depending on the two whole spectra

Keep the original occurrence denominator and allow any fractional omissions $D\in[0,1]$ with $e=\mathbb E D$. Use $q_X,q_Z$ for the two designated cyclic agreement probabilities from [opposite cuts §§1,6–7](opposite-cuts.md), and $\bar q=(q_X+q_Z)/2$. For any $U,V\in\{f,h^\top\}$ and $r=o(t)$ put $a=p_U(r)(1-p_V(t))$. Then
$$
 \boxed{\quad \mathbb E (1-D)\bar q+(e-1/4)_+
                       \ \ge\ 1/12+(a/50000)^4-o(1).\quad}       \tag{6}
$$
This has no reversal hypothesis. For the actual score $Q$ one can subtract the retained failure count $B_R$ of opposite cuts §7 from the right, at most $64K_+^Y+o(1)$. In particular for $K_+^Y=o(1)$ every quarter deletion has this explicit lower bound on its retained score in original units. The earlier uniform qualitative improvement over $1/12$ continues to apply, including at a single scale.

**Proof.** Pass to limits of all scalar quantities used below. Write $\pi_X,\pi_Z$ for the two probabilities of all three cyclic signs being equal. Put $u=\mathbb E D(1-\bar q)$, and let $g_0$ denote the left side in (6) minus $1/12$ in the limit. Cyclic parity and [common cut rates §6](common-cut-rates.md) give
$$
   g_0=(1/4-e)_++u+(\pi_X+\pi_Z)/3,\qquad
              H_X+H_Z\le\pi_X+\pi_Z+4u\le4g_0 .
$$
Here $H_X,H_Z$ refer to the two consecutive omission products. These identities use only the cyclic agreement probabilities. In particular no passage to the triangle score is made in this step.

Let $w=g_0^{1/4}$. It suffices to consider $w<1/50000$ since $a\le1$. In common cut rates (1) the quantity $z$ is at most $\sqrt{g_0+2\sqrt{g_0}}\le 2w$. Thus a partition $B,L$ as in §4 exists, of limiting balance error at most $25z\le 1/1000$, with
$$
    C=\{b\in B,s\in L\},\qquad C^-=\{b\in L,s\in B\},\qquad
                \tau=\mathbb E|D-1_C|\le49z\le98w .
$$

Write $m_{bs}$ for the number of original occurrences on the ordered pair. By the two marginals of the matching at $b$, $8m_{bs}/n=1+d_{bs}+o_{L^1}(1)$. The ordered count with first occurrence in $C$ and the second on the reversed pair is therefore
$$
                \sum_{b\in B,s\in L} m_{bs}m_{sb}
                           =(\beta\lambda\delta+o(1))n^4/64.
$$
By [opposite cuts §§2,6](opposite-cuts.md), half these pairs, up to $o(n^4)$, give simultaneous cyclic tests on the first arc in $X$ and the second in $Z$, with equal agreement bits. Recall that the condition is the negative bit $g(r,u)=-1$ there. At each fixed $b,s$, $r,u$ run injectively on separate axes, so the factor $1/2$ follows by a cut. Both maps to the respective distinguished cycles are injective. The number of ordered cycles is $(1+o(1))n^4/64$ in each orientation. Each pair under consideration pays either a failure at the first arc or an agreement at the second. Hence in limiting units
$$
    \beta\lambda\delta/2\le
           \mathbb E1_C(1-q_X)+\mathbb E1_{C^-}q_Z.
$$
Every cycle with a reverse-cut arc has exactly one forward-cut arc. By cyclic parity, a reverse agreement needs either a forward failure or a monochromatic triple of signs. Charging by rotation gives $\mathbb E1_{C^-}q_Z\le\mathbb E1_C(1-q_Z)+\pi_Z$. The same pair comparison in the transposed host keeps the order $b,s$ of the two arc labels. Averaging the two estimates now gives
$$
   \beta\lambda\delta/2\le2u+2\tau+(\pi_X+\pi_Z)/2
                      \le2(g_0+\tau).
$$
Since $4/(\beta\lambda)<17$, we have $\delta\le17\cdot99 w$. By (2), $a\le26\cdot17\cdot99w<50000w$ if $w>0$, and $a=0$ if $w=0$. This proves (6).

In (6) the ranks and signs can be optimized at each order subject to $t/r\ge h_n$ for any prescribed $h_n\to\infty$. This follows by selecting one maximizing pair on any contrary sequence. The score gain is small and by itself gives no polynomial multiplicity at quarter deletion.


## 6. Checks and subsequent comparison

[DATA] [Finite comparisons](check_two_class_loss.py) gave 2,197 intermediate masses, 1,368 rank comparisons (200 with nonzero residual), 1,368 comparisons of the two orientations and 684 whole-sign tests on 114 boards. These retain finite errors. [Active six-cycles §5](active-six-cycles.md) uses the opposite charge above directly with a uniform lower bound on rectangular loss. Take the better of (6) and that bound for each application.

