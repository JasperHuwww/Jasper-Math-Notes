# Why a full colour is forced at the star bound in large order

[PROOF, provisional hand proof] For all sufficiently large $n$, any star edge-colouring of $K_{n,n}$ with $2n-1$ colours has a perfect colour class. Hence it is given by the signed factorization in [star factorization §§2,4](star-factorization.md). In particular existence at this bound is equivalent in large order to a symmetric Latin table with constant diagonal and the same odd signing on the two vertex-label projections. This does not address $2n$ colours or give unbounded examples.

## 1. The defects on the three pairs of parts

Use the two presence tests of [§1](star-factorization.md). We can assume $n=2k$ and use all $q=4k-1$ colours. Denote the two palette incidence matrices by $R$ (rows) and $S$ (columns), with one column per colour. Their entries are zero or one. Let $d_c$ be the size of colour $c$, $z_c=d_c-k$ and $t_{xy}=(RS^\top)_{xy}$. Put
$$
 D_X=k(I+J)-RR^\top,\qquad D_Y=k(I+J)-SS^\top,\qquad
 \Delta=R^\top R-S^\top S .
$$
Here $J$ denotes an all-one matrix of the indicated size. Both $D$'s are nonnegative with zero diagonal by (1) of the companion note. Each has sum of entries
$$
 L=k^2-\sum_c z_c^2,\qquad
 \sum_c z_c=k,\qquad \sum_c d_c z_c=2k^2-L.                   \tag{1}
$$

For each row form a graph on its colours, joining two if their two edges form a whole component of length two in their bicoloured graph. Call these the row graphs. Define the column graphs similarly. Write $P^X_{ce}$ and $P^Y_{ce}$ for the numbers of graphs on each side containing the edge $ce$. In the graph at a row $x$, a pair fails to be an edge precisely when there is one presence. Thus its edge count is
$$
 L_x=\binom n2-\sum_{c\in x}(d_c-1)=(D_X\mathbf1)_x,
$$
and there are $L$ edges over the row graphs and $L$ over the column graphs. At a cell $(x,y)$ of colour $c$ the degree of $c$ in the row graph at $x$ and in the column graph at $y$ is the **same** number
$$
 \ell_{xy}=n+1-d_c-t_{xy}\ \in[0,k-z_c].                       \tag{2}
$$
Indeed $d_c-1$ other edges at $x$ have far endpoint incident with $c$, and $t_{xy}-1$ have their colour at $y$. The two lists are disjoint. The column computation interchanges the roles. Consequently $\sum_{xy}\ell_{xy}=2L$.

The difference in the two counts of shared vertices of colours $c,e$ comes only from length-two components. A length-three component has one shared vertex in each part. Hence
$$
 \Delta=P^X-P^Y,\qquad
 |\Delta_{ce}|\le\min(d_c,n-d_c)=k-|z_c|.                      \tag{3}
$$
For the latter bound each row component uses a distinct $c$-edge and a distinct column outside the column set of $c$. The column bound follows in the same way.

## 2. A cubic identity

Expanding the Frobenius square of $\Delta$ and using that $RR^\top,SS^\top,RS^\top$ have equal total sums gives
$$
 2\|RS^\top-kJ\|_F^2+\|\Delta\|_F^2
       =2nk^2+\|D_X\|_F^2+\|D_Y\|_F^2 .
$$
For a cell of colour $c$, the centred entry on the left is $1-z_c-\ell_{xy}$. Also $\sum_c d_c(1-z_c)^2=2L+k(k^2-L)+\sum_c z_c^3$. Substitution gives
$$
 k^3-\sum_c z_c^3+(k+2)L+\tfrac12(\|D_X\|_F^2+\|D_Y\|_F^2)
 =\sum_{xy}\ell_{xy}(\ell_{xy}+2z_c)+\tfrac12\|\Delta\|_F^2.   \tag{4}
$$
When $L=0$ the right side is zero. Then $\sum z_c^3=k\sum z_c^2$, so every nonzero $z_c$ equals $k$, and there is exactly one such colour. This part is exact for every order.

## 3. Local bounds on the right side

Write $A=R-J/2$, $B=S-J/2$. We have
$$
 AA^\top=kI-D_X-J/4,\qquad
 BB^\top=kI-D_Y-J/4,\qquad
 \Delta=A^\top A-B^\top B .
$$
Both $D$'s have operator norm at most $k$. Their largest eigenvalue is at most $k$ by the displayed identity, and nonnegativity bounds the absolute values of the other eigenvalues by it. Consequently
$$
 \|A\|_{\rm op}^2,\|B\|_{\rm op}^2\le2k,\qquad
 \sum_e \Delta_{ce}^2\le 4k^2,\qquad
 \sum_x L_x^2\le 2k^3.                                         \tag{5}
$$
For the second inequality use that each column of $A$ and $B$ has squared norm $k/2$.

At a cell of colour $c$ assign the charge
$$
 W_{xy}=\tfrac12\left(\sum_{e\sim_x c}(\Delta_{ce})_+
                      +\sum_{e\sim_y c}(-\Delta_{ce})_+\right),
$$
using the row and column graphs respectively. Then
$$
 \tfrac12\|\Delta\|_F^2\le\sum_{xy} W_{xy},\qquad
 W_{xy}\le\min\{\ell(k-|z_c|),2k\sqrt\ell\}.                   \tag{6}
$$
For the first bound expand $\Delta=P^X-P^Y$ in one factor and drop negative terms. For the other two use (3) and (5) with Cauchy. Here and below $\ell=\ell_{xy}$ within a cell calculation.

The resulting pointwise bound is
$$
 \ell(\ell+2z_c)+W_{xy}\le \ell\big(k+(z_c)_++o(k)\big) .       \tag{7}
$$
For $\ell\le k^{2/3}$ use the first bound in (6). For larger $\ell$ use the second and $\ell\le k-z_c$. The error is uniform, at most $2k^{2/3}$ inside the parentheses.

## 4. A nonzero defect would have to be maximal in the limit

Suppose along a sequence $k\to\infty$ we have $L>0$. Pass to limits for $L/k^2$ and $t=\max_c z_c/k$ in $[0,1]$. Set
$$
                         Z=\sum_{xy}\ell_{xy}(z_c)_+ .
$$
By (4), (7) and $\sum z_c^3\le tk(k^2-L)$,
$$
                  (1-t)k(k^2-L)\le Z-tkL+o(kL).                \tag{8}
$$
In fact $Z\le tkL+o(kL)$ on this sequence.

To prove this, sum the two endpoint weights $(z_c)_+,(z_e)_+$ over the $L$ row graph edges. The larger costs at most $tk$ per edge. When $L/k^2$ has positive limit, for fixed $\epsilon>0$ the smaller costs at most $\epsilon k$ except on edges within a list of at most $\epsilon^{-2}$ colours, by (1). Such edges have multiplicity at most $2k$ per unordered pair, so their total cost is $O_\epsilon(k^2)=o(kL)$. Send $\epsilon$ to zero. When $L=o(k^2)$, first use $Z\le 2tkL$ in (8) to deduce $t\to1$. Then every colour other than a maximum has $|z_e|\le k\sqrt{1-t^2}=o(k)$ by (1). This proves the claimed bound in both cases.

Now $t^2\le 1-L/k^2$, so $1-t\ge L/(2k^2)$. Dividing (8) by $kL$ gives
$$
                  L=(1-o(1))k^2,\qquad \max_c |z_c|=o(k).      \tag{9}
$$
All upper estimates in (7) summed over cells must be sharp to $o(k^3)$, since the left side of (4) is at least $2k^3-o(k^3)$ and $\sum\ell=2L$.

## 5. Large degrees cannot carry the deficit

For $\ell>0$ the expression $(\ell(\ell+2z_c)+W_{xy})/(k\ell)$ is bounded above both by $1+o(1)$ and by
$$
                       \ell/k+2/\sqrt\ell+o(1).
$$
Hence cells with $k^{2/3}\le\ell\le 3k/4$ have total $\ell$-mass $o(k^2)$. In the row graphs, the number of edges having both endpoints of degree at least $k^{2/3}$ is at most
$$
                     \tfrac12\sum_x (2L_x/k^{2/3})^2
                       =O(k^{5/3})=o(k^2)
$$
by (5). This alone would still allow large stars in these graphs. To rule those out we use the concentration of the charge at their **other endpoints**.

For a fixed small $\epsilon>0$ call a row edge strong if $\Delta_{ce}>(1-\epsilon)k$. Call a column edge strong if $-\Delta_{ce}>(1-\epsilon)k$. At cells with $0<\ell< k^{2/3}$, every incident row or column edge that is not strong loses at least $\epsilon k/2$ from the bound $W_{xy}\le k\ell$. The other term $\ell(\ell+2z_c)$ costs $o(k)\ell$ on these cells. By sharpness of (7) all but $o(k^2)$ incidences at these small degrees are therefore strong. Each row edge has a small-degree endpoint except for $o(k^2)$ edges by the preceding count. Thus all but $o(k^2)$ row edges are strong, and the same proof applies to column edges. In particular (5) gives boundedly many possible strong neighbours per colour, so the large degrees carry negligible mass as well.

## 6. The opposing requirements at one colour

Choose $\epsilon=1/100$. There cannot be four distinct columns of $A$ along a path of three strong pairs of either type. In fact for a strong pair the squared Euclidean distance of the two columns, after possibly negating one, is at most $2\epsilon k$. Their inner product has magnitude at least $k/2-\epsilon k$ since the corresponding $B$ inner product has magnitude at most $k/2$. Row strength gives closeness, column strength gives closeness after negation. Squared distance for these half-sign columns counts differing entries. Along the path the first column $a$ would have absolute inner product at least $k/2-3\epsilon k$ with each of the four. Yet
$$
 4(k/2-3\epsilon k)^2
 \le \|A^\top a\|^2
 = a^\top(kI-D_X-J/4)a
 \le k^2/2+L/4\le 3k^2/4 ,
$$
a contradiction. The same argument applies to a tree of diameter at most three, using any root.

On the other hand there are $(1-o(1))k^2$ strong row edges counted with multiplicity. For a colour $c$ the total numbers of incident row and column edges are identical by (2). The number of colours with at least $(1-\epsilon)k$ weak column incidences is $o(k)$, where weak means not strong. By (5) these colours together touch only $o(k^2)$ strong row edges. Choose a remaining strong row pair $ce$. It occurs at least $(1-\epsilon)k$ times by (3), so $c,e$ each have a strong column neighbour. These neighbours are different from $c,e$ and from each other. Indeed if the same $f$ served both, the $B$ columns of $c,e$ would be close via $f$ with at most $4\epsilon k$ differing entries, while the strong row pair gives at least $2k-2\epsilon k$ differing entries. The resulting four distinct colours give the forbidden path.

This contradiction proves $L=0$ in all sufficiently large orders, completing the reduction by §2. No asymptotic inference about the existence of the resulting factorizations is needed here.

## 7. Check boundary

The [integer checker](code/check_codex_star_defects.py) independently builds connected components on each pair of colours, verifies the presence degrees, and checks (1)–(4) and the first bounds in (6). To exercise positive defects it also uses $q>2n-1$, with $m=2n-q$. Then (1) uses $L=(2-m)k^2-\sum z_c^2$, $\sum z_c=mk$ and the leading term $k^3$ of (4) becomes $mk^3$, by the same expansions. The operator and asymptotic arguments were used only for $m=1$.

All 48 order-four boards up to renaming the seven colours have zero defect. The explicit order-sixteen board passes. Among 480 restrictions and colour refinements, 459 have positive defect, with 278868 length-two components in total. These tests check bookkeeping. They do not prove the limiting argument or yield an effective small cutoff.
