# Six colours at every target size in strength-four quintuple systems

[COMPUTER-ASSISTED, provisional, high priority independent review] Revised at items 1513–1514. Section 4 includes the counterexample to the old nonfree cap of six. The replacement computations use no large search records or earlier histograms. The hand arguments and code remain subject to independent review. [Coupled losses](joint-rate-five.md) improves the missing fraction to $1/145$ under the same hand inputs.

## 1. Statement

Let $M$ be the number of blocks of a partial $S(4,5,n)$, $d=5M/\binom n4$, and $N_k$ the number of unordered sets of exactly $k$ distinct blocks spanning at most $k+5$ points. For **every** $k\ge3$ let
$$
 a_k=\binom{k-1}2,\quad X=a_k\binom{k}2N_k+(k-2)M/2,\quad
 Y=a_k(2k-5)(k-2)M .
$$
Then the proposed bound is
$$
 M\left(5(n-3)d-10-\frac{204}{245}(n-5)\right)
             \le \left(2+\frac{153}{245}\right)X+2Y .                 \tag{1}
$$
In particular, for any fixed $0\le\eta<1/1225$, a largest class in any six-colouring of any such host covering at least $1-\eta$ of the four-sets has $\Omega_{k,\eta}(n^5)$ witnesses for each fixed $k$. Section 8 gives a simultaneous growing range. No exact span, nesting or optimal palette is claimed.

Use the terminology of [free rows](free-rows.md). In one tight component $K$ on $m$ represented blocks let $A$ count its member angles. Two blocks at intersection three form a geometric angle. Only those in the chosen connected component of angles are member angles. $Z=R+H$ counts unrestricted requests and maximal tight independent families. $Z_*=R_*+H_*$ uses the rules of [half requests §1](half-requests.md). It suffices to show
$$
                  82 A\le 204m+153(Z_*-1).                            \tag{2}
$$
Indeed at $\rho=204/245,\ \theta=3/4$ this is $2A\le\rho(2A+m+\theta(Z_*-1))$. Apply the host transfer in half requests §§1–2 and [request forest (5)–(9)](request-forest.md) with the internal selections of [independent forest §4](independent-forest.md). In particular $H_*$ already includes the eligible internal decorations. The host inequality counts those just once. The $X$ bound uses [closure forest §5](closure-forest.md). The treatment of the nontight unions uses $Y$, with the minimal-subtree designation of half requests §2. There is no single-deletion estimate for this step assumed here.

As in [depth layers (1)](depth-layers.md) we have
$$
       f(m)=\min\{\binom m2,1+\lfloor28(m-2)/5\rfloor\},\qquad A\le f(m).
$$
We write $D$ for the maximum member degree. For $2\le m\le5$ use $82\binom m2\le204m-153$ in (2). For $m\ge6$ and $D\le4$ the right side is at least $204m-153\ge164m$.

### Direct base at six to eight blocks

The [small enumerator](check_eight_direct.py) covers the remaining $6\le m\le8,\ 5\le D<m$. Start at a maximum root with an incident member angle, normalized to $01234,01256$. Its member projection is connected by [old points §§6–7](old-points.md), so build the $D$ neighbours of this root first and complete by any connected exploration. At each step take a four-point old mark $T$ contained in no existing block, with one new point. It hits an existing block $B$ precisely when $T\setminus B$ is a singleton in that block's current member projection. Indeed such an angle links at $B$ to an old member angle. Conversely a link through the new block also forces an old-end link, as detailed below. Nonmerger preserves the previous angles. Hence require a nonempty hit list, including the root exactly in the first $D$ steps from the root, and respect the degree cap. Regenerate the component directly by traversing all links from the seed.

For clarity, two distinct old neighbours of the new block each contain three points of $T$, with the triples possibly equal. If they share a point outside $T$, they have intersection at least three, with equality forced by packing. Then the triples differ, their union is $T$, and their geometric angle links to both new angles at the old ends. Thus even a link at the new block cannot add a hit without the displayed old-end test, by nonmerger. This is the intended sense of the hit rule.

At prefix size $q$ write $s=m-q$ and $g=\sum_{i\le q}\min(s,D-d_i)$ with current degrees $d_i$ and angle count $A_q$. The angle bound
$$
     2A\le 2A_q+\min(2g+s(s-1),g+sD)
$$
uses the cap on crossing angles and either the clique bound on the suffix or its total degree. Prune when 41 times this upper bound is at most $204m-153$. For merging prefixes, fix the root, permute the other blocks within buckets of equal incidence descriptors and sort the point-incidence columns. Equal keys exhibit an actual rooted isomorphism. The spanning member component is unique, so no additional history needs to be preserved. At the end enumerate every subset, enforce both full exclusions for requests, and test the short supports and internal costs directly as in half requests §1. A tight subset containing a member angle spans by nonmerger, and an external request must have its root incident to such an angle there.

Of six branches three have surviving representatives, $(m,D)=(7,6),(8,6),(8,7)$, respectively 29, 216 and 267 with minimum slack in (2) of 717, 1145 and 1145 after the angle prune. The check covers 32 layers and 9,026 retained keys over the layers. The 512 terminal representatives give 182 internal and 8,032 external items in total. The rest of the proof handles $m\ge9$ without enumeration of the larger components.

## 2. First and second free blocks

At an insertion of a last block $F$, in any spanning tight family of size $j\ge3$, let $i$ be its earlier member degree. Put $x=j-1-i=|W|+g$ in the row of $F$ of [free rows §§1–2](free-rows.md). Thus $W$ consists of the other blocks grouped with $F$ by maximal independent families and $g$ counts the remaining nonneighbours. Then
$$
 g\ge r(x)=
 \begin{cases}0&x=0,\\1&1\le x\le4,\\
                \lceil(x+5)/7\rceil & x\ge5 .
 \end{cases}                                                         \tag{3}
$$

To see this, keep the classifications of that final row fixed and regrow from its whole member star. The support of each group off $F$ is disjoint from the initial star projection and from all the other group supports. A block in $W$ introduces at most one new point and uses at least two off $F$ from its own group. Thus a previously untouched group is first touched by a free block, and at most one new group is touched per free block.

In the charge proof of free rows §2, the first free block has at most one point in all group supports off $F$ together. For $u=0$ it gets no charges, for $u=1$ it has no direct contact and at most two leaves, and for $u=2$ it has at most two direct contacts and one leaf. Here $u$ counts its points in $F$. For the second free block at most one group had already been touched. The charge argument uses the corrected two-group exclusion in [free rows §2](free-rows.md). In particular $D$ in the notation of that argument is a member neighbour of $G$ only in the case $G\in S$. In the case $u=2$ without leaves, three different group points from three different groups are impossible. With leaves the previous bound is three. For $u=1$ it cannot have two points from each of two groups, since at most one of these groups could have points present before this block. All remaining cases give at most four charges by the same case analysis. Every later free block receives at most six. Hence $|W|\le3$ for $g=1$ and $|W|\le6g-5$ for $g\ge2$. The zero case follows from $|W|\le6g$. This proves (3). The regrowth is used to order the free blocks only. The original last-block hypothesis in the charge proof still holds.

For unrestricted growth the increase in $Z$ is $g+r_F\ge g$ by [finite forest (2)](finite-forest.md) and the row partition. For short growth fix $3\le w\le\lfloor(m+1)/2\rfloor$. At step $j>w$ use a window of $w$ blocks ending in the inserted block and giving $i_j$ earlier member neighbours there. By free rows §3 its free blocks give at least $r(w-1-i_j)$ new requests for the fresh point, with certificates of size at most $w$. The sum of the $i_j$ over a suffix is at most the actual angle increase there.

We use the following tracing convention. Start at size $b$ with requests witnessed in at most $w$ blocks and internal items through at least two old blocks with cost at most $w-2$ outside their old family. The latter condition holds whenever they use a witness of size at most $w$. Count new requests of the same length at subsequent insertions. Tracing as in free rows §3, the loss from this total in passing to $Z_*$ is at most
$$
                   Q(m-b,m+3-2w),                                    \tag{4}
$$
where $Q(v,h)$ bounds the number of subsets of a $v$-set of size at least $h$ with pairwise intersection at most one. A failing continuation of an initial internal item must have at least $m+4-2w$ new blocks, using its initial size at least two and its cost at most $w-2$. A failing pair born at a later loss has final size at least $m+4-2w$ and at most one block in the initial prefix. Each loss traces into its own family. For $Q$ use disjoint pairs, Cauchy on element degrees if $h^2>v$, and the balanced integer minimum of the sum of binomial degrees in [the arithmetic helper](check_forest_tail.py). More explicitly, $q$ such sets require $q\binom h2\le\binom v2$ and $\sum_x\binom{d_x}2\le\binom q2$. At total incidence at least $qh$ the latter sum is minimized at degrees $\lfloor qh/v\rfloor,\lceil qh/v\rceil$. For the Cauchy test first shorten all sets to size $h$ and obtain $q(h^2-v)\le v(h-1)$. Take zero for $h>v$.

## 3. Exact statistics on a star

Grow a chosen root with $d$ member neighbours, stopping at $b=d+1$ blocks. This is possible for every $1\le d\le D$ by starting at a maximum-degree root and exploring a connected subtree of its projection. The projected pairs form a tree on $b$ points. Label each edge by the triple of the root contained in the corresponding neighbour. The ten possible labels are proper by packing. Two distinct labels are compatible if their intersection has size two.

Write $n_P$ for the positive label counts, $B=\sum_P\binom{n_P}2$, and $u$ for the number of adjacent tree edge pairs with compatible labels. Let $e$ count length-three paths in the tree with labels $P,Q,P$ in order and $P,Q$ compatible, counting a path and its reversal once. Then the star has
$$
       a=d+u+e \quad\text{angles},\qquad
       z=d(d-1)-3B-2u+e \quad\text{unrestricted items}.              \tag{5}
$$
Indeed two distinct neighbours can form an angle only for adjacent compatible edges or for disjoint edges with equal label. The first is a member by the link to a spoke. In the second case membership requires a link at one of the two ends. The other block in this link cannot be the root or another equal-labelled edge, since it must meet the opposite projection. It must be a compatible edge joining the two disjoint edges, and this condition suffices. Such a bridge is unique by acyclicity. Nonmerger lets us check this within the star. Every maximal tight independent family in a star is a pair, by the two-neighbour bound of [half requests §5](half-requests.md) at the root. Thus there are $B-e$ such pairs, giving (5) by finite forest (1).

Here are the exact relaxations used to lower-bound $z$ at each possible $a$.

* The positive label counts form a partition of $d$ of length at most ten, each part at most $\lfloor(d+1)/2\rfloor$ by matching. The valences $k_v$ of the tree have $k_v-1$ forming a partition of $d-1$ after dropping zeroes, with parts at most nine. For each $q$ the $q$ largest label counts sum to at most $\lfloor\sum_v\min(k_v,q)/2\rfloor$. Bound $u$ by the sum of the maximum compatible pairs on $k_v$ distinct triples. For sizes zero through ten these maxima are $0,0,1,3,6,8,12,15,19,24,30$ by direct subsets.
* For two compatible labels the union of their edges forms alternating paths. A path of length $L\ge2$ contributes $L-1$ to $u$, $L-2$ to $e$ and hence $L$ to $2u-e$. It uses at least $L/3$ edges of either label. Thus $2u-e\le\sum_{P<Q}\min(n_P+n_Q,3\min(n_P,n_Q))$, allowing every label pair in this upper sum. Also $e\le\max(0,u-1)$.
* For each fixed label $P$, contract its edges. The bridges contributing to $e$ with outer label $P$ form a forest on the $n_P$ contracted nodes. Hence $e\le\sum_P(n_P-1)$, and also $e\le B$.

For a short limit $w$ the usable initial number in the star is at least
$$
                     z-(b-w)_+(b+1-w).                              \tag{6}
$$
For a request at a neighbour edge $E$ for a projected point $y$, use the root and the path from the farther endpoint of $E$ to $y$. For an internal pair use the root and the path joining the two edges including both. Each is a tight connected star. A loss requires distance at least $w$ between the outer endpoints. Each unordered pair of such tree vertices costs at most two items. The two orientations specify at most two requests, and if the two outer edges give an independent pair then both requests are excluded by that pair. The root itself has no requests. The number of vertex pairs at distance at least $w$ is at most $\binom{b-w+1}2$ for $b\ge w$. Remove a leaf and induct, since at most $b-w$ other vertices can be this far from it. This proves (6).

## 4. Pure insertions, including the central edge

Take the full star, $d=D$, $b=D+1$, $t'=m-b$. Every remaining block meets the star support in at most four points by sparsity. Call it pure if it meets it in four and mixed otherwise. The $p$ pure blocks can be taken together in any order immediately after the star by order freedom. Their fresh points are distinct, and $p\ge1$ if $t'>0$. A mixed block has at most two member neighbours in the star by [birth labels (1)](birth-labels.md).

For one pure block $X$ inserted immediately after the star, let $O$ be the root and $T$ its old mark, $U=T\cap O$. At $|U|=3$ the fourth point is projected at $O$ and $X$ would be an additional member neighbour. Four is prohibited by packing and zero gives no possible hit. Thus $|U|=1,2$.

**Corrected bounds.** On the star, $X$ has at most five member neighbours and at most seven nonfree blocks in its row, counting both member neighbours and the old blocks grouped with $X$ by maximal independent families. $O$ is always free. In fact no old independent family contains $O$ and $X$ is not a geometric neighbour of $O$. By [finite forest §1](finite-forest.md) any nonfree block is a geometric neighbour or belongs to an old maximal pair extending through $X$. Such a pair has the same root triple and disjoint projected edges which together cover $T\setminus O$.

* At $|U|=1$ the three outer points contain at most two whole tree edges. Every geometric neighbour requires such an edge. In an extending pair one edge is whole on the three points and its label determines the other edge at the remaining point by properness. At most four blocks are nonfree.
* At $|U|=2$ put $T\setminus O=\{y,z\}$. An extending pair has the root points in its common label, and the two outside points must split between its edges by packing. Both blocks are already geometric neighbours. These neighbours can use a label containing $U$ and just one of $y,z$, giving at most three at each. There is also the possible **central edge** on $y,z$ with a label $Q$ containing exactly one point of $U$. This gives the seventh candidate.

Here is the bound on hits, meaning member neighbours, in the second case. For a hit at an edge $E$ containing $y$ but not $z$, its label $P$ contains $U$ and $z$ must already be projected at that block. Some edge containing $z$ thus forms a member angle with $E$ inside the star. By §3 these edges are adjacent with compatible labels or have equal labels across a single compatible bridge. In particular the distance from $y$ to $z$ in the tree is at most three.

At distance three there is only one possible first edge from each end, by uniqueness of the path. At distance two, say $y,v,z$, a hit at the $y$ end uses either $yv$ or the same label as $vz$ across the bridge $yv$. Thus there are at most two per end. At distance one let $Q$ label $yz$. An edge at $y$ not containing $z$ must have label compatible with $Q$. Indeed its partner at $z$ is either $yz$ itself or is across the bridge $yz$. If $Q$ contains both points of $U$ packing fails. If it contains neither, no label through $U$ is compatible with it. If it contains one, only the two extensions of $U$ by a point of $Q\setminus U$ can work on each side. Including the central edge gives five. Each nonfree block in either case has its projected edge incident with an outer point of $T$.

Both bounds are attained. Use $O=01234$, the block $02356$, and six blocks $\{0,1,i,x,f\}$ with $x=5,6$, $i=2,3,4$ and separate new points $f=7,\ldots,12$ in that order. Insert $\{0,1,5,6,13\}$. The central edge and the four blocks with $i=2,3$ give five hits. The other two blocks join the new block in a maximal independent triple. The earlier argument in item 1511 overlooked the central edge. The finite comparisons below have been replaced.

### Short requests at old roots

Fix $5\le w\le D+2$ with $w\le\lfloor(m+1)/2\rfloor$ when $t'>0$. The smallest subtree carrying $T\setminus O$ has $s\le3$ edges. Indeed a hit is linked at the old end to an earlier angle whose two blocks together supply $T$. If the earlier pair includes $O$, its other block supplies the entire outer part along one tree edge. Otherwise the two corresponding tree edges are adjacent or joined by one bridge by §3. In either case this gives a connecting subtree of at most three edges. Including $O$ and $X$ gives a witness of size at most five, in particular for the new request at $O$.

Put $h'=w-2-s\ge0$. Every tree edge reachable by adding at most $h'$ edges to that subtree can be used in a witness of size at most $w$ with $O$ and $X$. The connected projected edge set with $O$ is tight and spanning. Appending $X$ is tight as it has all its mark there, and the family still spans a member component by nonmerger. For every free block reached this way take its request for the fresh point, with the full exclusions checked in the star plus $X$. If all edges are reachable we get at least $b-7$ requests. Otherwise follow a path to an unreached edge. All steps from the second through the $h'$-th are at free blocks, since their edges avoid the marked subtree. With $O$ this gives at least $h'$ requests. Consequently the uniform contribution per pure block is at least
$$
                      f_0=\max(1,\min(b-7,w-5)).                    \tag{7}
$$
This bound uses the union of possible short supports. No single short witness covering all these roots is required. Certify each pure block first in turn. No other pure block can erase such a request since its mark misses this fresh point. They therefore coexist immediately after the pure steps. In particular the $p$ requests at $O$ alone give $Z_*\ge p-(t'-p)$ at the end, because a mixed step erases at most one old request at that root.

### Five-hit restrictions

Let $L$ be the diameter in tree edges. A five-hit mark requires two adjacent tree vertices, both of valence at least three. Their central edge is $yz$ in the distance-one case. Each endpoint must carry both compatible labels of the preceding argument besides $Q$. Thus the tree has at least four leaves and $L\le D-2$. When $L=D-2$ a five-hit mark forces exactly four leaves and exactly two trivalent vertices, which must be adjacent. There is at most one five-hit mark then. Its middle edge is determined, and the two labels at either end besides the central edge have intersection $U$. This determines the whole mark, which cannot repeat. In this case if $L\ge4$, there are at most two diametral pairs. The four arms at the two trivalent vertices have positive lengths. A longest path uses the central edge, since otherwise the other end with its two arms costs at least three unused edges. Two omitted arms both have length one. At least one of the chosen arms has length greater than one, leaving at most two choices for a longest pair.

## 5. Integer comparisons using a full star

The [independent arithmetic checker](check_tree_budget.py) uses the following relaxations. The star table of §3 is strengthened by $e\le d-\max k_v$. Each middle edge supports at most $\min(k_v-1,k_{v'}-1)$ compatible bridges, by properness at its ends. Root at a tree vertex of largest valence and charge to the child endpoint to get the bound. For known diameter $L$ require at least $L-1$ nonleaf vertices. With only two labels the tree is an alternating path. The possibilities for $(u,e)$ are $(0,0)$ and $(d-1,d-2)$. Keep the second type separately, since in it a connected subpath of at least two edges without $O$ is tight and spanning. Indeed its two compatible triples use four root points, giving span $j+5$ on $j$ edges. Thus the loss in (6) may use $w+1$ instead of $w$ in that type. For $d\ge18$ the code relaxes the valence tests to $u\le\lfloor 10(d-1)/3\rfloor$ and $e\le d-2$ by the compatible-pair maxima and $\sum_v(k_v-1)=d-1$.

At each $a$ retain the minimum $z$ in the appropriate table. Write $x$ for the number of member angles crossing the star cut. The outside degree sum, the number of pairs there and the pure/mixed caps give
$$
 x_0=\max(0,2(A-a)-Dt', A-a-\tbinom{t'}2)\le x\le 2t'+3p .
$$
Hence $a+t'\le A\le\min(f(m),\lfloor Dm/2\rfloor,a+5t'+\binom{t'}2,a+\lfloor(D+5)t'/2\rfloor)$. These ranges include the case $t'=0$ with $A=a$. At $L>D-2$ improve the upper bound on $x$ to $2t'+2p$. At $L=D-2$ use $2t'+2p+1$. If $x_0>4t'$ in the latter case the adjacent trivalent restriction of §4 applies. For $9\le m\le14$ test every $2\le L\le D$ with the restrictions above. For $m\ge15$ the checker may drop knowledge of $L$, using the least of the valid diameter bounds below. A compatible two-label path always has diameter $D$.

Take the smallest $p$ meeting the indicated inequalities and $p\ge{\bf1}_{t'>0}$. Skip impossible choices. With $l=t'-p$ the mixed steps have degree budget
$$
                 H=A-a-\max(p,x_0-2l)
$$
since the pure blocks have a hit each and supply at least $x_0-2l$ crossing angles. There must be $H\ge l$. By §2 each mixed step with earlier window degree below $w-1$ gives at least one fresh request. The suffix has at least
$$
             J=\begin{cases}
                    l & D<w-1,\\
                    \max(0,l-\lfloor(H-l)/(w-2)\rfloor)&D\ge w-1
                \end{cases}
$$
such steps. The first mixed step follows a prefix of size at least $w$ because $p\ge1$ then. As $p$ increases, $H-l$ is nonincreasing and $J$ decreases by at most one per unit. Thus $p f_0+J$ and $p-l$ are nondecreasing. This justifies using the minimum $p$, including the infeasibility test.

### Initial star and tracing costs

For $t'>0$ use the range of $w$ in §4. When $t'=0$ allow $w\le\lfloor(m+2)/2\rfloor$ as well. Write $h=m+3-2w$. For the direct initial estimate use $z$ minus the loss of (6), and subtract $Q(t',h)$ for all subsequent tracing losses in (4). With $t'=0$ any initial witness of size $w$ qualifies directly. At $L<w$ the loss in (6) is zero. At $L=w$ it is at most twice the number of diametral pairs. Bound that number as follows.

* For odd $w$, deleting the central edge separates the diametral endpoints into opposite classes of total size at most $b-w+1$ by the interior of a diameter. Use $\lfloor(b-w+1)^2/4\rfloor$.
* For even $w$, diametral endpoints are in different branches at distance $w/2$ from the centre. Two branches give the same bound. With at least three such branches at most $b-1-3(w/2-1)$ vertices remain at this distance. Use the larger of the two bounds, taking the binomial coefficient of the positive part of the last count. These centre facts follow by comparing the distance to the two endpoints of a fixed diameter.
* When §4 ensures two adjacent trivalent vertices at $L=D-2\ge4$ with a five-hit mark, also cap the number of pairs at two.

For $L\ge w$ an alternative estimate starts with the first $w-1$ edges of a diameter, together with the root. Take the minimum $z$ in the star table at that size. At each further diameter step use the last $w-1$ edges with the root. Among the preceding $w-2$ edges at most one is adjacent and at most $\lfloor(w-2)/2\rfloor$ have the new label, since the immediately preceding edge cannot have it. Every other edge is free in the window, as nonmember independent families in a star are pairs. This gives
$$
       (L-w+1)\big(w-3-\lfloor(w-2)/2\rfloor\big)
$$
more fresh requests. Complete the star in a tree order. A lost item during this growth transfers to an independent pair of return cost at most $w-1$. It remains a pair throughout the star. Such a pair can fail at the end only if its family grows by at least $h-1$ outside blocks. Therefore this alternative subtracts $Q(t',h-1)$ for **all** tracing losses, including the subsequent pure and mixed steps. Omit the alternative when $h-1<2$, except that $t'=0,\ h-1=1$ has no loss. In particular when $m$ is even and $w=m/2+1$ a pair created on the path need not qualify even if there are no more blocks. This is why the largest possible cutoff cannot be used unconditionally for this alternative.

In both estimates one may waive the tracing discount when
$$
                         2A>(D+2)(2w-4).
$$
Indeed any failing traced family has size $i\ge m+4-2w$. There are at most $2(m-i)$ member angles from it to its complement by the two-neighbour bound, no internal angle, and the complement has degree sum at most $D(m-i)$. This gives the opposite inequality.

Take the better initial estimate after its discount. For unknown diameter minimize that maximum over $L<w,L=w,L>w$ when feasible, using at least two further diameter steps for the last case. The compatible two-label improvement is available independently. Add $pf_0+J$, then maximize also against $p-l$ and zero. These give lower bounds for $Z_*$. Take the best allowed $w$ and check (2) for the actual $A$. This covers $9\le m\le29$ and the residual cases of §6.

## 6. Prefix windows for the intermediate range

For $30\le m\le50$ put $A_0=\min(f(m),\lfloor Dm/2\rfloor)$. For every $3\le w\le\min(16,\lfloor(m+1)/2\rfloor)$ start with the star of $d=\min(D,w-1)$ neighbours. Use the relaxed table of §5 without diameter information, merging types. Grow to $b=w$ by unrestricted insertions if necessary. At size $j$ consider every earlier degree $1\le i\le\min(j-1,D)$, taking $(a,z)$ to $(a+i,z+r(j-1-i))$ by (3). Impose $a+i\le\min(f(j),\lfloor Dj/2\rfloor)$ and retain the least lower bound at each new angle count. For $m=30,\ D\ge14$ also try $b=15,\ w=14$ with the table at $d=14$ directly. This extra choice uses only a star and pays the two-item distance loss of (6).

Write $C(w,D,t,H)$ for the minimum of $\sum_{\nu=1}^t r(w-1-i_\nu)$ over $1\le i_\nu\le\min(w-1,D)$ with $\sum i_\nu\le H$. Compute it by considering the first degree and subtracting it from the budget. The empty sum costs zero. Now §§2–3 give
$$
 Z_*\ge\min_{(a,z)}\big(z+C(w,D,m-b,A_0-a)\big)
       -(b-w)(b-w+1)-Q(m-b,m+3-2w).                                \tag{9}
$$
Skip infeasible budgets and maximize over windows. All $D\ge16$ give the same relaxed test here, since $A_0=f(m)$ and all degrees used in the windows and prefix are at most 15. If this lower bound fails to certify (2) at $A=A_0$, the code checks $D<16$ and applies §5 with the actual angle range. The relaxation for large $D$ never calls this fallback.

## 7. Tail, evidence and dependencies

For $m\ge51$ start with an unrestricted prefix of size $w$ and use windows of size $w$ thereafter. At each step use just $r(x)\ge x/7$. From the seed through the prefix the sum of possible earlier block counts is $\binom w2$, including the single seed angle against a count of one. Later take $w-1$ each time. The total earlier degree charged is at most $A$. Thus
$$
   Z_*\ge\left\lceil
     \frac{\binom w2+(m-w)(w-1)-f(m)}7
          \right\rceil-Q(m-w,m+3-2w).                              \tag{10}
$$
Optimize over $3\le w\le\lfloor(m+1)/2\rfloor$ through 99. From 100 take $w=\lfloor 2m/5\rfloor$. Then $Q\le25$ by disjoint pairs, $m-w\ge3m/5$, $w-1\ge2m/5-2$. Dropping $\binom w2$ and using $f(m)\le28m/5$, the slack in (2) multiplied by 175 is at least
$$
     175\cdot204m-35\cdot82\cdot28m+
            153(6m^2-170m-26\cdot175).
$$
This is increasing from 1,416,850 at 100. This finishes the range.

[Combined runner](check_all_five.py) includes the [direct base](check_eight_direct.py) and [integer tests](check_tree_budget.py). Each of these files is self-contained and uses only the Python standard library. The second covers 546 degree ranges over $9\le m\le50$, with smallest recorded lower slack 14 at $m=32,D=11$ among the tested nontrivial bounds. The minimum over 51–99 is 94 at 51. The small enumerator and the full-star comparisons may discard cases already settled by $82A\le204m-153$. Thus these minima need not be minima over all actual components.

[Direct checks](check_star_returns.py) separately exercise the star identities, row charges and short witnesses, including the example with five hits and seven nonfree blocks. They are diagnostic only. The original random test did not find that example.

## 8. Simultaneous growth

For every fixed $d_0>204/1225$ and
$$
                    1<\lambda<1225d_0/204
$$
there is $\delta>0$ such that a partial system of coverage at least $d_0$ satisfies, for all sufficiently large $n$,
$$
                  N_k\ge \delta n^5\lambda^k
                          \quad(3\le k\le\delta n^4).                \tag{11}
$$
In the six-colour setting of §1 take $d_0=(1-\eta)/6$ and use a single largest class. The upper endpoint for the base is $1225(1-\eta)/1224$.

For $k\le c n^{1/4}$ choose $\lambda'>\lambda$ below the same upper endpoint and retain blocks independently with probability $1/\lambda'$. With probability tending to one the retained coverage exceeds $204/1225$ by a fixed margin, by the binomial variance bound. In (1) the additive errors independent of witnesses are $O(k^4 M)$ on the retained system, so choosing $c>0$ small enough gives a lower bound of order $n^5/k^4$ there. Taking expectations multiplies this bound by $(\lambda')^k$ in the original host. The infimum of $(\lambda'/\lambda)^k/k^4$ over integers $k\ge3$ is positive.

Here is a separate argument across the scale at which the quartic error becomes too large. For all $k>c n^{1/4}$ up to $c_1 n$, fix $s=\lfloor c n^{1/4}/3\rfloor$. There are $\Omega(n)$ vertices $v$ with $\Omega(n^3)$ incident blocks, by the degree sum and the packing upper bound $O(n^3)$. Their links are partial $S(3,4,n-1)$ systems. In one such link $L$ a random $s$-set of the other points contains two disjoint link blocks with probability bounded below uniformly. Indeed there are $\Omega(n^6)$ ordered disjoint pairs by the $O(n^2)$ bound on the degree of one point. Their expected count in the set is $\Omega(n^6(s/n)^8)=\Omega(1)$, using falling factorials. The second moment is $O(1)$. After any prescribed union of at most three blocks has been required present, an additional block meeting it in $i\le3$ points has $O(n^{3-i})$ choices by triple packing and conditional inclusion probability $O((s/n)^{4-i})$. Their product is $O(n^{-i/4})$. At $i=4$ there are only constantly many choices, including repetitions. Iterate this bound, also for the first block with empty union. Cauchy gives the asserted positive probability.

By averaging a random $s$-set $S$ of the whole system, with $v\notin S$ of probability $1-s/n$, there is one $S$ with at least $c_2 n$ outside vertices each having two such blocks. Fix a choice of two original blocks through each vertex, otherwise entirely in $S$. Choose $\lceil k/2\rceil$ of these vertices and take both blocks per vertex, using only the first at the least vertex in a fixed order for odd $k$. Their span is at most $s+\lceil k/2\rceil\le k+5$. The outside vertices of the union recover the choice. Thus there are at least $\binom{\lceil c_2 n\rceil}{\lceil k/2\rceil}$ witnesses. For $c_1>0$ sufficiently small this is at least $(2\lambda)^k$, which absorbs $n^5$ throughout this range.

Finally for $k>c_1 n$ take a subset of $\lfloor c_1 n/2\rfloor$ points containing at least $c_3 n^4$ blocks, by averaging. Every $k$ of those blocks work, with at least $(2\lambda)^k$ choices when $k\le c_3 n^4/(2\lambda)$. Decrease $\delta$ for all three ranges. This proof uses neither the linear deletion error in the different rate of [depth arrows](depth-arrows.md) nor a random-host assumption.

## 9. Anchored consequence and scope

For a fixed $t>4$ take a partial $S(t,t+1,n)$ of coverage $d\ge d_0>204/1225$, and fix $1<\lambda<1225d_0/204$. For some $\delta>0$ the analogous bound is
$$
      N_k^{(t)}\ge\delta n^{t+1}\lambda^k
              \quad (3\le k\le\delta n^t),
$$
where the span limit is $k+t+1$. Up to $k=n$ this many sets may also be required to have at least $t-4$ common points. Indeed the links on all $(t-4)$-sets have mean four-set coverage $d$ by double counting. A positive fraction have coverage at least $d_1$ for any fixed $204\lambda/1225<d_1<d_0$. Apply (11) in every such link to the same range up to $n$ and restore the anchor. Each actual witness is counted at most $\binom{t+1}{t-4}$ times, using any of its blocks. For $k>n$ every set of $k$ blocks qualifies and $\binom Mk\ge(M/k)^k$ suffices for small enough $\delta$. This last argument does not guarantee the anchor. In the six-colour setting first fix a largest colour class globally. This elementary implication concerns a common core of the witnessing blocks and does not assert an optimal number of colours at larger strength.

For context, [Shapira–Tyomkyn](https://arxiv.org/abs/1910.13546) formulate their Ramsey variant for complete linear systems. A strength-four quintuple system covers four-sets, while the linear quintuple problem uses pair coverage. The proof here uses the former hypothesis throughout. See also [Round 8, track 2](../literature/round8/02-steiner-components.md) for the earlier comparisons. This limited comparison does not establish priority.
