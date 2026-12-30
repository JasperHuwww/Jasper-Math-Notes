# Six covered blocks in a linear system

[PROOF, provisional hand proof] This is a deterministic complement to [random palette §8](steiner-random-palette.md). It uses neither colours nor a lower density assumption. The exceptional term is controlled by the actual four-block count. No maximal-host or priority claim is intended.

## 1. Statement

Let $H$ be a linear $s$-uniform hypergraph, $s\ge3$ fixed. A family is covered if each of its blocks participates in a loose triangle inside the family. Write $N$ for the number of four-block sets spanning at most $4s-5$ points, $\mathcal Q$ for the four-sets spanning $4s-6$ points (all pair intersections distinct), and $M$ for the number of covered six-block sets spanning at most $6s-9$ points. Put $L(E)$ equal to the number of loose triangles through a block $E$.

For a loose triangle $T$ choose one point private to each of its three blocks within $T$. Call this unordered triple of points $\omega$ a choice of outer points. Let $m_\omega$ count triangles having this choice. There are exactly $(s-2)^3$ choices per triangle. Then
$$
 \boxed{\quad M=
       \sum_{\omega}\binom{m_\omega}{2}
        +\sum_{F\in\mathcal Q}\sum_{E\in F}L(E)
        +O_s(N).\quad}                                              \tag{1}
$$
In a full $S(2,s,n)$ one has $L(E)=\binom s2(n-s)$ by choosing the two intersection points on $E$ and the point of intersection off it. In a triple system the second term is thus $12(n-3)|\mathcal Q|$ in the full case. For partial systems keep the actual triangle loads. These are counts of unordered sets. In a Steiner link apply (1) after removing the common set, and sum over the links. Each covered target with such a common set determines it uniquely because it includes a loose triangle in the link.

## 2. The part containing no counted four-set

We use two elementary facts. Given a loose triangle $T$, any further block meeting its union in at least two points creates a counted four-set. In a counted four-set every block belongs to some loose triangle by [the four-set classification](steiner-random-palette.md#4-all-four-block-targets-in-a-link-and-covered-five-block-targets).

Suppose a counted six-set contains no counted four-set. Two of its loose triangles cannot share two blocks. If they share one block $E$, the two added blocks each meet the first triangle only on $E$, with distinct meeting points. They meet one another outside the first triangle. Hence the five blocks span $(3s-3)+(2s-3)=5s-6$ points. The sixth block needs at least three old points, whereas it can meet each triangle in at most one. This is impossible. By coverage the six blocks therefore split uniquely into two disjoint triples of blocks, each a loose triangle. Their unions share at least three points. Every block meets the opposite triangle in at most one point. Thus there are exactly three common points, each private on both sides, one per block. In particular these sets have **exact** span $6s-9$.

Conversely two distinct triangles with a common choice of outer points and with no other common points give precisely this type. Indeed the only meetings between the two triples of blocks are a matching, so there is no mixed loose triangle. A counted four-set would require two loose triangles sharing two blocks.

The number of other pairs in the first sum of (1) is $O_s(N)$. For such a pair $T,T'$ there is a block of $T'$ outside $T$ meeting the union of $T$ twice. If the blocks are disjoint as families, use an extra common point in addition to the selected outer point on its block. If the two triangles share a block, take an unshared block of $T'$. It contains its own selected point of $T$ and meets a shared block at a different point. This gives a counted four-set. Given that four-set there are bounded choices for $T$, the outer points and the offending block. The other two blocks of $T'$ are determined up to bounded choices by their outer points and their points of intersection with the offending block. This proves the claimed error, including when a pair has several choices of $\omega$.

## 3. The part containing a counted four-set

Fix one such four-set $F$. Each of the two remaining blocks has at least one meeting point with the union of $F$, since it belongs to a loose triangle and has only one other new block available. If either has two such points, that block has bounded choice and the last block also has bounded choice by coverage. This accounts for $O_s(N)$ sets.

In the other case each new block meets the old union in one point. The two must meet each other outside that union and form a loose triangle with a common block $E\in F$, by coverage. They thus add $2s-3$ points, so $F$ must span at most $4s-6$ points. By linearity this is exactly the third type $\mathcal Q$ of the four-set classification. Conversely a loose triangle through $E\in F\in\mathcal Q$ with the other blocks meeting the old union just on $E$ gives a counted six-set. Here we require the intersections with the old union to be exactly the two respective singleton intersections with $E$.

Such a description is unique. Neither new block meets the rest in three distinct points, so neither can belong to a four-set of type $\mathcal Q$. Consequently $F$ is determined. The two different old meeting points then specify $E$. In the second term of (1) only $O_s(1)$ triangles per $F,E$ fail the test. A triangle using another old block has bounded choice on that angle. Otherwise failure gives a new block through two old points, fixing it up to bounded choices. The last block of the triangle is again determined up to bounded choices. This proves (1).

In particular, when $N=0$ the first sum is exact. In a regime with $N=o(n^3)$ the error is subcubic, but $n|\mathcal Q|$ need not be subcubic on that information alone. The weighted second term cannot simply be dropped.

## 4. A deterministic colouring consequence

Suppose a linear $s$-uniform host on $n$ points has $\Omega(n^2)$ blocks and at most $C n^3/B$ different choices of outer triples in the whole host, where $B\to\infty$. In every colouring with a fixed number of colours, one colour gives for each fixed $h\ge2$ at least
$$
                  \Omega_h(n^3 B^{h-1})                            \tag{2}
$$
covered sets of $3h$ blocks on **exactly** $3h(s-2)+3$ points. The colour can be the same for all fixed sizes. All triangles used in each set have a common choice of outer points. The assertion needs no restriction on the multiplicities of the pairs of outer points in the host.

Indeed a densest colour has $\Omega(n^3)$ loose triangles by the [graph triangle removal argument](steiner-perturbation.md#2-a-deterministic-family-with-controlled-overlaps). Use $m_\omega$ in this colour. For fixed $\omega$ and a fixed point outside it at most $O_s(1)$ of these triangles contain the point. Choose the selected outer point on its block. The two points specify that block, then the two other blocks have bounded choices as in §2. Hence one chosen triangle rules out only a bounded number of others by collisions outside $\omega$. Discard outer triples with $m_\omega$ below a sufficiently small fixed multiple of $B$, losing at most half the mass. On each remaining triple choose $h$ triangles with disjoint supports off the outer points in $\Omega_h(m_\omega^h)$ ways. The resulting sets have the required span, and each set has only bounded description multiplicity. Summing proves (2). The same proof works with only a specified sublist of $\Omega(n^3)$ monochromatic loose triangles carrying the given outer choices.

For example, on the nonzero vectors over $\mathbb F_2$ with the triples summing to zero, the outer triple of every loose triangle also sums to zero. There are only $O(n^2)$ possibilities. Thus $B=n$ is permissible for every fixed palette and for every dense block subfamily. In particular (2) gives $\Omega(n^4)$ monochromatic covered six-sets even if one forbids the use of Pasch cores in those six-sets. This example does not give a four-block Ramsey conclusion for arbitrary hosts.


## 5. Retention and random colour at six

[PROOF, provisional hand proof] Take $H$ a full $S(2,s,n)$ and retain each block independently with probability $w$, colouring each retained block uniformly and independently in $c$ colours. This section counts only covered targets. It completes the mixed calculation for this case in [random palette §8](steiner-random-palette.md). Set
$$
          u=w/c,\qquad \lambda=M c u^6 .
$$
Let $\mathcal B_F$ be the set of unordered pairs of additional blocks at $F\in\mathcal Q$ satisfying the exact singleton condition of §3. They form a loose triangle with one of its blocks. Write $b_F=|\mathcal B_F|=4\binom s2(n-s)+O_s(1)$. Remove all these uniquely represented outputs from the six-sets and call the remaining family $\mathcal R$, so $M=|\mathcal R|+\sum_F b_F$ exactly. Put
$$
       \Lambda_6=|\mathcal R|c u^6+
                  c u^4\sum_{F\in\mathcal Q}(1-\exp(-b_F u^2)).       \tag{3}
$$
The probability of no retained monochromatic covered target is
$$
                            \exp(-\Lambda_6)+o(1).                   \tag{4}
$$
When $\lambda=O(1)$ the number of successes in $\mathcal R$ plus the number of successful monochromatic retained cores with at least one successful pair in their own colour has a Poisson approximation of mean $\Lambda_6$. The attachment graph can have repeated vertices, so treating the pair tests as independent exactly would be unjustified.

### 5.1. Bounds away from the exceptional scale

First use all covered six-sets, with the estimates of [random palette (12)](steiner-random-palette.md). Given a successful first set, a distinct second set sharing exactly $j\ge1$ blocks has conditional success probability $u^{6-j}$. Thus the variance of the count is bounded by
$$
 \lambda\big(1+O_s(n^2u^5+n^2u^4+n u^3+n u^2+u)\big).             \tag{5}
$$
Here $M\gg n^3$ by the construction of [random palette §2](steiner-random-palette.md). As $u\le(\lambda/M)^{1/6}$ the relative variance tends to zero when $\lambda\to\infty$, since even the coefficients $n^2/M^{2/3}$ and $n/M^{1/3}$ are bounded. Also $\Lambda_6\gg\lambda/(1+n u^2)$ diverges in that case, since $nu^2=O(\lambda^{1/3})$. At $\lambda=o(1)$ use Markov and $\Lambda_6\le\lambda$.

For $\lambda\asymp1$, $u=O(n^{-1/2})$. If $nu^2\to0$, the error sum in (5) tends to zero and the generating function argument of [random palette §3](steiner-random-palette.md) applies to all successes. Here $\Lambda_6=\lambda+o(1)$. Two different pair hits at the same core give intersecting successful six-sets, whose expected pair count tends to zero by the same estimate, so marking only one hit per core has no effect on the limiting law. The preceding variance and ordinary Poisson arguments work for any nearly complete partial designs with the same six-set degree bounds. For $t>2$ and $\lambda\asymp1$ the lower bound $M\gg n^{t+1}$ in the anchored count already forces $nu^2\to0$.

### 5.2. The exceptional scale

It remains by subsequences to treat $\lambda\asymp1$ and $nu^2\asymp1$. Then $c=O(1)$, $M\asymp n^3$, $|\mathcal Q|=O(n^2)$ by the uniform lower bound on $b_F$, and $w\asymp n^{-1/2}$. The following degree bounds apply to completions of $j$ **blocks**, not points:
$$
 \begin{array}{c|rrrrr}
                   &1&2&3&4&5\\ \hline
     \mathcal Q     &O(n)&O(1)&O(1)&1&\\
     \mathcal R     &O(n^2)&O(n)&O(n)&O(1)&O(1)
 \end{array}                                                       \tag{6}
$$
For $\mathcal Q$ any pair in a core is an angle and the two other blocks each form a loose triangle on it. For $\mathcal R$ it suffices to improve the two- and four-given bounds of random palette (12). With four specified, if one new block meets the given union twice there are bounded choices for both. Otherwise each meets it only once and they must form a triangle with one old block, adding $2s-3$ points together. The old four must span $4s-6$ points or fewer, hence form a core. These are precisely the removed outputs. With two given, take a loose triangle through the first. If it contains the second, there are bounded choices for the triangle and $O(n)$ completions by the three-given bound. Otherwise there are $O(n)$ choices for the triangle and the second specified block gives a fourth, as required.

In particular in each row of (6), if $h$ is the size and $D_j$ the stated bound, then $D_j w^{h-j}=o(1)$ for $1\le j<h$. Test first just monochromatic retention of members of $\mathcal R,\mathcal Q$, without requiring attachments. The two expected counts are bounded. At any fixed factorial moment the total contribution of tuples with an intersecting pair is $o(1)$. Indeed place such a pair first, smaller size first. The second member has a proper nonempty intersection and costs $o(1)$ by (6). Every subsequent member costs a bounded factor using either its mean, the same partial-intersection bound or boundedly many entire subsets of the old union. This is an upper bound also when requiring attachments. Products of the individual probabilities of success before the attachment tests are dominated by the joint probabilities on distinct tuples, since overlaps reduce the number of independent retention tests and one common colour is required per connected component. Repeated entries in powers of the sum of means contribute $o(1)$ by the vanishing maximum probability.

### 5.3. Simultaneous hits on attachment graphs

One more exception on disjoint tuples must be excluded. A given pair of distinct **points** lies in the support of $O_s(n)$ cores. Either one block contains the pair, or choose a block through the first point in $O(n)$ ways and a block through the second meeting it, in bounded ways since the second point is not on the first block. Use (6). Thus disjoint tuples in which a specified core shares two distinct points with the union of all other members cost $o(1)$ in the moment sum. Choose that core last, at cost $O(n)c u^4=o(1)$. This exclusion prevents both arms of a required pair from having been exposed as members of the tuple.

For the other disjoint tuples condition on successful monochromatic retention at each member and fix their colours arbitrarily. In each required attachment graph the vertices are actual outside blocks and its edges are $\mathcal B_F$. Its maximum degree is bounded, since a block in one arm and the old triangle block give at most $(s-1)^2$ possible other arms. Delete all tuple vertices from these graphs. This changes the conditional probability of any hit by at most $O(w)=o(1)$, since only boundedly many edges are affected and none has both arms exposed. Distinct cores in the tuple have only boundedly many common attachment edges. Indeed for specified different old triangle blocks $E,E'$ the two new arms cannot both meet $E,E'$ each in a single shared point, as their meeting points on $E$ are distinct. One arm therefore contains two different points from $E,E'$ and has bounded choice. The other is fixed up to bounded choice by the triangle on $E$. Dropping all these common edges has cost $O(u^2)$.

For any sublist of the required cores, the total number of hits in the remaining graphs has mean $\sum b_F u^2+o(1)$ over that sublist. Its indicators have a bounded-degree dependency graph by joining edges sharing a vertex. There are $O(n)$ edges and the joint probabilities for distinct neighbours are at most $u^3$, even for equal target colours. Thus the sum of intersecting terms is $O(nu^3)=o(1)$ and the product error is $O(nu^4)=o(1)$. The same generating function proof as before gives probability $\exp(-\sum b_F u^2)+o(1)$ of no hit. By inclusion-exclusion the conditional probability of a hit at every required core is
$$
                      \prod_F(1-\exp(-b_F u^2))+o(1).
$$
All errors are uniform at each fixed tuple size. Multiplication by the initial probabilities and summation over the disjoint tuples proves that the factorial moments of the merged count differ from the powers of (3) by $o(1)$. The Poisson conclusion follows as in [random palette §7.2](steiner-random-palette.md). This proves (4). The full-design hypothesis in the exceptional case was used to bound the number of untested cores via $b_F\gg n$. No such uniform lower bound on $b_F$ has been assumed in the nearly complete case.


### 5.4. Removing completeness for the merged law

[PROOF, provisional refinement] In fact (3)–(4) hold for **nearly complete partial** $S(2,s,n)$ using the actual $b_F$ in every term. The ordinary variance proof and the small-$nu^2$ proof of §5.1 already work, since $b_F=O_s(n)$, $M\gg n^3$ and $\sum b_F\le M$. We give the changes at $nu^2\asymp1,\lambda\asymp1$. The argument keeps a small error from rare double hits separate from the cost of testing unmarked cores.

Write $l=\log n$. Call $F$ large if $b_F\ge n/l$. There are at most $O(n^2l)$ large cores, and the expected count of these before attachment tests is $O(l)$. Enlarge $\mathcal R$ to $\mathcal R'$ by adding all individual outputs of the other cores. Their combined expected count is bounded by $\lambda$. The probability that any such small core has two successful pair hits is $o(1)$. In fact the expected number of pairs of hits at these cores is at most
$$
          O\left(\sum_{F\ {\rm small}}c u^4
                    (b_F^2 u^4 + b_F u^3)\right)
             = O(\lambda(1/l+u)).
$$
The second term uses the bounded degree of the attachment graph. Replacing the merged terms of the small cores in (3) by their separate means also costs $O(\lambda/l)$ by Taylor's inequality.

For $\mathcal R'$ the degree bounds (6) remain valid except that the four-given bound becomes $O(1+n/l)$. Indeed unbounded choices there require precisely the prescribed four to be the underlying core. For a prescribed **large** core the bound thus remains $O(1)$. For two given blocks, the proof for $\mathcal R$ applies to its original members. In the added outputs, if both given blocks are in the core there are bounded choices for the core and $O(n)$ pairs. If one is in the core, there are $O(n)$ cores and bounded choices for a pair using the other block. If neither is in it, the two must form a triangle with an old block, which has bounded choice and lies in $O(n)$ cores. Thus $D_2=O(n)$. The one-, three- and five-given bounds hold for the entire family by [random palette (12)](steiner-random-palette.md).

For any fixed moment order $q$ we compare ordered tuples of distinct members of $\mathcal R'$ and large cores. Count core attachment requirements only where specified. The following bounds justify the simultaneous cutoff.

1. Tuples in which a large core and some other member share a block contribute $o(1)$ even **before** requiring attachments. Order this pair first, putting the large core first. If the second member is another core the proper overlap costs $O(n^{-1/2})$ by (6). If it is in $\mathcal R'$, overlap sizes one through three cost $O(n^{-1/2})$ in total, and overlap four costs $O(w^2)$ because the prescribed core is large. The first member and each subsequent member cost at most $O_q(1+l)$ by the degree estimates and the unmarked means. Thus any fixed power of $l$ is absorbed. The same bound on subsequent choices also allows arbitrary earlier overlaps among regular members.
2. Exclude also tuples in which a large core, disjoint in blocks, shares at least two points with the union of the others. Choose it last at cost $O_q(n)c u^4=O_q(1/n)$ as in §5.3. Again the other unmarked factors cost at most a fixed power of $1+l$.
3. For the remaining tuples condition on the colours and successes of the constituent sets before the attachment tests, even if some regular sets intersect. The argument of §5.3 gives the product of the required large-core hit probabilities with **additive error $O_q(n^{-1/2})$**. To see the rate, discarded edges cost $O_q(w+u^2)$ and in the differential equation for the generating function the error is $O_q(nu^3+nu^4)$ with bounded mean. Integrating between one and zero gives the stated rate for the no-hit probability. The inclusion-exclusion has bounded length. Thus even summation against the total unmarked weight $O_q((1+l)^q)$ of tuples leaves $o(1)$ error.
4. Only now discard tuples having intersections between distinct regular members. For the regular part an intersecting pair costs $O(1/l+n^{-1/2})$ by the new four-given bound and the other degrees. The remaining regular members cost $O_q(1)$ each. In the main term of step 3 the large cores are disjoint from all other members as block sets, so their unmarked probabilities factor, and they now carry the **hit factors**. Each sums to at most $\sum_F c u^4 b_F u^2\le\lambda$. Thus the small bound on a regular overlap need not absorb any power of $l$.

The powers of the sum of the individual marked means admit exactly the same omissions. Products of probabilities before marking are dominated by joint probabilities, and the main weights on the large cores include their hit factors for step 4. Repeats in these products are negligible since the total marked mean is bounded and the largest individual probability tends to zero. This proves convergence of the fixed factorial moments for the count using individual small-core outputs and marked large cores. The small-core comparison at the start then gives total variation convergence of the fully merged count and (4). In particular no rate of decay for the leave of the partial system has been imposed.


## 6. Finite tests

[DATA] [check_six_block_ledger.py](check_six_block_ledger.py) exhaustively classified the covered six-sets on 13 systems of block sizes three through five. It recovered 1,828 sets from the first type and 10,213 from the second with no duplication. It checked the bounded-completion condition on 59,181 remaining outputs, the four-set charge for 14,082 damaged pairs and the discarded tests for 78,162 triangle choices at a core. Three systems of five triangles on common outer points had $N=0$ and exactly ten six-sets each. The order-15 binary system gave 1,680 sets of the first type and 10,080 of the second, with 105 exceptional sets. In the attachment tests there were 181,484 shared edge checks on ordered pairs of disjoint cores and 56 strict mergers in 650 retention and colour masks at six. An independent mask seed keeps the selected test hosts fixed. These checks do not certify the limiting laws.

