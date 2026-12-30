# Repeated projection lifts with distinct cells

[PROOF, provisional hand proof with a finite certificate, 2026-12-29] This continues [triangle splitting](triangle-splitting.md). The labels on the original list may be arbitrary. The numerical results below have not been compared for priority.

## 1. Counts

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$. Start with any list of at least $\delta n^3$ ordered genuine triangles
$$
                 (x,s,a),\quad (c,s,y),\quad (x,z,y),\qquad x\ne c .
                                                               \tag{1}
$$
This is (4) of [five crosses](five-crosses.md) up to the names and order of the roles. Write $\nu=\mathcal N_E/n^5$ as in [ordinary scarcity](ordinary-scarcity.md), including repeated vertices. For each row of the table and each integer $j$ in the indicated range there are $\Omega_\delta(n^d)$ **sets** of $j$ distinct cells using at most $j+d$ vertices. Every cell belongs to a triangle from the given list, possibly using cells outside that set.

| $d$ | Range of $j$ | Extended range if $\nu=o(1)$ |
|---|---|---|
| 4 | 4 through 9 | same |
| 5 | 6 through 30 | same |
| 6 | 8 through 106 | 8 through 129 |
| 7 | 10 through 378 | 10 through 433 |

For the extended $d=6$, $j=129$ result all the witnessing triangles are inside the set. There are also full families realising each of the prescribed recursive diagrams below. Only distinctness of the specified cells is asserted. Vertices of the same type may coalesce. This is different from the injectivity result of [triangle splitting §1](triangle-splitting.md).

At any fixed positive density we can take all genuine triangles by [oriented stars §1](oriented-stars.md) at two arms, or just by graph triangle removal on the three projections, since the real cells give edge-disjoint triangles. For the latter argument subtract the $O(n^2)$ real triangles. A fixed positive-density mark of $E$ can serve as the entire host. The extra assumption on $\nu$ follows in the regime $N(E)=O(n^2)$ by the local metric argument in [ordinary scarcity §1](ordinary-scarcity.md). Neither the general dense case nor the extended range assumes the half-density identities.

## 2. A lift and separation by closure

A diagram is an ordered list of typed triples. An assignment takes every triple into $E$. Use any specified family of distinct assignments. For a set $U$ of vertices let $\operatorname{cl}(U)$ denote its closure under completing a cell from two known coordinates. Values on this closure are unique given $U$.

Suppose that the current family has size at least $c n^k$ and that $T=(v_0,\dots,v_k)$ are terminals, any $k$ of which generate the entire diagram by closure. Specify some old cells as distinguished, with different images in every assignment. First colour $E$ randomly with as many colours as distinguished cells and retain the assignments having one prescribed different colour at each of them. A deterministic colouring retains a fixed positive fraction by averaging.

Take one part for each terminal, making separate copies of the same vertex domain if necessary. Put the projection of the retained family on each face omitting one position. The $k$-uniform partite removal lemma used in [five crosses §1](five-crosses.md) gives $\Omega(n^{k+1})$ tuples in all these projections. Indeed every projection is injective on the original assignments. The resulting copies of the simplex from the original family are face-disjoint, so deleting $o(n^k)$ positions on each face cannot destroy them. Constants in this argument are only used a fixed number of times.

For each tuple, take the unique old assignment witnessing each face. This is the new diagram with one old copy per omitted index. Corresponding vertices in copies $i,j$ which lie in
$$
                   K_{ij}=\operatorname{cl}(T\setminus\{v_i,v_j\})
$$
are identified, including all transitive consequences. All cells in all copies are kept, with exact duplicates merged. There are $k+1$ new input vertices, the terminal values in copies which did not omit them. They determine the new diagram by closure. All earlier list restrictions hold within each copy.

Copies of different distinguished parents cannot have coincident images since their colours differ. For a given distinguished parent $e$ and two omitted indices $i,j$ we use the following tests.

* If $e\subset K_{ij}$ then the copies coincide and count only once.
* If $\operatorname{cl}(K_{ij}\cup e)$ is the whole old diagram, a coincidence forces the two old assignments to be identical. Their union reads all $k+1$ terminal values, hence only $n^k$ new tuples can have this coincidence.
* Two more tests are in §3. Unresolved pairs may be left out.

For each parent choose a largest subset of indices all of whose pairs pass a separation test. After deleting negligible exceptions, the sum of these sizes is a lower bound for the number of different cells. One may continue with just this list as the new distinguished list, keeping the other cells available for closure. A mark on the earlier triangle family need not be a product of marks on its three cells.

## 3. Short cycles at a coincidence

Let an ordered cycle have distinct internal vertices $u_1,\dots,u_l$, $l\ge3$, with a cell on each consecutive pair, including the last and first. Its ordered boundary consists of the third vertices of these $l$ cells. For the count let $m(\lambda)$ be the number of choices of internal values giving ordered boundary values $\lambda$. Drop all further constraints, even injectivity. Then
$$
 \sum_\lambda m(\lambda)^2\ \le\ n^{l+1}
 \begin{cases}
     \sqrt{\nu}, &l=3,\\
     \nu,&l\ge4 .
 \end{cases}                                                     \tag{2}
$$
Indeed use the paired incidence matrices $L_i$ of [mixed four-table tests §1](mixed-four-tables.md) in the order of the cycle. Their product has trace equal to the sum on the left. The operator norm of each is at most $n$, its squared Frobenius norm is at most $n^3$, and its fourth Schatten power is $\mathcal N_E$ in each orientation by permuting the cube axes. Thus $\|L_iL_{i+1}\|_F^2\le\mathcal N_E$ by Frobenius Cauchy. Pair a two-factor product against the remaining product. At length at least four use another two-factor product in the remaining part, bounding the other $l-4$ factors by operator norms. This proves (2).

**Test on one old copy.** Put $V=\operatorname{cl}(K_{ij}\cup e)$. Find a cycle with boundary in $V$ and at most $k-l$ vertices $J\subseteq V$ which together with the internal vertices of the cycle generate the old diagram. Partition old assignments by their values on $V$. If two face assignments agree on $e$ they are in the same class. The number of new tuples is bounded by the sum of the squares of the class sizes, since the two face assignments recover the new tuple. The boundary and $J$ are constant in each class. Coarsening the partition to their values only increases the sum of squares. At fixed boundary and $J$ there are at most $m(\lambda)$ assignments. Thus by (2) the cost is at most $n^{k+1}\sqrt{\nu}$ at length three and $n^{k+1}\nu$ otherwise.

**Test on two copies.** Glue two copies of the old diagram on $V$, keeping all other vertices separate. Suppose a cycle of length four and at most $k-3$ more vertices $J$ generate the whole glued diagram. Suppose further that its four boundary vertices and $J$ are generated by at most $k$ vertices. At each boundary let $b(\lambda)$ count the different possible values of $J$. Then $\sum b\le n^k$ and $\max b\le n^{k-3}$. By (2) the count of glued assignments is at most
$$
                   \sum_\lambda m(\lambda)b(\lambda)
                      \le (\nu n^5 n^k n^{k-3})^{1/2}
                      = n^{k+1}\sqrt{\nu}.                      \tag{3}
$$
Extra coincidences, including those between other vertices of these copies, are harmless. These tests use no regularity of the assignment family after the colouring.

## 4. Fixed choices for the computation

The [checker](code/check_codex_circuit_lifts.py) uses the following convention. Start with the four terminal values $x,a,y,c$ of (1). All but one determine the missing one. For the lifted tuple give these inputs the names $0,1,2,3$ in order. Complete $0,1$ to 4, and $3,2$ to 5. The four missing terminal values of the witnesses are respectively $6,7,8,9$. The first two cells of (1) now have three copies apiece, and the chord $(x,z,y)$ also has three. In order, the table is
$$
\begin{gathered}
 (0,4,1), (3,5,2), (6,5,1), (0,5,7), (3,4,8),\\
 (9,4,2), (6,10,2), (0,11,2), (0,12,8).
\end{gathered}
$$
Within a single parent the three copies have different images off the old diagonal. For instance the chord has the pairs of inputs $(6,2),(0,2),(0,8)$, with $6=0$ or $8=2$ implying $4=5$. The event that the *values* of 4 and 5 agree costs $O(n^3)$ choices of inputs by Latin uniqueness. The colours separate different parents.

For each further lift identify copied vertices as in §2. Number the classes from zero in lexicographic order of (old vertex, smallest omitted index in the class), and sort the different triples lexicographically in $X,Y,Z$ order. Start from the nine cells in the displayed order. The terminals at each lift are as follows.

| Old dimension | General | Under $\nu=o(1)$ |
|---|---|---|
| 4 | $1,3,5,7,8$ | same |
| 5 | $2,3,12,16,19,34$ | $2,3,12,16,18,32$ |
| 6 | $2,5,6,54,55,65,145$ | $1,2,30,38,50,66,107$ |

For a tie between largest separated subsets take the lexicographically last increasing tuple. The additional tests of §3 are used only in the second row in the right column. The finite counts are

| New dimension | Formal cells | Distinguished cells | Merged pairs | Diagonal tests | Other pairs |
|---|---:|---:|---:|---:|---:|
| 5 | 30 | 30 | 19 | 71 | 0 |
| 6, general | 141 | 106 | 53 | 340 | 57 |
| 7, general | 741 | 378 | 285 | 1584 | 357 |
| 6, extra tests | 129 | 129 | 67 | 350 | 33 |
| 7, following extra tests | 767 | 433 | 208 | 1547 | 954 |

Pair counts are only for distinguished parents. In the 129-cell row the 33 additional tests consist of 9, 19, 3 cycles of lengths 3, 4, 5 and two uses of (3). Thus the loss attributable to these 33 tests is at most $(11\sqrt\nu+22\nu)n^6$. In particular a sufficiently small fixed upper bound on $\nu$ depending only on the original list density also suffices.

Here are the two certificates for (3). Number the old cells and vertices starting at zero. In the second copy retain the names on $V$ and renumber its other vertices from 35 in increasing order.

| $(i,j)$ | Old cell index | Cycle in order | $J$ | Boundary vertex generated from the other three and $J$ |
|---|---:|---|---|---:|
| $(1,3)$ | 4 | $1,9,35,12$ | $0,5$ | 3 |
| $(1,4)$ | 11 | $4,11,16,43$ | $1,2$ | 7 |

The checker verifies both closure requirements. None of the numerical assertions on the number of cells uses estimates on finite removal constants.

## 5. Passing to sets

After the last lift start with the $d$ inputs. Order the formal cells so that each has at least two of its vertices available when used. When a cell is used, make all its vertices available. This is possible by closure. First use the two faces missing positions 0 and 1, respectively, in each one generating the missing terminal by at most $d-2$ old cells. The checker verifies the short derivations, and for (1) each takes two cells. Each derivation must use all $d-1$ of its available terminals. Otherwise two omissions would allow recovery of one missing terminal from the common inputs, impossible for an old family of positive density in units of $n^{d-1}$. In the first lift this also follows from (1) directly. Thus by the end of these two derivations, every input occurs in a cell already used.

Keep just the first $j$ **different actual** cells in that order. A skipped duplicate brings no new actual vertex. Thus at most $d+j$ vertices occur. For $j\ge 2(d-2)$ the selected cells contain all the inputs, so any resulting unordered set comes from at most $(3j)^d$ input tuples. This proves §1. It also permits further restrictions inherited from the starting family, for instance the three missing outer pairs at every leaf of the full construction when these are present in the starting hypotheses.

The argument gives rising numbers of cells at surplus four through seven. It does not decrease the surplus to three for four cells. In particular it does not assert the Brown–Erdős–Sós $(7,4)$ conjecture.

[The tree obstruction](tree-obstruction.md) explains why the full lifts just used preserve the exclusion of four cells on seven vertices at the level of formal diagrams. [Diagonal spread](diagonal-spread.md) covers some additional agreements on the original assignments that need not come from closure.
