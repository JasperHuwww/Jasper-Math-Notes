# Two abundant tip pairs at one actual entry

[PROOF conditional on graph triangle removal, provisional hand proof] Let $T\subseteq X\times Y\times Z$ be partial Latin, with part sizes $n$ after padding. Use its pair graphs $F,G,H$ on $XY,XZ,YZ$. We allow arbitrary marks on a larger table by taking $T$ to consist of just the marked entries. A loose triangle has three distinct entries, pairwise intersecting at three different points. Its tips are their three points used once.

## 1. A statement at every fixed positive density

Write $m(i,b,c)$ for the number of loose triangles with tips $i,b,c$, in part order. Write
$$
      L(i,b)=\sum_c m(i,b,c),\qquad R(i,c)=\sum_b m(i,b,c).
$$
Both are at most $n$. For example at $i,c$ the representations are
$$
        (i,j,t),\quad (r,b,t),\quad (r,j,c),                          \tag{1}
$$
where $j$ determines $t,r,b$ uniquely. We always require the six points distinct within their respective parts.

For each $\delta>0$ there is $\eta>0$ such that $|T|\ge\delta n^2$ and $n$ sufficiently large imply
$$
  \#\{(i,b,c): H(b,c)=1,\ L(i,b),R(i,c)\ge\eta n\}
                              \ \ge\ \eta n^3 .                     \tag{2}
$$
The entry over $b,c$ can be required to have first coordinate different from $i$. With $o(n^3)$ four-entry configurations on at most seven points, we may in addition require **both** $F(i,b)=G(i,c)=0$. These conditions on absences can even be imposed in a larger partial Latin table with the same small-count hypothesis.

For any $\epsilon>0$, all but at most $\epsilon n^2$ entries $(x,b,c)$ have $\gg_\epsilon n$ distinct replacements $i$ satisfying the tip conditions, and simultaneously the two rotated versions with the appropriate replacement variables. The implicit constants need not be effective for computation. The triangles are taken in $T$.

## 2. Restricting to one letter

We use the usual triangle-removal consequence, as in [marked octahedra §1](marked-octahedra.md). A partial Latin table of density at least $\delta$ gives $\delta n^2$ edge-disjoint triangles in its shadow, hence $\gg_\delta n^3$ shadow triangles. Removing actual entries costs at most $n^2$. The remaining pair owners give loose triangles, each with a unique triple of meeting points. Thus $\sum m\ge c n^3$ with $c=c(\delta)>0$.

For each $c_0\in Z$ put $I_{c_0}=\{i:R(i,c_0)\ge cn/2\}$ and $Y_{c_0}=\{j:H(j,c_0)=1\}$. In (1), the first entry belongs to
$$
               T_{c_0}=T\cap(I_{c_0}\times Y_{c_0}\times Z)
$$
whenever the key $i,c_0$ survives the cutoff. Given $c_0$ the first entry determines the triangle. Thus
$$
                  \sum_{c_0}|T_{c_0}|\ge c n^3/2 .
$$
For $\gg_\delta n$ choices of $c_0$ the subtable has size at least $cn^2/4$. Apply triangle removal **again**, inside each such subtable. For $\gg_\delta n^2$ pairs $i,b$ there are $\gg_\delta n$ triangles there with those tips, by the pair bound. Necessarily $b\in Y_{c_0}$ and $i\in I_{c_0}$. These are exactly the three tests of (2) with $c=c_0$. No independence between the two triangles was needed. In the threshold on $L$ one may even count only triangles inside $T_{c_0}$.

The wrong first coordinate $i=x$ costs at most $n^2$ triples. If a tip pair of a triangle in $T$ is covered in the larger table, its owner gives a fourth entry on at most seven points, with at most a constant number of charges per unordered set. Thus the number of covered pairs with at least $\eta n$ such triangles is $o(n^2)$, proving the absence claims. Finally, if a set of $\epsilon n^2/3$ bad anchors existed on one axis, use it as the entire marked table in (2), and take the claimed per-anchor constant smaller than the resulting $\eta$. All the pairs and triangles found remain available in the original table. Union bound over the three choices.

This last argument allows any fixed number of rounds of deleting deficient anchors, keeping the previous level as the pool of witnesses for the next. Allocate $\epsilon$ among the rounds. It does not show that every auxiliary entry can be required to survive in the last level.

## 3. More than one prescribed letter

For any fixed $k$, choose $c_1,\ldots,c_k$ independently and intersect the corresponding $T_{c_j}$. Its expected size is at least $(c/2)^k n^2$ by Jensen over the $n^2$ possible first two coordinates, taking zero on nonentries. Repetition of the $c_j$ has probability $O_k(1/n)$. Thus for a positive fraction of the lists one gets $\gg_{\delta,k}n^2$ pairs $i,b$ with $\gg_{\delta,k} n$ triangles in the **common** intersection, with $R(i,c_j)\ge cn/2$ and $H(b,c_j)=1$ for every $j$.

One can also take a fixed complete tripartite grid in the relation (2). For each part duplicate that variable the desired number of times, using independent uniform copies and Jensen with all other variables fixed, then move to the next part. The density stays bounded below in terms of the side lengths and $\delta$. Collisions cost $O(1/n)$. This latter assertion only uses the three tests in (2), without the extra intersection requirement.

## 4. Why these are not witnesses

An absent pair certified by many triangle tips still has no owner. In (2) the two pairs share the replacement letter $i$, and the third pair is occupied by a different entry. In the sparse-count case we retain a family with only one owner at $(i,b,c)$. The next application uses the two triangles to build a [binary certificate](tip-seven.md) at a different triple.
