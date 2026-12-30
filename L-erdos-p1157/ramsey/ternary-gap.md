# A strict half-density gap by a simultaneous ternary comparison

[PROOF, provisional hand proof for independent audit] The three pivot counts are used on the same cells. The host consists of three **separate** parts, even when its operation is a Steiner operation. The application to a nontransversal Steiner host requires an extra step.

## 1. Statement

Let $B$ be the coordinatewise product of any finite list of binary projective Steiner tables of orders $b_i=2^{d_i}-1$, with no bound on the number, dimensions, or repetitions. Write $n=\prod b_i$. Delete any cells, retaining a set $E$ of triples of density $p=|E|/n^2$. There are absolute constants $\epsilon,c>0$ such that if $p\ge1/2-\epsilon$, then for sufficiently large $n$ there are at least $cn^3$ sets of four different retained triples on at most seven points.

In particular this gives the two-colour cubic Ramsey assertion on all these tables, even with small fixed deletions. The all-fixed-palette result of [parallel fillings](parallel-fillings.md) already gives that consequence. Here the strengthening is to an arbitrary single set at slightly below half, with no hypothesis on the other colour. Neither arbitrary positive density nor a gap for general Latin squares is asserted.

## 2. Two kinds of failed angles

For a choice of pivot axis, say $Z$, take two uniform independent rows on the matching at a uniform symbol (using the **full** table). Let $Q_Z$ be the probability that the resulting two cells and the other two corners are all in $E$. Let $D_Z$ be the probability that the two cells are in $E$ and **both** other corners are missing. Repeated cells count in $Q_Z$. Use the analogous definitions with each other pivot, by writing the table in the other conventions.

If the four-set count is $o(n^3)$ then $Q_Z=o(1)$ and similarly on both other axes. Indeed nonrepeated successes use four different cells, of bounded multiplicity, and the repeated choices have probability $1/n$. By [half cap §§1,7](../half-cap.md), if also $p\ge1/2-o(1)$, all three occupancies are $o(1)$ from $1/2$ in normalized cut norm. These results have the partial Latin table as their input. In particular $p=1/2+o(1)$ and each $D_Z=o(1)$ as well. To see the last step, for each pivot value use the rectangle of its retained row and column endpoints. On this rectangle test the sign twice the occupancy minus one. Its sum is the number of ordered both-present pairs minus the number of ordered both-absent pairs, since reversing the pair interchanges the two crosses. The cut estimate summed over all pivot values proves $Q_Z-D_Z=o(1)$.

We establish the following independent comparison for the original **full** host. For every fixed $\delta>0$,
$$
 p\ge 1/3+\delta\quad\Longrightarrow\quad
          \max_{i=X,Y,Z}\max(Q_i,D_i)\ge c_0(\delta)>0.            \tag{1}
$$
This compares probabilities, including repetitions, at every order. Thus in particular all six errors cannot vanish at the half threshold. A contrary sequence to §1 with $\epsilon,c$ tending to zero would have $p\to1/2$ and all six errors tending to zero. This proves §1 from (1). A positive $D_i$ on its own is not a four-set conclusion.

## 3. Coupling all three pivots after the comparisons

Ignore order-one factors. For each of the six tests separately use the three rounds of [binary factors §1](binary-factors.md). The four-test form of [product steps §2](product-steps.md) is essential for the tests with two complements. In the chosen convention the uniform rectangle is
$$
          (x,y),\ (u,y),\ (x,v),\ (u,v),\qquad B(u,y)=B(x,v).
$$
The second and third cells are the specified matched pair. Both complementary memberships are imposed on the **other** cells in the same orientation. The comparison input is the abelian tetrahedron removal bound there, e.g. [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572#page=6). At $b=3$ there is nothing to remove. At $b\ge7$ the selected coordinates at each round are a single product of binary vector spaces. A positive success probability $\eta$ **after** the three rounds implies one at least $\Phi^{\circ3}(\eta)$ before them for the same four tests, with the fixed nondecreasing function $\Phi>0$ of product steps (4), decreasing it to at most the identity if needed. No constants depend on the input factorization.

In each factor of order $b$ the final law is the following mixture. Use three axes, so a cell denotes the entire table triple.

* With probability $1/b^2$ take the constant array at a uniform triple $(x,x,x)$.
* With probability $(b-1)(b-2)/b^2$ take the constant array at a uniform off-diagonal table triple.
* With probability $3(b-1)/b^2$ take a uniform three-point block, then a uniform **ordered nontrivial** matched rectangle on its ternary subsystem.

This is precisely the final weight table in binary factors §2. In particular the middle branch does not discard the mass on off-diagonal trivial cells. Uniformity within the last branch holds because each nontrivial rectangle confined to a block determines that block, and each block has 18 choices. The Steiner operation on each of the three axes is the same when the other two are given.

Use the auxiliary table
$$
                 T=\{(a,b,c)\in\mathbb F_3^3:a+b+c=0\}.
$$
There is one joint random map of the nine cells of $T$ into the product host. For either constant branch use the indicated constant triple at all nine cells. For the last branch identify a uniform block with $\mathbb F_3$ by any bijection and use the following random maps on the three axes:
$$
         (a,b,c)\longmapsto
            (\lambda a+\alpha,\ \lambda b+\beta,\
                   \lambda c-\alpha-\beta),                       \tag{2}
$$
where $\lambda$ is uniform in $\{1,-1\}$ and $\alpha,\beta$ are independent uniform field elements. Interpret these coordinates on the chosen block. Make the choices independently across factors. There is no requirement that the three maps agree on a point with the same auxiliary name on two different axes.

Every fixed auxiliary cell has uniform image in the full product table. Indeed the constant diagonal branch gives marginal diagonal mass $1/b^2$. The active branch contributes another $(b-1)/b^2$ since three of the nine cells are diagonal. The remaining mass is uniform off the diagonal by the block incidence counts. More importantly, **for each** pivot, fixed ordered different cells sharing that pivot in $T$, and their two crosses, the images in that convention have exactly the final law of the corresponding comparison. In (2) the maps on any two axes have independent uniform translations. The common sign makes the difference of the two row values a uniform nonzero step, independently of the first row and column values. Thus one gets all 18 ordered nontrivial rectangles uniformly in the chosen subsystem. The constant branches are invariant under permuting the roles. The maps preserve taking crosses, since all component maps are defined axis by axis and preserve the table. These facts concern each marginal of the same experiment. No independence between different angles is needed. When all branches are constant, the nine images coincide. The repeated-cell convention handles this case exactly.

## 4. A nine-cell obstruction

Call an auxiliary cell marked if its image is retained. If a pair of different marked cells share one coordinate, an error means either both crosses are marked or both are unmarked. There are 27 unordered pairs to test, nine per pivot.

**Lemma.** A subset of $T$ with no such errors has at most three cells.

Identify $T$ with the plane on its first two coordinates. Split it into the three parallel classes $a-b=i$. Different points in the same class share no coordinate. Points in different classes share exactly one coordinate, since the four directions of the plane consist of the three axis fibres and this unused direction. For $p,q$ in different classes the two crosses are precisely the two points in the remaining class other than the collinear completion $-p-q$. Indeed keeping the common coordinate and taking the remaining value on its line gives the completion. Each cross instead uses an endpoint value on each of the two distinct other axes, so it is in neither endpoint's unused class and is off that line.

If two classes have marks the third must also. When all three are occupied, each class has size one or two, since it must give exactly one of the eligible crosses for a pair in the other classes. If two classes have two marks each, the collinear completions of their four pairs cover the entire third class: two two-element subsets of the additive group of order three have full sumset. The number of available marked crosses cannot stay equal to one for every excluded point of that third class. If just one class has two marks, the unique pair from the other two classes must have its collinear completion among the two marks. These three collinear marks violate the rule on pairing that completion with either of its two partners, since the remaining class has just its excluded point. This proves the lemma.

Let $M$ be the number of marks. Its expectation is $9p$. The error event therefore has probability at least $(9p-3)_+/6$. By the union bound one of the 54 tests in §3 has success probability at least $\delta/36$ in the reduced law when $p\ge1/3+\delta$. Transferring that one test back gives (1) with $c_0(\delta)=\Phi^{\circ3}(\delta/36)$. The factor 54 counts the two kinds of error separately on each unordered pair. One fixed ordering suffices per pair.

## 5. Extra factors and the single-set distinction

[PROOF] One may adjoin any further table from a family with the uniform square bound in each of the three pivot conventions. Indeed the only comparison needed there replaces the uniform rectangle by a common uniform cell. If an event on four arbitrary tests has positive probability after this replacement then the intersection of the four tests on that coordinate has positive density, after conditioning on a positive proportion of the outside outcomes. Use the square bound on this intersection and average as in product steps (4). In the simultaneous comparison use that same common uniform triple on the nine cells. The resulting statement has constants depending on the additional family. Examples include bounded-order products of Steiner factors covered by [cyclic subsquares §5](cyclic-subsquares.md), and group tables under [product steps §1](product-steps.md). For the latter, permutations of the three axes of $ab=c$ still give an isotope of the same group table by inversions and possibly the opposite product, itself isomorphic by inversion.

[DATA] [Finite checks](check_ternary_gap.py) compare the joint experiment with the claimed marginal laws at orders $3,7,15,31$. The totals are 4,808 maps, 11,196 point atoms and 519,264 angle atoms in 432 oriented comparisons. Among the 512 subsets of the plane, the error-free counts by size starting at zero are $1,9,9,21$ for all three pivots and $1,9,18,24,27,9$ for two fixed pivots. In particular two pivots alone permit size five.

For a transversal family on a single point set, colours of the endpoints in the three vertex parts need not be constant on an auxiliary axis. In the relaxation assigning a class to every axis vertex, mark only cells with three different classes. Require one marked cross when the matched cells have the same ordering of the classes and zero for the opposite ordering. Over $3^9$ class assignments and all permitted masks, size six occurs 18 times and is maximal. Indeed labelling each axis identically by its three values and marking all six rainbow cells works. The relaxation alone cannot give the three-mark conclusion above. The additional argument in [projective gap](projective-gap.md) addresses the separate class-location issue.
