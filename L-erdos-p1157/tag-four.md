# Four names on a putative free sequence

[PROOF, provisional hand proof] In this note a free input has no four distinct entries spanning at most seven old points. Keep the notation of [tag triples](tag-triples.md). On a free input the same conclusions can be strengthened, at a sufficiently large fixed order ratio, as follows.

## 1. Four names

In **every** added column take any four names and form the incidence graph on the selected records and all their points outside that column. Every connected component has circuit rank at most two. The component size bound on records is again $O_R(\log(2n))$. These conditions are simultaneous with every two-name forest, every three-name bound and the uniform comparison on the whole input, on all axes. Equivalently a connected set of $k$ records using $t$ distinct names there, $2\le t\le4$, has at least
$$
                         (R-2)k+3-t                              \tag{1}
$$
points outside that column. For a single record the span is $R-1$.

For the proof use all the events of tag triples. In addition forbid cores of circuit rank three and minimum degree two, with the same incidence convention. Here $t=4$ and the records use exactly four classes. Require that every two or three of these classes obey the earlier bounds on the **specified** meetings. We need only $k\ge5$. Indeed $k=4$ at rank three would require six distinct pair meetings. These are impossible by [tag triples §4](tag-triples.md) and freeness. If in the final assignment the bound fails, trim a spanning tree plus three extra edges as before. All four classes are necessary by the earlier conditions. Hence a forbidden event occurs.

The rooted specifications again have at most exponential growth, now using three chords. The weights through one variable and all the second moments follow exactly as in tag triples once we prove the following. After fixing $h\ge1$ pins with all their names and $c$ of the four classes, put $u=k-h$. Summing over assignments of original entries to remaining positions, the probability of the event conditional on the pins costs at most
$$
                      (n/J)^{u-(4-c)}.                            \tag{2}
$$
There is a factor $J^{-(u-(4-c))}$ for the tested names, so we count the placements weighted by the requirements on other columns. For the component size use the spanning subtree estimate there, replacing $3^{s+1}J^{-(s-2)}$ by $4^{s+1}J^{-(s-3)}$.

## 2. Peeling with new-coordinate costs

Let $H$ be the pinned set and $D$ the deficit counted on the specified meetings only. At a deletion call a meeting live if it has another record still present. Delete unpinned records with at most two **original** live meetings for as long as possible. If there are $d$ live meetings altogether, reinsertion costs at most $n^{2-d}$. The bound for original constraints is the elementary partial Latin count. Each additional live meeting uses a distinct other new column and costs $1/J\le1/n$. This is an upper bound uniform in previous values, and can be less than one.

Let $B$ be the unpeeled free records, $v=|B|$. Every one has all three original coordinates on live meetings. The whole incidence core has degree excess four, so $v\le4$. Let $\ell$ be the number of specified original meeting points incident to $B$ and not prescribed by $H$ in this remainder. These points each involve at least two records of $B$. The number of original meetings counted with deficit in $H\cup B$ beyond those in $H$ is exactly $3v-\ell$. In particular
$$
                   D(H)+3v-\ell\le D(H\cup B)\le h+v+2.             \tag{3}
$$
The last inequality follows by circuit rank at most three in the restriction and at least one component. Unused meeting nodes can be discarded.

Let $g$ be a number of initially guessed point values sufficient to complete the $\ell$ points by using two known positions in an original entry to determine its third. All other original positions in $B$ are pinned. The number of placements of $B$ is at most $n^g$. Their other new meetings have the independent probability factors $J^{-1}$ per unit of the new deficit outside $H$, including those entirely inside $B$. Thus relative to the formal exponent $2v-(D(H\cup B)-D(H))$ the loss is at most
$$
                                L=v-\ell+g .
$$
For $B$ empty use $g=L=0$. Since $D(\text{all})=k+2$, the analogue of [tag triples (3)](tag-triples.md) proves (2) provided
$$
                            D(H)+L\le h+c-2 .                     \tag{4}
$$
By (3) the left side is always at most $h+2-v+g$.

## 3. The four remaining records

For $v\le2$ use $g=0$. At $v=3$ a meeting of all three precludes any other shared point on those three entries. Otherwise the unknown meetings are edges of a simple graph on the three records. Use $g=0$ unless it is a triangle, in which case $g=1$ suffices. Indeed one can solve a forest by successively using a record with just one unknown incident edge.

At $v=4$ all four branch units are on the four records. Every meeting node has degree two. Thus the $\ell$ unknown points give a simple graph on the four records. There are at most four edges by freeness of the original table. Any such simple graph is a forest after removing at most one edge. Hence $g\le1$. This argument uses the original three positions, even if some of the specified meetings of the whole graph are on new columns.

We verify (4).

* For $c=4$, or $c=3$ with $v\ge1$, use $h+2-v+g$. For $c=3$ with $v=0$ use $D(H)\le h$ from the three-name condition.
* For $c=2$ and $v\ge2$ again use $h+2-v+g$. If $v\le1$ use $D(H)\le h-1$ by the two-name forest, and $L\le1$.
* For $c=1$, $D(H)=0$. At $v=4$ or at $v=3$ with $g=0$ use $h+2-v+g$. For $v=3$ with $g=1$ we have $\ell=3$ and $L=1$. If $h=1$, each triangle record meets the same pin on its remaining old coordinate, giving six pair meetings in the original table, impossible. Hence $h\ge2$ suffices.
* Still at $c=1$, when $v=1$ at least three different pins are needed. When $v=2$ each of the two records needs at least two pins. If $h=2$, the two records must also share a point not prescribed by the pins, giving $\ell=1$ and $L=1$. For $h\ge3$ the bound $L\le2$ suffices. The case $v=0$ is immediate.

This proves (2) and the result by [tag resampling](tag-resampling.md). The degree-excess and weighted placement arguments concern only the specified intersection graph. Additional unspecified meetings need not be charged.

## 4. Which implication is missing

The bound two is compatible with a genuine seven-point witness on four different names. Its five old pair meetings already give circuit rank two. For a single added column an equivalent BES problem is to force such a pair of cycles on **four records** in the three original parts, among dense linear four-partite systems with four-record span at least eleven, the two-, three- and four-name bounds, the component bound, and the prescribed comparisons from tag triples. In one direction extend any putative free sequence by this result. In the other direction the eleven-point bound forbids Pasches on the original parts and forces all four names on a seven-point witness to be different. The inequalities in this note are upper bounds. They provide no mechanism to shorten a general rank-two component.

## 5. Removing the freeness hypothesis

The proof actually works on **every** partial Latin table with one explicit exception in the conclusion. For each four-name component of circuit rank at least three, its circuit rank is exactly three and its core after pruning leaves is one of the original Pasches. In particular for every Pasch-free input all conclusions of §1 hold, even when it contains many seven-point witnesses.

To see this, still forbid only the rank-three cores on $k\ge5$ records. The weighted estimate (2) needs two clarifications.

* If $v=3$, $g=1$ and $h=1$, the four records form a $K_4$ of distinct original meetings. This already has rank three. A connected graph of minimum degree two cannot contain a proper connected subgraph of its full circuit rank. Contracting that subgraph would give a nontrivial tree whose leaves away from the contracted vertex have degree one. So $k\ge5$ rules out the case.
* At $v=4$ the graph of unknown meetings may have five edges. Six would already give the same forbidden proper subgraph. At five use $g=2$, hence $L=1$. The old graph is $K_4$ minus an edge. In every proper three-edge-colouring the two endpoints of the missing edge have **the same unused axis**. For instance the other two vertices meet on one axis, and the two edges reaching either missing endpoint must use the other two axes. The two remaining meetings must be on that common unused axis and are distinct points since all meeting nodes have degree two. They cannot both reach the same pin. Hence $h\ge2$ in this case. For $c=1$ this suffices. For $c\ge2$, (3) gives $D(H)\le h-1$ since $3v-\ell=7$, proving (4) as well.

This explains the negative control in [the pinned exponent check](code/check_codex_tag_cores.py). The five-record graph obtained by attaching one pin to the missing endpoints loses a power in a count using just pair uniqueness. It does not admit the three original axes.

To read the resulting restrictions, in a connected four-name incidence graph take a spanning tree and any three non-tree edges. The trimmed graph is a rank-three core. Since all cores of that rank on five or more records have been excluded, it must have four records with all six pair meetings. By [tag triples §4](tag-triples.md) all come from an original Pasch. If there were a fourth non-tree edge, replace one of the three with it. Both cores contain the fundamental cycle of either retained non-tree edge. Thus they share at least three records. Two original entries meeting in a Pasch determine the other two by the partial Latin condition, so the cores are identical. This is impossible since the replaced non-tree edge belongs only to the first core. Thus the rank is three as claimed.

## 6. One complex component per set of four names

One may impose an additional condition throughout §5. In each restriction to four names, **at most one component has circuit rank at least two**. This implies that the unordered set of the four names gives an injective code for every original witness in each added column.

Indeed add the events of two disjoint rank-two cores on the same four names, a core in each of two disjoint record sets with disjoint meeting points. Require four distinct names occurring on each core, an exact partition on the union, and the same within-support linearity and incidence requirements. Any component of rank at least two supplies a connected rank-two core by trimming, and each such core needs four names by the three-name conclusion. The number of rooted specifications remains at most exponential by the two tree descriptions. The total number of records $k$ is at least eight.

With $h,c,u$ as in (2), we need exponent at most $u-(4-c)$ before paying $J^{-(u-(4-c))}$. A single unpinned rank-two core on $a$ records has placement cost at most $n^{a-1}$, by $n^2$ choices for the first entry and the $c=1$ peeling bound of [tag triples §2](tag-triples.md) on the rest. For a pinned rank-two core the same placement proof saves at least two powers relative to the number of unpinned records if the pins all have one name, and at least one whenever a free record remains. The latter is the boundary-or-cycle growth argument there, independent of the number of classes. If no free record remains, all four names have been pinned. Extra agreements of column $i$ between the cores are charged jointly by the $J$ factor. Other crossings between the placements can simply be ignored for the upper bound.

Thus if $c=1$ one pinned core saves two and the other saves at least one. For $2\le c<4$ both save at least one. For $c=4$ no saving is needed. This proves (2) for the extra list and the same resampling argument applies.

Every old witness uses four distinct names. In a component of rank two a connected subgraph of rank two and minimum degree two must be its entire core, by the contraction argument in §5. A seven-point witness supplies exactly such a core. In a rank-three component any old witness is contained in the Pasch core since the trees supply no cycle and no part of a minimum-degree-two subgraph. There is only one possible witness on those four records. This proves the claimed injection. In particular each four-set of names gives a direct test. Locate the unique component of rank at least two, if any, trim leaves, and count one exactly if the core consists of four records and all its meetings are on the three original axes. The sum of these indicators equals the actual unordered witness count, without a multiplicity factor or an asymptotic error.
