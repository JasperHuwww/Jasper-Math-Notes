# A common forest for external requests, repeated unused pairs and triangle decorations

[PROOF, provisional, high priority independent review] Uses [closure forest](closure-forest.md), [old points §§6–7](old-points.md) and [clean flags](clean-flags.md). The sparse lemma has **no size cutoff**. The host transfer uses a short witness relative to the vertex cover number of the individual source. No bounded overlap assumption on different claimants is made.

## 1. Sparse statement

Use a partial $S(t,r,n)$ with $r>t\ge2$ and $\ell=r-t$. An angle is a pair of blocks meeting in $t-1$ points. Link two angles with a common block when their other ends share a point off the common block. A component refers to this graph on angles. Also view its member angles as the edges of a graph on its represented blocks. Write $K$ for a component or its represented family, as appropriate. For a family $D$ write $V(D)$ for its points. It is tight if $|D|\ge2$ and $|V(D)|=\ell |D|+t+1$, sparse if every subfamily of size at least two satisfies the corresponding lower bound. Closure of an angle allows all insertions meeting the current support in at least $t$ points.

In a finite sparse family include the following edges on the components.

* Any selection of triangle decorations of [closure forest §1](closure-forest.md), one directed edge per selected decoration from the triangle component to the arm component.
* A component $K$ can select any collection of distinct requests $(E,z)$ with $E\in K$, $z\in V(K)\setminus E$. No block of $K$ meeting $E$ in $t-1$ points may contain $z$. Every tight subfamily of $K$ containing $E$ and using $z$ must contain a member angle of $K$. If an ambient block meets $E$ in $t-1$ points and uses $z$, draw an edge from $K$ to the component of that angle. All choices of this angle are linked at $E$.
* For each requested pair without such a block, add one auxiliary vertex for the pair and join each requester to it. One may omit degree-one auxiliary vertices with their edges.

**Lemma.** This undirected multigraph is a forest. In particular with $H$ decorations, $R$ requests, $p$ distinct requested pairs unused in the ambient family and $q$ angle components, one has
$$
                           H+R-p\le q-c,                              \tag{1}
$$
where $c$ is the number of connected classes on the real vertices, allowing connections through auxiliary vertices. Any isolated real vertices can be left out of both $q$ and $c$. The left side counts one per request with a supplier, and multiplicity minus one at each unused pair.

## 2. Two preliminaries

A growth from an angle in a sparse family is tight, with exactly $t$ old points at each insertion. Any two tight families sharing at least two blocks have tight union and intersection, with the point identity
$$
                        V(B)\cap V(D)=V(B\cap D).                    \tag{2}
$$
This follows by counting spans. Two tight families sharing only $E$ in blocks but also sharing a point $z$ off it in support have tight union and exact support intersection $E\cup\{z\}$. Every component is tight by exploration. Its closure $C_K$ is the closure of any of its angles.

**Unique generator.** Distinct components have distinct closures. In fact in a tight family generated from an angle by single insertions, all generating angles are linked by paths within that family. Induct on size, starting with a pair. Remove the last block $D$ of one such growth. It has at least $\ell$ private points. Any generating angle avoiding $D$ still generates the remainder, since these private points cannot assist another insertion and all other points of $D$ already belong to the remainder. For precision, in a growth from this angle, when $D$ is inserted it must see its full complement of $t$ nonprivate points, so deleting this step preserves the growth. For a generating angle $D,E$ and size bigger than two, its next block $F$ must see $t-1$ points of $E$ and the one possible nonprivate point of $D$ outside $E$. Hence $E,F$ is linked to $E,D$ and also generates the family since it can insert $D$. Apply induction to the remainder. Applying this to a common closure proves uniqueness.

**Separation at a request.** Fix a selected $(E,z)$ from $K$. Let $B$ be any tight family containing $E$ and using $z$, without any member angle of $K$. Then
$$
                      B\cap K=\{E\},\qquad
                      V(B)\cap V(K)=E\cup\{z\}.                       \tag{3}
$$
Otherwise (2) forces a tight common family through $E,z$ containing a member angle. Moreover closing $B$ preserves (3). A first additional block of $K$ would require $t$ points in $E\cup\{z\}$, excluded by packing and geometric absence. Each insertion stays tight, so no additional support intersection is possible either.

If a supplier exists, $C_J\subseteq C_K$ for its component $J$, since the supplier sees $t$ points of $E\cup\{z\}$. The supplying pair of blocks itself satisfies (3) and contains no member angle of $K$, since the second block cannot be in $K$. Its closure still satisfies (3), proving strict inclusion. For triangle edges strict inclusion is [closure forest §2](closure-forest.md).

## 3. Excluding a mixed cycle

Suppose there is a simple cycle, allowing parallel edges. Among its real vertices choose $K$ with inclusion-maximal closure $A=C_K$. Every incident edge of the cycle at $K$ points outwards, including edges to auxiliary vertices. There is at least one other real vertex since no source requests the same pair twice. Orient the traversal of the cycle so that an external request comes first if either incident edge is such a request.

Write $B_1,\ldots,B_q$ for the closures of the other real vertices in path order, with $q=1$ possible. None contains $A$ by maximality and uniqueness. Consecutive closures are nested in one direction or share a root and a further support point at an auxiliary vertex. Thus every prefix union $D_i=B_1\cup\cdots\cup B_i$ is tight by (2) and the one-block version. Each $B_i$ is closed and contains no member angle of $K$.

If the first incidence is a request $(E,z)$, every $D_i$ contains $E$ and uses $z$. We claim that no $D_i$ contains a member angle of $K$. This is true at $i=1$. Given the claim at $i$, the closure of $D_i$ still contains no such angle by (3). The union of that closure and $B_{i+1}$ contains no **link of two member angles** of $K$. Indeed, among the three blocks of a link any two insert the third. For the two outer blocks, their $(t-1)$-faces in the root must be different since they have a common point outside the root and packing holds. For a root and one outer block, use the common outside point. Some closed side contains two of the three blocks, hence all three, which is impossible.

If $D_{i+1}$ contained a member angle, its intersection with $K$ would be tight and use $z$ by (2). This intersection cannot have size two, since it contains $E$ and a two-block tight family through $E,z$ violates geometric absence. By [old points §6](old-points.md) its internal member angle belongs to a spanning component there. On at least three blocks this gives a link of two member angles, already excluded. This proves the claim. Finally (3) at $D_q$ precludes a different request at the end of the path, and also a pair of arms since both arms belong to $K$.

If both incident edges at $K$ are triangle decorations, apply the separation and cycle proof of [closure forest §2](closure-forest.md) with $I_i=A\cap D_i$. The initial pair of arms guarantees (2) at every step. Explicitly, $I_1$ cannot contain any triangle generating $A$. If $I_i$ has no such triangle, its closure has none by triangle separation at the initial arms. Nor does $B_{i+1}$. A triangle in $I_{i+1}$ is in $I_i\cup B_{i+1}$, and two of its blocks insert the third, so it cannot generate $A$. At the end $I_q$ contains both pairs of arms and neither generating triangle, contradicting separation for the distinct decorations. This case only needs the tight prefix unions, so passing through auxiliary vertices is harmless. This proves (1).

## 4. Host transfer with a variable cutoff

Fix $k\ge3$. A witness has $k$ blocks spanning at most $\ell k+t+1$ points. Let $M$ count host blocks and $N_k$ count unordered witnesses. An angle component is clean if none of its member angles belongs to a witness and its closure is tight on fewer than $k$ blocks. On the represented blocks of $K$ let $\tau(K)$ be the minimum size of a vertex cover for the member angles.

Include every tight component on fewer than $k$ blocks as a real vertex. Select edges as in §1, only from clean sources, with the following additional tests.

* For a triangle decoration require $\tau(K)\ge5$.
* For an external request require a tight $S\subseteq K$ through a member angle at $E$ and using $z$, with
$$
                         \tau(K)\ge 2|S|-3 .                          \tag{4}
$$
  In particular one may select all clean requests with short limit $\lfloor(\tau(K)+3)/2\rfloor$. Use the actual host to classify used and unused pairs.

All suppliers are vertices, since each supplying angle belongs to the source closure and exploration stays there. Take clusters to be the connected classes, replacing auxiliary stars temporarily by cliques on their real vertices, retaining the shared pair as a label on each such adjacency. Write $U$ for the union of the represented families in one cluster. Then $|U|<k$ for every cluster. With
$$
 a=\binom{k-1}2,\qquad
 X=a\binom{k}2N_k+(k-2)M/2,\qquad Y=a(2k-5)(k-2)M,                 \tag{5}
$$
there are at most $X$ nonclean member angles in the entire host, and clusters without tight sparse union cost at most $Y$ further angles. On all remaining clusters together, writing $q$ for the number of retained clean components and $p$ for the number of distinct requested unused pairs, we obtain
$$
                             H+R-p\le q+X .                          \tag{6}
$$
In (6) count only the selected decorations and requests of retained clean components. The same selection rule can be used at every fixed $k$.

### Traversal and its hereditary bound

Start at a member angle, explore the first component and traverse a tree in the cluster. Follow triangle edges as in [closure forest §3](closure-forest.md), with the simultaneous addition of three triangle blocks if needed in reverse. To reach a supplier from a requester, first insert a supplying block at $E,z$ if necessary, then explore from the supplying angle. For the other direction, or from one requester to another through a shared unused pair, we already have $E$ and $z$ in support, with $E$ present as a block. Add all missing blocks of the new source's $S$ in one step and explore that source singly from its indicated member angle. Skip present blocks throughout.

For every family $D$ built at step boundaries, including the end of traversal,
$$
 |V(D)|\le\ell |D|+t+1,\qquad
 |V(D)|-|V(I)|\le\ell(|D|-|I|)\quad(I\subseteq D,\ |I|\ge2).          \tag{7}
$$
The single steps and the simultaneous triangle step obey these inequalities by [closure forest §3](closure-forest.md). Here is a check for the new step from $D_0$ to $D_0\cup S$.

Whenever $S_0$ consists of its previously present blocks and any subset of the new blocks, the points of $S$ outside $V(D_0)\cup V(S_0)$ number at most $\ell(|S|-|S_0|)$. For $|S_0|\ge2$ use sparsity of $S$ and its tight span. For $S_0=\{E\}$ use the extra point $z$ already in $V(D_0)$. Taking no new blocks in $S_0$ proves the first inequality of (7). With at least two previously retained blocks in $I$, take precisely the newly retained blocks in $S_0$ in addition to those previously present. This bounds the further loss of points in the second inequality by $\ell$ per new omission.

At the first stage with at least two retained blocks we need their span to be at least $\ell|I|+t+1$. If they are all new, use sparsity of $S$. For a single previously retained block $F$, the family $S\cup\{F\}$ is sparse. Indeed if $F$ meets $V(S)$ in at least $t$ points it belongs to the clean source closure, which is sparse. Otherwise it adds at least $\ell+1$ points to any subfamily of $S$, and pairs satisfy the bound by packing. This proves the required lower bound also when $F$ comes from a different branch of the traversal. The first inequality of (7) now starts the second one.

### Exact sizes

For each $2\le j\le|U|$ choose a tree of fewest real vertices with union of size at least $j$. For one vertex take an exploration prefix. For two joined by a directed edge start at the source and proceed singly. For two sharing an unused pair, let $l_i=|S_i|$. Each component has size at least $2l_i-2$ by (4), since its vertex cover has size at most its number of vertices minus one. Both sizes are below $j$ by minimality. Thus
$$
                         l_1+l_2-1\le j.
$$
Build the first short family singly from its indicated angle by restricting an exploration of that source to the tight short family. Cross to the second short family by the simultaneous step, then finish singly to size $j$.

For a larger tree, removing any leaf leaves a union of size below $j$. If the removed leaf can then be entered singly, traverse the remainder and extend singly until $j$ is reached. This applies to every forward step, and whenever a member angle of the removed leaf is already present. Otherwise each leaf is entered in reverse or through an unused pair. Its exclusive blocks cover all its member angles. Associate cost $b=3$ to a reverse triangle and $b=|S|-1$ to a reverse request. The number of exclusive blocks is at least $2b-1$ by the selection rules. Remove two leaves with costs $b_1,b_2$. The remaining nonempty tree has union size at most
$$
           j-1-\max(2b_1-1,2b_2-1)\le j-b_1-b_2.
$$
Indeed, remove either leaf first, and then the exclusive blocks of the other are still lost on its removal. Traverse the remainder, start both leaves by adding at most $b_1+b_2$ blocks, and complete singly to $j$ from the indicated angles. For a reverse triangle the three blocks may be added singly when possible, following the rule for triangle steps. This proves exact attainment with (7). At $j=k$ the construction contains a clean source angle. One vertex is too small, either two-vertex procedure includes a source, removing one leaf leaves an edge, and starting both leaves includes their source angles. This contradicts cleanness, proving $|U|<k$.

### Exceptional clusters

If the whole union is tight it is sparse by (7). Otherwise it saves at least one point and contains a clean source. The designation proof of [closure forest §3](closure-forest.md) now applies. For each exceptional cluster and each $2\le j\le|U|$ designate a family of that size built as above, with its starting member angle and an endpoint as root. Group by $j$ and whether the family is the whole union. At most $2k-5$ groups arise. Within each group different clusters give different angles. A designation is frequent if its root occurs at least $k-1$ times in that group.

An exception with every designation frequent starts a forbidden growth from its whole union. At current size $u<k$ use its designation at $j=\min(|U|,k-u+1)$, with $U$ still the starting union. Choose another designation in the same group at this root with the other endpoint absent. Its family increases the size without passing $k$. With two or more common blocks use (7) to preserve the saved point. With one common block and new size below $k$ the attached family must be a whole exception, so again the saving persists. The final addition can spend the saved point. This contradiction bounds the number of exceptions by $(2k-5)(k-2)M$ and their angle cost by $Y$. The bound $X$ is [closure forest §5](closure-forest.md).

Inside each remaining union the selected components remain entire components and the selected edges retain their endpoints. In particular every requested used pair has a supplier there and each unused pair stays unused. Apply §1 to the participating vertices only. All claimants of one unused pair are in one cluster. At most $X$ nonclean vertices occur, proving (6).

## 5. A local sufficient inequality

Let $0\le\theta\le1$. For any assignment of selections as in §4 and any rate $\rho\ge0$, suppose that on each retained clean component
$$
             2A_K\le \rho\big(2\ell A_K+m_K+
                              \theta(H_K+R_K-1)\big).                \tag{8}
$$
Here $m_K$ counts blocks, $A_K$ member angles, $H_K$ outgoing decorations and $R_K$ selected requests. Summing the parenthesis costs at most $(n-r)M+\theta X$ by (6), since the $2\ell A_K+m_K$ used pairs are disjoint by [old points §7](old-points.md) and the $p$ unused pairs are disjoint from them. Therefore, for $d=M\binom rt/\binom nt$ and $B=\binom r{t-1}$, the ordered-angle lower bound by Cauchy gives
$$
  M\left(B\left(\frac{(n-t+1)d}{\ell+1}-1\right)-\rho(n-r)\right)
             \le (2+\rho\theta)X+2Y .                               \tag{9}
$$
The rate in (8) is for ordered angles per outside pair, not the coverage $d$.

For $(t,r)=(4,5)$ take $\rho=204/245$ and $\theta=3/4$. The local target is
$$
               82A_K\le204m_K+153(H_K+R_K-1).                       \tag{10}
$$
All components of size at most six pass even with no selections, using $A_K\le13$ at six by [fourteen blocks §3](fourteen-five.md). At seven the exceptional 18-angle component has vertex cover five and six four-block requests. All seven-block types with $A_K\le15$ pass trivially. Larger components and the other seven-block cases need a local argument. The forest by itself does not prove (10).

## 6. Rooted covers and the small cases

The unrestricted assertion (10) with the unrooted cover cutoff is **false** even if the triangle count is replaced by the more generous [internal count](independent-forest.md). Here is a correction to the cutoff and a check of the first sizes.

In (4) one may replace $\tau(K)$ by $\tau_E(K)$, the least size of a vertex cover **avoiding** the requested root $E$. In the two-vertex case $\tau_E(K)\le m-1$ still holds. In the case of two leaves, a request leaf approached in reverse has $E$ already represented in its parent, so its exclusive blocks form a cover avoiding $E$ whenever there is no member angle in the remainder. Thus the same two-leaf comparison works with this larger number, separately for each incidence. The same proof works with the whole closures of [independent forest §4](independent-forest.md). For an internal edge there one may likewise require the cover to avoid the whole of the specified $I$, which is already present at the target. An avoiding cover exists by independence. Only the external change is used in the computation below.

[Small search](check_forest_five.py) and [full log](forest-five-small.txt) check (10) for $7\le m\le10$ with the internal count. Discard automatically passing $82A\le204m-153$. The other cases have maximum degree $D\ge5$ since $41\cdot4m\le204m-153$ for $m\ge7$. Use the generation and canonicalization of [eleven blocks §§4–5](eleven-five.md), with all $5\le D<m$. At a prefix of $q$ blocks with $s=m-q$ still to come put $g=\sum_i\min(s,D-d_i)$. A necessary test is
$$
             41(2A_q+\min(2g+s(s-1),g+sD))>204m-153,
$$
by counting new pairs and summing new degrees. At every terminal family recompute the angle component directly. Enumerate all subsets for their span, independence and the vertex cover by complement. For each maximal tight independent $I$ check the return test of independent forest (2) against every tight subfamily with member angles. Compute all short requests using the global independent exclusion and check the partition (1) there.

The 14 branches retained 22, 309, 32,828 and 697,347 terminal keys respectively, 730,506 in total. These are counts of retained keys, with no assertion of a unique representative of each unlabelled type. Two keys failed the unrooted test. Each block below is its bit mask starting at point zero.
~~~
31 103 171 307 587 1107 2183
31 103 171 307 587 1107 2183 5127
~~~
They have $(m,A,\tau)=(7,16,4),(8,19,4)$, and each has $R=H=0$ at the old cutoff. In the second one there is a maximal independent pair on blocks 6 and 7, but it does not pass the internal return test. The first has no such pair. The old slacks are $-37,-79$. The earlier hand observation in §5 for $A=18$ only concerns that exceptional case.

[Direct check](check_rooted_cover.py) uses the member graph and subsets independently on these masks. With blocks numbered from zero the requests $(2,10),(5,7)$ qualify at the rooted cutoff in each example. Their roots have avoiding cover sizes five at seven, six at eight. The new slacks are $269,227$. The first diagnostic attempted to exclude every nonmember geometric angle in the second example. It failed because of the pair on blocks 6 and 7. The corrected check explicitly computes the maximal families and tests their admissibility. Since enlarging the cutoff preserves the successful tests, (10) holds through size ten with this correction, subject to the computational input. This calculation does not use any of the donor price computations at sizes eighteen or nineteen.

See [finite reduction](finite-forest.md) for a bound covering sufficiently large sizes at any prescribed coefficient above two. The intervening sizes for (10) remain unresolved.
