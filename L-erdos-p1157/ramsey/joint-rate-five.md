# Coupling the failed short selections with missing member angles

[COMPUTER-ASSISTED, provisional, high priority independent review] Uses the **revised** [all-size argument](all-six-five.md) including the seven-block nonfree cap in its §4, and the same hand inputs on the host side. The two local improvements below and a change of weights strengthen the missing fraction from $1/1225$ to $1/145$. No formal verification or priority claim.

## 1. Statement

In a tight component of a partial $S(4,5,n)$ on $m$ represented blocks with $A$ member angles, write $Z_*$ for the simultaneous count of [half requests §1](half-requests.md). Then
$$
                         5A\le 12m+10(Z_*-1).                       \tag{1}
$$
This is the [request forest (8)](request-forest.md) test with $\rho=24/29,\theta=5/6$. Using precisely the same component exclusions and host transfer as in all-six-five §1 gives
$$
 M\left(5(n-3)d-10-\frac{24}{29}(n-5)\right)
             \le\frac{78}{29}X+2Y.                                  \tag{2}
$$
Here $M$ is the block count, $d=5M/\binom n4$, and $X=\binom{k-1}2\binom{k}2N_k+(k-2)M/2,\ Y=\binom{k-1}2(2k-5)(k-2)M$ with $N_k$ the number of unordered sets of exactly $k\ge3$ distinct blocks spanning at most $k+5$ points.

For fixed $d_0>24/145$ and $1<\lambda<145d_0/24$, there exists $\delta>0$ such that at $d\ge d_0$ and all sufficiently large $n$,
$$
                     N_k\ge\delta n^5\lambda^k
                     \quad(3\le k\le\delta n^4).                     \tag{3}
$$
Indeed in all-six-five §8 replace the thinning threshold by $24/145$ and keep the two larger ranges unchanged. In a six-colouring with coverage at least $1-\eta$ for a fixed $0\le\eta<1/145$, any one largest class works simultaneously with
$$
                       1<\lambda<145(1-\eta)/144 .
$$
For fixed strength $t>4$ and block size $t+1$, all-six-five §9 gives the same threshold with $n^{t+1}$ in the count, $\delta n^t$ as the range endpoint, span at most $k+t+1$ and the common $(t-4)$-set guarantee through $k=n$. Use the intermediate link threshold $24\lambda/145<d_1<d_0$. This argument assumes coverage of $t$-sets. The linear quintuple problem is separate.

## 2. Two changes to the local proof

Retain the notation of all-six-five §§2–6. In particular $b=D+1$ for the full maximum star, $t'=m-b$ is the number of outside blocks, $a$ counts member angles within the star and $x$ counts crossing angles. The number of pure outside blocks is $p$. Their old mark lies in the support of the star. The other outside blocks are mixed.

**Coupled loss bound.** For a positive integer $s$ suppose for contradiction that $Z_*<s$. By the surviving root requests of all-six-five §4, $Z_*\ge 2p-t'$. Consequently
$$
       p\le P=\min\left(t',\left\lfloor(t'+s-1)/2\right\rfloor\right),
       \qquad x\le X_0=2t'+3P .
$$
As in that note, when the diameter $L$ of the projected tree is known and $L\ge D-2$, reduce $X_0$ to its minimum with $2t'+2P+\mathbf 1_{L=D-2}$. If the lower bounds on $p$ or $x$ violate these caps there is already a contradiction.

Each lost selection charged in a tracing discount $Q(t',h)$ ends in its own tight independent family meeting the suffix in at least $h$ blocks. Two such families share at most one block. The pairs they require in the suffix are disjoint as **pairs**, and none can be member angles. Exactly $A-a-x$ suffix pairs are member angles. Thus for $h\ge2$ replace this discount by
$$
     \min\left\{Q(t',h),\
       \left\lfloor\frac{\binom{t'}2-(A-a-X_0)_+}{\binom h2}\right\rfloor
          \right\}.                                                  \tag{4}
$$
Apply the same replacement with the smaller size $h-1$ in the path test when that test uses $Q(t',h-1)$. Preserve the restrictions on small $h$ and the zero discount for an empty suffix. This proof uses only independent families at the end of one growth. No joint identification between the families of two alternative growth orders is required.

For (1) take $s=\lceil(5A+10-12m)/10\rceil$ only if positive. At each full-star comparison a contradiction or a lower bound at least $s$ suffices. The resulting numerical slack for this test is a comparison **under the contrary hypothesis**. A positive computed slack alone does not rule out actual equality in (1).

**Distance saving.** If $w\le L<D$, the first leaf added to a diameter path joins an internal point of that path. Index its attachment by $i\in[1,L-1]$. At this step at most
$$
             (i-w+2)_+ +(L-i-w+2)_+\le L-w+1
$$
path vertices are at distance at least $w$ from the leaf, for $w\ge3$. The last bound follows from convexity in $i$ and the two endpoints. The ordinary leaf bound allows $L+2-w$. Complete the tree by adding leaves and use the ordinary bound at all later steps. Thus one saves at least one distant pair and hence **two** in the loss term $(b-w)(b+1-w)$ in all-six-five (6). Keep the better diameter cap at $L=w$. This change only uses known diameters.

Two checks at $m=9,w=5$ illustrate the improvements.

* At $(D,a,z,A,L)=(5,9,3,20,5)$ the test needs one item. Under $Z_*=0$ there is at most one pure block, giving $x\le8$. Hence all three suffix pairs are member angles. The direct tracing discount drops from three to zero, while the initial star already gives at least $3-2=1$.
* At $(D,a,z,A,L)=(7,18,11,22,6)$ the test needs two items. The tree is not a path, so the distance loss drops from twelve to ten. The suffix has one pure block, contributing at least one further item, and no tracing loss is possible.

## 3. Finite verification

The [runner](check_joint_rate.py) calls the same [base enumerator](check_eight_direct.py) and [tree arithmetic](check_tree_budget.py) with weights $(12,10,5)$ and both extra tests above. The legacy defaults reproduce the earlier coefficients. All three files use only the Python standard library and local definitions, with no supplied counts.

Use the clique bound for $2\le m\le5$. For $m\ge6$ and $D\le4$ use $5A\le10m\le12m-10$. For $6\le m\le8$ the prefix prune is now five times the upper bound on the doubled angle count at most $2(12m-10)$. The surviving terminal counts and the minimum slack in (1) are as follows.

| $m$ | $D$ | terminal representatives | minimum slack |
|---|---|---|---|
| 6 | 5 | 5 | 37 |
| 7 | 5 | 47 | 59 |
| 7 | 6 | 132 | 39 |
| 8 | 5 | 0 | – |
| 8 | 6 | 1679 | 71 |
| 8 | 7 | 1142 | 46 |

These are 20,367 retained keys over 32 layers and 3,005 terminal representatives. The latter yield 939 internal and 51,572 external credits. For $9\le m\le50$ there are 546 degree ranges with no negative comparison. At $m=10,D=7$ the full-star arithmetic can give zero. See §4 for a further check. For $51\le m\le99$ the smallest lower slack in the tail bound is 37 at 51. For $m\ge100$ the scaled slack in (1) is bounded below by
$$
         175\cdot12m-35\cdot5\cdot28m+
                  10(6m^2-170m-26\cdot175),
$$
by the same tail estimate as in all-six-five §7. This is increasing from 104,500 at 100.

## 4. Two independent hand checks

**A short certificate for two items.** For $D\ge5$ and $A\ge15$ we always have $Z_*\ge2$. This gives an alternative at both nine-block rows discussed in §2.

Look at the projected tree of the maximum root. If adjacent labels are incompatible, take the root with these two neighbours. They give a three-block tight prefix with only two member angles and no independent tight pair, so $Z=2$. If all adjacent labels are compatible and a path of three edges has different endpoint labels, use the root with the three edges. Among these four blocks the only missing angle is between the end edges, which meet in at most two points. Again $Z=2$ by all-six-five (5).

Otherwise each path of three edges has equal endpoint labels. A vertex of valence at least three cannot have a nonleaf neighbour, since two different choices of a first edge through this vertex would have to match the same last edge beyond the neighbour. A branching tree would therefore be a star. Its at least five distinct labels would be pairwise compatible, impossible since the complementary pairs on five letters form an intersecting family of size at most four. Indeed such pairs either all share a point or lie in a triangle.

This leaves a path alternating between two compatible triples. Take four consecutive edges without the root. Their blocks have span $4+5=9$ and five member angles. Consecutive edges are members by compatibility and each pair two steps apart is joined by a compatible bridge. The missing pair meets in two points. There is no independent tight family and again $Z=2$.

Any of these families can be taken first by tightness and nonmerger. The two requests have certificates of size at most four, allowed since $m\ge6$. Trace them separately. A failure at the final cutoff requires a maximal independent family $I$ with $2\cdot3>m-|I|+1$, so $c=m-|I|\le4$. Then $A\le\binom c2+2c\le14$ by the two-neighbour bound, a contradiction. This proves the claim without any arithmetic enumeration.

**A relaxed equality at ten blocks.** The state
$$
          (m,D,a,A,L)=(10,7,19,28,5)
$$
with tabulated $z=9$ has comparison zero in (1). In fact every realization of the five indicated parameters has $Z_*\ge5$. To see this, $x\ge8$ and $x\le 2t'+2p+1$ force $p=2$. Take $w=5$, so $h=3>t'=2$ and both pure blocks give at least one fresh request. The number of diametral pairs of the projected tree is at most four. With at most three pairs the direct bound credits at least $9-6=3$ initial items. The lower bound nine for $z$ is the §5 star table in all-six-five. It also follows directly from $z=54-3(B+u)$ here, as explained below.

If there are four diametral pairs, the two sides at the central edge have two endpoints each at distance two from that edge. There are only eight vertices. On either side the two endpoints have a common parent, so the two trivalent vertices each have two leaves and the two central vertices are bivalent. Thus the compatible adjacency count $u$ is at most eight. Each label is a matching of size at most three, giving $B\le6$. Hence $z=54-3(B+u)\ge12$. Even paying eight for the diameter leaves four initial items.

For the direct lower bound nine, $e=12-u$ and $e\le7-\max k_v$. If $\max k_v\ge4$, then the nonzero parts of the valence partition of six include a part at least three, and at least four parts are needed by the diameter. Only $(3,1,1,1)$ is possible, with $u\le9$. A four-edge matching would cover all eight vertices, impossible since the four nonleaf vertices are interior to a diameter and the valence-four vertex has two incident edges outside it ending in leaves. Hence $B\le6$ in this case. If maximum valence is three, there are at most two trivalent vertices by the same partition test, giving $u\le8$. A four-edge matching then gives $B\le7$ unless only two labels occur, which would force a path. Without such a matching $B\le6$. These cases prove $B+u\le15$. This excludes actual equality for the indicated state only. The five-block simplex does attain (1), with $A=10$ and $Z_*=0$.

## 5. Checks and scope

[Sampled completions](check_rate_witnesses.py) regenerate actual member angles by links, reorder pure blocks, check old losses against the newly created independent pairs and compute final counts by all subsets. On 150 completed examples of sizes 9–13, 60 have both pure and mixed steps, 12 change order, and 243 old requests disappear. The 1,220 comparisons use both the actual and forgotten diameter, with no assumed target or with target one more than the true count. The latter forces the contradiction hypothesis to be true and tests the resulting lower bound directly. The two-item lemma applies in 113 samples. These tests are separate from the proof computation.

The [combined runner](check_all_five.py) also checks the previous coefficients and the nine-block regression. Neither a maximum palette nor the optimal coefficient of the request forest is determined here. In particular a negative slack in a more aggressive relaxation is inconclusive about actual hosts.

