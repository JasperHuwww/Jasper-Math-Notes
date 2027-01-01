# Prescribing other sparse patterns on the same reduction

[PROOF, provisional hand proof] The template underlying [eight layers](eight-layers.md) works for a finite collection of rooted patterns. A second moment suffices for the counts here. The clipping in that note gives stronger control on individual entry loads.

## 1. Patterns and statement

Take any fixed finite list of finite linear tripartite triple systems $H$ with specified parts, each with a set of roots $R$ and nonroots $U=V(H)\setminus R$. Assume the following in each pattern.

1. There is no loose triangle.
2. Every path joining distinct roots uses at least four entries. Equivalently no connected component of any set of at most three entries contains two roots.
3. For every nonempty $S\subseteq U$, the number $e(S)$ of entries wholly inside $S\cup R$ satisfies $e(S)<|S|$.

We may ignore isolated vertices and patterns without entries, or include them by the same argument. In particular every entry has at most one root. Let $u=|U|$, $e=|H|$ where $|H|$ counts entries. These parameters may differ between patterns.

Given any partial Latin input on three sides between $\delta n$ and $n$ and minimum degree at least $\delta n$, there is a substitution of **constant** factor depending only on the list, for all large $n$. As in eight layers, allow first trimming a bounded number of vertices to ensure divisibility. It has linear minimum degree and consists of a fixed number of copies of the input. All loose triangles and all four-sets on at most seven physical vertices stay inside individual copies. For every part-preserving assignment of distinct roots to distinct physical vertices there are at least
$$
                          c n^{u-e}                                 \tag{1}
$$
injective realizations, with $c>0$ depending only on $\delta$ and the list. This holds simultaneously for the list. Each pattern is realized with all its entries in different layers. No induced-copy conclusion is intended.

The same assertions with degree $n^{1-o(1)}$ and lower bound $n^{u-e-o(1)}$ hold for inputs of minimum degree $n^{1-o(1)}$ and largest side $n$, if all side sizes are comparable to $n$. In particular the sphere example of eight layers §8 gives such systems unconditionally **without any loose triangle**. At fixed positive density, a counterexample to BES could be chosen to realize any fixed list satisfying 1–3 with (1).

## 2. Simultaneous layer schedule

Take $b\ge3$ at least the largest entry count of a pattern in the list. Give each pattern an arbitrary injection of its entries into the $b$ layers. Use one coordinate in $\mathbb F_7$ for every three-element set of layers. Constrain these three layers by (3) of eight layers, now with the three respective steps $0,1,3$ in increasing layer order. These steps have no nonconstant three-term progression modulo seven. Every pair of layers is separated on a common coordinate, and every triple of layers has a common coordinate prohibiting a mixed loose triangle. Thus the proof of eight layers §5 applies, including when a triangle uses precisely two layers.

At one coordinate at most three entries of a pattern are active. Their incidence graph, the bipartite graph on entries and vertices, is a forest by linearity and the exclusion of loose triangles. In each component there is at most one prescribed root. Propagate the digit equations from this root, or from an arbitrary vertex for components without a root. Each equation determines the two remaining digits from one. Complete unused digits using any fixed choices respecting the roots. This simultaneously realizes the required constraints at the packet level.

Let $D=\binom b3$, $h=\binom{b-1}2$. Use a free tag with $J$ possible values where $J$ is chosen in §4. In any one layer the $h$ active coordinates give $7^h$ disjoint triples of blocks, each block a union of $P=J7^{D-h}$ packets. Trim the original sizes to multiples of $P$, and multiply them by $7^h$ in the result. In every triple of blocks use one original table. As in eight layers §5 split the three sides into packets so every restriction to a triple of packets has minimum degree at least $\xi n$, where $\xi=\delta/(2P^2)$ using the post-trimming degree constant. Keep independent incidence permutations within packets across all copies and layers. This gives exactly $b7^h$ copies.

## 3. Second moment conditional on the roots

For one pattern, one root assignment and one fixed packet solution with disjoint free tags for nonroots, expose the permutations at all root incidences. Use no nonroot tag at a root. Every slot uses a separate layer. The random variable $Z$ is the number of assignments inside the prescribed packets realizing all slots. For a fixed assignment of all nonroots, the success probabilities multiply, and are independent of that assignment. For a root slot its two unfixed coordinates must be drawn from a matching of size at least $\xi n$. For any other slot its three unfixed coordinates must be drawn from at least $\xi^2 n^2$ triples. Thus each slot probability is between $\xi^2/n$ and $1/(\xi n)$. The upper bound follows by exposing all but one nonroot coordinate. In particular
$$
                          \mathbb E Z\ge \xi^{u+2e} n^{u-e}.         \tag{2}
$$

For two assignments let $S$ be the set of coincident nonroot vertices. There are at most $n^{2u-|S|}$ ordered pairs with this exact coincidence set. If $S$ is empty, the two samples at each nonroot incidence are uniform without replacement. Dropping these within-incidence inequalities from the numerator, the joint probability is at most the product of the two single probabilities times $(1-1/(\xi n))^{-2u_1}$, where $u_1=3e$ bounds the number of nonroot incidences. Thus the relative error here is $O_H(1/(\xi n))$.

For $S$ nonempty, condition on all images of the first assignment. At a slot outside the $e(S)$ completely shared slots at least one nonroot image is still fresh. Even after exposing all the others in the second assignment the conditional success probability there is at most $1/(\xi n-1)$ by Latin uniqueness. Since incidences are independent across layers, the total contribution of this $S$ to the second moment is at most
$$
              n^{2u-|S|}(\xi n)^{-e}(\xi n-1)^{-(e-e(S))}.
$$
By condition 3 and (2) we have uniformly in the initial exposure
$$
              \frac{\operatorname{Var} Z}{(\mathbb E Z)^2}
                         \le C_H \xi^{-C_H}/n .                    \tag{3}
$$
All assignments are injective by the tags and the original injective root choice. This estimate needs neither pairwise-independent projections of the actual data nor a quasirandom input table.

## 4. Every prescribed assignment

Choose an integer $l$ larger than the maximum root count plus one, and take $J>\max_H(|R|+l|U|)$. For a fixed assignment of the roots choose $l$ trials with all nonroot tags different across roles and trials and disjoint from the root tags. Use fixed solutions from §2 for the other digits. Conditional on the root permutations the $l$ counts use disjoint sets of independent nonroot permutations. The root images being shared has already been allowed in (2)–(3). Hence the probability that none of the trials reaches half the lower bound in (2) is at most $(4C_H\xi^{-C_H}/n)^l$. This suffices for a union bound over the entire fixed list and all $O_H(n^{|R|})$ prescribed assignments of each pattern, also for $\xi=n^{-o(1)}$.

To include the eight-entry conclusion of [eight layers §§1–3](eight-layers.md) with its load bounds at the same time, allow $b\ge8$ and enough tags. Use the proof of those sections for one separate choice of packets per endpoint packet pair. The two high-probability conclusions coexist. No independence across different root assignments or different patterns is needed.

## 5. Examples and boundary

An ordinary cubic bipartite graph with a proper three-edge-coloring gives one triple per graph vertex, using graph edges as the three physical names. For a simple graph this is linear and has no loose triangle. Any nonempty set of $t$ entries meets at least $3t/2$ distinct vertices, so condition 3 holds without roots. If one graph edge is split into two rooted ends as in [split polyhedra](split-polyhedra.md), the shortest path between the roots uses at least four entries since the graph is simple and bipartite. For $t\ge5$ the number of nonroot names is at least $3t/2-2>t$ whenever $t>4$. For $t\le4$ a triangle-free graph on $t$ vertices has at most $\lfloor t^2/4\rfloor$ edges, giving at least $3t-\lfloor t^2/4\rfloor-2$ nonroots, strictly more than $t$ for $2\le t\le4$. At $t=1$ the entry has at least two nonroots. Thus the criterion includes arbitrary fixed split cubic diagrams of this type, without a planarity condition. Planarity is still needed for the word derivation of shortest relations.

The condition on roots is material for the chosen projection. Along three constrained entries joining two roots, propagation could impose an unwanted equality on two specified digits. The strict power in condition 3 is used only for the second moment. We have no necessity assertion for the conditions as a whole.
