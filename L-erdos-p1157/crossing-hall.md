# Robust matching from occupied cells by genuine crossings

[PROOF, provisional hand proof] This is a signed version of the argument of [half cap §1](half-cap.md). It works at arbitrary density. The masks in the cut assertion are entirely arbitrary.

## 1. Statement

Let $E\subset X\times Y$ be the occupied cells of a partial Latin table of order $n$. For each label $s$ write $M_s$ for its partial bijection $X\to Y$. On the whole board $D=X\times Y$ use the move
$$
                 (x,y)\longmapsto(M_s^{-1}y,M_s x).
$$
Omit undefined moves and loops. Regard the moves as directed edges from a left copy of $D$ to a right copy. The two endpoints determine $s$ uniquely. For every $0<\delta<1$ there is $c_\delta>0$ such that for all large $n$, if $S\subset E$, $H\subset D$ and
$$
                         |S|-|H|\ge\delta n^2 ,
$$
then there are at least $c_\delta n^3$ moves from $S$ into $D\setminus H$. In fact it suffices to keep only moves whose two matched arms belong to $S$.

Consequently even after arbitrary deletion of $o(n^3)$ directed moves there is a matching of size $|E|-o(n^2)$ from the occupied cells into the whole board. If $Q^\circ=o(n^3)$ counts the ordered occupied-to-occupied moves, the matching can land entirely in the holes. The same statements apply to any subtable, independently of the shape of the surrounding board.

## 2. A signed cut

Put $F=1_S-1_H$, so $|F|\le1$. For a partition of the rows use $P$ for the matrix averaging $F$ over the row classes, separately in each column. Set
$$
  h=\delta/2,\qquad \tau=h^4/256,\qquad
                   \epsilon(m)=\tau(\delta/(4m))^2 .
$$
There is a partition of size $m=O_\delta(1)$ and a refinement with averages $P,P'$ such that
$$
     \|P'-P\|_1\le(\tau\delta/8)n^2,\qquad
     \|F-P'\|_{\rm cut}\le\epsilon(m)n^2 .                          \tag{1}
$$
The norms use sums and the cut norm tests all rectangles. Start with the one-part partition. In each stage fix its current size $m$ and refine by the row side of a failing rectangle until the second bound holds. Each split raises the normalized squared norm by at least $\epsilon(m)^2$ by orthogonal projection onto a space containing that rectangle. Hence the number of splits is bounded in terms of $m,\delta$. Start a new stage at the resulting partition if the first bound fails. Such a failure raises the energy by more than $(\tau\delta/8)^2$, so boundedly many stages suffice.

Some starting part $U$ of size $r$ satisfies
$$
 r\ge\delta n/(4m),\qquad \sum_{U\times Y}F\ge hrn,\qquad
                     \sum_{U\times Y}|P-P'|\le\tau rn .
$$
The total contributions from the three kinds of failures are bounded above by $(\delta/4)n^2, hn^2,(\delta/8)n^2$ respectively. Write $p_y$ for the common value of $P$ in column $y$ on $U$ and take $V=\{y:p_y\ge h/2\}$. In particular
$$
           |S\cap(U\times V)|\ge\sum_{U\times V} F\ge hrn/2 .
$$

Use the label matchings restricted to $S\cap(U\times V)$, with row and column endpoints $A_s,C_s$ and sizes $l_s$. The moves **including loops** permute each $A_s\times C_s$. For any such permutation $\pi$, the number of its moves from $S$ to the complement of $H$ is at least the sum of $1_S-1_H$ over its domain. Therefore, for the number $L$ of desired nonloop moves,
$$
 \begin{split}
 L+n^2
  &\ge\sum_s\sum_{A_s\times C_s}F\\
  &\ge (h/2)\sum_s l_s^2-\epsilon(m)n^3-\tau r^2n\\
  &\ge (h^3/8-2\tau)r^2 n .
 \end{split}
$$
In the second line the cut error is used once per label, and any fixed column can occur in at most $r$ of the sets $C_s$ by Latin uniqueness. The last line uses Cauchy over $n$ labels. This proves §1, since $m$ is bounded independently of $n$.

## 3. Hall deficiency and a bounded load

If a maximum matching misses $\delta n^2$ left occupied cells, take $S$ to be the occupied cells reached by alternating paths from unmatched occupied cells and $H$ their right neighbours. Then $|S|-|H|\ge\delta n^2$ as in [small singular values §5](latin-small-singular.md), so at least $c_\delta n^3$ moves must have been deleted. This proves the matching claims.

In fact for each fixed $\delta>0$ and all large $n$ we can take at least $\lfloor c_\delta n/2\rfloor$ edge-disjoint matchings each of size at least $|E|-\delta n^2$ after $o(n^3)$ initial deletions. Choose successively and delete each matching, at cost at most $n^2$ per step. Averaging the matchings gives a substochastic transport from occupied positions with at most $\delta n^2$ total unmatched mass and with every edge weight $O_\delta(1/n)$. In the scarce case the right side may be restricted to holes throughout.

These are matchings of ordered board positions. No assertion of disjoint underlying triples between different moves is used.
