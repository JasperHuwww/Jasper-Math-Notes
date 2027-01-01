# Three names per column suffice to isolate cycles

[PROOF, provisional hand proof] We strengthen [tag columns](tag-columns.md) from forests for two names to at most one cycle per component for three names. We count cycles in the incidence graph, so a point on three records does not by itself create a cycle. The bound on component size will be logarithmic as well. This works over **every** partial Latin table. The order ratio is a sufficiently large constant.

## 1. Statement

Fix $b\ge1$ and write $R=3+b$. Append $b$ names per entry from separate parts of size $J=\lceil C_R n\rceil$. One can keep all the conclusions of [tag columns §1](tag-columns.md), with this choice of $J$, and simultaneously the following. Choose **any** of the added columns and any three of its names. Form the bipartite graph of the retained records and the points they use outside this column, with edges given by membership. Each connected component contains at most one simple cycle. Equivalently, writing $a$ for the number of records of any connected nonempty component, the number of points it uses outside this column is either $(R-2)a+1$ or $(R-2)a$. A cyclic component must use all three chosen names. One may require $O_R(\log(2n))$ records in every such component.

In particular, for a single added tag each three-name restriction of the original table is a union of loose trees and components with a unique loose cycle. The latter have trees attached to the cycle, possibly at its intersection points. If the original three axes have size $n$, there cannot be a general guarantee of forests also for three names. For instance, any three original entries intersecting pairwise at three distinct points must have three distinct tags, and already form a cycle.

## 2. Cores and their placements

The variables for [tag resampling](tag-resampling.md) are the independent uniform vectors of $b$ names, one per original entry. We may pad the number of variables to $n^2$ with unused ones. Use independent permutations of the palettes acting on the values of every vector at once. All events are invariant under these permutations.

For a fixed added column $i$, consider an abstract connected bipartite graph of record nodes and meeting nodes, with minimum degree two. Each meeting node has a coordinate other than $i$, distinct at a record from its other meeting coordinates. No two records meet twice. Use two kinds of graph, with $k$ record nodes.

* A cycle, with exactly two classes of records alternating along it.
* A connected graph of circuit rank two (edges minus vertices plus one), with a partition into exactly three nonempty classes of records.

At any meeting the incident records must belong to distinct classes. The sum of degrees minus two over all vertices is zero or two respectively. Thus at rank two there is one vertex of degree four or two of degree three. There are at most $A_R^k$ rooted specifications for a constant $A_R$. Indeed there are at most $k+1$ meeting vertices since each contributes at least one to the deficit below. One may specify a rooted ordered spanning tree, add at most two chords with specified ends, and then choose the coordinates and the partition. Use a single labelling of the abstract positions for each specification, not all permutations. The root is a record.

For any set $U$ of records of such a graph let
$$
              D(U)=\sum_{\rm meetings\ a}(|N(a)\cap U|-1)_+ .
$$
For the whole graph $D=k+t-2$, where $t=2,3$ respectively. In particular $k\ge t+1$. The record graph is simple as to pair meetings, and for $t=2$ alternating requires $k\ge4$. For each injective assignment of original entries to record positions, impose as a bad event the specified meetings and the specified exact partition by $i$-name. Require distinct points for distinct specified meetings, and linearity within the support. No restriction is needed on incidental further single meetings.

Here is the weighted count for this event with some records already pinned, **including all their new coordinates**. If $h\ge1$ records have been fixed with $c$ classes of names among them, put $u=k-h$. Sum the conditional probabilities over placements of the remaining entries. The result is at most
$$
                     n^{u-(t-c)} J^{-(u-(t-c))}.                  \tag{2}
$$
This is asserted for compatible pins, with incompatible ones contributing zero. In particular $u\ge t-c$. The probability factor on $J$ is supplied by the $i$-names, once per free record except the first of each class not yet represented. Meetings impose conditions only on the other axes.

To prove the remaining factor on $n$, peel free records, counting on reinsertion in the reverse order. A removal with $d$ meetings still having another incident record charges $d$ to the drop in $D$. Reinsertion with $d=0,1,2$ costs at most $n^{2-d}$. Two original coordinates determine an entry. Each prescribed new coordinate costs $1/J\le1/n$ independently, and a single original coordinate leaves at most $n$ choices. This gives the bound even after averaging all the coordinates of the newly inserted record, by induction with a uniform bound for each fixed earlier assignment. For $d>2$ the cost is at most one. If $H$ is the pinned set and $L$ the sum of $(d-2)_+$ on removals the exponent of $n$ is at most
$$
            2u-D(\text{all})+D(H)+L
                     =u-(t-c)+D(H)+L-(h+c-2).                     \tag{3}
$$

For a cycle $L=0$ and $D(H)\le h$ when $c=2$, while $D(H)=0$ when $c=1$. At rank two, for $c=3$ we need only exponent $u$. This follows by growing from the pinned set along a spanning tree, paying at most $n$ per new record.

For $c=2$ at rank two we need one saving. In each connected component on free records (using only meetings with no pinned incident record for adjacency), mark one boundary per incidence of a free record with a meeting already pinned. There is at least one boundary, by connectivity. If there are two or more, root a spanning tree at one boundary and pay an extra constraint at another vertex incident to a second boundary. This works also for two boundaries at the root. If there is just one, the minimum degree two forces a cycle in the free incidence graph with the boundary meeting omitted. A spanning tree together with one extra edge saves one power by completing the cycle on a record with two prescribed coordinates. In detail grow a shortest path from the boundary record to the cycle. If it reaches a meeting node first, that meeting then has its point prescribed. If it reaches a record first, that record has been placed. In either case grow round the cycle, leaving one record to close with two different coordinates. If starting with a known meeting, the first record costs at most $n$. Attach all remaining vertices by growth. Thus exponent at most $u-1$ holds.

For $c=1$ the pinned records do not meet at specified points and $D(H)=0$. Peel records with $d\le2$ whenever possible. Always $L\le2$ by the degree excess of the entire core. If $h\ge3$ the bound $L\le2$ suffices. At $h=1$ peeling cannot get stuck. There are at most two remaining branch records, and any one needing three prescribed meetings needs three **different** other records. At $h=2$ getting stuck requires two degree-three records which must each meet the other and both pins at different points. Removing one reduces the other's current degree to two, since their common meeting cannot also contain a pin in this case. Thus $L\le1$. This proves (2).

## 3. Probability and moment bounds

Include also the elementary bad events of nonlinearity between two distinct records. At a fixed original entry with the whole vector pinned, other entries meeting it on an old coordinate contribute at most $3nb/J$ in total, the rest at most $n^2\binom b2/J^2$. The same bounds with both records pinned may be replaced by one per pair. For the other events, (2) at one pin gives a sum at each entry bounded after the exponential weight of [tag resampling (1)](tag-resampling.md) by
$$
            b\sum_{t=2}^3\sum_{k\ge t+1}
                   (8A_R)^k (n/J)^{k-t}.
$$
Every rooted placement may be counted by marking the specified record at the root, enlarging $A_R$ by an absolute factor if needed. These bounds give (1) there for $C_R$ large enough.

For two bounded events through the same entry, first fix a placement and the complete values on the first event. For the second event fix the positions overlapping the first and their identification with its positions. There are boundedly many choices at fixed size cutoff. Even if the two tested columns differ, the still unassigned variables are independent uniform vectors. Apply (2) with the actual pins, or the elementary pair estimate above. The sum of conditional probabilities over all such second events is bounded independently of $n$. Integrating on the first event and summing gives (2) of tag resampling. Thus we get the full comparison and simultaneous avoidance.

For the component size assertion consider a fixed rooted ordered spanning subtree of $s$ edges in the graph on records formed by meetings outside $i$. Use only trees whose records take at most three different $i$-names. Test linearity within the tree and specify an axis of meeting on each edge. At the product law sum over placements. From a fixed root there is a cost at most $n$ per child before the $i$-names, by one prescribed coordinate. The latter have probability at most $3^{s+1}J^{-(s-2)}$ after summing partitions. By [tag resampling (3)](tag-resampling.md) the probability of ever seeing any such tree is at most
$$
           b n^2(4R)^s n^s 3^{s+1}J^{-(s-2)} e^{(s+1)/4}.
$$
Take $C_R$ large and then $s$ a sufficiently large multiple of $\log(2n)$. This tends to zero, so the component bound may be included.

## 4. Reading the output

A two-name cycle outside the chosen column contains a simple alternating cycle, since no meeting contains three retained records. Now assume a three-name component has at least two cycles. Keep a spanning tree and two surplus edges, then trim leaves. This yields a connected rank-two core of minimum degree two. Its record colours must use all three names since otherwise the already excluded two-colour cycle occurs. It is an event from §2. This contradiction proves the assertion and the span formula.

If four records have all six pair meetings distinct and use some new meeting, take its column. With two pairs meeting on this column the remaining meetings supply a two-name four-cycle. With one pair the remaining five supply two cycles among three names. Both are impossible. The same argument excludes any coincidence on disjoint opposite entries of an old seven-point witness, while all original meetings already require different tags. This proves all of [tag columns §1](tag-columns.md) with the asserted order ratio.
