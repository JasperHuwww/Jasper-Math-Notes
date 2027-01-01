# An eight-layer substitution attaining the shortest proof for every pair

[PROOF, provisional hand proof] This strengthens [rigid free tables](rigid-free-tables.md). It is an equivalence reduction for the existence problem. The construction uses no extremality, inverse theorem or group-counting input. It applies before imposing freeness, and preserves the witness count up to a known factor.

## 1. Statement

Let $T$ be a partial Latin table on three parts of sizes between $\delta n$ and $n$, all degrees at least $\delta n$, for fixed $\delta>0$. Assume the three sizes are divisible by 405. One may first trim fewer than 405 vertices per part and change the degree constant slightly. For all sufficiently large $n$ there is a partial Latin table $B$ with the following properties.

* The three sizes are multiplied by $729$. The entries are partitioned into eight layers. Each layer consists of $729$ vertex-disjoint copies of $T$, covering the three parts. The minimum degree is at least $8\delta n$.
* Every loose triangle lies in a single copy. Every set of four entries on at most seven physical vertices also lies in one copy. Thus the number of such sets is multiplied by exactly $5832$, even separately by isomorphism type with parts distinguished.
* For **every** ordered pair $s\ne t$ on **each** part, there are at least $c_\delta n^3$ injective eight-entry diagrams equating $s,t$ in the unpinned presentation, using one entry from each layer. They may be selected so that, at this fixed pair, each entry at one of the endpoints is used at most $C_\delta n^2$ times, and any other entry at most $C_\delta n$ times. In particular every pair admits $\Omega_\delta(n)$ entry-disjoint proofs. There is also a load bound $C_\delta n^3$ per entry over all endpoint pairs, with a choice of the same lists.

By [shortest relations §§2–3](shortest-relations.md) the cost is exactly eight for each pair, the smallest finite value possible in **any** partial Latin table. Thus BES fails if and only if there is a dense free sequence with a linear minimum degree and this property, including the simultaneous load bounds. Indeed a failure gives a dense free tripartite linear sequence as in [extremal names §1](extremal-names.md), and a sufficiently small fixed degree threshold allows greedy pruning at small cost. The converse follows by forgetting the extra properties. In particular, excluding a single nontrivial exact group reading or finding many eight-entry proofs does not suffice for BES.

## 2. A sampling lemma for a single page

Consider four separate partial Latin tables at the corners
$$
          (s,p,w),\quad(a,p,z),\quad(b,q,z),\quad(u,q,w).          \tag{1}
$$
Each vertex here stands for a set of size between $\xi n$ and $n$, with all degrees in each table at least $\xi n$. Give each incidence an independent uniform permutation of its set. For fixed $s$ let $H_s(a,b,u)$ count the realizations on the four varying internal vertices $p,q,z,w$. There are constants $J$ and $\gamma>0$ depending only on $\xi$ such that with probability tending to one
$$
               \sum_{a,b,u}\min(J,H_s(a,b,u))\ge\gamma n^3
                         \qquad\text{for every }s.               \tag{2}
$$

To prove this fix $s$ and condition on all permutations on the output axis $s,a,b,u$. The $s$-matching has at least $\xi n$ edges. Each of the other three shadows on its two internal axes has density at least $\xi$, and their relabellings are independent of one another and of this matching. Thus $\mathbb E\sum H_s\ge \xi^6 n^3$ by using independent $q,z$ after the matching. For a fixed $a,b,u$ the four matchings around the rectangle are independent relabelled partial bijections. Expose all permutations except one internal incidence. Each successful page prescribes an agreement of the unused uniform permutation with a fixed partial bijection, by propagation around the other three sides. Consequently $\Pr(H_s\ge l)\le1/l!$ by a union bound over $l$ prescriptions. Choose $J$ so $\sum_{l>J}1/l!<\xi^6/4$.

A transposition of an internal permutation changes the clipped sum by at most $4n^2$. For any one prescribed value of an internal vertex, at most $n^2$ assignments contribute, before or after the change. Indeed fixing $p$ or $w$ determines the other by the $s$-matching, while fixing $q$ or $z$ leaves the $s$-matching and one internal vertex. At most two values change, and removing or inserting a page changes the clipped sum by at most one. Exposing the images of the eight independent permutations, the next alternatives couple by a transposition, so bounded differences give failure probability $\exp(-\Omega_\xi(n))$ for a threshold $\gamma=\xi^6/2$. This proves (2) by a union bound. The conditioning also shows that we can reserve all output permutations for later use.

## 3. Two pages and physical loads

Give a second page the endpoint $t$, common output sets for $a,b,u$ and its own four internal sets. The incidence permutations are independent across all eight tables. The endpoint sets may be identical, with the two roles still using independent permutations. Use disjoint sets for distinct internal roles on the same part, and for the three common roots versus each other and the endpoint sets. Take $s\ne t$.

Retain at most $J$ realizations at each key in each page in temporary output coordinates, taking exactly the clipped count in (2). Reserve the three root permutations in the second page. For each fixed endpoint pair the expected number of agreements on all three root vertices, conditional on the lists, is at least $\gamma^2 n^3$ once (2) holds. This is the product of the two totals divided by the product of the three root set sizes. A transposition in a reserved permutation changes at most $2n^2$ summands by at most $J^2$ each. The same concentration argument gives at least $\gamma^2 n^3/2$ agreements simultaneously for all pairs with probability tending to one.

At fixed $s,t$ each agreement gives an injective diagram. An entry at $s$ fixes $p,w$, allowing at most $n^2$ pages, each with at most $J$ partners. Any entry at $a$ or $u$ on its page fixes one of $p,w$ and one of $q,z$, allowing at most $n$ pages. An entry at $b$ fixes $q,z$, leaving at most $n$ choices on the matching at $s$. The bounds on the second page are identical. Over all endpoint pairs, a fixed entry fixes two internal coordinates on its page. The two remaining coordinates determine that entire page and then the three keys. For a fixed key the other page has at most $n$ choices over all endpoints by propagation from one internal coordinate. This gives the asserted total load for a fixed choice of the sets. Greedy deletion of overlapping proofs at fixed endpoints gives the linear disjointness bound.

## 4. A schedule on the cube

The eight slots of two pages form a cube after adjoining the missing edge between the endpoint slots. Number the slots of the first page $0,1,3,2$ in the order (1), and of the second $4,5,7,6$ in the same order. Adjacent slots in the cube differ in one binary digit. An ordinary edge denotes a shared vertex of the corresponding entries. Split edge $04$ into the prescribed endpoints. The three pairs of root slots are $15,37,26$.

On every part put ten coordinates in $\mathbb F_3$. A coordinate is specified by a set $S$ of layers and a subset $D\subseteq S$. In a layer $i\in S$, impose the following constraint on the three digits in the **fixed physical part order**, irrespective of which axis will later be the endpoint:
$$
                (v,v+d,v+2d),\qquad d=1_{i\in D}.                 \tag{3}
$$
Layers outside $S$ have no constraint at this coordinate. The following finite list suffices. Each digit in the table denotes a layer index.

| $S$ | $D$ |
|---|---|
| 12456 | 14 |
| 02357 | 07 |
| 01346 | 03 |
| 01267 | 27 |
| 23457 | 34 |
| 12356 | 35 |
| 13467 | 34 |
| 01567 | 07 |
| 02457 | 04 |
| 034 | empty |

We use three elementary facts about this list.

1. Each layer occurs in exactly six sets $S$.
2. Every three distinct layers belong to a common $S$ in which their $d$ values are not all equal. Separately, every pair belongs to a common set with different values.
3. Each $S$ induces a forest in the cube, including the edge $04$ if present.

For the pair assertion in item 2 the direct pair check is intended, since a single nonconstant triple need not separate every pair. The [finite checker](code/check_codex_eight_layers.py) verifies the list. An alternative schedule avoiding the search is to use one coordinate for each three-element set of layers, constraining precisely its three layers to the three steps $0,1,3$ over $\mathbb F_7$. Those steps have no nonconstant three-term progression. This larger schedule uses different size factors. The numerical factors in §1 use the displayed list.

To prescribe a diagram at any two endpoints, solve (3) **separately at each coordinate**. On the active layers the ordinary shared edges form a forest, and each component has at most one prescribed endpoint. Indeed reinserting $04$ does not create a cycle, so deleting it separates its endpoints whenever both were present. In each component, start at a prescribed vertex if present, or give one vertex an arbitrary value. Propagate using (3). Each step determines both other digits of the slot from one digit. Complete unused vertices arbitrarily. This proves consistency for all assignments of the endpoint digits. It uses no independence hypothesis on the three actual physical axes.

## 5. Realizing the schedule in copies of the given table

On a part of original size $a$ use vertices with the ten ternary digits, one free tag in $[5]$ and a local index in $[a/405]$. The size is $3^{10}\cdot5a/405=729a$. Call the vertices with a common ten-digit vector and tag a packet. In each layer the six constrained coordinates give $729$ triples of blocks, one per free choice of the six initial digits $v$ in (3). Each block is a union of $3^4\cdot5=405$ packets and has exactly its original part size. On each part these blocks partition all physical vertices. Fill the three blocks of each triple by one copy of $T$, with independent relabellings on its three axes and across all copies and layers.

The two layer tests have different functions.

* Two entries in different layers cannot share two vertices. At a coordinate separating these layers, two specified values on different parts determine the step $d$, which differs. This gives linearity between layers.
* A loose triangle in two or three different layers is impossible. At a coordinate constraining all its layers with nonconstant steps, the equalities at the three intersections between pairs of entries force the three steps to add to zero in $\mathbb F_3$. Indeed name the three entries by the pair of their intersection axes. The differences from the first to second axis and from second to third must add to the difference from first to third, which is twice the remaining step. Three binary digits sum to zero modulo three only when all are equal. A triangle within a layer stays inside one copy by disjointness.

Four distinct entries on at most seven vertices contain a loose triangle. With maximum degree two their intersection graph has at least five edges, hence a triangle. With three through a vertex a fourth through that vertex would give nine points, and otherwise it meets at least two of the three off that vertex. In either case take a loose triangle, on six vertices. The fourth entry meets it at least twice. Two distinct such intersections give two distinct triangle entries since the fourth entry shares at most one vertex with each old entry. These two old entries and the fourth form a loose triangle as well, since the mutual intersection of the old entries cannot be on the fourth. Thus all four entries stay in one copy. This proves the exact count assertion of §1 for arbitrary relabellings.

Finally arrange that every restriction inside one copy to any three of its packets has minimum degree at least $\xi n$ for a fixed $\xi>0$. Use a uniform random equipartition into the 405 packets independently on the three sides. For a fixed vertex expose its matching first on one opposite axis and then on the other. The expected number hitting a prescribed pair is at least $\delta n/405^2$. A transposition changes this number by at most two, giving simultaneous success with $\xi=\delta/(2\cdot405^2)$ by exponential concentration and the union bound. Fix such partitions. Keep independent uniform permutations inside each packet, separately for every copy and axis.

## 6. All pairs at once

For any prescribed endpoint packets choose the ten digits of all other vertices by §4, with the cyclic choice of axes appropriate to the desired comparison. Choose the free tags so that on each part all other vertices have mutually distinct tags different from those of the endpoints on that part. There are three roots and two endpoints on their common part, and four internal vertices on each other part. Equal endpoint tags or even equal endpoint packets cause no difficulty.

Each of the eight slots is now assigned a restriction to three packets in one copy in its own layer. These eight restricted tables have the minimum degree from §5 and independent incidence relabellings, even when the two endpoint packets coincide. Apply §§2–3. There are only constantly many choices of axis and ordered pair of packets. For each such choice take one fixed solution of the schedule. The probability of simultaneous success tends to one by the union bound, without assuming independence across choices. Fix these relabellings. The total load bound increases by at most a constant factor. The injective diagrams of §1 are obtained on the actual physical vertices. The multiplication of the number of copies is a fixed loss in density.

## 7. Typical and worst pairs after erasures

Let $D$ be a set of erased entries, possibly including those incident to erased vertices, and let $d_D(s)$ count erased entries incident to $s$. For each distinct same-part pair at least
$$
     c_\delta n^3 -
     C_\delta\left(n^2(d_D(s)+d_D(t))+n|D|\right)                  \tag{4}
$$
of its scheduled diagrams survive. In particular at some fixed positive fractional budgets on maximum lost degree and total loss, every pair still has distance exactly eight using surviving entries. If just the global loss is $o(n^2)$, discard from consideration the $o(n)$ vertices per part losing more than a sufficiently small fixed multiple of $n$. Every pair of other vertices still has distance eight in the surviving presentation. In addition every pair of surviving vertices of degree at least $\kappa n$ has distance at most **18**, for any fixed $\kappa>0$. Choose a remaining entry at each with both partners outside the exceptional lists and compare those two partner pairs. This costs $2+8+8$. At a fixed positive degree floor the conclusion also holds for a sufficiently small fixed fractional total loss depending on that floor.

For a bi-invariant target distance and arbitrary vertex labels, put $D$ equal to the entries with cyclic error greater than $u$. By the diagram bound and the total load of §3,
$$
             \max_i\Pr_{s,t\in i}\big(d(g_s,g_t)>8u\big)
                       \le C'_\delta\,|D|/|B| .                   \tag{5}
$$
The pair on each part is independent uniform and $u\ge0$. This gives the improved constant in the tail bound of [rigid free tables (1)](rigid-free-tables.md), also for arbitrary input tables of positive minimum degree. In particular, if every cyclic error is at most $u$, the diameter on each part is at most $8u$.

This construction deliberately makes short identities ubiquitous. It does not show that they occur at the same strength in the original $T$, and no count lower bound for $T$ follows from the substitution alone.

## 8. Unconditional examples without a loose triangle

The same proofs give a quantitative limitation without assuming a counterexample to BES. There are tripartite linear systems on equal sides $N\to\infty$ with no loose triangle, minimum degree $N\exp(-O(\sqrt{\log N}))$, and at least
$$
                      N^3\exp(-O(\sqrt{\log N}))
$$
injective eight-entry certificates at every ordered distinct same-part pair. In particular every finite distance between such generators is exactly eight. These systems have vanishing density.

First, the estimates above remain valid for $\delta=n^{-o(1)}$. In §5 the packet loss probability is at most $\exp(-\Omega(\delta^2 n))$ per degree test, with the packet count fixed. In §2 take $\xi=\delta/(2\cdot405^2)$, $J=\lceil 8/\xi^6\rceil$ and $\gamma=\xi^6/2$. The loss probability per endpoint is $\exp(-\Omega(\xi^{12}n))$ by the same transposition bound. The root comparison of §3 has failure probability at most $2\exp(-\Omega(\gamma^4 n/J^4))$ per pair. All these exponents are $n^{1-o(1)}$. Thus one can keep $\xi^{12}n^3/8$ agreements per pair as a lower bound, up to integer rounding. The clipped local load bounds continue to hold with this $J$.

For completeness take the elementary sphere construction of a progression-free step set. Choose $d\to\infty$, $B=2^{d+1}$, and the digits $0,\ldots,B/2-1$ in each of $d$ places. Among these vectors one squared norm occurs at least $(B/2)^d/(1+dB^2)$ times. Read those vectors as integers in base $B$. A relation $s+t=2u$ among them holds digitwise by absence of carries, and equal squared norms force $s=t=u$. Take $n$ an odd multiple of 405 between $3B^d$ and $4B^d$. Reduction modulo $n$ preserves the progression exclusion, and the number of steps is at least $n\exp(-O(\sqrt{\log n}))$. In the three copies of $\mathbb Z_n$ use $(v,v+s,v+2s)$ for precisely those steps. This is linear because 2 is a unit. A loose triangle would give three step values with the sum of two equal to twice the remaining one. All steps would coincide, impossible within a matching. The eight-layer construction gives the claim with $N=729n$.
