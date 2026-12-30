# Arbitrary connected cubic diagrams by two-terminal counts

[Local proof modulo ambient peeling and its inputs, provisional, priority independent review. Counts here allow coincidences throughout.]

## 1. Statement and the distinction at a two-edge cut

Keep the Latin table $T$, mark $E$, complement $D$, nonempty set $S$ of sparse pivots and raw count of [ambient peeling §1](ambient-peeling.md). Now $G$ can be **any finite connected loopless cubic multigraph with a proper three-edge-colouring** by the axes. Write $l=|V(G)|$. The natural normalization is $n^{1+l/2}$. The algorithm below gives an integer $A$ depending only on the diagram and the selected axes such that
$$
          N_G(T)/n^{1+l/2} \le 2^{-A}+o(1).                           \tag{1}
$$
This is attained by the same full tables in [ambient parity](ambient-parity.md), for all fixed diagrams simultaneously. In particular the result covers ordinary simple graphs with two-edge cuts. At such cuts it concerns repetitions-allowed counts only. No sharpness for injective assignments there is asserted.

For two or three pivots simply add the exponents $l_C-c_S(C)$ of the simple three-edge-connected pieces $C$ in §2, ignoring every two-vertex piece. For one pivot the two ends of a connection can carry the same selected bit. The algorithm charges that condition once. For example, take two properly coloured copies of $K_4$, cut the same axis in each, then join the two pairs of ends across the copies in either order. The exponents for one pivot are $3$ when it is the cut axis and $4$ otherwise. With two or three pivots the exponent is $6$. Thus even in a simple graph one cannot just use the exponent from the three-edge-connected theorem on the unsplit graph.

## 2. A decomposition with two terminals

Cut open any edge of $G$. The resulting network has two external slots of the same axis. They may take unrelated values in its open count. Its closure identifies them to restore an edge. A bare wire has no vertices and transmits its input unchanged. The following two operations suffice.

1. Join two networks in series by identifying the output slot of one with the input slot of the other to make one variable.
2. Start from a properly coloured three-edge-connected cubic multigraph $C$ with a distinguished edge $e$ cut open, and replace every other edge by a network on that axis, allowing bare wires. A slot on each end of the replaced edge is attached to one terminal. The slots at $e$ remain external. Call $C$ the core of this operation. It is either simple with at least four vertices, or the two vertices with three parallel edges, denoted $\Theta$. Indeed a double edge in a larger graph would give a two-edge cut isolating its endpoints.

Here and below three-edge-connected means connected after deletion of any two edges. To see the decomposition, note that the three colour classes are perfect matchings. On a vertex subset each has crossing number congruent to the subset size modulo two. Hence there are no bridges in a closed graph and any two-edge cut uses one axis. In a connected bridgeless cubic graph the two edges of such a cut have distinct endpoints on each side, since otherwise the third edge at a common endpoint would be a bridge. Each side is connected.

Proceed by induction on the vertex count of the closure. A three-edge-connected closure is already a core. If some two-edge cut contains the distinguished edge, opening it leaves a bridge. Cut at this bridge and use the two smaller networks in series. Otherwise choose a two-edge cut. On the side containing the distinguished edge replace the cut by a new edge $f$ between the two exposed slots there. On the other side take the cut slots as terminals. Both smaller closures are loopless, connected and properly coloured. Decompose both and substitute the second network for $f$ in the first. In a decomposed network every internal edge is either a bare wire between core slots or a join between consecutive networks, as is seen directly by induction. Substitution therefore uses only the two allowed operations. This proves existence with no uniqueness assumption.

Every vertex of a simple core is the branch of a $K_4$ subdivision in the **original closed graph**. Indeed inside the core use [ambient peeling §2](ambient-peeling.md). Replace its edges by paths through their networks. These paths have disjoint interiors. The missing distinguished edge of this core also has a return path outside the core and its decorations. At the top it is the closing edge. In a series join use the partner network and the outer return path. Inside a core use a path avoiding the replaced edge between its endpoints, extending the other edges by their networks and using the outer return path if needed. This inductive description gives the claim.

Thus, before opening any slot in the count, restrict every vertex of a simple core to $D$, with total error $o(n^{1+l/2})$ by the marked-role proof of [ambient peeling §2](ambient-peeling.md). Keep $T$ at both vertices of each $\Theta$. We need no statement that a marked role is negligible for an open count.

## 3. The algorithm

To each network assign an integer $B\ge0$ and $h\in\{0,1\}$. The latter can be one only for a single selected axis $S=\{s\}$ and external slots on $s$. For the final network use
$$
                            A=B+h.                                     \tag{2}
$$

* Bare wire: $(B,h)=(0,0)$.
* Series: add the two $B$ values and take the maximum of the two $h$ values.
* Decorated simple core $C$ with $l_C$ vertices: start with $B=\sum_f B_f$ over its non-root edges. For $|S|\ge2$ add $l_C-c_S(C)$ and take $h=0$. For $S=\{s\}$ put $h=1_{\{\mathrm{axis}(e)=s\}}$ and add $l_C/2-h$ to $B$.
* Decorated $\Theta$: take $B=\sum_f(B_f+h_f)$ and $h=0$.

Both the upper and lower proofs work for every such decomposition, so the resulting $A$ is independent of the choices.

## 4. Normalization and small errors

For a network with $L$ vertices write $M(x,y)$ for the number of assignments with given values in its two external slots divided by $n^{L/2}$. The constraints are the restricted ones at the end of §2. Use the identity matrix for a bare wire. Series means ordinary matrix multiplication. For a decorated core sum the product of the inserted matrices over the two incident slots of each non-root edge, testing every core vertex and multiplying by $n^{-l_C/2}$. Closing the top network gives $\operatorname{tr} M/n$ in the normalization of (1). We will show the following bounds:
$$
 \begin{split}
 \text{every row and column sum}&\le1,\\
 n^{-1}\sum_x\big(\text{row sum at }x-2^{-B}\big)_+&=o(1)
                  \quad\text{and likewise for columns},\\
                           n^{-1}\sum_{x,y}M(x,y)&\le 2^{-B-h}+o(1).
 \end{split}                                                          \tag{3}
$$
The first bound follows by fixing one terminal, using a spanning tree and solving towards the other terminal. There are $3L/2+1$ variables before fixing one and eliminating $L$ of them. The connected open graph suffices. The last bound implies (1) by nonnegativity.

Here are two details about using (3) inductively. All matrices are nonnegative. One may truncate excessive rows and then columns of any child matrix, losing $o(n)$ total mass. After truncation it is $2^{-B_f}$ times a doubly substochastic matrix. The latter is a convex combination of partial permutation matrices. For rational entries multiply by a common denominator $q$, add bipartite edges to fill all degrees to $q$, and repeatedly remove perfect matchings. The matching exists since any set of left vertices has at least as many neighbours by counting edges. Equivalently a maximum matching missing a left vertex would give a violating set by alternating reachability. Delete the added edges from the matchings. Rational approximation from below and compactness give the general case.

The loss after composition is still $o(n)$ in total matrix mass. For series this follows from row and column sums at most one. For a core, telescope one slot matrix at a time and average over partial permutations on all other edges. With the two slots at the changed edge $f$ fixed and both root values free, the remaining count is at most $n^{l_C/2}$. Indeed $C-e-f$ is connected, and the remaining $3l_C/2-2$ edge variables, plus two root slots, allow elimination of $l_C$ variables towards one root slot. Partial permutation links keep the Latin uniqueness used at each step. This cancels the normalization and proves the loss bound. Total nonnegative error $o(n)$ affects all three asymptotic tests in (3) by $o(1)$.

For series after truncation the row and column bounds multiply. The total mass divided by $n$ is bounded by the mass of either factor divided by $n$, times the opposite peak bound. Choose the factor of larger $h$. This gives exactly (3) with the series rule.

## 5. A simple core with two external slots

After truncation, factor out the child peaks and average over partial permutations. We show for each fixed choice of these links that the open simple core has normalized total mass at most
$$
                 \beta+o(1),\qquad \beta=2^{c_S(C)-l_C}.               \tag{4}
$$
The mean positive excess of the row and column sums above $2^h\beta$ tends to zero, uniformly in the links. In these assertions the child peak factors have been taken out.

For a row test weight the first external slot by $1_U$ for an arbitrary set $U$ on that axis. Call its vertex $u$ and the other terminal vertex $v$. Drop $v$ and its free external slot. All other edges at $v$ now become boundary variables. Partial permutation links to the dropped vertex may be relaxed at the boundary. The exponent in the total normalization is $1+l_C/2$, exactly $d_R$ in [ambient peeling §3](ambient-peeling.md) for $R=V(C)\setminus\{v\}$. Keep the other external slot as the boundary edge of $u$ originally directed to $v$.

Apply §§3–5 of that note, removing $u$ **last** and keeping its external weight until then. In the graph of selected matchings with $u$ removed there are still $c_S(C)$ nonempty components. For one axis its partner becomes a singleton, for two axes one cycle becomes a path, and for three axes $C-u$ is connected since distinct components would each need three edges to $u$. The whole graph $C-u$ is connected in all cases. Start the original order at $v$ in this graph. Visit the components along a tree and each component along a selected tree. This leaves $l_C-1-c_S(C)$ gains before the final test at $u$.

For precision, in the two-path step a fixed link is a partial bijection between the two end readings of an edge. Choosing one end as the variable still gives a product on the two inputs at the tested vertex by injectivity. The external weight at $u$ is fixed off the paths or restricts the allowed set on just one path. The estimate for the error in the degree step uses the full unweighted count as before. Boundary restrictions from a deleted vertex may always be dropped after the step. Thus the same $O_C(\epsilon)$ total error works for any $U$, with $\epsilon$ from (3) of ambient peeling.

At $u$ itself the weighted number of allowed cells divided by $n^2$ is at most $1/2+\epsilon$ for $U$ full. For general $U$ it is at most $|U|/(2n)+\epsilon$ if any selected axis differs from the external axis, by the tested shadow degree estimate. Otherwise use $|U|/n$. These give (4) and the upper bound $2^h\beta |U|/n+O_C(\epsilon)$ for the weighted total mass divided by $n$. Choose the set of excess rows, then reverse the terminals for columns. All bounds are uniform, so they pass to mixtures. Multiplying by the child peaks proves the simple-core rule.

## 6. The parallel core

For $\Theta$ keep both actual $T$ constraints. Write $P,Q$ for the truncated matrices on the two other axes. For fixed first external value $x$, a slot $i$ on the $P$ axis at that vertex determines at most one value $j(i)$ on the $Q$ axis. At the other vertex its two slot values $i',j'$ allow at most one external value. Hence the row sum is bounded by
$$
                \frac1n\sum_{i,i'}P(i,i')\sum_{j'} Q(j(i),j') ,
$$
with undefined terms omitted. This is at most the normalized total mass of $P$ times the peak of $Q$. The axes may be exchanged. At most one child can have $h_f=1$, so choose it as $P$ when present. The same proof applies to columns. This is the $\Theta$ rule and completes (3).


## 7. A simultaneous lower bound

Use the full table of [ambient parity §§2–3](ambient-parity.md), with the original unpadded $D$. No auxiliary tags are needed for this proof. If $S=\{s\}$, let $\chi$ be the indicator on that axis that the vertex's own selected bit is zero. Its mean is exactly $1/2$. Every cell of $D$ has $\chi=1$ there. For $h=0$ write $\chi^h=1$ also on axes where $\chi$ is undefined.

Only count assignments which transmit identical values at the two terminals of **every** network in the chosen decomposition. Let $p(x)$ be their normalized diagonal count at external value $x$ with the same scaling as $M$. Then
$$
                  p(x)=2^{-B}\chi(x)^h+o_{L^1}(1),                     \tag{5}
$$
where $L^1$ uses the uniform measure on that axis. In particular closing the top network gives at least $2^{-B-h}-o(1)$ as claimed. All restrictions are imposed on actual edge values, with no counting of a virtual variable as a new choice.

For the bare wire (5) holds identically. Series multiplies the two diagonal profiles, which are bounded by one. Use $\chi^2=\chi$. At a core, the diagonal restriction leaves an ordinary closed core with a weight $p_f$ on every non-root edge. We may replace all these weights by the proposed main terms at mean cost $o(1)$ on the root edge. Indeed a fixed value at any one edge extends to at most $n^{l_C/2}$ core assignments by choosing a spanning tree avoiding that edge. Telescoping costs at most the sum of the normalized $L^1$ errors.

On a simple core the remaining $\chi$ tests are already satisfied by $D$. The unweighted diagonal count has mean $\beta+o(1)$ by the binary flow and incidence argument of [ambient parity §§4–5](ambient-parity.md) applied only to $D$. This part of that proof needs no tags. By §5 its mean positive excess above $2^h\beta$ tends to zero, since the diagonal is bounded by the row sum. When $h=1$ it also vanishes off $\{\chi=1\}$. In either case the proposed upper profile has mean $\beta$. The agreement of the means and the upper estimate give $L^1$ convergence to $2^h\beta\chi^h$. Multiplying back the child constants gives (5) exactly with the stated $B$.

At $\Theta$ the two vertices use the same actual triple in the full table $T$. For every fixed external value there are exactly $n$ choices, uniform on each of the other axes. At most one child main term includes a factor $\chi$, and such a factor averages to $1/2$. This gives the $\Theta$ rule. The induction proves (5) and sharpness.

The repeated use of the same actual triple at $\Theta$ and the equality imposed on the terminals of each inserted network are essential to this lower proof. Even if $G$ is simple, the latter may identify distinct edges. In contrast, the three-edge-connected simple case already has the sharp injective assertion of ambient peeling §1.


## 8. An intrinsic rank formula and an independent count in the tagged tables

There is a direct formula with no chosen decomposition. A binary flow assigns one bit to each edge with even sum at each vertex. Identify edges whose values agree in every binary flow. Distinct edges are equivalent precisely when they form a two-edge cut. One implication uses the sum over a side of the cut. For the other, a spanning tree avoiding both edges allows independent values on them. Each class has a single colour by §2.

Label a vertex by its ordered triple of incident **classes**. Form a binary matrix $J_S$ with one column for each class on a selected axis and one row for each vertex whose triple occurs **only once**, putting ones on its selected classes. Then
$$
                          A=\operatorname{rank}_{\mathbb F_2} J_S.       \tag{6}
$$

To prove this, consider splitting a closed graph along any two-edge cut, closing both sides by one replacement edge each. Binary flows before the split are exactly pairs of flows after the split with equal bits on these two replacement edges. In either side the replacement bit takes both values. Thus its internal class identifications persist without new ones, and the only identification across the split is that of the two replacement classes. Indeed any different linear form on the flow space of that side is independent of the replacement bit, as distinct nonzero binary linear forms are independent. In particular no ordered class triple is shared across sides.

Iterating gives singleton triples exactly at the vertices of simple cores. At each $\Theta$ the two vertices share a triple. There are no other multiplicities. This applies also to the grammar of §2. Closing a series join glues the two closure graphs along their distinguished edges by a two-edge cut. Inserting a nonbare network at a core edge does the same with that core edge and the network's closure edge. Both descriptions identify only the indicated classes.

For $|S|\ge2$ the rank adds in each gluing. A simple core has incidence rank $l_C-c_S(C)$ and its row span contains no single coordinate vector on a selected edge. Such a vector would give a one-edge cut in the selected graph, impossible for cycles or for the whole core. A $\Theta$ has zero rows in this calculation. Upon gluing along one column the two row spaces intersect trivially, since any vector in the intersection would be supported on that single column. Their sum still contains no unit vector. For example to give a unit away from the join, the summand on the opposite side would have to vanish off the join and hence be zero. A unit at the join itself is equally impossible. Gluing on an unselected edge simply keeps disjoint columns. This proves (6) for two and three pivots.

For $S=\{s\}$ the rank counts selected classes touched by any simple-core vertex. In a closed network let $h$ indicate whether the distinguished class is selected and touched, and $B$ count touched selected classes other than this one. Series identifies the distinguished classes, hence takes the maximum of the two indicators. At a simple core all its own selected classes are touched, regardless of attachments. At $\Theta$ neither vertex adds a condition, and the two inserted classes are distinct from the distinguished class. This recovers exactly the other rules of §3, proving (6).

**Direct error estimate.** In the tagged tables of [ambient parity §§3–4](ambient-parity.md), the full normalized count equals
$$
                   2^{-\operatorname{rank} J_S}+O_G(1/M).              \tag{7}
$$
This gives another lower proof and a rate for these particular tables. Use uniform base flows and exclude coincidences between inequivalent classes, at total cost $O_G(1/M)$ by pair independence. On the excluded flows each of the $2^l$ prescribed sign patterns allows at most $|U|^{1+l/2}$ lifts by affine tree elimination. On any remaining base flow two base cells are identical exactly at the two members of a duplicated triple.

For sufficiently large $m$, summing the tag equations and using interpolation forces sign zero at singleton triples and equal signs on each duplicate pair. Fix any pattern with these properties. Its prescribed shifts sum to zero over the graph and also over either side of every two-edge cut, since a duplicated triple is never split. The affine fibre equations therefore admit precisely $|U|^{1+l/2}$ solutions **before** the reading tests, by tree elimination and the redundant last equation. In each solution the values on equivalent edges agree by summing on a cut.

Under the uniform affine solution the visible bit read at each selected class is uniform, since the underlying flow at any edge is uniform. Different classes read different coordinates, so these bits are independent even with the shifts fixed. For any assignment of the class bits satisfying $J_S$, the prescribed signs are determined uniquely, with duplicate signs automatically equal. Conversely these are all possible assignments. If there are $q$ selected classes, each valid bit assignment contributes exactly $2^{-q}|U|^{1+l/2}$ lifts for its corresponding sign pattern. There are $2^{q-\operatorname{rank}J_S}$ such bit assignments. This proves (7).


## 9. Finite checks and a Ramsey corollary

[Finite checker](check_ambient_networks.py) fixes the first matching and quotients the other two by permutations preserving that matching, allowing parallel edges. Through eight vertices there are $1,4,11,60$ connected orbits in increasing even orders, representing $1,8,200,9984$ labelled choices with the first matching fixed. The test enumerates actual binary flows, identifies their equal columns, compares them with every two-edge cut and checks the rank and forced columns across all such splittings. Including intermediate graphs and the example of §1, it checked 805 ranks and 1,400 cut rules. For simple cores it verified 5,688 two-path and 1,008 last-vertex tests. Independently, using a distinct visible coordinate per class, one tag per distinct ordered triple and sampled shifts zero on the incident classes, direct binary elimination on 1,064 full systems gave exactly the exponent in (7). No asymptotic removal or cut argument is certified by these tests.

As a corollary of the marked-role step alone, if a fixed simple core is present and the ambient count is $\Omega(n^{1+l/2})$, then in every two-colouring of a near-full table **one common colour has cubic matched count on all three pivots**. Indeed, otherwise on a subsequence each colour has a sparse pivot, possibly different for the two colours. Both have density tending to half by the separate one-pivot bounds and near-fullness. Apply the marked-role estimate at the same simple-core vertex for both marks. The two negligible counts cover all assignments. This is a direct consequence of [triangle switches](../triangle-switches.md) and [mixed four-table tests](../mixed-four-tables.md). It requires no numerical exponent test. If every core is $\Theta$, every full Latin table has normalized raw count one by recursively transmitting identical values and using the upper bound by a spanning tree. These diagrams alone cannot give this Ramsey criterion in view of [three stars](../three-stars.md).

