# Maximal tight independent families inside an angle component

[PROOF, provisional, high priority independent review] Uses [request forest](request-forest.md), [old points §§6–7](old-points.md). Here is a replacement for the triangle edges which counts every maximal tight independent subfamily, subject in the host transfer to a short way of returning to the source. It gives an exact partition of the outside pairs inside the support of a tight component.

## 1. Independent subfamilies and closure

Fix a tight angle component $K$ on $m$ blocks with $A$ member angles, in a partial $S(t,r,n)$, $\ell=r-t\ge1$. All arguments in §§1–2 may be carried out in the induced sparse family on the blocks of $K$. Write $\mathcal I(K)$ for the inclusion-maximal tight subfamilies on at least two blocks containing no member angle of $K$. Independence always refers to the member graph. It permits geometric angles of other components.

Every tight subfamily $B$ of $K$ has a generating angle. Restrict any growth order for $K$ to $B$. The first two blocks must form an angle and each remaining insertion sees exactly $t$ old points by equality in the span bound. If $B$ contains a member angle of $K$, it has a spanning component of member angles by nonmerger. This includes the case of two blocks.

If $B$ is tight and independent, its closure inside $K$ stays independent. Indeed each new block sees exactly $t$ old points. A first member angle in such a step would give a spanning component on the extended tight subfamily, of size at least three. By nonmerger this component would have to contain an old member angle, impossible. In particular every $I\in\mathcal I(K)$ is closed inside $K$.

In any sparse ambient family containing the entire component, the closure of an independent tight $B$ also avoids all member angles of $K$. To see this take successive growth prefixes starting from $B$. Each prefix meets $K$ in a tight family by the tight intersection identity since they share $B$. The intersections therefore remain independent by the very same one-block argument. Their point intersection is always exactly the support of their block intersection. For maximal $I$ the closure intersects $K$ exactly in $I$.

Two distinct $I,J\in\mathcal I(K)$ share at most one block. When they share a block $E$, their supports meet exactly in $E$. Otherwise their union is tight by [request forest §2](request-forest.md). It contains no link of two member angles of $K$ since any two blocks of a link insert the third and the two families are closed inside $K$. The union has at least three blocks, so a member angle there would imply a link by nonmerger. This contradicts maximality.

## 2. A partition and a finite local test

At each $E\in K$, the points of $V(K)\setminus E$ partition as follows.

1. The member projection of size $\ell d_E+1$, where $d_E$ is the member degree.
2. The disjoint sets $V(I)\setminus E$ for $I\in\mathcal I(K)$ containing $E$, each of size $\ell(|I|-1)+1$.
3. All requests at $E$ in the sense of [request forest §1](request-forest.md), without a short cutoff.

Indeed a member neighbour using a point of the second kind would be insertible into $I$, which is closed and independent. Every geometric neighbour outside the member angles gives a tight independent pair and hence is covered by the second kind. The remaining exclusions in the request definition are exactly those of the second kind. Thus, writing $R_\infty$ for the unrestricted count,
$$
 R_\infty+\sum_{I\in\mathcal I(K)}|I|\big(\ell(|I|-1)+1\big)
                          =\ell\big(m(m-1)-2A\big).                  \tag{1}
$$
In particular at $\ell=1$ the independent families cost squares of their sizes. Every nonmember geometric angle within $K$ belongs to a unique maximal tight independent family.

Here is a useful way of testing a proposed request from a short tight subfamily $S\subseteq K$ through a member angle at $E$, using $z\notin E$. Assume geometric absence in the whole component. Then it suffices to check independent tight subfamilies **inside $S$** through $E,z$. Indeed if $I\in\mathcal I(K)$ accounts for $E,z$, either $I\cap S$ has at least two blocks and the intersection identity applies, or $I$ meets $S$ only in $E$ and their supports intersect exactly in $E,z$. In the latter case the union is tight. Restrict an exploration from the indicated member angle, starting with $S$ and growing the rest of $K$, to $S\cup I$. The first additional block would need $t$ points in $E,z$, contrary to geometric absence and packing. In particular the independent-subset exclusion is automatic on three-block short witnesses once all geometric neighbours have been screened.

## 3. The forest

In a finite sparse family keep the external requests and auxiliary vertices of [request forest §1](request-forest.md). In place of the triangle edges, one may select **one directed edge per $I\in\mathcal I(K)$** from $K$ to the component $J_I$ of a generating angle of $I$. All generating angles of $I$ give the same component by uniqueness of the generator. The target closure contains $I$ and intersects $K$ exactly in $I$ by §1, so it is strictly below the source closure. Distinct maximal families give distinct targets.

This graph is again a forest. Take a maximal source closure on a proposed cycle as in [request forest §3](request-forest.md). The path of other closures has tight prefix unions $D_i$. If an incident edge at the maximal source is external, start with that edge. Exactly the same proof excludes a member angle from $D_i$, so $D_q$ meets $K$ in just the one block $E$. It cannot include an internal target since this would supply at least two blocks of $K$.

If both edges are internal, let $I$ be the first selected family. The path unions all contain $I$. The initial closure $D_1$ has no member angle of $K$. Inductively, if $D_i$ has none, its closure has none since each successive intersection with $K$ is tight through $I$ and independence persists as in §1. The next closure also contains no such angle by maximality on the cycle. Their union has no link of two member angles, since two blocks of a link insert the third. Consequently $D_{i+1}\cap K$, which is tight through $I$, cannot have a member angle. At size two it is $I$, and at larger sizes a member angle forces a link. Thus $D_q\cap K$ is tight independent and contains both maximal families. They must be equal, a contradiction.

This recovers the triangle count. Any selected pair of arms is a tight independent pair. Two distinct decorations cannot have both pairs of arms in the same maximal $I$, by [triangle separation](closure-forest.md) applied to that tight $I$, which contains neither generating triangle. If there are three arms, their family is tight independent, so the choice of two is immaterial. The internal count can replace the triangle count. Adding both without a distinctness test would count the same arrow twice.

## 4. Host transfer

Keep the clean sources, external requests and witnesses from [request forest §4](request-forest.md). An internal edge at $I$ is allowed when there is a tight $S\subseteq K$ with some member angle and
$$
             |S\cap I|\ge2,\qquad
             b=|S\setminus I|,\qquad \tau(K)\ge 2b-1,                \tag{2}
$$
where $\tau(K)$ is the member graph vertex cover number. In particular a pair of arms with its triangle fits at $\tau(K)\ge5$. Since $I$ is closed inside $K$, $b\ge2$ by tight intersection and packing.

For this version take as vertices **all components whose closures are tight of size less than $k$**. Every target occurs among these vertices since its closure lies in the tight source closure. In the cluster traversal use the whole closure of each vertex as its block family. This changes neither the vertex cover test on the represented family nor the member-angle count. In the reverse direction from an internal target, its closure already supplies the whole of $I$. Add the missing part of $S$ simultaneously, at most $b$ blocks, then finish the source singly from its indicated member angle. The proof of the hereditary comparison (7) of request forest applies verbatim with at least two blocks already present in $S$, so its one-block case using $E,z$ is unnecessary here. In particular the first retained old block $F$ can be tested using sparsity of $S\cup\{F\}$ by the clean closure argument there. The forward direction between comparable closures costs no extra blocks after the source closure is built.

In the minimal tree argument for exact sizes, removing a leaf which cannot be entered singly still leaves at least $\tau(K)$ exclusive blocks, since no member angle is present. The two-leaf comparison now uses (2) or the corresponding external cutoff. For a tree of two vertices with an internal edge the single source closure already covers the target closure. In the unused-pair case, starting at short subfamilies and then finishing both closures works as before. The exceptional count still uses distinct starting member angles for different clusters. Inside each remaining sparse union the entire closures are present, including all generating angles and chosen suppliers, and the graph above applies. Hence (5)–(9) of request forest hold with $H$ counting these internal selections.

A useful sufficient test for (2) is a tight short family $S_0$ on $l$ blocks with a member angle at $E$, using a nonprojected point $z\notin E$, when $(E,z)$ is covered by $I$ in §2. If $|I\cap S_0|\ge2$ take $S=S_0$. Otherwise a first new block of $I$ in the restricted order on $S_0\cup I$ uses $t$ points of $E,z$ as in §2. Add just this block to $S_0$ for $S$. In both cases $b\le l-1$. Thus the ordinary external cutoff $\tau(K)\ge2l-3$ pays for the **one** internal edge of $I$ whenever this test occurs, however many such proposed requests it blocks.

No unconditional six-colour bound for arbitrary $k$ follows here. The remaining question is a lower bound for the number of short external requests plus the number of distinct qualifying maximal families.

## 5. Checks

[Direct test](check_request_forest.py), seed 1503, reconstructs all ambient components using their actual projected pairs. It enumerates tight subfamilies inside each, computes all angle closures, checks distinct generators at the component level, recovers the maximal families and their generator components, and runs a single disjoint-set cycle test on all internal edges, supplied requests and auxiliary incidences. In 315 sparse hosts it saw 1,984 components, 645 internal selections with 52 of size greater than two, 421 supplied requests, 15,183 unused incidences including 30 repetitions, and 43,221 tight supports with member angles for the local independence check. The planted cases include three requests for one unused pair, a common supplier and three arms. This checks concrete sparse families, without formally certifying the exceptional-cluster transfer.

The [rooted cutoff and small tests](request-forest.md) and [growth recurrence](finite-forest.md) use the same partition.
