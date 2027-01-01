# Round 8 — Exact angle counts for the tree version of the path layer

2027-01-01. Independent hand derivation from Ramsey [1492](../../ramsey/path-layer.md), using [nonmerger](../../ramsey/old-points.md) §§6–7. Proposed strengthening, pending independent review. This is a finite construction statement. It supplies no dense host.

## 1. Statement

Use $r=t+1$ and the construction of 1492, replacing its path by **any tree** $T$ with $d\ge2$ edges properly edge-coloured from the $t$-set $X$. The vertex set $Y$ of $T$ is disjoint from $X$. In particular the maximum degree is at most $t$. Write $a_e$ for the letter of the edge $e=uv$. Use the following blocks, giving each displayed mark of size $t$ its own private new point to make a block.

* Start with $H_e=(X\setminus\{a_e\})\cup e$ and $G=X\cup\{z\}$. Supply the mark $(X\setminus\{p\})\cup\{y\}$ whenever the edge of letter $p$ at $y$ is absent. Write $J_{p,y}$ for its owner, using $H_e$ when the edge is present.
* Either include or omit the entire optional family $O_{e,bc}$ with marks $(X\setminus\{b,c\})\cup e$ where $\{b,c\}\subset X\setminus\{a_e\}$. Let $\xi=1$ or $0$ accordingly.
* Include the near marks $N_{y,bc}=(X\setminus\{b,c\})\cup\{y,z\}$ for all $y$ and all unordered pairs in $X$, and the far marks $F_{e,bc}=(X\setminus\{a_e,b,c\})\cup e\cup\{z\}$ with the same pair restriction as $O$. Below these symbols also denote the blocks after completion.

Put $N=(d+1)\binom t2$ and $F=d\binom{t-1}2$. The system is a packing with a single spanning tight angle component $K$, although there can be other geometric angles outside $K$. Its block count and the **exact** number of its member angles are
$$
\begin{aligned}
 m&=(t-1)d+t+1+N+(1+\xi)F,\\
 A&=A_0+\xi(t+2)F+A_1,\\
 A_0&=(d+1)\binom{t+1}{2}+(t-2)d,\\
 A_1&=(t+1)N+(t+2)F+(t-1)d .
\end{aligned}
$$
In particular the lower estimates in §1 of 1492 are equalities on the whole class of trees, and branching alone cannot improve the ratios at given $t,d,\xi$.

## 2. Exploration and the test for an old point

Adjacent edges have different letters. Thus the corresponding $H$ blocks share exactly $t-1$ points. Nonadjacent ones share at most $t-1$. The singleton marks supplied at missing letters are uncovered by construction. An optional mark contains both endpoints of its own edge and the letter missed by its $H$ block. A mark with $z$ and a tree point lies in no original $H$ or $G$. No two distinct new marks can conflict because completed blocks use private points. This proves packing.

Start with any two adjacent tree edges, then grow a connected subtree one edge at a time. When the edge $e$ attaches beside an old edge $f$, the missing letter $a_f$ of $H_f$ is already supplied by an earlier member neighbour of $H_f$ on an adjacent edge. It is in $H_e$ as well, so the angle joins. Each addition uses one fresh tree point. Then insert $G$ with new point $z$. Its angles to the $H$ blocks link since the projected tree edges are connected. The singleton fillings attach at $G$ through the appropriate tree point. Each $O_{e,bc}$ attaches at $H_e$ through the old outside letter $a_e$ supplied by $G$. Each $N$ attaches at $G$ via its tree point. Each $F$ attaches at $H_e$ via $z$ supplied by $G$. All these steps add one fresh point. Thus the spanning component is tight. The order of the singletons within their stage, of the optional marks within theirs, and of **all near and far marks together** within the last stage is arbitrary.

We use the following test repeatedly. If a new block meets an old root in $t-1$ points and the old point of its mark outside the root is $w$, their angle belongs to the spanning component exactly if $w$ already lies in the member projection at that root. Nonmerger excludes any later repair. Hence one may choose the most convenient of the above orders to test a specific pair. In particular at the beginning of the last stage the point $z$ is absent from every optional block's projection. Only $G$ contains $z$ earlier, and it meets that block in $t-2$ points. This exclusion persists.

## 3. Counting the first two stages

For letter $p$, the different $J_{p,y}$ correspond to the singletons and two-point sets in the partition of $Y$ obtained by contracting the matching of colour $p$. Call these the pieces of colour $p$. A block $J$ from one piece consists of $X\setminus\{p\}$ and that piece, with the private point when needed.

For each $y$, $G$ and the $t$ owners there form a member clique by the links through $G$. These account for all pairs with $G$ and all geometric pairs of distinct letters, with only $(G,H_e)$ counted twice. Two distinct owners of the **same** letter give a member pair exactly when their pieces are adjacent in the contracted tree. Sufficiency follows from the joining edge $e$, whose letter differs from $p$. The two owners and $H_e$ have different faces on $(X\setminus\{p\})\cup e$, with an existing member angle at one endpoint.

For necessity when both pieces are edges, explore the unique path from the first edge to the second before the rest of the tree. Just before the last edge of this path, its old endpoint appears only in the preceding path edge. If the pieces are not adjacent, that preceding edge is disjoint from the first and has a different letter from $p$, so cannot project the old endpoint at the first block. If a singleton is involved, insert it just after the other piece is present, before unrelated singleton fillings. Its tree vertex has no incident edge of colour $p$. Only an incident edge touching the other piece can supply it in that piece's projection. This proves the criterion. Contraction leaves $d-\#\{e:a_e=p\}$ edges. Summing over $p$ adds $(t-1)d$ pairs to the clique count after removing the $d$ duplicates. This gives $A_0$.

Each $O_{e,bc}$ meets $H_e$ and the four owners of letters $b,c$ at the two endpoints in member angles. They link through $H_e$ on the sets obtained by adjoining $b$ or $c$ to the optional mark. No other base block can meet it in $t-1$ points. At the same edge, swapping one omitted letter gives $2(t-3)$ neighbours per optional mark when such marks exist. They link at $H_e$ by their shared outside letter $a_e$ and at the optional block through the other omitted letter. At different edges the only further geometric possibility is two incident edges with the same omitted pair. Put these two optional blocks first among the optional blocks. For the second to attach at the first, the other endpoint of the second edge must already be projected there. The second edge's $H$ has letter outside $\{b,c\}$ and meets the first optional block in only $t-2$ points. A different tree edge carrying that endpoint cannot touch the first edge, since a tree has no triangle. A singleton carrying it is disjoint from the first edge on $Y$. Thus this extra angle is absent. The increment is exactly $(1+4+t-3)F$ when the optional stage is used.

## 4. Counting the last stage without the load upper bound

There are no member angles to the optional stage, by the exclusion of $z$ in §2. For all tests between two last-stage blocks put the two being tested first.

* A near block $N_{y,bc}$ has base neighbours exactly $G,J_{b,y},J_{c,y}$. Its initial projection outside it is $\{b,c\}$ together with any opposite tree endpoints of the incident edges at $y$ of those two letters and the private points of any singleton owners here. At fixed $y$ it therefore has $2(t-2)$ near neighbours by one-letter swaps. At a different vertex the omitted pair must coincide for a geometric angle. By the projection test, the two vertices must be adjacent with their edge letter in that pair, and this condition suffices. There are exactly $(t-1)d$ such pairs.
* Put $F_{e,bc}$ first when testing it against another block in this last stage. Its sole base neighbour is $H_e$ and its initial member projection is exactly $\{b,c\}$. In particular it has no member angle to a far block at a different edge, because such a block would require a tree point outside $e$ in this projection. At its own edge it has $2(t-3)$ far neighbours by a one-letter swap. Among near marks a geometric neighbour must use an endpoint and omit two of $a_e,b,c$. The omission $\{b,c\}$ would require $a_e$ in the projection and is excluded. The other two choices at each endpoint give four member angles.

Counting within-type pairs once gives the displayed $A_1$. With $L=2t+2+t/(t-1)$ this proves $2A_1=L(N+F)-t^2/2$ directly. The limiting **whole-component** values of $2A/m$ are exactly $2t+2+2/t$ without fillings and $2t+2+2t/(3t-2)$ with fillings. For $t=2$ there are no optional or far marks and the two values coincide. The calculation does not bound constructions with several interacting times or changing the sets of allowed marks.

## 5. Direct checks

[round8-trees.py](round8-trees.py) constructs the actual blocks and computes the component by traversing shared projection points, with no mark-time rules. At seed 1492 there were 143 distinct labelled trees in the test set, including 70 with a branch, at $2\le t\le6$ and $d\in\{2,3,5,8,11\}$. Both choices of the optional stage passed on each tree. The 286 checks counted 31,251 blocks and 191,897 member angles in total. Tests with the same underlying unlabelled tree or an empty optional stage can coincide.
