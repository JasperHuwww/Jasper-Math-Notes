# Putting the third BES test back into a complete star colouring

[PROOF with finite computation, provisional] Use a complete star edge-colouring of $K_{n,n}$ as a linear triple system on disjoint parts of rows, columns and colours. Mark a subset $A$ of the cells, retaining their true colours. Here $N(A)$ counts unordered sets of four retained triples on at most seven points. The discussion of star colourings alone in [star factorization](star-factorization.md) leaves this test open.

## 1. The witness system and an angle identity

By [the colouring interpretation](attack-log.md) §12.1, the only possible witnesses are full rectangles with an opposite pair of equal colours. In fact in a tripartite linear system the three projection sizes of a witness must be $2,2,2$ or a permutation of $2,2,3$, since a part of size one would require four distinct points in each other part. If the rows or columns are the part of size three, the other projection is a two-coloured path of length four. Two repeated diagonals give a two-coloured cycle. Thus every witness here is a rectangle with just one repeated colour, and uses exactly seven points.

For each pair of edges of a common colour there is precisely one such rectangle. The four-uniform hypergraph on the cells with these rectangles as edges is linear since two cells determine at most one witness. For adjacent cells this follows from the one-presence bound of [§1](star-factorization.md). For opposite cells it follows by completing the rectangle. Suppose now the star colouring has the signed factorization form of [§2](star-factorization.md). Every pair of adjacent cells then lies in one witness, so the hypergraph has degree $n-1$ and $n^2(n-1)/4$ edges. Each incident witness at a cell accounts for one pair in its row and one in its column.

Let $r_x,s_y$ be the row and column sums of $A$, $m=|A|$, and
$$
                  T=\sum_x\binom{r_x}2+\sum_y\binom{s_y}2 .
$$
Let $B_1,B_{2a},B_{2o}$ count ambient witnesses with just one marked cell, just two adjacent marked cells, and just two opposite marked cells, respectively. Then
$$
      4N(A)=3T-2(n-1)m+2B_1+B_{2a}+4B_{2o}.                  \tag{1}
$$
Indeed, a rectangle with $i$ marks on the equal-colour diagonal and $j$ on the other has $ij$ marked adjacent pairs. For $i+j=0,3$ the value $3ij-2(i+j)$ vanishes. For a full rectangle it is four, and the negative values give the stated corrections. In particular
$$
                      4N(A)\ge 3m^2/n-(2n+1)m .               \tag{2}
$$
The inequality gives an elementary finite bound without any limit or regularity argument. It is weaker asymptotically than the earlier half cap. For clarity, if the full star board has some pairs of adjacent cells without a presence, replace $T$ in (1) by $T$ minus the number of such pairs with both cells retained, and $(n-1)m$ by the sum of the actual witness degrees of the marked cells.

## 2. Small signed boards

Consider first the binary boards on $n=4,8$ given by $x+y$ and the bit $\alpha(x)\cdot(x+y)$ off the diagonal, with constant diagonal. Restrict the image list in [star factorization §3](star-factorization.md) to the initial $n$ inputs, taking low bits for the dot product. The star condition follows by the within-half argument. The maximum sizes of witness-free marks are respectively **12 and 42**. There are 8 and 1024 maximizing masks in the fixed coordinates. Every maximizer at eight has row sizes $5,5,5,5,5,5,5,7$. One example, with ones denoting retained cells, is

```text
01010111
11001101
10011110
11111011
00101111
10110101
11100110
01111100
```

In fact the witness rectangles for the eight-board are exactly
$$
       \{x,x+h\}\times\{y,y+h\},\qquad 0\ne h\in\mathbb F_2^3.    \tag{3}
$$
Equality of a colour on one diagonal forces this equation by the first label $x+y$. The resulting list has $8^2\cdot7/4=112$ rectangles, exactly the full witness count. The same proof applies to any star colouring with full colour whose normalized Latin operation is elementary abelian addition. By [star prices §4](star-prices.md) and [star factorization §5](star-factorization.md) this includes all extremal colourings at orders four and eight. Indeed associativity, the common diagonal and the unit imply an elementary abelian group. At eight the two normalized outputs are carried respectively to the signs $(-1)^{\alpha(x)\cdot d}$ and $(-1)^{x\cdot\alpha(d)}$ by the [transport check](code/check_codex_star_orbits.py). The distinction matters for the colours even though the witness systems agree.

The [finite checker](code/check_codex_star_marks.cpp) searches for deletions hitting every witness, starting at the degree lower bound $n^2/4$. Choose an unhit edge. Branch on deleting each available vertex in it, excluding the previous choices for this edge. Thus each minimal solution has one path. For each vertex $v$ let $g(v)$ be its count of unhit edges. Prune when the largest available gains for the remaining budget do not sum to the number of unhit edges or more. Also charge each unhit edge the reciprocal of the largest gain among its available vertices, rejecting immediately if there is none. One future deletion can pay at most one unit under this assignment, so the sum cannot exceed the remaining budget. The denominators divide 420. At order eight the deletion budgets 16 through 21 all fail. Budget 22 succeeds. The exhaustive mode (one extra argument) visits 1521644 nodes for this last budget. A second extra argument checks the transposed signs separately and skips the order-sixteen coupling.

## 3. Coupling four quadrants at sixteen

In (4) of [star factorization](star-factorization.md) split both inputs by their last bit into four quadrants in row-major order. Each gives the eight-board of §2 up to relabelling. On the two off-diagonal quadrants use $x\mapsto p\alpha(x)$ on both sides, where $p=(0,1,2,3,6,7,4,5)$ is binary linear in image-list notation. The equality
$$
              \alpha(pv)\cdot p w=\alpha^{-1}(v)\cdot w
$$
holds for all binary three-vectors by the list. Thus the cross label difference $w=\alpha(x)+\alpha(y)$ becomes $pw$ and the bit $x\cdot w$ is preserved. The zero-difference bit is constant within the quadrant. Within a diagonal quadrant all nonzero bits have the same possible global toggle.

A witness outside the four quadrants uses exactly one cell in each. Indeed a repeated colour fixes whether the two endpoint halves agree, and the two rows change halves exactly when the two columns do. There are $960-4\cdot112=512$ such witnesses.

For any two quadrants with 42 marks each, use every cross witness whose two cells there are marked to forbid the remaining pair. These pairs give a bipartite graph on the cells in the other two quadrants. Its every matching charges at least its size in deletions. The exhaustive checker verifies the following lower bounds on matching size for all $1024^2$ choices per line of the table.

| quadrants fixed | guaranteed matching |
|---|---:|
| 0,1 | 60 |
| 0,2 | 60 |
| 0,3 | 62 |
| 1,2 | 59 |
| 1,3 | 60 |
| 2,3 | 60 |

The two masks of allowed edges can be intersected directly since no pair belongs to two witnesses. For each choice the checker validates the actual matching by incidence and distinctness. It can stop augmenting at the smallest size already seen. Thus with two maximizing quadrants the overall count is at most $84+128-59=153$. With at most one it is at most $42+3\cdot41=165$. Consequently
$$
              \boxed{|A|\le165\quad\text{if }N(A)=0}             \tag{4}
$$
on the sixteen-board and, by [star prices §4](star-prices.md), on any 31-colour star colouring of $K_{16,16}$. Optimality of 165 is not asserted. This is a fixed-host statement. In particular none of the complete star colourings on their own supplies dense witness-free systems for BES.
