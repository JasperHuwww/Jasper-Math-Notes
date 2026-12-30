# Repeated pairs of labels in synchronized boxes

[PROOF, provisional hand proof] We distinguish the label of the two synchronized cells from that of the extra crossed cell. Repetition of the **pair** leads to a six-edge grid rather than the seven-cell pattern with five distinct labels in [synchronized boxes §3](synchronized-boxes.md). The extra assumption on the pair is substantive.

## 1. Statistic and result

Use $E\subset X\times Y\times Z$, with all parts of size $n$, as a partial Latin square. Write $L(x,u)=s$ for $(x,s,u)\in E$. In the graph on $X^2,Z^2$, put an edge from $(x,p)$ to $(u,z)$ if $L(x,u)=L(p,z)=s$ with both defined. Mark it if $L(x,z)=e$ is also defined. Its two labels are $D=s$ and $C=e$. For an anchor edge $a=(R_0,U_0)$ let $H_a$ be the marked graph between $N(U_0)$ and $N(R_0)$, using unmarked neighbourhoods for the two sides. Each side has order at most $n$, and both projections on each side are injective. Consequently $D$ and $C$ are separately proper edge-colourings of $H_a$. Define
$$
 m_a(s,e)=|\{f\in H_a:(D(f),C(f))=(s,e)\}|,\qquad
 J(E)=n^{-6}\sum_{a,s,e}m_a(s,e)^2.                                \tag{1}
$$
This uses ordered occurrences. With ordinary Latin octahedron density $\nu_E$ we have $0\le J(E)\le n^{-5}\sum_a |H_a|\le\nu_E\le1$.

If $J(E)\ge\delta>0$, then for each fixed $k\ge6$ there are
$$
      \Omega_{\delta,k}\big(n^{\lfloor(k+2)/4\rfloor+2}\big)
       \quad\text{distinct sets of } k\text{ cells on at most }k+3
       \text{ vertices in }E.                                      \tag{2}
$$
For $k=6$ these can be grids, meaning the edge intersection graph is $K_{3,3}$. They are different from the two representations of a common triangle tip in [prism overlap](../prism-overlap.md), whose generic intersection graph is a triangular prism. In fact the very same hypothesis $J(E)\ge\delta$ implies the fixed finite colour Ramsey version by §§5–6.

## 2. A grid with three optional edges

If an anchor has any diagonal endpoint it has two, and there are at most $n^2$ such anchors. Their total contribution to the numerator of (1) is at most $n^5$. In every other box split $X,Z$ into two parts each, retaining row and column pairs with their first coordinates in the first class and their second coordinates in the second. A pair of independently chosen fair splits retains each edge with probability $1/16$, so the expected sum of squared new multiplicities is at least $1/256$ times the original by Jensen. Use one good split per anchor.

There are $\Omega_\delta(n^3)$ anchors with squared sum $\Omega_\delta(n^3)$ after splitting. Retain only joint classes of size at least $\eta n$, for $\eta>0$ small enough in terms of $\delta$. The discarded squared sum at a given anchor is at most $\eta n^3$. Thus each selected box retains $\Omega_\delta(n^2)$ edges in at most $n/\eta$ joint classes. Each class is a matching. Graph triangle removal, with these classes as a third part, gives $\Omega_\delta(n^3)$ ordered choices
$$
 \begin{array}{c|cc}
     & (u,z)&(t,v)\\\hline
   (x,p)& (s,e)&(b,d)\\
   (y,q)& \cdot &(s,e)
 \end{array}                                                       \tag{3}
$$
where a dot is unprescribed. Indeed each retained edge gives an edge-disjoint triangle on its endpoints and class. Every triangle recovers the other two edges of the indicated class. At most $n^2$ choices per box have a repeated endpoint. On the others $b\ne s$, and $e\ne s$ by Latin uniqueness and $u\ne z$. Also $e\ne b$ because $(x,e,z)$ and $(x,b,t)$ are distinct and $z\ne t$ by the split.

Keep just the following six cells, with positions indicated by their labels:
$$
 \begin{array}{c|ccc}
        & t&z&v\\\hline
      p & \cdot & s & b\\
      x & b & e & \cdot\\
      y & s & \cdot & e
 \end{array} .                                                     \tag{4}
$$
All three rows, columns and labels are distinct within their parts. The disjoint triples of cells at $(p,z),(x,t),(y,v)$ form one side of the intersection graph, the other three the other side. Three optional cells are
$$
                 (x,d,v),\qquad (x,s,u),\qquad(q,s,v).              \tag{5}
$$
They are distinct and each costs at most one new vertex. In fact $d\notin\{s,e,b\}$ by incidence with row $x$ and column $v$. The possibilities $u=t$ and $q=p$ are excluded by injectivity and the two splits exclude the other coincidences. Thus all nine cells have twelve vertices.

There are $\Omega_\delta(n^6)$ anchored records. The ordered grid (4) specifies $u$ from $x,s$ and $q$ from $s,v$, as well as $d$ from $x,v$. This recovers all three paired edges of (3). A single one allows at most $n^2$ anchors since the two opposite endpoints must be neighbours of its endpoints. Therefore $\Omega_\delta(n^4)$ distinct grids admit all three additions. The use of *both* labels in the class of (3) is essential for the repeated $e$ in (4).

## 3. Gluing on two intersecting edges

Use an ordered pair of intersecting edges of each ordered grid as a root, always the same two positions. They span five points. There are $O(n^3)$ root choices. After removing the two edges, the four remaining edges have intersection graph $C_4$. Each contains one of the four noncommon vertices of the root and two additional vertices, with the latter shared along the cycle. Prescribe any one additional vertex in a specified position. The whole grid is then determined by propagation around the cycle, since a pair of vertices is in at most one cell. In particular every root has $O(n)$ completions, and $\Omega(n^3)$ roots have $\Omega(n)$ completions admitting (5).

For $k=2+4h+j$, $h\ge1$ and $0\le j\le3$, use $h$ such completions at one root. Retain the first $j$ cells of (5) for the first completion only. Require subsequent four-vertex sets outside the root to avoid all preceding vertices, including those in the optional cells. This loses $O_k(1)$ choices per step by the preceding determination. This gives $\Omega(n^{3+h})$ choices on $5+4h+j=k+3$ vertices. An unordered $k$-set has at most $O_k(1)$ descriptions, proving (2), even with exact span. The gluing step uses no further assumption on the boxes.

## 4. An elementary sufficient condition and group examples

Let $U$ be an ambient partial Latin square containing $E$, possibly $E$ itself. Assume $\nu_E\ge\gamma>0$. Suppose that the joint multiplicities in $U$ satisfy
$$
    \lim_{\eta\downarrow0}\limsup_n
      n^{-5}\sum_{a,s,e:\ m^U_a(s,e)<\eta n}m^U_a(s,e)=0.            \tag{6}
$$
In (6) the multiplicities and anchors are those of $U$. In particular it suffices that $O(n^4)$ triples $(a,s,e)$ are used in total. The same proof works if (6) only counts occurrences coming from $E$ and tests their load in $U$.

For a fixed $q$-colouring of $E$, choose one class $F$ with $\nu_F\ge\gamma/q^8$ by the one-slot reflection inequality [synchronized boxes §4](synchronized-boxes.md). By the own-shadow marking lemma there, $\sum_a|H_a(F)|\ge c(\gamma,q)n^5$. Every such occurrence persists with the same labels and anchor in $U$. Fix $\eta>0$ making the losses in (6) at most half this bound for large $n$. The remaining indices number at most $n^4/\eta$, since $\sum m^U\le n^5$. Cauchy gives
$$
                         J(F)\ge\eta c(\gamma,q)^2/4.               \tag{7}
$$
Thus the same colour satisfies (2) for every fixed $k\ge6$. The argument needs a positive lower bound on $J$ only in that class. Sections 5–6 prove a stronger conclusion when the input square itself has positive joint second moment. The elementary argument here also covers a different ambient square $U$.

For example, consider the complete group table written $L(x,u)=x^{-1}u$. At an anchor $((x_0,p_0),(u_0,z_0))$ put $g=p_0x_0^{-1}=z_0u_0^{-1}$. In its box all pairs are $(x,gx),(u,gu)$. Then
$$
                          D=x^{-1}u,\qquad C=x^{-1}gx\,D .
$$
For each $D$ the possible $C$ are indexed by the conjugacy class of $g$. Their multiplicities are all the centralizer size $n/|\mathrm{Cl}(g)|$. Hence (6) is tightness of the conjugacy class size of a uniform element. In the abelian case $m=n$ at every used index. Any positive-density subset of the full group table has positive $\nu$ by (6) of synchronized boxes applied in the full table (uniform slot load $n^3$). The group example explains the condition. Exact group tables have other methods available, and no claim of novelty there is made.

## 5. Composition in the source of a family of maps

[PROOF, provisional] The following argument does not assume (6). In fact
$$
   J(E)\ge\delta>0\quad\Longrightarrow\quad
   \exists E_*\subseteq E,\ |E_*|\ge c_\delta n^2,\quad
   \forall A\subseteq E_* \text{ with } |A|\ge\alpha n^2,\quad
                          J(A)\ge c_{\delta,\alpha}>0.               \tag{8}
$$
As usual $n$ is sufficiently large in terms of the fixed parameters. In particular every fixed finite colouring of $E$ has a single colour satisfying (2) for every fixed $k\ge6$. This hereditary assertion only concerns the dense region $E_*$.

**Extracting partial injections.** Beginning with (1), retain entries $m_a(s,e)\ge\delta n/2$. This retains total multiplicity at least $(\delta/2)n^5$, by the upper bounds before (2). For each $a$, the bipartite graph of these $(s,e)$ has maximum degree at most $2/\delta$ on either side since either single label has load at most $n$. Greedily colour the edges into $O_\delta(1)$ matchings. Take a matching of largest weight, using multiplicity as weight. Write it as $h_a:s\mapsto e$. The row and column pairs of the box define injections $f_a:x\mapsto p$, $g_a:u\mapsto z$. Write $S_a$ for the first projection of its retained paired edges. Thus
$$
 \sum_a |S_a|\ge c n^5,\qquad
 (x,s,u)\in S_a\ \Longrightarrow\
 (x,s,u),\ (f_a x,s,g_a u),\ (x,h_a s,g_a u)\in E.                 \tag{9}
$$
Here $c>0$ depends only on $\delta$. There are at most $n^3$ maps indexed by anchors. Importantly, for each $u,v$,
$$
                       \#\{a:g_a u=v\}\le n^2.                    \tag{10}
$$
Indeed the row endpoint of $a$ is adjacent to $(u,v)$ in the original paired graph and then the column endpoint is adjacent to that row. There are at most $n$ choices at each step. The proof below applies to any family (9) with this bound, even without the original boxes.

Take $E_*$ to be cells occurring in at least $cn^3/2$ of the $S_a$. Its size is at least $cn^2/2$. For the given $A$ replace $S_a$ by $S_a\cap A$, retaining $\sum|S_a|\ge\beta n^5$ with $\beta=\alpha c/2$. In (9) only the first cell is now required in $A$. We will force two further cells in $A$ by using the maps backwards.

**Combining two indices.** For a symbol $v$ and index $a$ define the matching
$$
      I_{a,v}=\{(x,s):(x,s,u)\in S_a,\ g_a u=v\}.
$$
Here $u$ is fixed if the matching is nonempty. Put $w_v(x,s)=\#\{a:(x,s)\in I_{a,v}\}$. This is at most $n^2$ by Latin uniqueness and (10). The total weight is at least $\beta n^5$, so for $\Omega_\beta(n)$ values of $v$ it is at least $\beta n^4/2$ at that $v$. Retain pairs of weight at least $\beta n^2/4$ at each such $v$, forming a graph $B_v$. Write $I'_{a,v}=I_{a,v}\cap B_v$. Then
$$
   \sum_a|I'_{a,v}|\ge\beta n^4/4,\qquad
   \sum_a|I'_{a,v}|^2\ge\beta^2 n^5/16 .
$$
Apply the [matching list lemma, marked octahedra §1](../marked-octahedra.md) at this $v$ with ambient graph $B_v$. It gives $\Omega_\beta(n^5)$ choices of $(b,x,s)$ for which $x,s$ are covered separately by $I'_{b,v}$ and $(x,s)\in B_v$. Each such pair has at least $\beta n^2/4$ choices of $a$ with $(x,s)\in I_{a,v}$. Summing over $v$ yields $\Omega_\beta(n^8)$ choices of $(a,b,x,s,u)$, since $v=g_a u$ and $(x,s)$ determines $u$.

Write $w=g_b^{-1}v$. The two coverings in the $b$-matching give cells $(x',s,w),(x,s',w)\in S_b$. The first has image $(f_b x',s,v)$ and the second has image $(x,h_b s',v)$ in $E$. Comparing with the two images at $a$ in (9) forces $f_b x'=f_a x$ and $h_b s'=h_a s$. Thus with
$$
               F=f_b^{-1} f_a,\quad G=g_b^{-1}g_a,\quad H=h_b^{-1}h_a
$$
the set $T_{ab}$ of source cells with these two coverings satisfies
$$
 (x,s,u)\in T_{ab}\ \Longrightarrow\
       (x,s,u),\ (Fx,s,Gu),\ (x,Hs,Gu)\in A,\qquad
                \sum_{a,b}|T_{ab}|=\Omega_\beta(n^8).             \tag{11}
$$
All needed evaluations of the three partial injections are defined. Note that the two coverings need not use the same edge of $I_{b,v}$. Requiring that would lose a power of $n$.

## 6. Returning to the joint second moment

There are $\Omega_\beta(n^6)$ pairs $a,b$ with $|T_{ab}|=\Omega_\beta(n^2)$. In each $XZ$ projection of $T_{ab}$ take all ordered rectangles, with repetitions allowed. By two applications of Cauchy there are $\Omega_\beta(n^4)$ of them per selected pair. In particular there are at least $\lambda n^{10}$ total records for a constant $\lambda>0$ depending on $\beta$.

Fix the first corner $(x_0,u_0)$. The paired edge
$$
             a'=((x_0,Fx_0),(u_0,Gu_0))
$$
is a valid anchor in $A$. The opposite corner $(x,u)$ gives a marked paired edge in its box in $A$ with joint labels $(s,Hs)$ by (11). The two remaining corners furnish the required adjacencies. Every fixed $a'$ is compatible with at most $n^5$ pairs $(a,b)$. Indeed choose $a$ in at most $n^3$ ways. The identity $g_b(Gu_0)=g_a u_0$ then allows at most $n^2$ choices for $b$ by (10), since $Gu_0$ is part of $a'$.

For fixed $(a,b,a')$ the opposite corner therefore uses at most $n$ joint classes, one for each $s$. If $m^A_{a'}(s,Hs)<\eta n$, this class costs at most $\eta n$ records, since the two corners determine the rectangle. Summing over at most $n^3$ anchors $a'$ and the compatible pairs shows that all such small classes together cost at most $\eta n^{10}$. Set $\eta=\lambda/2$. A fixed marked occurrence at $a'$ can be obtained from at most $n^5$ pairs, with no remaining choice. At least $(\lambda/2)n^5$ marked occurrences in $A$ thus lie in classes of size at least $(\lambda/2)n$. This proves $J(A)\ge\lambda^2/4$ and (8).

This step separates the two projections used in the proof. In (9) the extra images may leave $A$. It is only after the two inverse images in (11) have been obtained that all the anchors, adjacencies, and marks are taken in $A$.


## 7. A directed graph test on ordinary six-edge grids

[PROOF, provisional] The following test starts without the paired boxes. Write $P_s x=u$ for $L(x,u)=s$ and $T_s$ for its partial inverse. Fix distinct $t,v\in Z$. Use a directed graph on rows, defining
$$
     b_x=L(x,t),\quad p_x=T_{b_x}v,\qquad
     s_y=L(y,t),\quad e_y=L(y,v).
$$
Insert $x\to y$ precisely when all four entries for these roles exist and
$$
                            P_{e_y}x=P_{s_y}p_x.                   \tag{12}
$$
Call the common value $z$. This is precisely an ordered grid (4) with $p=p_x$, $b=b_x$, $s=s_y$, $e=e_y$, including possible degeneracies. Undefined values never contribute edges. There are $O(n^3)$ arcs with coincident rows, labels or columns over all $t,v$. For example, at fixed $t,v,x$ the only row coincidences have $y=x$ or $y=p_x$. The only label coincidences are then of the same kinds by Latin uniqueness. The case $z=t$ forces $e_y=b_x$, and $z=v$ forces $s_y=b_x$.

If there are $\Omega(n^5)$ ordered transitive triples
$$
                         x\to r,\quad r\to y,\quad x\to y         \tag{13}
$$
summed over $t,v$, then $J(E)$ is bounded below. In particular this gives the fixed finite colour version of (2) without a colour condition on (13).

To see this retain as index the quadruple $a=(x,p_x,s_y,e_y)$ satisfying (12). There are at most $n^3$ indices by choosing $x,p_x,s_y$. Write it as $(x,p,s,e)$ and define partial injections
$$
     g_a(t)=P_{L(x,t)}p,\qquad
     f_a(r)=T_s(P_e r),\qquad h_a(l)=L(x,P_l p).                   \tag{14}
$$
At a transitive triple take $l=L(r,t)$. We have $g_a(t)=v$, $f_a(r)=p_r$ by the second arc, and $h_a(l)=e_r$ by the first arc. Consequently
$$
                    (r,l,t),\ (f_a r,l,v),\ (r,h_a l,v)\in E .
$$
Each index and source cell recover $t,v,x,r,y$, using $y=T_s t$. At fixed $t,v$ there are at most $n^2$ indices with $g_a t=v$, by choosing $x,s$ and recovering $p,e$. Thus (9)–(10) hold and §§5–6 apply. Conversely a pair of rows appearing frequently as endpoints of a directed two-step path alone need not supply the closing arc used in this count.

A useful extension replaces the arc $x\to y$ in (13) by a prescribed alternating walk of odd length $2d+1$ from the left copy of $x$ to the right copy of $y$ in the bipartite graph of (12). Require $\Omega(n^{5+2d})$ choices in total for fixed $d\ge0$. Use as index the sequence of $2d+2$ pairs along the walk, alternating $(x_i,p_{x_i})$ and $(s_{y_i},e_{y_i})$. The first pair has at most $n^2$ choices and each successive pair at most $n$ by (12), in either order. Recover all walk vertices once $t$ is known. At fixed $t,v$ at most $n^{2d+2}$ such indices can contribute, since each pair is determined by one row. Use the same maps (14) at the endpoints. To apply the preceding proof one may downsample the indices as follows. Keep each nonempty index independently with probability $n^{-2d}$. For $d>0$ the count has expectation at most $n^3$ and the number mapping each $t$ to a specified $v$ has expectation at most $n^2$ (restrict $g_a$ to the symbols actually used). Chernoff bounds and a union bound give simultaneous caps $2n^3,2n^2$ with probability tending to one. The total source mass has expectation $\Omega(n^5)$ and variance $O(n^7)$ since each weight is at most $n^2$. Thus some sample retains the required order. Remove the constant factors in the caps by partitioning the indices into a bounded number of classes with the required caps, or allow those factors throughout §§5–6. For example, a further independent uniform partition into eight classes respects both caps with probability tending to one, and one class retains at least an eighth of the weight.

[UPDATE] A positive total arc count at scale $n^4$ supplies grids of the correct order. [Grid transfer §§2–3](grid-transfer.md) now implies positive $J$ from this alone, hence also the transitive count (13) by §8. The argument recombines arrays at fixed outputs before constructing the two compatible roles. Positive ordinary octahedron density alone is insufficient by §9.


## 8. Equivalence, tournaments and changes of axes

[PROOF, provisional] Conversely $J(E)\ge\delta>0$ implies that for every fixed tournament on $h\ge2$ vertices, there are $\Omega_{\delta,h}(n^{h+2})$ ordered realizations in (12), summed over $t\ne v$. No nonedge requirement is made. In particular **positive normalized transitive triple count in (13) is equivalent to positive $J$**, in the sense of lower bounds on sequences. By (8) both are inherited on the dense region and suffice for the arbitrary fixed colour conclusions.

Indeed take $\Omega_\delta(n^3)$ indices with dense $S_a$ in (9). Drop diagonal anchors, at most $n^2$. For the others $g_a t\ne t$ on the domain by Latin uniqueness. At each $a$ apply [tournament lifts §1](../tournament-lifts.md) to the $XY$ projection of $S_a$, using the matchings of constant symbol $t$. Each cell has list load one and the squared matching lengths sum to $\Omega_\delta(n^3)$ by Cauchy. There are $\Omega_{\delta,h}(n^{h+1})$ choices of $t$ and distinct rows at $t$ realizing the tournament by actual crossed cells in $S_a$.

Set $v=g_a t$. For a required arc $x\to y$, put $s=L(y,t)$. We have $p_x=f_a x$ and $e_y=h_a s$ by the two images of the cells at $t$. The tournament test in the projection supplies $(x,s,u)\in S_a$ for some $u$. Its two images give
$$
                  P_{e_y}x=g_a u=P_s p_x,
$$
as required by (12). The number of indices for a specified $t,v$ is at most $n^2$ by (10), proving the claim. The matching theorem is applied *before* projecting to the graph in (12). We do not obtain its tournament assertion for arbitrary directed graphs of positive density.

The positivity criterion is also invariant under permuting $X,Y,Z$. In (9) the maps $f_a$ satisfy the analogue of (10) by interchanging row and column endpoints. Each prescribed $h_a s=e$ occurs in at most $2n^2/\delta$ selected maps. Indeed it requires $\delta n/2$ occurrences, while there are at most $n$ marked paired edges in the whole paired graph with $D=s,C=e$ (choose the first row), each in at most $n^2$ boxes. Hence all three maps and their inverses have the needed load bound up to constants. Choose any one of the three cells in (9) as the new source. For example starting at $(f_a x,s,g_a u)$ the other images change the shared row coordinate by $f_a^{-1}$ and respectively change the symbol by $g_a^{-1}$ or the label by $h_a$. The case of the third cell uses $h_a^{-1}$ on the shared label coordinate. Renaming parts and interchanging the two targets provides (9)–(10) in each order. Constant factors in (10) only change the constants in the final count (or downsample as in §7). This is an assertion about positivity, not exact equality of the different finite statistics.

A numerical sufficient condition follows as well. If $d_t$ is the number of cells at $t$ and $a_{tv}$ is the number of arcs of (12) between distinct vertices, then
$$
      \sum_{t\ne v}\big(a_{tv}-d_t^2/2\big)_+=\Omega(n^4)
                       \quad\Longrightarrow\quad J(E)=\Omega(1).   \tag{15}
$$
In a loopless directed graph on $d$ vertices with $a$ arcs and $T$ ordered transitive triples, summing the outdegree sums at the two ends of each arc gives at most $ad+T$ by common outneighbours. Use common inneighbours for the other sum. Consequently $4a^2/d\le\sum_i(d_i^++d_i^-)^2\le2ad+2T$ for $d>0$. Thus $T\ge(a-d^2/2)_+^2/n$ when $d\le n$. Sum and apply Cauchy to obtain (13). This threshold is a sufficient test, with no assertion of sharpness for graphs coming from Latin squares.


## 9. Why ordinary octahedron density alone cannot give the six-edge exponent

[PROOF, finite classification and counterexample] Let $N_6$ count all unordered sets of six cells on at most nine points in a partial Latin square. Write $I$ for the number of intercalates (a complete $2\times2$ with just two labels), $K$ for nine-point grids and $P$ for nine-point triangular prisms, classified by their edge intersection graphs. Then
$$
                        0\le N_6-K-P=O(n^3+nI).                    \tag{16}
$$
This distinguishes the two kinds of cubic intersection graph from configurations with a degree-one vertex.

First count five cells on at most eight points. The two smallest part sizes have product at least five, so the sizes must be $2,3,3$. In the first two parts this is a $2\times3$ rectangle with one position omitted, with three labels each occurring at most twice. The two repeated labels each give an arrow from the column where that label occurs in the first row to its column in the second row. There are no loops and all indegrees and outdegrees are at most one. A directed path of length two allows $O(n^3)$ choices, since the two rows and the first column determine both further columns. A two-cycle gives an intercalate, with $O(n)$ choices for the remaining column. Part permutations change the count by a constant and preserve the definition of an intercalate.

If a selected six-set has a vertex of degree one, deleting its incident edge leaves five cells on at most eight vertices, hence on exactly eight. The deleted edge has two old vertices and there are only constantly many ways to restore it by linearity. With no leaf there are at most nine vertices. If some part has size at most two, the degree counts and part sizes need a separate check. For size one there are at least six vertices in each other part. For size two, both other parts have size at least three. They must each have size exactly three as the minimum degree is two. Thus we have a complete $2\times3$ rectangle and deleting any cell leaves five on eight, so again there are only $O(n^3+nI)$ possibilities. Otherwise there are exactly three vertices per part and all degrees are two. The edge intersection graph is a simple cubic graph on six vertices. Its complement is either a six-cycle or two triangles. This gives a triangular prism or $K_{3,3}$, proving (16).

For the complete table $L(x,u)=x^{-1}u$ of a finite group of order $n$, write $c(g)$ for the centralizer size, $i$ for the number of solutions of $a^2=1$ including the identity, and $Q=\#\{(a,b):a^2=b^2\}$. Then
$$
 \begin{split}
 J&=n^{-2}\sum_g c(g)=\Pr[ab=ba],\qquad \nu=1,\\
 I&=n^2(i-1)/4,\\
 K&=\frac{n^2}6\sum_{g\ne1}(c(g)-2),\\
 P&=\frac{n^2}2\big(Q-n-2(i-1)\big),\qquad i^2\le Q\le n^2 J.       \tag{17}
 \end{split}
$$

The first line follows from §4 by summing the squared class sizes in each box and then averaging over the uniform shift. In an intercalate choose the first row and first symbol, then a nonidentity involution taking the first row to the second by left multiplication. It takes the first symbol to the second as well. This counts each intercalate four times.

In (12) one has $p=vt^{-1}x$. The required equality reads $xy^{-1}v=vt^{-1}xy^{-1}t$, so $xy^{-1}$ commutes with $g=vt^{-1}$. Fix $t,x$ and a nonidentity $g$. Of the $c(g)$ choices for $y$, delete $y=x,p$. Each grid occurs six times since the order of its three rows determines which two share each column, and every row pair shares exactly one column. The six occupied positions form a six-cycle on rows and columns. The repeated labels must link opposite edges of that cycle since the two independent classes in the intersection graph are the two alternating matchings. Thus the label pattern is exactly (4).

For a prism the two triangles have a common outer triple $(a,b,c)$, with each represented by
$$
                         (a,s,t),\quad(r,b,t),\quad(r,s,c).
$$
Indeed the three shared vertices in a loose triangle occupy different parts, and each edge has one remaining vertex. The three edges between the triangles in the intersection graph identify precisely those remaining vertices. In the group, $t=as$, $r=asb^{-1}$ and $b^{-1}a^{-1}c=(b^{-1}s)^2$. Thus two representations at a common triple have $n^2 Q$ ordered choices before exclusions. Equal roots of the square equation cost $n^3$ choices and pairs with exactly one identity root cost $2n^2(i-1)$. Two distinct nonidentity roots give different internal vertices in every part, with no internal vertex equal to the corresponding outer vertex (equality would force $s=b$). Divide by two for the order of the triangles. Finally writing $a=gb$ gives $a^2=b^2$ exactly when $bgb^{-1}=g^{-1}$. There are at most $c(g)$ such $b$ for each $g$. The lower bound on $Q$ uses the fibre of the identity.

In particular in full group tables $N_6=\Omega(n^4)$ along a sequence if and only if $J$ is bounded below. For $G=S_3^m$, $n=6^m$, we have $J=2^{-m}$, $i=4^m$, and $Q=18^m$, by independent coordinates. Equations (16) and (17) give
$$
                    N_6=\Theta(n^3 4^m)=o(n^4),\qquad \nu=1.        \tag{18}
$$
For the lower bound add a third symbol to any intercalate, keeping the two rows, at a cost of at most three new points. A resulting six-set has only constantly many possible distinguished intercalates. Thus even a one-colour host of maximal ordinary octahedron density need not satisfy the $k=6$ exponent in (2). This concerns the order of supersaturation and gives no counterexample to existence or to an $\Omega(n^3)$ lower bound.

## 10. Transfers and the unresolved two-label test

For the setting of [synchronized boxes §11](synchronized-boxes.md), suppose $\Omega(n^{t-2})$ roots admit partial Latin projections with $J$ bounded below, using at most one triple per link block. Then for fixed finite colourings and each fixed $k\ge6$ some colour has
$$
     \Omega\big(n^{t+\lfloor(k+2)/4\rfloor}\big)
     \quad k\text{-sets on at most } (r-t)k+t+1\text{ points}.        \tag{19}
$$
This follows by (8), (2) and the bounded multiplicity of the roots of a fixed block set. In particular this applies to affine $S(2,5,5^m)$: retain one ordered pair $x,u$ of different points on each line and use its midpoint as label. Partition the point set into three classes randomly and retain triples in the indicated classes. The expected number is $1/27$ times the number of lines, hence $\Omega(n^2)$. The full midpoint table is an isotope of an abelian table by independent bijections of parts. It satisfies (6), and its dense subsets have positive $\nu$ by the slot inequality. Apply §4. This argument is specific to the indicated projections.

[CONDITIONAL] For the branch $J=o(1)$ consider a split marked box as in §2, now retaining all labels. Use row abbreviations $i=(x,p),j=(y,q)$ and column abbreviations $U=(u,z),V=(v,v'),W=(w,w')$. Seek
$$
 (i,U),(i,V),(j,V),(i,W),(j,W)\in H_a,\qquad
       D(i,U)=D(j,V)=s,\qquad C(i,U)=C(j,W)=e.                      \tag{20}
$$
Use $i\ne j$. Each record is specified within the box by $i,j,U$, by properness. If $V=W$ we are in (3). Otherwise all three columns are different, and with $b=D(i,V),c=D(i,W),d=D(j,W)$ the actual cells include
$$
 \begin{array}{c|ccccc}
       &v&w&z&v'&w'\\\hline
    x  & b&c&e&\cdot&\cdot\\
    y  & s&d&\cdot&\cdot&e\\
    p  & \cdot&\cdot&s&b&c\\
    q  & \cdot&\cdot&\cdot&s&d
 \end{array}
$$
giving eleven cells on at most fourteen vertices. One may add $(x,s,u)$ and either or both crosses at $(x,v'),(x,w')$, each costing at most one vertex. For $\Omega(n^6)$ anchored records with $V\ne W$ in a single square this gives $\Omega(n^4)$ unanchored sets at each size 11 through 14. Indeed the table recovers $u$ from $x,s$ and so fixes the paired edges up to a bounded choice, with at most $n^2$ anchors.

The obstacle is simultaneous return to row $i$. For each of $D,C$ alone graph removal gives many triples $i,j,U$ with its required return. Those two subsets of the triples need not intersect by cardinality alone. We do not claim (20) for general positive ordinary octahedron density. In particular, absence of aligned label pairs must not be used to eliminate the unequal-column case.

## 11. Finite checks

[DATA] [check_joint_box_labels.py](check_joint_box_labels.py) uses seed 1157237, exact integer arithmetic and the paired graph constructor of the previous test. It checked 43 host/restriction pairs, including 999 group anchors, 108,560 aligned triangles, 3,714 ordered grid records after anchor removal (summed across hosts), 814 numerical threshold tests, 48,050 transitive-triple records allowing repetitions, 1,428,094 alternating walks, and 15,917 transferred transitive triples. On the full groups and the small restrictions it compared the endpoint and inverse-map definitions for 284,150 ordered pairs of map indices, 8,336,548 source occurrences and 360,227,878 returned rectangles with weights for identical maps. It checked the optional cells and gluing in the cyclic group of order 43. It also enumerated 4,080,776 six-cell subsets of the cyclic tables of orders 2 through 6 and the symmetric group of degree three. For $S_3$ it found $I=27$, $K=12$, $P=108$ and 2,268 other qualifying sets. These checks test the bookkeeping, not graph removal or the asymptotic implications.

A separate artificial split box using two column orderings of the $S_3$ table gave 576 checks of the unequal-column construction and its additions in (20). It tests the displayed implication only.
