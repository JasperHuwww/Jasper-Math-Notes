# A size alternative for arbitrary partial Latin predictions

[PROOF, provisional hand proof] This does not assume any counting theorem on the predicted table. The new input is the physical count cost in [local name cost](local-name-cost.md).

## 1. The alternative

Let $T$ have order $n$, density tending to half and $N=o(n^3)$ unordered witnesses of four entries on at most seven points. Put
$$
                        \rho=1+N/n^2.
$$
Give the vertices in each part arbitrary names. Suppose that on all but $o(n^2)$ occupied triples, each of the three name pairs predicts the remaining name without error. The three prediction functions are arbitrary. There is no prescribed target algebra. The triples of simultaneous successes form a partial Latin relation on names by the uniqueness of each prediction.

For a uniform actual vertex on part $A$, let $b_A$ denote the size of its own name fibre. Suppose on **one** part
$$
          \lim_{L\to\infty}\limsup_n \Pr(b_A\le L\rho)<1.         \tag{1a}
$$
The strict upper bound supplies a common positive fraction of arbitrarily large fibres for every sufficiently late board at each fixed $L$. Then on every part $b_A/\rho$ tends to infinity in probability. There is a common scale $b$ with $b/\rho\to\infty$ such that $b_A/b\to1$ in probability on all three parts. After discarding fibres containing a total of $o(n)$ vertices per part, all remaining fibres have sizes $(1+o(1))b$ uniformly. The predicted name table on these sets is missing only $o((n/b)^2)$ positions on each projection. The three actual shadows obey the following simultaneous estimates with independent cut tests in every block:
$$
        \sum_{i,j}
        \max_{R\subseteq X_i,\ S\subseteq Y_j}
             \left|\sum_{R\times S}(2F-1)\right|=o(n^2),           \tag{1}
$$
and likewise after permuting the axes. Here $F$ denotes actual occupancy, and $X_i,Y_j$ are the retained name fibres. In (1) no consistency of the maximizing sets across different cells is required.

Equivalently, on passing to subsequences so the laws of $b_A/\rho$ have limits on $[0,\infty]$, either all three limits give infinity mass zero, or all three are concentrated at infinity and the conclusions above apply. A simple sufficient hypothesis on the original sequence is that just one name map takes $o(n/\rho)$ distinct values. Indeed its mass in small fibres is bounded by the number of names times $L\rho/n$. For $N=O(n^2)$ this needs only one sublinear alphabet.

## 2. Propagation and the common scale

Remove the bad triples. By [half cap §1](half-cap.md) and the density assumption, the three shadows of the remaining entries have vanishing cut discrepancy from half. For any two different parts and $D>1$,
$$
       \#\{\text{entries with } b_A>D b_B\}\le n^2/D           \tag{2}
$$
by the actual third-vertex matching argument of [unequal names §3](unequal-names.md). Fix $L$ and take $A$ as in (1a). For independent vertices of $A,B$ the event $b_A>DL\rho,\ b_B\le L\rho$ is a rectangle. Its product probability is at most $2/D+o(1)$ by (2) and the cut. For every fixed $D$ the first event has probability bounded below by the same positive constant on sufficiently late boards. Let $D$ tend to infinity. Thus $b_B/\rho\to\infty$ in probability. The argument back from $B$ gives the assertion also for $A$.

Fix any $D>1$ and call a name triple comparable when its three sizes have maximum at most $D$ times the minimum. The sum of the actual entry counts outside comparable triples is at most $6n^2/D$ by (2). For each comparable triple apply [local name cost (3)](local-name-cost.md) on its $XY$ block using the third fibre as label list. The rectangles on this projection are disjoint by prediction. Their weighted area at small side $\le LQ/n^2$ is negligible by the result just proved, since $Q=O(\rho n^2)$. In each such rectangle take all the remaining entries as the submark. Thus the sum of maximal **positive** signed rectangle sums on comparable cells is $o_D(n^2)$. Elsewhere the positive sums are paid by the remaining entries there. Let $D$ grow after the order limit. Since the total signed sum tends to zero in normalized units, the complementary three rectangles give (1), even before discarding fibres. The other projections work identically.

For a represented triple $i,j,k$, let $M_{ijk}$ be its multiplicity. Estimate (1) gives a total absolute error $o(n^2)$ in each of
$$
             2M_{ijk}\simeq |X_i||Y_j|\simeq |X_i||Z_k|
                                         \simeq |Y_j||Z_k|,
$$
including the missed pair masses. Under the actual entry law the three ratios of products to $2M_{ijk}$ converge to one in probability. Hence each ratio of two sizes does so. Each such event uses only two names. The estimates also give total variation $o(1)$ between the name-pair law and the independent physical name law. A typical fixed first size gives a common scale for the other two, and then for the first by independence. This proves the claimed concentration and permits discarding the exceptional fibres. A missing pair now costs $(1+o(1))b^2$ product mass in counting units. The estimates persist if the original deleted triples are restored in the shadows.

## 3. What can be iterated

On the large-fibre branch, a uniform retained name cell, using its one predicted output fibre and the successful triples, has density tending in probability to half. After trimming or padding within the three fibres to a common nearby order, its witness count divided by $b^3$ tends in probability to zero. Indeed the witnesses contained wholly in different cells are disjoint as sets of four triples, and their average normalized count is $O(N/(n^2 b))=o(1)$. For $N=0$ the cells are themselves free. For $N=O(n^2)$ the local counts divided by $b^2$ are tight.

This gives a necessary recursive condition on a near-half free sequence. The iteration can lose its scale, and an arbitrary board always admits the identity names in the small-fibre branch. Neither a nontrivial large-fibre chart nor a contradiction is inferred.
