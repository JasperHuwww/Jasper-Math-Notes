# Three simultaneous choices of axis on the same triangles

[PROOF, provisional hand proof for independent audit] We combine the box projections of [synchronized boxes](synchronized-boxes.md) and [box tip transfer](box-tip-transfer.md) with a different sampling of rectangle words. All tables have order $n$. An occurrence means an actual loose triangle, so an occurrence has a unique expression in each ordered convention for the three coordinate parts.

## 1. Two kinds of load

Write $E(x,u)=s$ for the partial Latin table with one chosen part as entry axis. Express a loose triangle as
$$
      t:\quad (x,u,s),\quad (y,v,s),\quad (x,v,b)
                  \qquad x\ne y,\quad u\ne v,\quad s\ne b.         \tag{1}
$$
Call $(y,u,b)$ its tip. Its two positions on each axis are ordered as in (1). When changing axes use (1) anew. For a pair $P$ let $P^*$ reverse its order. With $(X,U,S)=((x,y),(u,v),(s,b))$, making the original column the entry gives $(X,S^*,U^*)$, and making the original row the entry gives $(U^*,S^*,X)$. The order choice is the same for all triangles.

Recall the paired graph on pairs of rows and pairs of columns. An edge means equality of the two entries. A box at an anchor edge is the paired graph between the neighbourhoods of its endpoints. Both coordinate projections are injective on each side, by fixing the anchor endpoint on the other side. Its first projection means the cells of the **unmarked** box in first coordinates. There are at most $n^3$ anchors. Count repetitions unless distinctness is specified. We use two different numbers for the entry axis:
* $d(t)$ is the number of anchors whose first projection contains all three cells of (1). Its scale is $n^3$.
* $e(t)$ is the number of anchors whose box contains the one paired edge $((x,y),(u,v))$. Its scale is $n^2$. No constraint on the third cell is imposed in this definition.

Use a subscript on $d,e$ for the chosen entry axis. Let $\nu_E$ be the ordinary Latin octahedron count divided by $n^5$. An ordered octahedron consists of two rectangles with identical ordered entries. Equivalently its eight cells occupy the vertices of a cube, the three coordinate matches along the three edge directions. Permuting these directions shows that the number with a prescribed cell $p$ at the origin, denoted by $\ell(p)$, is the same in all three conventions. In each convention it is both the number of anchors whose first projection contains $p$ and the sum of the paired-edge loads with first cell $p$. Each count is at most $n^3$.

**Claim.** If $\nu_E\ge\delta>0$, then for some $\beta>0$ depending only on $\delta$ there are $\ge\beta n^3$ triangles with
$$
                     d_j(t)\ge\beta n^3,\qquad
                     e_j(t)\ge\beta n^2
                         \qquad\text{for all three axes }j.        \tag{2}
$$
All six tests hold on the same occurrences. The conclusion also holds within some single colour in every fixed finite colouring, with constants additionally depending on the palette. One first takes a colour having positive $\nu$ by [synchronized boxes (6)](synchronized-boxes.md): some colour on the first role retains at least a $1/q$ fraction of the octahedra, giving at least $\nu_E/q^8$ internally. All later counts may use just that colour.

### A sample with shared randomness at each vertex

Keep cells with $\ell(p)\ge\alpha n^3$ for $\alpha=\delta/2$, of which there are at least $\alpha n^2$. Calculate their loads in the original table under consideration. For each vertex $s$ on a chosen entry axis, let a word be the ordered entries of a rectangle starting at a cell of entry $s$. For each such starting cell $p$ there are at most $n^2$ words, each specifying a unique rectangle from $p$ by Latin uniqueness. Let $r(w)$ be the number of starting cells realizing the word. We have
$$
                 \sum_{w\text{ at }p}r(w)=\ell(p),\qquad
                 \sum_{w\text{ starting at }s}r(w)\le n^3 .
$$
A word is frequent if $r(w)\ge\alpha n/2$. Each kept cell realizes at least $\alpha n^2/2$ frequent words, and at its vertex there are at most $2n^2/\alpha$ frequent words. Pad each such list to $\lceil 2n^2/\alpha\rceil$ with dummy positions. Choose one position uniformly for each vertex in all three parts, independently across vertices. Require each kept cell to realize the chosen word at each of its three vertices. The probability for an individual cell is at least $(\alpha^2/6)^3$. Dummy positions are never realized.

Independently choose one anchor per axis, uniformly on a list padded to $n^3$ positions with empty anchors. Require membership in all three first projections. Each kept cell has probability at least $\alpha^3$ for this additional event. Thus with probability bounded below the surviving table has positive density, and the expected number of its loose triangles is at least $\gamma n^3$ for some $\gamma>0$ by [graph triangle removal](https://arxiv.org/pdf/1006.1300#page=3) on the three shadows, subtracting at most $n^2$ generating triangles.

A triangle with $d_j(t)<\beta n^3$ survives with probability at most $\beta$. A triangle with $e_j(t)<\beta n^2$ also survives with probability at most $\beta$: the first two cells at that entry must realize the **same chosen word**, and their number of common words is exactly $e_j(t)$ by pairing the two rectangles and using the opposite corner as anchor. There are at most $n^3$ triangles in total. Subtract $6\beta n^3$ and take $\beta\le\gamma/8$. This proves (2). The proof also gives a dense region of cells, namely the initial high-load set, in every fixed positive-density subset of which (2) holds with adjusted constants measured in the ambient table.

## 2. A common set with uniform resampling on three axes

Let $T_0$ be the triangles in (2). For each axis a triangle $t$ has the following words, one per extra row $a$ and column $z$ whenever all listed entries exist:
$$
           (s,b,\ E(a,z),E(x,z),E(y,z),E(a,u),E(a,v)).             \tag{3}
$$
Knowledge of the word and $t$ recovers $a,z$ using $E(x,z),E(a,u)$. The word therefore has no repetitions at $t$. Across triangles it occurs at most $n$ times, since for fixed $s,b$ a single one of $x,y,u,v$ determines all the others by (1).

Two triangles $t,t'$ realize a common word precisely with a witness anchor $((a,a'),(z,z'))$ relating them in an unmarked box. Indeed $s,b$ give the three paired cells and the other five equalities give the anchor and the four required adjacencies. Conversely each anchor counted in $d(t)$ determines exactly one such image triangle $t'$, possibly equal to $t$, and a common word. Thus $d(t)$ is the sum, over its words, of their multiplicities among **all** triangles. In particular each $t\in T_0$ has at least $\beta n^2/2$ words per axis of multiplicity at least $\beta n/2$ in the full table. There are at most $2n^4/\beta$ of these words per axis by counting incidences.

Start with these word lists at $T_0$. Delete words of remaining degree below $\theta n$ and delete triangles of remaining degree below $\beta n^2/4$ on any one axis, until stable. Use $\theta=\beta^3/100$. Each deleted triangle loses at least $\beta n^2/4$ incidences to already deleted words while still present. The latter deletions in all three axes cost at most $6\theta n^5/\beta$. Thus fewer than $\beta n^3/2$ triangles are deleted. Write $T$ for the common survivor set. This pruning also works starting at any prescribed positive-density sublist of $T_0$, decreasing $\theta$ accordingly.

On one axis let $p_t(w)$ be uniform on the remaining words at $t$, zero elsewhere, and put $a_w=\sum_{t\in T}p_t(w)$, omitting unused words. Define
$$
                   P(t,t')=\sum_w\frac{p_t(w)p_{t'}(w)}{a_w}.     \tag{4}
$$
This first chooses a word at $t$, then chooses $t'$ among its realizations proportionally to their probabilities of choosing that word. It is symmetric positive semidefinite and stochastic, so the uniform law on **the same $T$** is invariant under every one of the three kernels. The second choice need not be uniform on the realizations. We have $a_w\ge\theta/n$ and $p_t(w)\le4/(\beta n^2)$. Consequently, conditional on $t$,
$$
  \Pr(t',w\mid t)=O_\beta(n^{-3}),\qquad
  \Pr(t'\mid t)=O_\beta(n^{-1}),\qquad
  \Pr(\text{a specified actual anchor}\mid t)=O_\beta(n^{-3}).    \tag{5}
$$
The second bound uses at most $n^2$ common words. The third uses uniqueness of both the word and the image at a given source and anchor. A prescribed value on **any** of the four moved positions has probability $O_\beta(1/n)$ by the fixed pair $s,b$. Two consecutive different axes have transition atoms $O_\beta(1/n^2)$, since the two endpoint states prescribe two coordinate pairs of the middle triangle, determining it uniquely if possible.

In particular on any subset $D\subseteq T$ of size at least $\xi |T|$ we have $\sum_{t,t'\in D}P(t,t')\ge\xi^2 |T|$ by the constant eigenfunction and positivity. This holds for all axes separately on the same subset. In a bounded tree of resamplings, take a uniform root and conditionally independent child choices with prescribed axes. Each state stays uniform. At every step the four moved positions can avoid all previously used vertices with loss $O_\beta(1/n)$ for a fixed tree, by exposing one child at a time. This does not impose independence of different axes at the same transition.

## 3. What sparse grids imply at the same occurrences

Suppose $K(E)=o(n^4)$ along the sequence. In any one orientation give each anchor $i$ a list of tips $\mathcal U_i$ with $\sum_i|\mathcal U_i|=O(n^5)$. By [box tip transfer (9)](box-tip-transfer.md), only $o(n^6)$ pairs of an anchor and a triangle in its first projection have tip in the list. This permits specifying any of the three coordinates by the other two on a bounded list, or taking their union. It also permits testing a linear multiplicity in a larger table or an anchor-dependent extension of the projection. By (5) with uniform $t$, each pair has probability $O_\beta(n^{-6})$. The same statement holds on the image with the reversed anchor, by symmetry of the joint law in (4). A bounded union over the tree of §2 therefore costs $o(1)$ probability. Tests for a given step must be specified on its own anchor and tip, or otherwise justified conditionally. Arbitrary adaptation to a revealed state could just list that state.

There is also a consequence without sampling, with a bound uniform in the choice of a list. Any global list of $O(n^2)$ tips captures $o(n^3)$ such triangles, since every captured triangle has at least $\beta n^3$ anchors on the first axis alone. This is uniform in the list. For a sequence with $K(E)=O(n^{4-\xi})$, $\xi>0$, replace $O(n^2)$ by $O(n^2 L)$ and $O(n^5)$ by $O(n^5 L)$ for $L=\lfloor 2^{c_1\log^* n}\rfloor$ with small enough absolute $c_1$. To check the aggregate budget, discard fibres of length $>M L$ at cost $O(n^6/M)$ by the at most $n$ occurrences per fixed pair per anchor. Split all other lists into $\lceil M\rceil$ lists of size at most $L$ on the tested convention of [box tip transfer (12)](box-tip-transfer.md), then send $M$ to infinity. These deductions concern the **same triangles** through all axis changes.

The assertion with global lists means that the supremum of the captured count over admissible lists is small. It does not choose one exceptional set of triangles working for every conceivable list.

## 4. A linear system on ordered pairs

Represent $t$ by the auxiliary triple
$$
                 ((x,y),(u,v),(s,b))=(X,U,S).                   \tag{6}
$$
This is linear: any two pairs fix the third by (1). Even one pair together with one specified coordinate of either other pair fixes the triangle, by reading (1) with that pair as its preserved axis. In particular every degree is at most $n$. Three auxiliary edges forming a loose triangle can be written uniquely in the roles
$$
        (X,U,S),\qquad (X,U',S'),\qquad (X',U,S')
$$
with all three pairs of auxiliary vertices distinct in their respective parts. The auxiliary intersection vertex in each part specifies these roles. Write $X'=(p,q),U'=(w,z),S'=(a,d)$. The nine required original cells are then
$$
 \begin{array}{lll}
       (x,u,s)&(y,v,s)&(x,v,b)\\
       (x,w,a)&(y,z,a)&(x,z,d)\\
       (p,u,a)&(q,v,a)&(p,v,d).
 \end{array}                                                       \tag{7}
$$
Keep the six cells in columns $1,2$ of the first row, $2,3$ of the second, and $1,3$ of the last. Their rows are $x,y,p$, columns $u,v,z$ and entries $s,a,d$. The first two auxiliary edges differ at $S$, so $a\ne s$ by (1) with $X$ fixed. Hence $x\ne p$ and $z\ne v$. The only remaining possible failures of distinctness are $p=y$, $z=u$ or $d=s$, which are equivalent by the displayed cells and Latin uniqueness. At $z=u$ the first triangle determines the second since $X$ is fixed, and the third is then determined. This costs at most $n^3$ ordered descriptions. Otherwise the projection is a six-cycle with opposite entries equal, hence a grid. The three omitted cells are forced by the six kept ones, using the pairs $(x,v),(x,a),(v,a)$.

Consequently any collection of $T$ as in (6) has at most $6! K(E)+n^3$ auxiliary loose triangles. In the other direction, positive grid density gives $\Omega(n^4)$ loose triangles of the **full** auxiliary system: [joint box labels (4)–(5)](joint-box-labels.md) supplies that many grids with precisely the three omitted cells, since [grid transfer (1)](grid-transfer.md) gives positive joint moment. In its notation set our $(x,y,p)=(x,p,y)$, $(u,v,z)=(t,v,z)$, $(s,a,d)=(b,s,e)$, with the right sides from that display. The extra cells give our $b,w,q$, respectively. Distinct grid outputs give distinct auxiliary triangles. No converse for a restricted $T$ is assumed.

## 5. Two partitions of each pair space

Here is a further restriction on the **same positive fraction** of the original triangles. Under (2) and $K(E)=o(n^4)$ one can take $T$ in §2 so that each pair space in (6) has two partitions into at most $n+1$ classes, one towards each other part. Unused vertices can be left out. Towards a given other part the classes have common indices on the two sides, and each used class has size at most $n$. Each auxiliary edge uses equal indices on the two sides for each of the three projections. But at **each** vertex part every intersection of a class towards one side with a class towards the other has size $o(n)$. This is an assertion about a positive-density selection, not all original triangles.

First work at an arbitrary dense sublist of (2) and one pair of parts, say $X,U$. Each of its projection edges is in $\ge\beta n^2$ boxes of the paired graph on that axis by $e_j$. For the other projections the same holds after applying the fixed pair reversals of §1. Specifically the $X,S$ projection uses $E(x,v)=b,E(y,v)=s$ and hence the entry pair in reverse order when viewing the column as entry. The $U,S$ projection uses $E(x,u)=s,E(x,v)=b$ in the reversed order, interchanging both endpoints of the paired edge. Every projection vertex on one side lies in at most $n^2$ boxes: choose a neighbouring vertex of the opposite side and then the anchor's remaining endpoint.

Sample $n$ boxes independently uniformly with replacement from $n^3$ padded positions, separately on each axis. At each vertex choose uniformly one index of a sampled box containing it on its side, independently given the sample. Leave it unused if no choice exists. For an edge and a fixed sampled position, the probability of containing that edge is at least $\beta/n$. Conditional on this, the expected sum of the numbers of choices at the two endpoints is at most four. With probability at least $1/2$ that sum is at most eight, in which case both endpoints choose this position with probability at least $1/64$. These simultaneous choices are disjoint events over the $n$ positions. Thus at least a $\beta/128$ probability remains for the edge to have a common index. Multiply the three probabilities by independence between axes. Choose a realization keeping $\gg_\beta n^3$ triangles with all three agreements. Each class used is contained in the side of its chosen box.

For fixed $\epsilon>0$ call an intersection in the $X$ space large if it contains at least $\epsilon n$ vertices. At most $n/\epsilon$ disjoint intersections are large. The triangles at any one intersection use only its at most $n$ vertices and the two corresponding classes of $U,S$, each of size at most $n$. If $\gg n^3$ triangles used large intersections, then $\gg_\epsilon n$ distinct intersections would have $\gg_\epsilon n^2$ triangles, since a single intersection has at most $n^2$ by linearity. On each, ordinary graph triangle removal on the three pair shadows of this auxiliary linear system forces $\gg_\epsilon n^3$ auxiliary loose triangles. They do not duplicate across intersections because their constituent edges come from disjoint lists. This contradicts §4. Hence only $o(n^3)$ chosen triangles touch any such large intersection at fixed $\epsilon$. Apply this to all parts and take a slow diagonal $\epsilon\downarrow0$. Discard the incident triangles and restrict the vertex sets to those still used. The result has all stated intersection bounds. Finally perform the pruning of §2 on this dense sublist so that the stationary kernels coexist with the partitions.

One consequence concerns the transition probabilities in (4). In two consecutive steps preserving different pairs, any prescribed values of the endpoint states allow at most one intermediate state. In three steps preserving all three different pairs in order, the fixed first and last states prescribe the first pair and the last pair. The pair shared in the middle must be in the intersection of its two classes prescribed by those endpoint pairs. Once it is given both intermediate states are determined. Hence every such three-step transition has probability
$$
                         o(n)\,(C_\beta/n)^3=o(n^{-2}).             \tag{8}
$$
This is uniform in the endpoints and survives extra stochastic steps before or after since the matrices are doubly stochastic. It does not imply mixing to the $n^{-3}$ scale.

A quantitative form is available under $K(E)=O(n^{4-\xi})$, $\xi>0$. Put $B=\lfloor 2^{c_2\log^* n}\rfloor$ with small enough absolute $c_2>0$. The intersections of size at least $n/B$ are at most $nB$ in number per part. If they capture a fixed fraction on the $n^3$ scale then $\gg n$ intersections have $\gg n^2/B$ edges by averaging. [Fox's graph removal bound](https://arxiv.org/pdf/1006.1300#page=3), as in [outer support §4](outer-support.md), gives $n^{3-o(1)}$ loose triangles at each, contradicting §4. Thus (8) can be bounded by $O_\beta(1/(Bn^2))$ on the resulting selection.

## 6. Finite tests

[DATA] [check_aligned_triangles.py](check_aligned_triangles.py), seed 1157766, used 21 full and thinned tables, including binary addition and the symmetric group of degree three. The two computations of the paired load agreed in 3,810 tests. Direct enumeration and (3) recovered exactly the same 451,454 aligned anchors. Checks of (4) with unpruned lists used exact fractions, with 64,954 choices of two realizations of unequal word probabilities. The checks included 3,164 middle pairs in the sampled partitions. In (7) there were 2,146 ordered nondegenerate grid outputs and 1,121 degenerate cases. The tests verify finite identities and the two pair reversals in §1. They do not prove the removal bounds, pruning thresholds or limiting rates.

