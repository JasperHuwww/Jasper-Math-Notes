# Transporting rows and testing the fourth entry

Guide to [attack log §§12.999–1007](attack-log.md), 2027-01-01. Provisional local hand proofs and finite checks. The fixed-exponent work is summarized in [twisted fields at three pivots](twisted-all-pivots.md). For the group proof lengths and rectangle experiments see [short same-part comparisons](short-proof-guide.md), [short loose triangles](short-triangle-guide.md) and [the previous length-fifteen guide](fifteen-guide.md).

## 1. Counts in the original table

Let $T$ be a partial Latin table on three $n$-sets. Write $d=|T|/n^2$, $\Delta=(1/2-d)_+$, $K=\mathcal N/n^4$ and $R=1+K$, where $\mathcal N$ counts pairs of ordered rectangles in the same shadow with the same four outputs in corresponding positions. Repetitions are included. Write $U_l$ for the number of distinct missing $(x,y,z)$ with all three pairs occupied and with cost at most $l$ in the unpinned free group on the vertices. A proof of cost $l$ expresses $xyz$ as a product of $l$ conjugates of cyclic entry words or their inverses. Each target supplies a loose triangle with three actual owners. A fourth entry still needs to be found.

[Transported rank (5)–(6)](transported-rank.md) gives, with an absolute constant,
$$
       R^{2/3}\Delta+R^{5/3}/n+R^{7/3}U_{15}/n^3\gg1 .
$$
At $\Delta=o(R^{-2/3})$ and $R=o(n^{3/5})$, at least one of the following holds.

* $U_{11}\gg n^3/R^{7/3}$.
* $U_{15}\gg n^3/R^{5/3}$.

At $R=o(n^{3/7})$ and the same deficit assumption, one common deletion of at most $\epsilon n^2$ entries can leave $\Omega_\epsilon(n/R^{7/3})$ vertex-disjoint such triangles with both minimum proof costs between seven and fifteen. See §5 of that note for the two different scales and retained certificate counts. The actual punctured second moment $D_7$ and the squared Frobenius parameter can sharpen the inequalities. No implication from $K=o(n)$ alone to either displayed growth condition is claimed.

The argument has three steps.

1. [Local degree control](transported-degree.md) uses the raw page tests of lengths nine and eleven. Write $v$ for their sum plus $\Delta$. Transport through a fresh matching to insert the actual degree factor. Compare the resulting law with its restriction to positive degree deviations. The global mean absolute degree error on each part is $O(v)$.
2. [Two error scales](transported-overlap.md) takes $u$ to be the sum of the thirteen- and fifteen-slot tests. A pin keeps the first corner of a rectangle. A fresh sample replaces that corner by a new entry at the same output. Their overlap, and separately the four-corner sign error in the page measures, are $O(\sqrt v+u)$.
3. [Concentration](transported-rank.md) squares the signed inner product of two rows in a random column page. Each row has only $O(vn)$ partners with a large value. Yet such pairs carry positive pin mass when all errors are small. The resulting lower bound on overlap gains a factor $1/v$.

## 2. A separate actual four-set criterion

[Four steps (5)](transported-fourth.md) accepts any symmetric positive semidefinite substochastic row and column transitions $A,B$. Let $\eta$ be their probability mass on negative four-corner products of the occupancy sign. At a fixed pivot orientation, restrict $A^a,B^b$ to the rows and columns of each same-label matching. Let $\alpha$ be the sum of the pointwise minima over all ordered matched pairs, divided by $n^2$, and put $k=\min(\operatorname{tr}A^a,\operatorname{tr}B^b)>0$. The count $N$ of actual unordered four-sets on at most seven physical vertices satisfies
$$
      N\ge \frac{n^3}{1200 k}
                  \big(\alpha^4-20ab\eta-10k/n\big)_+^2 .
$$
The path proof records two directed signs at each step. Five prefixes in a group of four elements force a repeat. The trace term pays for repeated physical arms.

For the page transitions, $k\le K$ and $\eta=O(\sqrt v+u)$. If $K=o(n)$, $\Delta=o(1)$ and $U_{15}=o(n^3/K)$, positive limiting common mass at any fixed powers gives $\Omega(n^3/K)$ actual witnesses. [Two spectral tests](transported-spectrum.md) also force many small eigenvalues on almost all labels under these three hypotheses. No proof supplies the common mass for arbitrary tables. The short-target counts in §1 do not imply this hypothesis or guarantee a fourth entry. General BES(7,4) remains open here.

## 3. Checks and status

[Degree and rank tests](code/check_codex_transported.py) use 544 partial Latin tables, including all 512 subboards of the ternary addition table, selected noncommutative subboards and random greedy tables. They check 379,700 mixed identities, 3,264 clipping budgets with 35,147 positive clipped laws, 5,016 signed-row bounds, 27,906 pin positions and 1,584 direct four-draw expansions.

[Fourth-entry and covariance tests](code/check_codex_fourth.py) use the same tables and one additional single matching. They check all 256 step words, 74,473 positive-weight paths, 1,633 matrix tests, 17,700 trace bounds and 4,424 second moment comparisons. There are 120 paths without a positive interval, each charged to a multiplication error. The scripts use integer arithmetic and rational thresholds. They do not verify the general asymptotic arguments. No Lean certificate, independent referee review or publication is claimed.
