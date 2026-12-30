# Localizing the residual ambiguity to small Latin tables

[PROOF, provisional hand proof] Suppose $E$ satisfies the half-regime hypotheses of [half records](half-records.md) with $N=O(n^2)$. Let $P$ denote the number of intercalates, so $N-P$ is the number of witnesses on exactly seven vertices. Use base two for all information counts here. No lower bound on $N$ is assumed.

## 1. Three projections in each block

One record of $O(n\log^2(2n))$ bits determines the following data.

* Each vertex part is partitioned into classes. The sum of squares of the class sizes over all parts is $O(n)$. Every nonsingleton class has diameter $o(n)$ in symmetric difference of both incident shadow neighbourhoods.
* For each triple of classes the record determines three sets of pairs, realizable as the three projections of a partial Latin table on those classes. There exists a table $E_0$ with exactly those data, with $|E_0\triangle E|=o(n^2)$. This allows additions as well as removals. The possible realizations of the data are a direct product of the separate filling sets of the class triples.
* The log number of choices of $E_0$ given the data is at most
$$
                          P+(N-P)/6+o(n^2).                        \tag{1}
$$
In fact the ambiguity is supported on triples for which **all three** classes have size at least two. If one part has only $o(n)$ vertices with a near-identical partner then there is a single reconstruction up to $o(n^2)$ edits. It is enough here to exclude pairs with both double-positive loads at least $(1/2-o(1))n$ on this part.

In this description an error is measured by actual cell edits before or after decoding. The estimate (1) is for covering in this distance, with vanishing relative radius. For example, on any family satisfying the hypotheses uniformly with $P+(N-P)/6\le b_n$, there is a list of size at most $2^{b_n+o(n^2)}$ with worst normalized edit distance $o(1)$. No claim about exact enumeration follows without controlling the positions of residual errors.

## 2. A partition compatible with the predictions

For vertices $v,w$ in the same part let $d(v,w)$ be the larger of the two normalized symmetric differences. Apart from $o(n)$ vertices the two degrees are $n/2+o(n)$ uniformly. Call these vertices typical. For all distinct typical vertices at distance $\eta=o(1)$ both loads $e$ of [half records §4](half-records.md) are $n/2+o(n)$, by the common domain and injectivity. Even at distance $1/50$ each load is at least $.4 n$ for large $n$. The total number of ordered distinct typical pairs at distance at most $1/50$ is $O(n)$ by the load sum. We have the exact identity
$$
          \sum_{\text{parts}}\sum_{v\ne w}(e_1(v,w)+e_2(v,w))
                                  =4(N+5P).                       \tag{2}
$$
Indeed the two cross completions of an unordered angle are unique when both are present. An angle with both crosses positive contributes once for each order and each choice of which of its two nonpivot parts supplies the pair $v,w$. In a tripartite linear four-set on at most seven vertices no vertex can have degree three. Its three triples would already use seven vertices with a singleton pivot part, leaving no possible fourth triple. Hence on seven vertices the edge intersection graph is $K_4$ minus an edge. Only the two triples meeting all others can be the starting angle. Their other endpoints are matched across the two triples they both meet, so both crosses are present. On six vertices each of the six pairs can start the count. Fewer vertices are impossible.

Use the three one-answer rules of half records §6. We can ensure that on all but $o(n^2)$ true triples the three answers are typical and within distance $\epsilon_n\to0$ of their respective truths. Indeed use the enlarged flags of that section also on degrees. The true vertices at atypical labels cost only $o(n^2)$ true triples. All predictions used on the good triples then have both degrees typical. Increase $\epsilon_n$ if necessary to make it positive.

Choose a radius $s_n\ge\epsilon_n$ tending to zero such that only $o(n)$ ordered pairs of typical vertices have distance in $(s_n,2s_n]$. Take one of the disjoint doubling intervals up to $\sqrt{\epsilon_n}$ minimizing this count, using (2). Remove the endpoints of all pairs in that interval from the typical set, making them singletons. On the remaining set distance at most $s_n$ is transitive by the triangle inequality and the empty interval. Take these equivalence classes and make all other vertices singletons. For each of the removed interval endpoints, also discard in the analysis true vertices at distance at most $s_n$ from it to handle answers at removed endpoints. Here the number of such neighbours need not be bounded pointwise. The following argument controls their union.

For each removed endpoint $v$, consider the different surviving classes meeting its closed $s_n$-ball. Representatives of any two such classes would be at distance at most $2s_n$, contrary to their being in distinct surviving classes. Thus at most one class is met per removed endpoint. The sum of squares of all surviving sizes is $O(n)$ from the pair bound above. Cauchy gives only $o(n)$ vertices in the union of the $o(n)$ affected classes. Therefore except on $o(n^2)$ true cells each predicted answer belongs to the correct class. Store the partitions in $O(n\log(2n))$ bits. No radius or exceptional-cell list is required.

## 3. Obtaining the common projection data

Use the estimated occupied domains and the class of each predicted answer. For example, each apparently occupied $x,y$ with an answer is placed in the $XY$ projection of the block $([x],[y],[\widehat z])$. Do this on all three parts, using the same partitions. The total number of missing and spurious pairs in these lists with their block assignments is $o(n^2)$. Each ordered pair of vertices in two different parts is assigned at most once.

Delete the lists of all blocks meeting a class of size greater than $K_n$, where $K_n\to\infty$ sufficiently slowly. Store the integer cutoff. Such classes contain $O(n/K_n)$ vertices by the square bound, hence cost $o(n^2)$ true cells. In the remaining blocks the number of blocks with any discrepancy is $o(n^2)$, with the sharper bound of the total pre-deletion list error. Each such block contains at most $K_n^2$ true cells. Choose $K_n$ so slowly that their combined cost remains $o(n^2)$. The decoder has no discrepancy flags.

First delete all unrealizable blocks. Realizability here is finite existence of a filling with exactly the three given projections. Every remaining filling, chosen independently in each block, is globally Latin by uniqueness of the assignment of any vertex pair. Any retained block with a spurious or missing pair has at most $K_n^2$ decoded cells too. Consequently this procedure gives some table $E_0$ with $|E_0\triangle E|=o(n^2)$ and all the stated projection and independence properties. If a subtable is desired, the encoder can use a further $o(n^2)$ bits to mark the $o(n^2)$ discrepant blocks among at most $3n^2$ nonempty decoded blocks, by the binomial bound. This additional cost is only asserted to be subquadratic.

## 4. Counting the remaining fillings

Fix a realizable triple of projections $D_{XY},D_{XZ},D_{YZ}$ inside one block. Let $A$ count triples whose three pairs are in the lists minus the number of cells $t=|D_{XY}|$ in a filling. Thus $A$ counts the false choices in any particular filling, independently of that filling. The number of fillings satisfies
$$
                         \log_2 \#\{\text{fillings}\}\le A/4.       \tag{3}
$$
For a uniform filling reveal its entries in lexicographic order of independent uniform row and column permutations. Fix a filling temporarily. Each false choice $z'$ at $x,y$ is excluded by the true cell on $x,z'$ or by the one on $y,z'$ whenever at least one of them has already been revealed. The first is a different column in row $x$, the second a different row in column $y$. Both are later with probability $1/4$. Given a past, the conditional entropy of the next answer is bounded by the log of the number of not yet excluded choices, at most the number of them minus one. This last number is known from the past. Sum by the chain rule, averaging also over permutations, to obtain (3). Equality occurs for a full order-two block.

Writing $k_X,k_Y,k_Z$ for the class sizes, we have
$$
                  A\le t\min(k_X-1,k_Y-1,k_Z-1).
$$
Use the average of these three bounds. Each vertex occurs at most $(1/2+o(1))n$ times in $E_0$ when in a nonsingleton class, up to discrepancies. To make the estimate precise, first use only blocks where the given data coincide with the truth. There the degree bound holds after summing over all the blocks at that vertex. The other retained blocks cost at most $K_n^3$ per discrepant block in the sum of $A$, which is still $o(n^2)$ by choosing the earlier $K_n$ sufficiently slowly. Thus
$$
 \sum A\le (1/6+o(1))n\sum_{\text{classes }C}|C|(|C|-1)+o(n^2).
$$
Each ordered pair inside one class contributes $n+o(n)$ to (2) uniformly. Summation of (3) proves (1).

One may encode any chosen filling by its index in the finite product. The log size of the short record list itself is $o(n^2)$. The uniform version in §1 follows by taking a worst subsequence or by minimizing the sum of the normalized edit error and the positive normalized excess of the log filling count over (1) for each table.
