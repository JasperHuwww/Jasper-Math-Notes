# Arbitrary local boards with complementary reverse tests

[PROOF, finite] This tests the local part of [short triangles](short-triangles.md) and [the reversal](short-triangle-reversal.md). The tables are sparse in the full order. The averaging in §4 is deliberately on two nominated sets. It is not the global uniform law or the full posterior law of short triangles §3.

## 1. Construction

Let $F$ be any Boolean board on $X_0\times Y_0$. For every occupied position $e=(x,y)$ take a private symbol $z_e$ and the base entry $(x,y,z_e)$. Put
$$
          S_e=\{s:F(s,y)=0\},\qquad T_e=\{t:F(x,t)=0\}.
$$
At this same symbol add the two lists
$$
            (s,p_{e,s},z_e)\quad(s\in S_e),\qquad
            (u_{e,t},t,z_e)\quad(t\in T_e).
$$
All $p$ columns and $u$ rows are new and distinct. For each $(s,t)\in S_e\times T_e$ with $F(s,t)=0$ add
$$
                     (u_{e,t},p_{e,s},v_{e,s,t})
$$
with a new private symbol. The new positions form a simple board on the private vertices at each $e$, and the entries at each $z_e$ form a matching. This is partial Latin.

Finally for every pair of distinct rows of $X_0$ attach an arbitrary positive number of split cubes with these two endpoints. Do the same for every pair of columns of $Y_0$. Use fresh internal points for each diagram. No slot has two old vertices. These attachments are the eight-entry diagrams of [eight-ten §2](eight-ten.md), with all prescribed equalities and no others. Thus there are arbitrarily many internally disjoint short comparisons on any pair in either list.

## 2. All loose triangles and the absence of a fourth entry

No loose triangle uses the attachments. Within one split cube its slot graph is triangle-free. Two slots on different roots of that cube cannot meet since deleting the split edge leaves its ends at distance three. A slot of a different cube or an older entry can only use an external root for an intersection. These observations exclude both mixed cases, including several slots on the same root.

Every other loose triangle uses two entries with the same symbol and an occupied cross between them. A $v$ symbol has just one entry. At $z_e$ the base entry has no occupied crosses with either list by the definitions of $S_e,T_e$ and the private points. Two entries within one list also have no occupied crosses. For a pair from different lists the two crosses are precisely
$$
            (s,t),\qquad (u_{e,t},p_{e,s}).
$$
Exactly one is occupied. Consequently the meeting triples are exactly
$$
 \begin{cases}
       (s,t,z_e) & F(s,t)=1,\\
       (u_{e,t},p_{e,s},z_e) & F(s,t)=0
 \end{cases}
       \qquad ((s,t)\in S_e\times T_e).                            \tag{1}
$$
In the first case the tips are $u_{e,t},p_{e,s},z_{(s,t)}$. Their pairs are all absent, since the first two are private to the lists at $e$ and their mutual position was omitted. In the second case the tips are $s,t,v_{e,s,t}$ and again all pairs are absent. An attachment cannot supply a pair of earlier points. Hence the full table is free by the loose triangle criterion of [three root tests §5](three-root-tests.md).

Each induced matching of two edges in the original board realizes both length-three components from short triangle reversal §3. Every listed reverse test is exactly complementary, without an untested region on $S_e\times T_e$.

## 3. Exact minima of 17 and 19

Both the integral and group costs are **17 in the first case of (1)** and **19 in the second**. In the first case start with $(x,y,z_e)$ and move the two inputs by the two eight-entry comparisons. In the second case the same proof at $(s,t,z_e)$ followed by the two owner entries gives the reverse word at cost at most nineteen, by [seven angles (4)](seven-angles.md).

For the lower bound note that all internal vertices in an attached diagram are incident to exactly two slots. Their coefficients in an integral proof force the slot coefficients to alternate with a single integer amplitude by connectivity. The endpoints have opposite signs. Thus the attachments supply integral flows on the two complete graphs of roots, paid at eight per unit of absolute edge flow. In particular transporting one unit between different named rows and one unit between different named columns costs at least sixteen.

All slots containing a $v$ have coefficient zero by their private symbols. Each $p$ and each $u$ then forces its spoke coefficient. In the first case all spokes have coefficient zero, so the symbols force precisely the base entry of $e$ with coefficient one. This requires both root transports. In the second case exactly the two specified spokes have coefficient one, and now the base entry of $e$ has coefficient minus one. The two nonzero root differences have been reversed, still requiring both transports. This proves the matching integral lower bounds and hence also the group minima.

In particular, even if every pair on each nominated axis has an eight-slot comparison, no loose triangle of cost at most fifteen need appear. If the board contains an induced pair of edges, the first case occurs and the least cost at a loose triangle is exactly seventeen.

## 4. A balanced local limit

Take the $2^j$ by $2^j$ board
$$
                   F(x,y)=1_{\{x\cdot y=0\}}
$$
on binary vectors of length $j$. For $x,y,s,t$ independent uniform on the two root sets, the four tests $F(x,y),F(s,y),F(x,t),F(s,t)$ tend jointly to independent fair bits. Indeed the two row vectors are independent in the linear sense except with probability $O(2^{-j})$. Thus the conditional-on-no-key box fourth power of the centered root board tends to zero. At an occupied $(x,y)$ the two remaining activations $G(s,z_e),H(t,z_e)$ equal $1-F(s,y),1-F(x,t)$ outside $s=x$ or $t=y$. In the local sampling, $P_X+P_Y=o(1)$ and $P_{XY}=1/16+o(1)$, attaining the half value of [short triangles (7a)](short-triangles.md). Both choices of occupied cross in (1) have the same limiting mass, so the forward minus reverse statistic tends to zero too. There is no positive mass of double negatives in this test.

This exhibits the obstruction at the point where both $\mathcal B$ and the signed discrepancy in [short triangle reversal (3)](short-triangle-reversal.md) vanish. The local calculation only uses the two nominated root sets, which have vanishing relative size after the construction. In particular it does not realize this obstruction at positive global density or for the physical page laws.
