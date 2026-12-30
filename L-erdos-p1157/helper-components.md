# Two dense families that almost commute force positive squares

[PROOF, provisional hand proof] The following consequence of [the label cube §4](label-cube.md) does not assume any bounds on correlations between sign vectors. The components below are for two consecutive helper steps. We do not need a group approximation theorem.

## 1. Statement

In order-$n$ partial Latin tables let $A,B$ be label sets with $|A|,|B|\ge\delta n$ for fixed $\delta>0$. Suppose
$$
                  \mathbb E_{a\in A,b\in B} f(a,b)=1-o(1),       \tag{1}
$$
where $f$ is the intercalate fraction with zero diagonal. For **every** signing on the whole board there are $\Omega_\delta(n^3)$ nontrivial matched rectangles with positive product, with matched label in $A$. Both edges of the matching must be genuine. If only $o(n^2)$ ordinary holes are allowed on the board, all four edges may be required genuine by the $O(n)$ test load at a crossed cell. We never use oddness restricted to the intercalates themselves.

In particular for a near-full table at subcubic positive sign count, the mean in (1) is bounded away from one at each fixed $\delta$. This extends [four helpers §1](four-helpers.md) in the budget of sign errors. The gap here may depend on the sizes of the sets, unlike a uniform cut bound.

## 2. A partition for two helper steps

Complete the matchings separately to bijections, writing $P_i$ for the involution of the union of rows and columns given by one such bijection and its inverse. Each label in $A$ has $o(n)$ absent incidences and commutes with the helpers $P_b$ up to $o(1)$ in mean normalized Hamming distance, uniformly after discarding $o(n)$ labels of $A$ by (1). Indeed on an intercalate both orders agree on both parts, and the number of row starts equals the number of column starts. For $b$ uniform on $B$ the mean number of absent incidences is also $o(n)$.

Call a sequence of subsets $C$ in one part almost invariant when
$$
            \mathbb E_{b,b'\in B}
            |C\triangle P_b P_{b'} C|=o(n).                     \tag{2}
$$
The choices are independent. If the limiting proportion of $C$ is positive, then $|C|\ge |B|-o(n)$. To see this choose a point of $C$ for which almost all two-step paths are genuine and return to $C$. The mean error over that set is $o(1)$ by (2), permutation of uniform starts and the helper incidence bound. Fix a first step retaining this property on the second step. The genuine last images are distinct.

After a subsequence each part has a partition into boundedly many almost invariant sets of linear size such that **on every further subsequence**, every almost invariant set differs by $o(n)$ from a union of classes. Start with the one-class partitions. If the assertion fails on any subsequence, restrict further to witness positive relative distance and split by the witnessing set. Pass to limits for all class masses. Boolean combinations preserve (2), and every split increases the number of positive-limit classes by at least one, since the total minority size over the previous classes is linear. Merge any negligible parts into a remaining one. The lower bound on class sizes proves termination in at most $2/\delta$ increases. We use this argument on any hypothetical contrary sequence.

## 3. Restricting the first family

Uniformly for retained $a\in A$, $P_a$ commutes with $P_bP_{b'}$ up to mean distance $o(1)$ by two applications of the one-step estimate. Thus images of the classes under $P_a$ are almost invariant, uniformly. Their distances to unions of classes in the opposite part are $o(n)$ uniformly, since otherwise one could choose an offending $a$ on a further subsequence. This applies in both directions. Each partition must have at least as many classes as the other one, since disjoint linear images approximate disjoint nonempty unions. Thus $P_a$ permutes the classes between parts up to $o(n)$ errors.

Fix a column class $U$. On retaining a linear subfamily $\mathcal A$ there is a single row class $V$ such that $P_a U$ differs from $V$ by $o(n)$ points for every retained $a$. The sizes differ by $o(n)$. Trim the larger class arbitrarily to equal size $m=\Omega_\delta(n)$, keeping the names $U,V$. Complete each actual partial matching between these classes separately to a bijection $U\to V$. All have $m-o(m)$ genuine edges uniformly.

For any four retained letters, consider the permutation $P_d P_p P_q P_r$ on columns. Its set of fixed points in $U$ is almost invariant, uniformly in the four letters. This follows by moving the two-step helper through the four letters at a uniform point, using (2) for $U$ and the commutation estimates at successive prefixes. In detail the image of a fixed point under the helper is fixed whenever the word commutes with that helper there. Averaging the lost points and doubling bounds the symmetric difference. Since $U$ is a single class up to $o(n)$ changes, this fixed set has either $o(n)$ points or $m-o(n)$ points. The errors are uniform by the same subsequence argument as above. On $U$ this is the agreement set for
$$
                              pq^{-1}r=d                         \tag{3}
$$
up to $o(n)$ points, using the restricted completions as maps. Indeed the four original and restricted moves agree except on $o(n)$ starting points at each prefix, by injectivity and the genuine edge counts. Consequently for every fixed $\gamma>0$, any product in (3) agreeing on at least $\gamma m$ points agrees on $m-o(m)$ points, uniformly.

## 4. Finding the products

The $m$ by $m$ incidence matrix of the genuine edges of $\mathcal A$ has density bounded below. Thus there are $\Omega(m^4)$ ordered rectangles wholly on these edges by two applications of Cauchy. Read their cyclic labels as $r,q,p,d$, starting at a column. Every rectangle supplies a genuine agreement in (3), counted once at the given starting column. For fixed $p,q,r$ the total count over $d$ is at most $m$, since each starting column forces the last edge. Each quadruple counted with a fixed positive fraction of $m$ agreements gives (2) of label cube by §3.

There is a subtlety in the last step. Many agreements split among $m$ different outputs would not suffice. For each fixed $p,q,r$ the **sets** of agreement are disjoint on the genuine starts, and their total error of invariance under the same two-step helper is $o(m)$ in mean over triples, as follows.

At a counted root $v$ move $S=P_bP_{b'}$ through (3) in the original host, with $b,b'$ independent in $B$. Out of all roots with restrictions kept, $o(m^4)$ in mean over the helpers have a failure at one of the four letters. For the three-letter side just remove the closing condition. For fixed $p,q,r$ each prefix is a permutation on the starting part. For $d$ the test is at the original column $v$. With $d,v$ fixed there are at most $m^2$ roots, since $q,r$ and the endpoint $P_d v$ determine the genuine $p$ edge. Thus no cost proportional to the number of different outputs is incurred. We may also require $Sv\in U$ by (2). For the image walks to stay genuine in the selected classes, on the three-letter side use that $S$ permutes the starting part at fixed helper choices and each successive letter misses at most $o(m)$ inputs on its restricted domain. On the $d$ side use the same $m^2$ load and injectivity of $S$. This proves that $Sv$ is an agreement of the **same quadruple** with probability $1-o(1)$ on a uniform counted root and independent helpers.

All but $o(m^4)$ counted roots therefore have at least $|B|-o(n)$ different agreements for the same quadruple. Indeed at almost every such root the two helper edges are genuine with probability $1-o(1)$, by the root load $m^3$ per column and the average incidence bound. Fix its first helper so almost all second helpers are genuine and give counted agreements. They have distinct images. By §3 these products agree on $m-o(m)$ inputs. Since a triple carries at most $m$ roots, at least $\Omega(m^3)$ triples satisfy (2) of label cube. Its criterion now proves §1. The proof uses the signs only after obtaining the dense family of products.

## 5. A strict hereditary gap without a condition on sign correlations

Let a sequence of order-$n$ partial tables have $o(n^2)$ ordinary holes and $o(n^3)$ positive matched signs on the occupied rectangles in a prescribed projection. For every fixed $\alpha>0$ there is $\eta(\alpha)>0$ with
$$
       \limsup_n\ \sup_{|J|\ge\alpha n}
             \mathbb E_{a,b\in J} f(a,b)\le1/2-\eta(\alpha).     \tag{4}
$$
This strengthens the direct half bound in [local triangles §1](local-triangles.md) for this sign hypothesis. The full label set case also follows by the earlier [odd paths](odd-paths.md) and [group crossing](ramsey/group-crossing.md). The point of (4) is the freedom to choose a linear-size sublist. No claim is made for subcubic monochromatic count alone.

Suppose the mean tends to at least half on such $J$. Every monochromatic matched test has positive product. By local triangles the intercalate graphs on $J$ at rows and columns therefore have negligible mean triangle density, using the bounded restriction cost. By the argument of [marked Mantel §§3–4](marked-mantel.md) the limit is half and on almost every vertex the graph is $o(1)$ in normalized Hamming distance from a complete balanced bipartition of $J$. Indeed the ordered triangle lower bound $2d^2-d$ in terms of edge density $d$ first gives negligible excess above half, and the maximum-degree partition after removing the few vertices in many triangles gives stability. Almost every vertex has almost every label of $J$ present.

Write $K_t$ for a chosen ideal graph of this kind at vertex $t$, assigning arbitrary bipartitions on exceptions. For an actual edge $t,P_s t$ of label $s\in J$, its intercalate stars at $s$ agree exactly. Also over uniform $t,s$ the two ideal stars agree up to $o(|J|)$ in mean, by graph approximation and injectivity. Since each ideal graph is determined by the cut of its star at $s$, we get
$$
           \mathbb E_{t,s}\operatorname{dist}(K_t,K_{P_s t})=o(1), \tag{5}
$$
using normalized mismatch on $J^2$ and completed matchings. Here $t$ is uniform over both parts. With only a sublist of labels we cannot replace $P_s t$ by an independent vertex.

Take the almost invariant partition from §2 on columns with $B=J$. For each class $U$, independent uniform $t,t'\in U$ satisfy
$\mathbb E\operatorname{dist}(K_t,K_{t'})=o(1)$. Otherwise by (5) along two successive steps and averaging over the two coordinates of $K$, some sequence of individual coordinates has $o(1)$ two-step disagreement but is nonconstant on two positive fractions of $U$. Its one-set contradicts the partition property. Hence in $U$ there is one balanced bipartition of $J$ giving the ideal graph to vanishing mean error. Take an adjacent row class $V$ as follows.

The one-step neighbours of $U$ with labels in $J$ are concentrated on a single row class. Indeed for any row class $V$ the preimages $P_s V$ for independent uniform $s\in J$ agree with one another up to $o(n)$ points in mean, by (2). Thus there is a column set differing by $o(n)$ points in mean from these preimages. It is almost invariant under two steps, since its images under typical single steps agree with $V$ up to $o(n)$ points. The partition property makes it a union of column classes up to $o(n)$ points. The converse construction on row classes shows the correspondence must be one-to-one, by disjointness and the two class counts. Therefore almost every $s\in J$ takes $U$ to the same $V$ up to $o(n)$ changes. The class sizes differ by $o(n)$.

Trim to equal sizes. In the table on $V\times U$ retain just actual matchings from $J$. The two sides $A,B$ of the common bipartition have (1) on this smaller table. Indeed the four alternating edges of almost every intercalate counted on $U$ remain inside the two classes, by the one-step error and permutation at fixed letters. The row and column fractions for each pair of labels are identical. There can be more labels than the trimmed size if some incidences are missing. The proof of §§1–4 uses only linear sizes, and the near-full incidence estimate in fact gives $|J|\le |U|+o(n)$. Equivalently trim $o(n)$ labels or pad the two parts by $o(n)$ points. Apply §1 **with all signs** from the original board on this smaller board. The crossed labels need not belong to $J$. Only $o(n^3)$ tests can touch padding, deleted vertices or original holes. All remaining positive products count in the original host, a contradiction. Taking a diagonal sequence gives a common gap at each fixed $\alpha$.
