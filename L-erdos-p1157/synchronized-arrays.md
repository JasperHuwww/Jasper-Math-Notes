# Three simultaneous arrays in arbitrarily many copies

**Update.** The [octahedron estimate](ramsey/octahedron-diamonds.md) with [scale transfer](scale-transfer.md) now rules out the simultaneous assumptions of a vanishing bit and uniform integrability in the half regime, even at subcubic count. The conditional implications below predate that step.

[PROOF, provisional hand proof] The local overlap in [prism overlaps](prism-overlap.md) can be enlarged on all three sides. A moment lower bound alone suffices. We obtain the same hypothesis on **each dense edge subset** from [reverse masks §6](reverse-masks.md). The duplication argument also works at arbitrary density. It gives arrays for all three choices of output at once, with the input indices shared between them.

## 1. Statement

Let $D$ be a partial Latin square in three parts $X,Y,Z$ each of size $n$. Fix integers $h\ge2$ and $l,m,k\ge1$. Suppose that
$$
          \sum_{a,b,c} (m_D(a,b,c))_h \ge \delta n^{h+2}           \tag{1}
$$
for some fixed $\delta>0$. Here $(q)_h=q(q-1)\cdots(q-h+1)$. Count only representations
$$
                        (a,s,t),(r,b,t),(r,s,c)
$$
in $D$ with the three outer pairs missing, optionally requiring them missing in a larger host, and optionally taking a sublist. Require all output triples below to use this same convention.

There are $\Omega_{\delta,h,l,m,k}(n^{h-1+l+m+k})$ ordered arrays
$$
  (r_{i\alpha})\in X^{l\times h},\qquad
  (s_{j\alpha})\in Y^{m\times h},\qquad
  (t_{v\alpha})\in Z^{k\times h}
$$
with three further arrays $a_{jv},b_{iv},c_{ij}$ in $X,Y,Z$ respectively, such that **for every** $i,j,v,\alpha$ we have
$$
   (a_{jv},s_{j\alpha},t_{v\alpha}),\quad
   (r_{i\alpha},b_{iv},t_{v\alpha}),\quad
   (r_{i\alpha},s_{j\alpha},c_{ij}) \quad\text{in }D.              \tag{2}
$$
All entries in any one part can be taken pairwise distinct, including the two different arrays in that part. The outer triple $(a_{jv},b_{iv},c_{ij})$ is independent of $\alpha$. Every one of its $h$ displayed representations is in the given list. The total number of distinct triples in the array is $h(mk+lk+lm)$. The exponent is maximal up to a constant.

It even suffices to start with any family of $\delta n^{h+2}$ ordered $h$-lists of distinct representations of a common missing triple and insist that all $lmk$ lists belong to this family. The unused lists at the same outer triples need not obey the restriction.

## 2. Duplication with the sparse normalization

Make three vertex classes of ordered $h$-tuples $R,S,T$ in $X,Y,Z$. Use the given lists as the triples of a relation $\mathcal A$ on these classes. Any pair of vertices in a triple determines one of the outputs $c,b,a$ by its first coordinates, and each other position gives the same output. Consequently a prescribed vertex has at most $n$ neighbours in any other class. For example $R,c$ determine $S$ since every $r_\alpha,c$ determines $s_\alpha$. Each of the $h$ coordinates in any vertex is distinct because a single internal coordinate determines the representation given the three outer vertices.

For fixed positive $i,j,v$ let $T_{ijv}$ count complete arrays with those side sizes, allowing repeated vertices. A connected pattern of constraints on $w$ vertices in the three classes has at most $n^{h+w-1}$ assignments when each edge of a connected graph on its vertices must belong to the pair shadows of $\mathcal A$. Choose the first tuple arbitrarily and follow a spanning tree, with at most $n$ choices per new tuple. In particular this gives the upper bound for $T_{ijv}$.

Duplicate a vertex by first retaining all other vertices and their pair constraints, including the pairs they formed with each other in triples using the removed vertex. The remaining graph is connected, since at least two nonempty classes remain. If the original pattern has $w=i+j+v$ vertices, there are at most $n^{h+w-2}$ such assignments. The sum of their numbers of completions is $T_{ijv}$, while the sum of the squares is the count after duplicating the removed vertex. For example
$$
                      T_{i+1,j,v}\ge T_{ijv}^2/n^{h+w-2}.         \tag{3}
$$
This uses the fact that the duplicated vertices are in the same class and impose no constraints directly on each other. Starting with $T_{111}\ge\delta n^{h+2}$ gives
$$
           T_{lmk}\ge \delta^{\,2^{l+m+k-3}}\, n^{h-1+l+m+k}.
$$
Every pair of vertices from two different classes now occurs in a triple, so the outputs of that pair in all triples are equal. This proves precisely the consistency in (2).

To exclude a coincidence of coordinates between two $R$ vertices, leave one of them until last. The other vertices still have a connected graph. Its neighbour $S$ and the prescribed coordinate of the last $R$ determine $c$, hence all of $R$. This loses a factor $n$. The same proof works in either other class. For a coincidence of outputs $c_{ij}=c_{i'j'}$ with $i\ne i'$, leave $R_i$ until last. The value of $c_{i'j'}$ and $S_j$ prescribe $R_i$. For equal $i$ and different $j$ leave $S_j$ until last. This works also for the other two output matrices. Finally, $a_{jv}$ cannot equal **any** $r_{i\alpha}$ since the second triple with these indices would cover the missing pair $(a_{jv},b_{iv})$. The other parts work identically. All deletions together cost $O_{h,l,m,k}(n^{h-2+l+m+k})$.

## 3. Signs on different copies

Assume in addition that the host has the three angle flips, with $o(n^3)$ errors. Then the full count in §1 up to a constant factor can be required to satisfy, simultaneously for all distinct $\alpha,\beta$,
$$
 \begin{split}
        f(r_{i\alpha},s_{j\beta})&=-f(r_{i\beta},s_{j\alpha}),\\
        g(r_{i\alpha},t_{v\beta})&=-g(r_{i\beta},t_{v\alpha}),\\
        h(s_{j\alpha},t_{v\beta})&=-h(s_{j\beta},t_{v\alpha}).
 \end{split}                                                     \tag{4}
$$
For each specified test a bad angle determines two coordinates in each of two tuples, and their shared output. The other $h-2$ coordinates of those tuples cost at most $n^{h-2}$ choices together, since the common output specifies one coordinate from the other. The remaining $l+m+k-2$ tuples cost at most $n$ each by connectedness. Thus the loss is $o(n^{h-1+l+m+k})$. The same estimate applies to any $o(n^3)$ exceptional family of these two-edge angles.

In the application below we can start at **every** fixed number of copies. Then for fixed $h,l,m,k$ there are still $\Omega(n^{h-1+l+m+k})$ arrays with the following additional regularity. Whenever $\alpha<\beta$, each of the three left signs in (4) is a constant depending only on the part pair, independent of all indices. To see this first increase $l,m,k$ to a common fixed size $d$ large enough for a three-partite selection of constant signs on the three pairs of parts. Increase the number of copies to $H$ large enough for finite Ramsey on pairs with $2^{3d^2}$ colours to produce $h$ indices. Colour a pair of copies by the full three sign arrays at that pair in increasing order. After the Ramsey selection, each array is independent of the copy indices. Make the three arrays constant in their two spatial indices by successive bipartite Ramsey selections, starting with $d$ sufficiently large. This last finite step also follows by taking a prescribed number of rows, retaining a common column pattern by pigeonhole, then taking equal rows. Each step can retain any prescribed fixed sizes by choosing the preceding sizes large enough.

For the counting assertion, fix all index choices of the retained subarray. At most $n^{H-h}$ completions are needed for its first tuple. The retained tuples in the other positions are then determined in the unselected coordinates by connectedness, since their pair outputs are known at a retained coordinate. The extra $3d-l-m-k$ tuples have at most $n$ choices each. The total loss in the exponent is therefore at most $H-h+3d-l-m-k$. There are only constantly many index choices. This proves the claimed order of the count.

## 4. Prescribing one tournament, including its cycles

Suppose now that (1) holds and the signs of the host have vanishing cut norm as in the half regime. For any prescribed tournament on the $h$ copies, one may require its signs for the **first** line of (4), simultaneously for all $i,j$, while still obtaining the count of §1. The other two lines can each be required to give some common tournament at all their positions. Their dependence on the first tournament is unrestricted. The order of the three shadows can be permuted. Here (1) uses all ordered lists of distinct representations from the selected sublist at each root, before imposing the tournament condition.

Indeed, at least a constant times $n^{h+2}$ lists come from roots with at least $\eta n$ representations for a fixed sufficiently small $\eta>0$. The other roots cost at most $(\eta n)^{h-1}\sum m_D\le\eta^{h-1}n^{h+2}$. At any of the former roots the maps from a representation to its internal $r$ and to its internal $s$ are injective. For $\alpha<\beta$ test the desired value of $F(r_\alpha,s_\beta)$ on independent representations. Its mean can be replaced by $1/2$ in the product of all such tests, up to $o(1)$ uniformly, by fixing all the other indices. The other factors separate between the two remaining indices, and the cut bound on $F$ applies with loss at most a constant depending on $\eta$. Thus the fraction passing is $2^{-\binom h2}+o(1)$ before requiring reverse signs. Repetitions cost $o(1)$ at each such root. The angle estimate in §3 with $l=m=k=1$ allows all three reverse conditions in the aggregate. Pigeonhole the other two tournament matrices to obtain a family of $\Omega(n^{h+2})$ lists with a single triple of sign patterns. Use exactly this family as $\mathcal A$ in §2. Every pair of spatial indices in (2) belongs to such a list, which gives the required uniform signs without any further selection.

This argument also gives a shorter version of the constant-sign conclusion of §3 if all fixed moments are available. At a large fixed $H$ first pigeonhole a triple of tournaments, then take a fixed $h$-subset of their coordinates homogeneous in all three by ordinary finite Ramsey. Dropping copies loses at most $n^{H-h}$ possibilities per retained list, since the outer triple is known. Duplicate only afterwards.

## 5. Application and limitation

In the half regime, if $n/m_\tau$ is tight in the host triangle law, (1) holds at each fixed $h$ for **every** dense edge subset by [reverse masks §6](reverse-masks.md). Hence (2) and (4), also in the constant-sign version, are necessary inside each such subset. In particular under $N=O(n^2)$ and uniform integrability of the squared $\sqrt n$-rescaled singular values of $g/n$, a shortfall $o(n^{h-1+l+m+k})$ for even one fixed choice of these dimensions and one dense subset gives positive lower limits at both centre signs. The count transfer from (1) to (2) itself is independent of any spectral assumption.

One should not treat (2) alone as a solution. In the abstract family consisting of just those triples, each of the three types in (2) is linear, and distinct types meet only at an internal vertex, always at the same copy. For example an angle at $c_{ij}$ across copies has both other pairs absent in the abstract family. The additional flips (4) use the ambient half regime and require other edges in the host. A deduction of a four-edge witness from these ambient conditions is open here.

## 6. Mixed coordinates remain diffuse

One can use errors of order $o(n^3)$ even at a row, a label and a symbol from **different** copies in (2). In the unnormalized count, prescribing
$$
                          r_{i\alpha},s_{j\beta},t_{v\gamma}
$$
leaves at most $n^{h-1+l+m+k-3}$ assignments, with no equality requirement on $\alpha,\beta,\gamma$. Choose $R_i$ first with one prescribed coordinate. Then $S_j$ is fixed by the coordinate at $\beta$ and $R_i$, since the output $c_{ij}$ is now known. Likewise $T_v$ is fixed using the coordinate at $\gamma$. Finish along a tree. More generally the same counting works with one prescribed coordinate from each of any collection of tuples meeting at least two of the three classes.

For example, under tightness of $n/m_\tau$ in the host, whenever the three pairs on these mixed coordinates are occupied in the host, they can be required to give a triangle of linear multiplicity with missing outer pairs, simultaneously at all such choices in an array of fixed size. First discard the $O(n^2)$ actual edge triples and the $o(n^3)$ failures of the three outer holes in the ambient angle tests. Among the remaining shadow triangles each internal triple determines the three edges and conversely. Choose a sufficiently small fixed lower cutoff on $m_\tau/n$ so that the total loss, summed over the bounded number of mixed choices, is less than half the lower bound in the desired array count. This gives another $\Omega(n^{h-1+l+m+k})$ arrays. The additional edges need not belong to $D$. This operation imposes no compatibility on the alternative representations of different mixed triangles.

## 7. Missing centres at mixed copies

At $K_-=o(1)$ in the half regime, the following sign condition can be imposed on all but $o(n^{h-1+l+m+k})$ arrays. Fix $p=r_{i\alpha}$ and $t=t_{v\beta}$ with $G(p,t)=0$. Among all labels of the form $s_{j\gamma}$ take the ones with $F(p,s_{j\gamma})H(s_{j\gamma},t)=1$. On distinct such labels $y,y'$,
$$
                     g(T_y t,P_{y'}p)=-g(T_{y'}t,P_y p).         \tag{5}
$$
In the host, failures have count $o(n^4)$ since the double-negative count differs from the double-positive count by $o(n^4)$ by the rectangular cut estimate at each centre. For labels from different $S$ tuples, §6 bounds the cost of each quadruple. For two labels from a single tuple $S_j$ start with that tuple and two prescribed coordinates, giving at most $n^{h-2}$ choices. Then $R_i,T_v$ are forced. Finish by connectedness as before.

In particular suppose for the pair of copies $\alpha,\beta$ that
$$
   f(r_{i\alpha},s_{j\beta})=h(s_{j\alpha},t_{v\beta})=+1,\qquad
                  g(r_{i\alpha},t_{v\beta})=-1
$$
at all positions. There are then forced occupied pairs in the host,
$$
      G\big(T_{s_{j\alpha}}t_{v\beta},\
                    P_{s_{j\beta}}r_{i\alpha}\big)=1
                               \qquad\text{for all }j.            \tag{6}
$$
Indeed for labels $s_{j\alpha},s_{j'\beta}$ the opposite test of (5) is $G(a_{j'v},c_{ij})$. For $j=j'$ this is an outer hole in (2). For $j\ne j'$ this last pair need not be an outer pair of the displayed lists. In that case (5) gives only
$$
      g\big(T_{s_{j\alpha}}t_{v\beta},P_{s_{j'\beta}}r_{i\alpha}\big)
                                =-g(a_{j'v},c_{ij}).
$$
Thus the forced positive entries are on the diagonal $j=j'$ only, unless there is a separate argument that the off-diagonal outer pairs are missing.

At one prescribed $i,v$ one can, however, prescribe the outer bits $G(a_{j'v},c_{ij})$ for **all** $j<j'$ and still keep the same order of the count, starting with the arrays made by duplication from a fixed family of lists. To see this, fix all $R,T$ vertices first. The admissible $S$ tuples form a common list of size at most $n$, from which the $m$ choices are independent before excluding collisions. Both maps to $a_{jv}$ and to $c_{ij}$ are injective on the list, by recovery from the chosen $T_v$ or $R_i$. There are at most $n^{h-1+l+k}$ choices of the fixed tuples, by connectedness. We may therefore require the list to have at least $\eta n$ members, for a sufficiently small fixed $\eta>0$. Replace the tested factors one at a time by $1/2$ using the cut estimate on $G$, as in §4. This costs $o(1)$ in relative terms on each list. The discarded coordinates and sign failures still cost lower order globally. In (6) one can thus require positive entries on the whole upper triangle at this $i,v$. This argument concerns one ordered test per unordered pair. It does not impose both directions.

[DATA] [check_codex_synchronized.py](code/check_codex_synchronized.py) checked 3,480 duplications and counted 169,704 arrays including repeated tuples over 11,877 systems. It also checked that the bare families of (2) have no double-positive angle for $1\le l,m,k\le2$ and $2\le h\le3$. The code checks the duplication and coordinate counts, not the limiting tournament selection.
