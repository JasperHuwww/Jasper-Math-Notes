# Ambient counts across two-edge cuts

[PROOF, provisional hand proof] We extend the three-edge-connected count of [Ramsey, ambient peeling](ramsey/ambient-peeling.md) to **all connected properly three-edge-coloured cubic multigraphs without loops**, including simple graphs with two-edge cuts. We use the construction of [Ramsey, ambient parity §§2–3](ramsey/ambient-parity.md), with no auxiliary tags. Counts here are raw, with coincidences allowed. Injective sharpness need not follow from this construction.

## 1. Statement

Let $T$ be a partial Latin table of order $n$ and $E$ a mark of density tending to $1/2$ with $o(n^3)$ wholly marked matched pairs with both crosses marked at each pivot in a fixed nonempty set $S$ of axes. Write $D=T\setminus E$. Fix a connected cubic diagram $G$ with incident edge colours $X,Y,Z$ once each at every vertex. Each edge carries one variable in its axis, and every vertex tests $T$ on its three incident variables in axis order. Write $l=|V(G)|$, $g=|E(G)|-l+1$. Then
$$
          \frac{N_G(T)}{n^g}\le 2^{-b(G,S)}+o(1).                   \tag{1}
$$
The following exponent is exact, simultaneously for every fixed diagram, for a single sequence of full tables for this $S$.

Split at two-edge cuts, capping both shores by an edge of the cut colour, until the pieces are three-edge-connected. A piece is either simple or a dipole (two vertices joined by three edges). The precise recursive convention, including a cut which uses a previous cap, is in §2.

* For $|S|\ge2$ add $|V(H)|-c_S(H)$ for every **simple piece** $H$. Here $c_S$ is the number of components on its vertices retaining only edges with colours in $S$. Dipoles cost zero.
* For $S=\{s\}$ count the distinct edges of colour $s$ on the simple pieces, **identifying the two caps of each split**. An identified class touching only dipoles costs zero. An equivalent rule is given in §2.

In particular two copies of $K_4$ spliced by cutting an edge of the same colour in each and connecting the two pairs of ends give exponents $3$ for that one pivot, $4$ for either other single pivot, and $6$ for two or three pivots. For three pivots the graph is connected on eight vertices but the exponent is six. A naive connected incidence rank of seven would fail.

## 2. A recursive presentation

There is no bridge. The number of edges of each colour leaving a set of vertices has the parity of the size of that set. Thus a cut of size two has both edges of one colour, with different endpoints on each shore. Each shore is connected, since every nonempty proper subset has at least two edges leaving it. Capping preserves the proper colouring. A three-edge-connected piece on more than two vertices has no parallel pair, by considering the cut around its endpoints.

Here is an explicit procedure for the identifications. Initially each edge carries an empty list. Choose a smallest nonempty shore of a two-edge cut. Its capped piece $H$ is three-edge-connected. Indeed a two-edge cut in it has a nonempty proper side containing at most one endpoint of the cap. This side gives a smaller shore of the original graph, since at most one cut edge towards the complement must be restored. Save $H$ with this cap distinguished as its port, and with all lists on its other edges. Replace the shore in the remaining graph by a new edge of the cut colour carrying, in series, the old list from the first boundary edge, this new ported piece, and the old list from the second boundary edge. Use the actual traversal directions, reversing old lists and interchanging port ends where necessary. Continue to a three-edge-connected root.

Equivalently each edge of a piece, except its own port, is a chain of zero or more ported pieces joined by single wires of its colour. Replacing the whole chain by equality recovers that edge. For a single pivot, an ordinary selected edge of a simple piece, including the root, contributes one. A selected port of a simple piece contributes zero locally and requests one charge on its containing edge. At a dipole an ordinary selected edge contributes one exactly if some member of its chain requests it. A selected port of a dipole requests nothing. An ordinary edge here means any edge except the piece's own port. These rules just count one per selected class reaching a simple piece. All children on the same chain refer to the same parent edge. The proof of sharpness will also show that the result does not depend on the choices of shores.

Every simple-piece vertex lies at a branch of a $K_4$ subdivision in the original diagram. In its piece, delete the vertex and take a cycle in the remaining graph of minimum degree at least two. Three disjoint paths from the vertex to this cycle give the subdivision. The path argument is recalled in §4. In restoring the diagram, every replaced edge can be routed through its chain by simple paths with disjoint interiors. For the port of the piece itself, the two outside ends are joined through the remaining connected shore, including any earlier chains at the split. These routes have no internal vertices in common with the piece or its other chains.

Consequently assignments with a specified simple-piece vertex in $E$ have count $o(n^g)$, by the freezing and suppression in [mixed four-table tests §2](mixed-four-tables.md) followed by [triangle switches §5](triangle-switches.md). In that argument a parallel edge outside the subdivision is just a separate variable. The four-table count at the chosen role would violate the equal-cross conclusion for $E$ with board colour $1_E$. We can therefore use $D$ throughout the simple pieces and $T$ at the dipoles. From [ambient switches §2](ambient-switches.md), for each $s\in S$ and arbitrary sets $I,J$ in the other two parts the projection of $D$ there satisfies
$$
              |D_{\widehat s}\cap (I\times J)|
                     \le |I||J|/2+o(n^2)                         \tag{2}
$$
uniformly. Only this upper bound and Latin uniqueness are used below.

## 3. Open chains and their normalization

In a chain insert a variable at both ends and sum over all internal variables with those ends fixed, dividing by $n^{h/2}$ for $h$ internal vertices. This gives a nonnegative matrix $K(u,v)$. An empty chain has matrix $I$. Composition is ordinary matrix multiplication, reversing takes transpose. For a single piece with port $ab$, the two half-edges replace the port. Count $u$ at $a$ as an input and $v$ at $b$ as an output. For fixed $u$, choose a spanning tree after deleting the port, assign the $|V(H)|/2$ remaining internal edges freely and solve towards $b$, finally determining $v$. With child matrices equal to partial permutations the same argument transports edge values by their injections. It proves row and column sums at most one after normalization. The root has an additional free variable, so that the product of all normalizations is precisely $n^g$.

We may decrease a substochastic chain matrix by entries of total mass $o(n)$ at a cost $o(1)$ in the final normalized count. Indeed the rest of the diagram, open at this chain, is connected and has a substochastic matrix in the same normalization, by tree elimination. A remaining single wire acts as identity. The normalized pairing with the loss is bounded by its total mass divided by $n$. There are finitely many chains. In particular an upper bound $c$ on row and column sums in mean positive excess permits clipping both to $c$ by deleting $o(n)$ mass. This can be done in order, first rows and then columns.

A matrix with row and column sums bounded by $c>0$ is $c$ times a convex combination of partial permutation matrices. For completeness, divide by $c$, add a horizontal and a vertical block of diagonal deficits and put the transpose of the divided matrix in the remaining corner. This is doubly stochastic. Its positive support has a perfect matching by the neighbour count on every set of rows (or by the usual alternating path argument from an unmatched row). Subtract the smallest entry on the matching and repeat with common row sum reduced until empty. Restrict back to the original block. Thus when only row and column caps matter we may extract them and work with arbitrary partial bijections on edges. Each child matrix occurs just once.

For a chain write $B$ for the sum of all local charges **inside** it according to §§1–2. The induction, after the permitted clipping, gives
$$
   \max(\|K\|_1,\|K\|_\infty)\le 2^{-B},
   \qquad
   \frac1n\sum_{u,v}K(u,v)\le 2^{-B-1}+o(1)
                         \quad\text{if the chain requests a charge}.       \tag{3}
$$
The matrix norms are maximum column and row sums. A request can occur only for one pivot on a chain of that colour, when a member has a simple piece at its top. Both conclusions pass through serial multiplication. For the second use the improved total mass of just one requesting member, the column caps of the preceding product and the row caps of the following one. This is why several requests in series cost just one half.

## 4. A selected output in a simple piece

We give the elimination details also for an open piece, where the port input may be restricted to an arbitrary set. After extracting all child caps fix partial bijections along internal edges. On each edge take its variable at a specified end and transport to the other. We can complete a partial bijection to a permutation and impose a unary restriction for its domain. For an upper bound we may simply drop these domain restrictions.

Use any of these three orders on a simple three-edge-connected piece $H$, with $l_H$ vertices.

1. For a closed root, orient a spanning tree towards a root vertex $b$. Process children before parents. Each vertex other than $b$ outputs the edge to its parent, and drop the final test at $b$. The initial number of free variables is $d=l_H/2+1$.
2. With port $ab$ and $u$ restricted to a set $U$, use a spanning tree of $H-ab$ towards $b$. Start with the non-tree internal variables and $u$ free in $U$. Process as above. At $b$ allow at most one final output $v$. Again $d=l_H/2+1$, with initial count $|U|n^{d-1}$.
3. For the improved total mass with one selected port, discard $b$ first, since $v$ is determined if available. Use a spanning tree of $H-b$ towards $a$ and output $u$ at $a$ last. The other two edges formerly leading to $b$ are free, each incident to only one remaining vertex. Here $H-b$ is connected, since a component of it has at least three edges to $b$. The number of initial free variables is again $d=l_H/2+1$.

For each processed vertex $x$ with a designated output, the count cannot increase. If its output has colour in $S$, the new count is at most half the previous one plus $o(n^d)$ uniformly. This includes the final $a$ in order 3. To verify it, let $P$ be the earlier processed vertices, and take as sink set all vertices outside $P\cup\{x\}$ in the original piece. The sink contains $b$. There are three edge-disjoint paths from $x$ to this set, ending on first entry. Indeed contract the sink, put unit capacities in each direction and augment along residual paths. Stopping below value three would exhibit a cut of size at most two by taking the reachable set. Cancel opposite units and cycles. Internal vertices on the resulting paths are disjoint by cubicity. The three paths use all three initial edges. One, on the designated output, ends immediately, including $ab$ at the last step of order 3.

The other two paths run through $P$ to free ends. In order 2, if one uses the port then it ends there at the variable $u$ with its unary restriction, without continuing through $b$. All variables used on the two paths are available before this step. More precisely, the available variables are the $d$ initial ones plus one output per earlier vertex. The partial count is exactly the number of assignments to these variables satisfying the earlier tests and the initial unary constraint, by unique determination of outputs.

If the paths have $p$ internal vertices they involve $p+2$ variables. There are at most $n^{d-2}$ possible off-path assignments satisfying the tests on the other $|P|-p$ earlier vertices. Indeed each connected component of those vertices has a boundary edge off the two paths, by connectedness of $H$, with its variable available since it touches $P$. Use this edge and an internal spanning tree to solve one variable per vertex towards the boundary. All other off-path variables can be fixed freely, giving exponent
$$
                  d+|P|-(p+2)-(|P|-p)=d-2 .
$$
For each such assignment, the passing values on the two paths correspond bijectively to a Cartesian product in the two input variables at $x$. Every earlier path vertex gives a partial injection along the path since its third variable has been fixed. Even a chord between the paths is fixed. A restriction on $u$ either has already been tested or affects just one path. Apply (2) to this Cartesian product. This proves the claimed factor, including paths of one edge.

In orders 1 and 2 choose a spanning tree containing a maximal forest of the selected edges available for that tree. For order 1 this gives $l_H-c_S(H)$ factors. For order 2 deletion of the port preserves this number if it is unselected or if $|S|\ge2$, since every selected edge then lies on an alternating cycle with another selected colour. For a single selected port we lose exactly one factor in order 2. Thus in order 2, after dividing by $n^{d-1}$, the sum of the row sums over any $U$ is at most the desired cap times $|U|$ plus $o(n)$, including the extracted child factors. Choose $U$ to consist of the rows exceeding the cap. Reverse the port for the analogous column assertion. Clipping is justified by §3.

In order 3 all selected edges except the port form a matching inside $H-b$, so put all of them in the tree. The final output $u$ restores precisely the missing factor for the total, proving the request in (3). Requests coming from children on selected edges of a simple piece require no further loss in the estimate, since these edges have already been counted.

## 5. Dipoles

At a ported dipole let the other two matrices be $K_1,K_2$, with row and column caps $c_1,c_2$. For input $u$, choose a value $w$ on the first wire at the first vertex. It determines the other value $z(w)$ by the Latin property. The two outgoing wires at the second vertex determine the output there. Thus the row sum is at most
$$
       \frac1n\sum_{w\ {\rm available}}
                  \left(\sum_{w'}K_1(w,w')\right)
                  \left(\sum_{z'}K_2(z(w),z')\right)
                        \le c_1c_2 .
$$
If the single selected colour occurs on a requesting chain, call it the first wire. We gain the extra $1/2$ by the total mass in (3) and the other row cap. Reverse for columns. A dipole with selected port imposes no request. This proves (3) throughout, since the extra $o(1)$ in the row or column cap can be clipped.

At a closed root dipole choose two variables at the first vertex, determining the third. The sum over all three other ends is bounded by the product of the three row sums. After dividing by $n^2$, extract the caps with one extra half if there is a request, by taking the requesting edge among the two free variables. There is no need to test $D$ at either dipole vertex. Together with §4 this proves (1).

## 6. Attaining the bound

Use the full Latin table of [ambient parity §§2–3](ramsey/ambient-parity.md), with base $V=\mathbb F_2^m$, $M=2^m$ and fibre $U=\mathbb F_2^V$. For a base triple $x+y+z=0$, let $q_A$ be the inversion parity of the three ordered classes of $x,y,z$ modulo $\langle A\rangle$, zero on ties. In particular $q_x=q_y=q_z=0$. Read on each selected axis the bit of that wire's fibre string at its own base value. Let $s$ be the sum of these selected bits. The fibre equation is
$$
                          u+v+w=s q .
$$
Any two actual inputs give exactly one completion, since changing the candidate unknown by $q$ does not change $s$. Mark $s=1$. For one or two selected axes its density is half by choosing the output on an unselected axis. For three axes the density is $(1-M^{-2})/2$, since the sign is a nonzero linear form on the two free fibres except over $(0,0,0)$ where it vanishes. At a selected pivot, say $z$, two matched marked ends have the same actual $(z,w)$. The base cross label is $A=x+y'=x'+y$. As in ambient parity, the two predicted cross signs in additive bits differ by $q(x,y,z)_A+q(x',y',z)_A$. This follows by adding the two actual endpoint equations at coordinate $A$ and using that their selected bit sums agree. The two classes of the moving base inputs interchange since $x'=y+A,y'=x+A$. Except for a tie the difference is one. A tie costs $O(1/M)$ in the normalized pair count by the free choice of the base pivot and the two base inputs before testing the mark. The same holds for any chosen orientation.

Restrict to assignments in which **every chain has equal end values**, every simple piece uses binary addition and passes $s=0$, and each dipole uses two copies of the same actual cell, allowing either sign. No demand for distinctness is made. We count just these assignments.

First choose uniform binary base flows. At the root these are ordinary flows, with $M^{l_H/2+1}$ choices. In a child keep the prescribed port value at both ends, with $M^{l_H/2}$ choices. These formulas follow by solving along a tree, avoiding the port when given. Every edge value is uniform marginally, by induction, including on dipoles. On each simple piece the unconditional local flow is uniform and each pair of edges is independent, by choosing a spanning tree avoiding both. Thus outside an $O_G(1/M)$ fraction all base edge values within each simple piece are distinct. No independence across different pieces is needed.

Fix such a base assignment. Before testing any signs, use the same tree sampling in the fibre vector spaces on simple pieces. At a dipole choose a uniform actual fibre completion in its base cell, with the port value fixed if applicable. Two free fibre variables at the root dipole or one at a ported dipole suffice. The bit at the third coordinate is unaffected by the shift there. Every series member sees the same prescribed fibre value. The number of equally likely choices is $|U|^g$, and assignments are distinct, since cutting open the original wires recovers all the choices.

At a simple piece the selected bits on all nonport edges are independent fair bits even after fixing the port string, since the base indices in the piece are distinct and the remaining flow is uniform in each coordinate. Any one other edge value is uniform conditional on the port by two-edge deletion. The selected equations have binary incidence rank $l_H-c_S(H)$. For at least two colours this rank survives deleting the port column if selected, and the prescribed bit is consistent because that column is in the span of the others. For one colour each selected bit simply has to be zero. Thus in the latter case a simple piece with selected port requests exactly that one bit from the parent, and pays for all ordinary selected edges locally. In a chain these requests are identical. A dipole with an ordinary selected edge pays one half exactly when the chain on this edge requests the zero bit, since it can use that edge as a free fibre choice. A dipole with selected port does not constrain its bit.

Working upwards gives probability $2^{-b(G,S)}$ on every good base assignment. Multiplication by $M^g|U|^g=n^g$ and (1) prove sharpness. This proves in particular that any valid presentation gives the same exponent. The argument proves the limit, without an upper error rate for general two-edge cuts.

## 7. A rank formula and prescribed dipoles

There is a direct way to compute the exponent without choosing a decomposition. On binary flows of $G$, give each edge its coordinate functional. Identify equal functionals. An equivalent test on distinct edges is disconnection upon deleting the pair. Indeed if deletion keeps the graph connected the two values can be prescribed arbitrarily using a spanning tree avoiding both. Otherwise summing the vertex equations over a shore gives equality. No functional is zero. Each class lies in a single axis.

At each vertex take the ordered triple of classes in axis order. The triples occurring twice are precisely the pairs of vertices of dipoles, each occurring just twice. All simple-piece vertices have unique triples. To see this, the decomposition describes the uniform flow by independent successive extensions as in §6, now over $\mathbb F_2$. Distinct edges within a piece have distinct functionals. A child shares only its port class with the rest of the diagram. Every other edge there varies freely at fixed port even with the outside frozen, by the two-edge property. The same applies inductively within a chain. Virtual edge functionals refer to the identical readings of the connecting wires in the expanded diagram. Thus two pieces can meet in at most one class, and equality of triples occurs exactly at a parallel triple inside a dipole.

Make a binary matrix with one column per selected class and one row per **unique** vertex triple. Put ones on the incident selected classes. Then
$$
                        b(G,S)=\operatorname{rank}_{\mathbb F_2} M_S .    \tag{4}
$$
With one pivot this counts the different classes met. With two or more, each simple piece has incidence rank as in §1. At a port the row space on that piece cannot contain the singleton vector on the port since the port column is redundant. Consequently gluing along the port adds the ranks, even when several children meet in the same class. Equivalently, eliminate child rows using nonport columns only, recursively from the leaves. This proves (4).

One may add **both vertices** of any prescribed collection of dipoles to the test, requiring both to lie in $D$ or both in $E$, independently specified per dipole. Add one row for each such dipole in (4), retaining the simple-piece rows. The upper bound (1) holds with this new rank. The construction attains it whenever the resulting linear system with these right sides (zero for simple pieces) is consistent. With one pivot consistency just means no contradictory requirements on the same class. With two or more pivots the new rows cost one each and allow either bit.

Here are the additional details. At a tested dipole with an ordinary selected edge, fix the partial permutations after extracting the caps. For the row estimate test the first vertex. At fixed port value the number of choices of one additional input is at most the degree at this port value in the prescribed table. These degrees are at most $n/2$ in mean positive excess in units of $n$, by (2) or the corresponding half cut for $E$, taking the selected ordinary edge as output. This gives one extra factor in the cap after clipping. For columns, use the test at the other vertex. The closed case uses just the density. A request on that same selected edge is counted only once. If the sole selected edge is the port, keep the old caps but use the density on the first vertex integrated over the port for the improved total in (3). Thus this dipole now requests the port bit. On the lower side, exclude coincidences also among the three base values within each dipole, at the same $O_G(1/M)$ cost. A free selected nonport bit gives a uniform sign, since one can choose two inputs in a dipole, and any selected output bit sees a distinct coordinate. For a sole selected port the requirement is exactly its bit, passed to the parent. This proves the assertion. No matching lower bound is claimed for inconsistent requests or for opposite statuses at the two vertices of a dipole.

## 8. Comparison and checks

The general raw-count argument was also obtained in [Ramsey, ambient networks](ramsey/ambient-networks.md) during this work. The two-terminal normalizations agree. The additional prescribed dipoles in §7 and the strict injective loss in [predicted labels](predicted-labels.md) concern refinements of the raw result.

The [finite checker](code/check_codex_ambient_joins.py) used a canonical first matching and all choices of the other two through order eight, followed by seeded larger examples through order twenty. It retained 10,427 connected diagrams, 8,482 with dipoles in their decomposition. The full sample included 351 simple diagrams splitting at a cut of size two. It tested 16,023 pair deletions against the binary flow functionals, 450,695 rank comparisons including prescribed pairs and 3,108 small systems by enumerating the bits. In 60,550 unprescribed tests the unreduced incidence rank would give a different answer. These are checks on the graph and rank statements, not on the asymptotic upper bounds.
