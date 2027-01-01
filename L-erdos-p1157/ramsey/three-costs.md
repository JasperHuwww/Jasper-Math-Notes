# Prescribing binary, integral and word costs at the same target

[PROOF conditional on graph triangle removal and the cited local counts, provisional, priority independent review] A private central commutator lets us keep the word lower bound even when a shorter integral certificate is deliberately supplied. We combine the two different ten-entry constructions of [ladder lengths §6](ladder-lengths.md) and [grid lists §§1–4](../grid-lists.md).

## 1. Statement

Let $T$ be a partial Latin table on three $n$-sets, of density $d=|T|/n^2$ bounded below by a fixed positive constant. Use $K=\mathcal N/n^4$ with the ordinary ordered cubes including repetitions, and assume $K=o(n)$. Let $\epsilon>0$ be fixed. Take a fixed finite list of demands
$$
                     B\le I\le W
$$
where $B$ is a finite odd integer and $I,W$ are odd integers or infinity. We prescribe **all three minima at one and the same missing triple**, using the binary and integral incidence problems and the unpinned conjugated cell words. The target word for $(x,y,z)$ is $xyz$. Either of the following demands is allowed.

* At arbitrary fixed positive density take $B\ge23$. Prescribe any one pair of the target to have an actual owner after deletion. Both other pairs are absent in the resulting table.
* If $\liminf[d^2(1-d)^2-d(1-2d)]>0$, take $B\ge33$ and require all three actual owners after deletion.

In one subtable obtained by deleting at most $\epsilon n^2$ entries, each demand is met by $\gg n^3/K$ distinct originally missing triples. Each family has a subfamily of $\gg n$ disjoint targets including their surviving owners. These linear subfamilies may be disjoint across the list. At each retained target there are $\gg n^2$ injective ordered shortest certificates at **each finite minimum**, improved to $\gg n^3$ for the three-owner case. For words the certificates are explicit substitutions of relators, with multiplicity counted by the ordered physical occurrences, without counting different conjugations of the same occurrences.

In particular, under the second density condition a single small deletion can give $(33,35,37)$, $(33,35,\infty)$, $(33,\infty,\infty)$ and $(33,33,33)$ on four separate families with all pairs covered. These are sufficient length ranges. The assertions about minima apply to the thinned table only. No relation between these costs and the existence of the fourth edge is inferred.

## 2. A central test for the integral puncture

Use two copies of the following five slots sharing just $x,y,z$, all other names private:
$$
          (a,b,c),(d,e,f),(x,b,f),(d,y,c),(a,e,z).                 \tag{1}
$$
Remove $(a,b,c)$ in the first copy. Its three names form the boundary. All other names are internal. The graph linking the nine slots through internal names is connected bipartite. Indeed the full copy connects each center to all three spokes, the punctured one connects its remaining center to its three spokes, and the three pairs of corresponding spokes are joined at the roots. Give the two sets of spokes opposite signs. Thus the binary and integer projections of this piece act as one boundary slot with a common coefficient on its three stubs, using nine entries per unit of absolute coefficient.

Here is the stronger property needed for words. In **any** proof of an exterior word with no internal names, allowing arbitrary conjugators, the net signed coefficient at every slot in this piece must be zero, provided no other relator uses a private name. This property concerns net counts, not a ban on using a relator in canceling pairs.

Use the integral Heisenberg group with multiplication
$$
          (u,v,w)(u',v',w')=(u+u',v+v',w+w'+uv').
$$
In the full copy assign $e=(1,0,0),b=(0,1,0)$ and, as in [grid lists §4](../grid-lists.md), put
$$
   x=z=1,\quad d=b e^{-1},\quad a=e^{-1},\quad
   c=b^{-1}e,\quad f=b^{-1},\quad y=e b^{-1}e^{-1}b .
$$
All five relators are the identity and $y=(0,0,-1)$ is central of infinite order. In the punctured copy put all six center letters equal to the identity, **including all three boundary names**. Send everything else outside the piece to the identity. Exactly one remaining relator, the punctured copy's $(d,y,c)$, has nonidentity image $y$. Conjugation cannot change it. Thus the net signed count there is zero. Abelianize the original proof in the free letters. Each internal name occurs twice, so connectedness propagates this zero to all slots. This argument remains valid in a larger diagram containing other proofs of the boundary relation.

The physical supply at an arbitrary dense mark follows from [grid lists §§1–3](../grid-lists.md). For completeness the two key counts there are a total $\gg n^4$ and a sum of squares of all private-position counts at most $6Kn^4$. The first uses two applications of graph triangle removal, first on the shadows and then on the graph on $a,e,(b,d)$ with the first two parts blown up by $n$. In the second graph, the triangles with $c=f$ have total $\gg n^5$ after blowup and no edge in more than $n$ of them. The second count uses [five and seven (2)](../five-seven.md) and its rotations and reflections. At every target of multiplicity $H\ge cn$ with sum of squared private counts at most $CKH$, any $r$ exclusions of private vertices kill $O(\sqrt{rKH})$ choices by Cauchy. These targets carry $\gg n^4$ choices after removing actual targets by the total-square bound. Thus almost every entry has diverging reserves in the sense of [ladder lengths §1](ladder-lengths.md), in the prescribed center role. This is the integral ten-entry pattern. The binary ten-entry pattern there has a different graph.

## 3. Three parallel choices for one slot

Call the incidence of a single boundary triple the unit to be realized. Use these elementary punctures, always with new internal names. The increment is the number of proof slots minus one.

* The binary ten-entry pattern of ladder lengths §6 has increment eight. It passes a binary unit and forces zero integral amplitude.
* The integral ten-entry pattern of §2 has increment eight. It passes a binary or integral unit and forces zero amplitude for the integral projection of a word proof.
* The fourteen- and eighteen-entry patterns of ladder lengths §§1–5 and the $4k$ ladders for $k\ge3$ pass a unit in all three problems. Together they realize every even increment at least ten, by at most two successive replacements as in ladder lengths §7.

Every piece carries only a single possible coefficient on its boundary by the internal degree-two equations. Successive replacements can be made at any slot in the current piece. In the new internal equations the inserted piece contributes its boundary coefficient at each old name of that slot. Thus a nonzero amplitude must traverse all levels. In the binary problem it costs all final slots. In the integral problem it costs at least that many times the absolute amplitude whenever it is possible. In the word problem use the net signed counts from abelianization for the same lower bound. If a binary-only or integral-only piece is needed to prevent word transmission, place it **last**, so the private-name test at that piece is unaffected.

For any even increment $h\ge16$ we can make each of three types of realization with exactly $1+h$ entries:
1. For a word realization use the third option above.
2. For an integral realization with zero word amplitude, first add $h-8$ by the third option when $h\ge18$, then replace a slot by the integral ten-entry puncture. At $h=16$ use two successive integral ten-entry punctures. Vanishing of the inner coefficient forces vanishing of the outer one.
3. For a binary realization with zero integral amplitude do the same, using the binary ten-entry puncture last. For $h=16$ the first increment can again be the integral ten-entry puncture.

At a forced slot of an initial word diagram of length $l$, omit that slot entirely. In parallel install the binary realization with $h=B-l$, the integral realization with $h=I-l$ if $I<\infty$, and the word realization with $h=W-l$ if $W<\infty$. These parallel choices have no common names beyond their common boundary. Even repeated finite costs can use separate realizations. No slot of an elementary puncture uses two boundary names, by linearity of the full pattern. This property persists under substitution, so parallel pieces remain linear.

Suppose that in the initial diagram the binary proof forces all $l$ proof coefficients to be one and in the integral problem the same slots are forced up to their specified signs with absolute values one. The lower bound in the binary problem is then
$$
                       (l-1)+(1+B-l)=B .
$$
Indeed the parallel amplitudes sum to the missing slot coefficient and one must be nonzero. Over the integers the binary realization is unavailable for any nonzero amplitude, giving the lower bound $I$ or impossibility. For a word proof §2 also kills the integral realization's amplitude. This gives the lower bound $W$ or impossibility. The respective upper bounds come by taking just the corresponding realization, using substitution of the explicit word proofs in the word case. This proves all three costs on names.

## 4. Initial occurrences

For three owners use the last case of [letter exact §§2–5](../letter-exact.md), with $l=9$ or $17$. The injective weighted occurrence bounds and the forced coefficients on the initial pattern are detailed in [ladder lengths §7](ladder-lengths.md). Choose a split-cube branch slot, distinct from all owners. We have $B-l\ge16$.

For one prescribed owner rotate the parts cyclically to ask for the $YZ$ pair. Use the $\gg n^5$ injective split cubes of [eight count (1)](../eight-count.md) in the dense mark. They have the eight slots of a cube with one $X$ link split into two separate names. Remove the slot on one side of that split to obtain the seven-slot proof, **keeping this removed entry as the extra owner**. Its two $YZ$ names and the other split endpoint on $X$ form the target. On names the owner's private $X$ coordinate forces its coefficient to vanish. The seven proof slots have the connected bipartite internal graph of the cube with a vertex removed, forcing the required coefficients and giving the word proof by the ordinary punctured cube. Only the extra owner contains two roots. Choose the slot to be replaced anywhere in the seven-slot proof. Here $B-l\ge16$ as well.

Use weight $n^{-5}$ per ordered split cube. The mass at actual targets is $o(1)$ by [five and seven (2)](../five-seven.md), which gives a sum of squared counts at most $n^3\mathcal N=K n^7$ on the seven slots. The surviving extra owner is unique when its pair is given, so the estimate also applies with that owner imposed. Cauchy gives $\gg n^3/K$ distinct targets from any retained constant mass. Every given name at a specified physical vertex costs $O(1/n)$ in mass. For a vertex on the closed rectangle or a shared label this follows by counting the four free rectangle inputs and the free path start. A fixed path vertex likewise fixes the start for a given rectangle by injectivity along the path. The power counting here is for ordered, designated roles. No multiplicity from orderings is needed.

## 5. Realizing the parallel choices at positive mass

To make the nested choices without assuming any independence in the host, use a fixed finite sequence of nested subtables. Start with the original table. At each step remove the entries without enough pairwise disjoint reserves of any required elementary pattern **in the preceding table**, one exceptional budget per type. By [ladder lengths §§1–6](ladder-lengths.md), [clean ladders §1](../clean-ladders.md) and [grid lists §3](../grid-lists.md), each budget can be an arbitrarily small fixed fraction of $n^2$ with diverging reserve size. Use an upper bound on the depth and the finite set of elementary types for both possible initial lengths. Choose the total budget small enough to preserve positive density and the strict margin when needed. All ordinary cube upper bounds persist by restriction.

Take the initial occurrences from the innermost subtable. Keep only targets missing in the **original** table, by the estimates of §4. For each required substitution move one level outward. A newly supplied slot then has its own reserves at the next level. Parallel substitutions at the same slot use the same level with fresh interiors. Exclude all previously used vertices except the three required ones at each attachment. Each such forbidden vertex kills at most one reserve member there. Choosing uniformly among eligible members preserves the old total mass and gives $o(1)$ point mass at each fixed physical vertex for each new name, even conditional on the previous choices for that occurrence.

Apply the simultaneous product-of-masses labelling in [ladder lengths §7](ladder-lengths.md) to these finite enlarged patterns. This gives one deletion of the required size, with a constant mass for each demand. For any one of the finite costs, retaining just its chosen realization recovers the old ordered occurrence by contracting that realization. The designated extra owners are unique. Extra choices on the unused parallel branches contribute total conditional probability at most one, so even after forgetting them the mass of one ordered proof is $O(n^{-(l+3)/2})$. Discard targets below a sufficiently small fixed multiple of $n^{(l-3)/2}$ proofs at any finite cost. This costs arbitrarily little mass by the $n^3$ possible targets and a union bound over the three costs. The second moment or atom bound in §4 and the six-point or four-point vertex bounds give all assertions of §1. The absent pair conditions in the one-owner case follow since the target has its specified names and no retained pattern entry has either of those two name pairs.

This result does not transfer a word proof into a fourth actual edge or imply a strict half-density gap.

## 6. Finite tests

[DATA] [The checker](check_three_costs.py) tested 249 parallel patterns with initial lengths seven, nine and seventeen, including repeated finite minima and both kinds of infinity. It used the first six admissible finite lengths for each owner case. The 231 central tests check each complete enlarged pattern's relator images, the private spoke and centrality on small conjugators. All 747 pairs of rank checks passed, before and after including the target. The last coefficient problem removes the distinguished spoke column to impose its zero count. The tests use rank modulo two and nonzero minors modulo 1009, together with the explicit alternating dependencies. They are separate from the proof of the free word inequalities and of the physical supply.

## 7. Two prescribed owners at every positive density

[PROOF, provisional] In the arbitrary positive-density setting of §1, with $K=o(n)$, we may also prescribe **any two** target pairs with owners, the remaining pair absent after deletion, for $B\ge25$. This can be included in the same list. Each finite cost has $\gg n^3$ ordered shortest certificates at every selected target. The input is a nine-slot pattern. There is no cut hypothesis. In contrast [seven angles §1](../seven-angles.md) concerns seven slots and requires separate assumptions there.

Use the same innermost dense table $E$ as in §5. Delete within it the entries in $X$ rows of degree less than $\alpha n$, losing at most $\alpha n^2$, where $\alpha$ is small enough to preserve positive density. This last step only selects occurrences. Write $H_x(D)$ for the number of rectangle pages at a triple of labels $D$ with fourth output $x$, $J_{xs}=\sum_D H_x(D)H_s(D)$, and $F$ for the $XY$ shadow in this restricted table. As in [eight fans §1](../eight-fans.md), $\sum J\gg n^5$, and
$$
     \sum_{x,s,y} J_{xs} F(x,y)F(s,y)
       =\sum_{D,y}\left(\sum_x H_x(D)F(x,y)\right)^2
       \ge \alpha^2 n\sum J \gg n^6 .
$$
Here Jensen is at each $D$, and every positive output has normalized degree at least $\alpha$. A contribution supplies the split comparison $x,s$ and the two real owners $(x,y,z),(s,y,w)$ of target $(s,y,z)$. Noninjective comparisons cost $O((K+1)n^5)$ by [eight count §3](../eight-count.md). After fixing a good one, varying $y$ makes $z,w$ individually injective and $z\ne w$, so comparison collisions cost $O(n^5)$ more. At fixed target the owner $(x,y,z)$ is unique if present, hence the squared target sum is at most
$$
                n\sum_{x,s} J_{xs}^2\le n^5\mathcal N=K n^9
$$
by [short triangle loads (1)](../short-triangle-loads.md). Thus actual targets even in $T$ cost $o(n^6)$, and a constant fraction of the $n^6$ scale gives $\gg n^3/K$ targets by Cauchy. A specified vertex on the comparison costs $O(n^5)$ by counting its two pages as in ladder lengths §7. A specified $y,z,w$ costs the same by varying $y$.

On names the second owner has the private tip $w$ forcing its coefficient zero. The first owner is the base slot, and all eight comparison slots are forced in both additive problems as before. No surviving entry contains the pair $s,z$ on names. Substitute parallel realizations at a comparison slot with $l=9$, $B-l\ge16$. Sections 3 and 5 give the claim, with cyclic rotation selecting the desired pair of owners. The common-neighbor square above does not control $G(s,z)$ at this same choice of $y$.

## 8. The full set of pair patterns under an extra input

For the unqualified positive-density case of §1 we may prescribe **no** owners as well, at the same $B\ge23$. Drop the extra owner from the pattern of §4, keeping the seven-slot proof. Omit the private name of the owner when labelling. The ordered proof still recovers the original split assignment by the unique owner in $T$, and no retained name pair gives an owner.

More generally, suppose that on some orientation the table has $\ge\alpha n^4$ ordered rectangle pages with at most $M$ retained per output word, for fixed $\alpha>0,M<\infty$. This permits **any subset** of the three target pairs at every $B\ge23$, with all these demands and those of the previous sections simultaneous. In particular it applies when $K=O(1)$ at any fixed positive density.

Here we additionally invoke partite tetrahedron removal as in [five and seven §6](../five-seven.md). The smaller-table selection of §5 does not lose the hypothesis if the total preparatory removal is at most $\alpha n^2/8$. Indeed a given entry appears in at most $4n^2$ rectangle pages by its corner position and the two free opposite coordinates. Each retained word keeps its original cap. If $K$ is bounded, use the shadow rectangle lower bound and discard loads greater than $2K/d^4$ in the original table.

The cited result gives $\gg n^5$ punctured cubes with all three owners, each of which can separately be used to complete an injective split cube. Its diagonal argument fixes the middle label and uses the three other outputs and one new input. The output face has multiplicity at most $M$ and each other face has multiplicity at most one by pair uniqueness. The simultaneous exclusion of collisions is by a union bound over the three choices of owner. In particular each owner tip is new relative to the seven slots, and all three are on different axes. Each specified physical name value costs $O(n^4)$ choices by using the corresponding completed split cube. The same second moment as in §4 applies. Retain exactly the prescribed owners as named extra slots. Each has a private name, so none can change the forced coefficients. The other owners, if any, are uniquely determined in the original table. Now use $l=7$ and the same argument as before. Each finite cost has $\gg n^2$ shortest ordered certificates on each selected target. The input about bounded page loads is extra when $K$ is unbounded, and this invocation of tetrahedron removal is separate from the graph removal used in the basic construction.

[DATA update] The expanded [checker](check_three_costs.py) covers 581 patterns, 1,743 rank pairs, 539 central tests, and 1,632 table orientations for the two-owner square and target bound. These totals include the initial tests of §6. The extra patterns have all four owner counts on seven slots, and two owners on nine slots in addition to the earlier cases.
