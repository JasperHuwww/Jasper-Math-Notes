# Local prediction at the scale of the actual count

[PROOF, provisional hand proof] The price of a localized occupancy test is the side length of its rectangle in addition to its area. The labels used in distinct rectangles need have no consistency whatsoever. This applies in particular at zero count and at a quadratic witness budget. The restrictions on the sizes matter.

## 1. One rectangle

Let $F$ be any Boolean board on $X\times Y$ containing the occupied pairs of a partial Latin mark $C$. Use $Q_F(C)$ for the ordered pairs of entries of $C$ with equal label and both crosses in $F$, including repetitions. There is a nondecreasing function $\psi:[0,1]\to[0,1]$ positive away from zero such that on $|X|,|Y|,|Z|\le m$,
$$
 Q_F(C)\ge m^3\psi\left(
       m^{-2}\max_{R\subseteq X,S\subseteq Y}
                  \sum_{R\times S}(C+F-1)\right).                \tag{1}
$$
This is also the single-cell case of [triangle lift cap §7](triangle-lift-cap.md) with an arbitrary cross field. Here is a direct proof giving a choice of constants.

Pad with zeros. If the displayed maximum is at least $\delta m^2$, put $h=\delta/2$, $\tau=h^3/64$. Use the two row partitions in [half cap §1](half-cap.md), refining the row restriction $R$. Write $k$ for the starting size, $P,P'$ for the two row averages of $F$ at each column. They satisfy
$$
     \|P-P'\|_1\le\tau\delta m^2/8,\qquad
     \|F-P'\|_{\mathrm{cut}}\le \tau(\delta/(4k))^2 m^2
$$
in counting units, with $k$ bounded solely in terms of $\delta$. Indeed at each starting size split on violating cuts at the indicated tolerance. Each split adds the square of the normalized tolerance to the mean squared energy or more. After at most $\lfloor(8/(\tau\delta))^2\rfloor+1$ such stages there is one with the required small total change by orthogonality.

There is a starting part $U\subseteq R$ of size $r\ge\delta m/(4k)$ with sum of $C+F-1$ on $U\times S$ at least $hrm$ and $\|1_U(P-P')\|_1\le\tau rm$. The three failures together cost at most $(\delta/4+h+\delta/8)m^2$ of the original excess. Keep columns in $S$ where $C+F-1$ has mean at least $h/2$ on $U$. On them $P\ge1/2+h/4$ since $C\le F$. There are at least $hrm/2$ entries of $C$ on the retained rectangle since $C\ge C+F-1$.

For each label take the product of the two sets of matching endpoints of the retained $C$. Their total area $T$ is at least $h^2 r^2m/4$ by Cauchy. The sum of $F$ over the products is at most $(T+Q_F(C))/2$ by reversing ordered pairs. Replacing $F$ by $P'$ costs at most $\tau r^2m$ by the cut bound on each of at most $m$ products, and replacing $P'$ by $P$ costs at most $\tau r^2m$ since each column occurs for at most $r$ labels. Thus
$$
                     Q_F(C)\ge (h/2)T-4\tau r^2m
                                   \ge h^3 r^2m/16.
$$
This yields (1), for example by taking the infimum of normalized counts over all positive integer orders with excess at least the argument.

## 2. Simultaneous local tests

Work now on a partial Latin table of order $n$ and write $F$ for its occupancy and $Q$ for its ordered count at the output pivot. Use any finite family of rectangles $B=I_B\times J_B$, weights $\omega_B\ge0$, lists $Z_B$ of actual labels and arbitrary submarks $C_B$ using those labels inside the given rectangle. Assume for fixed $K$
$$
    \max(|I_B|,|J_B|,|Z_B|)\le K s_B,\qquad
       s_B=\min(|I_B|,|J_B|)>0,\qquad
    \sum_{B:\ e\in C_B}\omega_B\le1
                      \quad\text{for every actual entry }e .
$$
Define $d_B$ to be the maximum rectangle sum of $C_B+F-1$ **inside** $B$, divided by $|B|$, allowing the empty rectangle. The maximizing subsets can be chosen independently everywhere. Then
$$
            Q\ \ge\ \sum_B\omega_B s_B|B|\psi(d_B/K^2).          \tag{2}
$$
Indeed use $m=\max(|I_B|,|J_B|,|Z_B|)$ in (1). The first matched entry pays for every ordered pair at most once in the weighted sum. There is no overlap condition at holes or crossed positions.

If $\sum_B\omega_B|B|=O(n^2)$ and the weighted area of rectangles with $s_B\le LQ/n^2$ is $o(n^2)$ for each fixed $L$, it follows that
$$
                      \sum_B\omega_B|B|d_B=o(n^2).               \tag{3}
$$
Indeed first fix a positive threshold on $d_B$, then send $L$ to infinity. In particular for $Q=O(n^2)$ it suffices that the small side tends to infinity in weighted area probability at the $n^2$ scale.

For a partition of the board into such rectangles covering all but $o(n^2)$ positions take unit weights. If the $C_B$ capture all but $o(n^2)$ entries and the density tends to half, then
$$
          \sum_B\max_{R\subseteq I_B,S\subseteq J_B}
                 \left|\sum_{R\times S}(2F-1)\right|=o(n^2).     \tag{4}
$$
Indeed the whole signed sum is negligible. The negatives on a subrectangle are controlled by the three complementary positive tests and the whole signed sum on its block. In particular, even allowing separate tests of all rows in a block or all columns in a block, the two conditional degree errors tend to zero in mean. If the lists do not cover the whole mark, (3) still bounds any positive local discrepancy of $2F-1$ in total by the number of unpredicted entries plus $o(n^2)$.

## 3. Application to the recovered group

Under the hypotheses of [saturated names](saturated-names.md) let $m_*$ be the recovered group order and $N$ the number of unordered witnesses. If
$$
                      (N+n^2)m_*=o(n^3),                         \tag{5}
$$
then (4) holds for the recovered classes in every orientation. Use the relevant group cell as the label list, deleting the exceptional vertices and entries of that theorem. The side lengths are uniformly $(1+o(1))n/m_*$ and $Q\le n^2+O(N)$ in each orientation. Hence (2) applies with fixed $K$ and gives the result. In particular this holds on the normalized universal group of [exact names](exact-names.md) whenever $N=O(n^2)$, including $N=0$. Every exact group reading, even one chosen separately at each row, factors through the corresponding universal name. Thus the remaining binary variance in [binary reduction](binary-reduction.md) vanishes in this regime, even for the common multipliers of private quadratics, by applying (4) with separately chosen signed restrictions.

More explicitly, a bounded test on each block of the form $v_B(x)w_B(y)$ is allowed by layer cake. An arbitrary reading on the column name indexed by $x$ times a common column weight is of this form. Conversely an aggregate absolute cut violation bounded below by $\delta n^2$ on the recovered classes forces $\gg_\delta n^3/m_*$ actual unordered witnesses, since $m_*=o(n)$ and repetitions cost at most $n^2$ per pivot. This conclusion needs no numerical estimate on the rate of the original subcubic count.

## 4. Limits

At arbitrary density (2) uses individual label lists. For instance, an input block with label set of size $O(s_B)$ and positive excess over half costs on the scale $s_B|B|$, even if the remaining table is unrelated to that block. The restriction on the lengths cannot just be removed. The [thin constructions](unequal-thin.md) include arbitrarily large free rectangles of density approaching two thirds with $s_B\to\infty$ when the larger side and the label list can both be much larger than $s_B$. At equal sizes a partition with singleton cells would let one pay the entire cost by repetitions. This explains the need for the scale comparison in (3).
