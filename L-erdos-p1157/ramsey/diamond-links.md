# Compatibility of diamonds across colours and matchings

[PROOF, partial and provisional] Independent combinatorial continuation of [centre split §5](../centre-split.md). This uses its comparison (8) in the subcubic half regime, without the intermediate correlation theorem. Write $K_{\min}=\min(K_+,K_-)$. The aim is to bound $K_{\min}$ from below. Even positivity of this minimum would not by itself give a strict half-density gap.

## 1. Three parity tests, with counting constants

Use the notation of centre split §1. At $s$ the vertices of the tournament are $i\in A_s$. Its edge signs are $S_s(i,j)=g(i,P_s j)$. Discard exceptions to skew and the arcs involved in nonmatching colour classes as in centre split §5. Denote the undirected colour of a remaining arc $i\to j$ by $C_s(i,j)=b$ if $P_b i=P_s j$. The colouring is proper. No colour is assigned on a discarded pair. A record is an **unordered pair** of disjoint arcs with the same $s,b$. Discard records involving any non-skew pair among their four vertices. There are only $o(n^4)$ such discards. For each fixed $s$ and pair of vertices a record through the pair is specified up to $O(n)$ choices, whether they are in the same or different arcs. The same bound holds for arcs removed earlier.

Write a record as $i\to j,k\to l$. Equation (6) there, $S(i,l)=S(j,k)$, holds apart from $o(n^4)$ records. With this condition, the record is a diamond exactly when $S(i,k)=-S(j,l)$. Equivalently, for **every** partition into pairs $(a,b)\mid(x,y)$ of the four vertices,
$$
                     S(a,x)S(a,y)S(b,x)S(b,y)=-1.                 \tag{1}
$$
In fact the three products multiply to $-1$ by skew. With (6), the split $ik\mid jl$ has product $-1$ and the other two products equal $S(i,k)S(j,l)$. The condition is invariant under arbitrary vertex sign switches and is equivalent to absolute Pfaffian three for the skew sign matrix on four vertices.

By (8) of centre split the number $B$ of nondiamond records satisfies
$$
          B\le K_{\min} n^4+o(n^4),\qquad
          \#\text{records}\ge (1/128-o(1))n^4.                   \tag{2}
$$
The factor two in that note was for ordered pairs. Independently of (6), every nondiamond fails exactly two of the three parity tests. Thus (1) is useful even if an orientation of a same-colour pair is unknown.

## 2. Pooling records from different matchings

For each unordered row pair $a,b$ build a multigraph $L_{ab}$ on the **actual symbols** $Z$, initially with no edges. For every record at $s$ containing $a,b$, put an edge $\{P_s x,P_s y\}$ in it where $x,y$ are the remaining two vertices. Do this for all six row pairs of the record, keeping copies. This includes the case where $a,b$ belong to different arcs. The total edge count across the links is at least $(3/64-o(1))n^4$.

The advantage of keeping the actual symbol labels is that the same candidate cut applies at every $s$ and colour, namely
$$
                    p_{ab}(z)=g(a,z)g(b,z).
$$
A link edge crosses this cut precisely when (1) holds. The six tests repeat each of the three products twice. Thus exactly $4B$ link edges counted with multiplicity fail. Writing $\operatorname{fr}(L)$ for the minimum number of edge copies one must delete to make an undirected multigraph bipartite, we obtain
$$
   \boxed{\quad K_{\min}\ \ge\
         \frac1{4n^4}\sum_{a<b}\operatorname{fr}(L_{ab})-o(1).\quad} \tag{3}
$$
The same result holds on interchanging rows and symbols. The unrestricted cut in each link is a relaxation. The actual cuts also obey $p_{ab}(z)p_{bc}(z)p_{ac}(z)=1$ identically. In particular any collection of rectangles $(\{a,b\},\{z,u\})$ sampled from these links in which each individual cell occurs evenly and the number of rectangles is odd forces a failure. Fractional packings of such collections, with load at most one per **edge copy**, lower-bound $4B$. No independence between matchings is required.

A simple computable sufficient test uses triangles. Cap the multiplicity of each edge in $L_{ab}$ at any fixed $h\ge1$ and let $T_h$ count triangles summed over all $a,b$ with one copy per side. Each triangle has a failed edge, each copy is in at most $(n-2)h^2$ triangles, and therefore
$$
                K_{\min}\ge T_h/(4h^2 n^5)-o(1).                 \tag{4}
$$
Within a single matching the graphs on the remaining vertices have maximum degree at most three. Two of the possible edges at a vertex come from the two ways of pairing it with $a$ or $b$, and one from the colour of the pair $a,b$. After pooling, $O(n)$ degree is possible and (4) tests triangles whose three constraints can have **three different** matching labels. Neither the edge count nor the ordinary quasirandomness of the three shadows proves the hypothesis $T_h=\Omega(n^5)$.

## 3. Five rectangles on a three-by-three array

At one $s$, use six distinct vertices with row names $a,b,c$ and column names $x,y,z$. Suppose all the following colours exist and
$$
 \begin{array}{lll}
 C_s(a,x)=C_s(b,y)=C_s(c,z),&
 C_s(a,y)=C_s(b,z),&
 C_s(b,x)=C_s(c,y).
 \end{array}                                                     \tag{5}
$$
Then the four adjacent two-by-two subarrays and the four corners are all subject to (1). Multiplying these five constraints gives $1=-1$, since each cell is used an even number of times. Thus at least one of the corresponding five records is bad or was discarded for a non-skew cross pair. This needs only seven entries of the colour array. The same odd relation holds if each of the five rectangles is supplied separately at different matchings by §2.

Here is the multiplicity qualification for using (5) at its natural scale. In an ordered display fix one of its four little rectangles. The missing entries of the array of vertices are unique when they exist. For example $a,b,x,y$ determine $z$ by the second equality and $c$ by the third. Given $a,b,y,z$ first determine $x$ from the first equality and then $c$ from the same equality. The other cases follow by reversing the two lists. A fixed record has at most eight placements per rectangle (choice of the two arcs and the endpoint roles). However the **outer** rectangle need not determine $b,y$. Write $d_R$ for the number of ordered displays with outer record $R$, including all choices of roles. Weight each display by $1/d_R$. Then
$$
       \#\{R:d_R>0\}\le 33\, K_{\min} n^4+o(n^4).                 \tag{6}
$$
Indeed the outer load is one, and four little loads cost at most 32 more. This also applies if cross-pair discards are kept in the display count and paid for in the final $o(n^4)$. Many displays concentrated on few outer records do not imply a positive lower bound by this proof.

For a fixed outer record, choosing $b$ determines $y$ with the outer colour. If several choices work, all such $b,y$ pairs are disjoint by properness. For example use the cross-edge sum colouring between two disjoint copies of $\mathbb Z/3\mathbb Z\times\mathbb F_2^j$. Fix $a=x=0$, $c=(2,0)$ and $z=(1,0)$. Every $b=(1,v), y=-b$ is a completion. Other edges can be coloured with separate colours.

## 4. A parity obstruction on a binary array with four directions

There is a second way to combine the rectangles, including in groups where a doubling map has arbitrarily large fibres. Suppose we have rows $a_I$ and symbols $z_J$ indexed by subsets of $[4]$, and link edges imposing negative parity on
$$
      (a_I,a_{I\cup T})\mid(z_J,z_{J\cup T})
       \qquad(\varnothing\ne T\subseteq[4],\quad (I\cup J)\cap T=\varnothing).
                                                                    \tag{7}
$$
This is impossible. The 369 tests can come from different matchings. Importantly, $I,J$ need **not** be disjoint.

To prove this, write $g(a_I,z_J)=(-1)^{f(I,J)}$ and expand $f$ in the Boolean monomial basis over $\mathbb F_2$ with coefficients $c_{U,V}$ (the monomial for $U,V$ is $1_{U\subset I}1_{V\subset J}$ with inclusions allowing equality). The singleton test $T=\{i\}$ for all bases says
$$
       \sum_{U\subseteq I,\ V\subseteq J} c_{U+i,V+i}=1
         \quad(i\notin I\cup J).
$$
Hence $c_{i,i}=1$ and every other coefficient with $U\cap V\ne\varnothing$ vanishes. For $T=\{i,j\}$, after removing the two cancelling singleton terms, comparison of the nonconstant coefficients in the base sets gives
$$
               c_{U+i,V+j}=c_{U+j,V+i}\qquad
       (U,V\subseteq[4]\setminus\{i,j\},\ U\cup V\ne\varnothing).
$$
Here $U+i$ means adjoining $i$. In particular among complementary nonempty $U,V$ the coefficient depends only on $|U|$, by single swaps. Sum the fifteen tests at $I=J=\varnothing$. Their right sides sum to one. A coefficient on the left survives exactly when both index sets are nonempty and their union is all four coordinates. By the singleton result the surviving sets are complementary. The multiplicities of the three possible coefficient values are $4,6,4$, all even. This is a contradiction.

For dimensions one to three the analogous system is consistent. Choose one coefficient $c_{i,i}=1$ per coordinate and for each two- or three-element set $R$ set $c_{\{i\},R\setminus\{i\}}=1$ for every $i\in R$ when $|R|=3$, and only for the least $i$ when $|R|=2$. All other coefficients vanish. For $|T|=1$ only the diagonal survives, for $|T|=2$ the two terms involving a base point in the remaining coordinate cancel, and for $|T|=3$ there are three contributions from each of the sizes one, two and three. If one wrongly requires $I,J$ disjoint even the four-dimensional obstruction disappears. In that case the corner $(I\cup T,J\cup T)$ is unique to its own equation and never a different corner of any equation. A finite check appears below.

One consequence for the pooled graph is the following. Label rows and symbols separately by a finite abelian group of order $n$, with arbitrary bijections. Suppose for independent uniform $a,z,d$, with probability $1-\eta$, there is an edge copy certifying the rectangle
$(a,a+d)\mid(z,z+d)$ in the corresponding link. First count distinct rectangles in a single labelling. For independent uniform $a,z,d_1,\ldots,d_4$ take $a_I=a+\sum_{i\in I}d_i$ and $z_J=z+\sum_{j\in J}d_j$. Every test in (7) has a uniform triple of base row, base symbol and difference, including when multiplication by two is singular. Therefore at least $1/369-\eta$ of the $n^3$ triples are present and fail parity. By itself this order is **insufficient** for (3). A lower bound of $\lambda n$ copies at each available rectangle, with $\lambda>0$ fixed, would suffice by taking all the copies.

For a useful version allow a different labelling for each of $n$ indices, and require the certificates to be separate link copies across indices. An example is to use records at the matching of that index. One can also work in smaller groups embedded injectively in the two parts, of order $q=\Omega(n)$, for a positive fraction of the indices. For each such index with $\eta<1/369$, at least $(1/369-\eta)q^3/4$ distinct copies fail, since assigning the two row and two symbol positions has at most four choices. This gives a positive bound through (3) when the margins and fractions stay fixed. A single-matching version uses disjoint row and vertex sets in its tournament, replacing $z_J$ by $P_s x_J$. A colour depending only on the sum of the two group labels on almost all of the bipartite array supplies (7) by the two opposite cells with equal sum. However additive models of dense **actual** edges already have separate exclusions, for example [binary labels](../binary-labels.md). The point of the parity formulation is that it tests arbitrary mixtures of certificates from different matchings, with no common group law for the full system.

## 5. Alternating cycles of two colours

This is a compatibility obstruction within an arbitrary tournament, requiring no group model. Select two colours and consider any two alternating cycles in the union of their matchings. If the diamond tests on the coloured pairs in these cycles all pass, then the two cycle lengths have the **same 2-adic valuation**. In particular a four-cycle forces the length of every other cycle of these colours to be $4$ modulo $8$.

For a matching with partner map $A$ put $e_A(x)=S(x,Ax)$. On distinct paired edges the signed endpoint equation is
$$
          S(Ax,Ax')=-e_A(x)e_A(x') S(x,x').                       \tag{8}
$$
This follows by checking the two orientations in (6)–(7) of centre split, or by applying (1) to the split with $x,Ax'$ on one side. No sign choice at an undirected pair is implicit.

Write the alternating cycle as $x_i,y_i$ with $Ax_i=y_i$, $D y_i=x_{i+1}$, indices modulo $l$, length $2l$. Put
$$
        \gamma_i=S(x_i,y_i)S(y_i,x_{i+1}),\qquad
        P_l=\prod_{i=0}^{l-1}\gamma_i.
$$
Applying (8) twice gives
$$
             S(x_{i+1},x_{j+1})=\gamma_i\gamma_j S(x_i,x_j)
$$
for $i\ne j$. If $l$ is even, take $j=i+l/2$ and iterate $l/2$ times. The ordered pair is reversed, forcing $P_l=-1$. Between cycles of lengths $2l,2m$, the same argument with one vertex on each cycle, iterated $h=\operatorname{lcm}(l,m)$ times, gives
$$
                           P_l^{h/l}P_m^{h/m}=1 .                 \tag{9}
$$
If the valuation of $l$ exceeds that of $m$, the first exponent is odd, the second is even, and $P_l=-1$, impossible. If both half-lengths are odd the two products must agree. These arguments only need the records on the two cycles, and even there only along the indicated orbits.

More generally, on any vertex subset invariant under several *perfect* matching restrictions, let a word of colours move a vertex by successive partner maps. Whenever two starting vertices follow the word without ever being the endpoints of the very edge being traversed, the ratio of their final and initial tournament signs is $(-1)^{\text{length}}$ times the two products of directed step signs. Two disjoint closed paths with the same word of odd length must have opposite products. Consequently **three pairwise disjoint closed paths with the same odd word are impossible**. Disjointness here can be weakened to avoiding matched collisions at equal times. No invariance is needed if the specified paths actually exist. This supplies an obstruction using three or more colours, including three vertex-disjoint triangles with the same three edge colours in any order (start and orient each accordingly).

For the half problem, a family of either kind of inconsistent patterns across the $s$-tournaments, of total weight $\Omega(n^4)$ with load bounded on each same-colour record used, would force $K_{\min}=\Omega(1)$ by (2). For this statement one can include records with a discarded non-skew cross pair among the errors. A positive count of short cycles by itself need not have this scale or congestion.

## 6. An exact finite example in all three orientations

[DATA and direct description] Take the order-eight board of Wu–Peng v3.0.0, Appendix C companion, as read by [check_wp_boards.py](check_wp_boards.py). In row, column and symbol order its unique degree-seven vertices are respectively $4,3,4$ (zero-based). Rename these $\infty$ in their respective parts. Keep the remaining row names $0,1,2,3,5,6,7$, identify a column with its partner row at symbol $4$, and a symbol with its partner row at column $3$. One obtains the following description.

* For each ordinary point $x$ use $(\infty,x,x),(x,\infty,x),(x,x,\infty)$.
* Use all three cyclic rotations of each of the seven oriented Fano blocks
$$
                 025,\quad013,\quad067,\quad172,\quad165,\quad236,\quad357.
$$

All three axes have the exact angle flip, and **every** same-colour pair in every matching satisfies (6) and (7) of centre split. For one choice of axis, the matching at $\infty$ has seven colour classes with three arcs each. Each ordinary matching has three classes with two arcs and four single arcs. This gives $7\binom32+7\cdot3=42$ unordered records, all diamonds. The raw counts with distinct arm labels $b\ne s$ in the definition of $K_\sigma$ are 182 occupied and zero missing per axis. The diagonal contributes another 42 occupied and 91 missing. These are counts before division by $8^4$. This is an example of exact simultaneous compatibility, **not** a sequence in the asymptotic half regime. In particular disallowing the finite local rules just from the presence of multiple colours in every matching would be incorrect.

## 7. Generalizing the finite construction

Replace the Fano plane in §6 by an oriented Steiner triple system on $v=2m+1$ points. Each block gives a directed cycle and the cycles orient the complete graph, a regular tournament with sign matrix $T$. Use the three parts with the additional $\infty$ and all the apex edges as before. In the $\infty$ matching the tournament sign on ordinary points is $-T$. The arcs of colour $b$ pair the other two points of each block through $b$. Thus a necessary condition is that for every $b$ these $m$ disjoint pairs be pairwise diamonds. Only this **one** matching is needed in the following exclusion.

Add a vertex dominating all points of $T$, and put the edge joining it to $b$ into colour $b$. The resulting proper colouring is a factorization into perfect matchings. All diamonds still hold, as the three points in a block are cyclic. For any two colours $a,b$ the third point $c$ of their block gives an alternating four-cycle on $\infty,a,b,c$. Therefore §5 forces all other alternating cycles of the two colours to have length $4$ modulo $8$.

There is also a rigid exact count. For rows $i,j$ of the extended tournament their own colour pairs up the remaining vertices into pairs $k,l$ with $S(i,k)S(j,k)=-S(i,l)S(j,l)$ by (1). Thus all rows are orthogonal with the usual zero diagonal. Removing the extra vertex shows that **any two rows of $T$ have dot product $-1$**. In particular every pair has $(v-3)/4$ common out-neighbours, by regularity and the dot product, so $v\equiv3\bmod 4$. This is an exact conclusion and no error stability at constant tolerance is asserted.

Fix an ordinary point $0$, write the blocks through it as $0\to i\to i'\to0$ for $1\le i\le m$, and order the remaining points by the two lists. The matrix must be
$$
          T=\begin{pmatrix}
              0&\mathbf1^t&-\mathbf1^t\\
              -\mathbf1& U & I+V\\
              \mathbf1&-I+V&-U
             \end{pmatrix},                                     \tag{10}
$$
where $U,V$ are skew sign matrices with zero diagonals. This is exactly the diamond constraint on every two blocks at $0$. The row sums of $T$ force both $U,V$ to be regular. Dot products give
$$
   U_i\cdot U_j+V_i\cdot V_j=-2\quad(i\ne j),\qquad UV=VU.          \tag{11}
$$
For the second identity compare the two different lists of rows, getting $U_i\cdot V_j=U_j\cdot V_i$.

[EXHAUSTIVE FINITE CALCULATION] [check_diamond_sts.py](check_diamond_sts.py) tests (10)–(11) and then all allowed pairings at each further point. It follows that **through $v=19$, only $v=3,7$ are possible for nontrivial oriented Steiner triple systems** in this construction. This is an exclusion for the oriented model under exact diamonds, not for general partial Latin squares. Steiner divisibility $v\equiv1,3\bmod6$ and the mod-four condition leave $3,7,15,19$ to test.

The generator fills a row above the diagonal by choosing its remaining out-neighbours, rejecting any negative or excessive remaining quota. Sort the initial row of $U$ (by a simultaneous relabelling of both lists) and merge $U$ under the permutations within its negative and positive halves. For each representative, generate all $V$ enforcing (11) between completed rows. At a new vertex $x$, match its out-neighbours bijectively to its in-neighbours so that each pair is directed from the former to the latter. Keep the block with point $0$ prescribed, and test the two signed identities against every earlier pair at $x$. If one vertex fails no global completion is possible. The small surviving cases are checked for a single common choice of blocks.

| $v$ | initial-row sorted $U$ | representatives | surviving $(U,V)$ | locally viable at all points |
|--:|--:|--:|--:|--:|
|3|1|1|1|1|
|7|1|1|2|2|
|15|132|5|50|0|
|19|46,144|85|18|0|

For $v=15$ an independent loop over all 2,640 labelled regular $V$ and all 132 sorted $U$ gave 3,048 pairs passing the first constraint in (11), 696 passing both, none surviving the further-point tests. At $v=19$ every representative already fails at the first further point. The script does not use a catalogue of Steiner systems. Its enumeration is a local finite calculation, without a formal verification of exhaustiveness.

The first new candidate order after these exclusions is $v=27$. An obstruction needing only the added vertex is susceptible to changes on a vanishing fraction of a large system. Applying this model exclusion to arbitrary approximate systems would require a separate transfer argument.

## 8. Exact solution for two abstract matchings

[PROOF] The obstruction in §5 is complete for two colours when the tournament is free to be chosen. Given two edge-disjoint matchings $A,D$ on a finite set, there is a tournament on it making **every two edges within each matching** a diamond if and only if all alternating cycles in their union have lengths with the same 2-adic valuation. A forest satisfies the condition vacuously. Moreover the product of the directed signs around **every** cycle is necessarily $-1$, even if the half-length is odd.

First suppose both matchings are perfect. Use $x_i,y_i$ as in §5 on a cycle of length $2l$ and write
$$
      a_i=S(x_i,y_i),\qquad b_i=S(y_i,x_{i+1}),\qquad
      R_{ij}=S(x_i,y_j).
$$
For fixed $h=i+j\bmod l$ the $l$ variables $q_i=R_{i,h-i}$ are related by two reflections. On nonfixed positions, (8) reads
$$
 q_{h-i}=-a_i a_{h-i}q_i,\qquad
 q_{h+1-i}=-b_{i-1}b_{h-i}q_i.                                   \tag{12}
$$
At a fixed point of the first reflection the prescribed value is $q_i=a_i$, and at one of the second it is $q_i=-b_{i-1}$. These two reflections together act transitively since their product is a unit shift. Omitting fixed loops gives a path: the total number of fixed points is two, one of each kind for odd $l$, and two of one kind for even $l$. The ends are precisely the prescribed entries.

Let $d$ be the number of fixed points of the second kind. The product of the ratios over all $l-1$ path edges must equal the product of the two prescribed end values. Each $a_i$ appears once on the path side unless it belongs to a fixed point, in which case it appears once on the end side. The same holds for $b_{i-1}$. Thus the compatibility condition is exactly
$$
         \prod_i a_i b_i=(-1)^{l-1+d}=-1 .                       \tag{13}
$$
This strengthens §5 and proves sufficiency on all mixed pairs of a cycle for any prescribed step signs satisfying (13).

To complete the construction choose such step signs independently in each cycle. For the other pairs within the same cycle put $U_{ij}=S(x_i,x_j)$ for $i\ne j$. Along simultaneous cyclic shifts set
$$
          U_{i+1,j+1}=(a_i b_i)(a_j b_j) U_{ij}.
$$
After a full turn the factor is one. Reversal of an ordered pair is either in a different shift orbit, in which case choose the reverse signs by skew, or is reached by a half turn, in which case the factor is $-1$ by (13). Set $S(y_i,y_j)=-a_i a_j U_{ij}$. This satisfies the $A$ equation and the shift rule gives the $D$ equation.

Between two different cycles of half-lengths $l,m$, act on ordered pairs, first point in the first cycle, by the two simultaneous partner maps. No reflection can fix such a pair, since an odd word changes the $x,y$ side of each point. A rotation returns precisely after a multiple of $\operatorname{lcm}(l,m)$ two-step moves. Its multiplier then agrees with (9) regardless of the initial sides, since the product on the other side is also (13), traversed backwards. With equal valuations the two exponents in (9) are odd, giving multiplier one. Immediate retracings have multiplier one too, by skew of the prescribed step signs at both endpoints. Thus one may propagate (8) consistently on each orbit and complete by skew. This deals with every pair and proves sufficiency.

Finally extend each alternating path, including isolated vertices, to its own longer alternating even cycle with fresh vertices. Choose the lengths with the required common valuation, arbitrarily large, so neither of the original matchings gains an edge between two old vertices. Restrict the constructed tournament back to the original vertices. Necessity follows from §§5 and 8 on the cycle components alone.

This exact classification does not permit a different tournament for each colour pair in the original problem. For example three disjoint triangles coloured by the same three matchings pass every two-colour criterion and fail the odd word condition of §5.

[DATA] [check_diamond_links.py](check_diamond_links.py) solves the full system of rectangle sign equations independently over $\mathbb F_2$ for all 66 unordered pairs of half-lengths from 2 through 12. All 25 equal-valuation pairs were feasible and all 41 others infeasible. It tests three repeated disjoint odd words of lengths 3, 5, 7 and 9, all 64 orientations on four vertices, 512 signs on the three-by-three array and all eight binary array tests up to dimension four. The dimension-four unrestricted test has 369 equations of rank 214 and is inconsistent. Requiring disjoint bases leaves 175 independent equations. It also checked 66 permutations of the 11 companion boards with 786 same-colour records and 4,716 link edge copies. The order-eight example passed exact skew and diamond checks in all six permutations. On other finite boards the first flip can fail with both crosses missing, and the script records such errors separately.

## 9. A scaled test for any odd word length

There is a quantitative way to use the odd word obstruction without a bounded number of paths per word. Fix odd $d\ge3$. At $s$ and an ordered word $w$ of $d$ colour labels let $f_s(w)$ be the number of starting vertices at which the successive partner maps are defined and return to the start. Only use the proper matching restrictions of §1. Allow repetitions of vertices and colours. Then
$$
          \boxed{\quad K_{\min}\ge
             \frac{\sum_{s,w} f_s(w)^2}{16d\, n^{d+2}}-o(1).\quad}          \tag{14}
$$
This also applies simultaneously to a restricted collection of words and starting vertices. The denominator here is the scale of maximal concentration, not the number of walks.

In fact for a fixed word the $f$ closed paths split into two signs by their products, giving at least $f^2/2-f$ ordered distinct pairs of paths of equal sign. For each of the $d$ times at most $f$ such pairs can run along the two directions of one edge: the maps up to that point are injective. For every other pair some step must use a bad record by §5. In this argument count records with a discarded non-skew cross pair as bad, which adds only $o(n^4)$.

A fixed bad record and a time allow at most eight choices for the ordered directed paths at that step. Continue cyclically from that step, specifying the next $d-2$ colours freely. The last colour is determined, if it exists, by closing the first path. The whole second path is then determined as well. This gives
$$
       \sum_{s,w}\big(f_s(w)^2/2-(d+1)f_s(w)\big)
                   \le 8d\,n^{d-2}\big(B+o(n^4)\big).
$$
Since every ordered vertex list of length $d$ determines at most one closed word at a fixed $s$, the sum of the $f_s(w)$ is at most $n^{d+1}$. This proves (14) by (2). In an exact compatible system the same reasoning gives $f_s(w)\le2(d+1)$ for every individual odd word.

Thus if either bit vanishes, almost every closed odd walk of each fixed length in the matched tournaments must have only $o(n)$ starting vertices for its colour word, in walk-weighted probability. For even lengths the same proof bounds **twice the product of the two sign counts** in place of $f^2/2-f$ before the collision correction. It is not clear how to force the required odd-word concentration from the half regime alone.
