# Finite checks at the simultaneous real endpoint

[COMPUTER-ASSISTED, provisional] This file concerns existence, without counting isomorphism classes. Write $r$ for the **base** order. An orientation means the oddness condition of [quartet equality (2)](quartet-equality.md), on an independently chosen sign board on that pair of parts. We require the same underlying Latin table for all requested orientations.

## 1. Results

The maximum number of orientations up to $20$ is as follows.

| Base order $r$ | Maximum |
| --- | ---: |
| $1,2,4,8$ | 3 |
| $12$ | 1 |
| $16$ | 2 |
| $20$ | 0 |
| other $r\le20$ | 0 |

For $r>2$ a single orientation requires divisibility by four. Indeed after row and column switches the first Hadamard row is all positive, the second is balanced and a third must be balanced separately on both halves. At $1,2,4,8$ use [real shadow inertia §6](real-shadow-inertia.md). The upper bound at $12$ also has a [hand proof](odd-matching-cycles.md).

Consequently for a partial Latin table satisfying the single-mark hypotheses [quartet equality (1)](quartet-equality.md), the only possible orders through $80$ are $4,8,16,32$. The same is true for a full two-colouring with all three ordinary sign ranks at most $n/4$ and no monochromatic four-set on at most seven letters. In particular every full two-colouring at orders $48,64,80$ obeying the ranks has an actual monochromatic four-set. This conclusion requires the ranks.

For the converse examples internal to the orientation problem, use (3) and its negative version with any signs at the untested orientations. The same calculation gives a full Latin square with no distinct monochromatic hits at the tested pivots and rank $n/4$ there. Using all positive signs at the untested orientations even gives their ranks equal to one. Thus through order $80$ a prescribed one-pivot endpoint occurs at $48$ and a prescribed two-pivot endpoint at $64$, without simultaneous equality in three directions.

## 2. Positive instances and the first search

[Odd list checker](code/check_codex_odd_lists.py) uses the explicit skew arrays of orders $4,8,12$ formed by a positive initial row, negative initial column below it, and $+1$ precisely on square differences including zero in the remaining block over the prime field. At $16$ it uses
$$
                 \begin{pmatrix}H&H\\-H^\top&H^\top\end{pmatrix}
$$
from the order-eight array. All required properties are checked directly. No classification or design enumeration from the literature is used.

For each array list all odd permutations. With one row matched, filter the available columns at any further row by requiring the row-product at the new column to be opposite to the one at the already matched column. This enforces injectivity as well. Choose a remaining row with fewest available columns. For a cover choose disjoint permutations until the entire board is covered, branching at a least represented uncovered position of row zero. The first search tries all choices of the initial matching when necessary. Its node cap raises an error if reached.

If $p_s,p_t$ are two selected permutations from rows to columns, a further board on $ZX$ requires, for every $i$ and $a=p_t^{-1}p_s(i)$,
$$
             b_{s,i}+b_{s,a}+b_{t,i}+b_{t,a}=1\pmod 2.           \tag{1}
$$
Use the inverse permutations for $ZY$. The row labels $s,t$ here are indices of the selected matchings. Their order can be chosen freely. The systems are independent and are extended by binary elimination. The cycle parity filter follows from [odd matching cycles §3](odd-matching-cycles.md).

Positive outputs are checked from the actual triples in each of the requested orders, independently of the elimination. The checker also constructs the physical two-coloured lifts, verifies all three pair projections bijective, and tests every distinct pair in the matching-colour lists at the designated pivots. There were 179,200 such unordered comparisons at orders $16,32,48,64$ together. Checks of the cycle product, multiplicity when applicable, valuations and switched within-cycle pattern ran on 98,232 relative cycles.

## 3. Complete negative checks

[Skew enumeration](code/check_codex_skew_lists.py) first relabels columns and switches their signs to make a distinguished matching the positive diagonal. The whole matrix is then skew off its diagonal. Simultaneous switches make the first row positive. No compatibility constraint on the other two boards is affected, since they may be freely relabelled and need no shared signs.

After a prefix of rows has been chosen, group remaining indices by their identical columns on that prefix. One may simultaneously permute rows and columns within each group. Choose the first remaining index as the next row. Its initial entries are fixed by skewness and its diagonal is one. On each remaining group of size $s$ it suffices to try $k$ initial positives and $s-k$ negatives for $0\le k\le s$. Split each group accordingly for the next step. This tries a representative of every possibility since the other indices with identical previous columns are still interchangeable. Orthogonality to each previous row gives one equation for the signed group sums $2k-s$. If the remaining entries cannot fill an equation even by absolute value, stop that branch. Each final matrix is tested for skewness and orthogonality.

The second search keeps the diagonal, lists the odd permutations by the same direct matching routine, and discards permutations meeting a chosen one. It uses no relative-cycle filter, no search limit and no row masks produced by the first cover solver. It builds (1) by iterating over common columns instead of rows. A rejection for either additional board supplies an odd list of equations in which each variable occurs evenly. This parity certificate is checked directly by counting occurrences. Otherwise branch on all available permutations covering a chosen empty position in row zero. An empty choice set precludes any cover.

| $r$ | arrays visited | odd permutations per array | disjoint from diagonal | rejection |
| --- | ---: | ---: | ---: | --- |
| 12 | 2 | 144 | 77 | 10 parity certificates at two lists and 12 at three |
| 16 | 38 | 128 | 99 | 1,596 parity certificates at five lists |
| 20 | 417 | 32 | 21 | an uncovered row-zero position |
| 20 | 7 | 1 | 0 | an uncovered row-zero position |

For order $16$ the successive branch counts starting with the diagonal were $38,38,266,266,1596$. Certificate lengths ranged from seven to 31. At $20$ even the single-board cover fails. The arrays counted can be equivalent under further switches or permutations. The negative checks are finite Python computations with hand justifications of coverage. They have no formal verification. We make no prediction from these checks about larger orders or general BES.
