# All prescribed tournaments of extra cells on a tree of swaps

[PROOF, provisional hand proof] We use [light moves](light-moves.md), [oriented stars](oriented-stars.md) and [chord chains](chord-chains.md). The last section gives an algebraic limitation even with the extra cells. This is separate from the reflected dyadic orders needed for the full interval lower bounds in chord chains.

## 1. Tree statement

Fix a tree $T$ of $d\ge1$ edges with a chosen bipartition $T_0,T_1$. Put $h=|T_0|$ and $t=\sum_j\binom{\deg j}2$. At each vertex $j$ prescribe **any** tournament of its neighbours. We write $i\to_j k$ for the specified ordering of a pair of neighbours. There is only one chosen ordering for each unordered pair.

Suppose $U\subset E$ has positive density bounded below and $\min C(E)=o(n^3)$. We may take the class $D\subset U$ of chord chains §1, or any positive-density subclass of it. There are $\Omega_T(n^{d+2})$ placements of the following actual cells in $D$:
$$
\begin{array}{ll}
 (a_i,b_k,x_{ik}),\quad (a_k,b_i,x_{ik}) & ik\in E(T),\\
 (a_i,b_i,z_i) & i\in T_0,\\
 (w_{ijk},b_i,x_{jk}) & i\to_j k,\\
 (a_k,b_i,h_{ijk}) & i\to_j k,\quad j\in T_1,\\
 (w_{ijk},b_j,h_{ijk}) & i\to_j k,\quad j\in T_0.
\end{array}                                                       \tag{1}
$$
Labels $x_{ik}=x_{ki}$ are indexed by undirected edges. Apart from the stated reuses, vertices are distinct in each part. Thus there are
$$
         2d+h+2t\ \text{cells on}\ 3d+2+h+2t\ \text{vertices}
                                                                    \tag{2}
$$
with the same order of count for distinct edge sets. In particular a star with $d$ leaves as $T_0$ gives $d^2+2d$ cells on $d^2+3d+2$ vertices, including one real cross of the leaf positions for every pair, in an arbitrary tournament. The other position supplied by each turn carries a prescribed repeated letter.

Write $q_i=(a_i,b_i)$. Between any two nodes at distance $s\ge2$ the ambient swap path multiplicity is $o(n^{s-1})$. When $N(E)=o(n^3)$ we can also require the positions on $T_1$ to be missing in $E$. Under $K_3(X,Z;Y)=o(1)$ we may require the two-step comparisons of [light chains (3)](light-chains.md) at **every** turn and the negative bound on every step.

There is also a replacement conclusion in the latter case. Use the fixed-mode subsequence of correlated six and $J=1+j_U(\kappa)$ for a sufficiently small fixed $\kappa>0$. At each turn $i\to_j k$, fix all positions in the two components of $T-j$ containing $i,k$. There are at least $cJ$ different choices of $q_j$, each with at least $c n^{r}$ extensions in the final family, where $r$ is the total number of nodes of the remaining components of $T-j$. Constants can depend on the fixed tree, density floor and profile. We allow all extra cells meeting the changed data to be recomputed.

## 2. Arbitrary dense families at one centre

Work with the bipartite graph in chord chains §2. Choose any family with density bounded below in $n^3$ units. Use either side as the centre, fixed now. Let $\mathcal M(u,v,x)$ mark the move at $(u,v)$ of letter $x$ for this family. At each fixed $v$ form the **auxiliary table**
$$
               (x,r,u),\qquad \mathcal M(u,v,x)=1,\quad r=M_xu .
$$
This is a permutation of a subtable of $D$. A positive fraction of $v$ have density bounded below. Apply oriented stars to this table, with $u$ as the common letter of a star of size $k$. For each desired order $i\to_j l$ require the occupied cross $(x_{jl},b_i)$ of two diagonal entries $(x_{ji},b_i,u),(x_{jl},b_l,u)$. The theorem gives $\Omega(n^{k+2})$ choices in total. The cross gives $w$ with $M_{x_{jl}}w=b_i$ and $\mathcal M(w,v,x_{jl})=1$. At centre side 1 its image $(a_l,b_i)$ is occupied. At centre side 0 the position $(w,v)$ is occupied. This proves all extra incidences of (1). The star positions determine the letters and extras. The size-one assertion follows just by counting marked edges.

In the vector version we may at once require the positive neighbour Gram comparisons at every pair. Indeed each neighbour vector $R(V_xq)$ has projection at least $\gamma$ along the normalized $-R(q)$, by the initial edge restriction. Use the perpendicular covariance and two fixed cutoffs of light moves §2. Remove edges with intermediate squared norm above $\gamma^2/8$, which leaves at least half the edge density if the first cutoff is large enough. Thin to a frequent leading bin in the coordinates at the centre, leaving a fixed density independent of the second cutoff. Apply the auxiliary table argument to this family. Each tuple $(q,x,y)$ at a prescribed pair has load at most $n^{k-2}$, so for a large enough second cutoff the tail errors above $\gamma^2/4$ at any pair cost less than half the star count. This gives inner products at least $\gamma^2/2$. The actual common-probe surplus follows by [correlated six (2)](correlated-six.md) with the same load bound. All this is uniform in the positive-density family for any fixed density floor by taking a subsequence of any contrary choices.

## 3. Gluing stars and enforcing distinctness

Root the tree at any vertex and let the maximum depth be $l$. Start with the graph of §2 of density at least $\delta$. Construct nested families $\mathcal F_0\supset\cdots\supset\mathcal F_l$ as follows. At a stage remove edges which in **any** prescribed incident role belong to fewer than $\zeta n^{k-1}$ accepted stars of the corresponding size $k$ within the preceding family. This includes each choice of centre side and role used by the rooted tree. The constant $\zeta$ can be chosen so the total loss over all stages is at most $\delta n^3/2$. Indeed, for each of the finitely many stages and roles allocate a fixed equal share of this budget. If the bad family for a role exceeds the share, apply §2 just to that family. Its lower count in units $n^{k+2}$ exceeds $\zeta$ for a sufficiently small choice made in advance, a contradiction after summing at the specified edge. In the vector version take the fixed Gram thresholds of §2, independent of the family density.

Use §2 at the root on $\mathcal F_l$. At each nonroot node of depth $m$ its incoming edge belongs to $\mathcal F_{l-m+1}$. Extend it in its specified role with all other edges from $\mathcal F_{l-m}$, taking all the children at once. There are at least $\zeta n^{k-1}$ choices there. Each tree placement determines the selections, giving $\Omega(n^{d+2})$ placements before the final exclusions.

Any grid position and all edge letters specify at most one placement. Each path of length $s$ extends in at most $n^{d-s}$ ways. Thus the dispersion and box exclusions of chord chains §4 apply to all simple paths. Repeated main coordinates on a path or repeated letters cost $O_T(n^{d+1})$ placements. Symbols $z_i,z_k$ cannot agree except at negligible cost by the sparse endpoint bound on their path, since $T_0$ is independent. A letter equal to $z_i$ also saves one choice starting at $q_i$.

Each new row and new symbol is supported on a two-edge path and varies injectively in either terminal step with the central position and the other step fixed, as in chord chains §4. Two different such paths admit a leaf of the first outside the second, since a two-edge path in a tree is determined by its two ends and any connected set containing both ends contains that path. Fix its centre and all edge letters except the terminal step toward that leaf. The other path lies in the centre component after cutting the step. The same choice works against one main position by choosing the step away from it, or against a letter by choosing a different step. This proves all distinctness claims after $O_T(n^{d+1})$ further exclusions.

## 4. Keeping many replacements at every turn

For each turn the endpoints have residual Gram bounded below. To retain a bound on the number of endpoint pairs when **both** can be on the unoccupied side, use the full matrix with rows $R(v)$ at probability normalization $n^{-3/2}$, without a mask. Its top $j_U(\kappa)$ squared mass need not be at most $\kappa$. We give the adjustment explicitly below.

Set $j_*=j_U(\kappa)$ and project onto the first $j_*$ right singular directions of the **full** matrix. Write $R=R_0+R_1$ for this splitting. By the variational bound on the **occupied** matrix,
$$
            n^{-2}\sum_{v\text{ occupied in }U}\|R_0(v)\|^2
                                \le\kappa.
$$
Before §2 discard initial edges with $\|R_0\|>\gamma/2$ at their side 0 endpoint. They cost at most $4\kappa n^3/\gamma^2$, less than half the edge supply for small fixed $\kappa$. On every remaining edge $R_1$ has scalar product at most $-\gamma/2$ since the summands are orthogonal and all row norms are at most one. Carry out §2 with **both** vector tests $R,R_1$ and their respective common directions at each centre. Thus the endpoints at every turn have $R_1$ scalar product at least $\gamma^2/8$. The full tail satisfies
$$
          \mathbb E_{v,w}\langle R_1(v),R_1(w)\rangle^2
                      \le 1/(1+j_*).
$$
Hence at most $64n^4/(\gamma^4 J)$ endpoint pairs occur at each turn, including those with no occupancy imposed on either member.

Let the two fixed components at a turn have $a,b$ nodes. Given their nearest positions there are at most $n^{a+b-2}$ choices of the other fixed positions by tree propagation. There are consequently at most
$$
                    64n^{a+b+2}/(\gamma^4 J)
$$
fixed-exterior keys. For each such key and given centre position there are at most $n^r$ extensions. Starting from the family just constructed, separate the cost of poorly supported centres from that of keys with few centres. Use the following two deletion rules, repeated to exhaustion.

1. For a key and a centre with a nonempty class of fewer than $c' n^r$ members, delete that class.
2. For a key with fewer than $cJ$ remaining centres but at least one, delete the whole key.

Use only these two rules, in any order. For the first, the number of possible keys **including** the centre is at most $n^{a+b+2}$ without a factor $1/J$, by starting at the centre and choosing $a+b$ letters. For the second, each deletion costs at most $cJ n^r$. Each key of either kind is charged at most once at that turn, and $a+b+r=d$. The total loss can thus be made smaller than half the original count. Taking the smaller final constant gives the asserted survival, also for the actual centre of each retained tree. Any extra cells of (1) are uniquely determined again.

At a fixed key the alternative centres are determined by either one of their coordinates or one of the two connecting letters. In particular for the star of §1, **every** prescribed pair of leaves has $\Omega(J)$ alternative centres, each with $\Omega(n^{d-2})$ completions in the very same family. The assertion allows the other leaves to move.

## 5. A free additive model and a precise obstruction

Here we work with the formal incidence pattern only. Give each node an independent generator $A_i$ and take one further independent generator $B$. In the free abelian group on these generators assign the following row, column and letter labels:
$$
 \begin{array}{lll}
 a_i:A_i,& b_i:A_i-B,& x_{ik}:A_i+A_k-B,\\
 w_{ijk}:A_j+A_k-A_i,&&z_i:2A_i-B,\\
 &&h_{ijk}:
    \begin{cases}
     A_i+A_k-B & (j\in T_1),\\
     2A_j+A_k-A_i-B &(j\in T_0).
    \end{cases}
 \end{array}                                                       \tag{3}
$$
In each cell the row plus the column is the letter. All labels within each part are different. For the new rows the negative coordinate identifies $i$ and of the two positive coordinates only $j$ is a neighbour of $i$. For the letters the unordered adjacent pairs, repeated nodes, unordered distance-two pairs and expressions with a negative coefficient are disjoint kinds. A pair at distance two has a unique centre and a prescribed order. One can also use integers by evaluating consecutive generators at successive powers of ten, since nonzero differences have coefficients of absolute value at most four.

In fact the presentation with relations row plus column equals letter is free on exactly these generators. The two arms of each edge equate the row minus column at its ends, so connectedness gives $B$ at every node. The remaining labels are then forced in order by (3). This proves the inverse to the displayed model. The number of relations equals the number of vertices minus the number of generators by (2). Thus the incidence vectors are linearly independent over the rationals, and there is no integer combination giving a difference of two distinct vertices in the same part. For unsigned incidence conventions use the negative of the letter labels. In particular there is no shorter integer relation on a subset. Also no four cells are on at most seven vertices. Indeed in a linear tripartite table four such cells must form a box with a repeated diagonal in some projection. An unequal other diagonal would equate two distinct labels by the box relation. For an equal other diagonal the row or column difference would be killed by two, impossible here.

More generally, (3) still gives injective labels within parts on a simple bipartite graph in place of the tree, with a choice of turns and with the following convention. When a pair in part 0 has several centres in part 1, use only one ordering of that pair across all selected turns, identifying the repeated cross cell. The positive coordinates of a new row still distinguish $j$ by bipartition. This covers any number of lists of the same order in [chord fans](chord-fans.md). Independence of the incidence vectors is not asserted in this extension. In the reverse direction, if one pair of part-0 positions has both cross orders with different letters, even the arms through just one of its centres together with the two crosses give a signed six-cell relation. Thus forcing the opposite order at an already specified pair would add genuinely new information.

This is an obstruction for an incidence-based deduction. The integer realization makes no claim of positive density as the tree grows.

## 6. Adding separate centres and common centres

Keep the small $K_3$ assumption of §1. Take a star with $k\ge2$ leaves, all in $T_0$, and any prescribed tournament on them. At each unordered pair one may add any fixed number of further degree-two centres of the same order, disjoint in all internal variables off the leaves and their cross cells. Indeed §4 gives at least $cJ$ choices of each new centre. At fixed leaves either centre coordinate, either of its incident letters or the additional row $w$ determines the entire two-edge placement. For $w$ first recover the corresponding letter in the prescribed leaf column. Greedy selection therefore loses only a bounded number of choices to avoid the finitely many earlier vertices. Keeping just the four arms adds four cells on four new vertices, and the extra arm is optional as a fifth cell with one further vertex. If $b$ centres in total are added this gives $\Omega_{k,b}(n^{k+2}J^b)$ different sets, counting the original star too.

For **one centre common to all $k$ leaves**, put
$$
                        L_k=J^{k-1}/n^{k-2}.
$$
After further thinning of the family in §4 by at most half, each leaf tuple retained has at least $c_k L_k$ choices of a common centre in the family. To prove this note the pointwise version of the tail estimate there. For every position $v$,
$$
          \mathbb E_w\langle R_1(v),R_1(w)\rangle^2
                         \le \|R_1(v)\|^2/J\le1/J .
$$
Indeed the covariance of the full tail has operator norm at most $1/J$. Given the first leaf, each other leaf thus has at most $64n^2/(\gamma^4 J)$ choices. This leaves at most $O_k(n^{2k}/J^{k-1})$ leaf tuples. Discarding tuples below the stated threshold costs at most $O_k(c_k n^{k+2})$ placements, as desired. Each centre and leaf tuple uniquely determines the whole star.

If $L_k\to\infty$ we can therefore select any fixed number $l$ of distinct common centres with all internal vertices disjoint off the leaves and the prescribed crosses. The number of ordered choices is at least a constant times $n^{k+2}L_k^{l-1}$. At a fixed tuple of leaves any prescribed centre coordinate or incident letter fixes the centre, and the same holds for any $w$ by its letter. The $z$ and the $h$ are common across the choices and cost no further exclusions. Then attach the $b$ separate degree-two centres by using §4 on the first star, whose other leaves may be allowed to move in that assertion. Only the two-edge section of each such alternative is kept. The comparison uses the family **before** the last thinning for the separate centres.

## 7. A conditional count at excess three

Take $k=l=3$. The six grid positions give a complete bipartite graph of swaps, with $18$ actual arms on $12+9=21$ vertices. Their row and column coordinates and the nine letters have all the distinctness requirements by §6. The three occupied leaf cells may be added individually with one new vertex each. In particular, if $K_3(X,Z;Y)=o(1)$ and $J/\sqrt n\to\infty$, for every fixed $e\ge18$ put $b=\lfloor(e-18)/4\rfloor$. There are at least
$$
               \boxed{\quad\Omega_e(n^3J^{4+b})\quad}              \tag{4}
$$
different sets of $e$ cells in $U$ on **exactly** $e+3$ vertices. Use $b$ separate centres with just the four arms each, and add $e-18-4b$ occupied leaves. The count from §6 is $n^5(J^2/n)^2 J^b$ up to constants. Even after forgetting the leaf cells, each description is recovered from a labelling of the retained arms in the roles of the pattern. This gives bounded overcount and no factor for discarded completions. All statements here are at fixed $e$. In particular the count is $\omega(n^5)$ even at $e=18$.

Here is a sufficient spectral condition for the rank clause, on the profile subsequence of correlated six. Use the zero-one ambient shadow $G$ on $X,Z$ and the singular values $\sigma_i(G)$ of $G/n$. It suffices that for every fixed $A>0$,
$$
           \lim_{l\to\infty}\limsup_n
               \sum_{l<i\le A\sqrt n}\sigma_i(G)^2=0.               \tag{5}
$$
Indeed take the slowly growing head index $k_n$ from [swap colours (3)](swap-colours.md). Before clipping, lifting the tail of $G$ to the grid gives a stack of partial permutations of that tail in the probe coordinate. By the variational bound of [signed six (7)](signed-six-spectrum.md) the top $\lfloor A\sqrt n\rfloor$ squared mass is bounded by the sum of that many squared singular values of $G/n$ just after $k_n$. Inserting the occupied mask of $U$ can only decrease this. The sum tends to zero by (5), using $A+1$ when $k_n\le\sqrt n$, or comparing with the earlier block after $\lfloor\sqrt n\rfloor$ by monotonicity otherwise. Clipping changes the normalized Hilbert-Schmidt norm of the matrix by $o(1)$, so the asserted top mass still vanishes. Thus $j_U(\kappa)\ge\lfloor A\sqrt n\rfloor$ eventually for every fixed $A$. For example, a uniform bound on the fourth moment of the tail in the form $\sum_{i>k_n}\sigma_i(G)^4=O(1/n)$ suffices by Cauchy.

If (5) fails, the intermediate spectral mass is an obstruction to this sufficient criterion. If $K_3$ is bounded below, [signed six §4](signed-six-spectrum.md) instead gives the six-cell integer relations. Neither branch here proves BES at four cells.

## 8. Uniform sizes and edge-disjoint choices

In (4) one can let $e$ grow. For constants $a,c>0$ depending only on the count and rank parameters above, simultaneously for
$$
          18\le e,\qquad b=\lfloor(e-18)/4\rfloor\le cJ ,
$$
the number of sets in (4) is at least
$$
                       \frac{a n^3 J^4 (cJ)^b}{e^{21} b!}.           \tag{6}
$$
Attach all separate centres to just one pair of leaves. Each previous centre rules out a bounded number at every stage since its internal vertices each eliminate a bounded number of choices. Choose $c$ small enough to leave $cJ$ choices at each addition. An unordered $e$-set has at most $e^{21}$ ways to identify the eighteen initial arms in their roles and up to three specified leaf cells. These recover all leaf positions, the original three centres and all incident letters. The remaining four-arm lists are uniquely grouped up to their order. The cells on the first and second fixed leaf rows having the same column give one new centre column and its two letters. The partners in the prescribed leaf columns are then determined. This leaves only the factor $b!$.

There is also a uniform packing consequence. Choose the initial occupied mask and hence $J$ at a fixed positive density floor on $U$. For any $U'\subset U$ with at least half the size of $U$, use a largest of the eight colour classes inside $U'$. The argument in §4 still uses $j_U(\kappa)$, since the discarded side-0 endpoints belong to $U$. All other lower thresholds are uniform at the reduced density floor. With these choices, (6) holds after any deletion of half the cells of $U$. Thus any sequence of allowed sizes of total at most $|U|/2$ can be packed edge-disjointly under the hypotheses of (4), by choosing in the remainder each time.

[DATA] [Checks](code/check_codex_chord_trees.py) tested 17,162 formal placements on rooted trees, 456,994 additive cell equations, 2,068,143 ordered stars and 59,974 class or key deletions. A separate construction on the cyclic table of order 179 verified 2,352 excess-three counts at 147 choices of leaves with common centres. Its use is limited to bookkeeping, without a box or spectral hypothesis on the sample.
