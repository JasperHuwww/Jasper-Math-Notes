# Two transports into a single actual small table

[PROOF, finite] In this note a tile means the set of actual cells in one triple of classes. We use $X,Y,Z$ for the original parts and $I,J,K$ for classes in them. The placement of $X,Y$ in the conclusion is a choice. Any two axes can play these roles.

## 1. A finite statement on a partial Latin table of classes

Let $B$ be any partial Latin table on parts of order $n$. Partition the used vertices on its three axes into classes of size at most $m$. Let $r_X,r_Y$ be the numbers on the first two axes. Assume the triples of classes used by $B$ form a partial Latin table $L$. For $e=(x,y,z)\in B$ write $I=I(x), J=J(y)$ and $K=K(z)$. Use $\nu_B=\mathcal N_B/n^5$ and $p_B$ from [local cube loads](local-cube-loads.md). Then there are

* a single actual tile $B_*=B_{I_*J_*K_*}$,
* partial injections $a_I:I\to I_*$ for each $I$ and $b_J:J\to J_*$ for each $J$,
* partial injections $c_I,d_J$ on the whole symbol part, one for each $I$ and each $J$,

such that the set $B_0$ of original cells for which **both**
$$
          (a_I x,y,c_I z)\in B,\qquad
          (a_I x,b_J y,d_J c_I z)\in B_*                           \tag{1}
$$
has size at least
$$
     \frac{n^2}{r_X r_Y m^2}\sum_{e\in B}p_B(e)^2
                  \ \ge\ \frac{n^4}{r_X r_Y m^2}\nu_B^2 .        \tag{2}
$$
We take $B$ nonempty. Every displayed lookup must exist. In particular the row mapping is shared across all tiles of a row class, and the label mapping across all tiles of a label class. The third mapping is allowed to depend on the pair via the indicated composition. An output tile on the first step, if used, is determined by $I_*,J$. The second output tile is independent of the source. The maps are restrictions of compositions of two actual matching lookups each, as specified below. There is no need to identify approximate group elements on different tiles.

For any nonnegative cell weights on $B$, the first bound of (2) holds for the weight of $B_0$ with $\sum_{e\in B}p_B(e)^2$ replaced by (4) below. The second bound is only asserted without weights. All transport computations use $B$, even when it is a subtable of a larger host.

## 2. Selecting the anchors

Use the positive maps of local cube loads §1 with $Y$ as entry part. Write $L_B(x,z)=y$. The anchor consists of two cells $(u,y_0,v),(u',y_0,v')$ of $B$ with the same label. The first map acts by
$$
 L_B(x,v)=L_B(x',v'),\qquad L_B(u,z)=L_B(u',z'),
$$
on the two coordinates separately. A success at a cell $e=(x,y,z)$ additionally requires $f=(x',y,z')\in B$. Let $P(e,f)$ be the sum of the masses of these successful anchors, at $1/n^3$ each. In the second step use $X$ as the entry part, acting on $Y,Z$ by the analogous rule, with transition weights $Q(f,g)$. Both matrices are symmetric by anchor reversal. Both have row sum $p_B$ by the three-axis identity. Thus the raw sum over independent pairs of successful moves is
$$
                 \sum_{e,f,g}P(e,f)Q(f,g)=\sum_f p_B(f)^2.       \tag{3}
$$
In the weighted variant at starting cells use
$$
             \sum_{e,f,g} w(e)P(e,f)Q(f,g)
                         =\sum_{e,f}w(e)P(e,f)p_B(f)              \tag{4}
$$
instead. These identities use **no** permutation completion or cut estimate.

For a proposed source class $I$ and target $I_*$ retain as eligible first anchors all those for which the quotient lookups for the row map exist and send $I$ to $I_*$. Explicitly, the two class entries at $(I,K(v))$ and $(I_*,K(v'))$ must exist and agree. Their common value is determined by the first pair. For each of the at most $n^2$ choices of $u,v$ this determines at most one class for $v'$ by the partial Latin property of $L$, hence at most $m$ actual values. Each fixes $u'$ from the actual entry at $(u,v)$. Thus there are at most $n^2 m$ eligible anchors. Every first success from $I$ has exactly one such target class, and **every** defined row image on $I$ under an eligible anchor lies there. The second anchor has the same properties with $J,J_*$, using $X$ as entry part.

Choose $I_*,J_*$ independently and uniformly from their parts. At each source $I$ sample a first eligible anchor with mass $1/(n^2 m)$ per anchor, using an empty map for the remaining probability. At each source $J$ independently sample a second anchor by the same rule with its chosen target. Use these maps for the entire input class on the first or second axis, with the corresponding maps on the third part denoted $c_I,d_J$. In the second step the original $J$ is unchanged by the first step. For each cell and fixed pair of successful anchors, the target pair is uniquely determined and that pair of anchors is used with probability
$$
                  \frac1{r_X r_Y n^4 m^2}.
$$
Relative to (3) or (4) the factor is $n^2/(r_X r_Y m^2)$. If $I_*,J_*$ do not specify a tile there is no success. Taking an outcome of at least the mean proves the first inequality of (2), and Cauchy with $|B|\le n^2$ proves the second.

If $r_X,r_Y\le Cn/m$ and $\nu_B\ge c>0$, then $|B_0|\ge (c/C)^2 n^2$. Within each source tile (1) is injective. Thus $|B_*|\gg_{c,C}m^2$. The same lower bound holds for the number of different intermediate cells in units of $nm$ since a fixed intermediate cell has at most $r_X$ preimages. For a fixed $I_*$ we used at most one first anchor per source $I$, and similarly on the second axis. For $r_X,r_Y=O(n/m)$, specifying the chosen actual anchors and targets takes $O((n/m)\log(2n))$ bits given $B$ and its partitions. This is a description of maps relative to the table, not a reconstruction of $B$.

## 3. Cover and same-label comparisons

Assume now that $r_X,r_Y=O(n/m)$, and for every fixed $\eta>0$ the ordinary cube density on every submark of $B$ of size at least $\eta n^2$ is bounded below by a positive constant depending on $\eta$. In particular this applies under the hypotheses of [three-axis tiles](three-axis-tiles.md) on any one of the positive-density tables obtained there. The label degrees into the opposite side are bounded below after $o(n)$ label exceptions by the cut conclusion on $D$. Use [neighbour octahedra §1](neighbour-octahedra.md) on each fixed-density mark. Reapply (2) to the remainder as long as it exceeds $\eta n^2$. This gives a **bounded list** of (1) covering $B$ up to this loss, with actual reference tiles in $B$. Each covered edge may be assigned just one name and the intermediate cells need not lie in that same named source. Alternatively take a common refinement of the three separately obtained covers for the three choices of the third part. The targets need not agree across choices.

A different finite comparison is useful inside a family of tiles sharing one label class $S$ of size at most $m$. Allow arbitrary marks $A_i$ on such tiles, in any number, with
$$
                  \sum_{e\in A_i}p_B(e)\ge d m^2.
$$
Assume all tiles have sides at most $m$. In the space of arrays on $S^4$ with inner product $m^{-3}\sum$, set $f_i=q_{A_i}/m$ and $g=q_B/n$, restricting to $S^4$. Each has norm at most one, and $\langle f_i,g\rangle\ge d^4$ by [local cube loads (3)](local-cube-loads.md). Hence for **every** probability distribution on the indices,
$$
     \mathbb E_{i,j}\mathcal N(A_i,A_j)\ge d^8 m^5,\qquad
         \mathcal N(A_i,A_j)=\sum_\lambda q_{A_i}(\lambda)q_{A_j}(\lambda), \tag{5}
$$
with independent draws. For example one can choose at most $\lceil 2d^{-8}\rceil$ of these marks so that each other mark has mixed count at least $d^8m^5/2$ with one of them. Indeed greedily adjoin a mark missing this threshold against all previous ones. On a list of length $a$ the uniform average divided by $m^5$ would be at most $1/a+d^8/2$. Apply (5). This works simultaneously for the family of **all** submarks meeting the load condition.

A mixed count at least $t m^5$ gives a single pair of coordinate injections carrying at least $t m^2$ cells into the other mark, preserving the label. Indeed index by two opposite anchor cells with the same label, one from each mark. There are at most $m^3$ indices and the two other corners specify the separate injections as in §2. Here the two tables need not use the same row and symbol sets. This comparison fixes an entire label axis. In (1) the two target axes are synchronized across classes but neither is fixed.

## 4. Group coordinates under the two maps

Suppose on $B$ there are metric coordinates with
$\operatorname{dist}(X_x Z_z,Y_y)\le\epsilon$ on each cell and bi-invariant distance. For a chosen pair of first anchors as in §2 put $a=Z_v Z_{v'}^{-1}$. On every successful row map
$$
       X_{x'}\simeq_{2\epsilon} X_x a,\qquad
       Z_{z'}\simeq_{4\epsilon}a^{-1} Z_z.                        \tag{6}
$$
The second estimate follows from the real success and the first comparison. For the second anchor write its end cells as $(w,l,t),(w,l',t')$ with common row. It sends $(y,z')$ to $(y',z'')$ using a common row at $(y,t),(y',t')$ and a common row at $(l,z'),(l',z'')$. Thus for $b=Z_t^{-1} Z_{t'}$,
$$
       Y_{y'}\simeq_{2\epsilon}Y_y b,\qquad
       Z_{z''}\simeq_{4\epsilon} Z_{z'} b.
$$
Consequently the images in (1) obey
$$
 \boxed{\quad X_{a_I x}\simeq_{2\epsilon} X_x a(I),\qquad
       Y_{b_J y}\simeq_{2\epsilon} Y_y b(J),\qquad
       Z_{d_J c_I z}\simeq_{8\epsilon} a(I)^{-1}Z_z b(J).\quad}    \tag{7}
$$
The last error can also be taken as $6\epsilon$ by using only the two actual endpoint cells and the first two estimates. There is no commutative rearrangement in these expressions.

In the setting of §3 such a metric restriction can be made before every selection, using a fixed budget in [Gowers–Long 1.9](https://arxiv.org/pdf/1904.08732#page=9) as in neighbour octahedra §3. Apply (2) with the resulting positive-density chart itself as $B$, taking all anchors in that chart. The varying groups may depend on the step of the cover. The chart used in one step and the two translating lists above serve **all** its retained source tiles.

## 5. Counting the unresolved third coordinates

Let $r=n/m$ tend to infinity and $r_X,r_Y=O(r)$. Suppose $|B_0|\gg n^2$ in (1) and every dense subset of the class table has $\Omega(r^3)$ ordered reciprocal boxes at the $K$ part, as in three-axis tiles §5. For $e_*\in B_*$ mark the classes whose retained cells map to $e_*$. Each used tile contributes at most one such cell to that mark, so $\Omega(m^2)$ choices of $e_*$ have $\Omega(r^2)$ marked tiles.

Consequently there are $\Omega(r^3m^2)$ choices of $e_*$ and classes $I\ne I',J\ne J'$ with all four source tiles hitting that very cell, the two diagonal tiles having the same symbol class $K$. Their original rows are a common $x$ on $I$ and a common $x'$ on $I'$, and similarly for the two original labels, by the shared injections. The two diagonal symbols $z,z'$ satisfy
$$
       a(I)^{-1} Z_z b(J) \simeq_{12\epsilon}
                       a(I')^{-1} Z_{z'} b(J')
$$
in the metric version. They need not be equal.

If $N=O(n^2)$, only $O(n^2)$ of these choices can have $z=z'$. Indeed the four cells in that case span at most seven vertices. There are boundedly many orders and the cells recover their four classes and $e_*$ for this one system of maps. Thus even a fixed positive fraction of exact diagonal agreements would contradict the quadratic bound. For example it is impossible to have $d_J c_I$ given on all retained cells by a single partial injection per symbol class $K$. The same holds if this fails at only $o(n^2)$ cells, by discarding them before the density argument. This is the coordinate missing from the two-stage conclusion.

## 6. The third symbol is diffuse in both directions

Under the hypotheses of §5 including the quadratic count, the surviving cells obey a stronger restriction. Write
$$
      w(z,z_*)=\#\{(x,y,z)\in B_0:d_J c_I z=z_*\}.
$$
Then
$$
  \sum_K\sum_{z_*\in K_*}\max_{z\in K}w(z,z_*)=o(n^2),
       \qquad
  \sum_z\max_{z_*\in K_*}w(z,z_*)=o(n^2).                        \tag{8}
$$
In the first inequality one may even predict $z$ by $(K,e_*)$ rather than $(K,z_*)$. Indeed choose one value per input and retain every correct prediction. If this keeps positive density, the count in §5 on the retained cells gives $\Omega(r^3m^2)$ exact agreements, since each pair of opposite tiles in that test uses the same $K,e_*$. The maxima for $z$ are therefore negligible uniformly.

For the other direction choose the maximizing function $f:z\mapsto z_*$. In class $K$ discard its targets having more than $L$ preimages within $K$. There are at most $m/L$ such targets. In one tile each target symbol occurs on at most $m$ retained cells by injectivity, so the discarded successful predictions cost $O(r^2m^2/L)$. The rest cost at most $L$ times the first sum of (8). Take $L$ fixed and then let it tend to infinity. Thus no list of any fixed bounded size works on a positive fraction in either direction.

Equivalently, on cells sampled uniformly in $B_0$, the conditional laws of $z_*$ given $z$, and of $z$ given $(K,e_*)$, have maximum atom tending to zero in mean. In particular for the matrix $w$,
$$
                     \sum_{z,z_*} w(z,z_*)^2=o(n^3).
$$
Indeed the row sums are at most $n$. This is a joint statement on actual incidences. It does not say that the probability of equality is small under arbitrary extra conditioning on the two tile indices.

Here is a finite way to state the required quotient lower bound in the reverse test. For a fixed $e_*$ and any predictor let $U(e_*)$ be its correctly predicted triples of classes with a retained preimage of $e_*$. Each triple counts just once. The sum over $e_*$ of the numbers of ordered reciprocal boxes at $K$ in $U(e_*)$ is at most $24N$, by the four-cell reconstruction of §5. For $r$ large the hypothesis on every dense submark of $L$ is exactly what permits conversion to (8). No lower bound is used for a sublinear list at a single class.

## 7. A further distinction on quotient grids

Assume also the hereditary grid count of [three-axis tiles §5](three-axis-tiles.md), with all three numbers of classes $O(r)$. Among the choices of a reference cell and a grid in the class table all of whose tiles hit that cell, there are $\Omega(m^2r^4)$ choices in total. But only $o(m^2 r^4)$ can identify even **one** of the three pairs of original symbols at a common symbol class.

Indeed, let $a(K,e_*,z)$ count tiles of symbol class $K$ mapping a cell with symbol $z$ to $e_*$. The stronger version of (8) gives
$$
      \sum_{K,e_*}\max_z a(K,e_*,z)=o(n^2),\qquad
                   \sum_z a(K,e_*,z)=O(r).
$$
A fixed pair of tiles in a specified symbol slot of the grid has $O(r)$ completions. In the row-label projection the six edges form a cycle, with the given pair opposite. They prescribe two rows and two labels. Choose the third row, reading the two other symbols from that row and the given labels. These symbols determine the last label if consistent. Thus a union bound over the three slots costs at most
$$
   O(r)\sum_{K,e_*,z} a(K,e_*,z)^2=o(n^2r^2).
$$
The distinct class rows and labels lift to exactly three actual rows and three actual labels by the shared maps. Almost all these lifts have **six** actual symbols. Thus the quotient grid count even with one common reference cell cannot itself be used as the six-edge grid count in the host.

## 8. Finite accounting

[DATA] [Checks](code/check_codex_tile_transports.py) on 48 small tables include 58,730 eligible anchors, 528 mixed inequalities, 30,874 quotient boxes and 2,592 predictor inequalities. A noncommuting example distinguishes the two multiplication orders in (7). The checks concern the finite argument through §6.
