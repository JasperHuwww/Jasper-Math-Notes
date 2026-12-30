# Synchronized copies with prescribed directions of actual completions

[PROOF, provisional hand proof] This combines the graph of paired entries of the parallel [synchronized boxes](ramsey/synchronized-boxes.md) with the two resolutions in [half cap §1](half-cap.md). We give a tournament version of [marked octahedra §1](marked-octahedra.md) first. It works for arbitrary positive density. The support of the tested graph may be very nonuniform. The ordered pairs in the orientation tests always concern distinct copies.

## 1. A list lemma for tournaments

Let $G$ be a bipartite graph on $X,Z$ of order $n$ on each side. Let $J_d$ be an indexed family of matchings in $G$, with each cell in at most $L$ lists, $L\ge1$. Suppose
$$
                      \sum_d |J_d|^2\ge\delta L n^3 .
$$
For each fixed tournament $T$ on $[h]$, $h\ge2$, the following count is at least $c(\delta,T)Ln^{h+1}$ for large $n$:
$$
 \sum_d\ \sum_{(x_\alpha,z_\alpha)\in J_d,\ \alpha\in[h]}^{\rm distinct}
                  \prod_{\alpha\to\beta\text{ in }T} G(x_\alpha,z_\beta).
                                                               \tag{1}
$$
In particular this includes directed cycles. The bound has the maximum possible order, since $\sum_d|J_d|\le Ln^2$. No ambient colouring is needed.

### 1.1. Preparing the model

Use probability $L^1,L^2$ norms on $X\times Z$, and cut norm divided by $n^2$. Put $e=\binom h2$, $\alpha_0=\delta/8$, $a=\delta^2/32$, and choose $\tau>0$ with $e\tau/a\le\delta\alpha_0^e/16$. Use a row partition $\mathcal P$ of size $q$ and a refinement $\mathcal P'$ so that their row averages $W,W'$ of $G$ (columns kept individually) satisfy
$$
    \|W'-W\|_1\le\tau,\qquad
    \|G-W'\|_{\rm cut}\le \frac{\delta\alpha_0^e}{16e}
                                \left(\frac{a^2}{q}\right)^2 .   \tag{2}
$$
Here $q$ is bounded independently of $n,L$. Indeed freeze a starting partition, then refine by row sides of violating cut rectangles. Each split increases squared projection norm by at least the square of the frozen tolerance, by testing the residual on the rectangle. At the end take the refinement as next starting partition if the $L^1$ change exceeds $\tau$. Each such restart gains more than $\tau^2$ in squared norm, which is bounded by one. Starting with one class gives the asserted bound.

Retain only lists of size at least $\delta n/2$. This leaves at least $\delta Ln^2/2$ occurrences, since the discarded squared mass is at most $\delta Ln^3/2$. There are at most $2Ln/\delta$ such lists. Delete from them cells with $W(x,z)<\alpha_0$. This costs at most $\alpha_0 Ln^2$, by averaging $G$ over this union of row-class by singleton-column blocks. Split the remaining lists by the row class $C$, writing $J_{d,C}$ for the result. Discard classes of size below $an/q$, then sublists of size $l_{d,C}<a|C|$. The first discard costs at most $aLn^2$, by the cell load. The second costs at most $2aLn^2/\delta$ by the list count. Since $0<\delta\le1$, at least $\delta Ln^2/4$ occurrences survive, and $l_{d,C}\ge a^2n/q$ on every retained sublist.

### 1.2. The two replacements

Give each surviving sublist weight $l_{d,C}/(Ln^2)$ and within it sample $h$ independent uniform positions, allowing repetition. This is a subprobability of mass at least $\delta/4$. With $W$ in every slot of (1) the integrand is at least $\alpha_0^e$ pointwise, since all sampled rows have the same class. On a given directed pair of slots the mass of any fixed crossed cell $(x,z)$ is at most
$$
                \frac{1}{Ln^2}\sum_{d:\ z\text{ used in }J_{d,C}}
                      \frac1{l_{d,C}}\le\frac1{an^2},            \tag{3}
$$
where $C$ is the class of $x$. Indeed $z$ occurs at most $L|C|$ times on that class. Thus replacing all $W$ by $W'$ costs at most $e\tau/a$. This bound is independent of the number of row classes.

To change $W'$ to $G$ on an arc, fix the other $h-2$ sampled positions. The remaining factors separate into bounded nonnegative functions of the two remaining positions, since the reverse arc is absent. Both endpoint maps are injective on the list. By the cut bound with layer cake, the conditional error per arc is at most $(n/l_{d,C})^2\|G-W'\|_{\rm cut}$. Thus the total loss in both replacements is at most $\delta\alpha_0^e/8$. Repetitions cost at most $eq/(a^2 n)$. The resulting positive mass proves (1), since every sampled tuple has weight at most $(q/a^2)^{h-1}/(Ln^{h+1})$.

An immediate consequence for a single dense partial Latin square uses lists indexed by labels, $L=1$. At every fixed positive density there are $\Omega(n^{h+1})$ actual occurrences of each prescribed tournament inside the matchings. In particular for each fixed $T$, the fraction of cells lying in fewer than $\epsilon n^{h-1}$ such occurrences at a prescribed vertex tends to zero as $\epsilon\downarrow0$ after taking the upper limit over $n$. Otherwise restrict to the dense subset of these cells and reapply (1) with its own shadow. If a larger host has $o(n^3)$ four-edge sets on at most seven points, one can also forbid all reverse crosses in that host. Indeed both crosses on an angle determine such a set, and each set has boundedly many descriptions. Each bad angle costs at most $n^{h-2}$ tuples per placement.

## 2. Simultaneous realization on dense copies

For a partial Latin square $D\subset X\times Y\times Z$, let $\nu_D n^5$ count ordered pairs of rectangles on $XZ$ with the same four entries in $Y$. Let $G_D$ be its $XZ$ shadow. The axes of this count can be permuted as in [synchronized boxes §4](ramsey/synchronized-boxes.md). Assume $\nu_D\ge\delta>0$. All constants below may depend on $\delta$ and the fixed finite patterns. We use only the ordinary count, with no sign or singular-value hypothesis.

**Claim.** For any fixed tournament $T$ on $[h]$ there is a partial Latin square $S\subset D$ with $\Omega(n^2)$ edges and injections $r_\alpha,c_\alpha$ on its used rows and symbols respectively into $X,Z$. Both maps for $\alpha=1$ are identities, the images on either side are pairwise disjoint, and for **every** $(x,s,z)\in S$ simultaneously
$$
 \begin{split}
 &(r_\alpha x,s,c_\alpha z)\in D \qquad(\alpha\in[h]),\\
 &G_D(r_\alpha x,c_\beta z)=1\qquad(\alpha\to\beta\text{ in }T).
 \end{split}                                                     \tag{4}
$$
Within each display for a single base edge all the additional labels may be required distinct and different from $s$. If $D\subset E$ and $E$ has $o(n^3)$ four-edge witnesses, every reverse pair may also be required **absent in $E$**. In fact $S$ can be required to support every fixed finite list of these constructions, using arbitrary choices of axis and tournament with separate maps. One may require $\nu_S$ bounded below.

### 2.1. The graphs and their marks

Use the core $D_0\subset D$ from synchronized boxes (6)–(7), so that $\nu_{D_0}\ge\delta/2$, and every subset of $D_0$ of size at least $\eta n^2$ has normalized count at least $(\eta\delta/16)^8$. This follows by discarding cells of load below $(\delta/16)n^3$ in one slot of the original cube, using symmetry and three reflections by Cauchy. We describe one construction on a square $D'\subset D_0$ with $\nu_{D'}$ bounded below.

Between $X^h$ and $Z^h$ put an edge of label $s$ if $(x_\alpha,s,z_\alpha)\in D'$ in all $h$ coordinates. Call this bipartite graph $B$. Each colour is a matching, degrees are at most $n$, and $|B|\le n^{h+1}$. Mark edges with distinct row coordinates and with all the directed crosses from (4) present in $D'$. The symbol coordinates are then distinct as well. If $r_\lambda$ counts single rectangles with four ordered entries $\lambda$, we have
$$
                        \sum_\lambda r_\lambda^2=\nu_{D'} n^5 .
$$
List the first cells of these rectangles for each $\lambda$. They form a matching in $G_{D'}$ since one cell determines the entire rectangle. Each cell has load at most $L=n^2$ by prescribing the other row and symbol. Apply (1). There are $\Omega(n^{h+3})$ ordered four-cycles of $B$ with their first edge marked, since each $h$-list gives the synchronized rectangle coordinate by coordinate.

We may discard any marked edges with repeated additional labels. There are $O_h(n^h)$ such edges. Prescribe $s$ and all but one row coordinate. For any two different arcs the unordered pairs of endpoints are different. Choose the omitted coordinate incident to just one of these arcs. The colour at the other arc, and the known row or symbol at this arc, determine the omitted coordinate by Latin uniqueness. Also no cross has label $s$ by injectivity. If the optional reverse exclusion is imposed, at most $o(n^{h+1})$ marked edges violate it. An exceptional angle at $s$ leaves at most $n^{h-2}$ choices of the other coordinates. Each edge occurs in at most $n^2$ four-cycles at a fixed slot, so these deletions preserve the order of the count.

### 2.2. Extracting a dense projection

Anchor at the opposite edge of a four-cycle. There are $\Omega(n^{h+1})$ anchors with $\Omega(n^2)$ surviving marked edges between the two neighbourhoods of the endpoints, since there are at most $n^{h+1}$ anchors and the individual upper bound is $n^2$. Both neighbourhoods have all coordinate projections injective. For example fixing a row coordinate and the anchor symbol tuple specifies the colour, which determines the entire row tuple. On each such box separate the coordinate images on both sides by independent uniform $h$-colourings of $X$ and of $Z$, retaining a tuple when each of its coordinates receives its own index. Each surviving marked edge has retention probability $h^{-2h}$, so for some choice the retained set remains dense. The first projection of this set gives $S$ and the other projections give (4). In particular $S\subset D'$ and the core bound applies.

Start with $D'=D_0$ and use the new $S$ as input to the next construction. The old maps restrict to every smaller set. All densities remain bounded below for any fixed number of steps. This proves the claim. It does not assert consistency of the maps from different constructions with one another.

## 3. Counting grids and checking the four-edge boundary

For fixed $h\ge2$, $\ell,m\ge1$ and $T$ as above, under $\nu_D\ge\delta$ the number of ordered arrays
$$
 \begin{split}
 &(x_{i\alpha},s_{ij},z_{j\alpha})\in D
       &&(i\in[\ell],\,j\in[m],\,\alpha\in[h]),\\
 &(x_{i\alpha},s_{ij,\alpha\beta},z_{j\beta})\in D
       &&(i\in[\ell],\,j\in[m],\,\alpha\to\beta)
 \end{split}                                                       \tag{5}
$$
with all differently indexed variables in the same part different is
$\Theta_{\delta,T,\ell,m}(n^{h-1+\ell+m})$. The optional exclusions of §2 still hold. This counts actual edges, including each specified crossing edge.

Indeed in each of the $\Omega(n^{h+1})$ retained boxes in §2.2, two applications of Jensen give $\Omega(n^{\ell+m})$ homomorphisms of $K_{\ell,m}$ in the surviving marked graph (pad both parts to order $n$). Repeated row or symbol tuples cost $O(n^{\ell+m-1})$. Coordinate separation and injectivity give all required distinctions on these two sides. Within a spatial position $(i,j)$ the labels have already been cleaned. For a collision between positions, hold all variables fixed except a row tuple or symbol tuple used at one of the positions only. The label at the other position and the known endpoint of the cell at the first determine its other endpoint, hence its entire tuple by projection injectivity. This costs $O(n^{\ell+m-1})$ for each possible collision. Each resulting array has at most $n^2$ anchors, since any one array edge of the tuple graph determines both neighbourhoods in which the anchor endpoints must lie. This proves the lower bound. Conversely, specifying the first row tuple and a label on each edge of a spanning tree of the grid determines all tuples and all remaining labels. This proves the upper bound. Forgetting the ordering costs at most a constant.

The array has $e=\ell m(h+\binom h2)$ edges and $v=h(\ell+m)+\ell m(1+\binom h2)$ vertices. In particular $v-e=h(\ell+m)-(h-1)\ell m$. For $(h,\ell,m)=(2,3,3)$ there are $\Omega(n^7)$ sets on $30$ points with $27$ edges, and deleting any fixed subset of the crossing edges preserves the count order and $v-e=3$. The spanning tree argument still bounds the number of arrays after such deletions, and the remaining diagonal edges determine the omitted crossing edges in the host.

**Limitation.** The abstract array itself is $(7,4)$-free. A four-edge witness in a linear tripartite system must use exactly two vertices in each of at least two parts. Indeed if it uses just one in any part it needs at least nine vertices. The projection on the two parts of size two fills a rectangle, with a repeated label in the third part on opposite corners. Thus some two edges through a vertex have both crossed pairs in the shadow of their other two parts. At a shared label $s_{ij}$ only one of these two crosses is present. At a shared row, a private label cannot occur with the other symbol. If both labels are grid labels their symbol sets are disjoint, since they correspond to different $j$. At a shared symbol the same argument uses $i$. This exhausts the possibilities. The assertion concerns only the listed edges. Additional edges of the host could complete the missing cross.

[DATA] [check_codex_tournament_lifts.py](code/check_codex_tournament_lifts.py) checked 11,853 hosts, including every partial Latin square of order at most three. It compared 2,119,231 ordered walks in 629,557 boxes with the independent label count, including 60,198 clean cyclic records, and checked a finite version of (3). It also checked 2,197,266 angles on 3,294 abstract templates and enumerated 1,417,440 four-sets in the smaller templates. These are finite bookkeeping tests only.
