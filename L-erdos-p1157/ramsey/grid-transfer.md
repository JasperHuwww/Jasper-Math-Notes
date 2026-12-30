# From abundant six-edge grids to arbitrary finite colourings

[PROOF, provisional hand proof] This settles the question left in [joint box labels §7](joint-box-labels.md). All densities refer to sequences with fixed positive constants. No claims of priority. The only external extremal input for the basic result is graph triangle removal.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$. A grid means six triples on nine vertices with edge intersection graph $K_{3,3}$. Write $K(E)$ for the unordered grid count in this note, distinct from the reversal statistic in [internal reversals](../internal-reversals.md). Then
$$
          K(E)=\Omega(n^4)
          \quad\Longleftrightarrow\quad J(E)=\Omega(1),             \tag{1}
$$
where $J$ is the normalized joint-label moment in [joint box labels (1)](joint-box-labels.md). In particular, if $K(E)\ge\delta n^4$, then in **every fixed finite colouring** of $E$ there is one colour with
$$
  \Omega_{\delta,q,k}\big(n^{\lfloor(k+2)/4\rfloor+2}\big)
  \quad k\text{-sets of triples on exactly }k+3\text{ vertices}       \tag{2}
$$
for every fixed $k\ge6$. Here $q$ is the number of colours. For $k=6$ one can require actual grids with the optional edges of joint box labels (5) in the same colour. There is also a region of $\Omega(n^2)$ cells all of whose positive-density subsets have positive normalized grid count.

The passage to a colour class below can be done **before** the transfer, using the colour of just one of the six cells. In particular it does not presume a monochromatic initial grid. Neither prisms nor ordinary Latin octahedra can be substituted indiscriminately for grids.

## 2. Six unrelated tables

Use nine sets of size at most $n$, indexed by positions in a $3\times3$ array. A table on any three of them means a ternary relation in which any two coordinates determine the third if defined. The six constraints are arbitrary such tables, one per row and column. Write an array as
$$
   \begin{array}{ccc}
        a & b & A\\
        c & d & B\\
        C & D & z
   \end{array},\qquad
   \begin{array}{lll}
       A=F(a,b), &B=G(c,d), &z=M(C,D),\\
       C=H(a,c), &D=K(b,d), &z=L(A,B).
   \end{array}                                                       \tag{3}
$$
Here $K(b,d)$ denotes a two-input table, unrelated to the grid-count notation $K(E)$. We require all evaluations to be defined. There are at most $n^4$ assignments by choosing $a,b,c,d$.

**Claim.** If there are at least $\delta n^4$ successful assignments, possibly with additional restrictions, then the table $F$ has $J(F)\ge c(\delta)>0$. The claim holds equally at any other single role, by permuting the array or transposing it. Its conclusion only uses the cells actually seen at that role.

**Proof.** Fix $C,D$. For each successful position $(c,d)$, the values of $a,b$ are uniquely determined by $H(a,c)=C$, $K(b,d)=D$. Then $A,B,z$ are forced. So for $\Omega_\delta(n^2)$ choices of $C,D$ the graph on $c,d$ of successful positions has $\Omega_\delta(n^2)$ edges. Its proper edge colouring by $G(c,d)$ uses at most $n$ labels. Adding those labels as a third part gives one edge-disjoint triangle per edge. Graph triangle removal now gives $\Omega_\delta(n^3)$ ordered choices
$$
      (c,d),\quad (c',d),\quad(c,d')\quad\text{successful},\qquad
      G(c',d)=G(c,d')=B'.                                           \tag{4}
$$
Indeed the triangle at $(c,d,B')$ recovers the other two positions. Only $O(n^2)$ choices per fixed $C,D$ have $B'=B$. Discard these. The retained count is $\Omega_\delta(n^5)$ over the fixed pairs.

Take $i=(c,d,B')$ as index. It determines $B,c',d'$ by Latin uniqueness. Define partial injections by
$$
 H(f_i a,c')=H(a,c),\qquad K(h_i b,d')=K(b,d),\qquad
                         L(g_i A,B')=L(A,B).                       \tag{5}
$$
At the other two successful positions $z=M(C,D)$ has not changed. The first position in (4) therefore supplies a cell $(a,b,A)$ with
$$
             F(a,b)=A,\qquad
            F(f_i a,b)=F(a,h_i b)=g_i A .                          \tag{6}
$$
In particular the two new cells are at the **same output**. They come from different successful arrays. No fourth position $(c',d')$ was required.

For each fixed index and source cell, all of (4) and $C,D$ are recovered. The sets $S_i$ of source cells have total size $\Omega_\delta(n^5)$ over at most $n^3$ indices. Prescribing $A,A'$ leaves at most $n^2$ indices with $g_i A=A'$: choose $c,d$, then $L(A',B')=L(A,G(c,d))$ determines $B'$. Here and in subsequent counts the maps may be restricted to their used domains. This proves exactly the hypotheses [joint box labels (9)–(10)](joint-box-labels.md).

For clarity the return to (1) can be made directly, without the inverse-composition step used for hereditary statements in that note. Take the $\Omega_\delta(n^3)$ indices with dense $S_i$. For each take all ordered rectangles in the projection of $S_i$ on the $a,A$ coordinates, giving $\Omega_\delta(n^4)$ per index by Cauchy twice. A first corner $(a_0,A_0)$ gives a paired anchor
$$
                \lambda=((a_0,f_i a_0),(A_0,g_i A_0)).
$$
The opposite corner supplies a paired entry of joint labels $(b,h_i b)$ inside its box by (6). The other two corners certify the neighbourhood conditions. For a fixed anchor at most $n^2$ indices are possible by the prescribed-output bound. At each index and anchor there are at most $n$ joint classes. Discarding occurrences with $m_\lambda(b,h_i b)<\eta n$ therefore costs at most $n^3 n^2 n\cdot\eta n=\eta n^7$ rectangles out of $\Omega_\delta(n^7)$. A fixed surviving marked occurrence determines the rectangle once the index is known, so $\Omega_\delta(n^5)$ occurrences counted without the index have multiplicity at least $\eta n$, for $\eta$ fixed small enough. This is $J(F)=\Omega_\delta(1)$ as claimed.

The proof works with arbitrary restrictions on the successful arrays because it never asks a recombined $3\times3$ array to pass the restriction. It only uses the three actual successes in (4).

## 3. Application to grids and colours

At each grid, its two independent triples of edges play the roles of the rows and columns. Every row-column pair meets at a different vertex. Indeed a vertex in three edges would give a triangle in the intersection graph. Thus the array (3) is the array of intersections. In the tripartite case take the notation of [joint box labels (4)](joint-box-labels.md). One permissible order is
$$
             \begin{array}{ccc}
               p&s&z_0\\
               b_0&t&x\\
               v&y&e
             \end{array}.
$$
Each row and column is a cell of $E$ in a prescribed coordinate order. In particular $F$ takes a row and label to a symbol, exactly as needed. Equivalently one can pigeonhole a fixed assignment of the part orders and choose the first row order freely. The number of orderings of a grid is bounded by an absolute constant. This gives one direction of (1). The other is [joint box labels §§2–3](joint-box-labels.md), using triangle removal on the joint label classes.

For (2), keep only initial arrays with the first-row cell in one fixed colour class accounting for at least a $1/q$ fraction of the arrays. In §2 restrict $F$ to these cells. Its other two cells in (6) are in this same class. Apply joint box labels §§2–3 inside the class. The hereditary region follows either from (8) of that note or as follows. In the initial arrays, at most $n^2$ assignments use any specified $F$-cell, by choosing $c,d$. Retain the $F$-cells with at least $(\delta'/2)n^2$ assignments, where $\delta'n^4$ arrays were used. At least $(\delta'/2)n^2$ cells remain, and every subset of these of size at least $\alpha n^2$ preserves at least $(\alpha\delta'/2)n^4$ assignments as a first-row restriction, so §2 applies.

The same assertions with the grid hypothesis and conclusion (2) hold in a general linear triple system on $n$ vertices. For example, randomly assign the vertices to nine distinct position classes, keeping a fixed ordering for each grid when it respects its classes. Some partition retains at least a $9^{-9}$ fraction. For each row and column take the triples meeting its three specified classes. These six different tables satisfy the hypotheses. A single projected table uses three disjoint classes, so witnesses found there have exactly the stated spans also in the original host.


## 4. A nonplanar intersection graph is enough at its counting scale

Let $\mathcal P$ be a fixed connected linear triple pattern with $e$ triples, $v$ vertices, and every vertex in one or two triples. Its intersection graph has one node per triple and an edge for each vertex appearing twice. Suppose this graph is nonplanar. If a linear triple system on $n$ vertices contains
$$
                          \Omega(n^{v-e+1})                        \tag{7}
$$
injective copies of $\mathcal P$, then every fixed finite colouring satisfies (2) in one colour. In fact there is a partial Latin subtable with positive $J$ at any specified branch node of a chosen subdivision as below. The exponent in (7) is the general connected counting upper bound in this degree range.

Here is a version allowing a different table at every node. The pattern vertices are variables with domains of order at most $n$. An edge of the intersection graph is a shared variable, and a variable occurring only once is private. Require the three incident variables of each node (including its private ones) to form a cell of a prescribed partial Latin table. To see the upper bound, choose a spanning tree and prescribe the variables outside its $e-1$ edges. Working towards the root successively determines each tree variable by Latin uniqueness. The final node may impose a consistency check.

By [Kuratowski's theorem](https://math.mit.edu/~djk/18.310/Lecture-Notes/kuratowski_notes.pdf), the subcubic intersection graph contains a subdivision $S$ of $K_{3,3}$, since a subdivision of $K_5$ needs degree four. Write $l$ for the number of internal subdivision nodes. There are $6+l$ nodes and $9+l$ edges in $S$. We use the specified subdivision edges only, and allow additional edges between its nodes.

Contract $S$ to a root and choose a spanning tree on this contraction, ignoring loops. Prescribe all variables outside the subdivision and outside this tree, including any external chord that becomes a loop. The number prescribed is
$$
             v-(9+l)-\big(e-(6+l)\big)=v-e-3.                      \tag{8}
$$
All remaining variables outside $S$ are recovered at the nonroot nodes as before. Thus at least $\Omega(n^4)$ successes remain for one fixed outside assignment under (7).

The six branch nodes already have all their variables on subdivision edges. At each internal path node the third variable has just been fixed, so the two path variables are related by a partial bijection. Compose along each of the nine paths. Use the variable at the first end as the variable for this path, and reindex the table at the other end by the composed partial bijection. The resulting six tables are partial Latin, and every surviving assignment gives one successful array (3). No two surviving assignments can give the same array by injectivity along the paths. Orient paths from one side of $K_{3,3}$ to the other so that the specified branch node needs no coordinate change. Applying §2 at that node proves the mixed statement.

For a single host use a random partition into $v$ named classes and retain injective copies respecting their prescribed classes, at constant cost. At the chosen branch node a further constant-cost restriction to one colour preserves (7). Apply the mixed argument, then §§2–3 of joint box labels. This also explains why the claim does not require the entire pattern or host to be tripartite. The bound (8) uses the degree-two restriction. Treating a variable used three or more times as several independent edges would not prove the same implication.

[LITERATURE] The six-table equation obtained by eliminating the intermediate variables of (3) is the generalized bisymmetry equation. The exact universal identity for quasigroups and the graph representation of generalized quadratic equations are classical. See [A. Krapež, Special graphs and quasigroup functional equations, section on generalized bisymmetry](https://www.mi.sanu.ac.rs/conferences/Quasigroups.pdf). The argument above uses positive-density success on partial tables. It does not derive abelian group representations or use an exact-identity theorem on a subset.

## 5. A full Latin square separating the grid and prism hypotheses

[PROOF, counterexample to the exponent for arbitrary colourings] Let $G=S_3^m$, $n=6^m$. Use two copies of $G$ in each of the three parts, called inner and outer. Denote the inner variables by $r,s,t$ and the outer variables by $a,b,c$, respectively. The table with row and label as inputs is
$$
 \begin{array}{c|cc}
     &s\ \text{inner}& b\ \text{outer}\\\hline
   r\ \text{inner} & sr\ \text{outer} & r b^{-1}\ \text{inner}\\
   a\ \text{outer} & s^{-1}a\ \text{inner} & ab\ \text{outer}.
 \end{array}                                                       \tag{9}
$$
Each block is an isotope of a full group table (interchanging the two inputs is also harmless). On each row and column the two output parts differ. This is a full Latin square of order $2n$.

For arbitrary $a,b,t$ put
$$
                 s=at^{-1},\qquad r=tb,\qquad c=ab=sr.
$$
The cells at these two rows and two labels form an intercalate. We obtain $n^3$ distinct mixed intercalates since the outer row, outer label and inner symbol recover the parameters. Fix $a,b$ and use two different values of $t$. For each value the three cells
$$
                    (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
meet pairwise at their three inner vertices. The two triangles are disjoint on the inner vertices, and the shared outer vertices match the three pairs of cells between the triangles. This gives $n^2\binom n2$ distinct nine-point prisms. The fourth cell $(a,b,c)$ is available but not used in those sets.

Colour only by the row part. Within one colour the two blocks share the row set but have disjoint label sets and disjoint symbol sets. Every monochromatic grid or prism is contained in one block. Indeed after deleting row intersections in the intersection graph, the union of the label and symbol perfect matchings is a simple two-regular graph with even cycles on six nodes, hence a single six-cycle. Every step stays in a block. Likewise an intercalate stays in one block by its two labels and two symbols.

Apply [joint box labels (16)–(18)](joint-box-labels.md) to each colour, using the single-block bounds on grids, prisms and intercalates. In each colour the number of six-sets on at most nine points is
$$
                     \Theta(n^3 4^m)=o(n^4).                       \tag{10}
$$
The lower bound follows within one block. This estimate allows sets using both blocks when they have a degree-one vertex. Also the total uncoloured grid count is $o(n^4)$ by (1)–(2) and (10).

Thus even for a full Latin square, $\Omega(n^4)$ prisms, $\Omega(n^3)$ intercalates, and $\Omega(n^4)$ general six-sets on at most nine points **together** do not suffice to guarantee an order-$n^4$ monochromatic six-set count. This example does not obstruct order $n^3$, existence, or the positive-grid theorem. The construction also has positive ordinary octahedron density since any one block is a full group table of order $n$.


## 6. Finite checks

[DATA] [check_grid_transfer.py](check_grid_transfer.py), seed 1157243, used 240 systems of order two to six, with separate reindexing at the nine positions, independent thinning of tables, additional restrictions and all six choices of the distinguished role. It checked the reconstruction, injections, rectangle memberships and finite loss bounds on 44,059 successes, 97,108 recombinations and 2,022,712 returned rectangles. For a subdivided grid with an extra chord and an exterior node, all 224 exterior choices gave the same assignments in the direct and contracted systems, 20,514 in total.

For (9) the small groups were cyclic of orders two through four, then the symmetric group of degree three. The ordered counts of genuine grids divided by six and the monochromatic six-set counts in each row colour were as follows.

| Order of doubled square | Grids | Monochromatic grids | Six-sets on at most nine points per colour |
| ---: | ---: | ---: | ---: |
| 4 | 16 | 0 | 8 |
| 6 | 12 | 12 | 168 |
| 8 | 192 | 64 | 1056 |
| 12 | 1344 | 48 | 5424 |

Here a grid has six readings of the displayed array with prescribed part orders. The six-set calculation combines two support histograms per colour by exact convolution over their common row masks. These are finite checks only. They neither prove the graph removal step nor estimate its constant.
