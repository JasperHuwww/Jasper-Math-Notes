# Matchings and simultaneous sign changes in links of the exceptional graph

[PROOF, provisional hand proof] The assumptions are those of [triangle overlays §1](triangle-overlays.md) on the partial Latin half regime with $N=o(n^3)$. We use the three-label conclusion there. In particular at $N=O(n^2)$ this applies to any graph $\mathcal D$ of labels on which the unsigned three-step statistic has vanishing total mass. Write $D$ for its adjacency matrix, $D_i$ for the neighbours of $i$, and $S_{ij}=D_i\cap D_j$. We prove

* $|S_{ij}|\le n/8$ on edges, in mean positive excess at scale $n$.
* For most $i$, every cut in the link $\mathcal D[D_i]$ has density at most $1/2$ up to an additive $o(n^2)$ error in the count, uniform over the two sets. The sets may depend arbitrarily on $i$ and need not be disjoint.
* The ordered triangle density of $\mathcal D$ is at most $1/36+o(1)$.

The link statement comes from matching across many simultaneous sign cuts. The earlier independent-set restriction of [octahedron angles §8](ramsey/octahedron-angles.md) concerns degrees at a fixed pattern. We do not obtain a lower bound for the unsigned statistic at every pair.

## 1. Two sets of edges in a pivot matching

At a pivot $i$, identify the edges of its matching with $x\in A_i$, writing $t=P_i x$. Put
$$
 W_{ij}=\{x\in A_i:F(x,j)=H(j,P_i x)\},\qquad w_{ij}=|W_{ij}|/n .
$$
For typical ordered pairs
$$
                    w_{ij}+w_{ji}=1/2+o(1).                       \tag{1}
$$
In fact the two positive counts of $F(x,j),H(j,P_i x)$ on $A_i$ are each $n/4+o(n)$ by the cuts and the half degrees, with the errors in mean. As $|A_i|=n/2+o(n)$, the 11 and 00 counts differ by $o(n)$. On common rows of $i,j$ exactly one orientation gives 11 except for $o(n)$ errors, again in pair mean. This gives (1).

For any $k\ne i$ put an arc $x\to y$ at the pivot if
$$
          x,y\in A_i,\qquad P_k x=P_i y.                           \tag{2}
$$
The arc uses colour $k$. On a typical ordered triangle $i,j,k$ of $\mathcal D$ these arcs are, after deleting $o(n)$ of them, a matching covering $W_{ij}$ up to $o(n)$ uncovered points and having both endpoints there. Further, each retained arc satisfies
$$
                         f(x,j)=-f(y,j).                           \tag{3}
$$
Here and below, typicality means exceptions on $o(n^3)$ triples with a common vanishing tolerance. No conditional probability is taken on rare triangles.

To see the matching assertion, the angle rules at $x$ and $P_i y$ force $H(k,P_i x)=0$ and $F(y,k)=0$ respectively. Conversely at an $i$-edge with exactly one endpoint active for $k$, the same rules give the unique outgoing or incoming arc. Equivalently, on the good components of [triangle overlays §§2–3](triangle-overlays.md) these are exactly the pairs of $i$-edges joined by a $k$-edge. The product identity (1) there says the set with just one active endpoint for $k$ equals $W_{ij}$. For (3), a component with two $i$-edges is a three-arm star subdivided once. The $i$-edge at the centre has both endpoints active for $j$ if its other incident label on the arm is $j$, while the other $i$-edge then has neither endpoint active for $j$. For clarity, the centre is incident to all three labels, the $k$-edge between the two $i$-edges lies on the arm whose first edge is $k$, and the second edge on the $i$-arm must be $j$ by cyclicity. Thus the endpoints in $W_{ij}$ are of opposite types 11 and 00, also when the centre is on the symbol side. The exceptional components have $o(n)$ vertices and bounded degree.

## 2. Intersections of any fixed number of neighbourhoods

Fix $m\ge1$. For $j_1,\ldots,j_m\in D_i$ let
$$
              C=D_i\cap\bigcap_{a=1}^m D_{j_a}.
$$
For each fixed $c>0$ **on $w_{i j_1}\ge c$**, we claim, up to $o(1)$ mean positive excess with denominator $n^{m+1}$ on $(i,j_1,\ldots,j_m)$,
$$
                     |C|/n\ \le\ 2^{-m}w_{i j_1}.                 \tag{4}
$$
One may use any $j_a$ on the right. Repeated labels can be ignored in the mean.

Write $W=W_{i j_1}$. On $W$, partition by the $m$ signs $f(x,j_a)$ into $2^m$ cells $W_\epsilon$. Up to $o(n)$ in tuple mean, the first two cells for the first sign have equal sizes by §1. Successively splitting by the other signs gives
$$
                |W_\epsilon|=2^{-m}|W|+o(n)
$$
in the same sense. Indeed, for any set of rows chosen before $j_a$, the mean absolute deviation of the split over $j_a$ is at most a constant times $n\|f\|_{\rm cut}$ in probability normalization. Restriction to neighbours is a bounded weight after taking absolute values. No uniformity over sets chosen after the tested label is used.

For each $k\in C$ take (2). All but a total $o(n^2)$ arc losses in tuple mean give $|W|/2$ arcs per colour with both endpoints in $W$ and signs opposite in every position. This follows by summing the errors for the $m$ triangles, since a fixed error leaves at most $n^{m-1}$ choices of the other $j$'s. Arcs for different colours never agree as ordered pairs. By the cut of $G$ on $W_\epsilon\times P_i W_{-\epsilon}$, the total number of possible ordered arcs is at most
$$
 \sum_\epsilon \sum_{x\in W_\epsilon,\ y\in W_{-\epsilon}}G(x,P_i y)
          =2^{-m-1}|W|^2+o(n^2).
$$
Consequently $(|C|/n-2^{-m}w_{i j_1})_+ w_{i j_1}$ has vanishing mean.

This proves (4) with the stated restriction. Neither the star classification nor (1) precludes $w_{ij}=o(1)$ on a large family. We will not divide by such a size.

## 3. Upper density on arbitrary rectangles in a link

With $e(B,C)=\sum_{j\in B,k\in C}D(j,k)$, we have
$$
     \mathbb E_i n^{-2}\max_{B,C\subset D_i}
                \big(e(B,C)-|B||C|/2\big)=o(1).                  \tag{5}
$$
First take $B$ contained in the set where $w_{ij}\ge1/8$. On a contrary sequence there are linearly many pivots with $|B|,|C|\ge\gamma n$ and relative density at least $1/2+\gamma$, for fixed $\gamma>0$. Choose one such pair of sets at each. On sampling $j_1,\ldots,j_m$ independently in $B$, the expected fraction of all labels in $C$ adjacent to all $m$ samples is at least $\gamma(1/2+\gamma)^m$ by convexity over $C$. But by (4) its average over these pivots is at most $2^{-m}+o(1)$ for fixed $m$. Conditioning on the pivots and sampling in $B$ cost only a fixed factor in the error. A sufficiently large fixed $m$ contradicts this. The same applies with the restriction on $C$ by symmetry. For the remaining small-small rectangle the edge count is negligible in pivot mean, since $w_{ij}+w_{ik}=|A_i|/n+o(1)$ on typical triangles by [triangle overlays (1)](triangle-overlays.md). Splitting the original rectangle into these three disjoint pieces proves (5).

## 4. A bound on sets of labels with nearly equal profiles

We next use the high transitive triple exclusion of [octahedron angles §3](ramsey/octahedron-angles.md). At pivot $i$ let $R_i$ be the directed graph consisting of **all** arcs (2) of colours $k\in D_i$. Summed over the pivots there are $o(n^4)$ transitive triangles of these arcs. Indeed the completed angle has a pair of labels $i,k$ at its row $x$. Atypical low first loads therefore cost a vanishing fraction after the threshold is decreased, with at most $n$ choices of a third vertex per arc. The completed triangle at $i$ has the same load. Its orientation by the two roles agrees with (2) up to reversing all arcs, which preserves the pattern.

For most $i$ we have simultaneously for all $U\subset A_i$
$$
                       |R_i[U]|\le |U|^2/4+o(n^2).               \tag{6}
$$
For $|U|\ge c n$ take probability averages on $U$, $T(x,y)=2G(x,P_i y)$ and $A(x,y)=2\,1_{R_i}(x,y)$. Put $d=\mathbb E A$, with row and column means $a,b$. The total transitive triple estimate, nonnegativity and cut replacement of each explicit $T$ give
$$
 0\le \mathbb E A(x,y)(T-A)(x,z)(T-A)(z,y)
   =d-\mathbb E a^2-\mathbb E b^2+o(1)\le d-2d^2+o(1).
$$
The replacement fixes the third vertex. It is uniform in $U$ since $P_i$ is injective and $c$ is fixed. For smaller $U$ use $|U|^2$ and let $c$ decrease. This proves (6).

Take a common $\epsilon_n\downarrow0$ with
$|W_{ij}\triangle (A_i\setminus W_{ik})|\le\epsilon_n n$ on all but $o(n^3)$ ordered triangles. For each $i,k$ put
$$
 V_{ik}=\{l\in D_i:|W_{il}\triangle W_{ik}|\le2\epsilon_n n\},
 \qquad U_{ik}=A_i\setminus W_{ik}.
$$
For **any** $l\in D_i$, without a third test label, (2) in colour $l$ is a matching covering $A_i\setminus W_{il}$ up to angle errors. This is the first argument of §1 using just the two flips. The sum of the errors over $l$ is $o(n^2)$ for most $i$. Thus for these pivots uniformly in $k$ at least
$$
               |V_{ik}|\,|U_{ik}|/2-o(n^2)
$$
arcs of $R_i$ lie inside $U_{ik}$. In fact each colour in $V_{ik}$ loses only $O(\epsilon_n n)$ further arcs when moving to this set. Equation (6) now gives
$$
      |V_{ik}|\le |U_{ik}|/2+o(n)
                         \qquad\text{if }|U_{ik}|\ge c n         \tag{7}
$$
for every fixed $c>0$.

## 5. The codegree bound, including vanishing classes

For every fixed $c>0$, up to vanishing mean positive excess on ordered edges $ij$ with $w_{ij}\ge c$,
$$
                       |S_{ij}|/n\le w_{ij}/4 .                  \tag{8}
$$
To justify the uniformity with changing classes, first fix $i,k$. By (5), except for $o(n)$ values of $j\in D_i$ at a typical pivot, the number of neighbours of $j$ in $V_{ik}$ is at most $|V_{ik}|/2+o(n)$. This follows by testing the set of all violating $j$ against $V_{ik}$ in (5), with a slowly vanishing tolerance uniform in $k$. Thus in units of $n^3$ the exceptional triples are negligible, even though the exceptional $j$ need not be the same for different $k$.

On a contrary positive mass of edges $ij$, $|S_{ij}|$ is linear. For almost all of them choose $k\in S_{ij}$ good for this test and for the profile comparison. Also all but $o(n)$ of $l\in S_{ij}$ are good for the comparison with $W_{ij}$, by the total triple error. Then all these $l$ belong to $V_{ik}$ by the triangle inequality, and $|U_{ik}|/n=w_{ij}+o(1)$. Applying (7) and the preceding test gives (8), a contradiction.

By (1), at least one endpoint has $w\ge1/5$ for almost every pair and neither endpoint has $w>1/2+o(1)$. Applying (8) at the larger endpoint yields
$$
             |S_{ij}|/n\le1/8+o(1)                               \tag{9}
$$
in mean positive excess on edges. If both $w_{ij}$ and $w_{ji}$ exceed any fixed positive constant, use the smaller endpoint to improve $1/8$ to $1/16$. The distinction is needed for this proof.

## 6. Ordered triangle density

We give a finite proof of the bound without any assumption of a random-free graph limit. The only inputs here are (5) and $t(K_4,D)=o(1)$ from [triangle overlays §4](triangle-overlays.md) at rim length three. All homomorphism densities use ordered tuples with replacement. For $\eta>0$ take a partition of the labels into $q$ classes, and a refinement, with symmetric block averages $P,P'$ of $D$ such that
$$
          \|P'-P\|_1\le\eta,\qquad
          \|D-P'\|_{\rm cut}\le \eta/q^2 .
$$
Here $q$ is bounded as a function of $\eta$ alone. The proof of [tournament lifts §1](tournament-lifts.md) works by refining both coordinates with both sides of each offending rectangle. In particular $\|D-P\|_{\rm cut}\le2\eta$.

Let $B(j,k)=1_{\{P(j,k)>1/2\}}$. Sum (5) over its at most $q^2$ block rectangles, intersecting both sides with $D_i$. This gives
$$
       \mathbb E_{i,j,k}D(i,j)D(i,k) B(j,k)(D(j,k)-1/2)\le o(1).
$$
Replace the last $D$ first by $P'$ using the cut bound on each block rectangle at fixed $i$, then by $P$ using the total $L^1$ bound. This costs $2\eta$ altogether. Each other $D$ can now be replaced by $P$ at cost $2\eta$ by fixing the third index, since the remaining factor on $j,k$ is a single nonnegative bounded function. Hence
$$
         \mathbb E P(i,j)P(i,k)(P(j,k)-1/2)_+\le6\eta+o(1).
$$
Put $Q=\min(P,1/2)$. Telescoping on three edges gives
$t(K_3,D)\le t(K_3,Q)+24\eta+o(1)$.
Also $t(K_4,P)\le12\eta+o(1)$ by the six cut replacements. For $0<\gamma<1/2$ let $J=1_{\{P>\gamma\}}$. Then
$$
    t(K_3,Q)\le 3\gamma+\tfrac18 t(K_3,J),\qquad
    t(K_4,J)\le\gamma^{-6}(12\eta+o(1)).
$$

For completeness sample $r\ge4$ labels independently, using $J$ on distinct sample positions as a simple graph. The probability of a four-clique is at most $\binom r4 t(K_4,J)$. A four-clique-free graph on $r$ vertices has at most $r^3/27$ unordered triangles. To see this, among maximizers of the triangle count maximize also the sum of squares of sizes of classes with identical open neighbourhoods. If distinct classes have nonadjacent representatives, there are no edges between the classes. Copying one whole class into twins of a representative of the other preserves four-clique-freeness. Copy the class with fewer triangles per vertex into the one with more, breaking ties arbitrarily. No triangle used two vertices of their union, so this cannot decrease the count. No old class splits and the two merge, a contradiction. The maximizer is complete multipartite with at most three parts, which gives the bound by the arithmetic-geometric mean inequality. Thus
$$
           \binom r3 t(K_3,J)
     \le r^3/27+\binom r3\binom r4\gamma^{-6}(12\eta+o(1)).
$$
Let $n$ tend to infinity, then $\eta$ to zero for fixed $r,\gamma$, then $r$ to infinity and $\gamma$ to zero. This proves
$$
                         t(K_3,D)\le1/36+o(1).                    \tag{10}
$$
Neither this argument nor (9) excludes positive triangle density or a dense bipartite graph of exceptional pairs.

[DATA] [check_codex_link_matchings.py](code/check_codex_link_matchings.py) checked 24 ordered star arrangements (including six empty $W$ cases), 379 two-colour matching tests, the expansion with exact residuals on all 59,049 oriented simple graphs on five vertices and the triangle bound on all 27,626 four-clique-free labelled graphs on six vertices. These tests do not certify the limiting error estimates.

## 7. The small-class alternative and a signed six-cycle test

The potential loss between $1/16$ and $1/8$ in (9) is localized. On a typical ordered triangle $i,j,k$, (1) and the complementary profiles imply
$$
      w_{ij}=w_{jk}=w_{ki}+o(1),\qquad w_{ji}=1/2-w_{ij}+o(1),    \tag{11}
$$
where both equalities in the chain allow $o(1)$. Fix $\gamma>0$. Along any sequence there is $\epsilon_n\downarrow0$ such that all but $o(n^2)$ edges of codegree at least $(1/16+\gamma)n$ have $\min(w_{ij},w_{ji})\le\epsilon_n$, by (8) at each fixed cutoff and a diagonal choice. Thus almost every triangle containing such an edge lies entirely in an enlarged family of pairs with this minimum tending uniformly to zero. This uses (11), with at most $n$ extensions of a failed pair. Orient the enlarged family from $i$ to $j$ when $w_{ij}>w_{ji}$. Almost all its triangles are cyclic. Moreover this orientation agrees on coactive pairs with the row-pivot tournament using $H(j,P_i x)$, and with the symbol-pivot tournament using $F(T_i t,j)$, in units of $n^3$. For example, on an oriented edge all but $o(n)$ actual $i$-edges have $F(x,j)=H(j,t)$, by (1) and degree concentration after discarding $o(n^2)$ pairs. The reverse order gives the opposite test. This is a fixed orientation **before** choosing the pivot.

Here is a further restriction on any symmetric family $B$ of near-extreme pairs, with or without the high-load assumption. Suppose $\mathbb E_{ij} B_{ij}\min(w_{ij},w_{ji})=o(1)$. A six-cycle in the actual $XZ$ graph has in cyclic order real edges $e_1,\dots,e_6$ of labels $i_1,\dots,i_6$. There are only $o(n^6)$ such cycles for which
$$
                i_a i_b\in B\qquad (a-b\not\equiv0,1,-1\bmod6). \tag{12}
$$
Thus the odd and even labels cannot simultaneously span two triangles of $B$ joined by the three opposite pairs on a positive proportion of actual cycles.

Indeed write $u_e(j)=f(x,j)h(j,t)$ on $e=(x,i,t)$ and $\xi(e,e')=u_e(i')u_{e'}(i)$. For adjacent edges $\xi=-1$ by the angle flip except on $o(n^3)$ pairs. For edges with labels in $B$ one has $\xi=-1$ except on $o(n^4)$ pairs by (1) and the near-extreme hypothesis. But on the cycle $\prod_{a<b}\xi(e_a,e_b)=1$ exactly, since $u_e(i)=1$ and every row and symbol occurs twice in the product at any fixed test slot. These are fifteen comparisons. Adjacent errors have at most $n^3$ extensions and nonadjacent errors at most $n^2$ since those edges have disjoint endpoints. This proves (12) by the parity argument of [product columns §1](product-columns.md). The same proof works with only $o(n^4)$ failing nonadjacent comparisons in any larger prescribed pair family. The six edge labels are coupled by the cycle. A positive triangle count in $B$ alone does not justify replacing them by independent samples in (12).

[DATA] In the relaxed six-cycle sign problem the script above obtained all 16,384 even patterns on the fifteen comparisons, imposing just the positive diagonal and the unit product around the cycle at each test slot. Exactly 256 remain after the six adjacent flips. One failed comparison among the nine additional ones is compatible with these constraints alone.
