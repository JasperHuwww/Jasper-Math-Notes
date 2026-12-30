# Finite proof of the half bound for actions

[PROOF, provisional hand proof] This proves [action cap (1) and §6](action-cap.md) with an explicit recursion. It uses no limit space. A weight inverse to a local row density allows all estimates to be made in the original product measure. This also supplies a fully finite proof of the terminal assertion in [adaptive cap §2](adaptive-cap.md).

## 1. Parameters and enlargement

Use the hypotheses and notation of [action cap §1](action-cap.md), with $0<\eta<1/2$. Suppose for two indicators $X_0,Y_0$ invariant under $V,U$ respectively that
$$
          \mathbb E_\nu (f-1/2)X_0Y_0\ge\eta ,
          \qquad q_{\mu_i}\le\xi\quad(1\le i\le l).
                                                               \tag{1}
$$
Call $V$-invariant sets rows and $U$-invariant sets columns. They need no independence. We give $l,\xi$ making (1) impossible.

The current space has the original base and some independent step coordinates from higher indices. When we adjoin $t\sim\mu_j$ we give the new coordinate the actions $t U_h=t h$, $t V_h=h^{-1}t$. All events are defined on the whole group, even off the support. We lift old functions by projection and use the commuting right actions on the product. If $H$ is any indicator on the old space, the two events
$$
         P=H(\omega U_{t^{-1}}),\qquad R=H(\omega V_t)             \tag{2}
$$
on the enlarged space are respectively a column and a row, **exactly**. For example $(\omega U_h)U_{(t h)^{-1}}=\omega U_{t^{-1}}$.

Only lower indices than all adjoined ones will subsequently be used. On the current space all such shifts from $D_i$ change the measure under $U$ or $V$ by at most $\kappa=(l+1)\xi$ by the product bound, and by at most $2\kappa$ under $W=UV$. The square counts of $f$ are unchanged at every enlargement. In particular we never condition the point distribution on a row or column during this construction.

Set $\tau=\eta^3/10000$. Start with $m=2$, $l=0$ for the following parameter calculation. Repeat for $1+\lceil 64/(\tau\eta)^2\rceil$ stages:
$$
 \lambda=\eta/(8m),\qquad e=\tau\lambda^2,\qquad
 J=1+\lceil 10/e^2\rceil,\qquad K=1+\lceil 1/e^2\rceil .
$$
Reserve $KJ$ successive indices for this stage, adding $KJ$ to $l$. Replace $m$ by $m2^K$ for the next stage. Assign the indices in **decreasing** order over the whole construction. After calculating $l$, choose $\xi>0$ with $\kappa\le e^2/1000$ in every stage. At each stage $m$ bounds the number of rows of the starting partition, and $\lambda,e,J,K$ refer to that stage alone. The law $\lambda_j$ with a subscript continues to denote the independent input law for a step.

## 2. Stopping with two partitions and a reserved block of indices

Begin with the partitions by $X_0,Y_0$. An approximation is the mean of $f$ on each intersection of the current row and column partitions, with arbitrary values in $[0,1]$ on null atoms. The energy is the mean square of the approximation. It is unchanged by lifting to a larger product space. Refinement increases it by precisely the mean squared change of approximation.

At the start of a stage call the current approximation $p$. At each attempt in this stage write $p'$ for the current approximation and use the next $J$ indices. For every $j$ in this block consider adjoining just $t\sim\mu_j$ and testing $f-p'$ against any product of a row and a column on that extension. If any absolute integral exceeds $e$, make that extension and refine by the two events. Since the new approximation space contains their product of norm at most one, the energy increases by more than $e^2$. Discard the rest of that block of indices. Otherwise stop this stage, keeping this last block for testing without changing the space. There must be a stop within $K$ attempts.

Use the end partitions of each stage as the start of the next. Some stage stops with
$$
 \mathbb E|p-p'|\le\tau\eta/8,\qquad
 |\mathbb E_{\omega,t\sim\mu_j} (f-p')P_1 R_1|\le e              \tag{3}
$$
for every $j$ in the stopping block and any column $P_1$ and row $R_1$ on that one-coordinate extension. Indeed otherwise each stage increases energy by more than $(\tau\eta/8)^2$. Unused indices of a stage may always be discarded. The second test allows $[0,1]$-valued row and column factors by integration of level sets.

Choose a starting row $X\subseteq X_0$ of this successful stage with $x=\mathbb E X$ satisfying
$$
   x\ge\lambda,\qquad
   \mathbb E X Y_0(f-1/2)\ge\eta x/2,\qquad
   \mathbb E X |p-p'|\le\tau x.                               \tag{4}
$$
Rows failing the three respective tests have total contributions to the excess in (1) at most $\eta/8,\eta/2,\eta/8$, using the crude bound by mass. On $X$ the approximation $p$ is a function of the starting column. Take $Y$ to be the columns in $Y_0$ where this function is at least $1/2+\eta/4$. Thus $H=f X Y$ satisfies $\mathbb E H\ge\eta x/4$ by (4) and the equality of the integrals of $p,f$ on the starting atoms.

## 3. Two nearby averages

For an index $i$ in the stopping block put
$$
              b_i(\omega)=\mathbb E_{t\sim\mu_i} X(\omega U_t).
$$
This is a row function by commutation, with $|\mathbb E b_i-x|\le\kappa$. For $i>j$ in this block and $h\in D_j$,
$$
               |b_i(\omega U_h)-b_i(\omega)|\le\xi            \tag{5}
$$
pointwise by left invariance up to $\xi$ of the step law. Thus $\langle b_i,b_j\rangle\ge \langle b_i,X\rangle-2\kappa$ by changing base in each $j$-shift. Also $\|b_i\|_2^2\le\langle b_i,X\rangle+2\kappa$. Indeed, if $L_i X=\mathbb E_{a\sim\lambda_i}X(\omega U_a)$, then $b_i$ averages $(L_i X)(\omega U_{a^{-1}})$. Jensen and approximate invariance bound its squared norm by $\|L_i X\|_2^2+\kappa$. The latter squared norm differs from $\langle b_i,X\rangle$ by at most $\kappa$ by changing base, since $\mu_i$ is the law of $a^{-1}b$.

Consequently
$$
          \|b_i-b_j\|_2^2\le \|b_j\|_2^2-\|b_i\|_2^2+8\kappa.
$$
Telescoping over successive indices finds $i>j$ in the block with $\|b_i-b_j\|_2\le e$. Fix this pair and set $w=(b_i+\lambda)^{-1}$. This row function is bounded by $1/\lambda$. Its change under each $U_h$ or $W_h$ with $h\in D_j$ is at most $\xi/\lambda^2$ by (5).

## 4. Counting with the reciprocal weight

Use (2) for the chosen $H,j$. Pointwise $PR\le XY$ since $X$ is a row and $Y$ a column. Write $T=\mathbb E w PR$ with $w$ evaluated at the old point. Then
$$
          T\ge\eta^2 x/100,\qquad
          \mathbb E w PR(f-1/2)\le 4\kappa/\lambda^2.            \tag{6}
$$
For the first part, change base by $U_{t^{-1}}$, then express $t=a^{-1}b$ with $a,b$ independent of law $\lambda_j$ and change base again to get
$$
         T\ge \mathbb E_\omega
              w(\omega)(\mathbb E_a H(\omega W_a))^2
                      -5\kappa/\lambda^2.
$$
Indeed the first change costs $\kappa/\lambda+\xi/\lambda^2$ and the second costs $2\kappa/\lambda+\xi/\lambda^2$. The new mean before its error is at least
$$
   \frac{(\mathbb E H-2\kappa)^2}{\mathbb E b_i+\lambda}
       \ge\frac{(\eta x/5)^2}{3x}
$$
by weighted Cauchy. This proves the claimed lower bound since $\kappa\le\tau^2\lambda^4/1000$ and $x\ge\lambda$.

For the other part of (6), the crosses are $f(\omega)$ and $f(\omega U_{t^{-1}}V_t)$. The weighted integral of $PR$ times both crosses is at most $\xi/\lambda+2\kappa/\lambda^2$ by the first change of base and (1), since $H\le f$. Inverting $t$ and moving to $\omega U_{t^{-1}}V_t$ exchanges the two ends and exchanges the crosses. Their individual weighted integrals against $PR$ therefore differ by at most $2\kappa/\lambda+\xi/\lambda^2$. The sum of the crosses is at most one plus their product. This proves (6).

Apply (3) on the extension to $P$ and $\lambda wR$. Then the absolute cost of $f-p'$ against $w PR$ is at most $e/\lambda$. For the other cost, $PR\le X(\omega)X(\omega U_{t^{-1}})$. By symmetry of $\mu_j$ we have
$$
 \mathbb E w PR|p'-p|
   \le\mathbb E X |p'-p|\,\frac{b_j}{b_i+\lambda}
   \le\tau x+ e/\lambda .
$$
Here $b_j$ replaces the second factor by averaging, and the difference of the two averages was controlled in §3. Since $p\ge1/2+\eta/4$ on $XY$, we conclude
$$
      \eta^3 x/400\le (\eta/4)T
             \le4\kappa/\lambda^2+\tau x+2e/\lambda
             \le4\tau x .
$$
This contradicts the choice of $\tau$. The proof makes no use of compactness or of any quantitative removal theorem.

## 5. Checks

[Exact tests](code/check_codex_action_cap.py) used $S_3,S_4$ acting on one copy by right and inverse left translations, with general independent difference laws. The tests passed on 14040 invariance cases, 612 cross exchanges, 1040 second-moment comparisons and 14040 private-letter laws in [adaptive cap §2](adaptive-cap.md). They check the exact local action formulas. In the weighted tests the weight is constant on each of two components. The selection of a nearby scale and the approximate-invariance costs are hand arguments.
