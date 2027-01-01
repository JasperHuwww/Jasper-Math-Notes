# Arbitrary three-way predictions on the same free construction

[PROOF, provisional hand proof] This strengthens the reduction in [rigid free tables](rigid-free-tables.md) in a different direction. The predicted relation on names can be **any** partial Latin table. In particular its order can grow faster than the table under study. The proof uses a subexponential list of tests for equality on pairs with many common neighbors.

## 1. Statement

If BES(7,4) fails, the sequence in rigid free tables can be chosen to satisfy the following as well. Use its same fixed outer table, on $m$ vertices per part, with physical sizes of order $N$. After the entire table is known, assign names to the vertices with every pair predicting the third on all but $o(N^2)$ occupied entries.

On subsequences, one of the following must hold.

* On **every** outer fibre a single name accounts for all but $o(N)$ vertices. Those names give exact predictions on the fixed outer triples.
* After discarding $o(N)$ vertices, each name on each part has at most $D$ vertices, for a fixed $D$ independent of the predictions.

In particular if one list has $o(N)$ names only the first outcome can occur. The second may include identity names. The first can retain a genuine finite quotient, since the outer table itself gives names. This is stronger than mere tightness or divergence of a random class size.

Choose the initial free blocks to be copies of the minimum-degree extremal cores from [extremal names §§1–2](extremal-names.md). Keep $n$ and $\xi$ as in eight relators, with $\xi n$ a common lower bound for degrees and part sizes. Every projection of a single block has the common-bit exclusion in extremal names §2. The outer system has at least two blocks incident with every vertex since the ordered word shifts give at least $k-1$ distinct neighbors at each word, and each required diagram uses its endpoint. The outer system is connected. Indeed every part is connected by its auxiliary graph once each edge is replaced by the corresponding connected diagram, and triples connect the three parts.

## 2. A small description of equality on many pairs

Take a single block in its original coordinates and focus on the $X$ vertices. For a fixed $\theta>0$ form the graph $G_\theta$ on $X$ with edges between different rows having at least $\theta n$ common actual columns in $Y$. We use any fixed order of the other two parts. Independently of all predictions there is a list of $\exp(o(n))$ binary edge labellings of $G_\theta$ with this property. For any successful three-way predictions except at $o(n^2)$ entries, one labelling gives the correct equality of row names on all edges avoiding a set of $o(n)$ bad rows.

Delete in this assertion only the rows incident with more than $\theta n/10$ errors. For a pair of other rows and a common column, whenever the two entries are successful, equality of the two output names in $Z$ is equivalent to equality of the row names. This uses the shared column name in both directions. The bad comparisons occupy at most a fifth of the common columns.

To describe the labelling, select a subset of at most $2n^{2/3}$ actual output vertices and specify just their partition by equality of names. Declare the row names equal if a strict majority of the common columns with **both** outputs selected have equal output names. Break ties as unequal. There are at most $\exp(O(n^{2/3}\log n))$ such descriptions, without any restriction on the original alphabet.

For existence sample each output vertex with probability $n^{-1/3}$. At a pair of rows the ordered pairs of outputs on common columns have unequal ends and are injective in each position. Their undirected multigraph has degree at most two and is a union of at most three matchings by greedy edge colouring. Within each matching the selection indicators are independent Bernoulli of mean $n^{-2/3}$. For total counts and for bad counts the deviations of each matching from expectation are below $\theta n^{1/3}/100$ with failure probability at most $2\exp(-c_\theta n^{1/3})$ by the Bernoulli deviation bound, since the mean is at most $n^{1/3}$. The strict majority is therefore correct simultaneously on all required pairs by a union bound. The size restriction holds with high probability. The sample may depend on the predictions. Only the list must be fixed in advance.

## 3. Two independent incidence permutations

Use two distinct blocks incident at one outer vertex. On its physical fibre the two original row spaces are identified by a uniform permutation. We use $G_{\theta_0}$ on the first and $G_\theta$ on the second, with $\theta_0=\xi^2/2$ and $\theta>0$ arbitrary fixed.

With high probability the following obstruction holds for all the descriptions in §2. Consistent equality on the two graphs outside $o(n)$ vertices precludes having both
1. a matching of size $\Omega(n)$ among the equal edges on the first graph, and
2. $\Omega(n^2)$ unequal edges on the second.

For fixed lower constants, take a fixed maximum equal-edge matching for each first description. For two fixed descriptions the number of these edges mapped to unequal edges of the second graph has expectation $\Omega(n)$ under the two conditions. A transposition changes it by at most two. The permutation inequality in [eight relators §3](eight-relators.md) gives exponentially small lower-tail probability. Take the union bound over the two subexponential lists. At most $o(n)$ matching edges can touch the exceptional vertices from either description. Thus the conclusions are also valid when the matching and unequal edges are required only on the good vertices. A slow diagonal takes care of every fixed positive rational $\theta$ and both positive lower constants at all of the finitely many outer vertices. Intersect this high probability event with the event for the group identities before choosing the relabellings.

## 4. Consequences inside each fibre

Pass to subsequences so the largest name fractions in all fibres have limits. If one of these limits is less than one, a union of classes in that fibre has both sides of size $\Omega(n)$, by adding classes up to a sufficiently small fixed fraction. In the **second** block there are $\Omega(n^3)$ common-column comparisons across this cut. Otherwise let $a_y,b_y$ count the two sides at column $y$. Then $\sum_y a_y b_y=o(n^3)$ and $\sum_y\min(a_y,b_y)=o(n^2)$ by Cauchy. The majority bit on columns would agree on all but $o(n^2)$ entries with the nonconstant cut bit on rows, impossible by extremal names §2. Consequently for some fixed rational $\theta>0$ there are $\Omega(n^2)$ unequal edges in the second graph, even excluding the bad vertices.

Section 3 implies that in the **first** graph, among good vertices, the edges within name classes have matching number $o(n)$. Remove endpoints of a maximal such matching as well as the bad vertices. Each remaining class is independent in $G_{\theta_0}$, hence has size at most $2/\xi^2$. Indeed for $l$ rows the sum of pair codegrees is at least $(l^2\xi^2-l)n/2$ by Cauchy on column degrees. Independence bounds that sum above by $\binom l2\xi^2 n/2$.

## 5. Propagation

If one fibre has a single name on all but $o(n)$ vertices, fix a block through it. Apart from $o(n^2)$ entries, the two opposite names determine one another by the fixed name. Any union of classes on one opposite part thus gives the same bit on the other up to vanishing entry error. Both opposite fibres must therefore have dominant fraction tending to one by the common-bit exclusion. Propagate through the connected outer table. The majority names on each triple occur together at a successful entry by positive density. They therefore form exact three-way predictions.

Otherwise §4 gives the bounded alternative simultaneously on all fibres, with for instance $D=m\lceil2/\xi^2\rceil$ after summing over the fixed first-part fibres, and likewise on the two other parts. No general theorem about the predicted table has been used.

## 6. Removing the remaining finite quotient

There is a stronger version with all conclusions of [rigid free tables](rigid-free-tables.md) intact. In §1's first alternative the names can be required to be **constant on each entire part** up to $o(N)$ vertices. Thus even a single sublinear alphabet forces three almost constant names. The cost is adding a fixed number of further dense blocks with overlapping supports on one axis. Their triples are not constrained to project to the original outer table.

After fixing the outer system, order the $m$ vertices of each part. For each of the $3(m-1)$ consecutive pairs $i,i'$ add a block supported on these two fibres of this part and one fibre $j,k$ from each of the opposite parts. It will use the full two opposite fibres and, on the first part, half its original size from each prescribed fibre, rounding the two halves complementarily. It is one copy of the trimmed table via arbitrary bijections to these sets. Treat the block as incident to all four outer vertices when arranging the supports.

Use the graph on outer vertices joining **different parts** co-occurring in any current support. Choose $j,k$ successively at distance greater than two from $i,i'$ and from each earlier auxiliary choice in this step in the current graph. Bound their current block counts by requiring them to be less than $60k_0$ where $k_0=10^6$ is the alphabet size in rigid free tables §2. Here is the full capacity check. The initial degrees in blocks are at most $62k_0+2$. Each vertex can be a prescribed endpoint at most twice more. A new auxiliary use adds one. Throughout, the maximum block incidence is at most $62k_0+4$, and each contributes at most three graph neighbors. The total incidence on one part is at most $(24k_0+6)m$. The degree test excludes fewer than $m/2$ choices. Also
$$
                  3(1+(3(62k_0+4))^2)<m/2.
$$
This suffices before adding each support.

No two different supports can meet on two distinct axes. Moreover there is no triangle of three different supports meeting successively on the three different axes. Indeed in a newly created triangle the new support would have two vertices on different axes joined by an old path of length two, which is excluded by construction. The pair $i,i'$ is on the same axis. These two properties suffice for the entire freeness proof of rigid free tables §3, even though the supports are not triples. If two arms belong to the same block, a cross can only come from that block by the first property. If they belong to different blocks, a cross from either one violates the first property, and a cross from a third violates the second. This also proves the partial Latin property by checking each pair of axes.

All old blocks remain present, so the positive degree, word and load assertions persist. In (1) of rigid free tables increase $C$ by the bounded ratio of new to old total entry counts. For predictions, apply §§1–5 on the old blocks first. In the first outcome each new block has a successful entry of the majority names through **each** of its two half-fibres. Each half supports $\Omega(n^2)$ entries by minimum degree, and vanishingly many can be lost to errors or exceptional vertices. The same opposite name pair therefore predicts both majority names, forcing them equal. Propagate along the three paths. The bounded alternative on the same vertices is unchanged.

This is an existence reduction. It does not assert that every free sequence has this property, nor that arbitrary predictions with appreciable error are constant.

## 7. A further pair property

The resulting sequence also has no nonconstant common bit between any two entire parts with vanishing disagreement on entries. Indeed in each old block each bit is almost constant on its fibre by extremal names §2, and the two constants agree there. On a new block that joins two consecutive fibres of the first of these parts, the bit on the opposite tested fibre is almost constant. Both halves must have that value up to negligible exceptions by the degree floor. This makes the constants the same on the entire first part and then on the other. The identical argument works for every pair. In particular signs assigned only across the old fibres cannot supply an almost disconnected pair projection.
