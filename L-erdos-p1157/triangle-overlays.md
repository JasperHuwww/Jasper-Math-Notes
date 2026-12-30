# Three label matchings when most relevant angles have high multiplicity

[PROOF, provisional hand proof for independent audit] We use the new [ordinary octahedron separation and transitive triple lemma](ramsey/octahedron-angles.md) of the parallel Ramsey thread. A condition on a graph of label pairs produces a rigid **uncoloured** component type even though a cyclic orientation remains possible.

**Update, 2026-12-28.** [Universal switching §7](universal-switching.md) now implies asymptotic bipartiteness under the first-load condition at either one pivot.

## 1. Statement

In the partial Latin half regime take $N=o(n^3)$ as in [half cap §7](half-cap.md). Write $P_i:A_i\to B_i$ for the matching at $i\in Y$ from $X$ to $Z$ and $T_i=P_i^{-1}$. Write $F,H$ for the $XY,YZ$ shadows and $f,h$ for their signs. Let $\mathcal D$ be a simple undirected graph on $Y$, possibly varying with $n$. Impose the following hypothesis at **both** row and symbol pivots.

* On angles with label pair in $\mathcal D$, the first load divided by $n$ stays away from zero in probability, using the full denominator $n^3$. That is, the limsup of the mass below a fixed $\epsilon$ tends to zero as $\epsilon\downarrow0$. Here the first load is the number of representations of the ordered outer triple of the unique loose triangle at that angle, or zero for an exceptional angle.

This applies if $N=O(n^2)$ and $\mathbb E_{i,j}1_{\mathcal D}(i,j)K_3(i,j)=o(1)$ for the unsigned reversal count. Indeed the sublist of triangles at these label pairs with first load below $\epsilon_n n$ has sum of squared list multiplicities at most $\epsilon_n n^4$. For every $\epsilon_n\downarrow0$ it therefore has size $o(n^3)$ by [pair Gram (3)](ramsey/pair-gram.md), using [marked octahedra §10](marked-octahedra.md). Each triangle gives one angle at its internal row and one at its internal symbol with these same two labels. The angle exceptions cost $o(n^3)$. A slow diagonal proves the stated hypothesis. No spectral assumption is used.

For all but $o(n^3)$ ordered triangles $i,j,k$ of $\mathcal D$ the following holds, with uniform vanishing tolerances. Form the bipartite graph on $X,Z$ of the edges of the three matchings. Apart from $o(n)$ vertices its connected components are isolated vertices and **stars with three arms, each arm subdivided once**. On each part there are $n/8+o(n)$ isolated vertices and $n/8+o(n)$ centres. The three centre edges have distinct colours, and the second edges along the arms are one of the two cyclic permutations of those colours.

Moreover for almost all pairs of a triangle and an actual edge $(x,i,t)$, in units of $n^4$,
$$
          \boxed{ f(x,j)h(j,t)=-f(x,k)h(k,t). }                  \tag{1}
$$
In particular for every fixed odd $l\ge3$ there are $o(n^{l+1})$ labelled wheels in $\mathcal D$ with a hub and a rim of length $l$. This includes $K_4$ at $l=3$. The conclusion does not exclude triangles.

## 2. No transitive triple and a cut on common neighbours

At each $t\in Z$ orient the pair of labels $i,j$ active there from $i$ to $j$ if $F(T_i t,j)=1$. At each $x\in X$ instead use $H(j,P_i x)=1$. By the angle rule either orientation convention gives a tournament apart from $o(n^3)$ exceptions summed over the pivots. On coactive triangles of $\mathcal D$ the tournaments are cyclic apart from $o(n^4)$ choices. In fact for a fixed first-load cutoff $\epsilon n$ this follows on the high triples by [octahedron angles §3](ramsey/octahedron-angles.md). A low angle leaves at most $n$ choices, so send $\epsilon$ down using the hypothesis.

Use an ordered pair $i,j$ in $\mathcal D$ and any central edge $(x,i,t)$ with $j$ active at **both** $x,t$. Let $u=P_j x$ and $a=T_j t$. Put
$$
                  S_{ij}=\mathcal D(i)\cap\mathcal D(j).
$$
Except on $o(n^4)$ choices with $k\in S_{ij}$, cyclic orientation gives
$$
 \begin{split}
 H(k,t)=1 &\quad\Longrightarrow\quad F(x,k)=0,\quad F(a,k)=1,\\
 F(x,k)=1 &\quad\Longrightarrow\quad H(k,t)=0,\quad H(k,u)=1 .
 \end{split}                                                     \tag{2}
$$
Indeed in both tournaments the arc $i\to j$ is given. These implications alone do not rule out additional memberships at the endpoints.

For each of $F(x,k),H(k,t),F(a,k),H(k,u)$ its sum over $k\in S_{ij}$ is $|S_{ij}|/2+o(n)$ in absolute mean on central edges, using full denominators. For fixed $i,j$ each argument $x,t,a,u$ varies injectively and the set of tested $k$ is fixed. Apply the corresponding cut estimate, splitting the positive and negative deviations. Since there are only $n^2$ choices of $i,j$ this procedure costs $o(n^4)$. Thus (2) saturates, giving
$$
            F(a,k)=H(k,t)=1-F(x,k)=1-H(k,u)                     \tag{3}
$$
apart from $o(n^4)$ choices. No lower bound on $|S_{ij}|$ is needed for this aggregate assertion. In particular at the endpoint $u$ of a path from a triple centre $t$ through $x$, label $k$ is absent. Label $i$ is absent there by the angle at $x$. This establishes the leaf condition, which cannot simply be assumed from cyclic orientation at $t$.

## 3. Accounting for components, including edges between two leaves

For typical ordered label triples the eight patterns of incidence on either part have counts $n/8+o(n)$ each. This follows by successively imposing the three column tests on the current subset, using cut of the corresponding sign for the next column, and summing absolute errors over all triples. Thus it holds with $o(n^3)$ exceptions even after restricting to the triangles of an arbitrary graph. Likewise discard $o(n^3)$ triples to make all the angle and (2)–(3) exceptions per triple $o(n)$, by the aggregate estimates, taking all six orders.

Consider the $n/8+o(n)$ vertices of degree three on the symbol side. For such a vertex $t$ outside the exceptions the tournament is cyclic, so its three neighbouring rows have degree precisely two. On the arm starting with colour $i$ write $j$ for the colour of the outgoing neighbour in the tournament. The other incident edge at $x=T_i t$ has colour $j$. By (3) and the angle rule, $u=P_j x$ has degree one. The second colours form a three-cycle. Hence this is an entire component of seven vertices. The same proof applies with the two parts exchanged. Each exception involving an intermediate vertex or edge affects at most a bounded number of possible centres by the maximum degree three.

Distinct such centres therefore have disjoint components. They account for
$7(n/4+o(n))=7n/4+o(n)$ vertices in total. With the $n/4+o(n)$ isolated vertices this accounts for all but $o(n)$ of the $2n$ vertices. In particular there is no remaining positive fraction of isolated **edges** or of longer strings between degree-two vertices.

On each of the classified stars, an edge of colour $i$ has exactly one of the two other colours incident at exactly one endpoint. The remaining colour is incident at both endpoints for a centre edge, and at neither for a leaf edge. This proves (1).

## 4. Link graphs and pairs of complementary profiles

At a fixed hub $i$ consider the graph induced by $\mathcal D$ on its neighbours. For every real edge $e=(x,i,t)$ colour its vertices by the two signs $u_e(j)=f(x,j)h(j,t)$. By (1) the sum of monochromatic link-edge counts over all $e$ is $o(n^4)$. Since almost all labels have degree $(1/2+o(1))n$ in the Latin square, choosing a best colouring separately at each hub gives
$$
         \sum_i\ \min_{\chi}\#\{jk\in E(\mathcal D[\mathcal D(i)]):
                                      \chi_j=\chi_k\}=o(n^3),      \tag{4}
$$
where $\chi$ takes two values. An odd rim must contain a monochromatic link edge. Its other $l-2$ vertices are free, giving the wheel bound. The colourings need not agree across hubs.

A second form uses no third matching in the choice of profiles. For almost all common rows $x$ of $i,j$ in $\mathcal D$, in units of $n^3$,
$$
  n^{-1}\sum_{k\in S_{ij}} |h(k,P_i x)+h(k,P_j x)|=o(1).          \tag{5}
$$
Use the angle rule to orient the two edges, then (3). The dual holds on common symbols. Thus at a given pair the alignment is tested on its **whole** common neighbourhood, including inactive labels. The normalization is by $n$, so small neighbourhoods make the condition weak.

The argument rules out graphs of small unsigned count with many odd wheels, but does not yet rule out a dense bipartite graph or even a tripartite one. A union of two cyclically coloured stars (one centred on either side) and one isolate on each side realizes all eight incidence types once per side for three labels. This is a local example only.


## 5. A test by a matched product matrix

For each label $i$ define the matrix
$$
     U_i(x,k)=1_{A_i}(x) f(x,k) h(k,P_i x)
$$
with undefined terms zero, and let $\kappa_i=\|U_i/n\|_{\rm op}^2$. If $d_\triangle(i)$ counts **ordered** neighbour pairs $j,k$ forming a triangle with $i$, then
$$
            n^{-2}d_\triangle(i)\le 2\kappa_i+o_{L^1(i)}(1)       \tag{6}
$$
in mean positive excess. In fact for each $ij\in\mathcal D$, put $q_{ij}=|S_{ij}|/n$. Test $U_i$ on the left against its column at $j$, on the right against $1_{S_{ij}}$. In probability normalization the negative pairing is
$\alpha_i q_{ij}-e_{ij}$, where $\alpha_i=|A_i|/n$ and $e_{ij}$ is twice the normalized number of exceptions to (1) at $i,j$, so $\mathbb E 1_\mathcal D e_{ij}=o(1)$. The operator bound gives
$$
       \alpha_i q_{ij}\le\sqrt{\kappa_i\alpha_i q_{ij}}+e_{ij}
                          \le (\kappa_i+\alpha_i q_{ij})/2+e_{ij}.
$$
Average in $j$, then use $\alpha_i=1/2+o_{L^1(i)}(1)$. The transposed matching on $Z$ gives the same singular values. Thus vanishing mean $\kappa_i$ rules out positive triangle density in $\mathcal D$. This is an extra hypothesis. Cut discrepancy of the two individual factors alone has not been shown to imply it.

## 6. Finite tests

[DATA] [check_codex_triangle_overlays.py](code/check_codex_triangle_overlays.py) enumerated the central profiles, then all matchings with one vertex of each of the eight activity types on each side and degree-three vertices adjacent only to degree-two vertices. Of 512 candidates, 18 meet the flip and cyclic tests, but only four also satisfy the saturated cut implications (3). These four are exactly the two choices of orientation on each of the two stars. The script checked the 96 resulting ordered link identities and 2,728 binary colourings of odd rims. This is a local check and does not establish a limiting realization.


## 7. Full spectral concentration if the label graph has many triangles

[PROOF] Under the assumptions of §1 let $q_{\mathcal D}(t,u,v,w)$ count the ordered rectangles
$$
     \begin{array}{c|cc}
     &i&j\\\hline x&t&u\\ y&v&w
     \end{array}
$$
in the host with $ij\in\mathcal D$. Put $Q_Z=\sum q_{\mathcal D}^2$ and let $Q_X$ be its analogue with symbols as rows, labels still as columns and original rows as entries. Then $Q_Z,Q_X=o(n^5)$. Indeed for fixed $\epsilon>0$ the pairs of rectangles where the angle at $x$ has first load at least $\epsilon n$ cost $o_\epsilon(n^5)$ by [octahedron angles §1](ramsey/octahedron-angles.md). Each remaining angle costs at most $n^2$ completions. Apply the first-load hypothesis and decrease $\epsilon$. Use the symbol-pivot version for $Q_X$.

If $\mathcal D$ has $\Omega(n^3)$ triangles, then for **every** $m=m_n\le n$ with $1+Q_Z/n^4=o(m)$,
$$
                     B_h(m)=1-o(1),                              \tag{7}
$$
where $B_h(m)=\sum_{d\le m}\sigma_d(h/n)^2$. With $Q_X$ in place of $Q_Z$ the same conclusion holds for $f$. Both conclusions have sublinear choices of rank. In particular at quadratic count a graph of label pairs with vanishing unsigned probability cannot have positive triangle density if either adjacent sign has positive normalized squared energy below some fixed $L\sqrt n$ in unnormalized singular values. The proof does not assume any upper bound on the prism moment.

### 7.1. A four-column test with a prescribed pair graph

Let $R$ be any matrix on $Y\times Z$ with $\|R\|_F\le n$, operator norm $s$, and let $\beta_{ijk}$ be bounded by one, vanishing off $ij\in\mathcal D$. Set
$$
 T=n^{-4}\sum_{ijk}\beta_{ijk}
             \sum_{x\in A_i\cap A_j}R(k,P_i x)h(k,P_j x).
$$
Then the finite estimate is
$$
                            |T|^4\le Q_Z s^2/n^6.                \tag{8}
$$
Indeed square by Cauchy over $i,j,k$, keeping the pair graph on $i,j$ and dropping the other weights. This bounds $|T|^2$ by
$$
 n^{-5}\sum_{t,u,v,w}q_{\mathcal D}(t,u,v,w)
                \sum_k R(k,t)R(k,v)h(k,u)h(k,w).
$$
For each $v,u,w$ the inner sum as a vector over $t$ has squared norm at most $s^2\sum_k R(k,v)^2$. Summing gives at most $s^2 n^4$. Cauchy proves (8). This is the restricted version of the single-factor truncation in [marked octahedra §7](marked-octahedra.md).

### 7.2. The complementarity has no cancellation on a singular tail

Choose a rank $l\le m$ with $1+Q_Z/n^4=o(l)$ and $\sqrt l\,\sigma_{l+1}(h/n)=o(1)$ by the dyadic choice in [transposed collisions §2](transposed-collisions.md). Use $R=h-h^{[l]}$, the residual after this head. Its rows have normalized squared norm at most one, and $s^2\le n^2/l$. Take $\beta_{ijk}$ to be the indicator of an ordered triangle of $\mathcal D$. By (8) the test tends to zero. By (5) we may replace $h(k,P_j x)$ by $-h(k,P_i x)$ at cost $o(1)$ by Cauchy. Indeed each $(k,t)$ has at most $n^2$ lifts (choose $i,j$), so the normalized second moment of the $R$ factor on the sampled records is at most one. With $J(k,t)=R(k,t)h(k,t)$ we have
$$
        n^{-4}\sum_{ijk}\beta_{ijk}
             \sum_{x\in A_i} F(x,j) J(k,P_i x)=o(1).
$$
Remove $F(x,j)$ at factor $1/2$ by the cut of $F$, fixing $i,k$ first. The row test $1_{A_i}(x)J(k,P_i x)$ has normalized squared norm at most one, so the normalized operator bound suffices against the arbitrary weight on $j$. Reindex $P_i x=t$ and remove $H(i,t)$ at factor $1/2$ by cut at fixed $j,k$. Thus
$$
      o(1)=\tfrac14\mathbb E_{i,j,k}\beta_{ijk}\mathbb E_t J(k,t)
            =\tfrac14\mathbb E_{i,j,k}\beta_{ijk}\mathbb E_t R(k,t)^2 .
$$
The second equality is exact by orthogonal projection on the right singular vectors. By the projected angle estimate [one product (4)](ramsey/one-product.md), the last row energies equal $1-B_h(l)+o_{L^1(k)}(1)$ since we chose a separated cutoff. This proves (7) by the density of triangles and $l\le m$. The dual derivation uses the symbol version of (5). The bounded-scale consequence follows since at most $mL^2/n$ normalized squared energy from singular values at most $L\sqrt n$ fits in rank $m$.

This inference uses the saturation in §2. Merely knowing that cyclic orientations occur at common active pivots would leave an extra mask inside (8).


[DATA] [check_codex_overlay_spectrum.py](code/check_codex_overlay_spectrum.py) checked (8), its expansion and both intermediate squared bounds on 11,933 systems with 639,012 masked rectangles and 3,895 nonzero triangle tests. The operator certificate used either the exact Walsh norm or the maximum absolute row sum of the row Gram matrix.

