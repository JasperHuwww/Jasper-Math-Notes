# Red angles cannot almost always close with one blue edge

[PROOF, local draft, unrefereed] This is a local obstruction to concentrating the preimages in [reverse words §4](reverse-words.md). It works at arbitrary positive density. It uses no density Hales–Jewett theorem, group model or spectral hypothesis.

## 1. Statement

Let $R\cup B\subset X\times Y\times Z$ be a partial Latin square with disjoint red and blue edge sets. All parts have size $n$. An angle is an unordered pair of different red edges meeting in one vertex. Call it good if it belongs to an intercalate of the partial square with exactly three red edges. An intercalate consists of
$$
 (x,y,z),\quad (x,y',z'),\quad (x',y,z'),\quad (x',y',z)
$$
with distinct choices in each part. An angle can belong to at most one such intercalate, even without the colour restriction.

**Theorem.** For every fixed $\alpha>0$ there is $c(\alpha)>0$ such that if $|R|\ge\alpha n^2$ then at least $c(\alpha)n^3$ red angles are not good, for all sufficiently large $n$.

In particular if $R$ has $o(n^3)$ configurations on at most seven vertices then **in any partial Latin extension of $R$** at least $\Omega_\alpha(n^3)$ red angles either belong to no intercalate or belong to one with only two red edges. All-red intercalates can account for only $o(n^3)$ angles under this extra hypothesis. The theorem does not require the extension to have any minimum density outside $R$.

## 2. A random blue root with many red completions

Suppose along a sequence that only $o(n^3)$ angles are bad. There are $\Omega_\alpha(n^3)$ angles by convexity, hence that many three-red intercalates, each accounting for three good angles. Group these by their unique blue edge $(x_0,y_0,z_0)$. A group has at most $n$ members, since each member is recovered from any one of its three other vertices. For a sufficiently small fixed $\epsilon>0$ there are at least $\epsilon n^2$ blue roots with at least $\epsilon n$ members.

Sample uniformly among these roots. Conditional on it draw $m$ independent uniform members of the group, with $m$ a large fixed constant. Write their other vertices as $(x_i,y_i,z_i)$ for $1\le i\le m$. We have the three red edges
$$
 (x_0,y_i,z_i),\quad (x_i,y_0,z_i),\quad (x_i,y_i,z_0).
 \tag{1}
$$
With probability $1-o(1)$ indices give distinct vertices in each part and every angle between two of (1) at a root vertex is good. Indeed each such prescribed angle has probability at most $(\epsilon n)^{-3}$, using the root vertex and the two independent choices given the root. Here and below a fixed vertex of the random root has mass at most $1/(\epsilon n)$ and a fixed pair in different parts has mass at most $1/(\epsilon n^2)$.

Consequently for every $i\ne j$ the red pair at $z_0$ gives a new label $z_{ij}=z_{ji}$ such that
$$
 (x_i,y_j,z_{ij}),\qquad (x_j,y_i,z_{ij})
 \tag{2}
$$
are present with opposite colours. The same holds for $x_{ij},y_{ij}$ by the other two root angles. Use $0$, $i$, $ij$ for the empty set, a singleton and an unordered pair, and $+$ for symmetric difference. For each of the three parts we now have labels at all indices of size at most two.

## 3. Why the later angles are typical

All probability bounds here are unconditional, counting a proposed assignment only when defined. Fix the root. Whenever the binary index vectors of a list of labels are linearly independent over $\mathbb F_2$, a prescribed list of $l$ vertex values has probability at most $(\epsilon n)^{-l}$. The labels may be from different parts.

For the proof put an auxiliary vertex $*$ beside the $m$ indices. Represent $i$ by the edge $*i$ and $ij$ by the edge $ij$. Independence implies a forest, since a cycle gives a binary dependence. Remove a leaf different from $*$ and fix all the member choices except its own. The label of the removed edge determines at most one choice at this leaf. For a singleton this follows from (1), and for a pair it follows from (2) or its permutation, since the known member at the other endpoint supplies one vertex of the determining edge. The other prescribed labels do not use the removed leaf. Iterate. In particular two distinct nonempty indices give distinct vertices within a part with probability $1-o(1)$, and collisions with the root cost $o(1)$ too.

Write $[a,b]$ for the proposed edge $(x_a,y_b,z_{a+b})$ when its indices have size at most two. We will use the rule on rectangles
$$
 [a,b],\ [a+d,b],\ [a,b+d],\ [a+d,b+d],\qquad d\ne0,
 \tag{3}
$$
all six indices being available. If three positions are present and at least two of these are red, the fourth position must be present and the total must be three red. Indeed the red pair is an angle. A good angle closes into an intercalate, and the third specified edge determines the remaining vertex uniquely. The rule applies also when the fourth position is already specified, testing its colour.

To justify simultaneous use of the rule, fix a pattern (3), a choice of two red positions and a third present position. A prescribed actual red angle determines all six actual vertices on this event, since the third position shares two of its vertices with the two red positions and the extension is linear. We claim its unconditional probability is $O_\epsilon(n^{-3})$. Let $r$ be the binary rank of $a,b,d$. The six indices in (3) span these vectors.
* For $r=3$ use the forest estimate on three independent indices.
* For $r=2$, one part has a zero index, since modulo the line generated by $d$ the images of $a,b,a+b$ cannot all be nonzero in dimension one. Use the root marginal for that part and the conditional forest bound on two independent indices.
* For $r=1$, all three parts have a zero index. Use two root vertices and one nonempty index.

The probability of hitting a bad angle is therefore $o(1)$. There are only boundedly many proposed patterns for fixed $m$, so all the rules are valid simultaneously with probability $1-o(1)$. This avoids conditioning an error estimate on a subsequently selected monochromatic set of indices.

## 4. Four indices force a contradiction

Fix a realization with these properties. For $i<j$ colour the unordered index pair by the three bits recording redness of $[i,j],[i,ij],[ij,i]$. In other words, look at pairs of vertices with indices $i,j$ in the ordered parts $XY,XZ,YZ$, respectively. Reversing the ordered parts complements the bit by (2). Take $m$ large enough for four indices with the same three bits on all six pairs. For example, repeatedly choose the least remaining vertex and retain its largest same-colour class of later neighbours. After 25 choices some four selected vertices have the same outgoing colour, and a sufficiently large fixed $m$ allows all 25 choices.

These three bits give a tournament on the three parts. Permuting the parts makes the bits $(0,v,0)$ where $v=0$ in the transitive case and $v=1$ in the cyclic case. Renumber the four indices in increasing order as $1,2,3,4$. A bit in a displayed position below asserts presence as well as colour. Thus on $i<j$ we have
$$
 [i,j]=0,\quad [j,i]=1,\quad [i,ij]=v,\quad [j,ij]=1-v,\quad
 [ij,i]=0,\quad [ij,j]=1 .
$$
Here and below $[a,b]=0$ denotes a blue edge. Each use of a rectangle lists the row pair and the column pair. From (1) and the rule (3) we get
$$
 [0,ij]=v,\qquad [ij,0]=1 .
$$
Use rows $0,j$ and columns $i,ij$ for the first, then rows $i,ij$ and columns $0,j$ for the second.

For every $i<j<k$ put $p=ij,q=ik,r=jk$. We claim
$$
 [p,q]=v,\qquad [p,r]=1-v,\qquad [r,p]=v,\qquad [r,q]=1-v .
 \tag{4}
$$
Rows $p,k$ and columns $j,q$ have three known bits $1,1,1-v$, so $[p,q]=v$. Rows $p,r$ and columns $0,q$ now give $[r,q]=1-v$. If $v=1$ use rows $0,p$ and columns $q,r$, then rows $0,r$ and columns $p,q$, since all three pair indices are red in row zero. If $v=0$, rows $p,k$ and columns $i,r$ give $[p,r]=1$. Rows $j,q$ and columns $p,k$ give $[q,p]=1$, so rows $q,r$ and columns $0,p$ give $[r,p]=0$. This proves (4).

Finally take rows $12,34$ and columns $13,24$, with common difference $1234$. The four triples of indices in (4) yield the array
$$
 \begin{pmatrix} v&1-v\\ v&1-v\end{pmatrix}.
$$
It is an intercalate with exactly two red edges. This contradicts (3) and proves the theorem.


## 5. A strict upper bound for the mean number of preimages

Return to the half-density hypotheses and notation of [reverse words](reverse-words.md). Then for an absolute $\eta>0$ and all sufficiently large $n$ along any such sequence,
$$
 M=n^{-3}\sum_{a,b,c}m(a,b,c)^2\ \le\ (1/32-\eta)n .
 \tag{5}
$$
In fact a fixed positive fraction of the loose triangles have multiplicity at most $(1/4-\eta)n$.

For an outer pair $(a,b)$ the possible internal $t$ belong to the common neighbourhood of $a,b$ in $Z$. Each such $t$ determines at most one triangle and hence at most one $c$. The same holds in the other two orientations. The three common-neighbour sizes are $n/4+o_{L^1}(n)$ on their respective pairs by cut counting. Pairs with an exceptional size carry $o(n^3)$ triangles, since a fixed pair carries at most $n$. Keep as blue edges all outer triples for which the three sizes are at most $0.30n$ and $m(a,b,c)\ge0.20n$. This gives a partial Latin extension of the original red square. Indeed each blue triple uses only holes, and no two can share a pair by the disjointness of their internal choices.

There are $(1/8+o(1))n^3$ triangles with all three outer pairs missing, and $(3/8+o(1))n^3$ red angles by degree concentration. Each retained triangle accounts for three distinct good angles in the extension and different triangles use disjoint sets of these angles. By §1 at least $\Omega(n^3)$ triangles were omitted. Except for $o(n^3)$ these have multiplicity below $0.20n$. All but $o(n^3)$ triangles have multiplicity at most $(1/4+o(1))n$ by the same common-neighbour bound, and the trivial bound is $n$. Summing the multiplicity over triangles proves (5).

See [reverse words §§8–10](reverse-words.md) and [approximate labels §§5–7](binary-labels.md) for conditional refinements. The unconditional bound leaves open the possibility of intermediate or linear multiplicities concentrated below the maximum. It does not show that $M$ is bounded or sublinear.

