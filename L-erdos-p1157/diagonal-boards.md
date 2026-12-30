# Rooted square arrays from an absolute-accuracy chart

[PROOF, provisional hand proof] Under (1) of
[rounded directions](rounded-directions.md), for each fixed $h\ge2$,
a board in this note consists of $h$ distinct rows and $h$ distinct
symbols with all $h^2$ positions in the chart and the same label
at the $h$ main diagonal positions. Its vertices include the labels
at **all** its cells.

For every fixed $L$ all but $o(n^2)$ cells of the chart are the
first diagonal cell of $L$ such boards pairwise disjoint in vertices
outside that cell. This holds in each entry orientation. For every
fixed palette one can require the boards at a cell to be entirely
of the cell's colour, with only $o(n^2)$ exceptions in total.
In addition the off-diagonal labels of each board can be required
to be either all distinct or equal precisely at reflected positions.
The type need not be prescribed.

## 1. Directions also in the stable case

We first show that for every sequence of charts, the maximum size
of a separated list satisfying [rounded directions (4)](rounded-directions.md)
in $B^{4000}$ tends to infinity. Suppose on a subsequence it is bounded.
Run [bounded kernel §§1–2](bounded-kernel.md). The number of insertions
is bounded immediately, with no hypothesis on the number of rectangles.
At termination the local quotient has $|[D]|\gg n$ and the same
bounded approximate group constant. Use just the abelian-list step of
[bounded kernel §4](bounded-kernel.md). In $\mathcal A^4=[D^8]$
there are arbitrarily many distinct pairwise commuting classes.
Their representatives $r_i\in D^8$ have pairwise distances $>a$
since $K$ contains the relative $a$-ball about the identity.

All the elements
$$
                     r_i r_j r_i^{-1}r_j^{-1},\qquad i<j,
$$
belong to $K$. Indeed this word of length at most 32 in $D$ represents
the identity class by the exact short products. The kernel lies in
boundedly many balls of radius $a$. Colour each ordered-forward pair
by a covering ball and use finite Ramsey to retain a growing ordered
list on which these commutators are within $2a$ of one another.
For $i<j<k$ this implies
$$
                  d((r_j^{-1}r_i)r_k,r_k(r_j^{-1}r_i))\le2a .
$$
Right multiplication of the two commutators by $r_k$ compares the
conjugates of $r_k$ directly. Consequently differences from disjoint
successive index intervals commute with each other to error at most
$4a\le\sigma$.

For any fixed $l$ take $l$ successive intervals each of length $l+1$
and choose one difference per interval. With $j$ the last index of the
interval the $l$ options are mutually separated by more than $a$.
Each earlier chosen difference excludes at most one option within
distance $a/3$. Thus $l$ differences separated by more than $a/3$
can be chosen in $D^{16}\subseteq B^{32}$. This contradicts bounded
list size. It also gives another route to the metric theorem avoiding
the transversals and the abelian square count once the abelian list
is obtained.

## 2. Arbitrary forbidden sets at all diagonal cells

Assign to each chart cell $e$ a set $F_e$ of at most $k$ vertices
outside $e$, for any fixed $k$. We claim there is a board for which
every diagonal cell $e$ avoids its assigned set in the sense that
**no** board vertex belongs to $F_e$.

Use [rounded directions §§3–4](rounded-directions.md) with the
alphabet $[h]^2$ in density Hales–Jewett. The density threshold and
the centre lists are unchanged. At each slot sample an ordered
injection from $[h]$ into the corresponding pool, independently across
slots. A line gives $h^2$ actual cells, with distinct rows, distinct
symbols and common diagonal label by the same comparison of two
wildcard settings at a time. For every sample there are $\gg n^2$
board-line incidences, counting by centre pair and line.

Fix a word line, a diagonal index $i$ and an actual cell $e$ at
that index. Its two coordinates determine the centre pair given
its two strings. If a forbidden row or symbol is used at another
index $j$, expose all choices except the letter for $j$ at one
wildcard slot. The centre pair is fixed by the exposed data because
$j\ne i$. Separation at that slot permits at most one remaining
choice for the forbidden row or symbol. A forbidden **label** can
occur only off the diagonal. At an off-diagonal position $(j,l)$
at least one of $j,l$ differs from $i$. Leave the letter for that
index unexposed at one wildcard slot. The other axis at the position
is then fixed, so the forbidden label determines the moving vertex
uniquely by the original Latin property. Separation again leaves at
most one choice.

Thus the expected number of incidences failing any of these tests
is $O_{h,p,k}(n^2)/(\min_j |S_j|-h+1)=o(n^2)$ for the fixed word
length $p$. This proves the claim. In fact there are $\omega(n^2)$
distinct valid boards by the same exposure with a prescribed second
row. The restrictions were assigned at the diagonal cells only.

## 3. Cleaning and disjointness

First use §2 at a sufficiently large fixed board size $H=H(h)$.
Colour each ordered increasing subset of the indices of size at most
four by the complete pattern of equalities among its off-diagonal
labels. Finite Ramsey gives a subboard of size at least $\max(h,5)$
homogeneous for each subset size. Equality between positions using
three or four different indices is impossible on it. If an order
pattern forced such an equality, choose an index used at only one
of the two positions and vary it in two ways, preserving the order
and fixing all others. This is possible by leaving one gap in the
chosen ordered subset at that index. The resulting equality repeats
a label in a single row or symbol column. For positions using two
indices only reflection is possible, and the two-index colouring
makes this uniform. Restrict to $h$ indices. Validity at all surviving
diagonal cells is inherited.

If a fixed positive-density subset of chart cells failed the rooted
claim, use that subset itself as the chart with the same metric
tolerance. At each such cell take a maximal collection of disjoint
boards of the required types rooted there in the **original** chart,
with disjointness outside the three root vertices. There are fewer
than $L$ boards. Use their vertices outside the root as its forbidden
set, of size at most $(L-1)(h^2+2h)$. The preceding result gives a
new board avoiding that set at each diagonal cell, contradicting
maximality after ordering any of them first. For colours apply this
argument to each positive-density class, passing to subsequences
as necessary. The same proof allows any bounded number of extra
forbidden vertices at each root.

## 4. Consequence without a preassigned chart

By [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9)
a sequence with $\mathcal N_E\ge c n^5$ supplies such a chart of
fixed positive density. Hence a positive proportion of the original
cells have the rooted conclusion, simultaneously for all three entry
axes and all fixed $h,L$ along a slow diagonal. This is a positive
proportion in the original host and an all-but-negligible assertion
in the chart. The result also survives removal of a sufficiently small
fixed fraction in $n^2$ units, by applying the chart proof to what
remains of that chart. It does not assert such a chart on every
dense subtable of the host.

## 5. Checks

[DATA] [Finite checks](code/check_codex_diagonal_boards.py) use a binary
central extension whose forward commutators are all equal and nontrivial.
The tests covered 276 such commutators, 10,626 commuting differences,
4,044 rooted boards, 8,880 forbidden label exposures and both cleaned
types. They do not prove the asymptotic extraction.
