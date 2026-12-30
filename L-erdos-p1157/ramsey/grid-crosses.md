# From abundant Latin grids to four-edge supersaturation

[PROOF, provisional hand proof] The local combinatorial input is the hereditary grid theorem in [grid transfer §§1–3](grid-transfer.md), proved there via graph triangle removal and the argument in [joint box labels §§2,5–6](joint-box-labels.md). The additional external input is the four-partite tetrahedron case of hypergraph removal, for example [Tao, A variant of the hypergraph removal lemma, Corollary 1.14, p. 6](https://arxiv.org/pdf/math/0503572#page=6). We use unequal part sizes with the product normalizations in that statement.

## 1. Result and notation

Let $E$ be a partial Latin square on $X,Y,Z$ of order $n$. Regard $Z$ as symbols, write $L(x,i)=v$ for a cell, and $F(x,i)$ for its domain indicator. For a symbol $v$ write $N_v(x)=i$ on the matching at $v$. Define
$$
     C_Z(E)=\sum_v\sum_{x\ne y\in\operatorname{dom}N_v}
                      F(x,N_v y)F(y,N_v x).
$$
A grid is a set of six cells on nine vertices with intersection graph $K_{3,3}$. If there are at least $\delta n^4$ grids, then for every fixed $q$ and every colouring of the cells with $q$ colours there is a colour class $A$ with
$$
       \min\{ C_X(A), C_Y(A), C_Z(A)\}
                               \ge c(\delta,q)n^3                 \tag{1}
$$
for all large $n$, with $c(\delta,q)>0$. The three tests permute the choice of symbol part. Each successful test uses four distinct cells on at most seven vertices. A set of four cells has boundedly many descriptions. No density near one half or angle rule is assumed. The hypothesis on the grid count is substantial.

By grid transfer §3 there is a set $E_0$ of at least $\kappa n^2$ cells such that for every fixed $\eta>0$, any $H\subseteq E_0$ of size at least $\eta n^2$ has at least $c(\delta,\eta)n^4$ grids. To recall why, fix the layout of the six roles of a grid as a $3\times3$ array of intersections, passing to a positive fraction. A first-role cell has at most $n^2$ completions. Take the first-role cells of high load. Restricting that role alone to any positive-density subset keeps a positive fraction of the mixed arrays. The six-table transfer applied to that restricted role gives grids entirely in the subset. This uses the recombination in the cited proof, not a claim that the initial completions are in the subset.

Take a largest colour class within $E_0$ as $A$. It has size at least $\kappa n^2/q$ and retains the hereditary property. In the rest of the proof **all cells and shadows** are in $A$. We may fix any one choice of $Z$.

## 2. Weighted swaps in a symbol matching

For each anchor $\alpha=(r,s)\in X\times Y$ define a partial injection $S_\alpha:X\to Y$ by
$$
                S_\alpha(x)=j\quad\Longleftrightarrow\quad
                    L(x,s)=L(r,j)\quad\text{both defined}.
$$
The anchor cell itself need not exist. Use the involutive partial map
$$
           (a,d)\longmapsto(S_\alpha^{-1}d,S_\alpha a)            \tag{2}
$$
only when input and output are cells with the same symbol. For $v$ and different active rows $x,y$ put
$$
  W_v(x,y)=\frac1n\#\{\alpha:S_\alpha(x)=N_v y,\ 
                                     S_\alpha(y)=N_v x\}.
$$
Use zero on inactive pairs and the diagonal. These are symmetric weights in $[0,1]$. After choosing $s$, the equation $L(r,N_v y)=L(x,s)$ determines $r$ if defined. The same load bound of $n$ holds for a prescribed fixed point of (2), although we exclude it.

Except for the two possible boundary anchors described below, the four anchor incidences together with $(x,N_v x,v),(y,N_v y,v)$ form a grid. For clarity write $d=N_v x,e=N_v y$, $u=L(x,s)=L(r,e)$ and $w=L(y,s)=L(r,d)$. If $r=x$ then $L(x,s)=L(x,e)$ implies $s=e$, which forces $w=v$ and is consistent with $r=x,d=N_v x$. This is a degenerate anchor. Similarly $r=y$ is possible only at $s=d$. Conversely $s=e$ or $d$ forces the corresponding degeneracy. Away from these at most two choices the three rows, three labels and three symbols are distinct, and the six cells form the grid. Conversely any grid in this tripartite host can be written this way. At a fixed symbol choose the two incident cells. In the $XY$ projection the six edges form a six-cycle with the repeated symbols on opposite edges. The remaining row and label are the anchor. Equivalently, on the two sides of the intersection graph the pairs of each coordinate form disjoint perfect matchings. The three roles of each part are therefore distinct.

It follows that for **any** family of row sets $D_v\subseteq\operatorname{dom} N_v$,
$$
  \sum_v |D_v|\ge\eta n^2\quad\Longrightarrow\quad
    \sum_v\sum_{x,y\in D_v}W_v(x,y)\ge c_\eta n^3 .              \tag{3}
$$
Indeed use heredity on the cells on the specified rows at their respective symbols. Every one of their grids contributes at least one distinct ordered anchored record to the unnormalized count. The weights may continue to use all of $A$.

In particular
$$
             \sum_{v,x,y,z} W_v(x,y)W_v(y,z)W_v(z,x)
                                        \ge c_0 n^4.              \tag{4}
$$
Use (3) first for all rows, and choose a fixed small $\tau>0$ so the pairs with weight at least $\tau$ still have positive density over $v,x,y$. For $\Omega(n)$ choices of a **single row index** $z$, the sets $D_v=\{x:W_v(z,x)\ge\tau\}$ then have positive aggregate density. Apply (3) to each such family and use the two lower bounds $\tau$ in the triangle. This avoids inferring triangles just from an edge density, which would permit bipartite examples.

## 3. A tetrahedron on four independent parts

Use vertex parts $a\in X$, $d\in Y$, $b=(\alpha,\beta)\in(X\times Y)^2$ and $c\in X\times Y$. The two moves $\alpha,\beta$ act successively, while $c$ acts once. Define the four partial injections
$$
  x_b(a)=S_\beta^{-1} S_\alpha a,\qquad
  i_b(d)=S_\beta S_\alpha^{-1}d,\qquad
  x_c(d)=S_c^{-1}d,\qquad i_c(a)=S_c a .
$$
The first two maps have the original coordinate order. The last two interchange it. Put the following faces in a four-partite three-uniform hypergraph, requiring all indicated evaluations to exist.

* $(a,d,b)$ when both swaps in $b$ are allowed, preserving $v=L(a,d)$ at both steps.
* $(a,d,c)$ when the swap in $c$ is allowed, preserving $v$.
* $(a,b,c)$ when $F(x_b(a),i_c(a))=1$.
* $(d,b,c)$ when $F(x_c(d),i_b(d))=1$.

The two paths may be required to move to a different cell at each step. The cross faces only test the displayed maps, without imposing any condition on the omitted variable. Every tetrahedron gives two cells of symbol $v$ with both crosses occupied. Call it degenerate if the two output cells agree.

There are $\Omega(n^7)$ degenerate tetrahedra. In (4) start at row $x$ of symbol $v$, go to $y$ and then $z$, or directly to $z$. Each of the three swap counts is $n$ times the indicated weight. Their choices are independent once the three cells are prescribed, and the cross faces are then automatic. The assignment recovers the intermediate cell, so no extra multiplicity occurs.

Here are maximum numbers of **degenerate** completions of one fixed face.

| Given face | Missing part size | Degenerate completions |
| --- | ---: | ---: |
| $(a,d,b)$ | $n^2$ | $\le n$ by the load of one anchor |
| $(a,d,c)$ | $n^4$ | $\le n^3$ by choosing the first anchor and then using the single-anchor bound |
| $(a,b,c)$ | $n$ | $\le1$ by $x_b(a)=x_c(d)$ and injectivity |
| $(d,b,c)$ | $n$ | $\le1$ by the same equality and injectivity |

Thus deleting $o(1)$ of each face space in its own product measure would destroy only $o(n^7)$ of these tetrahedra. By partite hypergraph removal there are $\Omega(n^8)$ tetrahedra. At most $O(n^7)$ are degenerate by the same table. A given ordered pair of different output cells with their symbol fixes $v$, hence leaves at most $n$ choices of the starting cell $(a,d)$, at most $n^3$ choices of $b$ and at most $n$ of $c$. Accordingly $C_Z(A)=\Omega(n^3)$. This proves (1).

## 4. Consequences

* The implication $C_Z(E)=o(n^3)\Rightarrow \#\mathrm{grids}=o(n^4)$ now holds without the almost everywhere opposite-sign condition in [crossed spectrum §4](crossed-spectrum.md). Its trace consequence (2) there holds for every fixed word length. More generally one such branch suffices in the nonplanar test of [grid transfer §4](grid-transfer.md). The other orientations need no separate angle assumption.
* The same four-edge conclusion applies to any linear triple system on $n$ vertices with $\Omega(n^4)$ six-edge grids. Use a random partition into three equal named parts up to rounding. Each grid survives with probability bounded below since a proper three-part arrangement exists by the three perfect matchings of $K_{3,3}$. Pad to a common order. The colour class can be taken from this tripartite restriction.
* In the Steiner link application of [joint box labels (19)](joint-box-labels.md), any positive fraction of roots with linear-sized projections and a positive grid density now gives the four-block conclusion for every fixed number of colours, using the same lifting as there. This does not yet supply the grid hypothesis on arbitrary designs.


## 5. Checks

[DATA] [check_grid_crosses.py](check_grid_crosses.py), seed 1157269, tested all restrictions of the cyclic tables of orders two and three, full and thinned cyclic isotopes through order six, and the symmetric group of degree three. There were 595 hosts, 655 grids checked against a direct intersection-graph enumeration, 11,206 swaps and 7,276 boundary anchors. The full tetrahedron test ran on 594 hosts (omitting the full cyclic order-six case), with 525,636 loaded faces, 226,794 degenerate and 847,966 proper tetrahedra. The ordered output multiplicities agreed with independent path counts. These checks do not prove removal or any asymptotic estimate.
