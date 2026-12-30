# Simultaneous partitions of three axes and the induced grids

[PROOF, provisional hand proof] Use [label tiles](label-tiles.md) at the same local saturation, with the same growing $m=\lfloor n/r\rfloor$ and the same two systems of disjoint label groups. The argument retains more of the crossed trace than the existence of dense monochromatic rectangles. It is separate from the transfer of [cross tiles](cross-tiles.md).

## 1. Statement

On either side write $\mathcal A$ for the $\Theta(r)$ label groups of size $\Theta(m)$ and $\mathcal B$ for the set of actual cells labelled in their union. Fix any positive-density mark $B\subseteq\mathcal B$. There is a submark $B_1$ of positive density with the following description.

* There are disjoint row classes, disjoint symbol classes, and the original disjoint label groups. All used classes have sizes between $cm$ and $Cm$ and there are $\Theta(r)$ on each axis.
* The hit triples of classes of $B_1$ form a **partial Latin table** $L$ of order $O(r)$, padding the sides as necessary. Each triple supports at least $cm^2$ cells of $B_1$ and has minimum degree at least $cm$ on its used vertices. Its internal four-edge count on at most seven vertices is at most $Cm^2$.
* Every positive-density subset of $L$, measured in units of $r^2$, has $\Omega(r^4)$ actual grids of classes and $\Omega(r^3)$ reciprocal occupied crosses of classes in **each** orientation. A grid is six triples on nine vertices with intersection graph $K_{3,3}$. Its vertices here are classes.

The constants are uniform along the sequence at fixed lower density, and the last two lower bounds can also depend on the subdensity. The first two assertions hold with a bounded list of such partial Latin tables covering $B$ up to any fixed loss in units of $n^2$, edge-disjointly. The label groups are the same in all of them. The third assertion applies to every member retained at positive lower density.

The row and symbol partitions need not be the same from one member to the next. The result gives neither a full half-dense quotient nor a lift of a grid to a grid of original vertices.

## 2. Many rectangles with a frequent group word

For an ordered rectangle of actual cells mark its word by the four label **groups** in row-major order. Let $N_{\bf a}(B)$ count the rectangles of word $\mathbf a$, using ordered rows and symbols and allowing repetitions. For any dense $B$ as in §1 we claim
$$
             \sum_{\mathbf a} N_{\mathbf a}(B)^2\gg n^5 m^3,\qquad
             \max_{\mathbf a} N_{\mathbf a}(B)\le C_1 n m^3.    \tag{1}
$$
For the second inequality choose a first row, its two incident labels, and one label at the second row on a prescribed column. Latin uniqueness fixes the rest. The first inequality uses [label tiles §§3–4](label-tiles.md). With $B_0\subseteq B$ obtained by restricting to equal-sized subsets of labels of size $l=\Theta(m)$ in some of the groups, that note gives
$$
       \sum_{\mathbf a}\frac{N_{\mathbf a}(B_0)^2}{n^4 l^4}
          =\operatorname{tr} T_P^2
             \ \ge\ \operatorname{tr} T_P^4\gg r .
$$
No two of the smaller groups are taken in the same original group. This proves (1).

In particular for some fixed $\delta>0$ the words with count at least $\delta n m^3$ account for $\gg n^4$ rectangles, since the total count is at most $n^4$. There are at most $n^3/(\delta m^3)$ such words. Repeated row or symbol has cost $O(n^3)$. Coincidences among the four groups cost $O(n^3 m)$ since any two positions have at most $n^2$ completions per pair of specified individual labels. Both losses are negligible.

## 3. Large overlaps at adjacent positions

Cover cells of $B$ by the individual-group subtables of label tiles §5 with loss less than half the density of $B$. Give each covered cell one name in its group. Call the resulting positive mark $B'$. Each name $S$ has row set $X_S$ and symbol set $Z_S$ of size at most $Km$. Within a fixed group there are at most $Kr$ names and each row or symbol belongs to at most $K$ corresponding sets, for a fixed $K$. Apply (1) **to $B'$** and choose $\delta$ afterwards.

If the two cells of the top row of a rectangle have names $S,T$, we may require
$$
                      |X_S\cap X_T|\ge\eta m                       \tag{2}
$$
for some fixed $\eta>0$. More precisely, for one prescribed group word the number failing (2) is at most $K^2\eta m\,n (K'm)^2$, where $K'm$ bounds a group size. Choose first the bottom row and its two labels to fix both symbols. The two top names then have at most $K$ choices each from those symbols and the top groups. Once their intersection is small there are fewer than $\eta m$ choices of top row. The same argument applies to the bottom row and to both columns, using symbol-set intersections on columns. Thus for small enough $\eta$, at least half the copies of *every* frequent word pass all four tests. In particular there are $\gg n^4$ passing rectangles.

For such a rectangle let the top left cell be $(x,i,z)$ of name $S$, the top right one have name $T$ in group $P$, and the bottom left one have name $U$ in group $Q$. For fixed $P,Q$ and top left cell there are at most $(K'm)^2$ possible rectangles, by choosing the two remaining adjacent labels. There are $O(r^2)$ choices of $P,Q$. Consequently we can fix a pair $P,Q$ such that $\gg n^2$ distinct top left cells have
$$
 \begin{split}
      x&\in X_T,\quad |X_T\cap X_S|\ge\eta m\qquad (T\text{ in }P),\\
      z&\in Z_U,\quad |Z_U\cap Z_S|\ge\eta m\qquad (U\text{ in }Q).
 \end{split}                                                       \tag{3}
$$
This is where using two neighbours of one corner makes the axes simultaneous.

## 4. A partial Latin table of classes

Independently assign each row covered in $P$ to one of the at most $K$ names there containing it, uniformly. Use an independent similar assignment of symbols in $Q$. Choose one witnessing pair $T,U$ per cell in (3). In expectation at least $K^{-2}$ of these cells have the witnessing assignments. Keep such an outcome. Use the resulting disjoint row and symbol classes, indexed by $T,U$.

Fix a row class $T$ and one label group $A$. At most $K^2/\eta$ names $S$ in $A$ can satisfy its intersection bound in (3), by adding the intersections inside $X_T$. For each of these $S$, at most $K^2/\eta$ names $U$ in $Q$ can satisfy the second bound by adding intersections inside $Z_S$. Thus $(T,A)$ has only boundedly many possible $U$. The reverse argument bounds the number of $T$ at fixed $U,A$. In particular there are $O(r^2)$ hit triples.

Discard triples with fewer than $\lambda m^2$ assigned cells for sufficiently small fixed $\lambda$, preserving positive density. Now for fixed $T,U$ the number of possible $A$ is at most $K^2/\lambda$ by counting actual cells in the disjoint row-symbol box. Peel within each triple at degree $c_0m$ for small enough $c_0$, costing at most $(2K+K')c_0m^2$ cells there. Discard triples of internal count above $C_2m^2$ with $C_2$ large by summing these counts and using $N=O(n^2)$. Keep a positive-density mark. The remaining triples have bounded pair loads on all three projections. Greedily colour conflicts of triples sharing a pair with a bounded palette and keep a largest class in cell mass. Its support is the partial Latin table $L$. Every used class has size $\gg m$ by linearity and the cell count in any one of its triples. There are $\Omega(r^2)$ triples, forcing $\Omega(r)$ classes per axis as well. This gives the first two conclusions.

For the bounded-list version, at every fixed lower bound on the residual density the extracted positive mass has a uniform lower bound by the proof, or by applying it to a contrary subsequence. Iterate on residual marks above the loss threshold.

## 5. The compressed trace on any dense subset of the class table

Fix $L_0\subseteq L$ of size $\gg r^2$ and let $B_2$ consist of the retained real cells of those triples. Its size is $\gg n^2$. Apply label tiles (5) to $B_2$, retaining the fourth trace, not just its square estimate. Write $T_0$ for the tensor matrix (1) of [comparison traces](comparison-traces.md) on the partial Latin table $L_0$ with full mark and padding order $R=\Theta(r)$. We claim
$$
                   \operatorname{tr} T_0^4\gg r.                  \tag{4}
$$
Indeed, a real rectangle counted in an entry of $T_P$ projects onto an ordered rectangle of the same word in $L_0$, with at most $(C_3 m)^4$ lifts per class rectangle by choosing the two rows and the two symbols. The denominators of the two matrices are $n^2l^2$ and $R^2$, respectively. Since $l=\Theta(m)$ and $Rm=O(n)$, after padding $T_P$ by zero entries we have $0\le T_P\le C_4 T_0$ entrywise in the matching group bases. Each factor in a fourth trace is nonnegative, giving (4).

By the contrapositive of [crossed spectrum §1 (2)](ramsey/crossed-spectrum.md), (4) gives $\Omega(r^4)$ grids of classes in $L_0$. Apply [grid crosses (1)](ramsey/grid-crosses.md) for all three reciprocal counts. These two inputs are used just on the class table, which is partial Latin after §4. In contrast, the original half host has $o(n^4)$ grids by the angular test of crossed spectrum §4. Choosing four actual coordinates per class rectangle gives an upper bound on the number of lifts, with no converse lower bound for consistent lifts of the six triples in a grid.

## 6. Finite accounting

[DATA] [Checks](code/check_codex_three_axis_tiles.py) counted 3,566 different words across 70 boards, including 9,722 choices of word and side admitting a thin intersection. They checked both orientations in §3, the bounds on pair loads for 544 selected triples and the fourth-trace comparison on all 70 boards. On 30 full cyclic boards the lift count for every class rectangle is exactly $m^4$ before the extra restriction of the groups.
