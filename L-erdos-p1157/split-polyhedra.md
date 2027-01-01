# All possible global minimum collision lengths

[PROOF, provisional hand proof] Combine the planar realization of [shortest relations §2](shortest-relations.md) with a cut argument in the abelianization. Use unpinned cyclic relators throughout.

## 1. Spectrum

Across finite partial Latin tables the possible **global** minima for the conjugated-relator cost of a difference of two distinct same-axis letters are exactly
$$
                          \infty,\quad 8,\quad 12,14,16,18,\ldots .
$$
Each finite value is attained on a free table where there is exactly **one** unordered pair admitting any finite cost. For that pair the minimum is the same in the free group and its abelianization. The other pairs have infinite cost even after abelianization. These are sparse examples. The lower exclusions come from shortest relations §3. A matching of disjoint triples supplies infinity.

## 2. Split one edge

Take a simple three-edge-connected cubic bipartite graph on $b$ vertices with a proper coloring of edges by $X,Y,Z$. Suppose it is drawn on the sphere with cyclic orders $X,Y,Z$ on one vertex class and the reverse on the other. Give each edge a distinct name on its axis. Split one edge $e$ into two separate names, one for each end, and read one triple at every vertex.

Simplicity gives a linear table, and the intersection graph of the triples is bipartite. Since all names occur at most twice, four triples have span at least $12-4=8$. By the planar realization of shortest relations, reinserting the exceptional edge gives a proof of length $b$ between the split names.

Suppose an integral linear combination of incidence vectors gives a difference of two distinct generators on one axis. In the original graph remove $e$ and the ordinary edges bearing either target name. The remainder is connected. Indeed at most three edges were removed and if three were removed two of them have the same color. Every cut of size three is rainbow. On either shore each color crosses with parity equal to the vertex count there, since each color is a perfect matching. The sum of the three counts is odd, so each count is odd.

On each remaining edge the coefficients of the two end triples must be opposite. Thus all coefficients have the same magnitude. Since the difference is nonzero both split names must occur in the target, and that magnitude is one. This proves both the length lower bound and uniqueness, including against arbitrary cancellations in nonabelian proofs.

## 3. Realizations

For $b=4l$, $l\ge2$, take the prism on two cycles of length $2l$ with aligned alternating $X,Y$ edge colors on the two cycles and color $Z$ on the joining matching. The usual spherical prism drawing has the required vertex orders, by alternation around each cycle and reversal across the matching. It is three-edge-connected. If a cut splits both cycles it uses at least four edges. If it splits just one it uses two cycle edges and at least one matching edge. Separating the two cycles costs $2l$.

For $b\equiv2\pmod4$, $b\ge14$, join a prism of order $b-6$ to a cube by removing one vertex in each from opposite bipartite classes and splicing equal-colored stubs. The rotations at the two removed vertices are opposite, giving the required spherical drawing. Simplicity and bipartiteness persist. To check three-edge-connectivity consider a cut of the spliced graph. In a split piece, restoring its removed vertex on the majority side of its three neighbours adds at most one edge to the internal cut, so that piece already contributes at least two internal edges. If both pieces split the cost is at least four. If just one splits, restore its vertex on the side of the unsplit piece. The cut size is then the original cut size in this restored graph, at least three. If neither splits there are three joining edges.

## 4. Necessity of access to the large lists

Adjoin a fixed example with $b\ge12$ as a disjoint component to a growing full group table. The result satisfies properties 1 and 2 of [terminal quadrangles](terminal-quadrangles.md). Indeed the small example has no discrepancy at eight, complete rectangles stay inside one component and three matching outputs force the same component. But (1) there with injections is impossible in **any** group by the split relation. The degree condition of property 3 fails. This gives a negative control for the extension from almost all positions to every position. It makes no claim that linear access is the weakest possible assumption.
