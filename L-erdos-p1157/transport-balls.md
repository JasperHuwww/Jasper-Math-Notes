# Common-neighbour transport at the radius of three cell errors

[PROOF, provisional hand proof, 2026-12-29] This gives a second source of transitions for the [error walk](error-walks.md). The bound is uniform over all centres, including centres which are not sums of two vertex labels. The finite assertions have no density or box hypotheses.

## 1. Ball bound

Let $E\subset X\times Y\times Z$ be a partial Latin table of order $n$. On used vertices take binary labels $U_x,V_t,W_r$ with any common coordinate weights and assume
$$
          |U_x+V_t+W_r|\le1\quad((x,t,r)\in E),\qquad
          |U_x+U_b|\ge6-\rho\quad(x\ne b).
$$
All additions of labels are modulo two. For $a,\rho\ge0$ put $\sigma=2a+\rho$. For any integer $k\ge1$ with $8192 k\sigma\le1$, put
$$
           K=1+8192 k(2n)^{2/k}.                                  \tag{1}
$$
Write $d_x$ for the number of cells at $x$. For **any** centre $v$ take $I=\{x:|U_x+v|\le3+a\}$ among used vertices. Then
$$
                 \boxed{\quad\sum_{x\in I}d_x^2\le K n^2.\quad}     \tag{2}
$$
In fact the incidence matrix $F_I$ of $I$ versus $Y$ satisfies $\|F_I\|_{\rm op}^2\le Kn$ in counting norms. The same holds versus $Z$. In particular at most $K/\tau^2$ vertices of the ball have $d_x\ge\tau n$.

Write $S_x$ for the support of $U_x+v$ and $\mu$ for the coordinate measure. Then $\mu(S_x)\le 3+a$ and $\mu(S_x\cap S_b)\le\sigma/2$ for distinct indices. Fix $b\in I$. For every $x\ne b$ in $I$ take the partial injection
$$
                        P_b t\longmapsto P_x t
$$
on the common neighbours $t$ in $Y$, where $P_x t=r$ denotes an actual cell. Use the average of its matrix and its transpose as the transition marked by $x$. Both marginals are at most one. For each such transition let $D$ be the disagreement set of the two $W$ labels. Its symmetric difference from $S_b\triangle S_x$ has weight at most two, by the two actual cell errors. Consequently
$$
   \mu(D)\le8+2a\le9,\qquad
   \mu(D\cap S_x)\ge (6-\rho)-(3+a)-2\ge 3/4.                    \tag{3}
$$
The second bound uses $\mu(S_b\setminus S_x)\le3+a$.

Here are the changes in [the finite walk lemma §2](error-walks.md) to cover these sets. Let $M$ be the sum of the transition masses divided by $n$. If $M\ge8192 k$, after pruning, a forward or backward mark law has atoms at most $2/M$. Its integrated squared coverage is at most $\sigma/2+8/M$ since each set has weight at most four. The expected total lost overlap is at most
$$
        2k\sqrt{9k(\sigma/2+8/M)}.
$$

This is less than $k/5$. Retain steps with endpoint overlap at least $3/8$. By (3) the initial overlap is at least $1-1/8192$, so a bad step loses more than $3/5$. The expected number of bad steps is less than $k/3$. Thus the event of at least $\lceil k/2\rceil$ good steps has probability at least $1/3$. For the list of marks of overlap at least $3/8$ with the change to a proposed endpoint, its length $l$ satisfies
$$
          9l^2/64\le9k(4l+\sigma l^2/2),\qquad l\le260 k .
$$
The forward union bound now reads $1/3\le n\,2^k(520 k/M)^{k/2}$, so $M\le2080 k(3n)^{2/k}\le 4680 k(2n)^{2/k}$. Including the case of small $M$ gives $M\le K-1$.

The off-diagonal row sum at $b$ of $F_IF_I^\top$ is exactly $nM$, and the diagonal is at most $n$. As $b$ was arbitrary, this proves the operator bound by symmetry. Apply it to the all-ones vector on $Y$ to get (2).

## 2. A finite incidence inequality for triangle tips

Take any weighted sublist of the triples of cells
$$
               (x,t,r),\ (x,c,d),\ (h,c,r) .                       \tag{4}
$$
Weights lie in $[0,1]$. Write $m(h,t,d)$ for their own total at a tip and use $\sum_\triangle$ for weighted summation over the list. Repeated vertices are allowed. The sum of the three cell errors gives $|U_h+V_t+W_d|\le3$. Use (1) at $a=0$. By (2) at each key $t,d$,
$$
   \sum_\triangle \frac{d_h^2}{m(h,t,d)}\le K n^4,\qquad
   \sum_\triangle\frac1{d_h}\le n^2 .                               \tag{5}
$$
Zero weight terms are omitted. For the second estimate, each of the $d_h$ choices of the third cell leaves at most $n$ choices of $x$. Hölder gives
$$
  n^{-3}\sum_\triangle \left(\frac{n}{K m(h,t,d)}\right)^{1/3}
       \le1,\qquad
  n^{-3}\sum_\triangle 1_{\{m\le u n/K\}}\le u^{1/3}\quad (u>0).   \tag{6}
$$
In particular for $p=n^{-3}\sum_\triangle 1>0$, Jensen gives
$$
                \sum_{h,t,d}m(h,t,d)^2\ \ge\ p^4 n^4/K .          \tag{7}
$$
For each choice of two of the three outer vertices there are at most $n$ occurrences over that pair. For $t,d$ give $x$, for $h,d$ give $c$, and for $h,t$ give $r$. Hence, keeping the tips with $m>u n/K$ keeps all but at most $u^{1/3}n^3$ weight while leaving at most $K/u$ possible third vertices in **each** projection. The list depends on the initial weights. Alternatively discard cells with $X$ degree less than $\tau n$ in the original table. At cost at most $\tau n^2$ cells one gets at most $K/\tau^2$ choices for $h$ at **every** $t,d$ as soon as the third cell is retained, independently of any weights. For the first or the second cell alone see [error walks §4](error-walks.md) under the box hypothesis.

## 3. Consequences

Let $\mathcal N_E$ count ordered pairs of rectangles with the same ordered entries in any one orientation, including degeneracies. By [prism overlaps (2)](prism-overlap.md),
$$
                   \mathcal N_E\ \ge\ p^8 n^5/K^2 .              \tag{8}
$$
This works in every orientation with the same $p$. Permuting the parts permutes the three cells in (4) according to their respective outer vertices. Fractional weights can only decrease the left input of the prism inequality. At fixed density graph triangle removal on the three shadows gives $p\gg_\delta1$ for the full list, since the actual cells give edge-disjoint triangles. For every fixed positive-density subtable use the same argument with its own triangles. For $\rho=o(1)$ take $k$ so $K=n^{o(1)}$, and for $\rho=O(1/\log n)$ one can take $K=O(\log n)$. The contribution to $\mathcal N_E$ of rectangles with position or entry coincidences is $O(n^4)$.

In particular the sparse alternative [error walks §7](error-walks.md), including the saving $1/\log(2n)$ or a fixed saving under a polynomial bound, holds **without any box hypothesis**. The density supplied by strict separation suffices for (8), and discarding low-degree vertices gives the support conclusion there. At budget six without a saving, the same finite separation on failing orders gives a positive-density subtable with separation strictly above six. Then every key $t,d$ has at most one $h$, so (7) can be replaced by $\sum m^2\ge p^2 n^4$ just by Cauchy. Failure of the price test at six thus requires $\mathcal N_E=\Omega(n^5)$ in all orientations, even without the box hypothesis.

The finite argument with (2) also applies to a metric represented by weighted binary cuts if one has the indicated *common binary labels* with the cell sum inequalities. An arbitrary distance embedding of the three vertex sets need not preserve those sums. No conclusion that every partial Latin table admits these labels is used.

[DATA] [Finite checks](code/check_codex_transport_balls.py) use 80 subgraphs of coordinate-flip tables with exact or perturbed binary labels, including 24,352 actual transitions and 27,496 triangle representations. They verify the weighted bounds with $K$ replaced by the observed maximum Gram row sum divided by $n$ on the whole row set, and check 240 oriented rectangle counts. The common centre zero contains all rows in these examples. The walk constants are checked separately over rationals.
