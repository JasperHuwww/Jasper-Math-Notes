# The shortest derivation of every missing triple, on a single substitution

[PROOF, provisional hand proof] The inputs are [shortest relations](shortest-relations.md) for the spherical reading and [flexible layers](flexible-layers.md) for prescribing physical values. The statements include triples chosen after seeing all actual entries. A derived equation is not an assertion of membership in the table.

## 1. Four sharp lengths

For a partial Latin table $T$ on $X,Y,Z$ put one free letter at each vertex and one word $xyz$ at each actual triple. The cost of a target is the least number of conjugated words or inverses multiplying to it in the free group, possibly infinite. In the abelian version take integral combinations of incidence columns with their $\ell^1$ cost. For the two target types the following are universal lower bounds.

| Target | Group cost | Abelian cost |
|---|---:|---:|
| $st^{-1}$ for $s\ne t$ on one part | 8 | 6 |
| $xyz$ for $(x,y,z)\notin T$ | 7 | 5 |

The first row is [shortest relations §§2–5](shortest-relations.md). For the second row, draw a trivalent vertex for the inverse target in the planar pairing of that note. Take the component containing it in a minimum drawing. The graph is cubic, bipartite, with the three edge colours in cyclic order on one side and reversed on the other. The target costs no actual slot. Two parallel edges between actual vertices permit cancellation by pair uniqueness and smoothing. In the case of three parallel edges the entire component would consist of those two vertices. If two parallel edges meet the target, their opposite slot is an actual triple agreeing with the target on two parts. It differs on the third. Removing the two vertices and joining the other stubs gives a proof of a same-part difference with one fewer actual slot. Equivalently compare the target directly with this actual word at cost one more, cancel their common subword and use the first row. That last argument already suffices to exclude a cost below seven. In the absence of parallel edges Euler's bound in shortest relations (1) requires at least eight graph vertices including the target.

In the integer case pair copies of inverse letters separately on each axis after adding the negative target. The same argument works without planarity using the abelian first row. A simple cubic bipartite graph has at least six vertices. Thus a proof with fewer than five actual slots is impossible. The lower bounds are valid also for the cost of recovering an actual triple after removing it.

At either minimum for the second row, a drawing with two parallel edges at the target is impossible by smoothing, which gives a same-part difference using just the remaining actual slots. To see the saving directly, cut out the two disks at the parallel edges and use the two other stubs as the two ends of the difference. Their names are different and the intervening parallel arcs carry identical names at their two ends. Smoothing preserves planarity by contracting one of the parallel edges and dropping the resulting loop. The other slots still have the prescribed rotations. Thus at seven the shape is the cube by the alternating square faces of shortest relations §3, and at five it is $K_{3,3}$ by degree. This shape assertion concerns a pairing of occurrences. We do not need a general assertion that the physical names in a minimum pairing are all distinct.

## 2. Attainment and local loads

For any positive minimum-degree input as in [flexible layers §1](flexible-layers.md), take the following four patterns simultaneously, including the three choices of split axis. Use their proper edge colours as parts of the physical variables. Graph vertices are triple slots and graph edges are the shared variables.

* In the cube and in $K_{3,3}$, delete one slot, keeping its incident variables as the three prescribed roots. Call this a punctured diagram.
* In the same two graphs, split one graph edge into two prescribed roots, one at each endpoint. Keep all slots.

Use the coordinate edge colours on the cube, and colour the edge $ij$ of $K_{3,3}$ by $i+j\bmod 3$. The bipartition signs give the asserted integer identities. For the cube the spherical rotation gives the group version by the disk construction of shortest relations §2. For the puncture restore the missing vertex as the target. For a split use the bivalent target on the split edge.

In one resulting partial Latin table **all four bounds in §1 are attained simultaneously**. With $n$ denoting the input size after trimming, the following lists are available at every assignment of the roots, including every triple actually present. All displayed points are physically distinct. Each list at a present triple avoids that triple since none of the seven or five slots contains even two roots.

| Diagram | Roots | List size at least | Load at one entry touching a root | Load at one other entry |
|---|---|---:|---:|---:|
| Punctured cube | $x,y,z$ | $c n^2$ | $O(n)$ | $O(1)$ |
| Punctured $K_{3,3}$ | $x,y,z$ | $c n$ | $O(1)$ | $O(1)$ |
| Split cube | $s,t$ | $c n^3$ | $O(n^2)$ | $O(n)$ |
| Split $K_{3,3}$ | $s,t$ | $c n^2$ | $O(n)$ | $O(1)$ |

The lists are for individually prescribed roots. In particular each target has $\Omega(n)$ proofs disjoint even in the nonroot vertices. The same table has every loose triangle and every four-set on at most seven points in individual copies of the input, with counts multiplied by exactly the number of copies. At every **actual** entry one can restore the deleted slot and thus obtain both closed shapes on distinct physical variables, keeping that very entry. This yields at least $\Omega(n^4)$ closed cubes and $\Omega(n^3)$ closed $K_{3,3}$ diagrams when the density is fixed. These orders include no unintentional coincidences.

## 3. Check of the sparsity and load hypotheses

Both graphs are simple triangle-free and have no cut smaller than three. For the last fact a smaller shore of at most four vertices induces at most $\lfloor t^2/4\rfloor$ edges for shore size $t$. Both graphs are bipartite. The split roots are at distance at least four in slots by the girth. In the punctured graph any two root slots were distinct neighbours of the deleted vertex, hence are not adjacent, and the roots have different axes. This is precisely where a path of length three must be permitted.

For any nonempty set $L$ of remaining slots, let $t=|L|$ and let $q(L)$ count the distinct **nonroot** variables they use. For the puncture at $v$,
$$
             2(q(L)-t)=t+|\partial(L\cup\{v\})|-3 .                \tag{1}
$$
This follows by counting graph edges incident to the enlarged set and subtracting the three root edges. For the split at $a$,
$$
             2(q(L)-t)=t+|\partial L|-2\,1_{a\text{ touches }L}.    \tag{2}
$$
All cuts are in the original graph. Thus any proper nonempty set of remaining slots has $q(L)-t\ge1$ and in fact at least two if $t\ge3$. At $t=2$ this latter bound also holds since no two root slots are adjacent in the remaining graph and each slot has at least two nonroot variables. At $t=1$ the difference is one or two according as the slot touches a root or not. For the full set the respective differences in table order are $2,1,3,2$.

For any subset of nonroot variables take all slots completed by the subset together with the roots. Its size minus the number of completed slots is at least the corresponding $q(L)-t$, with an empty slot set handled directly. This proves condition 3 of flexible layers. If the subset contains all the nonroot variables of a particular slot, that slot belongs to $L$. Hence the bound for $k(S)$ there is at least one at a root slot and at least $\min(2,d)$ at any other slot. Equation (1) of that note gives exactly the load bounds in §2. The same proof works for a puncture in any fixed simple triangle-free properly edge-coloured cubic graph with three-edge-connectivity and at least six vertices, as a statement of physical realization. The integer reading requires bipartiteness, and the group reading here uses the spherical rotation.

## 4. Erasures, pins and metric labels

Write $N\asymp n$ for the largest resulting side and $D$ for an arbitrary set of erased entries. For prescribed roots $R$ all lists other than the punctured $K_{3,3}$ retain at least
$$
             N^d\left(c'-C\sum_{v\in R}d_D(v)/N-C|D|/N^2\right)    \tag{3}
$$
realizations, using the corresponding exponent $d$ from §2. For the five-slot list the internal load bound gives only $C|D|/N$ in the last error. In fact deleting all the **scheduled** five-slot realizations at one triple can cost only $O(N)$ entries after trimming its list to $\lceil c n\rceil$ elements. This observation alone does not bound the cost to destroy every possible proof. Formula (3) for the cube ensures that after any sufficiently small fixed fractional erasure, every triple outside $O(|D|/N)$ exceptional vertices still has a proof of length seven, with linear disjointness. At fixed small maximum lost degree and total loss this holds for all triples.

For an arbitrary group with bi-invariant distance write $b(x,y,z)$ for the cyclic product error. The seven-slot inequality for the proofs gives
$$
 \Pr_{x,y,z\ \mathrm{independent}}\big(b(x,y,z)>7u\big)
           \le C'\Pr_{\text{actual entry}}\big(b>u\big)              \tag{4}
$$
for $u\ge0$. Indeed discard the actual entries of error greater than $u$ in (3) and average the lost degree over each root. The same conclusion at factor five in any abelian group follows from the more precise total load observation in §5. For each missing triple the linear factors seven and five in the **maximum** error comparison are sharp by the corresponding word or integral norm truncated at that cost. For one vertex pinned on each of two parts, the seven-slot test bounds the error at the resulting pinned pair and an arbitrary third vertex without a passage through a different actual entry.

## 5. Total loads and limits of the reduction

For each diagram with exponent $d$, the total load of a fixed entry over **all** assignments of the $r$ roots is $O(n^{d+r-2})$. This holds even without randomness. Freeze the slot of the entry, view roots as free stubs, and ignore packet and other injectivity requirements. The remaining graph on slots is connected and retains at least one free root stub. Indeed deleting two vertices in either graph leaves it connected, and deleting one vertex and one edge also does. One way to see the first assertion for a cubic three-edge-connected graph is that each component would need at least three boundary edges, leaving exactly two components and two nonadjacent deleted vertices. Each deleted vertex meets both components by absence of a cut vertex. Placing each on the side where it has two neighbours would give a two-edge cut. For the second assertion a bridge after a vertex deletion would give a side with at most one neighbour of the deleted vertex and hence a cut of size at most two.

Use a spanning tree rooted at a free stub. Assign everything except its tree edges and that stub, solving by Latin uniqueness from the leaves and lastly at the root slot. Of $u+r$ original variables three were fixed, and each of the $e-1$ remaining slots recovers one variable. Thus the exponent is $u+r-3-(e-1)=d+r-2$. In particular the five-slot list has load $O(n^2)$ over all triples, proving the abelian assertion of §4 by averaging. A list of linear size at one target can coexist with bounded total load per proof query under uniform sampling of targets.

All constants here are fixed for a prescribed list and degree floor. If the input degree is $n\exp(-O(\sqrt{\log n}))$ on equal sides, use the same power loss in each lower bound by flexible layers §1. Taking the sphere example of [eight layers §8](eight-layers.md) and allowing the new divisibility gives such systems **without any loose triangle**. Thus even complete seven-slot and five-slot coverage of the Cartesian product at these slightly reduced rates need not imply a triangle. At fixed positive density a failure of BES would furnish the stronger systems of §2 by pruning. None of the derived missing triples is being added as an actual entry.

## 6. Changing the exact minimum at a linear family of actual triangles

Combine the construction above with the selection in [five and seven §§2,4,5](five-seven.md). Use fixed positive input minimum degree, write $B$ for the substitution and $N$ for its largest side. Fix $\epsilon>0$. Take **any** family of at least $\eta N^3$ missing targets in $B$, for fixed $\eta>0$. One can find $\Omega_{\delta,\epsilon,\eta}(N)$ targets in this family, disjoint including all their existing pair owners, and delete at most $\epsilon N^2$ entries, retaining those owners. At the selected triples the integral cost changes from five to seven and the group cost stays seven. Each retains $\Omega(N^2)$ injective seven-slot proofs with $\Omega(N)$ disjoint outside the roots. Each had $\Omega(N)$ internally disjoint five-slot proofs before deletion.

Indeed use the scheduled seven-slot lists throughout. At the target $q$ its own $D_q$ from five and seven §2 destroys at most $O(|D_q|)$ scheduled seven-slot proofs, since only slots away from the roots can be hit and those have bounded load. The sum of these losses is $O(N^4)$ without **any** cube count assumption. Thus at least half the targets still have $\Omega(N^2)$ scheduled proofs in their own deletion experiment. Sample uniformly among them, with atom bound $O_\eta(N^{-3})$. The proof of five and seven §4 now uses $\lfloor\kappa N\rfloor$ samples. Its single-entry deletion probability and protected-point probability are both $O_\eta(1/N)$. This proves the claim, including the disjoint proofs by the singleton bounds of [flexible layers §4](flexible-layers.md).

When $\mathcal N_B=o(N^5)$ we can also require maximum lost degree at most $\epsilon N$. The single-sample normalized squared-degree sum has mean $O_\eta(\mathcal N_B/N^5)$ by (2) of five and seven and the uniform atom bound. Apply the band argument there. By [layer counts](layer-counts.md), the hypothesis holds if $\mathcal N_T=o(n^5)$. Taking $\epsilon$ sufficiently small in this version preserves the exact group length eight and integral length six at **all** distinct same-part pairs, and the exact group cost seven at **every** missing triple, by (3). At most $O(\epsilon N^3)$ targets can lose half their scheduled five-slot list by §5. In particular we are changing the integral minimum at many specified targets while the shortest lengths on the other tests are retained.

We may take the targets to be meeting triples of actual loose triangles. A positive-density partial Latin system supplies $\Omega(N^3)$ such triangles by graph triangle removal on its three shadows, subtracting the actual entries. All chosen triangles can also be required in any one fixed copy of the input, using removal inside it. Thus **if BES fails**, subject to [ordinary scarcity §1](ordinary-scarcity.md) for the maximum-degree version, there would exist dense free systems admitting this change at a linear family of disjoint loose triangles while keeping the three universal length tests. Freeness is inherited by deletion. This does not claim that such dense free systems exist.
