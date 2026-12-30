# Small complete Latin tables with odd matched rectangles

[PROOF with finite computation, provisional] The sign convention is [checker lift §1](../checker-lift.md). One may assign unrelated signs to the three projections. All claims about impossibility here require **full** tables. For a growing near-full table see [odd row sums](odd-row-sums.md).

## 1. Result

Among positive orders below 24, a full Latin table with all three odd signings exists exactly at orders
$$
                              1,\ 2,\ 4,\ 8.
$$
Every such table in this range is an elementary abelian two-group table up to independent relabellings of rows, columns and symbols. Order 16 admits any specified two signings simultaneously on a suitable full table, yet no full table admits all three. Thus one cannot infer the third simply from two, even at full density.

At order 16 in a full table admitting $XY$ and either other signing, take the cycles of pairs of symbols. Of the 120 unordered distinct pairs, 64 have eight transpositions and 56 have lengths $2,2,6,6$. This realizes equality in the threshold $1/4$ of [odd row sums §5](odd-row-sums.md) for individual pairs, with two signings. It gives no asymptotic realization.

## 2. Reductions by hand

A single signing $F$ makes the rows orthogonal by [odd row sums §2](odd-row-sums.md). Thus the order $m>2$ must be a multiple of four. Indeed normalize a row to all ones by column signs, then two other rows split into the four ordered sign pairs equally often. Orders one and two work directly, by vacuity and by choosing an odd sign product respectively.

Take two signings including $F$ on $XY$. At every pair of symbols all lengths are even, have the same 2-adic valuation and satisfy
$$
                   d\le\frac{\pi}{2\arcsin(1/\sqrt m)}
                          \le\frac{\pi\sqrt m}2
$$
by [odd cycles §§1–4](odd-cycles.md). Each length occurs an even number of times by [odd row sums §6](odd-row-sums.md). At $m=12$ the only possibilities are lengths two or four, and the latter alone would have odd multiplicity. At $m=20$ the bound allows two, four and six. The all-four option fails again. If six occurs it occurs twice, leaving eight rows on transpositions, violating the $1/4$ bound in [odd row sums (2)](odd-row-sums.md) with $p=3$, $B=2$ and no error. Thus at both these orders every pair would consist of transpositions only.

In that situation normalize one symbol matching to the identity. All other matchings are involutions and they commute pairwise since their relative permutations are involutions. The generated group is elementary abelian and acts transitively by the Latin property. An element fixing one input fixes the entire orbit by commutativity, so the action is regular. There are exactly $m$ group elements and the matchings give the whole group. This proves the claimed description whenever all pairs have only transpositions, and excludes orders 12 and 20.

## 3. Generating every necessary sign matrix

For the remaining orders choose one matching as the identity. Multiply columns by signs to make the diagonal positive. Its matched rectangle test says $F_{ij}=-F_{ji}$ off the diagonal. Switch corresponding rows and columns simultaneously so row 0 is positive. None of these operations changes any rectangle product. The signs on the $m-1$ remaining indices define a tournament by $i\to j$ for $F_{ij}=+1$, $i\ne j$. Each vertex has $n=m/2-1$ outneighbours, and each two distinct vertices have $k=(n-1)/2$ common outneighbours. Indeed the count of common positive entries of two noninitial rows is $m/4$, with exactly one coming from the two diagonal positions and none from column zero.

Distinguish a vertex, say 1, with outneighbours $A$ and inneighbours $B$. Each set has size $n=2k+1$ and induces a regular tournament of outdegree $k$. For $A$ this follows by counting common outneighbours with 1. For $B$ it follows by reversing the tournament, which is also doubly regular by the degree counts. Use $A,B$ also for their zero-one adjacency matrices with zero diagonals, and let $M$ be the indicator of arrows from $A$ into $B$. All row and column sums of $M$ equal $k+1$. The conditions used to generate the possibilities are
$$
  (AA^\top+MM^\top)_{ij}=k\quad (i\ne j),\qquad
                         MB^\top=AM.                              \tag{1}
$$
The second follows from the count of common outneighbours of one vertex on each side, namely $A(J-M)+MB^\top=kJ$, where $J$ is the all-one matrix.

The [enumerator](check_odd_full.py) generates $A$ by successive outneighbour sets keeping all row sums, retaining one representative per simultaneous permutation. It generates $M$ by rows satisfying the first part of (1) with earlier rows. Columns of $M$ may be taken in decreasing lexicographic order by a permutation of $B$. Within a class of equal prefixes the new row must place its ones first. Finally generate the rows of $B$ as $k$-subsets satisfying the second part of (1), with tournament consistency against all earlier choices. Recheck skew symmetry and orthogonality of every resulting $F$. Thus an actual solution cannot be lost. There is no need to identify duplicate forms under other equivalences.

## 4. Covering the positions and testing the other two orientations

For each remaining matching $p$ enumerate all derangements satisfying
$$
           F_{i,p(i)}F_{j,p(j)}F_{i,p(j)}F_{j,p(i)}=-1
                                \quad(i\ne j).
$$
Together with the identity they must partition the positions. Order the matchings by their value at 0. The first checker builds each permutation in row order, checks constraints with previous rows and partitions by adding successive matchings in that order. For the other two tests build the lists $s\mapsto M_s^{-1}y$ at each $y$ and $s\mapsto M_s x$ at each $x$. Generate one binary equation per matched rectangle and eliminate over $\mathbb F_2$ with right side one. Testing the conjunction needs only the tables having even relative lengths, since any second signing requires this.

The [second checker](check_odd_orientations.py) shares the sign matrix generation of §3, but enumerates matchings by choosing a row of least remaining domain and tests partition by exact cover of the first free position. It solves the extra signings separately by a different reduction. For $XZ$, gauge the bits on the identity symbol to zero by row switches. On symbol $s\ne0$ the equations against the identity then force alternation around each cycle of $M_s$. Odd length is impossible, and an even cycle leaves exactly one free bit. Write $g_s(x)$ for the resulting affine forms. For each earlier $t\ne0$ and $x$, set $z=M_t^{-1}M_s x$. The remaining test is
$$
                  g_s(x)+g_s(z)+g_t(x)+g_t(z)=1.
$$
It is precisely the test at the common column. Eliminate on these free bits. For $YZ$ use the inverse permutations. Failure on a prefix remains failure on every extension. This solver uses the lowest variable as pivot. For every cover passing either test it also checks both answers by the direct highest-variable elimination.

## 5. Reproducible counts

The columns below count the output of the loops, **with multiplicity under the listed normalizations**, not isomorphism classes. The two checkers return the same total cover and joint counts. The two separate test counts use the second checker.

| $m$ | $A$ representatives | $M$ choices across $A$ | verified $F$ | covers with $XY$ | also $XZ$ | also $YZ$ | all three |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 8 | 1 | 1 | 1 | 30 | 16 | 16 | 2 |
| 12 | 1 | 1 | 1 | 24 | 0 | 0 | 0 |
| 16 | 3 | 32 | 18 | 90720 | 72 | 72 | 0 |

At order 8 the two covers with all pairs consisting of transpositions are precisely the two passing all three tests. The other 28 have 16 or 4 such pairs, in groups of 14 each. At order 16 every verified $F$ has 99 compatible derangements. Their profiles against the identity are 29 with eight transpositions, 28 with lengths $2,2,6,6$ and 42 with four cycles of length four. All 144 covers passing one of the two extra tests have the same profile across **all** symbol pairs as given in §1. The checks are finite Python computations, without formal certification. No restriction on arbitrary large complete orders is inferred from this finite classification.
