# Bounded classes up to sign and the length-five test

[PROOF mod DHJ, provisional research draft for audit] This continues [twin quotient](twin-quotient.md). In addition to the earlier observation on skew symmetry, the parallel Ramsey thread independently observed the transport through mixed classes and the connection of the two rectangles of positive entries by one middle column. We spell out the counting needed when a pair of classes can support several columns and some of them can be entirely blue.

## 1. Statement

For a sequence of partial Latin squares at the half threshold with $o(n^3)$ configurations, write $g$ for the sign of the $XZ$ shadow. The proposed strengthening is
$$
 \|g\|_{\rm op}=O(n^{-1/2})
 \quad\Longrightarrow\quad
 \liminf_n K_j(X,Z;Y)>0\qquad (j\ge5\text{ fixed odd}).
 \tag{1}
$$
There is no exclusion of close pairs or close negatives. The conclusion forces many short relations and does not settle the half threshold or BES. The part of the proof involving almost commuting permutations uses [commuting overlap §1](commuting-overlap.md), whose external input is density Hales–Jewett as cited there.

Assume $K_j=o(1)$ along a subsequence and use §§2–4.1 of [twin quotient](twin-quotient.md). In particular we have permutations $\Phi_b$ on the actual parts extending the red matchings, the approximate skew identity (6), and bounded classes up to sign on which they descend to partial matchings $\phi_b$ after $o(n^2)$ deletions. The signs in (2) and (4) there imply, for all but $o(n^3)$ original triangles with missing outer pairs $(x,b,t)$,
$$
        [\Phi_b x]=[t].
 \tag{2}
$$
Indeed, the two columns of $g$ are close by testing against $Z_p(x,b)$. Choose the tolerance before the scale in §4 there. Each exceptional $x,b$ occurs at most $n$ times. The chosen arbitrary completion positions and pairs removed from a matching likewise cost $o(n^3)$ triangles. We can require in addition that $G(x,\Phi_b x)=F(x,b)=H(b,\Phi_b x)$ off $o(n^2)$ entries.

As in §5 there, class sizes on the two sides are equal to one fixed $k$ after discarding $o(n)$ vertices on a subsequence. Indeed almost all original edges have their outer two vertices in classes of equal sizes since they are retained by a class bijection. The cut estimate in $G$ rules out distinct sizes of positive vertex mass on opposite sides. Use $A,P$ for row classes, $T,U$ for symbol classes and $N=n/k+o(n)$ for their common asymptotic number. The two counts may differ by $o(n)$. We can pad to the larger size for permutation comparisons.

In each class assign signs $\epsilon_x$ and $\eta_t$ relative to a representative, so that multiplying by the sign makes its vector $o(1)$-close to the representative. Except at $o(n^2)$ pairs of classes,
$$
       g(x,t)=\epsilon_x\eta_t g_0(A,T)
       \quad(x\in A,\ t\in T),
 \tag{3}
$$
where $g_0$ is the sign at the two representatives. This follows by the same bounded-size union bound as in the unsigned case. A class is **pure** if it has just one sign, and **mixed** if it has both. Pass to a subsequence for all such proportions. A class arrow $A\to T$ of $\phi_b$ realizes a bijection on the actual entries. We may discard all arrows with any error of the cell identity following (2), and all arrows on the exceptional blocks of (3), by §4.1 of the twin note. Losing one entry loses at most $k$ in that matching.

## 2. Exactly $k$ middle columns per block

For all but $o(n^2)$ pairs $A,T$ the number of $b$ with $\phi_b(A)=T$ is **exactly $k$**, and the exceptional pairs use only $o(n^2)$ arrows altogether. This includes blocks where the two signs are mixed.

On $X\times Y\times Z$ place weight one on actual red edges, and weight $4m(x,b,t)/n$ on missing outer triples. The sum over $t$ is one up to $o(1)$ in mean absolute error over $x,b$. The sum over $b$ is likewise one over $x,t$. These are the two common-neighbour counts of §2 of the twin note, with positions permuted. By (2) all but weight $o(n^2)$ lies on triples for which the retained arrow at $b$ maps $[x]$ to $[t]$. Thus if $l(A,T)$ is the number of such arrows, summing first by $x,t$ or first by $x,b$ gives
$$
               \sum_{A,T}|k^2-k l(A,T)|=o(n^2).
$$
Integrality proves the assertion. This argument uses the full triangle weights, including those not selected by the permutations.

We may now ignore $o(n^2)$ entire blocks at total loss $o(n^2)$ arrows. Require on every remaining block that all positive entries in (3) occur in their original red triples at the $k$ arrows. Indeed every missing positive entry here would have cost a deleted original edge. Conversely in a retained arrow the original red entries are exactly those with positive sign in (3). Write $\mathcal B(A,T)$ for the set of its $k$ middle columns, and $\mathcal R(A,T)\subset\mathcal B(A,T)$ for those carrying at least one red entry. On every retained pair of arrows $A\to T,P\to U$ at the same $b$, apart from $o(n^3)$ choices, (6) of the twin note gives
$$
       g_0(A,T)g_0(P,T)g_0(A,U)g_0(P,U)=-1.
 \tag{4}
$$
Use any two preimages $x,p$, then cancel their signs and the signs of their images. An exceptional cross block costs at most $n$ choices of $b$ because $\phi_b$ is a partial matching.

## 3. Transport rules and their sampling

We use two rules.

* If the arrows $A\to T$ at $b$ and $P\to T$ at $d$ have red entries using the **same actual** $t\in T$, then
$$
             \phi_b(P)=\phi_d(A).
 \tag{5}
$$
* If $A\to T$ at $b$ and $A\to U$ at $d$ have red entries using the **same actual** $x\in A$, then
$$
             \phi_b^{-1}(U)=\phi_d^{-1}(T).
 \tag{6}
$$

These hold apart from $o(n^3)$ choices of the two arrows, including missing outputs in the errors. They follow exactly as in §6 of the twin note. The original angle at $t$ or $x$ gives a triangle, so the two crosses project as claimed by (2). For (6) one may also use (5) at the red opposite pair. Each choice of witnesses lifts to a pair of original edges and the number of choices within two fixed blocks is bounded. A failure at an original vertex pair costs at most $n$ possible triangles. We will not apply (5) or (6) to arbitrary heavily weighted positions. In each application of the rules below the three free indices are recoverable from the two tested arrows up to a bounded number of choices.

A permutation comparison involving $\phi_b$ uses any completion to permutations on the padded classes, still denoted by $\phi_b$. For all but $o(n)$ columns these add $o(n)$ entries each. A conclusion about original arrows allows the deletion of these exceptional columns and added entries. For a test with two arrows at $b$ the added entries cost $o(n^3)$.

## 4. Grouping by approximate equality of the permutations

Partition the typical columns $b$ into groups of size at most $k$, each with diameter $o(1)$ in normalized Hamming distance of $\phi_b$. We give the choice, including the particular agreements it must capture.

### 4.1. A positive proportion of pure row classes

Call an arrow with pure source $A$ active if the block $A,T$ contains a red entry. All $k$ columns in $\mathcal B(A,T)$ then realize **every** $t\in T$ that is positive against $A$, since each is a bijection and $A$ is pure. Typical $b$ have $\Omega(n)$ such arrows by the cut estimate on $F$ at the union of the pure row classes and the few deletions.

For almost all pairs of active arrows $A\to T,P\to U$ at a common $b$ the sets $\mathcal B(A,T)$ and $\mathcal B(P,U)$ coincide. In fact fix $b'\in\mathcal B(A,T)$ and a $t$ positive against $A$. If $t$ is positive against $P$, choose $d$ realizing it there. Rule (5) with $b,d$ and $b',d$ gives $\phi_{b'}P=\phi_d A=U$. Otherwise choose $u\in U$ positive against $P$. The flip at $b$ makes $u$ positive against $A$, by purity and the existence of the two red entries. Take $x'\in A$ with $\Phi_{b'}x'=t$. Let $d$ realize $x',u$. Applying (5) at $u$ with $b,d$ gives $\phi_d P=T$. Applying (6) at $x'$ with $b',d$ now gives $\phi_{b'}P=U$. Thus inclusion and equality follow. In the first case a test with $b',d$ specifies $A,P,T$ leaving at most $k$ choices of $b$ and fixing $U$. In the second the test with $b,d$ specifies $A,P,U,b$, fixing $T$ and leaving at most $k$ choices of $b'$. The test with $b',d$ specifies $A,T,U$ and again $b$ has at most $k$ choices. Coincident columns or classes in these arguments can be discarded within the same error bounds.

By the majority argument of [twin quotient §7](twin-quotient.md), typical columns therefore fall into disjoint sets of size $k$ on which all but $o(n)$ of these active pure arrows agree. More explicitly, the most frequent set has all but $o(n)$ of the active arrows by the collision probability, and has $\Omega(n)$ of them. A single column can belong to only boundedly many sets of this weight since their arrows are disjoint at the column. Remove the sets touching atypical columns. At a typical member such a set must be the majority, since it already supplies $\Omega(n)$ of its active arrows. Thus the sets are disjoint and cover all but $o(n)$ columns.

For two members $b,b'$ of such a set the permutations in fact agree on all but $o(n)$ row classes, in mean. To see this, the common active arrows provide a set of $\Omega(n)$ distinct $t$ active on them at both columns. For almost every row class $P$, at least a constant times $n$ of these $t$ have a positive entry with some $p\in P$ by the cut estimate on $G$, uniformly over the set of $t$. Use the actual edge $p,d,t$ and apply (5) at each of $b,d$ and $b',d$, obtaining $\phi_b P=\phi_{b'}P$. Missing edges in the selected arrows at $d$ cost $o(n^3)$ choices over the tests, since the total lost actual edges is $o(n^2)$ and $b$ is the only further free choice up to bounded multiplicity. A failed transport test likewise costs bounded multiplicity since each member has at most $k$ partners. This proves the claimed agreement. After dropping $o(n)$ sets we have the desired groups of size $k$.

If instead a positive proportion of the symbol classes are pure, the same proof applies with the two sides interchanged. The argument uses (2) through (5)–(6), the latter two interchanging roles, and the original angle conditions in all orientations. Near equality of inverse permutations has the same Hamming distance.

### 4.2. Almost all classes on both sides are mixed

We may discard the other classes at a loss of $o(n^2)$ arrows. For a typical block $A,T$, all $b\in\mathcal R(A,T)$ have permutations at pairwise distance $o(1)$.

First consider active entries sharing the same actual $t$, at $b,b'$. For every mixed $P$ with regular block $P,T$ there is some $p\in P$ positive against $t$. Let $d$ realize $p,t$. By (5) at $b,d$ and $b',d$ the two permutations agree on $P$. There are $o(n^3)$ errors over all tests, since $b$ and its arrow identify $A,T$, leaving at most $k$ choices of $b'$, and bounded choices inside a class. A deleted pair $P,T$ has only $O_k(n)$ choices of the other class and the columns. Thus for all but $o(n^2)$ blocks the two permutations agree on all but $o(n)$ inputs for every such pair of active entries. For two entries sharing an actual $x$, apply (6) to the inverses with a mixed $U$ in place of $P$. This gives the same conclusion.

The positive cells of $A\times T$ are two nonempty rectangles. Within either rectangle connect any two cells by at most two steps sharing a row or symbol. Moreover at least one $b$ carries red cells from **both** rectangles. Indeed write the rectangles as the product of first groups of sizes $a,t$ and the product of complementary groups of sizes $k-a,k-t$. In any bijection on the block the difference between the two numbers of positive entries is $a+t-k$. If this is nonnegative, any column carrying a positive entry from the second rectangle has one from the first as well. If negative, use a positive entry in the first. Such columns exist by coverage. This connects the two rectangles and proves the distance claim by the triangle inequality.

We now round this claim on the whole column set. Delete $o(n)$ atypical columns so that each other $b$ has all but $o(n)$ of its class arrows on the retained blocks of §2. Choose a tolerance $\rho=o(1)$ large enough to capture the pairwise distances just proved outside $o(n^2)$ blocks. Join two remaining columns at distance at most $\rho$. Every component has size at most $k$. Otherwise take a connected set of $k+1$ columns. On all but $o(n)$ rows their permutations would agree, with all arrows retained, contradicting the bound $k$ per block. The components give the desired groups of diameter at most $k\rho$.

## 5. Counting the group sizes

In either construction, for all but $o(n^2)$ blocks the set $\mathcal B(A,T)$ is a disjoint union of whole groups. Indeed there are only $o(n^2)$ exceptions to exact agreement within the groups over all row classes, since the group sizes are bounded and the normalized diameters vanish. At a row class where the members disagree or an arrow is deleted, charge at most $k$ blocks to the failure. Also charge blocks using deleted columns. For every remaining block there are exactly $k$ members.

In §4.1 all groups already have size $k$. In §4.2 all the members of $\mathcal R(A,T)$ on typical blocks belong to a single group. There must be at least
$$
                 \max(a,k-a,t,k-t)\ \ge\ k/2
 \tag{7}
$$
such members, by considering the maximum row or column degree of the two rectangles of positive entries. Every typical $b$ occurs as a red carrier in $\Omega(n)$ blocks by its red degree. Therefore only $o(n)$ columns can belong to groups of size less than $k/2$, by charging their red entries to exceptional blocks. Delete these groups. Since each remaining group occurs on typical blocks of total size $k$, all but $o(n)$ columns lie in groups of size $k$ or $k/2$. We discard the exceptions. A group of size strictly between these limits could not be accompanied by any other one of size at least $k/2$.

## 6. A permutation obstruction on a dense set of directions

We use the following consequence of [commuting overlap §§1–3](commuting-overlap.md). Let $P_s$ be permutations between sets of size $N$, with $\Omega(N)$ and $O(N)$ indices. Suppose that after omitting $o(N^2)$ positions their table $(s,v)\mapsto P_s v$ is partial Latin. Suppose also that for almost all $s,d,v$, with $w=P_d^{-1}P_s v$, we have
$$
 P_s w=P_d v,\qquad
 a_s(v)a_s(w)a_d(v)a_d(w)=-1
 \tag{8}
$$
for signs on the permutation entries. This is impossible.

Indeed the mean Hamming distance of $(P_d^{-1}P_s)^2$ from the identity is $o(1)$. Choose an anchor $o$ with $V_s=P_o^{-1}P_s$ satisfying $\mathbb E_s d(V_s,V_s^{-1})=o(1)$. Since $V_s^{-1}V_d$ is also close to its inverse on average, replacing $V_s^{-1},V_d^{-1}$ by $V_s,V_d$ gives mean commutation error $o(1)$. Retain a denser sign on the partial Latin positions. If there are more than $N$ directions, first keep the $N$ with most retained positions. If fewer, add empty rows with identity extensions. The density stays bounded below and the mean commutation error still tends to zero. Apply the extension form (4) of the cited note, relabelling the output by $P_o^{-1}$. The resulting $\Omega(N^3)$ monochromatic boxes are determined by $s,d,v$ since one equality forces $w$. Outside $o(N^3)$ triples, (8) makes this impossible.

### 6.1. All groups have size $k$ up to negligible exceptions

For typical blocks $A,T$ there is a unique group $B$ of $k$ columns with the indicated arrow. For a typical $B$ these arrows make a partial matching $\phi_B$ of the row and symbol classes. Thus we have an almost full Latin square on the three class sets, since there are $N+o(n)$ groups and the missing mass is $o(n^2)$. We can use (4) on its pairs of arrows, with $o(n^3)$ failures in total, by selecting one member of each group. This uses the fact that the representative belongs to that group alone.

Suppose a positive fraction of symbol classes are mixed. Take them as directions $T$ in (8) with input $A$ and output $P_T A=B$ when $\phi_B A=T$, and $a_T(A)=g_0(A,T)$. Pad parts and complete the directions separately to permutations. For two mixed directions $T,U$ at a row $A$ choose an actual $x\in A$. Since both classes are mixed, there are $t\in T,u\in U$ with $g(x,t)=g(x,u)=1$. Their true columns $b,d$ belong respectively to $B=P_T A$ and $D=P_U A$. Thus (6) gives
$$
              \phi_B^{-1}U=\phi_D^{-1}T=P .
$$
Here the other two blocks may be required to be typical. In fact missing or exceptional class cells in one group matching cost $O_k(n)$ choices per position since given $B,U$ only $A$ is still free, with $T$ then determined. The test in (6) recovers $A,T,U$ from its two input arrows. The equality gives $P_U P=B$ and $P_T P=D$. Rule (4) at $B$ gives exactly the odd parity in (8). This contradicts the permutation obstruction. If instead a positive fraction of row classes are mixed apply (5) with the sides interchanged. When almost all classes on both sides are pure, §§5–8 of the twin note apply directly, discarding the other classes. Their ordinary within-class diameters tend to zero. That proof only needed the absence of near negatives to ensure this property.

### 6.2. A positive proportion of groups of size $k$ in §4.2

In the all-mixed case it suffices to have a positive proportion of size-$k$ groups. Use **these groups** as the directions, with $P_B A=\phi_B A=T$ and sign $a_B(A)=g_0(A,T)$. They give a partial Latin table off $o(n^2)$ entries since each such group exhausts the whole set $\mathcal B(A,T)$ at its arrows. For two of them $B,D$ acting at $A$, both images $T,U$ are mixed up to negligible errors. At each block all red entries are realized inside the given group. Choose $x,t,u$ as above to obtain (6), and again use (4) at $B$. The same sampling argument gives (8), a contradiction. This use of the groups as directions avoids assuming that an incomplete set of directions is closed under any operation.

## 7. The remaining groups of size $k/2$

We are now in §4.2 with $k$ even and all but $o(n)$ columns in groups of size $l=k/2$. A typical block has two groups. By (7) each of its two classes is balanced in signs. Thus almost all row and symbol classes are balanced. Moreover $\mathcal R(A,T)$ is one whole group, and each member of it has **all** its entries red there. Indeed the block contains $2l^2=kl$ positive cells, each realized exactly once, and there are only $l$ active columns, of capacity $k$ each. The other group has all entries blue.

Split each class into its two sign sets, of size $l$. Keep the groups of middle columns unchanged. On a typical block each of the two groups now induces a matching between the two row sign sets and the two symbol sign sets. The red group pairs signs giving positive entries in (3), and the blue group pairs the other signs. Each member of a group gives these same two arrows because it is a bijection on the full block. Keep just these typical blocks with balanced classes and the above properties. This gives a partial Latin square on the refined parts, of size $n/l+o(n)$ each. In fact at each group the arrows come from a single permutation on classes, with the two sign assignments specified, and on each block the two groups use complementary pairs. The density of the red triples tends to $1/2$. Each red triple uses all vertices of its three classes in actual red edges, since each member of the group bijects the indicated sign sets by red edges.

Almost every original angle still closes into an intercalate with three red entries in this refined partial Latin square. Indeed its actual triangle has three retained red triples and a missing outer triple $(x,b,t)$ apart from $o(n^3)$ angles. Use (2) to see that the class matching at $b$ takes $[x]$ to $[t]$. The block can be required typical since each exceptional pair of classes costs at most $k^2 n$ triangles at the outer pair. Here $G(x,t)=0$, so $t$ has the negative sign choice relative to $x$ in this block. As $F(x,b)=0$, the group at $b$ is blue on this block and uses exactly that sign set for the image of the sign set of $x$. This gives the required fourth position in the refined square. Repeated classes among two incident projected edges, forcing coincident projected edges by linearity, cost $O_k(n^2)$ angles.

Every red angle of the refined square has an actual lift, because the two red triples each use every vertex of their common class. Therefore only $o(n^3)$ red angles of the refined square can fail the intercalate conclusion. Padding by isolated vertices, this contradicts [angle completion §1](angle-completion.md). Together the cases prove (1), subject to independent review.

## 8. Scope

This proof uses the optimal operator norm order only for the multiplicity input to (2) of the twin note and to obtain bounded classes. Its conclusion is a positive lower bound for each fixed odd reversal test from length five on. The opposite outputs in the two orders give many signed relations. There is still no deduction here of a positive fraction of actual four-edge boxes, or a contradiction to an unrestricted half-density sequence.
