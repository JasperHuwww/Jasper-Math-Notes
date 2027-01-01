# A forest of arm angles at every strength and uniformity

[PROOF, provisional, high priority independent review] This extends the arrow argument of [forest.tex](forest.tex) and the transfer of [clusters.tex](clusters.tex). The proof in §2 below uses only tight intersections and growth. It works even when distinct triangles have different common cores and many choices of leaves. See [depth arrows](depth-arrows.md) for a source of forced incidences.

## 1. Objects

Fix $r>t\ge2$, $\ell=r-t$ and a partial $S(t,r,n)$. Angles are pairs of blocks intersecting in $t-1$ points. Link two angles at a common block when their other ends share a point off it. Components refer to this graph on angles. For a family $D$ write $V(D)$ for its set of points. Call it tight if $|D|\ge2$ and $|V(D)|=\ell |D|+t+1$, sparse if every subfamily with at least two blocks satisfies the corresponding lower bound. Apply these terms to a component using its represented blocks.

Starting at an angle we can explore its component by repeatedly adding a block with at least $t$ old points. Allowing all such insertions gives the closure of the angle. It is the smallest closed family containing it and therefore depends only on the component. A growth prefix $D$ starting at an angle has nonnegative excess $h(D)=\ell |D|+t+1-|V(D)|$, nondecreasing during growth. Every subfamily $I$ on at least two blocks has $h(I)\le h(D)$ by restricting the order. The first pair spans at least $2\ell+t+1$ points, and each later block has at most its original number of old points. Thus tight growth is sparse. In a sparse family every such growth is tight, and restriction to a tight subfamily containing its starting angle is again a growth since each later block needs exactly $t$ old points.

A triangle $T$ of $K$ consists of three blocks
$$
     E_i=Q\cup\{x_j,x_k\}\cup A_i,\qquad \{i,j,k\}=\{1,2,3\},
$$
where $|Q|=t-2$, the three $x$'s are distinct, $|A_i|=\ell$, and all the displayed parts $Q,\{x_i\},A_i$ are disjoint as $i$ varies. Its three angles belong to $K$. Select one leaf $a_i\in A_i$ per block. An arm is the owner of the $t$-set $Q\cup\{a_i,a_j\}$ for one of the three pairs. Require arms for at least two pairs among the represented blocks of $K$. Call this a decoration of $T$, indexed by the three selected leaves.

Suppose $K$ is tight. The two arms are distinct since a single block covering all three leaves violates sparsity with $T$. Together with $T$ they form a tight five-block family $S$, since each arm has to add exactly $\ell$ fresh points. This holds for every pair of arms. They make an angle and if all three arms occur their angles are linked. Draw **one arrow per decoration** from $K$ to the component of this arm angle. The target does not depend on the pair of arms used. The arm angle cannot be in $K$, since growth of $K$ starting there would restrict to a growth of $S$ and no block of $T$ meets the arms in $t$ points.

## 2. Forest lemma in a sparse family

In any finite sparse family the undirected graph of these arrows is a forest without parallel edges. In fact one may first identify vertices with identical closures.

Two tight families sharing at least two blocks have tight union and intersection, with the exact point identity
$$
               V(D)\cap V(E)=V(D\cap E).                              \tag{1}
$$
This follows by counting the two spans and applying sparsity to both the block intersection and the union. For an arrow $K\to J$, write $A$ for the closure of $K$. The closure of $J$ is contained in $A$, strictly by restricting any proposed growth in the opposite direction to $S$.

**Separation.** Let $I\subseteq A$ be tight, contain both chosen arms, and not contain the whole of $T$. Then $I$ contains none of its blocks. Indeed $I\cap S$ is tight, whereas one or two of the triangle blocks over the arms add respectively $\ell+1$ or $2\ell+1$ points. By (1),
$$
               V(I)\cap V(T)=Q\cup\{a_1,a_2,a_3\}.                    \tag{2}
$$
Thus no block of $T$ is eligible for insertion. Closing $I$ stays in $A$, and every intermediate family is tight, so this exclusion continues to hold. The closure of $I$ contains no triangle generating $A$, since any such triangle would generate $T$ as well.

Suppose $I$ also contains a pair of arms for another decoration generating $A$ through its triangle $T'$, with $T'\not\subseteq I$. If $T=T'$, (2) forces identical leaves. Otherwise $I\cup T$ and $I\cup T'$ are tight by (1) applied with the corresponding five blocks. Their intersection is tight, so $T,T'$ have no block in common, again by the cost of one or two triangle blocks over $I$. Now (1) gives
$$
                 V(I\cup T)\cap V(I\cup T')=V(I).
$$
In particular each block of $T'$ meets $V(I\cup T)$ in just $t-1$ points by (2) for $T'$. But $I\cup T\cup T'$ is tight. Restrict a growth of $A$ from an angle of $T$ to this tight union. The first block from $T'$ cannot be inserted. This contradiction proves separation.

**Cycle exclusion.** Identify vertices with identical closures and suppose there is a cycle, allowing two parallel edges. Choose a maximal closure $A$ on a simple cycle. Both incident arrows point outwards, coming from distinct decorations since each triangle determines its component. List the remaining closures on the path as $B_1,\ldots,B_q$, with $q=1$ allowed. None contains $A$. Consecutive ones are nested in one direction or the other. Thus $V_i'=B_1\cup\cdots\cup B_i$ is tight by (1), and $I_i=A\cap V_i'$ is tight since it contains the initial pair of arms.

No $I_i$ contains a triangle generating $A$. This is true at $i=1$ by closedness. If true at $i$, the closure of $I_i$ contains no such triangle by separation. Neither does $B_{i+1}$. In the union of two closed families any triangle lies in one of them, since two blocks suffice to insert the third. This proves the assertion at the next step. Now $I_q$ contradicts separation for the two outgoing decorations. This proves the lemma. A cycle on the original vertices would give a closed trail of distinct edges after identification, also impossible.

## 3. Clusters without global sparsity

Fix $k\ge3$. A witness is a set of $k$ blocks spanning at most $\ell k+t+1$ points. Call a component clean if no member angle belongs to a witness and its closure is tight of size less than $k$. Each clean component is tight by the growth argument. Take as vertices **all** tight components of size below $k$. Draw arrows only from clean components whose member angles have no cover by at most four blocks. Every target occurs among the vertices, since exploration from its arm angle stays in the tight closure of the source. A cluster is a connected class ignoring directions, and $U$ is its union of represented block families.

We claim that $|U|<k$ for every cluster and that at most
$$
                    (2k-5)(k-2)M                                    \tag{3}
$$
clusters fail to have tight sparse union, where $M$ is the total number of host blocks. This is the general version of the argument of [clusters.tex](clusters.tex). We give details since reversing an arrow can introduce many fresh points.

Start at a member angle. Exploring components and following arrows forward uses single insertions with at least $t$ old points. To cross an arrow backwards, start from the two arms and complete the five blocks, then explore the source from the triangle. Skip present blocks throughout. As soon as one of the three triangle blocks is present, each other one sees the core, its selected leaf and a crossing point. These suffice for a single insertion. If none can be inserted, add all three together. The old points on each are then precisely the core and its selected leaf. The fresh points are the three $x_i$, each used twice, and the $3(\ell-1)$ unselected leaves, each used once.

For every family $D$ built by these steps we have
$$
 |V(D)|\le\ell |D|+t+1,\qquad
 |V(D)|-|V(I)|\le \ell(|D|-|I|)\quad (I\subseteq D,\ |I|\ge2).       \tag{4}
$$
For the second inequality consider the first stage containing at least two retained blocks of $I$. If two, use packing. Three newly retained triangle blocks are tight. If one old retained block accompanies two new triangle blocks, it meets their support in at most $t$ points and adds at least $\ell$. For one old block accompanying all three it can see only the core and three selected leaves, and cannot contain them all since it would share a $t$-set with both distinct arms. Again it adds at least $\ell$. These cases start the inequality, since the current total span is at most the first bound of (4). In every later triple step, omitting $d$ blocks loses at most $d(\ell-1)+\binom d2\le d\ell$ fresh points. Single steps also preserve the inequality.

For each $2\le j\le |U|$ one can reach exactly $j$ blocks by such steps, starting at a member angle. Choose a subtree of fewest vertices with union of size at least $j$. For one vertex take an exploration prefix, and for two start at the source, then explore the target. For a larger tree, removing any leaf leaves fewer than $j$ blocks. If a member angle of this leaf is still present, traverse the remaining tree and extend singly from this angle. This includes the case of an arrow into the leaf. Otherwise every leaf is a source and its exclusive blocks cover its angles, so there are at least five exclusive blocks per leaf. Removing two leaves leaves a nonempty tree with union of size at most $j-6$. Traverse it and add both triangles in reverse, adding at most six blocks. Both leaves now have starting angles, so complete singly to size $j$.

Taking $j=k$ if possible would produce a witness by (4) containing an angle of a clean source. Indeed a single vertex is too small, the two-vertex case uses the source, removing one leaf leaves an edge, and the two-leaf procedure includes both source triangles. Hence $|U|<k$. For the full union (4) gives sparsity when tight. Every remaining exception has span at most $\ell |U|+t$, and contains a clean source since a single vertex is tight.

For every exceptional cluster fix one attainable family of each size $j$, designating its starting angle and one endpoint as root. Group by $j$ and by whether the family is the whole union. There are at most $2k-5$ groups. Within a group different clusters designate different angles. A designation is frequent if its root occurs at least $k-1$ times in that group. The number of clusters with any infrequent designation satisfies (3).

If an exception had all its designations frequent, start with its union and at current size $u<k$ take its designated root for $j=\min(|U|,k-u+1)$. Choose another designation in the same group at this root with partner outside the current family, possible since at most $k-2$ partners are already used. Attach that designated family. The size increases without passing $k$. Sharing two or more blocks preserves the bound of $\ell$ times size plus $t$ by (4). With only the root shared and new size below $k$, the attached family must be a whole exceptional union, preserving the same bound since $r=\ell+t$. In the final step one extra point is affordable by (4). This gives a witness through the initial clean source, impossible. This proves (3).

In every tight cluster the forest lemma applies inside $U$. Each vertex remains an entire angle component there, since all its member angles and all their links remain and no new links arise on restriction. Other angles made by blocks of $U$ need not be member angles.

## 4. Error budget

Write $a=\binom{k-1}2$, and let $N_k$ count witnesses. The number of angles outside clean components is at most
$$
                 X=a\left(\binom k2 N_k+(k-2)M/2\right).             \tag{5}
$$
Indeed every angle of a component on at least $k$ blocks starts a witness. Smaller components with a member angle in a witness cost at most $a$ per such angle. Every remaining angle has closure size below $k$. At most $k-2$ angles at each root can have positive-excess closures among these. Otherwise start with one such closure and attach other such closures at the same root using an unused partner until reaching $k$, truncating the last growth when needed. A whole closure sharing just the root preserves the saved point by positive excess. Sharing at least two blocks preserves it by the growth restriction inequality of §1, even after truncation. A final truncated closure sharing only the root costs at most one extra point. This contradicts nonextendibility. Counting both endpoints proves (5).

Keep the clean components in tight clusters, writing $q$ for their number and $W$ for their total number of outgoing decorations from allowed sources. At most
$$
                    X+Y,\qquad Y=a(2k-5)(k-2)M                     \tag{6}
$$
angles have been omitted, as a cluster with fewer than $k$ blocks has at most $a$ member angles. Moreover
$$
                         W\le q+X.                                 \tag{7}
$$
Indeed each tight cluster is a forest on its vertices, and every nonclean vertex accounts for at least one of the angles in (5). This bound includes arrows ending at nonclean vertices. In particular no regularity of targets was assumed.


## 5. A linear error with one deletion per remaining cluster

[PROOF, provisional] This refinement is for growing $k$. It adapts the two-unit case of [triangle charges §6](triangle-charges.md). Put
$$
      X_0=a\binom{k}2N_k+(k-2)M/2,\qquad Y_0=(k-2)M/2 .
$$
The error $X$ in (5) may be reduced to $X_0$. After removing components with a member angle in a witness, **every** angle of each remaining component with positive-excess closure has such a closure, by equality of closures inside a component. Thus the frequency argument bounds the whole remaining cost without a factor $a$.

Discard only clusters whose whole union has excess at least two, at cost at most $Y_0$ member angles. In fact at most $k-2$ such angles can use a fixed root. Otherwise start with the whole union of one of their clusters. It contains a clean source, since a single vertex is tight. While the size is below $k$ choose another of the angles at this root with partner outside the aggregate. Traverse its cluster from that angle. If the entire new union fits, preserve at least two units of excess by (4) for two or more shared blocks, and by the excess of the new union for a single shared root. If it would overshoot, stop on reaching $k$, truncating the last step. The complete prefix before truncation costs at most one extra point over $\ell$ per new block by (4) and the shared root. In a partially retained final triangle step the $d=1,2$ added blocks have at most $d(\ell-1)+(d+1)$ new points, since the core and the selected leaves are present. This holds also when some blocks are already in the aggregate. Thus the two saved units suffice. The witness contradicts cleanness of the initial source.

Each remaining cluster is sparse or becomes sparse after deleting **one block**. Indeed take a traversal of its union as in §3. Every simultaneous step adds exactly $3\ell$ points. At total excess one there is a unique single insertion adding $\ell-1$ points. Delete that block $D$ from the final union. In the proof of (4), for a retained subfamily avoiding $D$, the comparison starts at its first two or more retained blocks with the ordinary sparse lower bound. If $D$ occurs later, its omission loses only $\ell-1$ points at that step, absorbing the whole deficit. If it occurs earlier, subsequent steps already have zero excess increment. In either case every retained subfamily of size at least two is sparse. Here the traversal is fixed before deletion. It need not remain a legal traversal after deletion.

Write $d_K(D)$ for the number of member angles of a cluster vertex $K$ incident with $D$, zero if no deletion occurs or $D$ is absent. In the sparse family the surviving member angles of a vertex form at most
$$
                     1+2sB\,d_K(D),\qquad B=\binom r{t-1},           \tag{8}
$$
components. Indeed the graph of member angles loses $d_K(D)$ vertices and no further edges between surviving vertices. A vertex of this graph has at most $2sB$ links, since each root, outside point and $(t-1)$-face of that root prescribe a $t$-set with at most one owner. A component in the restricted system through a surviving member angle has no other angles than surviving angles of the same original vertex.

Consequently among the clean vertices of the retained clusters one may count any selected outgoing decorations that still have all five blocks **and** both arms represented in the source piece of the triangle. Their total is at most
$$
                  \sum_{K\ {\rm clean}}(1+2sB\,d_K(D))+X_0.          \tag{9}
$$
Apply the sparse forest lemma in each restricted union. The targets are pieces of original target vertices since their angles survive. Nonclean vertices have at most $X_0$ angles altogether. Equation (9) does not assume that all original decorations survive deletion.

