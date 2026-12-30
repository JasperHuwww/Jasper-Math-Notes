# Localizing ordinary Latin octahedra in dense bipartite graphs

[PROOF, provisional hand proof for independent audit] This follows up p1157 [internal reversals](../internal-reversals.md) and [marked octahedra](../marked-octahedra.md). The only external extremal input needed for the main combinatorial result is graph triangle removal in its edge-disjoint triangles form.

Let $E\subset X\times Y\times Z$ be a partial Latin square with all parts of size $n$. Regard $Y$ as labels. Write $G(x,u)$ for its own $XZ$ shadow, $P_s x=u$ for an actual cell $(x,s,u)$, and $T_s=P_s^{-1}$. Count ordered pairs of rectangles on $XZ$ with identical ordered entries from $Y$, allowing repetitions. Write $\mathcal N_E$ for this count and $\nu_E=\mathcal N_E/n^5$.

For every fixed $\delta>0$, if $\nu_E\ge\delta$, then

1. There are $\Omega_\delta(n^4)$ internal reversals, each extendible to **seven** distinct edges on at most eleven points in $E$. Each such extension has three rows, three symbols and at most five labels. The six-edge part is the statistic $K(E)$ in internal reversals §1.
2. There are $\Omega_\delta(n^5)$ distinct sets of **fourteen** edges on at most **seventeen** points in $E$.
3. If $E$ is contained in a half-density host with $N=o(n^3)$ as in [pair centres](pair-centres.md), the records in part 1 can have missing centre in the host and all seven edges in $E$. The six-edge part can be required to use exactly ten vertices.

There is no spectral condition in these statements. Positive $\nu_E$ is a structural restriction. Density alone does not ensure it. See §6 for a separate spectral corollary at arbitrary density.

## 1. The graph of paired entries

Form a bipartite graph $B$ on $X^2,Z^2$, joining $(x,x')$ to $(u,u')$ with colour $s$ if
$$
                        P_s x=u,\qquad P_s x'=u'.
$$
The colour is unique and the edges of each colour are a matching, so all degrees are at most $n$. Its ordered four-cycle count, allowing repetitions, is exactly $\mathcal N_E$. Indeed an ordered rectangle of $B$ projects to two rectangles of $E$ with the same four labels and conversely. Since $|B|\le n^3$ and an edge has at most $n^2$ completions in a fixed position, $\nu_E\le1$.

For an anchor edge $e=(R,C)$ let its box have row set $N_B(C)$ and column set $N_B(R)$. Each side has at most $n$ vertices. For a mark $M\subseteq B$ write $M_e$ for its edges inside this box. The finite identity
$$
         \sum_{e\in B}|M_e|
           =\#\{\text{ordered four-cycles of } B
                         \text{ with the first edge in }M\}       \tag{1}
$$
just takes the anchor opposite the first edge. In particular a lower bound $\gamma n^5$ in (1) gives at least $\gamma n^3/2$ anchors with $|M_e|\ge\gamma n^2/2$.

Both coordinate projections are injective on each side of a box. For example $C=(v,v')$ and a first row $x$ determine the colour at $(x,v)$ and thus the second row $x'$ at $v'$. The reverse determination and both column determinations are identical. In consequence any set of edges in a box projects to a partial Latin square of exactly the same size in the first coordinates. Its second projection gives another copy with the same labels.

## 2. A cross on a paired entry

Take the mark
$$
     M=\{((x,x'),(u,u'))\in B:G(x,u')=1\}.
$$
We claim $\sum_e|M_e|=\Omega_\delta(n^5)$. For each ordered tuple $\lambda$ of four labels, list the pairs $(x,u)$ at the first corner of all single rectangles with this tuple. This is a matching $J_\lambda$ in $G$. Its first label is fixed and one corner recovers all the others. A given pair is in at most $n^2$ such lists by choosing the other row and column. The sum of squares of the list lengths is $\mathcal N_E$. By [marked octahedra §1](../marked-octahedra.md),
$$
      \sum_\lambda\sum_{(x,u),(x',u')\in J_\lambda}G(x,u')
                         =\Omega_\delta(n^5).                     \tag{2}
$$
This is exactly (1). To recall the argument, retain lists of length at least $\delta n/2$, of which there are $\Theta_\delta(n^3)$. Sample $n$ uniformly with replacement. Each chosen edge has one-draw probability at most $O_\delta(1/n)$ and the expected number of distinct edges covered is $\Omega_\delta(n^2)$. With probability bounded below we obtain that many edge-disjoint triangles after adding the sample positions as a third part, joining each to the endpoints of its matching and taking one occurrence per distinct edge. Graph triangle removal gives $\Omega_\delta(n^3)$ triangles. The expected count is $n$ times the mean cross count on the retained lists. This proves (2).

The proof also works for a different binary target $V$ in place of $G$ in the definition of $M$ if $V$ contains the shadow of $E$. A second sufficient condition is cut discrepancy $o(n^2)$ from a density $d\ge d_0>0$ on a rectangle containing that shadow. In fact (2) with $V$ in place of $G$ is then $d\mathcal N_E+o(n^5)$. On lists of length at most $\eta n$ the error is at most $\eta n\sum |J_\lambda|\le\eta n^5$. On longer lists the projections are injective and cut applies to the two endpoint sets on each of at most $n^3/\eta$ lists. Decrease $\eta$.

## 3. Two marks and the edge joining them

Fix an anchor with $|M_e|=\Omega_\delta(n^2)$. Use the actual bipartite graph $M_e$ with a third part of $n$ colours. Join a colour to both sets of endpoints of its matching in $M_e$. The marked edges give edge-disjoint triangles by the matching property. Graph triangle removal gives $\Omega_\delta(n^3)$ triangles in this graph. Each is equivalent to an ordered choice of
$$
 \begin{array}{lll}
  e_1\colon (x,x')\longrightarrow(u,u') &\text{of colour }s,\\
  e_2\colon (y,y')\longrightarrow(w,w') &\text{of colour }s,\\
  e_3\colon (x,x')\longrightarrow(w,w') &\text{of colour }b
 \end{array}                                                       \tag{3}
$$
with all three edges in $M_e$. Indeed the endpoints of the third edge and the colour $s$ recover the first two edges uniquely. In particular all three tests
$$
                        G(x,u')=G(y,w')=G(x,w')=1                 \tag{4}
$$
hold simultaneously. The same applies with the target $V$ in §2.

This gives a reversal with data
$$
                p=x',\quad t=w,\quad b,\quad s.
$$
The four arms use $(p,b,w'),(x,b,t),(p,s,u'),(y,s,t)$. The two crossed tests are the first two in (4). The third test is at the corner opposite the centre on the $b$ matching. It is important that the bipartite edges in the triangle-removal graph were themselves marked.

Sum over anchors to obtain $\Omega_\delta(n^6)$ anchored records. From $p,t,b,s$ recover $x=T_b t,\ y=T_s t,\ u'=P_s p,\ w'=P_b p$. Then $u=P_s x,\ y'=T_s w'$. Thus the three edges are known. Any one fixes the anchor to at most $n^2$ choices by the two neighbourhood tests. At least $\Omega_\delta(n^4)$ unanchored records result.

The cases $b=s$, $p=x$ and $p=y$ each account for at most $n^3$ unanchored records. On the rest $x,p,y$ are distinct and $t,u',w'$ are distinct. With $k,l,d$ the labels of the three tests in (4), we have the following seven cells in $E$:
$$
 \begin{array}{c|ccc}
        &t&u'&w'\\\hline
    p   &\cdot&s&b\\
    x   &b&k&d\\
    y   &s&\cdot&l
 \end{array} .                                                     \tag{5}
$$
Dots indicate unprescribed positions. Each unordered seven-set has only boundedly many descriptions. This proves part 1. Under a target different from the shadow the last three cells are prescribed only in the target.

In the half host the angle at $b$ on rows $x,p$ forces $G_{\rm host}(p,t)=0$ apart from $o(n^4)$ records since $G(x,w')=1$. The angle fixes all but $s$. Also $k\ne l$ except on negligible mass by [internal reversals §6](../internal-reversals.md), since the three flips give $f(p,k)=-f(p,l)$ with the host sign. If $d=s$ then $P_s x=w'=P_b p$, so $b,s,t$ determine $p$, at a cost of at most $n^3$ records. Latin uniqueness excludes the remaining coincidences among $b,s,k,l,d$. This proves part 3.

## 4. A region where every dense subset inherits octahedra

The ordinary octahedron has cube symmetry. Write its eight cells as
$$
                 (x_{ia},s_{ij},u_{ja}),\qquad i,j,a\in\{0,1\}.
$$
Each variable belongs to two adjacent vertices of the cube. For $S\subset E$ let $C_E(S)$ count ordered octahedra in $E$ with the cell at $000$ in $S$. We have
$$
                C_E(S)^8\le\mathcal N_S\mathcal N_E^7.            \tag{6}
$$
Indeed prescribe the four shared variables across one cut of the cube, for example $u_{ja}$ on the cut in $i$. The counts of completions of the two faces multiply. Cauchy over the shared variables gives the product of two counts obtained by reflecting one face each time. The all-$E$ term is $\mathcal N_E$. Repeating in $j$, then $a$, doubles the number of marked slots at each step. This gives (6) exactly including repetitions.

Let $E_0$ consist of cells of $E$ on at least $(\delta/16)n^3$ octahedra at $000$. The sum of loads at deleted cells is at most $(\delta/16)n^5$. By symmetry and a union bound, $\nu_{E_0}\ge\delta/2$. For **every** $S\subseteq E_0$ of size at least $\alpha n^2$ we have
$$
          \nu_S \ge (\alpha\delta/16)^8 .                         \tag{7}
$$
Indeed $C_E(S)\ge (\alpha\delta/16)n^5$ and $\nu_E\le1$. The original loads in $E$ suffice, so no iteration of the deletion is needed. By the same estimate, a family with $\nu_S=o(1)$ meets $o(n^5)$ octahedra of any ambient partial Latin square in even one slot.

## 5. A second use of the boxes

Construct $B$ again using $E_0$. With all edges marked, (1) gives $\Omega_\delta(n^3)$ anchors with $\Omega_\delta(n^2)$ edges in their boxes. Discard anchors with equal coordinates in one endpoint. There are at most $n^2$ since equality in one endpoint forces equality in the other. For each remaining anchor every row pair in its box has distinct coordinates, as does each column pair. Split the rows of $X$ and the symbols of $Z$ independently into two classes each, retaining edge pairs with both first coordinates in their first classes and both second coordinates in their second classes. Independent fair bits retain $1/16$ in expectation, so there is such a choice in each box retaining at least this fraction.

By §1 the first projection is now a subset $S\subseteq E_0$ with $\Omega_\delta(n^2)$ cells, and the second projection has the same labels and is disjoint from the first in rows and symbols. Use (7) for this $S$. The result of §3 applied to $S$ gives $\Omega_\delta(n^4)$ copies of (5) with all seven cells in that projection. Lift them to the two copies using the coordinate maps. The resulting fourteen cells have six rows, six symbols, and at most five labels. They are distinct since the two row sets are disjoint.

There are $\Omega_\delta(n^7)$ anchored choices. An unordered fourteen-set determines its first and second descriptions up to a constant, including the pairing of their rows and columns. Any one paired cell bounds the number of anchors by $n^2$ as in §3. Hence $\Omega_\delta(n^5)$ distinct fourteen-sets result. In a half host with $N=o(n^3)$ one may require exactly seventeen vertices, since each projected $S$ lies in that host and the exceptional count of §3 is bounded uniformly by the host errors. This proves part 2.

There is a general transfer here. Suppose one can count $\Omega(n^a)$ copies of a fixed partial Latin pattern in every square with $\nu$ bounded below, with the constant allowed to depend on this lower bound. Then one can count $\Omega(n^{a+1})$ copies of its double with the labels shared and the rows and symbols disjoint, by applying that assertion in the projected boxes. Either of the other axes can play the role of labels by permuting the cube. For a fixed finite collection of possible equality patterns on the labels the counting conclusion also holds for their union.

## 6. Consequences for internal counts and external targets

For any partial Latin square of density at least $\rho>0$ the condition $K(E)=o(1)$ now forces
$$
       \nu_E=o(1),\qquad
       n^{-4}\sum A^2\longrightarrow\infty .
$$
Here $A$ is the two-step multiplicity in [transposed collisions §1](../transposed-collisions.md). The first conclusion follows from §§1–3. The second follows from [internal reversals §§1–4](../internal-reversals.md) on any subsequence with bounded normalized sum of squares. Also $\sum A^2\le n^5\nu_E$, so $n^{-4}\sum A^2=o(n)$. The singular interval test of that note must fail on every further subsequence at the rounded-up value of this normalized sum.

In particular $\liminf K(E)>0$ at any fixed positive density if the shadow $G$ is the sum of a part uniformly approximable in normalized Frobenius norm by bounded rank to any fixed accuracy, and a part with vanishing normalized squared singular energy at every sublinear rank. On a contrary subsequence $\nu_E=o(1)$ and the cited interval condition applies by singular-value interlacing. These parts are allowed to have either sign.

For a separate binary target $V$ supported for testing on $I\times J$ containing the $XZ$ projection of $E$, assume $1_I(V-d)1_J$ has vanishing normalized squared singular energy up to any sublinear rank, with $d\ge d_0>0$. Then a positive lower bound holds for the two tests with target $V$ at arbitrary fixed positive density of $E$. Indeed on a subsequence with $\nu_E\to0$, use [marked composition §5 (9)](../marked-composition.md) and eligible mass at least $\rho^4$. On a subsequence with $\nu_E$ bounded below the operator bound gives cut discrepancy $o(n^2)$ and §§2–3 apply. This removes the threshold $d>1/3$ in §6 of that note. The large-octahedron branch supplies even the third test, for which the small-octahedron counting lemma was not invoked.

[REVIEW] I checked [internal reversals §§1–6](../internal-reversals.md) including the two resolutions of the partition, the crossed atom bound independent of the number of classes, and the identification with $\operatorname{tr}\Gamma^3$ when the extra labels agree. I found no gap in those steps. The small-octahedron hypothesis alone does not provide the spectral interval assumption.


## 7. A conditional Ramsey theorem for every fixed $k\ge14$

[PROOF, provisional] Let $E$ be as above with $\nu_E\ge\delta>0$. For fixed $q\ge1$ and $k\ge14$, every $q$-colouring of its cells has a single colour containing
$$
     \Omega_{\delta,q,k}\big(n^{\lfloor k/4\rfloor+2}\big)
     \quad\text{distinct sets of } k\text{ cells on at most }k+3
     \text{ vertices}.                                               \tag{8}
$$
This does not assume that $E$ is a full Latin square, that its shadow is pseudorandom or that it is part of a half-density host.

Indeed split the count at slot $000$ over the colours. Some colour class $D$ has $C_E(D)\ge\mathcal N_E/q$, whence **$\nu_D\ge\nu_E/q^8$** by (6). This class can be chosen independently of $k$. We henceforth work in $D$ and call elements of $Y$ labels, reserving colour for the original colouring.

Take the core $D_0$ of §4 with the lower bound for $D$. In §5 use the mark of §2 on the outer paired graph of $D_0$, with target its own shadow. By (1)–(2) there are still $\Omega(n^3)$ off-diagonal anchors with $\Omega(n^2)$ marked edges retained after the split. Choose one such split per anchor. Write $S$ for the first projection of the retained graph. For every cell $(x,s,u)$ in $S$ we have both the paired cell $(x',s,u')$ and a cell $(x,d,u')$ in $D_0$. These last cells, one per selected position, have distinct $XZ$ pairs by injectivity. They are disjoint from both copies by the two splits. Each may be added at a cost of at most one vertex for its label.

For $k=14,15$ take the seven cells of §5, lift and add zero or one of the last cells. There are $\Omega(n^4)$ choices in each projected square by (7). For the larger sizes we need a count using just the density of $S$.

**Eight cells with a repeated label.** In any partial Latin square $S$ of size at least $\alpha n^2$, there are $\Omega_\alpha(n^5)$ ordered arrays of the form
$$
 \begin{array}{c|ccc}
       & u&w&v\\\hline
   x   & s&b&*\\
   y   & \cdot&s&*\\
   z   & *&*&*
 \end{array}                                                       \tag{9}
$$
with three distinct rows and three distinct columns. All stars are actual cells, with no restrictions on label coincidences except Latin uniqueness. The dot is unprescribed.

To prove this, use the unlabelled shadow of $S$. Its ordered four-cycle count is at least $\alpha^4 n^4$ by two applications of Cauchy. Taking $(z,v)$ as the opposite corner gives $\Omega_\alpha(n^2)$ choices for this edge such that the graph between $N(v)$ and $N(z)$ has $\Omega_\alpha(n^2)$ edges. Here the graph has parts of order $n$, not $n^2$. Delete row $z$ and column $v$ at a cost of at most $2n$ edges. In the remaining graph apply triangle removal with the labels as the third part exactly as for (3). There are $\Omega_\alpha(n^3)$ ordered choices of $(x,u),(y,w),(x,w)$ with the indicated labels. At most $n^2$ per anchor have $b=s$, which is precisely degeneracy. Reinserting the chosen row and column gives all five stars, and they include the anchor itself. This proves (9).

To extend (9), retain only arrays having at least $\eta n$ common columns on rows $x,y$. The loss is at most $\eta n^5$. Indeed choose $x,y$, their common neighbour $w$, then $z,v$. The label at $(y,w)$ fixes $u$ on row $x$. Take $\eta>0$ small enough in terms of $\alpha$. For $m\ge4$ append $m-4$ distinct new such columns, keeping only their two cells on $x,y$. There are $\Omega_{\alpha,m}(n^{m+1})$ arrays with $2m$ cells, $m+2$ row and column vertices in total and at most $2m-1$ labels.

Lift these arrays in each outer box. The two copies have $4m$ cells on at most $2(m+2)+2m-1=4m+3$ vertices. Add any fixed $j=0,1,2,3$ of the off-diagonal cells guaranteed above. An unordered set of $k=4m+j$ cells can specify the two ordered arrays, the pairing and the added cells in only $O_k(1)$ ways. Any paired edge allows at most $n^2$ outer anchors. The inner anchor in (9) is already specified. Consequently the count is $\Omega(n^{3+(m+1)-2})$, giving (8). For the two smaller sizes the same calculation gives exponent $3+4-2=5$.

By [prism overlap (2)](../prism-overlap.md), a normalized triangle multiplicity second moment bounded below by $\epsilon>0$ suffices for this conclusion with $\delta=\epsilon^2$. The moments may count only a sublist of representations. The argument does not infer a lower bound for that moment from positive density.


## 8. A second bound for larger configurations

[PROOF, provisional] The same colour $D$ of §7 has, for each fixed $a,b,h\ge2$,
$$
  \Theta_{\delta,q,a,b,h}(n^{a+b+h-1})\quad\text{sets of the form}\quad
  \{(x_{i\alpha},s_{ij},u_{j\alpha}): i\le a,\ j\le b,\ \alpha\le h\}.    \tag{10}
$$
All entries within each part are pairwise distinct. This is the ordinary grid consequence of [tournament lifts §2](../tournament-lifts.md), retaining the number of anchors. The following direct proof does not prescribe any directions.

For each tuple of labels of a rectangle write $r_\lambda$ for its multiplicity. We have $\sum r_\lambda^2=\Omega(n^5)$, $\sum r_\lambda\le n^4$, and $r_\lambda\le n$. Thus $\Omega(n^3)$ lists have length $\Omega(n)$. Pick $h$ distinct rectangles from any one such list. This gives $\Omega(n^{h+3})$ ordered four-cycles in the paired graph on $X^h,Z^h$, where every coordinate of an edge has the same label. The first corners in the list are a matching, so the first endpoints have distinct coordinates. This propagates to all four endpoints by injectivity. There are at most $n^{h+1}$ edges in the graph and degree at most $n$. As in §5 there are $\Omega(n^{h+1})$ dense boxes. Split the ground sets into $h$ classes each to separate the projections, retaining at least an $h^{-2h}$ fraction in each box.

Inside each such graph with two sides of size at most $n$ and $\Omega(n^2)$ edges there are $\Omega(n^{a+b})$ labelled copies of $K_{a,b}$ by averaging the $b$-th power of the common neighbourhood size of $a$ rows and using Jensen twice. Equal row or column vertices cost $O(n^{a+b-1})$. Repeated labels at different edges have the same cost by leaving a row occurring at just one of these edges until last. This row is forced by its prescribed label and column. Each grid has at most $n^2$ outer anchors by any one paired edge. Conversely a first $h$-tuple and the other $a+b-1$ vertices along a spanning tree give the matching upper bound. Ordering costs only a constant.

In particular put $d=\lceil k^{1/3}\rceil$ for $k\ge4$. For $a=b=h=d$ there are $d^3$ cells on $3d^2$ vertices. Retain the $d^2$ cells with $\alpha=i+j\bmod d$ using zero-based indices, and then any other $k-d^2$ prescribed positions. Here $d^2\le k$ and all vertices are retained. The final set thus determines all vertex assignments up to $O_k(1)$ choices. This gives a second tradeoff,
$$
       \Omega_{\delta,q,k}(n^{3d-1})\ \text{sets of }k\text{ cells on }
                       3d^2\text{ vertices}.                          \tag{11}
$$
The families in (8) and (11) need not coincide. In particular (11) alone gives no seven-point conclusion for four cells.

[LITERATURE] [Gowers–Long, Definition 1.7 and Lemma 1.8](https://arxiv.org/pdf/1904.08732#page=7) use the ordinary Latin octahedron count and show that a cancellative partial operation with at least $\epsilon n^3$ associative triples has $\nu\ge\epsilon^4$. Thus (8) and (11) apply to the tripartite table of such an operation. Their structural conclusions do not provide exact embedding into a finite group here. The order $k^{2/3}$ estimate does not improve the order $\sqrt{k}$ vertex bound [proved for dense subsets of finite group tables](https://arxiv.org/abs/1902.07614). No priority claim is made.

## 9. A sharp obstruction for copying with fresh labels

[PROOF, finite statement] The directed crosses in [tournament lifts §2](../tournament-lifts.md) are actual cells. One cannot infer identifications among their labels from their mere presence. To isolate this issue, define an abstract operation on a partial Latin square. Copy it $h$ times, using disjoint row sets and disjoint column sets, with the original labels shared. For every cell $(x,s,u)$ and every arc $\alpha\to\beta$ of a tournament, add the cell at $(x_\alpha,u_\beta)$ with a new label used nowhere else. These choices give a partial Latin square. One may delete any cells afterwards and permute the three parts before the next operation.

**Claim.** If the input contains no $j$ cells on at most $j+3$ vertices for every $4\le j\le13$, this remains true after any finite number of the operations. The endpoint 13 is sharp, even starting with three cells.

Consider a selection of $4\le k\le13$ cells after a single operation. Delete its new cross cells temporarily. For each nonempty remaining layer $i$ write $r_i,c_i,e_i$ for its numbers of rows, columns and cells. Put $t_i=r_i+c_i-e_i$, and let $L$ be the size of the union of its layers' label sets. The original selection has excess of vertices over cells exactly
$$
                 L+\sum_i t_i + f,                                    \tag{12}
$$
where $f$ counts additional rows and columns used only by the selected cross cells. Each cross contributes one private label and one cell.

A negative $t_i$ requires $e_i\ge6$ by $e_i\le r_ic_i$. If there is exactly one negative term, its layer already contributes at least four when combined with its labels. If there are two, their sizes must be $6,6$ or $6,7$, and both terms are at least $-1$. The six-cell layer has to be a complete $2\times3$ rectangle or its transpose. Its six labels must all differ, since any repetition gives a $2\times2$ rectangle on at most seven vertices. Hence $L\ge6$ and (12) is at least four. Three negative terms are impossible. If there are no negative terms and a layer with at least four cells, use that layer alone with its labels.

It remains to consider layers with at most three cells. Each contributes $t_i\ge1$. With at least three layers this suffices. With exactly two layers the only way to stay below four is $L=1$, $t_1=t_2=1$ and $f=0$. Each layer is a single cell, since a single label is a matching. Only one cross direction is allowed on these two layers, giving at most three selected cells. With one layer and two or three cells its own excess is at least three by linearity, and any cross needs a new row or column. With just one cell in that layer, excess at most three allows at most three row and column vertices altogether, supporting at most two positions. With no layers the same support bound follows from (12). This proves the claim by induction.

For sharpness start with $(x,s,u),(y,s,w),(x,b,w)$ and take two copies with direction $1\to2$. Keep the four original cells at $(x_2,u_2),(x_2,w_2),(x_1,w_1),(y_1,w_1)$ and the three crosses at $(x_1,u_2),(x_1,w_2),(y_1,w_2)$. This is precisely (5) with five different labels. Copy these seven cells twice with labels shared to obtain fourteen on seventeen vertices.

This obstruction applies to the abstract operation even with arbitrary choices of axis between applications. It neither provides a positive-density counterexample nor excludes a smaller witness arising from identities among cross labels, specified intersections of different projections, or another use of the ambient square.


## 10. Refinement of (8) from 18 onwards

[PROOF, provisional] The lower bound in (8) can be replaced by
$$
      \Omega_{\delta,q,k}\big(n^{\lfloor(k+2)/4\rfloor+2}\big)
                           \qquad(k\ge16).                            \tag{13}
$$
This adds a power of $n$ for $k=18,19,22,23,\ldots$. The two cases $16,17$ already follow from §7. Write $k=18+4t+j$ with $t\ge0$ and $0\le j\le3$. Use the marked grids of [tournament lifts §3](../tournament-lifts.md) with $h=2$, three rows and $3+t$ columns. Equivalently use (10) with the mark in §2 on the outer paired graph and apply Jensen only to the marked edges in the split boxes. There are $\Omega(n^{7+t})$ such grids.

Keep all nine positions in the first three columns and two positions in each further column. Double these positions with labels shared. This gives $18+4t$ cells on at most
$$
        2(3+3+t)+(9+2t)=21+4t
$$
vertices. Add $j$ of the marked crosses on the nine initial positions. These are fresh cells with at most one new vertex each. No row or column of either copy was lost. After specifying the ordered rows and columns, all omitted labels of the grid are determined by the Latin property in the host, including any omitted crosses. Thus the loss in converting from full grids to unordered retained sets is bounded in terms of $k$ alone, giving (13).

[REVIEW] The proof of [tournament lifts §§1–3](../tournament-lifts.md) gives all orientations and simultaneous label distinctions in its full grids. I checked the single-class restriction in its crossed atom estimate (3), the exclusion of reverse arcs during cut replacement, the per-edge deletion budget and the spanning tree reconstruction. I found no gap in those steps. The unmarked result (10) is a special case, with a direct proof. Neither the $h=2$ argument here nor the private-label obstruction in §9 requires the general tournament list lemma.

[DATA] [check_synchronized_boxes.py](check_synchronized_boxes.py), Python 3.9.6, seed 115722. On 102 hosts of orders two through seven the script checked 123,502 ordered octahedra, 510 chains of three reflections, 6,456 anchors, 115,434 marked slots, and 490,681 anchored triangles yielding 19,900 distinct unanchored records summed over the hosts. Direct enumeration and the inner-anchor construction agreed on 15,089 arrays (9). In the $S_3\times C_2$ test there were 648 ordered lifts using seventeen vertices and 72 using fifteen. There were 3,040 extension checks covering every $14\le k\le31$. The two successive complete two-copy operations starting from a three-cell angle gave 27 cells. The script enumerated all $2^{18}$ subsets of the diagonal copies in the second operation, pruning cross additions only when the excess was already too high or the size exceeded 14. The first size at least four having excess at most three was 14, with minimum span 17 at that size. The cover in (11) was checked for $4\le k\le1000$. These finite tests address bookkeeping, not asymptotic lower bounds.


## 11. Transfer to higher uniformity and higher design strength

[PROOF, provisional] Let $\mathcal H$ be an $r$-uniform packing of $t$-sets on $n$ points, $2\le t<r$, so each $t$-set lies in at most one block. For each $(t-2)$-set $R$ take the link, deleting $R$ from all blocks containing it. This is a linear $s$-uniform hypergraph with $s=r-t+2$. Form a ternary relation $A_R$ of all ordered triples of distinct points in a common link block. Let $Q_R$ count assignments to the twelve variables of §4 with all eight cells in $A_R$. Repetitions across cells are allowed. Assume
$$
                       \sum_R Q_R\ge\delta n^{t+3}.                  \tag{14}
$$
This is an additional condition even for Steiner systems. It is not asserted for general designs.

For any fixed finite colouring of the blocks and fixed $k\ge14$, some colour then contains
$$
   \Omega(n^{t-2+p(k)})\quad k\text{-sets of blocks on at most }
                       (r-t)k+t+1\text{ points},                    \tag{15}
$$
where $p(14)=p(15)=5$ and $p(k)=\lfloor(k+2)/4\rfloor+2$ for $k\ge16$. For $k\ge4$ and $d=\lceil k^{1/3}\rceil$ there is also the tradeoff
$$
   \Omega(n^{t-2+3d-1})\quad k\text{-sets of blocks on at most }
                   (r-t-1)k+t-2+3d^2\text{ points}.                \tag{16}
$$

To justify the projection, in each link a cell has $O_r(n^2)$ choices, and two of its coordinates allow only $O_r(1)$ choices for the third. Regard the eight cells as cube vertices and the twelve variables as cube edges. A face has $O_r(n^4)$ assignments including its four edges to the opposite face. Start at one cell and choose one free coordinate in each of the two neighbouring cells. The fourth cell then has two known coordinates. On the opposite face just one more free coordinate suffices, since the four outgoing coordinates from the first face are fixed. Thus $Q_R=O_r(n^5)$.

Discard assignments with two cells in a common link block. If the cells are adjacent, choose them together in $O_r(n^2)$ ways and complete a face containing them with at most one free coordinate. At distance two, choose the diagonal cells together and the face is filled with no free coordinate. In either case the opposite face costs at most $O_r(n)$ choices. At distance three choose the opposite cells together. The remaining six cells form a cycle, each already having one prescribed coordinate. Choose one coordinate on the cycle and propagate. Thus the loss is $O_r(n^4)$.

Also discard repeated values on distinct cube edges. Incident edges cannot agree. Opposite edges of one face with the same value force a common link block for two adjacent cells by linearity, since those cells share the joining edge as well. Any other two disjoint edges lie in opposite faces for some cut of the cube. Indeed parallel edges differ at a fixed coordinate, and disjoint nonparallel edges differ at the coordinate fixed by both. Expose one face. The value on the specified edge in the opposite face eliminates its last free choice. These deletions again cost $O_r(n^4)$.

Consequently $\Omega(n^{t-2})$ roots have $\Omega(n^5)$ injective assignments using eight different blocks. At each such root partition the ground points independently into three classes and independently choose one uniform ordered triple per link block, retaining it only if it respects the classes. The probability of keeping a given injective assignment is $3^{-12}(s(s-1)(s-2))^{-8}$. Fix choices keeping $\Omega(n^5)$ assignments. The resulting relation is a partial Latin square by linearity, padded to three parts of size $n$. Apply §§7, 8, 10 with the inherited colours. Each retained cell represents one different block, adding at most $s-3$ more points per cell and the $t-2$ common points once. A block set can be counted at at most $\binom{r}{t-2}$ roots. Pigeonhole over the fixed palette. These observations give (15)–(16).

For example the affine lines of $\mathbb F_5^m$ form $S(2,5,n)$ for $n=5^m$. Take the relation $(x,(x+u)/2,u)$ with $x\ne u$. For the full operation before this exclusion every rectangle has $n$ copies with the same ordered entries by translating its rows by $h$ and its columns by $-h$. There are $n^5$ ordered pairs. The equalities $x=u$ in any of the eight cells exclude at most $8n^4$ assignments by fixing four of the five free vectors. Thus (14) holds. The example illustrates the condition, without extending it to all $S(2,5,n)$ or the different $S(4,5,n)$ existence problem.


[DATA] In the midpoint subrelation of the affine plane of order five, [the test](check_synchronized_boxes.py) obtained 7,051,200 ordered octahedra by two independent counts. Translating the first row to zero gave 1,416,000 assignments after restoring the translation factor and requiring twelve different points, of which 360,000 also have eight different lines. These are counts in the midpoint subrelation, not the entire ternary link relation.

