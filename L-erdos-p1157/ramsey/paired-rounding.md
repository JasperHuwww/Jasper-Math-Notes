# Rounding with one exceptional bipartite projection

[PROOF, provisional, priority independent review] The motivating obstruction in [nearby tips](nearby-tips.md) is that a triangle law can have tiny atoms while the same two holes occur together often. We give a rounding argument that allows a whole bipartite projection with unrestricted codegrees. All arguments below are local hand proofs. No novelty or optimality claim.

## 1. Statement

Let $v\to\infty$ be the vertex count of a sequence of weighted hypergraphs. Edges have size at most a fixed $r$ and contain exactly one vertex in each of two disjoint sets $A,B$ and at least one further vertex in $C=V\setminus(A\cup B)$. Vertices of $C$ need no additional part structure. Parallel edges are allowed. Weights $w_e$ are nonnegative. Put
$$
          d_i=\sum_{e\ni i} w_e,\qquad d_{ij}=\sum_{e\supset\{i,j\}}w_e .
$$
Suppose
$$
     \sum_i |d_i-1|=o(v),\qquad
     \max_{i\in C,\ j\ne i} d_{ij}=o(1).                         \tag{1}
$$
Then the support contains a matching covering $v-o(v)$ vertices. In particular **no upper bound below one is needed on $d_{ab}$** for $a\in A,b\in B$.

For orientation, the small maximum codegree condition for the usual uniform setting is discussed in [Ehard, Glock and Joos](https://doi.org/10.1017/S0963548320000280) and [Advancing the Rödl Nibble](https://arxiv.org/abs/2511.11375). We include the elementary small-codegree argument we need for mixed sizes in §2. The reduction to it in §§3–5 uses the exact bipartite structure of the exceptional pairs.

## 2. A small-codegree estimate with mean degree error

Suppose edges have sizes in $[2,r]$, the first condition of (1) holds, and $d_{ij}=o(1)$ uniformly for **all** distinct pairs. First trim excess over one at each vertex by reducing incident weights until its degree is at most one. The total removed weight is at most the initial sum of positive excesses, so the first condition persists.

Fix $0<p<1$ and a fixed number $t$ of rounds. In a round independently mark each current edge $e$ with probability $1-\exp(-pw_e)$. Keep in the matching the marked edges disjoint from all other marked edges. Remove every vertex on a marked edge, including those in collisions. Multiply each remaining edge weight by $\exp(p(|e|-1))$.

Throughout these rounds degrees are bounded by $D=\exp(ptr)$, and the maximum codegree $\xi$ stays $o(1)$ by the same multiplicative bound on its initial value. We show that the expected sum of absolute degree errors on live vertices stays $o(v)$. Condition on the graph at a round. A vertex $i$ survives with probability $\exp(-pd_i)$. Conditional on this survival, marks outside the star of $i$ are unchanged and independent. For $e\ni i$, the outside weight that can destroy $e$ differs from $|e|-1$ by at most
$$
             \sum_{j\in e\setminus\{i\}} |d_j-1|+r^2\xi .
$$
Indeed subtract the weights also meeting $i$ and use the union bound with the pair correction. The conditional mean new degree thus differs from $d_i$ by at most a constant depending on $p,t,r$ times
$$
       \xi d_i + \sum_{e\ni i} w_e\sum_{j\in e\setminus\{i\}} |d_j-1|.
$$
Summing the latter double sum over $i$ costs at most $rD\sum_j|d_j-1|$.

The conditional variance is $O_{p,t,r}(\xi)$. For two incident edges disjoint outside $i$, their two outside forbidden stars intersect in weight at most $r^2\xi$, so the survival covariance is at most $\exp(pr^2\xi)-1$. Pairs sharing another vertex, including equal edges, have total product weight at most $\sum_{j\ne i}d_{ij}^2\le \xi r d_i$. This proves the claimed variance bound. Taking conditional absolute errors and then expectations proves the induction. In particular the expected number of live vertices after $t$ rounds is $e^{-pt}v+o(v)$.

The expected number wasted in collisions per round is at most $r p^2\mathbb E\sum_i d_i^2\le r p^2(v+o(v))$ by counting ordered intersecting marked pairs and using the bounded degrees and mean error. Thus the uncovered proportion in expectation is at most
$$
                         e^{-pt}+r t p^2+o(1).
$$
Take $pt$ large and then $p$ small, with both choices fixed before $v$ grows. This proves the small-codegree assertion.

## 3. Local randomization of heavy pairs

We need the following finite fact. Suppose a bipartite graph has weights $q_{ab}$ of row and column sums at most one and maximum support degree at most $\Delta$. For any $\delta>0$ there is a random matching with
$$
              q_{ab}-\delta\le\Pr(ab\text{ chosen})\le q_{ab}.     \tag{2}
$$
Each vertex's decision (its mate or freedom) is a function of independent random seeds in a bounded neighborhood in this fixed graph. In particular the decision at any one vertex has seed sets intersecting those of at most $D_0=D_0(\Delta,\delta)$ vertices, counting itself. The same bound up to a factor two holds for the union of two such neighborhoods of dependence.

Take $k=2^s$ large with $1/k\le\delta/2$, and give each edge $\lfloor k q_{ab}\rfloor$ copies. The multigraph is a union of $k$ deterministic matchings. Indeed pad to equally many vertices on each side, pair the missing degree slots arbitrarily to reach $k$-regularity, and repeatedly take perfect matchings by the neighbor count, then remove padding. Treat all choices here as fixed.

Merge matchings two at a time in a balanced binary tree. In the union of two child matchings keep common edges. The rest consists of alternating paths and even cycles. At this node give each support edge two fresh independent seeds, a deletion coin of probability $\lambda$ and a fair bit. Delete edges with successful deletion coins. Drop any remaining component with more than $L$ edges. In each remaining nonempty component use the bit on its least edge in a fixed ordering to choose one of the two child colors uniformly. The output is a matching.

For any noncommon child edge its conditional probability of retention lies between $(1-\lambda-2(1-\lambda)^{\lfloor L/2\rfloor})/2$ and $1/2$. Indeed to be in an oversized component after the deletions it needs an uncut run of at least $\lfloor L/2\rfloor$ edges in one direction. Common edges survive surely. Take $\lambda$ small, then $L$ large, so $s(\lambda+2(1-\lambda)^{\lfloor L/2\rfloor})\le\delta/2$. Comparing each merge with the average of its two inputs proves (2). The decision at a vertex uses the two child matchings within distance at most $L+3$, since a component that is too long can already be rejected there. Iterating over $s$ levels gives a bounded radius in the deterministic support. Seed sets can be taken to be the full such neighborhoods, enlarged by one for edge seeds. They do not depend on the outcomes. This proves the finite fact.

## 4. Separating the scales and contracting pairs

Trim as in §2 so that $d_i\le1$. Write $m_{ab}=d_{ab}$. The pair table has row and column sums at most one. Fix $0<\eta<1/4$. We will separate at two cutoffs $u>\ell>0$. Heavy means $m_{ab}\ge u$, light means $0<m_{ab}<\ell$. We arrange
$$
      \sum_{\ell\le m_{ab}<u}m_{ab}\le\eta v.                     \tag{3}
$$
In the heavy graph the maximum degree is at most $1/u$. Apply §3 to $q_{ab}=(1-\eta)m_{ab}$ on the heavy pairs with $\delta=\eta u$. Let $p_{ab}$ be the resulting inclusion probability on heavy pairs and $f_a,f_b$ the probabilities of being free. Put $h_i=\sum_{ab\ni i,\ {\rm heavy}}m_{ab}$ on $A\cup B$. Then
$$
       (1-2\eta)m_{ab}\le p_{ab}\le m_{ab},\qquad
       f_i\ge\eta,\qquad 0\le f_i-(1-h_i)\le2\eta .               \tag{4}
$$
The bound $D_0$ in §3 thus depends only on $u,\eta$. Require
$$
                       \ell D_0\le\eta^4,\qquad \ell\le\eta^4 .   \tag{5}
$$
These choices are compatible. Start at $u=1$, choose $\ell$ smaller than $u$ satisfying (5), and repeat with $u$ equal to the last $\ell$. Among $\lceil 1/\eta\rceil+1$ disjoint intervals one satisfies (3) since $\sum m_{ab}\le v$. For each fixed $\eta$ this is a finite list independent of $v$. All subsequent bounds for fixed $\eta$ can be taken uniformly over the list.

Drop the intermediate pairs in (3). Also drop all light pairs for which the two endpoint seed sets intersect, at a loss at most $vD_0\ell$. Denote the retained light mass at $i\in A\cup B$ by $l_i$. By (1), (3)–(5),
$$
      0\le l_i\le1-h_i\le f_i,\qquad
             \sum_{i\in A\cup B}(f_i-l_i)=O(\eta v)+o(v).         \tag{6}
$$

Sample the heavy matching and contract each selected pair into one vertex. Leave the other vertices single. The number of vertices is between $v/2$ and $v$. An edge $e$ over $ab$ is handled as follows.

* For a heavy pair keep it only if $ab$ was selected. Replace $a,b$ by the new vertex and set its weight to $w_e/m_{ab}$.
* For a retained light pair keep it only if both endpoints are free. Use weight $w_e/(f_a f_b)$.
* Discard all other edges.

A matching in this new graph lifts to a matching in the original support. Each missed vertex costs at most two original vertices. Edge sizes are in $[2,r]$. The codegree between two free endpoints is bounded by $\ell/\eta^2\le\eta^2$. No contracted vertex shares an edge with a free endpoint or another contracted vertex. Every codegree involving $C$ is at most
$$
                 \max(1/u,1/\eta^2)\max_{i\in C,\ j\ne i}d_{ij}.
$$
For a contracted neighbor use either of its old endpoints in this bound.

## 5. Degree errors after contraction

Each contracted vertex has degree exactly one. For a free $a\in A$ the degree, on its event of freedom, is $Z_a/f_a$, where
$$
          Z_a=\sum_{b:\ ab\ {\rm retained\ light}}
                           m_{ab}\,\frac{1_{\{b\ {\rm free}\}}}{f_b}.
$$
This variable is independent of the freedom of $a$, by the drop using the full deterministic seed sets. Its expectation is $l_a$. Its variance is at most $D_0\ell/\eta^2\le\eta^2$ since each summand has intersecting seed sets with at most $D_0$ summands, each coefficient is at most $\ell/\eta$, and their sum is at most $1/\eta$. Consequently
$$
      \mathbb E[1_{\{a\ {\rm free}\}}|Z_a/f_a-1|]
                  \le\eta+f_a-l_a .
$$
Use the same argument at $B$ and sum by (6).

For $i\in C$, let $w_{i,ab}$ be the weight of edges containing $i$ above $ab$. Its random degree is a sum of $w_{i,ab}$ times the random multipliers in §4 (zero on discarded edges). A retained light multiplier has mean one by disjoint seed sets. A heavy multiplier has mean in $[1-2\eta,1]$ by (4). The total deficit of the expected degrees on $C$ from one is therefore $O_r(\eta v)+o(v)$, counting each discarded weight at most $r$ times.

Put $\xi=\max_{i\in C,\ j\ne i}d_{ij}$ and $M=\max(1/u,1/\eta^2)$. For any fixed term in this degree, all terms possibly dependent on it have an endpoint among at most $2D_0$ vertices, of total $w_{i,ab}$ at most $2D_0\xi$. This uses the small codegrees with $i$ even when $m_{ab}$ is large. Thus the variance of each such degree is at most $2M^2D_0\xi=o(1)$ for fixed $\eta$. This proves that the expected sum of absolute degree errors over the whole contracted graph is at most $O_r(\eta v)+o_\eta(v)$, with the last term divided by $v$ tending to zero at fixed $\eta$.

Choose a realization no worse than this mean. Send $\eta$ to zero sufficiently slowly along the sequence so both the maximum codegree and the mean absolute degree error tend to zero. This is possible by the finite lists in §4, (1) and the displayed bounds at fixed $\eta$. Apply §2 and lift the resulting matching. This proves §1.

## 6. Five simultaneous assignments at half

Assume [nearby tips §1](nearby-tips.md), in particular $R=o(n)$, $N=o(n^3/R)$ and $|T|/n^2\to1/2$. Choose the axis $X$ common to the two hole roles. Fix any $\epsilon>0$. At cost $C_\epsilon(1+\log R)^{C_\epsilon}$ on each comparison we obtain each of the following conclusions. A triangle has meeting letters $(x,y,z)$ and the five roles
$$
   e_0=(a,y,z),\quad e_1=(x,b,z),\quad e_2=(x,y,c),\quad
                    u=(a,b),\quad v'=(a,c).
$$
All three tip pairs must be holes of the original table.

1. Choose at least $|T|-\epsilon n^2$ triangles so that each role separately has no repetitions. Thus all three owner roles cover almost the entire table and each of the two indicated hole roles covers almost its entire hole set. More precisely the uncovered count in each role can be required to be at most $\epsilon n^2$. The same actual entry may appear in different roles.
2. Alternatively choose **three rounds**. In each round the three actual owners of each triangle, taken over all triangles in the round, partition a subset missing at most $\epsilon n^2$ entries of $T$, with no entry repeated in that round. Each of the two indicated hole roles has no repetitions **even across the three rounds**, and misses at most $\epsilon n^2$ holes in total.
3. For either conclusion there are $\gg_\epsilon n/R$ batches, each satisfying it, with no triangle used in two batches. A batch in the second conclusion means the entire system of three rounds. Entries and holes can be reused between batches.

For the proof use the finite tolerance form of §1. Given a desired positive error in the fraction of uncovered vertices there are a common positive tolerance $\alpha$ for the mean degree error and the required codegrees, and a size threshold sufficient for that conclusion. Otherwise a contradicting sequence with both tolerances tending to zero violates §1. Take the uncovered fraction small enough in terms of $\epsilon$.

Multiply the triangle law of nearby tips, taken with a sufficiently small fixed TV tolerance, by $|T|$. Each marginal is within arbitrarily small fixed $\ell^1$ error times $n^2$ of counting measure on the appropriate part. Here the hole counts are $|T|+o(n^2)$. Each triangle has weight at most $C R/n=o(1)$ for a fixed $C$. Use the holes of $XY,XZ$ for $A,B$.

For the first conclusion put three role copies of $T$ in $C$ of §1, and use the five roles of a triangle as the hyperedge. Any two distinct owner roles fix the triangle by Latin uniqueness. The same holds for any owner and either hole. In detail the following are pairs from which to read the next missing coordinate by taking their owner:
$$
\begin{array}{c|cc}
     & (a,b) &(a,c)\\ \hline
 (a,y,z)& (b,z)\to x &(y,c)\to x\\
 (x,b,z)& (a,z)\to y &(a,z)\to y\\
 (x,y,c)& (a,y)\to z &(a,y)\to z .
\end{array}
$$
After the meeting letters are known, all owners are determined. Hence every required codegree is at most the maximum triangle weight. The pair of holes alone can have many completions. Apply §1.

For the second conclusion instead make three **round** copies of $T$. Each triangle has three possible edges, one per round, using all three physical entries in that copy, and both holes shared across the copies. Give each edge a third of the triangle weight. A degree in a round copy is now the average of three owner marginals. The two hole marginals are unchanged. The same codegree checks hold up to the at most six ways of assigning two entries to roles. Apply §1 again and lift. Distinct rounds of one batch cannot use the same triangle because they share the two hole sets.

For the third conclusion, after each batch forbid all its triangles in future applications, deleting all their copies. Each batch removes at most $n^2$ triangles and hence at most $C nR$ total weight. The loss of the sum of degrees is at most five times this. Start at less than half the degree tolerance, and stop at $\lfloor c_\epsilon n/R\rfloor$ batches for $c_\epsilon>0$ sufficiently small. The bound on the required codegrees never grows. Within each combined collection, no two triangles can share two physical entries. For two arms with a common vertex the possible third entries are on the two opposite crosses. The unused cross is a missing tip pair, leaving a unique choice. A particular hole can even be assigned distinct original symbols $z$ in different batches for $XY$, since $(a,b,z)$ determines its triangle. This last assertion for $XZ$ uses the corresponding $y$.

These statements do not bound how many times the third hole $(b,c)$ occurs. The base proof uses the law without separate prohibitions. [Class growth](class-growth.md) supplies these on the same conclusions. Neither a hole nor a word proof is a fourth entry in the original table.

## 7. Two variants at positive density

With only $R=o(n)$ and a positive-density mark $E$, drop the two hole roles. [Balanced nearby](balanced-nearby.md) and §2 give $\gg_{\epsilon,\delta} n/R$ batches each of size at least $|E|-\epsilon n^2$ with no repeat in each of the three owner roles. Here the separate comparison prohibitions are available. The same trimming and finite tolerance argument as in §6 applies without exceptional pairs.

For a partition into actual disjoint triangles without the two hole roles there is a shorter argument that also retains order constraints. In each batch greedily remove triples of entries forming triangles allowed by [ordered partitions](ordered-partitions.md) in the remaining mark until fewer than $\epsilon n^2$ entries remain. While the remaining mark has density at least $\epsilon$, the count is $\gg_\epsilon n^3/R$ uniformly, with distances measured in that remaining mark and hence also valid in $E$. Use any three prescribed linear orders and require two of the three meeting letters to precede their tips, with the three rank gaps $\gg_\epsilon n/R$. Previously chosen batches can forbid only $O(n^2)$ triangles each. Thus the same number of batches up to a constant is possible, with separate comparison prohibitions. This argument alone gives neither the distinct holes nor the simultaneous coverage in all three roles.

## 8. Adding labels with a bound on the number of uses

Suppose also that each edge has a label $s$ and that the total weight $W_s$ at each label is at most $D$, where $D$ is a positive integer with $D\to\infty$ and $D=o(v)$. In §1 we can require **at most $2D$ chosen edges at any label**. The same holds in §2. For the finite tolerance versions the statement below uses a sufficiently small initial tolerance, fixed before $v$ grows.

Trim the original degrees at one before adding labels. Order the labels and place intervals of lengths $W_s/D$ consecutively on a line starting at zero. Let $W=\sum_s W_s$. For each of $D$ bins make $\lceil W/D\rceil$ new vertices representing the successive unit intervals. For each original edge choose a uniform bin and select a unit interval according to the relative overlap with its label interval. Split its weight over these possibilities in those proportions, adjoining the selected vertex to each copy. Ignore zero weights. Each new vertex has degree one except at most one in each bin, whose degree is at most one. Every codegree between an old and a new vertex is at most $1/D$ since the old degree is at most one and the bin is uniform. Original codegrees are unchanged. Add these vertices in $C$ in §1. The number of vertices is still $O(v)$, with additional total error at most $D$. Each label has positive overlap with at most two unit intervals per bin. This proves the claimed load bound by projection of the matching. For a fixed number of label types use independent choices for their new vertices on each edge. A vertex of one new type has codegree at most the reciprocal of the other bin count with any vertex of another new type, by the same argument.

For the repeated-batch assertion one can add labels anew on each application. The original total error increases by at most $r$ times the removed mass on trimming, and $W_s$ only decreases. Use the finite tolerance at the augmented rank and with the desired fraction of original vertices missed divided by a fixed upper bound on the ratio of augmented to original size. The same proof allows sufficiently large fixed $D$ depending on that tolerance when the original maximum label weight is bounded. In [class growth §5](class-growth.md) take $D=\lfloor n^\sigma/2\rfloor$, eventually larger than $C n^{\sigma/2}$. The three-round construction splits each original weight in three parts and hence does not increase any label mass.

## 9. Finite checks

[DATA] [check_paired_rounding.py](check_paired_rounding.py) checks 51,672 instances of determination by a comparison pair and a specified outside letter, 2,322 nonexceptional role pairs, and 774 physical arm pairs in triangles with all three tip pairs missing. The last two tests include the examples
$$
          (0,i,i),\quad (i,0,i),\quad(i,i,0),\qquad 1\le i<n
$$
where $(a,b,c)=(0,0,0)$ occurs $n-1$ times. Thus the unrestricted exceptional codegree is a real issue in finite Latin tables. The example is sparse.

The checker enumerates 20,494 deletion masks in 1,160 merges in §3, including long paths and cycles, and tests the marginal bounds. It also checks 2,044 contraction outcomes in a model with heavy diagonal of mass $1/2$, uniform light off-diagonal mass, and equal splitting across a third part. These checks do not certify the asymptotic arguments.

The same checker tests the interval construction in §8 for 1,352 labels in 100 deterministic seeded examples, with 493 labels split across a unit boundary. It checks the degree and codegree bounds using rational sums. It also checks the entropy and growth budget of [class growth §6](class-growth.md) on 100 sequences, using integer powers at exponent $1/4$.

## 10. Comparison with rainbow matching

[LITERATURE, limited scope] A special case of §1 is a list of $n$ perfect matchings on the same pair of $n$-sets, repetitions allowed. Give each occurrence weight $1/n$ and adjoin its matching index as third vertex. The degree is one, and every pair involving the index has codegree at most $1/n$. The conclusion here is a rainbow matching of size $n-o(n)$. This case already follows from [Pokrovskiy, An approximate version of a conjecture of Aharoni and Berger](https://doi.org/10.1016/j.aim.2018.05.036). For any fixed $\beta>0$ retain $\lfloor(1-\beta)n\rfloor$ of the colours. Their matchings are sufficiently large for all retained colours to be used, for large $n$. Arbitrary parallel edges are important in this comparison. The five-role application has three additional owner constraints on each edge, and the proof here uses weighted mean degree control. This comparison does not establish priority for a general matching lemma.
