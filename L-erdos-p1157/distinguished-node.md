# Which cubic diagrams can force ordinary octahedra in one specified role?

[PROOF, provisional hand proof] This note concerns **mixed** tests.
One table is specified and every other role can use a separate
partial Latin table. Repetitions are permitted. With these conventions
the branch condition of [mixed four-table tests](mixed-four-tables.md)
is exact. It is not a necessity statement for diagrams using the
same table at every node.

## 1. The alternatives

Let $G$ be a fixed connected simple cubic graph and $v$ a specified
node. Give every edge a variable with domain of size $n$. On the
three ordered slots at $v$ use a table $E$. Let $P_G(E)$ be the
maximum, over the auxiliary tables, of the simultaneous count divided
by $n^b$, $b=|E(G)|-|V(G)|+1$. Here $E(G)$ denotes graph edges.

* If $v$ is a branch of a subdivision of $K_4$, then
  $P_G(E)^8\le\mathcal N_E/n^5$.
* Otherwise let $j$ be the number of components of $G-v$. The exact
  values are
  $$
     P_G(E)=
     \begin{cases}
           |E|/n^2&j=1,\\
           \Delta/n&j=2,\\
           1_{E\ne\varnothing}&j=3 .
     \end{cases}                                                   \tag{1}
  $$
  In the middle case the component with a single contact specifies
  an axis at $v$, and $\Delta$ is the largest degree on that axis.

Hence for a dense table with negligible ordinary octahedron density,
the distinguished branch test is equivalent to $P_G(E)=o(1)$.
A decomposition into bounded-load auxiliary layers has the same
distinction between positive and vanishing normalized counts.

If instead any node has a private variable in the connected
three-slot diagrams of mixed four-table tests §2, the upper bound
already improves to $n^{v'-e'}$ with $v'$ variables and $e'$
constraints. Root the spanning tree at a node with a private
variable and leave that variable to be solved last. In particular
the extra power at the closed counting scale is meaningful only
when every variable is shared.

## 2. A test at one node

The first alternative follows by (1)–(2) of mixed four-table tests,
retaining the density through the averaging there. A branch requires
$G-v$ connected since the three neighbours of $v$ must remain linked.
Suppose $G-v$ is connected. Take a minimal tree in $G-v$ joining
the three neighbours of $v$ and add the three incidences at $v$
as edges to three separate formal leaves. The resulting tree has
a unique vertex $u$ of degree three. Its three arms give internally
disjoint paths from $u$ to $v$ in $G$.

If there is a path avoiding $u,v$ between interiors of different
arms, take a subpath with no further points on the arms. Then the
three paths and this subpath form a subdivision with branch nodes
$u,v$ and the endpoints of the subpath. Conversely, if no such
path exists, each nonempty arm interior belongs to its own component
of $G-\{u,v\}$. Every component meets an arm since the three paths
use all incidences of $u$ and $v$. Each component has exactly two
boundary edges, one at $u$ and one at $v$. There may also be the
direct edge $uv$.

In this last situation $v$ cannot be a branch. Indeed, removing
$v$ from a proposed subdivision would leave one cycle with three
paths to the former neighbours of $v$, ending at distinct points
of the cycle and otherwise disjoint from it and each other.
A cycle in $G-v$ cannot use $u$, which has at most one edge
into each component. Two of those paths would have to pass
through $u$, or one would start there and a second pass through it.
Both are impossible.

## 3. Counts through components

For a connected component $C$ of a graph cut write
$b_C=|E(C)|-|V(C)|+1$. With one boundary variable left to solve
and the others prescribed, choosing $b_C$ internal variables off a
spanning tree determines everything. Moreover there is a construction
giving exactly $n^{b_C}$ completions for every boundary choice
satisfying the following rule.

* For one boundary the rule can prescribe an arbitrary constant.
* For two boundaries the rule can prescribe an arbitrary bijection
  between their variables.

Identify the variables with the cyclic group of order $n$ and
orient the internal edges. Impose zero signed flow sum at each node
with opposite signs at the two ends of each internal edge. Use
opposite signs at the two boundaries in the second case. Reindex
a boundary by an arbitrary permutation to implement the requested
rule. For one boundary set zero using a translation. Each constraint
is Latin. Summing the equations gives the boundary rule and solving
the tree shows it suffices, without any field assumption.

For $j=3$, $b=\sum b_C$. Three constants can supply a chosen cell.
For $j=2$, $b=1+\sum b_C$. The single contact has at most one value
per internal choice, leaving at most $\Delta$ pairs on the other
component. This is attained by choosing a maximizing constant and
extending its partial matching to a permutation. For $j=1$ the
general upper bound follows by fixing a cell at $v$ and choosing
the $b-2$ free internal variables in $G-v$. In the nonbranch case
use §2. The two-contact components between $u,v$ have $\sum b_C=b-2$,
including zero contribution from a direct edge. Each can transmit
the chosen coordinate unchanged. At $u$ use a matching copy of
$E$ in the received slots. This attains $|E|n^{b-2}$, as claimed.

For instance the nonbranch case with $j=1$ is possible even in
a simple graph. Join $u,v$ by three separate copies of $K_4$ with
one edge removed, attaching the two exposed nodes in each copy
to $u,v$ respectively. Intervening auxiliary tables can transmit
all three inputs, whatever the specified table.

## 4. Dense tables with small ordinary count exist

Independently select each triple with probability $1/(8n)$. The
mean selected size is $n^2/8$ and the expected number of conflicting
pairs is at most $3n^2/128$. There are at most $n^{12}$ labelled
ordinary octahedra with all variables distinct within their parts,
so their expected count is $O(n^4)$ since the eight cells are distinct.
By concentration of the size and Markov on the latter two counts,
there is a choice with size at least $n^2/9$, fewer than $n^2/16$
conflicts and $O(n^4)$ nondegenerate octahedra. Remove an entry
per remaining conflict. The resulting dense partial Latin table
has $\mathcal N_E=O(n^4)$ by the [degeneracy bound](neighbour-octahedra.md)
on the remaining ordered count. This witnesses the distinction in §1.
It does not have any asserted scarcity of four-cell configurations.

## 5. For planar diagrams the rooted criterion goes both ways

Suppose $G$ is planar and $v$ is a branch as above. Then
$$
                  \liminf P_G(E)>0
                     \quad\Longleftrightarrow\quad
                  \liminf\mathcal N_E/n^5>0 .                     \tag{2}
$$
This uses separate auxiliary tables on the other nodes, with **no**
colouring assumption on the edges of $G$. For the same actual table
at all nodes see instead [face triangles §4](face-triangles.md).

For the reverse implication take separated metric coordinates with
error $\epsilon\le10^{-15}$ on a positive part of $E$ by
[Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9).
Use the normalized $R,B,P$ and dense cells $(r,i,z)$ of
[face triangles §2](face-triangles.md), with
$d(rz,Y_i)\le\epsilon$. The three slots can be assigned in their
prescribed order around $v$ by orienting the sphere and choosing
a starting corner. The three incident faces are distinct. Indeed
all three incident edges belong to cycles in the subdivision and
each therefore separates two different faces.

There are $f=b+1$ faces by Euler's formula. Give the incident faces
at $v$ the respective points $t,tr,trz$ for each such cell and
each $t\in R$. Give every other face an independent point of $R$.
Thus we have $\gg n^f$ choices. To each edge assign an orientation
in the dual graph. A directed pair of face points $u,w$ prescribes
the difference $u^{-1}w$. At the three edges of $v$ use the actual
values $r,z,Y_i$ with dual orientations from first to second,
second to third and first to third. These values have error at
most $\epsilon$.

On every other edge assign a deterministic centre at distance at
most $\rho=10^{-7}$ from the prescribed difference, using a maximal
$>\rho$ separated set of possible values. A dual loop from a bridge
needs just the identity. All lists have $O(1)$ entries in any ball
of radius $1/4$ and $O(n)$ entries in total. Indeed all points are
within $2\epsilon$ of $B^4P_0$ with $P_0=P\cup\{1\}$, so differences
are within $4\epsilon$ of $P_0^{-1}B^8P_0$. Apply the local packing
and covering proof of face triangles §2 with the two bounded outside
translations fixed, moving by $4\epsilon$ instead of $2\epsilon$
and using length nine. For the actual lists this follows directly
from separation.

At each other node use the ternary relation of all occurring
assignments. Going around the three corners, the product of the
three differences, each inverted if necessary, telescopes to the
identity, including when corners coincide. Thus the product of
the three assigned values in this order has distance at most
$3\rho$ from the identity. Two slots determine the third up to
a bounded number of choices by local packing and bi-invariance.
The number of distinct full assignments is $\gg n^{f-1}$.
Indeed with the edge assignments and the point $t$ given, the cell
at $v$ is known. Its three face points are then known. Extend along
a spanning tree of the connected dual from the known set. Each
new point in $R$ is determined by the incident difference to
within $\rho$ and hence uniquely. This bounds the load by $n$.

Finally split each auxiliary edge domain into boundedly many
sets of size at most $n$, leaving the domains at $v$ unchanged.
Colour each auxiliary relation by the bounded-load argument in
mixed four-table tests §2. Some choice of parts and layers retains
$\gg n^b$ assignments. Relabel the parts injectively on $n$ letters.
This proves (2). The planar converse uses only covering and the
external inverse theorem. It does not depend on bounded kernel
or the metric four-set bound.

## 6. Checks

[DATA] [Finite checks](code/check_codex_face_triangles.py) compared
an exhaustive disjoint-path search with §2 for 316 choices of
distinguished vertex. The branch case occurred 308 times and the
nonbranch cases $j=1,2,3$ occurred 2, 5 and 1 times respectively.
The two-contact transmission formula passed for 152 permutations.
The checks do not replace the metric argument in §5.
