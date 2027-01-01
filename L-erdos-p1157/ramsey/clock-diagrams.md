# When a fixed diagram has positive density on the clock tables

[PROOF, provisional, 2027-01-01 UTC] We use [clock stars](clock-stars.md) in both colours separately, including the optional uncoloured scalar factors. The parameter is the number of assignments of **one pairing diagram**, in the natural number of free choices. This is different from the number of distinct targets that admit any certificate. See [missing triples §1](../missing-triples.md) for the integral and word conventions.

## 1. The threshold

Take a finite connected cubic bipartite multigraph $G$ properly edge-coloured by the three parts $X,Y,Z$, and a distinguished vertex $o$. Graph edges are variables of the indicated part. Require a triple of the selected colour at each graph vertex except $o$ and at $o$ require a missing triple whose three pairs are occupied in that same colour. Put
$$
     l=|V(G)|-1,\qquad
     p(G,o)=\frac{\#\{\text{successful assignments}\}}{n^{(l+3)/2}} .
$$
We allow arbitrary coincidences of physical letters. The denominator counts exactly the assignments if all $l$ slots are required merely to be entries of the full uncoloured table and the target has no requirement. Indeed assign the edges outside a spanning tree freely and solve by Latin uniqueness from the leaves toward $o$. There are $|E(G)|-l=(l+3)/2$ free choices. Integral pairing diagrams arise by pairing opposite occurrences of each letter after adding the inverse target. For a word diagram we additionally use the spherical embedding with opposite rotations $(X,Y,Z)$ across the bipartition. The drawing and word conversion are in [shortest relations §2](../shortest-relations.md).

For the clock tables we obtain:

* Every such diagram with $l<13$ has $p(G,o)=O_G(1/q)$. With spherical rotations this holds for $l<17$.
* Length $13$ attains positive density with two split $K_{3,3}$ diagrams. In the spherical case length $17$ attains positive density with two split cubes. In both cases the variables can be taken pairwise distinct within each part, also avoiding the three additional vertices of the pair owners.
* In fact §5 gives a dichotomy at every fixed size. Positive lower density requires a second slot joined to the target through precisely two nontrivial same-part comparisons and one equality, and this condition suffices. Outside this case $p(G,o)\le 12l/q$. The bound even permits a varying diagram with $l=o(q)$ on this side of the dichotomy.

Since $\log_2 K\sim3q$, the spherical bound gives an order-sharp limit on constant-density diagram tests at the half threshold with $K=o(n)$. The universal positive alternative at lengths nine or seventeen is given by [short triangles §§2–4](../short-triangles.md) under its density and cube hypotheses. We spell out the normalization in §6. The integral threshold here is for the example. No general positive thirteen-slot theorem is assumed.

## 2. Clock and slot polynomials

For a fixed spanning tree use independent uniform clocks $h$ and slots $s$ on each free edge of the principal table. All clocks then form the uniform circulation with zero sum at every graph vertex over $E=\mathbb F_q$, including $o$ by cancellation. Every clock is a binary linear form in the free clocks. Each slot is the same linear form of the free slots plus a homogeneous polynomial of degree four in the free clocks by the triangular rule
$$
                    s_X+s_Y+s_Z=h_Y^3 h_Z
$$
at every vertex except $o$. At $o$ the discrepancy in this equation is the polynomial
$$
                    P_G=\sum_{v\in V(G)} h_Y(v)^3 h_Z(v) .         \tag{1}
$$
This follows by summing. We use formal polynomials in the free variables. For a nonzero polynomial of total degree at most four, the chance of a zero is at most $4/q$, by the univariate root bound and induction on the number of variables.

The three addresses at any graph vertex are $i_U=s_U+h_{U+1}$ with cyclically ordered parts. If the addresses of family $U$ at $v,w$ agree as polynomials, comparison of the free slot coefficients gives equality of the $U$ clocks. The linear part in free clocks gives equality of the $U+1$ clocks, since all nonlinear terms have degree four. Hence all three clock forms coincide at $v,w$.

We record the structure of such a pair of different vertices, called a pair with equal clock forms. Every edge is on a two-colour cycle, so there is no bridge. Remove $v,w$. Each remaining component is incident to at most one edge from $v$, since two would give a binary cycle using $v$ and avoiding $w$, contradicting equality of the clock forms. The same holds for $w$. Thus each component attaches once at either end. Its two attachment colours are equal, by counting the edges of each colour modulo two in the component. The component has even order. The intervening graph is therefore three separate connections, one per part, allowing direct edges. Conversely this structure forces equal clock forms by summing the clock identities on each component.

No third vertex can have these same clock forms. A cycle using the other two connections avoids every interior vertex of a specified connection. In particular no address is formally shared by more than two slots. In any non-direct connection close its two stubs to make a cubic graph $H$. This is bipartite since the two attachment vertices have opposite bipartition types, by the equal sizes of the classes counted on a different colour. In the spherical case the closure is spherical with the same rotations, by drawing the joining edge along an outside path through $v,w$ and a different connection. Conversely every circulation of $H$ extends to $G$. Give the closed edge value to the two stubs, send that value back on a path through another connection, and use zero on remaining edges outside the component. Thus polynomial identities on $H$ can be tested after restriction from $G$.

## 3. Which comparisons preserve the slot identically?

For a connected cubic bipartite properly coloured graph $H$, split at any cut of size two. The two edges have the same colour by parity. Close each shore into a smaller cubic graph as above and continue until no cut of size two remains. Call the graph trivial for this test if every terminal graph consists of two vertices with three parallel edges. We claim
$$
              P_H\equiv0 \quad\Longleftrightarrow\quad
                    H\text{ is trivial for this test}.            \tag{2}
$$
In this case **any** split edge in $H$ has physically equal ends in any Latin table whenever all the slots are actual entries. Consequently triviality does not depend on the decomposition chosen.

At a cut let the two closures be $H_1,H_2$. Circulations on $H$ are exactly a pair of circulations agreeing on the closed edge value, and $P_H$ is the sum of the two polynomials. If it vanishes identically, then each polynomial is identically zero. Indeed extend an arbitrary formal circulation of the first graph by returning its closed edge value on a two-colour cycle through the closed edge in the other graph. The second polynomial is zero on this extension, since each summand is zero or the same fourth power on an even cycle. Interchange the graphs for the other direction. The converse follows by summing. The two-vertex case is immediate.

It remains to show nonvanishing for a graph without a cut of size two and with more than two vertices. It is three-edge-connected and simple, as parallel edges would give a two-edge cut. Choose vertices $u,v$ with distinct incident $Y$ edges. There are three edge-disjoint $u,v$ paths by the edge version of Menger's theorem, and they are internally vertex-disjoint by degree three. Let $B,C$ be the binary cycles made by the first and second paths and by the first and third paths, respectively. Their patterns on the two ports $Y,Z$ are linearly independent at $u,v$, and at every other vertex the patterns are equal or one is zero. There is also a binary cycle $A$ using the $Y$ edge of $u$ but not that of $v$, since removing those two edges leaves the graph connected. Substitute the circulation $aA+bB+cC$ into (1), with $a,b,c$ indeterminates. The coefficient of $a^2bc$ is
$$
     \sum_w A_Y(w)\big(B_Y(w)C_Z(w)+C_Y(w)B_Z(w)\big)
                   = A_Y(u)+A_Y(v)=1 .
$$
This proves (2). For spherical terminal graphs more than two vertices force at least eight: each face alternates two colours, and a simple terminal graph has all face lengths at least four. Euler's formula gives the claim. Without planarity a simple cubic bipartite graph has at least six vertices.

For the physical assertion use induction on the splitting. In the two-vertex case two common coordinates force equality on the third. If the designated split edge is internal to one shore, the other shore forces equal boundary values by induction. Close it out and apply induction on the first shore. If the designated split edge belongs to the cut, each shore separately forces its end to agree with the value at the other cut edge. This proves physical equality even if the table is only partial.

## 4. A parity restriction at the target

For every successful assignment write $t$ for the common colour, and evaluate (4) of [clock stars](clock-stars.md) for each family at its **target** address. Summing over the $l$ actual slots cancels every internal vector twice. The sum of the three target pair readings is $t$ in binary arithmetic if all three pairs are occupied. By (5) there and oddness of $l$, this gives
$$
        t=1+t+\sum_{v\ne o}\sum_U [i_U(v)=i_U(o)] .
                                                                    \tag{3}
$$
The three target readings use these same addresses since the clock equation holds at $o$. Thus an odd number of address hits is required.

Outside probability at most $12l/q$ over the free scalar data, every such hit is an identity of polynomials. By §2 the only possible source is the unique other slot $w$ with the same three clock forms as $o$, if any. In its three connections a direct edge gives one address hit. In a non-direct connection of colour $U$, sum the slot equations over the component. Its boundary slots differ by $P_H$ of the closure. The other clocks agree, so (2) and the extension property say there is a formal address hit exactly when the connection is trivial. Include direct edges among the trivial connections. If all three are trivial, $w$ actually has the same physical triple by §3, contrary to missingness. The only possible generic success therefore has **one trivial and two nontrivial connections**.

Counting vertices gives $l\ge1+2\cdot6$ in general, and $l\ge1+2\cdot8$ on the sphere. The same reasoning bounds every diagram lacking the specified two-comparison form at any size, with the displayed $12l/q$ loss. In particular it counts assignments on a fixed pairing, including noninjective ones. It does not bound the number of distinct targets from an unrestricted union of derivations.

## 5. Sufficiency and the two minimal examples

Assume now that $o,w$ have exactly the connections found in §4. Use a cyclic rotation of the names to put the trivial connection in colour $Z$ for this paragraph. This just names the three vector families after the scalar test. Choose generic free scalar data such that all address coincidences among all vertices on each family are polynomial identities and $P_G\ne0$. The probability is $1-O(l^2/q)$ by §2 and the following observation. At $o,w$ the two copies of $h_Y^3 h_Z$ agree, so $P_G$ is the sum of the closed connection polynomials. To witness nonvanishing, take an arbitrary formal circulation of one nontrivial connection and return its boundary value along a single path through another, as in §2. The other connection then has zero polynomial on that circulation by evenness of its closed cycle. Use (2) on the first. Thus generically the target is missing already by its scalar data.

Prescribe the same active $3$-by-$3$ binary matrix $A=(a_{UV})$ at every actual slot with diagonal zero and pair colours $t$. For example set $a_{U,U+1}=t$ and all other entries zero. Denote the resulting constants by $D_J$. At $o$ prescribe the same matrix with just entries $XY,YX$ toggled. This preserves all three pair colours, leaves column $Z$ unchanged and reverses the parity of columns $X,Y$. We verify that all prescriptions can be extended.

Fix one family $J$ and one address $i$. There is one unknown bit on each graph edge, namely the $i$ coordinate of the vertex vector in family $J$. At each actual graph vertex its incident sum is required to be $D_J+[i=i_J(v)]$. At the vertices using this address in family $J$ prescribe the three incident bits by column $J$ of their active matrix. At an actual such vertex their sum is $D_J+1$ automatically. There are at most two prescribed vertices. Whenever two are adjacent, their shared bit agrees: if one is $o$, then $J=Z$ and that column is unchanged.

Delete these prescribed vertices, with all prescribed incident bits now fixed. In each remaining connected component on which every sum is required, the only compatibility test is that the sum of the required parities equals the sum of the boundary bits. This is the binary incidence equation, solved from the leaves of a spanning tree. With one free sum at $o$ no test is needed.

* With no prescribed vertices the graph is connected and $o$ has free sum. With one prescribed actual vertex the remainder is still connected, since a cut vertex in a bridgeless cubic graph is impossible.
* With only $o$ prescribed we are in family $X$ or $Y$. The remaining $l$ vertices have total required parity $D_J$. This equals the sum of the prescribed column at $o$ by its one toggle.
* With two prescribed vertices the two ordinary column templates agree. By §2 each remaining component attaches on exactly two stubs of the same colour. It has even order, so its total required parity is zero, equal to the sum of the two identical boundary bits.

This solves all incidence equations. The active matrices fixed all $D_J$ in advance, so the solutions on different binary coordinates are compatible with (3)–(4) of clock stars. For each family and address with any prescriptions the free non-tree edge bits are uniform independent. To see the cost, observe that conditional on scalar data, solving along the spanning tree of the full table is affine in the free binary bits: all addresses are already fixed. Prescribing the active matrices imposes at most $9(l+1)$ binary affine equations. The construction proves consistency. Consequently
$$
             p(G,o)\ge 2^{-9(l+1)}(1-O(l^2/q)).                   \tag{4}
$$
In fact the exact leading positive constant is computable by taking the binary rank of just the pair-colour tests, including the target, on these generic scalar data. The affine system for those tests is consistent by the stronger prescription. Its rank depends only on the equality pattern of the addresses within each family, since each family admits arbitrary common coordinate permutations. Thus $p(G,o)=2^{-r}+O_G(1/q)$ where $r$ is that rank.

For the minimal examples take a direct edge of colour $Z$ from $o$ to $w$ and insert on $X,Y$ two independent copies of the graph with one edge of the corresponding colour cut open. For length thirteen use $K_{3,3}$ with its three matching colours. For length seventeen use the coordinate-coloured three-dimensional cube. Both insertion graphs are simple and three-edge-connected. The cube rotations are spherical and the insertions can be drawn in the disks replacing the two edges of the two-vertex graph. The bipartite choices at insertion preserve the rotations.

In these examples the only duplicate clock forms within an edge colour are those on the stubs of a given split. Indeed internal edges in the same closure are separated from one another and from the closed edge by binary cycles in that closure. To separate an internal edge from all edges outside its connection, use such a cycle through the edge avoiding the closed edge. The three boundary clock forms are pairwise distinct by cycles through two connections. The two stubs of one split have different slots generically by (2). The three pair owners also avoid all diagram vertices with high probability. Their extra vertices have the corresponding target clocks, and their slots are the target slots shifted by $P_G$ by the scalar equation. The only other edge with that clock form can be the other stub of a split, with difference equal to just one of the two nonzero connection polynomials. Their sum is $P_G$, generically nonzero and different from either. These further exclusions cost $O_G(1/q)$ by the same polynomial test, and ensure the asserted injectivity.

## 6. What is sharp in the spherical case

At $d\ge1/2-o(1)$ and $K=o(n)$ the argument of [short triangles §§2–4](../short-triangles.md) yields positive mass for one of two nine-slot tests or the seventeen-slot test, with a prescribed pair of shift axes. At the stated density the right side of its (7a) has positive lower limit. Its clipping retains positive mass and bounds the sampling weight of a prescribed ordered pair of pages by $C/n^5$ on each used axis. For one shift there is in addition a uniform base letter, so the maximum sampling weight is $C/n^6$. For two shifts the two page pairs already fix the base cell if it exists, giving weight at most $C^2/n^{10}$. Actual targets cost $O(K/n)$ by its §4. These are precisely the reciprocals of the free-choice counts up to constants at lengths nine and seventeen. Thus some spherical diagram with $l\le17$ has $p(G,o)\gg1$. The argument uses the stated local input, without any originality assertion.

On the present family every fixed spherical diagram of length below seventeen has only $O(1/\log K)$ success. At length nine (1) of clock stars attains this order for a split-cube shift on a central entry, since physically repeated endpoints cost $o(1/\log K)$ and any other target is missing. In particular neither an alternative fixed spherical choice at length fifteen nor the union of all the finitely many pairing shapes up to that length forces a positive probability in these denominators. For the fifteen-slot test of [transported overlap §1](../transported-overlap.md), use a punctured cube and insert a split cube into its target edge on the shifted part. The sampled assignments have exactly these free-choice weights by the two page readings. The seven-slot puncture and this shifted test therefore both have success $O(1/\log K)$, without even the missingness requirement: there is no second slot with equal clock forms to the target in either case. For the latter observation, contract the inserted comparison for tests against the old cube, or use a cycle of the old cube through the two unaffected target edges to separate the target from every inserted slot.

The lower examples have many genuine four-sets, and the obstruction concerns a positive density of *certificates*. It leaves open stronger guarantees on distinct targets, or implications conditional on scarcity of genuine hits.

## 7. Exact leading constants in the two minimal examples

At the two minimal examples of §5, generically all addresses of any given family are distinct among actual slots. Indeed equality needs the same clock triple. Among the interior vertices of a connection, a pair is separated by some binary cycle in the three-edge-connected closure, which extends through the rest of the graph. For an interior vertex and one outside its connection use a cycle through the vertex avoiding the split edge, since deletion of that edge leaves a bridgeless graph. Only $o,w$ have equal clock forms. Among the three target addresses only $Z$ repeats an actual address.

Consequently the $l$ actual colours are independent and uniform conditional on these generic scalar data. For **any** specification of their bits one may choose the active matrices of the actual slots individually as in §5. No target bits are prescribed yet. In each family at any address there is at most one prescribed vertex. The remainder is connected with a free sum at $o$. Thus every word of $l$ colours is feasible, and the affine map on the free binary inputs makes them equiprobable.

Given the common colour, the three target pair colours sum to $t$ by (3). All four such patterns occur equally often. At the target $X$ address no actual slot uses this position in family $X$. Toggle the two bits on the $Y,Z$ edges at $o$ and continue around a cycle in that family coordinate joining those two stubs through the connected remainder. All actual sum equations persist, and no active matrix at an actual slot changes. This toggles precisely readings $XY,ZX$. At the target $Y$ address toggle the $X,Z$ edges in the same manner, changing $XY,YZ$. These two independent symmetries give the four equiprobable patterns. On avoiding the additional coincidences from §5 the successful pattern already has all the required distinct letters. Hence for either colour the respective probabilities are
$$
          p_{13}=2^{-15}+O(1/q),\qquad p_{17}=2^{-19}+O(1/q).       \tag{5}
$$
This calculation applies to every positive-density shape at these minimum lengths. Equality in the vertex count forces the third edge to be direct and each closed connection to be a single terminal graph of the minimum size, hence simple and three-edge-connected. The proof does not need uniqueness of the terminal graph.

## 8. Finite checks

[DATA] [Generic checker](check_clock_diagrams.py) eliminates clocks and slots along a tree, represents the homogeneous fourth-degree terms by sets of monomials with binary cancellation and solves the binary systems for the two colours by exact elimination on the formal address classes. A separate classifier uses deletion of the target and one other vertex and cancellation of parallel pairs. Through length eleven the loop fixes one matching, takes a rooted cycle representative for the second and all permutations for the third. There are 10,322 connected cases including repetitions up to isomorphism, 6,197 spherical. Including constructed and seeded longer tests there are 10,655 cases, of which 96 have two nontrivial arms. The structural test, polynomial identities and affine feasibility agree. The two minimal positive examples have ranks 15 and 19. These tests use generic scalar specializations. The polynomial error and all-size statements above are hand proofs.
