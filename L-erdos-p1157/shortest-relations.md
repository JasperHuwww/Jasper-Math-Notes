# The shortest group collision is a split cube

[PROOF, provisional hand proof] This is a finite statement about partial Latin tables. It does not use a density bound, a counting input, or any finite-group approximation.

## 1. Length and the conclusion

Use disjoint letters for the three vertex sets and the free group on these letters. Use the cyclic relator $xyz$ for a triple, allowing its inverse. Define $\ell$ as the minimum number of conjugated relators in a product equal in the free group to $v(v')^{-1}$ for two distinct vertices of the same part, minimized also over the part. Set $\ell=\infty$ when no such product exists. The convention for $xy=z$ is obtained by inverting all letters in the third part.

* Always $\ell\ge8$, and $\ell$ is even when finite.
* In a free table, a specified unordered pair in a specified part has length eight if and only if it occurs as the two ends of an injective [eight-entry diagram](eight-relators.md) in that cyclic orientation. In fact every eight-term expression has those eight actual entries, up to ordering of the occurrences.
* If $\ell>8$, then $\ell\ge12$. This last assertion concerns the minimum over **all** pairs and axes.

The eight-entry diagram itself is free, even without the tables of [the reduction](rigid-free-tables.md). Its intersection graph has maximum degree three, contains no triangle and no four vertices inducing five edges. Four entries would need at least five pair intersections to have span at most seven. Thus eight is attained on a free table. It follows that $1/8$ is the sharp metric accuracy for ruling out the diagram by one-separated group labels alone when the two ends are separated. For the boundary take the truncated word norm on the free group described in §5.

## 2. A planar pairing

Given such an expression, write its product followed by its inverse target as a word freely reducing to the empty word. Draw the letters around a circle. Free cancellation gives a noncrossing pairing of inverse letters inside the circle, by joining successive cancellations. Outside it, within each consecutive block $w r w^{-1}$, match the letters of $w$ with their corresponding inverses by nested arcs and join the three letters of $r$ to one trivalent vertex in the remaining region inside these arcs. Use a bivalent vertex for the final inverse target. This is possible also for empty conjugators. Ignore circles without vertices and follow the resulting arcs between vertices. Every arc pairs inverse letters with the same name since interior and exterior pairings alternate, starting and ending with an interior pairing.

Keep the component containing the target. Suppress its bivalent vertex, joining its two edges into one **exceptional edge**. The resulting connected plane graph on the sphere is cubic, bipartite by the signs of the relators, and properly edge-colored by the three axes. Indeed the target letters have opposite signs, so the new edge joins opposite signs too. Each ordinary edge has equal names at its ends, and the exceptional edge has different names. At one vertex class the cyclic order is $X,Y,Z$ and at the other it is reversed. Each vertex reads an actual entry. If the component contained only the target its two letters would agree, impossible. Bipartiteness and regularity give equal class sizes. The full word also has equally many relators of each sign by exponent sums on any part.

For clarity, the converse holds for such drawings. Subdivide the exceptional edge by the bivalent target with letters inverse to its two neighboring occurrences. Remove disjoint open disks around all vertices on the sphere. The signed letters around the rims are boundary words in the graph with one vertex and one loop for each letter. Map a thin strip along each connecting arc transversally around its letter loop, mapping its long sides and all the remaining surface to the base point. The two boundary readings are inverse since the surface is oriented. The product of suitably based boundary loops of a sphere with holes is one, as seen by cutting along a tree connecting the rims. Thus the product of conjugates of the cell words gives the difference at the bivalent target up to inversion and conjugation, which do not change the length budget.

## 3. Short drawings

Take a smallest drawing for any collision. There are no parallel edges. A pair of vertices joined on two ordinary axes has the same physical triple by linearity. Remove the two vertices and join the two remaining stubs, retaining the exceptional mismatch if one of the removed stubs was its end. If the exceptional edge is itself one of the two parallel edges, the triples must differ on the third axis as well, by uniqueness on the common axis and that third axis. Join the remaining stubs as the new exceptional edge on the third axis. This may change the pair under consideration, which explains the global minimum. Three parallel edges in a connected graph would leave just two vertices, incompatible with two ordinary equalities and one mismatch. With exactly two parallel edges the operation is planar by smoothing along one of them after deleting the other. It preserves the cyclic orders at the other vertices, the signs and the proper edge colors. The remaining graph is connected, since every transit through the deleted pair between outside vertices uses the two stubs. This contradicts minimality.

Let $b$ be the number of trivalent vertices in this smallest drawing. At every face the colors alternate between two of the three colors, since the cyclic orders alternate. Conversely each two-color cycle gives a face, by following the side between its two colors. Each such color pair gives disjoint even cycles covering all $b$ vertices. Their lengths are at least four. Euler's formula gives
$$
                         2+b/2\ \le\ 3\lfloor b/4\rfloor .          \tag{1}
$$
This excludes $2,4,6,10$. By §2 the drawing minimum equals the word minimum. In particular any eight-relator expression uses the full component, with no possible reduction of this type. All three pairs of colors give two four-cycles each. The three involutions moving a vertex along its three colored edges therefore commute pairwise. Since the graph is connected on eight vertices, the action of the three binary flips is regular. This is precisely the three-dimensional cube with its coordinate edge coloring.

## 4. Physical injectivity in a free table

Use the exceptional axis as row and the cyclic next axis as column. Delete the exceptional edge without identifying its two endpoint names. On deleting also the four column edges, the remaining picture is a four-cycle and a four-vertex path joined in the original diagram by the four column edges, with matching positions. This gives the two lists of eight relators §1 with possibly repeated names. In any intact square face the four entries use at most two names on each of its two edge axes. If there are four distinct entries, there must be four distinct names on the remaining axis by freeness.

First consider the closed list as four consecutive steps of partial bijections at columns $p_1,\ldots,p_4$. If two adjacent columns agree, the two steps backtrack. On the cycle the other two columns must then agree by pair uniqueness. The open list therefore returns too, a contradiction, including the case $p_4=p_1$ by canceling the middle steps first. Consequently opposite cycle vertices of the same part are different. The four cycle entries are distinct. Its intact square forces all four columns distinct.

The path now has no immediate backtracking, and its two extreme vertices are distinct by the mismatch. At corresponding positions the cycle and path vertices in a common part cannot coincide, since propagating in both directions by the prescribed columns would give a return. Thus all eight entries are distinct, using the distinct columns to distinguish different steps.

Write the two lists as $r_0,r_1,r_2,r_3,r_0$ and $s_0,s_1,s_2,s_3,s_4$. The intact square faces at steps $1,2$ and $3,4$ force respectively the four rows
$$
                (r_0,r_2,s_0,s_2),\qquad (r_2,r_0,s_2,s_4)
$$
to be distinct in each list. The intact face at steps $2,3$ forces the four labels $(r_1,r_3,s_1,s_3)$ to be distinct. This gives injectivity on all thirteen physical vertices. Conversely each such diagram gives the eight relators by (1)–(2) of eight relators.

## 5. Metric boundary and the abelian difference

For any partial Latin table give the free group the conjugation-invariant word norm generated by conjugated cell relators and inverses, of infinite cost outside their normal closure. Truncate at eight and divide by eight. This gives a bi-invariant metric by concatenation and symmetry. By §3 the vertex generators are internally one-separated and all cyclic errors are $1/8$. Thus even a table rich in the diagrams admits this boundary metric. For errors strictly smaller the two ends of any diagram must coincide in a one-separated list. This boundary example concerns metric labels with no restriction on the target group.

The general-group length matters. In the abelian presentation six terms already suffice in a free example. Use three columns and three labels indexed cyclically modulo three. Take entries with column-label pairs $(i,i)$ positive and $(i,i+1)$ negative. Opposite positions on the resulting six-cycle share their row, except for one opposite pair split into two distinct row names. The signed sum of the six relation columns is the row difference. The intersection graph is a six-cycle with two opposite chords, hence bipartite, so any four entries have at most four pair intersections. Two positions are insufficient for a difference by linearity. Four after cancellation would require an alternating four-cycle on columns and labels and at least one row shared by opposite signs, impossible by pair uniqueness. This gives the sharp abelian length six.
