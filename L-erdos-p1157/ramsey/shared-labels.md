# Two overlap matrices of outer triples and a colouring at occupied centres

[PROOF, provisional hand proof] The two incidence matrices below have exactly the same row sums. On pairs that account for the occupied-centre reversals their Gram matrices have very different behaviour. This is complementary to [prism overlaps](../prism-overlap.md), which fixes a **single** outer triple and compares two of its representations. Here we fix only the outer label and use two different outer triples. The restriction by a shared label uses only the ordinary angle rule.

**Update.** [Octahedron diamonds (6)](octahedron-diamonds.md) excludes the simultaneous hypotheses of tight $n/m$ and a vanishing centre sign already at $N=o(n^3)$. The overlap identities and the conditional thinning statements remain useful independently. The conditional alternatives in §§7–9 no longer require a separate contradiction for that case.

## 1. Two exact counting conventions

Use the half setting of [centre split §1](../centre-split.md) with $N=o(n^3)$. For a label $b$ write $\omega=(a,b,c)$ for the outer triple of
$$
          (a,s,t),\quad (i,b,t),\quad (i,s,c),\qquad
                   F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $S_\omega,T_\omega$ for its sets of internal labels $s$ and internal symbols $t$. Either index determines a representation given the root, so both sets have size $m_\omega$. Write
$$
  A_{\omega\nu}=|S_\omega\cap S_\nu|,\qquad
  B_{\omega\nu}=|T_\omega\cap T_\nu|,\qquad
  L_{\omega\nu}=1_{\{g(a,d)=g(p,c)\}},\qquad \nu=(p,b,d).
$$
All pair sums below include $b$ and use **ordered** pairs at the same $b$. We use full sets unless stated otherwise. The sums of $A$ and $B$ are each at most $n^4$, since for given $b,s$ or $b,t$ there are at most $n$ choices on either side.

For arbitrary marks $D\subseteq E$ keep a representation only if its edge $(a,s,t)$ belongs to $D$. Denote the two restricted overlaps by $A^D,B^D$. In particular no mark is imposed on the edge $(i,b,t)$. With $K_+(D)$ the occupied-centre part of [marked reversals (1)](../marked-reversals.md) with $P=X$, one has
$$
 \boxed{\quad \sum L_{\omega\nu} A_{\omega\nu}=o(n^4),\qquad
         \sum L_{\omega\nu} B^D_{\omega\nu}=2n^4 K_+(D)+o(n^4).\quad} \tag{1}
$$
In the second formula taking only the common value $+1$ gives $n^4 K_+(D)+o(n^4)$, and likewise for $-1$. The first assertion also applies to every restriction of the representations.

For the first identity write the other representation sharing $s$ as
$(p,s,u),(r,b,u),(r,s,d)$. The three flips give
$$
                g(a,d)=-g(r,t)=g(i,u)=-g(p,c).
$$
For either flip at $s$ there is at most the free label $b$ after specifying the angle, and for the flip at $b$ at most the free label $s$. Thus there are $o(n^4)$ errors altogether, including repetitions.

For the second identity fix the common $t$, so the middle edge $(i,b,t)$ is the same. The two arms have labels $s,j$, with
$$
       (a,s,t),(p,j,t)\in D,\quad i\in A_s\cap A_j,\quad
                       c=P_s i,\ d=P_j i .
$$
These are precisely the two arms at the occupied centre $(i,t)$, up to checking the outer holes. An occupied cross $F(i,s)$ at $t$ supplies the triangle, and any extra occupied outer pair is a double occupied angle at one of its three vertices. Each bad angle recovers the triangle with bounded multiplicity, leaving at most $n$ choices of the other arm. Repeated indices cost $O(n^3)$. The two crossed indicators of the reversal are exactly $G(a,d),G(p,c)$. The difference of the counts where both equal one and both equal zero is the sum of their sum minus one. For each centre these are two cut tests on the eligible arms with injective row and symbol maps. This costs $o(n^2)$ uniformly per centre. This proves (1).

## 2. A separation at linear multiplicities

Assume now $N=O(n^2)$, $K_-=o(1)$ and the tightness condition
$$
 \lim_{\epsilon\downarrow0}\limsup_n n^{-3}
                  \sum_{m_\omega<\epsilon n}m_\omega=0.            \tag{2}
$$
This is the conclusion of [reverse masks §4](../reverse-masks.md) under the additional uniform integrability hypothesis there. No spectral estimate is used in this note. By [marked reversals (1)](../marked-reversals.md), for any fixed $\delta>0$ the lower limit of $K_+(D)$ is positive uniformly in $|D|\ge\delta n^2$, since the missing part is bounded by $K_-$.

There exist constants $\rho,\gamma>0$ and $\eta_n\downarrow0$ such that for every such $D$ at least $\gamma n^3$ ordered pairs satisfy
$$
 \boxed{\quad m_\omega,m_\nu\ge\rho n,\quad
          B^D_{\omega\nu}\ge\rho n,\quad
          A_{\omega\nu}\le\eta_n n,\quad
                        g(a,d)=g(p,c)=+1.\quad}                   \tag{3}
$$
The assertion also holds for common sign $-1$. The constants can depend on the sequence and $\delta$. Notice the full label sets in the upper bound even when the lower bound is marked.

Indeed, omit $m<\epsilon n$ at a cost at most $2n\sum_{m<\epsilon n}m$ in the second count of (1). Choose $\epsilon$ fixed and small. Per $b$ there are at most $n/\epsilon$ remaining roots by summing $m$, so the cost of omitting $B^D<\rho n$ is at most $\rho n^4/\epsilon^2$. Choose $\rho<\epsilon$ sufficiently small. The first count of (1) costs only $o(n^3)$ pairs with $A>\eta_n n$ for some slowly vanishing $\eta_n$, independently of $D$. Each pair costs at most $n$ in the second count. This proves (3). One can also require distinct $a,p$ and distinct $c,d$, since at fixed $a,b$ or $b,c$ the number of roots with $m\ge\rho n$ is at most $1/\rho$.

The lower bound already follows from the indicated positive occupied part alone. For instance, if (2) holds but no sign hypothesis is made, the unmarked conclusion follows at quadratic count by [occupied diagonal §1](../occupied-diagonal.md). One applies that impossibility with $I=X$ along any subsequence with $K_+\to0$.

## 3. Large sparse rectangles and a rank test

In each $b$ let $\mathcal R_b^D$ consist of the roots with at least $\rho n$ representations marked as in §1. It has at most $n/\rho$ members. For $\Omega(n)$ labels $b$ there are sets $\mathcal U_b\subseteq\mathcal R_b^D$ and $J_b\subset Y$ of sizes $\Omega(n)$ with
$$
            \sum_{\omega\in\mathcal U_b}|S_\omega\cap J_b|=o(n^2).
                                                                    \tag{4}
$$
In fact choose $\Omega(n^2)$ pairs from (3) at each such $b$, fix one $\nu$ of degree $\Omega(n)$, take its neighbours as $\mathcal U_b$ and put $J_b=S_\nu$. Every neighbour shares at least $\rho n$ marked symbols with $\nu$. For all but $o(n)$ neighbours the number of full labels in $J_b$ is negligible, in fact this holds uniformly by (3).

For a version measuring the two incidence matrices separately, let $C_b$ have rows $\omega\in\mathcal R_b^D$ and entries $1_{s\in S_\omega}-m_\omega/n$. Its row Gram entries are $A_{\omega\nu}-m_\omega m_\nu/n$. For the pairs in (3) they are at most $-\rho^2 n/2$ for large $n$. Thus on $\Omega(n)$ labels $\|C_bC_b^\top\|_F^2=\Omega(n^4)$, and $\|C_b\|_{\rm op}=\Omega(n)$ since $\|C_b\|_F^2\le n^2/\rho$. Here all matrix norms are unnormalized. This conclusion also holds with the centred **marked** label matrix since its overlap is no larger and its row masses are still at least $\rho n$.

The uncentred incidence matrices with full label sets and marked symbol sets have Gram matrices whose difference has squared Frobenius norm $\Omega(n^4)$ on the same labels by (3). This remains true if both sets use the marks, or if both use full representations. In these two cases even the corresponding row sums on the two sides are identical. In particular at quadratic count and uniform integrability of the input $g$ as in reverse masks, failure of (3) or (4) for one dense mark sequence on every subsequence implies positive lower limits for both centre bits, using [occupied diagonal §9](../occupied-diagonal.md) for the other bit. The sets $J_b$ may depend on $b$.

## 4. Local colourings are possible but cannot be synchronized arbitrarily

There is a second consequence of (1) **just under (2)** at subcubic count. At each occupied centre $(i,t)$ let the vertices be the eligible arms $s$, so $a=T_s t$ exists and $F(i,s)=1$. Join $s,j$ when the two crossed signs are equal, at either common value. For each $\zeta>0$ there is a fixed $q$ such that, after deleting at most $\zeta n^3$ arms over the centres, the graphs admit colourings with $q$ colours and a total of $o(n^4)$ monochromatic ordered edges. The colour can be chosen as a function of $\omega=(T_s t,M_t i,P_s i)$ alone. Here $M_t i$ is the unique label of $(i,t)$. Use the same function on **all** representations of each root.

Delete invalid triangles and the arms with $m<\epsilon n$, for $\epsilon$ fixed and small. Draw $q$ independent uniform labels from $Y$ once for the entire system. Colour by the first sampled index hitting $S_\omega$, deleting uncovered arms. The expected additional deletion cost is at most $(1-\epsilon)^q n^3$. For two surviving arms to have the same colour, some sample must meet their common label set. The expected monochromatic ordered edge count is at most
$$
                  \frac qn\sum L_{\omega\nu} A_{\omega\nu}
                           B_{\omega\nu}=o(n^4)
$$
by $B\le n$ and (1). Choose the parameters with slack for deletion and use Markov on both costs.

In contrast, at quadratic count under $K_-=o(1)$, **any** colouring of the arm edges $(a,s,t)\in E$ with a fixed number of colours, the same at every eligible centre using this arm, gives $\Omega(n^4)$ monochromatic ordered edges. Take a largest colour class as $D$ in (1). This also works when only a fixed positive-density domain of real edges is coloured. In this direction no tightness is needed. The last statement concerns a prescribed common colouring, and does not exclude arbitrary deletion of centre-specific arms. In particular one cannot take the local construction with a growing palette and compare its deletion cost with an unknown marked lower bound depending on that palette.

The unresolved question is whether the label sets of the actual triangles can satisfy the asymmetric overlap requirements across all $b$. Neither (3) nor the colouring distinction proves a strict half gap.

## 5. A second partial Latin square in the holes

The next conclusion needs neither centre assumption nor the quadratic count. Assume only the half setting with $N=o(n^3)$. Let $\mathcal H$ be any collection of roots. Then there is a partial Latin square $W\subseteq\mathcal H$ of missing outer triples with
$$
                  |W|\ \ge\ \sum_{\omega\in\mathcal H}(m_\omega/n)^3
                                        -o(n^2) .                 \tag{5}
$$
In each part, all but $o(n^3)$ angles of $W$ have opposite cross signs in the **original** system $E$. In fact the number of four-edge sets on at most seven points in $W$ is at most $N(E)$, including at a quadratic count. Taking a family of $\Omega(n^2)$ roots of multiplicity at least $\rho n$ yields a positive-density square in the holes. All of its projections are disjoint from the corresponding projections of $E$. This conclusion also works with multiplicities in an arbitrary sublist of representations.

Draw just three independent uniform anchors, **constant across the entire square**. Write them as
$$
       x(a)=x_0\in X,\qquad y(b)=y_0\in Y,\qquad z(c)=z_0\in Z.
$$
Write $R_\omega$ for the set of internal rows $i$ of representations at $\omega$. Keep exactly the roots in $\mathcal H$ for which
$$
         x(a)\in R_\omega,\qquad y(b)\in S_\omega,\qquad
                            z(c)\in T_\omega .                    \tag{6}
$$
The three hits need not use the same representation. Their joint probability for one root is $(m_\omega/n)^3$. This is always a partial Latin square. At fixed $b,y(b)$ the roots have $a$ and $c$ related by the partial bijection $P_{y(b)} T_b P_{y(b)}$. More precisely the map
$$
          (a,b,c)\longmapsto(T_{y_0}c,b,P_{y_0}a)
$$
is an injective relabelling of the three vertex sets, exchanging the two input parts. Its image is contained in $E$. Hence even one global anchor suffices for linearity and the asserted bound on configurations. Each of the other two anchors gives another such embedding. For a sublist made entirely of representations in $D\subseteq E$, all three embeddings land in $D$.

The expected number of failed cross comparisons at $b$, summed over $b$, is at most $n^{-1}\sum L_{\omega\nu} A_{\omega\nu}=o(n^3)$ by (1). Permuting the parts gives the other two comparisons. By Markov, the event of $o(n^3)$ failures in total at a suitable vanishing tolerance has probability $1-o(1)$. Since always $|W|\le n^2$, some choice in this event gives (5). More generally if $\mathcal H$ consists of heavy roots, any nonnegative prescribed weights on them have expected retained weight at least $\rho^3$ of the total, so one can retain a fixed fraction of the weight together with the same error bound.

As a check, even with separate independent anchors for different vertices of each part the retained set would be linear, since the partial bijection at each vertex forbids repeated pairs. There is also a direct subcubic bound in that version. Indeed, no three of four distinct edges on at most seven vertices in a tripartite linear system can meet at a point. Such three already use seven vertices, and the last edge cannot use the same vertex in that part without repeating a pair. With maximum degree two, at least five of the six edge pairs must meet, each at a different vertex. Pick the two edges meeting both others and each other. Each remaining edge occupies a cross of their angle, necessarily different crosses by linearity. In $W$ these crosses would both be missing in $E$, a failed comparison. Each angle determines the two completing edges uniquely. This proves the assertion. The global choice above gives the stronger count bound without this argument.

One can use any fixed number of independent global anchors in each part, requiring every hit. For $q_X,q_Y,q_Z\ge1$ this replaces the third power in (5) by $q_X+q_Y+q_Z$. Repeated anchors have negligible probability. Each embedding is still defined, and the same three error bounds suffice. In particular with positive-density heavy roots, for every fixed $q$ there are $\Omega(n^{3q})$ choices of $q$ anchors per part admitting a common square of order $\Omega(n^2)$ with these properties. In §6 we may impose $\Omega(n)$ common hits across **the entire array** separately in each of the three parts, using the global choice in place of separate choices for each face.

There is an extra mixed comparison if $\min(K_+,K_-)=o(1)$. At $b$ pair every retained $\omega$ to its actual edge $(i,b,t)$ in the representation with label $y(b)$. These form a set $D_W\subset E$ of size $|W|$ by injectivity at fixed $b,y(b)$. For all but $o(n^3)$ pairs of a retained root $(a,b,c)$ and an edge $(p,b,z)\in D_W$,
$$
                              g(p,c)=g(a,z).                     \tag{7}
$$
Indeed $F(p,y(b))=H(y(b),z)=1$ at every such edge. The two baseline tests of [centre split §2 (3)](../centre-split.md) or its diamond bound (8) give $o(n^4)$ failures over all $b,s$, before drawing $y(b)$. Requiring $y(b)=s$ costs a factor $1/n$ even if we drop every other anchor condition. Include this estimate in the Markov choice. At a fixed $b$, the signs $f(a,b)g(p,c)$ for $(a,b,c)$ and $(p,b,z)$ of $W\cup D_W$ are therefore skew in the two edges up to the total error $o(n^3)$, by the actual flip, the blue-blue flip and (7). No such mixed comparison on the other axes is inferred here. The union is linear but already contains many mixed angles, so the four-edge conclusion does not apply to the union.

## 6. All outer faces of synchronized arrays can be made skew

Use the notation and hypotheses of [synchronized arrays §§1–3](../synchronized-arrays.md), with the ambient angle flips. Begin with any $\Omega(n^{h+2})$ family of ordered $h$-lists at common roots there. At fixed $h\ge2$ and $l,m,k\ge1$ there are still $\Omega(n^{h-1+l+m+k})$ arrays with the following simultaneous additional conditions. At all $i,v$ one has
$$
         g(a_{j'v},c_{ij})=-g(a_{jv},c_{ij'})\qquad (j\ne j'),      \tag{8}
$$
and also the two other versions
$$
 \begin{split}
         h(b_{i'v},c_{ij})&=-h(b_{iv},c_{i'j})\qquad(i\ne i'),\\
         f(a_{jv'},b_{iv})&=-f(a_{jv},b_{iv'})\qquad(v\ne v').
 \end{split}
$$
Moreover on every face with a fixed outer vertex, the roots have $\Omega(n)$ common internal vertices in its part. For example
$$
             \left|\bigcap_{j=1}^m S_{(a_{jv},b_{iv},c_{ij})}\right|
                              =\Omega(n)\qquad\text{for all }i,v.  \tag{9}
$$
The sets in (9) may use the underlying sublist of representations if the original $h$-lists were taken from it. The statement does not require the alternatives to be new synchronized arrays.

Discard roots with fewer than $\rho n$ underlying representations. The loss is at most $(\rho n)^{h-1}n^3$, small for a fixed sufficiently small $\rho$. Apply (6) to the remaining roots before duplication. With probability bounded below we keep $\Omega(n^{h+2})$ lists, by expectation and the trivial upper bound $n^{h+2}$. Require at the same time the $o(n^3)$ budget for all three failed comparisons from §5, which holds with probability tending to one. For each such choice duplicate the surviving relation as in synchronized arrays §2.

An exceptional ordered pair at $b_{iv}$ costs at most $n^h$ choices of $T_v=(t_{v\alpha})_{\alpha\le h}$, then $R_i,S_j,S_{j'}$ are fixed using the middle label and the two roots. The remaining $l+m+k-4$ tuples each cost at most $n$ by connectedness. Thus the loss over pairs is $o(n^{h-1+l+m+k})$. The same count applies on the other faces. All earlier bounds for repeated vertices and for errors of the internal signs hold on this subfamily. In particular one may start with lists having a fixed prescribed tournament and the other two fixed tournaments obtained in synchronized arrays §4.

To see (9), average the resulting array count over the anchor choices. For any one array consider the three intersections over all its roots of their $R$, $S$ and $T$ sets respectively. If even one has fewer than $\eta n$ indices, the array can survive with probability at most $\eta$ by that global anchor. The total number of arrays before thinning is at most $n^{h-1+l+m+k}$. Taking $\eta$ small after all dimensions and the initial density leaves the asserted order even after excluding all these events. This argument also pays for (9) on singleton faces.

At the mixed signs in [synchronized arrays §7](../synchronized-arrays.md), put $u_j=T_{s_{j\alpha}}t_{v\beta}$ and $w_j=P_{s_{j\beta}}r_{i\alpha}$. Under the missing-centre hypothesis in that section its last comparison and (8) give
$$
       g(u_j,w_{j'})=g(a_{jv},c_{ij'})\quad(j\ne j'),\qquad
                      g(u_j,w_j)=+1,\quad g(a_{jv},c_{ij})=-1 .
$$
Thus the two sign arrays agree off the diagonal and are skew there, with opposite constant diagonals. In particular the freedom to prescribe one outer tournament in that section cannot be doubled to prescribing both directions freely here. These are simultaneous constraints on a positive proportion of arrays, without a deduction of a contradiction at the diagonal.

## 7. Iteration with the original signs held fixed

Under (2) at subcubic count one can iterate the construction through any **fixed** number of levels. The original host signs are used at every level. For any dense edge set $D\subset E$ and fixed integers $d,q\ge1$ there are dense partial Latin squares
$$
                      W_0=D,\ W_1,\ldots,W_d
$$
on the original three parts satisfying all of the following.

1. Every pair of an edge of $W_j$ has sign $(-1)^j$ in $E$. Each of the three angle tests of $W_j$ has opposite cross signs in $E$ outside $o(n^3)$ errors.
2. In each part there are $q$ distinct global anchors at step $j$ such that every edge of $W_{j+1}$ admits a representation in $W_j$ using each anchor separately as its internal coordinate of that type. In particular every step has $3q$ specified embeddings back one level by the construction of §5, not necessarily different on every vertex. Composing any such choices embeds $W_j$ in $D$, up to permutation of the parts. Thus $N(W_j)\le N(D)$ exactly.
3. Every edge of $W_{j+1}$ has at least $\rho_j n$ representations in $W_j$ for some $\rho_j>0$. At each step we can demand the same assertion, and the same hits, in any prescribed positive-density subset of $W_j$ used in place of that square. The constants need not be uniform in $d,q$ or in the density of this subset.

Here is the induction. Treat the current square $V=W_j$ or its chosen dense subset as a subfamily of $E$ using one of its existing embeddings. Its shadow triangles off its own edges number $\Omega(n^3)$ by the edge-disjoint triangle form of the triangle removal lemma as in [prism overlaps §3](../prism-overlap.md). Each gives a loose triangle. In the embedded copy the missing outer pairs in the full host fail only $o(n^3)$ times. By (2) and the restriction argument of [reverse masks §6](../reverse-masks.md), a positive mass of these triangles have at least $\rho n$ representations **in that copy**, for a sufficiently small fixed $\rho$. Explicitly choose a full-host threshold $\epsilon n$ losing less than a quarter of the mass. There are at most $n^2/\epsilon$ roots above the threshold, so roots with fewer than $\rho n$ surviving representations there cost at most $\rho n^3/\epsilon$. Transfer this family back via the embedding.

In the original coordinates every outer pair of such a loose triangle has the sign opposite to that of $V$ except for $o(n^3)$ triangles. Indeed at each of its angles the occupied cross in $V$ has the fixed sign of $V$, so its opposite has the other sign in $E$ by induction. A failed angle costs only boundedly many triangles by linearity of $V$. Discard these exceptional roots and reduce $\rho$ if necessary. We have $\Omega(n^2)$ roots of the required sign and linear multiplicity.

Choose $q$ global anchors per part as in §5 in the **unembedded** copy. For a common label the three flips used in (1) require only the angle property of $V$ measured against $E$. The number of extensions of any failed angle is still at most $n$ per placement. Hence the same Markov argument supplies a positive-density square with the required three angle properties, and the embeddings go into $V$ by the explicit relabellings. This proves the induction. In particular the full-host multiplicity hypothesis is never applied to triangles with the wrong ambient sign before embedding.

The second iterate has all pairs occupied in the original host. There is no assertion that its edges themselves are edges of $E$, nor that they are disjoint from $E$. The density may deteriorate at each step. The construction provides no invariant positive lower bound for arbitrarily many steps at a single $n$.

## 8. Transport of a centre test down a fixed axis

For all paths back to $W_0$ that use only the global $Y$ anchors, one can further ensure that the composed embedding $\Phi:W_j\to D$ satisfies
$$
     g(\Phi_{XZ}(a,c))=(-1)^j g(a,c)                              \tag{10}
$$
apart from $o(n^2)$ pairs of vertices used in the two input parts of $W_j$. This uses the full rectangle, not just its edges. Here $\Phi_{XZ}$ denotes the pair of endpoint maps, reordering the parts if necessary.

Indeed at a single step let $P_y^V$ be the matching of the current square $V=W_{j-1}$ at the anchor and $T_y^V$ its inverse. Each pair of vertices $a,c$ of the next square lies in its domain and image respectively. The comparison
$$
              g(T_y^V c,P_y^V a)=-g(a,c)
$$
is its ordinary angle comparison against $E$. By induction in §7 the number of exceptions is $o(n^2)$ on average per uniform anchor, allowing the diagonal. Include this estimate at each of the fixed number of anchors in the Markov choice before retaining roots. Composition preserves the exceptional bound by injectivity and fixed depth.

For clarity, fix $K_\sigma(E)=o(1)$ and define the eligible arms $s$ at $(p,t)$ using **only the edges of $W_j$**, i.e. $p\in\operatorname{dom} P_s^{W_j}$ and $t\in\operatorname{im}P_s^{W_j}$. On centres with
$$
                  g(p,t)=(-1)^j\sigma
$$
we obtain, up to $o(n^4)$ choices of centre and two arms $s,l$,
$$
       g(T_s^{W_j}t,P_l^{W_j}p)=-g(T_l^{W_j}t,P_s^{W_j}p).          \tag{11}
$$
This is the host two-cross comparison pulled back along any of the paths above. The sign of both crosses changes together, and a swap of the two axes exchanges their order. The host comparison follows by adding the complemented count at the given sign as in §1. A bad centre in (10) has at most $n^2$ choices of arms, and a bad cross has at most $n^2$ choices of the two labels, which then recover the centre. The map of entire tests is injective. For $\sigma=-1$, (11) thus holds on ambient **positive** centres at odd levels. The arms there come from the new square. This does not give the occupied-centre comparison for the original arms.

One may also require (7) for each consecutive pair of levels with the matching image in $W_j$ under any of the chosen $Y$ anchors. Before sampling the new anchor, map triangles and tests of $W_j$ through a fixed such path to $E$. Their images are genuine loose triangles with the correct outer holes except for $o(n^3)$ angles in the host, costing $o(n^4)$ tests. The two incidences at the matching are preserved, and (10) transfers the product of the two signs at cost $o(n^4)$ since a specified cross pair leaves at most $n^2$ choices. For $p,c$ these choices can be $b,s$, recovering $r=T_s c,t=P_b r,a=T_s t,z=P_b p$. For $a,z$ take $b,s$ again. Now the diamond estimate in the host gives the required $o(n^4)$ bound, and the same sampling argument as for (7) reduces it to $o(n^3)$ mixed pairs. This only uses a path that preserves the output part.

## 9. A necessary sign at every shared symbol and the remaining diagonal mask

Suppose just $K_-=o(1)$ in the subcubic half setting. On the shared-$t$ pairs in §1 with $L=1$, write $s,j$ for the two internal labels attached to $a,p$. Except for $o(n^4)$ records,
$$
                  f(a,j)=-h(j,c),\qquad f(p,s)=-h(s,d).           \tag{12}
$$
In fact suppose $F(a,j)=1$ by choosing the order using the flip at $t$. Write $v=P_j a$. At the triangle $(p,j,t),(a,s,t),(a,j,v)$ test the edge $(i,s,c)$. The product $g(i,v)g(p,c)$ is $-1$ by the flip at $j$ and $L=1$. Since $g(i,t)=+1$, the second baseline in [centre split (3)](../centre-split.md) for the negative sign forces $H(j,c)=0$ apart from the stated errors. The flip at $i$ gives $H(s,d)=1$. The triangle and test recover the original record. Each bad angle used has at most $n$ extensions by the remaining arm or centre label. This proves (12) in either order. The extra constraint can be imposed on all but $o(n)$ common symbols on each of the retained pairs of (3) after losing $o(n^3)$ pairs.

Here is the obstruction to directly using [occupied diagonal §§3–5](../occupied-diagonal.md) for the missing sign. Take two representations of $(a,j,v)$,
$$
     (a,i,t),(x,j,t),(x,i,v),\qquad
     (a,l,u),(p,j,u),(p,l,v).
$$
Suppose $G(p,t)=0$ and $F(p,i)=1$, and write $w=P_i p$. At $k$ with $H(k,t)H(k,u)F(p,k)=1$, put $R_k=T_k t,\ S_k=T_k u$. Then
$$
      g(R_k,w)=-g(a,P_k p)
$$
by the missing-centre comparison at $(p,t)$. At $(p,u)$ the centre is occupied. Nevertheless (12) for the two arms $l,k$ gives
$$
 f(a,k)=h(k,v)\quad\Longrightarrow\quad
      g(S_k,v)=-g(a,P_k p)=g(R_k,w) .                             \tag{13}
$$
The exceptional costs here are $o(n^5)$ over the two representations and $k$. The missing test fixes $p,t,i,k$ leaving at most $j$ free, and the occupied test fixes $p,u,l,k$ leaving at most $t$ free. As in §1 the outer hole failures are absorbed into the same error. At $k=j$ the mask holds, but $g(S_j,v)=+1$ and $g(R_j,w)=-1$ by the actual angle at $i$ apart from $o(n^4)$ errors in the two representations. This single diagonal may be exceptional in (13).

Thus with $J=\{k:H(k,t)H(k,u)=1\}$ the exceptional set
$$
       \{k\in J:g(S_k,v)\ne g(R_k,w)\}
$$
has negligible intersection on average with the test set
$\{k\in J:F(p,k)=1,\ f(a,k)=h(k,v)\}$. The second condition depends on $a,v$ and is essential to this argument. Neither a positive lower bound for the number of these pairs of representations with $G(p,t)=0,F(p,i)=1$ nor the removal of this extra condition is proved here. The occupied-sign proof uses the larger mask with only $F(p,k)=1$.

## 10. Finite checks

[DATA] [check_shared_labels.py](check_shared_labels.py) counted shared labels and occupied arms independently on 114 boards. It checked the flip parity on 3,017 shared-label pairs, 6,534 centred Gram entries, 5,725 marked or unrestricted common-symbol pairs and 12,396 common-label samples with a common symbol. Of the shared-label pairs, 2,055 failed skew, including repetitions. The raw counts with both signs positive and both negative need not coincide on these boards. The program checks their difference against the exact two single counts, retaining 68,823 omitted arm pairs in the comparison. The first run compared zero entries of Counter objects directly. The successful run compares every sign key explicitly for Python 3.9.

[DATA] [check_global_anchors.py](check_global_anchors.py) checked all nonempty three-anchor choices on the same boards and a second step from maximum-size retained examples. It checked 10,987 squares including 126 second squares, 32,961 embeddings preserving the exact four-edge count of their images, and 30,445 transport tests. The bounds retained 660 failed angles of 8,748 and 576 tests with at least one sign transport failure. The separate synchronized-array check of p1157 was rerun on 11,877 systems. These calculations verify finite identities and error accounting only.

[DATA] The additional §9 check in [check_shared_labels.py](check_shared_labels.py) had 1,582 diagonal pairs, 3,740 masked tests and 406 exclusions by the extra mask. An initial assertion omitted the possibility that both crosses at the common row were missing. The final version orders the two arms and explicitly charges both types of angle error. On these boards every occupied comparison error in the masked test could already be charged to an angle error or repetition. This does not test the size of the negative baseline asymptotically.
