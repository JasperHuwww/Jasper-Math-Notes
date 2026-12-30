# Sharp ambient counts for all three-edge-connected cubic diagrams

[Local proof modulo the one-pivot half cap and triangle switches, provisional, priority independent review. This extends §§12.744–745 of the BES log and complements the explicit Latin construction in ambient-parity.md.]

## 1. Statement

Let $G$ be a fixed connected simple cubic graph that stays connected on deleting any two edges. Give it a proper three-edge-colouring by the Latin axes $X,Y,Z$. Write $l=|V(G)|$, $a=|E(G)|$, $g=a-l+1$. Assign a variable to each edge from the corresponding part of size $n$. Each vertex requires the incident triple in axis order to be a cell of a partial Latin table $T$. Write $N_G(T)$ for the raw count allowing repetitions.

Let $E\subset T$ have size $(1/2+o(1))n^2$. Fix a nonempty set $S$ of matching axes. Suppose that for each pivot in $S$, only $o(n^3)$ ordered pairs of distinct cells in $E$ sharing this pivot have both crossed positions occupied in $E$. Let $c_S$ be the number of connected components after retaining only edges with colours in $S$. Then
$$
          N_G(T)/n^g \ \le\ 2^{c_S-l}+o(1).                            \tag{1}
$$
This is attained simultaneously for all fixed $G$ by the same sequence of full tables for this $S$, by [ambient parity §§2–5](ambient-parity.md). Simultaneous attainment means pointwise convergence for every fixed diagram, with no error estimate uniform in its size. The upper bound also applies to the count requiring distinct variables within each axis. The construction attains the same limits in that convention, as the leading term uses pairwise distinct base values.

For one pivot the main bound is $2^{-l/2}$, for two it is $2^{c_S-l}$ with $c_S$ the number of alternating cycles, and for three it is $2^{1-l}$. In particular the middle bound depends on the colouring. The $K_4$, prism and coordinate cube recover [ambient switches §1](../ambient-switches.md). The proof separates two inputs. The first discards every role touching the mark. The second uses only Latin uniqueness and the tested shadow bounds.

## 2. Sending three paths and discarding a marked role

For every vertex $v$ and every nonempty target set $B$ avoiding $v$, there are three edge-disjoint paths from $v$ to $B$ that stop on first entry. Indeed contract $B$ to a sink, keeping edge multiplicities. Every source-sink cut has capacity at least three. For clarity, start with zero flow, use both directions of each edge with capacity one and augment one unit on residual paths. If no path exists at value below three, the vertices reachable from the source give a smaller cut since every edge leaving this set is saturated and the reverse flow is zero. Cancel opposing units and remove cycles to read off three simple paths. Their internal vertices are disjoint by cubicity, since two paths meeting internally would need four incident edges. They use all three edges at $v$.

Fix a specified vertex $h$ of $G$. The graph $G-h$ has minimum degree at least two, hence contains a cycle. Take $B$ to be this cycle and send three paths from $h$ to it. Their terminal vertices are distinct, since each terminal has only one edge outside the cycle. This gives a subdivision of $K_4$ with $h$ a branch.

Require $E$ at $h$ and $T$ at every other vertex. The total is $o(n^g)$. To see this, contract the subdivision and choose a spanning tree after contraction, ignoring loops. If there are $j$ internal subdivision vertices, the tree has $l-4-j$ edges. Fix all edges outside the $6+j$ path edges and this tree, in at most $n^{g-3}$ ways. Tree edges are forced from the leaves towards the subdivision by Latin uniqueness. At each internal path vertex the third variable is now fixed, so the two path variables are related by a partial bijection. Compose along each path, choosing variables on the three edges at $h$ at that very end. This leaves the actual $E$ test there and three arbitrary auxiliary partial Latin tables at the other branches. The six remaining variables recover the whole assignment. This is the reduction in [mixed four-table tests §2](../mixed-four-tables.md).

A positive multiple of $n^3$ successes in even one such reduced test would force a positive multiple of $n^3$ equal-colour crossings of matched ends of $E$ at a chosen pivot in $S$, by [triangle switches §§1–5](../triangle-switches.md), permuting the slots. The position colouring is the occupancy indicator of $E$ at that pivot. Under the half and scarcity hypotheses, §5 there gives only $o(n^3)$ such agreements, including agreements at two empty positions. This contradiction is uniform over the auxiliary tables. Summing over the fixed choices and then the $l$ possible roles yields, for $D=T\setminus E$,
$$
                     N_G(T)=N_G(D)+o(n^g).                              \tag{2}
$$

## 3. Bounds on a partial diagram

For each $s\in S$, let $H_s$ be the indicator of the complement of the shadow of $E$ on the two axes other than $s$. This dominates the corresponding shadow of $D$. By [half cap §1](../half-cap.md), total mass and splitting the complement of a rectangle into rectangles, we can take $\epsilon=o(1)$ with
$$
   \max_{s\in S}\|H_s-1/2\|_{\rm cut}\le \epsilon n^2,\qquad
                      |D|\le(1/2+\epsilon)n^2.                          \tag{3}
$$
The cut norm here is the maximum absolute rectangle sum. On either axis of such a shadow the sum of $(\deg_D(x)-n/2)_+$ is at most $\epsilon n^2$, by choosing the set of excess rows or columns and using the other axis in full.

For $R\subset V(G)$ let $a_R$ count edges with at least one endpoint in $R$. Edges with exactly one endpoint there are called boundary edges. Let $F_R$ count assignments on these $a_R$ variables subject only to the actual $D$ constraints at vertices of $R$. Put $d_R=a_R-|R|$, $f_R=F_R/n^{d_R}$ and $f_\varnothing=1$. For any proper $R$, $f_R\le1$. In each component choose a spanning tree and one boundary edge at a root. Assign freely all remaining variables, then solve one variable per vertex towards this edge, finally solving the boundary variable itself. Each step has at most one answer.

Two useful variants of this elimination are as follows.

* One specified boundary variable in a nonempty proper $R$ can be fixed in advance, with count at most $n^{d_R-1}$. Each component has at least three boundary edges by the original cut condition. Choose a different one for the elimination.
* For two vertex-disjoint paths inside $R$, each extended by one boundary edge at each end, let $t$ be their combined number of vertices in $R$. Allow a one-vertex path between distinct boundary edges. The number of assignments outside the $t+2$ path edges satisfying all vertices off the paths is at most $n^{d_R-2}$. Indeed each component off the paths has an edge to a path vertex or a boundary edge, since $G$ is connected and $R$ is proper. Use one such edge for each component in the tree elimination, saving $|R|-t$ choices among the $a_R-t-2$ outside variables. The third edge at a path vertex is among these outside variables, even when it joins two path vertices.

## 4. A factor of one half per selected step

Let $R$ be proper and nonempty. Remove a vertex $v$ with $b\ge1$ boundary edges and set $R'=R\setminus\{v\}$. Then $d_R=d_{R'}+b-1$. Always $f_R\le f_{R'}$, since at most $n^{b-1}$ choices of the lost edges work given the other inputs at $v$. If at least one of the boundary edges at $v$ has colour in $S$, then
$$
                       f_R\le \tfrac12 f_{R'}+\epsilon .                \tag{4}
$$
Fix such an edge, of colour $s$.

For $b=3$ the factor is $|D|/n^2$ and (3) suffices. For $b=2$ the lone internal edge of $v$ becomes a boundary variable in $R'$. Its axis belongs to the shadow tested at $s$. For value $x$ it has $\deg_D(x)$ extensions at $v$. Use $n/2$ for the main term. By the first variant in §3 the total error is at most
$$
                      n^{d_{R'}-1}\epsilon n^2=\epsilon n^{d_R}.
$$

For $b=1$ the two remaining edges at $v$ are new boundary edges of $R'$. Send the three paths of §2 from $v$ to $V(G)\setminus R$. One is the direct boundary edge. The other two give vertex-disjoint paths in $R'$ from the new boundary edges to two old ones, with a possible common endpoint only outside $R$. No constraint is imposed at such an outside endpoint.

Freeze the variables off these two paths, using the second variant in §3. Every vertex on a path now gives a partial bijection from one path variable to the next. Hence the successful assignments of $R'$ in this slice are in bijection with a Cartesian product $A\times B$ of possible values on the two new boundary edges. This remains true when a frozen edge joins the paths or forms a chord, since its actual value has already been fixed. The $v$ test has at most one extension for each point of this product and requires membership in the shadow of $D$ tested at $s$. By (3) at most $|A||B|/2+\epsilon n^2$ extensions succeed. Summing gives
$$
             F_R\le F_{R'}/2+\epsilon n^2 n^{d_{R'}-2}.
$$
Here $d_R=d_{R'}$. This proves (4) in the last case, without any joint independence assumption on the actual edge values.

## 5. Choosing the order

Contract the $c_S$ components of the selected matchings to form a connected graph. Visit the components in an order in which each after the first touches an earlier one, for example along a rooted spanning tree. Within each component start at a vertex adjacent to an already removed component when there is one, and continue along a spanning tree of the selected edges, always removing a vertex adjacent by a selected edge to one already removed.

Discard the first vertex $h$ without a gain. Every variable is still present in $R=V(G)\setminus\{h\}$, so $N_G(D)/n^g\le f_R$. Each later starter has at least one boundary edge, so costs at most one. Every nonstarter satisfies (4). There are exactly $l-c_S$ nonstarters. Iteration down to the empty set gives the finite bound
$$
                   N_G(D)/n^g\le 2^{c_S-l}+l\epsilon .                 \tag{5}
$$
Combining with (2) proves (1). In (5) the only table inputs are the shadow majorants and size bound in (3). The need for a common sparse mark arises in the deduction of these inputs and (2).

