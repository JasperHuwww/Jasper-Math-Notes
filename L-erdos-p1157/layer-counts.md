# Closed diagrams in the eight-layer substitution

[PROOF, provisional hand proof] This supplements [eight layers](eight-layers.md). Open comparisons can be abundant across the layers while mixed contributions to closed diagrams are one full power below the elementary Latin upper bound.

## 1. Statement

Let $H$ be a fixed connected properly three-edge-coloured cubic graph, with $v$ vertices, $l=3v/2$ edges, and no cut of size one or two. Use its graph vertices as triple slots and its graph edges as physical variables in the corresponding parts. Let $C_H(T)$ count all assignments satisfying the $v$ entries of a partial Latin table $T$, including repetitions. The trivial upper bound is $n^{l-v+1}$, by prescribing all edges outside a spanning tree and solving from the leaves. One extra constraint at the final vertex is left to test.

On the output $B$ of eight layers one can require
$$
      0\le C_H(B)-5832\,C_H(T)\le A_H n^{l-v}.                    \tag{1}
$$
This holds simultaneously for any fixed finite list of such graphs. The constants can be chosen independently of marks, and the same bound on the mixed part applies to **any** later restriction of entries. For a restriction, replace $5832\,C_H(T)$ by the sum of the actual within-copy counts. In particular with $N=729n$ and $H$ the cube,
$$
       \frac{\mathcal N_B}{N^4}
                 =\frac{8}{729^3}\frac{\mathcal N_T}{n^4}+O(1).   \tag{2}
$$
All sizes use the post-trimming largest side. A similar formula with the actual number of layers and copies applies in [rooted layers](rooted-layers.md).

## 2. Two counting rules

First, all assignments having a coincidence of two different edge variables on a common axis together cost $O_H(N^{l-v})$ in **any** partial Latin table. Fix those two edges. Removing them leaves the graph connected. Take a spanning tree of the remainder. Assign all nontree edges with the single equality required and solve from the leaves. This costs $N^{l-v}$ per pair. The assumption on cuts is used here.

Second, cut the graph into connected monochromatic components for a fixed nonconstant assignment of layer numbers to the vertices. Each component has at least one boundary stub. If it has $u$ vertices, $a$ internal edges and $b$ stubs, the number of possible assignments on it in one layer before matching the stubs is at most
$$
                               N^{a+b-u}.                         \tag{3}
$$
Choose one stub and root a spanning tree at its vertex. Prescribe all variables other than tree edges and that stub. Leaf elimination recovers the tree edges and the root slot recovers the last stub. A missing pair just removes an assignment. A component of one vertex is allowed.

## 3. Random identification of boundary stubs

Now count assignments with no unintended same-part coincidence. Keep the packets and the tables before the last independent permutations of [eight layers §5](eight-layers.md). At each vertex fix the layer and the copy. There are only boundedly many choices for this fixed graph. Every connected component of a single layer uses one copy, since different copies of that layer are disjoint. Internal equalities within the component are unchanged by the permutations.

Let $t$ graph edges cross between layers. Multiplying (3) over components costs at most $N^{l+t-v}$ assignments before matching them. Within a given layer the images of all the boundary stubs on a part must be distinct for a globally injective assignment. Hence any preassignment repeating one of these values in that layer can be discarded. Indeed two stubs of a crossing edge are never in the same layer. Expose the two images on each crossing edge in turn. They use independent permutations in different layers, each still uniform on the unexposed images in the appropriate packet. Condition only on the already exposed boundary images. The probability of a match is at most $1/(\xi n-2t)$, or zero when packets disagree. Requiring further avoidance of the internal images only lowers the count. The expected total mixed injective contribution is therefore $O_H(n^{l-v})$. Here $\xi$ can be taken from packet sizes alone, independent of the minimum degree if side ratios are fixed.

By Markov choose a simultaneous upper bound with positive probability, intersecting the high-probability events of eight layers and [layer predictions](layer-predictions.md) when applicable. The first rule handles all noninjective mixed assignments. The remaining assignments each use one entire copy by connectivity and linearity of the resulting table. This proves (1).

One can also arrange (1) for every fixed graph on a single sequence, with constants depending on the graph. Enumerate the graphs and allocate summable failure probabilities of total less than $1/2$. For bounded packet sizes below the threshold of the exposure calculation for a particular graph, increase its constant using the trivial bound, since $n$ is then bounded in terms of that graph. A union bound over the enumeration now suffices. For a graph with a two-edge cut, the first counting rule need not apply and this argument makes no assertion for the raw count.
