# One switching function for all product maps

[JOINT CONSEQUENCE, provisional hand proof, 2026-12-28] The basic tetrahedron construction is the one in [grid crosses §3](ramsey/grid-crosses.md). We give a version with arbitrary restricted maps. A greedy covering step makes the conclusion simultaneous over **all** maps, including ones chosen after the switching function. This statement concerns a single orientation at any density. It uses no cut, spectral, group or half-density hypothesis.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square of order $n$, written $L(a,d)=v$. Write $F(a,d)$ for its domain indicator and $V_v$ for the matching of occupied cells with symbol $v$. Assume
$$
 C_Z=\sum_v\sum_{\substack{(a,d),(x,i)\in V_v\\(a,d)\ne(x,i)}}
           F(a,i)F(x,d)=o(n^3).                                    \tag{1}
$$
This follows if there are $o(n^3)$ four-edge sets on at most seven vertices. Fix the following two types of maps. Each coordinate function is a partial injection.
$$
   +:\ (a,d)\mapsto (P(a),Q(d)),\qquad
   -:\ (a,d)\mapsto (P(d),Q(a)).
$$
The type is part of the specification. A move is such a map **restricted** to any subset of input cells for which the output is a cell of the same symbol. Its arcs are the ordered pairs of input and output cells. Every move is a partial injection on cells. Inversion preserves the type, and composition multiplies types. The coordinate formulas on a composite are available separately, even though its actual domain may be an arbitrary further restriction.

**Universal conclusion.** There are signs $\chi(e)$ on all occupied cells and a single set $\mathcal B$ of $o(n^3)$ ordered pairs of cells of the same symbol such that
$$
   \sup_{\text{moves }M}\ n^{-2}
     \#\{e\in\operatorname{dom} M:
       (e,Me)\notin\mathcal B,\quad
       \chi(Me)\ne\operatorname{type}(M)\chi(e)\}=o(1).             \tag{2}
$$
We can take $\mathcal B$ symmetric and containing the diagonal. There is also a local version. For every fixed $\epsilon>0$ the exceptional set can be chosen with at most $\epsilon n^3$ pairs and every move then has at most $\epsilon n^2$ remaining errors, for large enough $n$ depending on $\epsilon$ and the convergence in (1). The asymptotic version follows by slow diagonal choice.

In particular for **every** law of moves with
$$
     \max_{e,e'}\Pr[Me=e']\le C/n                                   \tag{3}
$$
for fixed $C$, the number of switching errors per move is $o(n^2)$ in expectation. The signs in (2) work for all those laws. The probability in (3) includes the domain test. It is enough to check any one of the two coordinate hits, or to check the cell-pair bound directly. More generally (3) can be replaced by uniform integrability of $n\Pr[Me=e']$ on the at-most-$n^3$ possible pairs with denominator $n^3$, by truncation. No claim is made for a single prescribed map whose transitions all lie in $\mathcal B$.

## 2. Negative closed walks from a short list

Consider any list of at most $C n$ moves with each ordered pair of cells used at most $C$ times. Include inverses, at most doubling both bounds. Build a signed graph on each $V_v$ with a sign available on a pair if any move of that type realizes it. Keep both signs if available. Ignore loops. For every fixed $l\ge2$,
$$
  \sum_v\#\{\text{ordered closed walks of length }l
          \text{ in }V_v\text{ with chosen signs of product }-1\}
                                                    =o(n^{l+1}).    \tag{4}
$$
Walk vertices can repeat. In particular at length two the statement bounds the mass of pairs carrying both signs.

Otherwise split a walk from a cell $(a,d)$ to its last vertex before returning. Follow the first $l-1$ moves in order or take the last edge backwards. The two paths have opposite types. Fix which one has positive type, retaining a positive fraction. Index the positive path by $b$ of length $r$, the negative path by $c$ of length $s$, with $r+s=l$ and both lengths positive. A path is an ordered list of moves and uses its actual domain. Write
$$
        (x_b(a),i_b(d)),\qquad (x_c(d),i_c(a))
$$
for their output formulas. For either length $j$ the total number of indices is $O_l(n^j)$, and for fixed start and output cells at most $O_l(n^{j-1})$ work. Indeed choose all but the last move and apply the bounded pair load. Constants can depend on $C$. Pad the path-index spaces to sizes comparable to $n^r,n^s$ using indices with empty domain.

Use four independent parts $a,d,b,c$. On $(a,d,b)$ and $(a,d,c)$ test that the indicated path works on the input. On $(a,b,c)$ test $F(x_b(a),i_c(a))=1$, and on $(d,b,c)$ test $F(x_c(d),i_b(d))=1$. The last two tests include existence of the two displayed individual coordinates. These are valid faces because they do not require the omitted input variable. In a tetrahedron all four faces hold, so the two outputs are cells of the same symbol with both crosses occupied.

Call the tetrahedron degenerate when the outputs are the same cell. The walks above give $\Omega(n^{l+1})$ degenerate tetrahedra. One can choose one realizing move for each signed step. The assignment recovers the walk and its signs since the split was fixed. Each fixed face has at most the following numbers of degenerate completions.

| Omitted part | Bound | Reason |
| --- | ---: | --- |
| $c$ | $O_l(n^{s-1})$ | prescribed start and output |
| $b$ | $O_l(n^{r-1})$ | prescribed start and output |
| $a$ | $1$ | $x_b(a)=x_c(d)$ |
| $d$ | $1$ | $x_b(a)=x_c(d)$ |

Each is $O_l(1/n)$ times the size of the omitted part. Thus deleting a vanishing fraction of each face space destroys only $o(n^{l+1})$ of these witnesses. By partite tetrahedron removal, in the product-measure form used in grid crosses §3, there must be $\Omega(n^{l+2})$ tetrahedra. The table bounds the total degenerate count by $O_l(n^{l+1})$. A fixed pair of distinct outputs fixes the symbol and leaves at most $n$ choices of start, $O_l(n^{r-1})$ positive paths and $O_l(n^{s-1})$ negative paths. Consequently $C_Z=\Omega(n^3)$, contrary to (1).

## 3. From negative walks to a switching

Here is an elementary finite argument to pass from (4) to a sign on every vertex. On a symmetric signed graph on at most $n$ vertices with at most one edge of each sign on a pair, if the number of negative closed walks is $o(n^l)$ at every fixed length $l\ge2$, then all but $o(n^2)$ signed edges can be made consistent, meaning the edge sign is the product of the vertex signs.

Fix $\eta\in(0,1)$, put $L=\lceil 2/\eta\rceil$ and call a vertex good if its numbers of rooted negative closed walks of lengths $2\le l\le 2L+1$ are all $o(n^{l-1})$ with a uniform vanishing tolerance. All but $o(n)$ vertices are good by averaging. Ignore the latter with all their edges. In the remaining induced graph, while a vertex $v$ has at least $\eta n$ distinct neighbours, take such a vertex as root and do the following.

For $1\le j\le L$ mark an endpoint with a sign at step $j$ if there are at least $\theta_j n^{j-1}$ walks of that sign from the root to it in $j$ steps, where $\theta_1=1$ and $\theta_{j+1}=\eta^2\theta_j$. Let $B_j$ be the union of endpoints marked through step $j$. For some $j<L$, $|B_{j+1}\setminus B_j|\le\eta n$. Choose for each vertex of $B_j$ one of its marking steps and signs. Assign it that sign.

A wrong edge inside $B_j$ concatenates a marked path, the edge and a reversed marked path to give negative closed walks. At fixed steps $u,w$ the number of wrong ordered edges is at most the number of rooted negative walks of length $u+w+1$ divided by $\theta_u\theta_w n^{u+w-2}$. The division is valid since the two end positions and the traversed edge are specified by the split. This is $o(n^2)$ in total at fixed $\eta$. For a vertex outside $B_{j+1}$, the number of signed incoming edges from $B_j$ is at most $2j\eta^2 n$. Indeed group the source by its chosen step $u$ and the resulting path sign after appending the edge. For each of the $2j$ possibilities, $\eta^2 n$ such edges would give a mark at step $u+1$. Thus the total boundary cost is at most
$$
                       (2\eta+2L\eta^2)n\,|B_j|.
$$
Remove $B_j$ and repeat. There are at most $1/\eta$ rounds since $|B_j|\ge\eta n$. The final low-degree graph costs at most $2\eta n^2$ ordered edges. The total loss is $O(\eta)n^2+o_\eta(n^2)$. Sending $\eta$ to zero proves the claim. The root need not itself have acquired a mark.

Apply this to all $V_v$. If the sum of their optimal error counts were $\Omega(n^3)$, a positive fraction of the $v$ would each require $\Omega(n^2)$ errors. By (4) we could choose one such graph at each order with vanishing normalized counts at every fixed length by a slow diagonal, contradicting the preceding claim. We therefore have a switching with $o(n^3)$ errors altogether for the list.

## 4. Making the choice universal

Fix $\epsilon>0$. Start with no signed ordered arcs. Whenever some move contains at least $\epsilon n^2$ new signed arcs, store just its new arcs as a restricted move and insert them in the covered set. There are at most $2n^3$ signed ordered arcs, so this procedure stops after at most $2n/\epsilon$ moves. Each ordered pair is used at most twice. Apply §§2–3 to the resulting list, putting every inconsistent covered pair, its inverse and every diagonal pair in $\mathcal B$. This costs $o_\epsilon(n^3)$ pairs. Every possible move has fewer than $\epsilon n^2$ uncovered signed arcs, independently of the switching just found. This proves (2) after the slow diagonal. In (3) the cost of the discarded pairs is at most $C|\mathcal B|/n$ in expectation, proving the assertion there.

## 5. All six-cell configurations in two colours

A consequence of (2) is the following reduction at arbitrary density.
$$
 \boxed{C_Z=o(n^3)\quad\Longrightarrow\quad
 \exists\ \chi:E\to\{\pm1\},\quad
       \#\{\text{monochromatic six-sets on at most nine points}\}
                                     =o(n^4).}                       \tag{5}
$$
In fact the switching of §§1–4 does this, even though it was constructed using just the symbol orientation. The number of extremal-size six-sets without a colour condition need not be controlled by the argument.

**Prisms.** Use the notation $P_j a=L(a,j)$, $T_j=P_j^{-1}$ and $N_v(a)=d$ for $L(a,d)=v$. A pair of representations of one outer triple has the form
$$
      (a,s,t),(r,b,t),(r,s,c),\qquad
      (a,j,u),(r',b,u),(r',j,c).                                  \tag{6}
$$
For each choice of $(r',j)$ with $c=L(r',j)$ fixed by that choice, consider the negative move
$$
             (a,s)\longmapsto
             \left(N_c^{-1}s,\ L(r',\cdot)^{-1} L(a,j)\right).
                                                                    \tag{7}
$$
The second inverse is in the label variable. Require all indicated cells to exist and the output to have the input symbol. All coordinate maps are partial injections. This move sends the first cell of (6) to the second. Conversely the input and index recover (6). A prescribed input and output fix $c=L(r,s)$, leaving at most $n$ choices of index. Uniform index in $X\times Y$, with absent indices interpreted as empty moves, gives (3). Thus the first two cells have opposite signs in all but $o(n^4)$ records. The same holds for the second representation by interchange.

There is also a positive move across the two cells with common **outer** symbol $c$. Index the positive move by the **two inner symbols** $(t,u)$. The formulas are
$$
 (r,s)\longmapsto
       \left(L(\cdot,N_t r)^{-1}u,\ N_u T_s t\right).              \tag{8}
$$
Here $L(\cdot,N_t r)^{-1}u$ means $T_{N_t r}u$. Indeed $N_t r=b$ and $T_s t=a$. For prescribed input and output, choosing $t$ fixes $b$ and then $u=P_b r'$. Consequently the load is again at most $n$ on $n^2$ indices. These two cells have the same sign except on $o(n^4)$ records. Both rules hold even when other positions in the record are prescribed arbitrary marks, always with full error denominators.

**Grids.** For $\alpha=(r,s)$ let $S_\alpha x=i$ when $L(x,s)=L(r,i)$ with both defined. Use the negative move $(a,d)\mapsto(S_\alpha^{-1}d,S_\alpha a)$ with equal input and output symbols. For fixed input and output the choice of $s$ determines $r$ if it exists. Each grid is represented by such a move at any specified one of its three symbols. In the $XY$ projection the six edges form a cycle, and equal symbols pair opposite edges. The row and label left out of the given pair are the two anchor entries. Thus again (3) bounds monochromatic occurrences by $o(n^4)$. Combined with [grid transfer §§1–3](ramsey/grid-transfer.md) this recovers the uncoloured grid exclusion of [grid crosses](ramsey/grid-crosses.md), since a positive grid density would give a positive monochromatic grid density for *every* two-colouring. No hereditary input was used for the monochromatic bound.

**Remaining configurations.** The count apart from grids and prisms is $O(n^3+n I)$ by [joint box labels §9](ramsey/joint-box-labels.md), where $I$ counts intercalates. To recall the argument, five edges on at most eight points use part sizes $2,3,3$. The two repeated symbols in a two-by-three array missing one position give a directed two-step path or a two-cycle from first-row to second-row positions. A path is determined by the two rows and its starting column. A two-cycle leaves an intercalate and a choice of one further column. Deleting a leaf edge of a six-set leaves exactly eight points, so restoring that edge through two old points costs a bounded factor. With minimum degree two, a part of size two forces a full two-by-three, also covered by deleting one cell. Otherwise the three parts have size three each and all degrees are two. The simple cubic intersection graph on six nodes is a grid or prism. In the prism the three tip vertices coincide between its two loose triangles, giving (6). Each intercalate supplies a reciprocal crossing in (1), and the ordered crossing determines it. Thus $I=o(n^3)$. This proves (5).

## 6. A pattern criterion from two paths

Take a connected simple cubic graph $H$ on $2r$ nodes, properly edge-coloured by the three coordinate names $X,Y,Z$. A node is a cell, and every graph edge is one shared variable in the indicated part. Count assignments in $E$ allowing repeated values. The general upper bound is $n^{r+1}$, by prescribing all variables outside a spanning tree and solving from the leaves.

Fix an edge $pq$ of colour $Z$. Suppose $H-\{p,q\}$ is connected and that in $H-pq$ there are two internally disjoint paths from $p$ to $q$. If the paths pair the two remaining colours in order at $p,q$, then $\chi(p)=\chi(q)$ on all but $o(n^{r+1})$ assignments. If the pairing is exchanged then $\chi(p)=-\chi(q)$ with the same error. Here $\chi$ is the **one** choice of (2), and we evaluate it at the cells assigned to the nodes. This includes, for instance, the parallel and transposed pairs of rectangles on testing at one of their four shared entries. The actual cells at each common entry have equal colours for the parallel array and opposite colours for the transpose.

To prove this fix the two paths. Together with $pq$ they form a connected subgraph of cycle rank two. Outside this subgraph choose a spanning tree after contracting it. All non-tree variables there number $r-1$, by subtraction of the cycle ranks. Fix them and determine the remaining exterior variables by peeling leaves up to the contracted vertex. Thus every internal vertex of a path has its third variable fixed. Propagating the other two by Latin uniqueness gives the two coordinate injections of a move with the asserted type. They are restricted by the conditions at $p,q$, in particular by equality of the shared symbol.

The indices just used have load at most $n^{r-2}$ for a fixed input-output cell pair. Indeed with the two cells fixed there are $2r-2$ remaining nodes and $3r-5$ internal edges among them. By connectedness we need fix only $(3r-5)-(2r-3)=r-2$ variables, and then peel leaves. Every realized index is recovered from the complete assignment. Conversely an input cell and its index give at most one assignment. Apply (3) to the uniform index, filling undefined cases by empty moves.

In particular suppose all three oriented counts are subcubic. Use the vector of the three switchings as an eight-colouring. For **every** fixed simple three-edge-connected cubic pattern with its proper coordinate colouring, there are $o(n^{r+1})$ monochromatic assignments unless it is planar with each facial walk alternating two coordinate colours in a planar drawing. For the nonplanar case use grid transfer §4 and grid crosses, even without the colouring. In the planar case $H-\{p,q\}$ is connected since each remaining component needs at least three boundary edges and only four are available. After deleting $pq$ there are two edge-disjoint paths between its endpoints by the edge version of Menger's theorem, and they are internally disjoint by maximum degree three. They form a simple closed curve, with the arc $pq$ in one of its two regions. The paired colours are exchanged precisely when the three incident colours have the **same cyclic order** at the two ends in the drawing. Indeed in traversing the curve the incoming and outgoing path roles interchange between its two endpoints and the extra arc is on the same side of the curve. If there is no exchange anywhere, cyclic orders alternate everywhere. Following a face then alternately advances and retreats in the three-colour order, giving the stated facial condition. In particular every nonbipartite pattern in this class is excluded at its full counting scale in each colour. The conclusion does not exclude the ordinary cube with its coordinate colouring or give a count below the displayed scale.

## 7. A maximum-cut lower bound for unsigned reversals

Return to the half regime of [half cap §7](half-cap.md), retaining $N=o(n^3)$. Use $\chi=\chi_Z$ from (2) on cells. In label coordinates write $\chi_i(t)=\chi(T_i t,i)$ for $H(i,t)=1$, extending by arbitrary signs elsewhere. Put
$$
       W(i,j)=\mathbb E_t H(i,t)H(j,t)
                        1_{\{\chi_i(t)=\chi_j(t)\}} .
$$
For each symmetric weight $0\le D(i,j)\le1$ with zero diagonal define the uncut mass
$$
       b(D)=\min_{\sigma:Y\to\{\pm1\}}\mathbb E_{i,j}
                           D(i,j)1_{\{\sigma(i)=\sigma(j)\}} .
$$
All expectations use the full ordered denominators. Uniformly in such $D$,
$$
                     \mathbb E D W\ge b(D)/4-o(1).                 \tag{9}
$$

To see this take a partition of $Y$ into a bounded number of parts such that the conditional block mean $P$ of $D$ is within $\eta$ in cut norm. One can start with one part and whenever necessary split by both sides of a witnessing rectangle. The squared norm of the conditional mean increases by at least $\eta^2$ each time, so $4^{1+1/\eta^2}$ parts suffice. For each $t$ replacing $D$ by $P$ costs at most $2\eta$ on the two same-sign rectangles of active labels. The active mass in every fixed part is half its mass up to $o_{L^1(t)}(1)$ by the cut of $H$, also for these partitions which may vary with $n$. Keep the empirical sign proportions within the active portion of each part, choosing any proportions on an empty portion. The block sum on active labels is therefore one quarter the block sum using the same proportions on the full parts, up to $o_{\eta,L^1(t)}(1)$. The latter sum is at least $b(P)-1/n$ by assigning signs independently with those proportions. The loss is only for the diagonal, where $P$ may be nonzero. Finally $b(P)\ge b(D)-2\eta$. Let $\eta$ decrease. No independence of $\chi$ from $D$ or the host was used.

Take the list of **all** triangles whose two cells sharing the internal symbol $t$ have equal $\chi$ signs. Count its multiplicities $m_0(a,b,c)$ at the outer triples. By (7),
$$
               \sum_{a,b,c}m_0(a,b,c)m(a,b,c)=o(n^4),             \tag{10}
$$
where $m$ counts unrestricted representations. In particular its own squared sum is $o(n^4)$. If $D$ is the support of pairs with first load bounded away from zero in probability at the symbol pivot, in the sense of [triangle overlays §1](triangle-overlays.md), then $\mathbb E D W=o(1)$. Indeed at a good angle the two active labels give exactly one triangle, and the number of these monochromatic angles of load at least $\epsilon n$ is $o_\epsilon(n^3)$ by (10). The flip exceptions and the remaining lower tail can then be removed. By (9) the graph becomes bipartite after $o(n^2)$ deletions. The row-pivot hypothesis is unnecessary. The same proof applies with the two pivots exchanged.

For the next statement assume **$N=O(n^2)$**. Use $K_3(i,j)$ in the sense of [pair centres §1](ramsey/pair-centres.md), the unsigned reversal count, divided by $n^2$. The list bound [pair Gram (3)](ramsey/pair-gram.md), from [marked octahedra §10](marked-octahedra.md), applies by (10). The two orders at a common symbol give exactly one triangle up to negligible aggregate error by the angle flip, and the same-colour property is independent of the order. The list count $l(i,j)/n$ there thus equals $W(i,j)$ up to $o(1)$ in normalized $L^1$. This gives
$$
    \mathbb E_{i,j}\left(2^{-37}W(i,j)-K_3(i,j)\right)_+=o(1),
    \qquad
    \boxed{\quad\mathbb E_{i,j}D(i,j)K_3(i,j)
                            \ge 2^{-39} b(D)-o(1).\quad}          \tag{11}
$$
There is a second simultaneous pointwise bound with the switching at the common row, using $F$ instead of $H$. The two error terms are in positive-part mean, with no assertion for a prescribed pair.

In particular for **every** $t_n\downarrow0$, the graph on distinct labels with $K_3(i,j)<t_n$ differs by $o(n^2)$ deletions from a bipartite graph. Equivalently there is an $n$-dependent cut outside which at most $o(n^2)$ such pairs lie. Taking an arbitrary weighted graph gives a quantitative obstruction even when its support is chosen after all reversal counts are known. This strengthens triangle scarcity for these graphs. It leaves open a dense subgraph of a cut, and does not imply a strict half gap or the general BES assertion.

## 8. Checks

[DATA, 2026-12-28] [Finite accounting](code/check_codex_universal_switching.py), seed 12227, checked 11,938 systems, 107,720 ordered representation pairs, 36,238 label-pair tests, 263 path splits, 42,966 closed path pairs and 125 block tests. The checks concern the injections, projection loads and block estimates. They do not prove the removal step or the simultaneous limiting choice.
