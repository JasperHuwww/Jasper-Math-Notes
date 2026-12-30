# Transferring small subtables through common tips

[PROOF, provisional hand proof] This uses the saturation hypotheses and the scale of [label tiles §1](label-tiles.md). The new conclusion concerns **all** the cells on the opposite label side, including labels not in any of the selected groups. The role of the four-edge bound is to give a tight number of tips in the original host. No stability assertion for an individual subtable is assumed.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table of order $n$ and density $1/2+o(1)$ with $N=O(n^2)$ four-edge sets spanning at most seven vertices. Use the shadows $F,G,H$ on $XY,XZ,YZ$, and the actual matchings $P_i:x\mapsto t$, $T_i=P_i^{-1}$. Suppose $D$ is a symmetric simple label graph with $\mathbb E DK_3=o(1)$ and is locally saturated on $I\times J$. Thus $I,J$ have positive lower densities and the cross density is $1/2+o(1)$. By [pair cycles (1)](pair-cycles.md), $D-1/2$ has vanishing cut there. We can discard a negligible overlap by [marked comparison characters §7](marked-comparison-characters.md).

Use any of the scales $m=\lfloor n/r\rfloor$ of label tiles. Let $\mathcal A$ be its collection of groups on the $I$ side, with union $I_0$ of positive lower density. Thus $r,m\to\infty$ and $|\mathcal A|=\Theta(r)$. Use $E_J$ for the actual cells with label in $J$.

For any fixed $\varepsilon>0$ there is a bounded list of indices $i\in I_0$. Each index has **disjoint** row sets $X_{i,b}$ and disjoint symbol sets $Z_{i,c}$ of sizes at most $C m$, with at most $Cr$ sets on each side. Each ordered pair of sets comes with a list $L_{i,b,c}\subseteq J$ of at most $Cm$ labels. The boxes
$$
                  X_{i,b}\times L_{i,b,c}\times Z_{i,c}            \tag{1}
$$
cover all but $\varepsilon n^2$ of $E_J$. The constant $C$ and the list length can depend on the loss. For each fixed $i$ and $j$, the pairs $b,c$ whose list contains $j$ have bounded degree on **both** index sets.

In fact the list can be chosen to cover almost all tuples by a **single common index per tuple**. Fix any finite simple bipartite graph on formal row vertices $x_\nu$ and label vertices $j_\mu$. Use independent uniform choices in $X,J$, with replacement. At its edges require the real cells $(x_\nu,j_\mu,P_{j_\mu}x_\nu)$. Up to $\varepsilon$ in the full product probability, all realized tuples admit one index $i$ for which every edge is covered by (1), and
$$
 D(i,j_\mu) F(x_\nu,i) H(i,P_{j_\mu}x_\nu)=1
                               \qquad\text{at every edge}.        \tag{2}
$$
For each such edge, at least $c_*m$ representations at its tip use the group of $i$, the same two original subtables as $i$ and the same middle label. The positive $c_*$ can depend on the loss. There is also the transposed assertion with independent symbol and label vertices. The same list can serve any fixed finite collection of these patterns. There is no assumption of independence between the edge events. In particular this works on a positive-density mark of entire tuples. It does not assert the product-law error bound on a sparse conditioning.

For single edges one can require that the covered portion be partitioned, up to the loss, into $O_\varepsilon(r^2)$ edge-disjoint dense subtables in (1). They have minimum degrees $\gg_\varepsilon m$ on all used parts, with at most $O_\varepsilon(m^2)$ internal four-edge sets each. The families of row and symbol sets of the containing boxes have bounded overlap on each axis over the **entire** list, independently of the labels. Both sides $I,J$ can be covered, by two applications.

## 2. Simultaneous activation in the full host

For a realized tuple write $w$ for $n^{-1}$ times the number of $i\in I_0$ satisfying (2) on every edge. Then
$$
      \lim_{\delta\downarrow0}\limsup_n
           \Pr(\text{realized},\ w<\delta)=0 .                    \tag{3}
$$
It suffices to show that any positive-density mark of realized tuples has positive normalized count with a common $i$. First impose the $D$ and $F$ tests only, once per nonisolated vertex. Before imposing the mark the normalized number is
$$
          \frac{|I_0|}{n}\,2^{-v}+o_{L^1}(1)
$$
where $v$ is the number of such vertices. Indeed remove each factor by its cut at fixed values of all other vertices, choosing the sign of the error after the sum on $i$. The $F$ cut is the global one of [half cap §7](half-cap.md). This proves positivity on the mark.

To insert $H(i,P_j x)$ for a given edge, freeze all formal vertices other than $x,j$. Use the actual partial Latin table $(x,j)\mapsto P_j x$ with test point $i$ in [moving glue §§1,3](ramsey/moving-glue.md). The tuple mark and all definedness requirements are a position restriction. All tests reading $i$ depend on at most one of $x,j$ since the pattern is simple and this $H$ has not yet been used. Thus the two masks are admissible, even for an edge with a vertex in many other edges. Positivity is preserved. The fixed-fibre implication passes to the mean since a failure would select a sequence of fibres with positive incoming mass and vanishing outgoing mass. Repeat for all edges. Applying this to any contrary small sublevel set gives (3). The symbol version uses the inverse table and interchanges $F,H$.

For any one edge $(x,j,t)$ and label $i$ retained by (2), put
$$
           a=T_i t,\quad v=P_i x,\qquad
                   (a,i,t),\ (x,j,t),\ (x,i,v).                   \tag{4}
$$
All three outside pairs of the tip $(a,j,v)$ are missing except on $o(n^3)$ choices by the ordinary angle flips. Use $D(i,j)=1$ throughout. A single edge and index before restriction have atoms $O(n^{-3})$ in the tuple experiment. This applies also to the symbol parametrization by injectivity. Thus these exceptions cost $o(1)$ for either pattern.

## 3. Keeping the two subtable names in a representation

Let $M(a,j,v)$ be the total number of representations (4) with missing outside pairs, using the full graph $D$. By [word repetitions (2)](word-repetitions.md),
$$
      \lim_{\alpha\downarrow0}\limsup_n n^{-3}
            \sum_{M<\alpha n}M=0.                                \tag{5}
$$
Here one may use the version before any peeling, by the list assertion of [pair Gram §1](ramsey/pair-gram.md). Indeed a contrary low list with a vanishing threshold would have squared multiplicity sum $o(n^4)$.

Apply label tiles §5 on the $I_0$ cells with arbitrarily small fixed loss $\eta n^2$. Give each covered cell its unique subtable name. At group $A\in\mathcal A$ let these subtables have row and symbol sets $X_B,Z_B$ of size at most $C_0m$, with each vertex on either axis belonging to at most $C_\eta$ of the sets there. We use $O_\eta(r)$ names per group by the minimum size of a subtable and $|A|=O(m)$. Require both outside cells of (4) to be covered. Failure costs at most $2\eta n^3$ since either specified cell leaves at most $n$ choices of $j$.

Separate the remaining occurrences at a fixed tip by $(A,B,C)$, where $B$ is the subtable of $(x,i,v)$ and $C$ that of $(a,i,t)$. In particular $v\in Z_B$ and $a\in X_C$. Thus at fixed tip there are at most
$$
                              |\mathcal A| C_\eta^2
$$
nonempty lists, even though a group can have an unbounded total number of subtables. There are at most $n^2/\alpha$ tips with $M\ge\alpha n$ by the key $x,j,i$. Dropping all their lists of size below $\kappa m$ therefore costs at most
$$
             \alpha^{-1} n^2 |\mathcal A| C_\eta^2\,\kappa m
                      =O_\eta(\kappa/\alpha)n^3 .                 \tag{6}
$$
Choose $\alpha,\eta$ small first, then $\kappa>0$ sufficiently small. In this way all the losses on one-edge occurrences have arbitrarily small total mass in the full denominator.

Every retained list witnesses at least $\kappa m$ **different actual $j$ edges** in $X_B\times Z_C$. Indeed their rows $x$ are distinct since $(x,v)$ determines $i$ and the label $i$ determines the representation at fixed tip. Their symbols $t$ are also distinct. Each such middle edge has both outside edges in those same two subtables.

## 4. Lists and disjoint axes

For the group $A$ put
$$
          L^A_{BC}=\{j\in J:\ \#\{x\in X_B:P_j x\in Z_C\}
                                                 \ge\kappa m\}. 
$$
We count defined lookups only. The table is partial Latin on the row-symbol pair, so $|L^A_{BC}|\le C_0^2 m/\kappa$. For fixed $B,j$, summing the inner count over $C$ gives at most $C_\eta |X_B|$ by the overlap bound on the symbol sets. Thus at most $C_\eta C_0/\kappa$ choices of $C$ work. The same holds at fixed $C,j$ by the overlap on row sets.

For an individual $i\in A$ replace $X_B$ by the rows $x$ for which $(x,i,P_i x)$ has name $B$. Replace $Z_C$ by the symbols $t$ for which $(T_i t,i,t)$ has name $C$. The new row sets are pairwise disjoint, as are the symbol sets. Use the original lists $L^A_{BC}$, since the $\kappa m$ witnesses in §3 need not all have the same inner label. Now (4) gives the membership in (1).

For a fixed finite collection of patterns choose $\delta$ in (3) so the sum of the exceptional probabilities is small compared with $\varepsilon$. Choose the losses in §3 so that the sum of the expected losses in $w$ over the patterns is less than $\delta\varepsilon/16$, using the one-edge marginal and a union bound. Except for another total probability at most $\varepsilon/8$, the surviving $w$ on the remaining tuples is at least $\delta/2$. Sample $L$ independent indices uniformly from $I_0$. The probability of missing all admissible indices of any such tuple is at most $(1-\delta/2)^L$. A bounded $L$ therefore gives the stated total loss in expectation and hence for a deterministic list. This order of choice does not require the loss in §3 to be small compared with the reciprocal number of sampled indices.

For the last single-edge assertion, choose the errors above smaller than the desired total budget, and assign each covered edge to one witnessing box. There are $O_\varepsilon(r^2)$ boxes. In each remove vertices of current assigned degree below $\lambda m$ while possible. There are $O_\varepsilon(m)$ vertices per box, so for small fixed $\lambda$ this costs arbitrarily little in units of $n^2$. A nonempty remainder has at least $\lambda^2 m^2$ edges by linearity and the minimum degree. The sum of within-remainder four-edge counts is at most $N$, by disjointness. Discard boxes with counts above $C' m^2$ for a sufficiently large fixed $C'$, losing at most $O_\varepsilon(N/C')$ edges. This proves §1.

## 5. A repeated pair of compressed coordinates

In particular, at one fixed $i$ there is the following restriction on many actual rectangles with independent labels and rows. Choose any set of $\gg n^4$ four-cell rectangles $(x_\nu,j_\mu)$ with $\nu,\mu\in\{1,2\}$ in $E_J$. There is an index in §1 for which $\gg n^4$ of these have their four actual symbols in sets $Z_{i,c_{\nu\mu}}$, with
$$
       j_\mu\in L_{i,b_{1},c_{1\mu}}\cap L_{i,b_{2},c_{2\mu}},
       \qquad x_\nu\in X_{i,b_\nu}.
$$
For each fixed $j_\mu$ and row-set pair, only boundedly many symbol-set pairs can be used. This is obtained simply by making the loss smaller than half the given mass and then pigeonholing the list. There is no assertion of a single common label partition. Even a system in which each label acts by a different permutation of the set indices would have bounded degree in §1. The hypotheses here have not ruled out that possibility.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_cross_tiles.py) on 60 boards tested 20,049 label lists, 38,664 pairs of degree bounds, 113,607 individual certificates, 1,648 nonempty common-index samples and 2,880 exact two-draw probabilities. The checks keep all tips without a hole restriction, since the finite list and degree estimates work on arbitrary subsets. They do not prove (3) or (5).
