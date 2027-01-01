# Exact three-cycle factorizations with every original angle scheduled

[PROOF, provisional hand proof] We sharpen [crossing schedules](crossing-schedules.md) when one pivot has zero count. There is no density or regularity requirement on a label, and no entry of the input is lost. We allow a constant-factor enlargement. The product table is common to the entire family, including both query orientations.

## 1. Statement

Let $M$ be a partial Latin table on three parts $X,Y,Z$ of size $n$, with $|M|\ge\delta n^2$, $\delta>0$ fixed. Assume $Q_Z^\circ(M)=0$, with $Q^\circ$ counting ordered pairs of distinct arms with both crosses occupied. Write $F,G,H$ for the three occupied pair indicators on $XY,XZ,YZ$. Define
$$
          \mathcal S=\{(x,y,s):F(x,y)G(x,s)H(y,s)=1\}\setminus M .
$$
For each $\tau=(x,y,s)\in\mathcal S$ the actual arms $p=(x,v,s),\,r=(u,y,s)$ determine $\tau$ by crossing at $s$. Its other cross $(u,v)$ lies off the board. Put $\tau^-=(u,v,s)$.

There is a common table $M^*$ of order $N=O_\delta(n)$, with the original table as block zero, and two lists of $O(n)$ pairs $A_j,B_j$ each. The two lists are called the row and column lists. The indices in the conclusions below range over either list separately unless specified.

1. $M^*$ is a union of a bounded number of copies of $M$ on disjoint row and column blocks, with permutations of the common labels and optional isolated vertices. In particular $Q_Z^\circ(M^*)=0$, and $M^*$ is free exactly when $M$ is free.
2. The matchings of $A_j,B_j$ have the same domains and ranges as $M^*$ at each label. There, for a permutation $\pi$ consisting of three-cycles,
$$
     A=M^*\pi,\qquad B=M^*\pi^{-1},\qquad
                  AB^{-1}A=BA^{-1}B=M^*.                          \tag{1}
$$
   The board of $B$ misses those of both $M^*$ and $A$. Each system has the linear hereditary (H) estimate for $A\cup B$ in all orientations, uniformly in the chosen index. The same holds for any fixed number of systems combined, with a constant allowed to depend on that number. The mixed-rotation comparison also holds within each system at $Z$.
3. On the original block of row-column positions the **exact** identities of integer arrays are
$$
        \sum_j 1_{A_j}=1_{\mathcal S},\qquad
        \sum_j 1_{B_j}=1_{\{\tau^-:\tau\in\mathcal S\}} .           \tag{2}
$$
   All remaining entries of $A_j,B_j$ have their row and column in different blocks.
4. Let $g_X(j),g_Y(j)$ count all wholly good transpositions of the permutations of [crossing audit §1](crossing-audit.md), including in any completion of missing board pairs. In the row list,
$$
                \sum_j g_X(j)=Q_X^\circ(M)/2,\qquad g_Y(j)=0.      \tag{3}
$$
   In the column list, interchange $X$ and $Y$. Thus the total over both lists counts the unordered four-sets in $M$ on at most seven vertices **once each**. All vertices of each detected four-set are original vertices.

The optional small board error in [crossing composition §7](crossing-composition.md) can be included as in §7 below, retaining exact identities on block zero. The statement of (3) then uses only transpositions on block zero.

## 2. Grouping directed tests on the original entries

For a row $x$ and unordered pair $p=(x,v,s),q=(x,y,t)$ of distinct entries in it, include the request for $\tau=(x,y,s)$ if $(y,s)$ is present in $M$. Also include the reverse request for $(x,v,t)$ if $(v,t)$ is present. Group the one or two requests together, ignoring empty groups. This partitions $\mathcal S$, since a false triangle determines its actual entries $p,q$. For the column list do this with the roles interchanged. Each request prescribes a transition from $p$ to $r=(u,y,s)$ at label $s$, so that $A$ will have the positive cross and $B$ the negative. At a column query the same rule applies to the false triangle, with its source row determined by the actual entry with that label.

Within a group the two transitions, if present, lie at distinct labels. Their original arms are all distinct, their positive cross positions are distinct, and their negative cross positions are distinct (different columns in a row group, different rows in a column group). No negative cross position is occupied. Give a group the resources of **all** its actual entries, including each actual completion of a positive cross, and its negative cross positions. Each resource occurs in $O(n)$ groups. For an actual entry, fixing it as one of the three completions of a false triangle specifies two coordinates of the triangle. For a negative position, fixing the label recovers the two arms. There are boundedly many resources per group. Thus a greedy colouring of the groups uses $Kn$ indices for an absolute constant $K$, with no repeated resource in any index. Increase $K$ so at least half the indices are available at every step and choose uniformly at random from the available ones.

For future use, at a fixed index both prescribed shifted triple lists and the corresponding row and column rotations satisfy the following upper test for any predeclared $\exp(o(n^2))$ nonnegative unit tests:
$$
           \sum_{\text{prescribed records}} f
                 \ \le\ C n^{-1}\sum_{\text{all triples}} f
                              +o(n^2).                            \tag{4}
$$
Indeed a specified positive or negative triple belongs to at most one group. For either rotation, two different rows and their label recover both arms and hence the specified direction. The same is true of two different columns. Apply the conditional exponential argument of [crossing schedules §4](crossing-schedules.md) with at most two records per group and conditional probability at most $2/(Kn)$ per index. Take a union bound over indices and tests, fixing the chosen lists once and for all.

## 3. A common enlarged product table

For each label $s$ put $d_s=|\operatorname{dom}M_s|$. At least $\delta n/2$ labels have $d_s\ge\delta n/2$. We can choose a bounded list of permutations of $Z$ including the identity so that every label receives degree at least $200n$ summed over the list. Indeed order the labels with the large degrees first, translate this initial interval cyclically to cover all labels with at most $\lceil 2/\delta\rceil$ translates, and repeat the list $\lceil400/\delta\rceil$ times. Repeat the final list three times to make every total divisible by three. Make one copy of $M$ per list member with that permutation of the symbols, keeping separate copies of the row and column sets. One identity copy is distinguished as block zero. Pad the label set by isolated vertices for equal part sizes. This defines $M^*$ independently of every request.

The Latin condition holds across blocks. Any two arms with common label but in different blocks have both crosses absent. For a row or column pivot, all the other entries needed for a hit belong to the same block as the two matched entries, by the other endpoint's block. Hence all counts of unordered four-sets add, also when the blocks use overlapping symbol sets. This proves part 1.

## 4. Completing the prescribed transitions

Work at one index, processing labels one at a time. At $s$ make a simple graph on the $m_s$ arms of $M^*$ there, allowing pairs from different blocks if **both** cross positions are still unused by earlier labels of either shifted table. The number of forbidden neighbours per vertex, including itself, is at most $5n$. At most $n$ are excluded by the block. Each of the two earlier shifted tables uses at most $n$ positions in any row or column because only the $n$ original labels are active. The two endpoints of the current arm and Latin injectivity at $s$ give the remaining bound $4n$. Previously processed interblock crosses can never hit a prescribed intrablock position.

For each prescribed pair $(p,r)$ at this label choose a distinct third arm $w$ uniformly among currently unused nonoriginal arms adjacent to both. Use the cycle $p\to r\to w\to p$. There are at least $m_s-12n$ choices, since all prescribed endpoints lie in block zero and the prescribed pairs are disjoint. The only intrablock crosses on this cycle are exactly the two prescribed positions. No earlier choice within this same label can cause a cross conflict, because the endpoint arms are disjoint. There remain $m'\ge m_s-3n$ vertices, a multiple of three. Partition them uniformly at random into graph triangles, orienting each by any fixed rule.

Here are elementary details about this last distribution. In any induced graph on $m\ge90n$ of these vertices with $3\mid m$, a triangle partition exists. Minimize the number of forbidden pairs in a partition into triples. If a triple has a forbidden pair, swap one of that pair with a vertex in another triple, requiring both moved vertices to be adjacent to their two new partners. At most $10n$ choices are forbidden by the two partners in the first triple, at most $10n$ by the forbidden partners of the outgoing vertex in other triples, and three are in its own triple. The swap improves the objective. This proves existence. In the uniform law, any given two vertices are partners with probability at most $2/(m-20n-3)$. On a partition with the two together, apply the same swap to the second of them in at least $m-20n-3$ ways. Each image has at most two preimages with a specified swap, since the incoming vertex must be a partner of the first vertex. These proofs also apply after exposing any initial triples whose removal leaves enough vertices.

At the end, different cycles at one label used disjoint endpoints and different labels have no repeated cross position by construction and the original resource rule. Every interblock position lies outside the board of $M^*$. Within block zero each prescribed negative position is a hole. Positive and negative positions are always different. This proves (1), the disjointness and (2).

## 5. Upper tests on the random completions

We show (4) on the remaining output, with constants depending on $\delta$. For fixed $s$ and distinct arms $i,j$ write $f_s(i,j)$ for the value of the test on the directed pair. At this label the map from directed pairs to shifted triples $(x_i,y_j,s)$ is injective, as are the row and column rotation maps and their inverses. It suffices to bound the sum of the tests over **all** ordered pairs in each triangle except the prescribed pair and its reverse.

For the third arms selected sequentially the four random ordered pairs per selection have score in $[0,4]$. Given the preceding choices, the sum of their conditional-mean bounds over the prescribed pairs is at most $C n^{-1}\sum_{i\ne j} f_s(i,j)$. Indeed each allowed third arm has probability $O(1/n)$, and each pinned endpoint is used only once. The bounds here can be made deterministic by including all possible third arms.

For the uniform triangle partition of the remaining vertices, expose its triples in uniformly random order, stopping at $\lfloor m'/6\rfloor$. The remaining size while exposing is at least $m'/2\ge90n$. Given the revealed prefix the unexposed partition is uniform on the induced graph. The next triple contains a particular ordered pair with probability at most
$$
                  \frac{2}{m-20n-3}\frac{3}{m}=O(1/n^2)
$$
by §4 and the random order, with $m$ the current remaining size. The next score is at most six, and the sum of conditional-mean bounds through this prefix is at most $C_\delta n^{-1}\sum_{i\ne j} f_s(i,j)$. Crucially the same exponential estimate, with an absolute constant change, holds for the **whole** partition. Conditional on the full partition, the expectation of the prefix score is a fraction $\rho=\lfloor m'/6\rfloor/(m'/3)\ge1/3$ of the whole score. For the exponential moment of the whole score use Jensen with the prefix divided by $\rho$. The conditioning here is inside the current label. No later label has been exposed.

In detail, for $\lambda\in[0,1/18]$ and $0\le Z\le18$ use $e^{\lambda Z}\le1+2\lambda Z$. Applying this conditionally to each increment and then iterating first within labels and then over labels bounds the exponential moment by
$$
          \exp\left(C_\delta\lambda n^{-1}
                               \sum_{s,i\ne j} f_s(i,j)\right).
$$
All bounds hold uniformly given the earlier labels and all requests. A fixed positive $\lambda$ and Markov's inequality give (4) with failure probability at most $\exp(-c_\eta n^2)$ at additional tolerance $\eta n^2$. The union bound and a slow diagonal work for all indices, maps and tests. The order $N$ is a fixed-factor enlargement, so the normalized form is exactly [crossing schedules (5)](crossing-schedules.md) with a changed constant. Section 5 there gives the asserted (H) conclusions by one-sided comparison. Rotations here have pairs indexed by the two original arms of the relevant triangle in the enlarged table. No comparison for the identity matching is being used.

## 6. Exact counting

The only good intermediate positions in the sense of the completion test are the prescribed positive positions in block zero. At a row query both steps are present in its system if both requested pairs exist. Conversely a good row transposition consists of two prescribed positions from the very same query, since its two original row entries specify the query. A good column transposition in that system would need two false triangles sharing their two actual column entries. They cannot come from different groups of the same index by the resource condition, and two triangles in one row group have different columns. This proves (3) and its column analogue. The sum of the two counts equals the number of unordered four-sets in $M$ by [crossing schedules §1](crossing-schedules.md).

An equivalent zero-count problem is now to force a good transposition somewhere in these lists at fixed positive input density. The number of indices is linear, the product is exact and common, and the identities in (2) constrain all the shifted tables jointly. The covering of $\mathcal S$ in (2) alone would not ensure the equality (3) without putting opposite requests in one system.

## 7. Optional relative board error

For any **fixed** $\xi>0$, one can also require the symmetric board difference between $A_j$ and $M^*$ to have size at most $\xi|M^*|$. Use [crossing composition §7](crossing-composition.md) on $M$ itself with loss at most $\min(\delta/4,\xi\delta/16)n^2$. Its retained product $M'$ is a subtable of $M$ with at least $\delta n^2/2$ entries, and the board difference between the occupied shift and $M'$ costs at most twice the loss since both lie inside the starting board. The other shift misses $M'$ by the zero count. Add the same sufficiently large **constant** number of copies of this system to every index on fresh row and column blocks, reusing the labels. These passive blocks contribute at most $\xi/4$ times their retained size to the difference and dominate the fixed error of the active blocks in §§2–4. The label permutations in (1) are still products of three-cycles. The enlarged product is common, contains all of $M$ and has no witness unless $M$ already has one. The statements about (2)–(3) on block zero are unchanged. Extra transpositions inside passive blocks are excluded from (3).

For the (H) bounds include the restrictions of the enlarged catalogues at each copy in the original constructions. Their total number is still $\exp(o(n^2))$. For the active blocks use §§2–5. For the passive ones take the [bounded references of crossing groups](crossing-groups.md) with group of order three in the fixed-loss construction. Sum the nonnegative estimates (4) on the bounded number of blocks before using the separation argument, also for the rotations. This change in relative error is a padding argument. It does not improve the board difference within the distinguished original block.
