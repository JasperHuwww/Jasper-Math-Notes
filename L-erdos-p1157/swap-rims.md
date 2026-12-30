# Even cycles between the two neighbourhoods of a swap

[PROOF, provisional hand proof] The four-cycle in the auxiliary graph here gives the eighteen-arm configuration in [chord trees §7](chord-trees.md). Longer even cycles lower the sufficient rank. We also obtain all sizes in a growing interval with **no power assumption on the rank**. We still need the vanishing reversal or a direct supply of repeated turns.

## 1. Input and main bounds

Work in a positive-density partial Latin square $U\subset E$ of order $n$. As in [correlated six §1](correlated-six.md), assume $\min C(E)=o(n^3)$ and $K_3(X,Z;Y)=o(1)$. Use a subsequence of fixed-mode convergence there. Put $J=1+j_U(\kappa)\to\infty$ at sufficiently small fixed $\kappa>0$. Constants below may depend on the density floor and the limiting profile. Write $A_e$ for the number of unordered sets of $e$ distinct cells using **exactly** $e+3$ vertices. Uniformly, we may compute $A_e$ inside any $U'\subset U$ of size at least $|U|/2$, using the original $J$.

* For any fixed integer $k\ge2$ and $J/n^{1/k}\to\infty$, every fixed $e\ge8k+2$ satisfies
$$
             A_e=\Omega_e(n^3 J^{\lfloor(e-2)/4\rfloor}).              \tag{1}
$$
In particular for $J\ge n^\eta$ with fixed $\eta>0$ all sufficiently large **fixed** sizes work.
* Without a rate for $J$, there are constants $a,c>0$ such that simultaneously for all integers
$$
  100+30\,\frac{\log(2n)}{\log J}\le e\le cn,\qquad
               A_e\ \ge\ \frac{a n^3}{e^2}\,J^{(e-7)/12}.             \tag{2}
$$
In particular the lower endpoint is $o(\log n)$. The same lower endpoint works for existence on **at most** $e+3$ vertices all the way to $e=|U'|$.

Either result permits cell-disjoint packing for any prescribed sequence of sizes in its range of total size at most $|U|/2$, by successive use on the remaining subtable. For (1) use a fixed finite set of sizes or the uniform extension in §4. None of the estimates guarantee a four-cell configuration.

## 2. A dense family of local graphs

For positions $q=(a,b),p=(u,v)$ a swap of letter $x$ uses the two arms
$$
                    (a,v,x),\quad (u,b,x).
$$
All swaps below use actual cells of $U'$. At a fixed position, the neighbour rows, neighbour columns and letters are each injective functions of the incident swap. Work with the following family of turns $q,p,i$ with $i=(d,s)$.

1. Both swaps $qp,ip$ exist, with the three rows and the three columns distinct.
2. The cells $q,i$ and $(d,b)$ are occupied. Their three symbols are distinct from each other and from both swap letters.
3. There are $\Omega(n^4)$ such ordered turns in the family. For each of its ordered pairs $(q,i)$ there are at least $\zeta J$ different choices of $p$ in this family, for a fixed $\zeta>0$.

This input follows by taking the two-leaf case of [chord trees §§1–4](chord-trees.md) with the order giving $(d,b)$, or [chord chains §1](chord-chains.md). For uniformity over deletions, use the fixed tail projection at $j_U(\kappa)$ in chord trees §4. The occupied endpoints lie in $U$, and discarding large projections costs at most $4\kappa n^3/\gamma^2$ moves at the density floor for $U'$. The subsequent key count and thinning use this same $J$. The rest of the proof only uses 1–3.

Fix an ordered swap $qp$, called the central swap. Make a bipartite graph with left vertices the $i$ above and right vertices $j$ that are neighbours of $q$. Put the edge $ij$ in the graph if both $q,p,i$ and $q,j,i$ are in the family, with $p\ne j$. Thus
$$
               qp,\quad pi,\quad ij,\quad jq                         \tag{3}
$$
are four swaps. There are $\Omega(n^3)$ central swaps with at least $\zeta' n$ distinct left vertices for a constant $\zeta'>0$, since each has at most $n$. At each of these centres every left degree is at least $\zeta J-1$.

We may restrict each graph to $\Omega(nJ)$ edges as follows.

* All four positions in (3) have distinct row coordinates and distinct column coordinates. This follows from the two turns and injectivity at $q$.
* We want four different swap letters at each edge. Adjacent ones differ automatically. For a fixed $i$, prescribing the letter of $ij$ or of $qj$ excludes at most one $j$ each. Thus opposite equalities cost at most two edges per left vertex. The three completion symbols in 2 already avoid all four swap letters.
* Independently colour rows and columns each with two classes for left and right, and symbols with six classes for $qp,pi,qj,ij$, the two completions at $q,i$ together, and the completion at $(d,b)$. Require the indicated classes at each edge, using the row and column restrictions only at $i,j$. The expected surviving fraction is bounded below by an absolute constant. Fix a choice attaining at least that fraction.

In the resulting graph $G_{qp}$, any selected vertices of positive degree have distinct row and column coordinates, also distinct from the central coordinates. The letters on the edges $pi$ and $qj$ (the spokes) are all distinct, and the letters on $ij$ (the rim) give a proper edge colouring disjoint from the other roles. The completions $(d,b)$ are distinct in symbol over **all** left vertices by injectivity at $b$. There are at most $n$ vertices on each side.

## 3. Counting injective even cycles

Here is the finite counting input. For a bipartite graph on at most $2n$ vertices with $\Omega(nJ)$ edges and any proper edge colouring, there are $\Omega_k(J^{2k})$ ordered simple $2k$-cycles with all colours different if $J/n^{1/k}\to\infty$. We give the argument for the degree and colour conditions used here, following the weighted walk comparison in [ordered conflicts §1](ramsey/ordered-conflicts.md), which gives the earlier literature attribution there.

Prune vertices of degree below $m=c_0J$ for a sufficiently small constant $c_0$ so edges remain. Set $P_{xy}=1/\sqrt{d_xd_y}$ on edges and zero elsewhere, with $d$ the remaining degrees. Let $T_s=\operatorname{tr}|P|^s$ using the spectral absolute value. Then $T_{2k}\ge1$, $T_2\le2n/m$, and
$$
                    T_{2k-2}/T_{2k}\le(2n/m)^{1/(k-1)}
$$
by interpolation between $2$ and $2k$, also at $k=2$.

Bound the weight of walks with a repeated vertex or repeated edge colour. Specify a step $y\to x$ and a direction round the walk so the next $k$ steps from $x$ contain a repetition of $y$ or of that step's colour. Every bad walk has such a designation, taking the shorter cyclic separation and choosing the step leaving the first occurrence for a vertex repetition. Write $\pi$ for the $k$-step path from $x$ to $z$, with product weight $w_\pi$. At fixed $\pi$ at most $2k$ neighbours $y$ can cause the event by proper colouring. Let $I$ be the indicator, $H_{xz}=(P^k)_{xz}$. The indicated weight is
$$
         \sum_{x,z,\pi,y}w_\pi P_{xy} I(P^{k-1})_{zy}.
$$
By Cauchy its square is bounded by the product of the sums with common factor $w_\pi P_{xy} I$ and respective extra factors
$$
     H_{xz}\sqrt{d_y/d_x},\qquad
     ((P^{k-1})_{zy})^2\sqrt{d_x/d_y}/H_{xz}.
$$
The first sum is at most $(2k/m)T_{2k}$ by summing $y$, then $\pi$. The second is at most $T_{2k-2}$ by dropping $I$, summing $\pi$ to cancel the positive denominator and using $\sum_x P_{xy}\sqrt{d_x/d_y}=1$. Summing over the $4k$ designations loses at most
$$
            4k\sqrt{2k/m}\,(2n/m)^{1/(2k-2)} T_{2k}
                   =o(T_{2k}).                                      \tag{4}
$$
Each walk has weight at most $m^{-2k}$. This proves the claimed count, with half available starting on the left.

## 4. Fixed sizes

Keep one of the cycles in §3, the $2k$ spokes and $qp$. For every swap retain its two arms. There are $2k+2$ grid positions with distinct coordinates, and $4k+1$ different letters. This gives
$$
      8k+2\ \text{cells on}\ 2(2k+2)+(4k+1)=8k+5\ \text{vertices}.
$$
For the first left vertex $i$ we may add zero to three of the completion cells in §2.2, each introducing exactly one new vertex.

For $b_0=\lfloor(e-8k-2)/4\rfloor$ attach $b_0$ more centres to this same pair $q,i$. Each contributes four arms and four fresh vertices, its two coordinates and the two letters. The eligible centres from §2.3 are injectively indexed by each coordinate or letter, and each avoids the three completion symbols. The number of forbidden centres after $t$ choices is $O(k+t)$. For all $b_0\le c_1 J$ with $c_1>0$ small enough, there are at least $(c_2J)^{b_0}$ ordered choices for some $c_2>0$. Use $e-8k-2-4b_0$ completions. All arms are different because their ordered row-column pairs refer to different oriented edges among positions with distinct coordinates.

There are at most $e^{8k+5}$ ways to identify the original arms in order and the at most three completions. These determine the initial positions, central swap and ordered cycle. The remaining arms are uniquely grouped into four-arm lists by pairing the two fixed rows of $q,i$ at each new column and matching their letters to the other arms. Hence, uniformly for the indicated sizes,
$$
             A_e\ \ge\ \frac{c_k n^3 J^{2k}(c_2J)^{b_0}}
                                  {e^{8k+5} b_0!}.
$$
This gives (1). The $k=2$ instance uses the same complete bipartite graph on two sets of three positions as chord trees §7. Here the number of cycles at longer lengths only needs the pair multiplicity.

## 5. Repeated rim letters and a growing interval of exact sizes

In this section we use no injective-cycle estimate. Retain the graph $G_{qp}$ of §2 and keep each rim edge independently with probability $J^{-1/2}$. With probability at least $1/2$ at least $c_3 n\sqrt J$ edges survive for an absolute-in-$n$ constant $c_3>0$ by the variance bound. Prune vertices of degree below $m=\lfloor c_3\sqrt J/4\rfloor$. At least $(c_3/2)n\sqrt J$ edges remain. Keep the unpruned spoke lists available as isolated vertices. We will not require a linear number of nonisolated vertices in the pruned graph.

In the original graph before sampling the left list has linear size uniformly. Indeed one can ensure this at the palette step of §2 by weighting each surviving edge by the reciprocal of its pre-colouring left degree, after dropping the at most two conflicts. The expected total weight is $\Omega(n)$. Keeping that much weight also keeps $\Omega(nJ)$ edges by the minimum left degree before colouring. Fix this choice from now on. Use the resulting **original left list** even when a particular left vertex has no sampled rim edges. Both its spoke and its completion at column $b$ are still valid. No lower bound on the number of nonisolated vertices after sampling and pruning will be used.

Here are the combinatorial details. Every component of the pruned graph has a simple cycle of length at most
$$
             g=2\lceil\log(2n)/\log(m-1)\rceil+2.
$$
Otherwise nonbacktracking paths of length at most $g/2$ from a vertex would form a tree on more than $2n$ vertices. Order the edges one component at a time. Start with such a cycle, then add a spanning tree off it, then the remaining edges. In the first component if necessary add enough neighbours of one cycle right vertex immediately after the cycle to obtain at least five left vertices. This is possible since $m\ge5$ eventually. For every prefix of $r\ge g+4$ edges its incident vertices number at most $r$ and include at least five left vertices. Indeed a partial first cycle in a new component costs at most one more vertex than edge, absorbed by the surplus of any completed component.

Let $z_r$ be the number of distinct letters on these $r$ rim edges. Include every incident vertex, and pad with **isolated spokes** from the original left list until there are exactly
$$
                           t_r=2r-z_r
$$
vertices besides $q,p$. This is possible through $r\le c_5 n$ for fixed small $c_5>0$, since $r\le t_r\le2r$ and the original left list is linear. Include the $t_r$ spokes, the $r$ rim edges and $qp$. The number of arms and the total vertex count are
$$
             e_r=2+2t_r+2r,\qquad
             4+2t_r+1+t_r+z_r=e_r+3 .
$$
No two arms coincide even for repeated letters, by the distinct coordinates and simplicity of the position graph. The key is that each repeated rim letter pays for one more isolated spoke. As $r$ grows by one, $e_r$ grows by four or six. Up to five distinct completions at column $b$ of the left vertices fill every integer gap, each adding a fresh symbol outside all arm symbols. For large $n$, $\log(m-1)\ge(2/5)\log J$. Thus $e_{g+4}\le 100+30\log(2n)/\log J$ and the construction covers (2) for small $c>0$.

For a **fixed** central swap and the fixed palettes, a resulting cell set determines all its rim edges. The row and column classes determine which are the left and right coordinates, after excluding those of $q,p$. The cells of rim colour recover both arms of each edge by these coordinates and the chosen spokes, even if several letters agree. Indeed each noncentral row identifies one neighbour uniquely in the appropriate list, and likewise for each noncentral column. Therefore this set can occur only if at least $(e-7)/6$ particular rim edges survived. The probability of this is at most $J^{-(e-7)/12}$. The construction succeeds with probability at least $1/2$ at each fixed central swap. Sum over $\Omega(n^3)$ central swaps and divide by at most $e^2$ choices for their two ordered arms. This proves (2).

To get just the vertex upper bound for larger sizes, do not stop the edge ordering. Use the $r$ rim edges and only their incident vertices with their spokes. At most $r$ such vertices imply at most three more vertices than arms. Each subsequent edge adds zero or one new incident vertex except for the first edge of a fresh component, which adds two. Thus the number of arms increases by two, four or six. Again the five available completions fill gaps. This covers all sizes from the same lower endpoint through $3n$ for large $n$ since the pruned edge count is $\omega(n)$. For $e\ge3n$ any $e$ cells suffice.

## 6. Scope

For the power-rank test in (1), the sufficient condition in chord trees (5) may use $A n^{1/k}$ in place of $A\sqrt n$ for each fixed $A>0$, by the same lifted singular value comparison. The statements also apply with an arbitrary turn supply meeting §2.1–3, using its own diverging $J$, without reference to a reversal count. Thus absence of sets at a size in (2) rules out this particular route to vanishing reversals. The construction imposes no new condition on the branch with a positive signed six-cell count.

All the selected swaps have an integer realization if the rim letters are distinct and only the stated completions are used. Assign independent row labels $A_i$, a common difference $B$, columns $A_i-B$ and swap letters $A_i+A_j-B$. The optional diagonal or within-side completions at $q,i$ use the corresponding sums. The same assignments work for the extra degree-two centres of §4. In §5 repeated rim letters can impose additional equations. We have no contradiction from those equations here.

[DATA] [Finite checks](code/check_codex_swap_rims.py) on partial cyclic tables include 152,228 turn pairs and 35,809 opposite-letter exclusion counts. The weighted-walk check used exact fractions on 167,750 closed walks. Formal and additive constructions verified 4,168 exact sizes, including 564 prefixes with repeated rim letters and nine at the first edge of a fresh component. They check the bookkeeping only.

## 7. Keeping a triangle at every cell

For this strengthening return to the actual turn family from chord trees §4. A triangle here consists of three cells meeting pairwise at three different vertices. Every cell counted below belongs to such a triangle **entirely in the selected set**.

* At fixed $k\ge2$ with $J/n^{1/k}\to\infty$ we obtain, for every fixed $e\ge9k+3$, at least
$$
                       \Omega_e(n^3J^{2k+\lfloor(e-9k-3)/4\rfloor})
                                                                    \tag{5}
$$
sets on at most $e+3$ vertices. For $e\ge11k+1$ we can require exactly $e+3$ vertices, with the exponent $2k+\lfloor(e-11k-1)/4\rfloor$ on $J$.
* Without a rate for $J$, at
$$
             150+45\,\frac{\log(2n)}{\log J}\le e\le c n
$$
we obtain at least $a n^3 J^{(e-13)/18}/e^2$ such sets on **exactly** $e+3$ vertices. On at most $e+3$ vertices this construction extends through $e=3n$. All these claims allow the same half deletion in $U$ as §1.

Use §2 with the extra arm guaranteed by the chosen turn. Write $q=(a,b),p=(u,v),i=(d,s)$, with letters $x$ on $qp$ and $y_i$ on $pi$. For each left vertex $i$ we have two additional cells
$$
                   O_i=(w_i,b,y_i),\qquad L_i=(d,b,l_i).           \tag{6}
$$
Here $w_i$ is distinct from $a,u,d$ by the choice of turn. It cannot equal the row of the right vertex $j$ of a retained edge $ij$, since that would make $y_i$ the letter of $qj$. At the palette step use a third row class for $w_i$, retaining a constant fraction as before. The $w_i$ are distinct among themselves by the injectivity of $y_i$ and the matching at $b$.

Also require that $q$ have at least $\delta_1 n$ different swap neighbours in $U'$. Indeed the number of ordered central swaps with smaller degree is at most $\delta_1 n^3$, so a fixed sufficiently small $\delta_1$ suffices for the hub supply. This degree is required only before the palettes.

Use the central swap, the chosen rim graph and the spokes of all its vertices. Include the real cells at $q$ and each left vertex. Every swap touches exactly one of these positions in the position graph. Its two arms and that cell give a triangle. At each chosen $i$, optionally add $O_i$ and then $L_i$, in that order. In fact $O_i$ completes the triangle on $(u,b,x),(u,s,y_i)$, and $L_i$ completes the triangle on $O_i,(d,v,y_i)$. Each addition brings exactly one new vertex, first $w_i$, then $l_i$. The order matters. Here the colour separation in §2 keeps the new letter distinct from **all** real endpoint symbols even if some of those symbols coincide with one another.

For a simple rainbow $2k$-cycle this starts with $9k+3$ cells. The vertex count is $e+3-d_0$ where $d_0$ is the number of repetitions among the $k+1$ real endpoint symbols, counting each occurrence after the first. Since the symbol of $q$ differs from all the others, $0\le d_0\le k-1$. Further common centres in §4 give blocks of four new cells, all covered by the triangles of the two occupied endpoints. The options (6) at the first two left vertices cover all residues. This proves (5).

For exact size first attach $d_0$ extra neighbours to $q$ by isolated spokes. Each has two arms, three new vertices and a triangle with the cell at $q$, raising the excess by one. Avoid old rows, columns and letters, including those reserved for (6). Each exclusion costs at most one neighbour, so we may choose them deterministically. This takes at most $2(k-1)$ extra cells. Fill the remaining gap by §4 and (6). The number of four-cell blocks is at least $\lfloor(e-11k-1)/4\rfloor$. At fixed $e$ the role count is bounded, giving the exact version.

## 8. Exact growing sizes with triangle coverage

Use the sampled graph and edge order in §5, now without its padding. In a prefix let $t_L,t_R$ count incident vertices on each side, $t=t_L+t_R$, and $z$ count distinct rim letters among the $r$ rim edges. Let $s$ count different completion symbols at $q$ and the $t_L$ left vertices. Before any options (6) we have
$$
            3+2t+2r+t_L\ \text{cells},\qquad
            5+3t+z+s\ \text{vertices}.
$$
For $r\ge g+4$ the deficit from excess three is
$$
           d_0=(r-t)+(r-z)+(1+t_L-s)\ge0 .
$$
Attach exactly $d_0$ isolated spokes at $q$ as in §7. Here $d_0=O(r)$, and at each stage only $O(r)$ neighbours are forbidden, including those interfering with any of the options (6). Hence this works through $r\le c_6 n$ for fixed small $c_6>0$. These choices are made separately at each prefix. To keep the counting recovery below, exclude also any new spoke whose **column** is that of an old right vertex or whose **row** is that of an old left vertex, as already ensured by freshness.

The resulting size is
$$
                  e_r=5+6r-2z+3t_L-2s.                             \tag{7}
$$
It increases by at least four and at most nine since one edge introduces at most one left vertex and the number of different completion symbols increases only at such an introduction. The first size is at most $5+9(g+4)$, within the threshold in §7. Up to eight options (6) on four left vertices fill the gaps. They preserve exact excess and triangle coverage. For the upper-bound-only variant omit the isolated spokes. Sizes $3+2t+2r+t_L$ then increase by at most seven through the whole prefix order, reaching more than $3n$. This proves its existence assertion.

For the multiplicity estimate the extra spokes need not belong to the rim palettes. At fixed $qp$ remove the central rows and columns when reading the selected cells. Every added isolated spoke has both arms meeting a central row or column and introduces no other cell. Likewise all options (6) meet column $b$. Among the remaining cells only rim arms and real left completions are possible, and the rim palette distinguishes them. The original left rows and right columns determine their neighbours as in §5. Thus the recovered rim edges have all been sampled and $r\ge(e-13)/9$ by (7). The sampling proof gives the claimed count.

[DATA] [Coverage checks](code/check_codex_covered_rims.py) on addition in $\mathbb Z\times\mathbb F_2$ verified 102,787 internal triangles and 3,186 exact cell sets, including 177 prefixes with both kinds of repeated symbols. The test only checks the incidence and interpolation steps.
