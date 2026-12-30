# Intercalates, Pasches and the ordinary octahedron test

**Update, 2026-12-30.** Under one-pivot subcubic count at density tending to half see [triangle switches](triangle-switches.md) and [ambient switches](ambient-switches.md). They cover even ambient intercalates touching the mark. The arbitrary-density fixed-palette statement below has a different count hypothesis.

[PROOF, provisional hand proof] The finite trace comparison below specializes [mixed four-table tests §1](mixed-four-tables.md). The qualitative step uses the earlier local [metric proof guide](metric-roadmap.md), including the external inverse and structure theorems specified there. It applies to exact avoidance and quadratic budgets. An $o(n^3)$ bound on monochromatic rectangles does not suffice for this argument.

## 1. The finite comparison

Let $E$ be a partial Latin table with parts $X,D,Y$ of size $n$, labelled by $Y$. Write $m=|E|$ and $I$ for its unordered intercalate count. Define real symmetric matrices on **all** $n^2$ positions by
$$
 A_{xz,tu}=1_{\{E(x,u)=E(t,z)\}},\qquad
 B_{xz,tu}=1_{\{E(x,z)=E(t,u)\}},
$$
requiring both entries in an equality to be present. Write $\mathcal N$ for the number of ordered pairs of rectangles with the same four labels in the same order, allowing repetitions. With ordinary counting traces,
$$
            \operatorname{tr}AB=m+4I,\qquad
            \operatorname{tr} A^4=\mathcal N_{\rm tr}.                     \tag{1}
$$
Here $\mathcal N_{\rm tr}$ matches the second rectangle with transposed slots. In the first identity coincident rows or columns force the same position, and in all other cases each intercalate has four choices of first position. For the second, put the four cyclic position indices at $(x_i,z_i)$ with $i$ modulo four. The rectangles on rows $x_0,x_2$ and columns $z_1,z_3$, and on rows $x_1,x_3$ and columns $z_0,z_2$, match after **transposing the second array of labels**. Thus the raw trace requires an orientation check.

In fact the four equalities are
$$
 E(x_0,z_1)=E(x_1,z_0),\quad E(x_2,z_1)=E(x_1,z_2),\quad
 E(x_2,z_3)=E(x_3,z_2),\quad E(x_0,z_3)=E(x_3,z_0).
$$
This **mixed** count need not equal $\mathcal N$. We have
$$
            \operatorname{tr} A^4=\mathcal N_{\rm tr}\le\mathcal N, \tag{2}
$$
by Cauchy between the rectangle multiplicities and their permutation by transpose. In particular a transposition of the entire table is harmless for the norm but transposing just one copy matters.

Let $d_y$ count the positions with label $y$. The nonzero eigenspaces of $B$ have an orthonormal basis of normalized label indicators $b_y$ with eigenvalues $d_y$. By Jensen in the spectral measure of $A$,
$$
             \sum_{d_y>0}|\langle b_y,A b_y\rangle|^4
                     \le\sum_{d_y>0}\langle b_y,A^4 b_y\rangle
                     \le\mathcal N_{\rm tr}.
$$
Hence, including empty tables,
$$
    (m+4I)^4\le\mathcal N_{\rm tr}
                    \Big(\sum_y d_y^{4/3}\Big)^3
                   \le\mathcal N\, n m^3 .                        \tag{3}
$$
The first inequality is Hölder and the second uses $d_y\le n$. For full tables with $n>1$ one may remove the common constant unit vector of $A,B$ of eigenvalue $n$. The compression of $B$ off constants has $n-1$ remaining eigenvalues $n$. Thus
$$
                  (4I)^4\le n^4(n-1)^3(\mathcal N_{\rm tr}-n^4).  \tag{4}
$$
The fourth power comparison also follows with $n^7\mathcal N$ on the right of (3) by keeping both norms in mixed four-table tests §1. The four constraints are the intercalate cells. Each pair of them shares exactly one of the six formal vertex variables, giving $K_4$.

## 2. Consequence at the quadratic scale

Here is the precise local result used from [ordinary scarcity §1](ordinary-scarcity.md). If $\mathcal N\ge c n^5$ at fixed $c>0$, any fixed finite colouring of the occupied cells has one colour with $\omega(n^2)$ nontrivial matched rectangles in **each** prescribed orientation. The rectangles in different orientations may be different. For the dependency check, [Gowers–Long, Theorem 1.9](https://arxiv.org/pdf/1904.08732#page=9) uses the ordinary count. Fix $b=10^{15}$ once and take a largest colour on the positive-density chart. The product coordinates are separated within each part, and inversion and rearrangement preserve the error in the bi-invariant metric. The remaining passage to actual rectangles uses [rounded directions](rounded-directions.md), [bounded kernel §§1–2](bounded-kernel.md) and the [short stable step](metric-roadmap.md) using [Breuillard–Green–Tao, Theorem 2.10](https://arxiv.org/pdf/1110.5008#page=13). The line length for [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2) is chosen after obtaining the covering constants in the chart. These local passages are hand proofs, not part of the quoted inverse theorem.

It follows from (3) that if a fixed colouring has only $O(n^2)$ monochromatic nontrivial matched rectangles in a prescribed orientation, then
$$
                           I=o(n^3).                              \tag{5}
$$
An odd signing is such a two-colouring with zero successes. No bound on the holes is needed. There is also no exception for the class of signed factorizations coming from a perfect colour in [star factorization](star-factorization.md). In particular any unbounded family of those optimal star boards would have $o(n^3)$ intercalates in its underlying symmetric **Latin** table. This statement concerns the table before the edge colours are split.

The conclusion persists on every sublist of intercalates, even without any regularity of the sublist, by nonnegativity. Also $\sum_w k_w^2=o(n^5)$ for the distinct-letter records of [four returns](four-returns.md) under the same qualitative input. The uniform finite bound there and the [helper bound without the group inverse theorem](local-helpers.md) remain separate. The metric route does not supply their explicit finite estimates.

## 3. Marked ambient copies

More generally let a mark $M\subseteq E$ admit the fixed colouring with $O(n^2)$ monochromatic rectangles in one orientation, counting only rectangles wholly in $M$. Then the number of **ambient** intercalates meeting $M$ in even one cell is $o(n^3)$. Indeed restrict just that role of the four constraints to $M$. Now use the one-role inequality of [mixed four-table tests (1)](mixed-four-tables.md) to obtain the lower bound $(Q/n^3)^8\le\mathcal N_M/n^5$ for $Q$ ordered assignments, so $\mathcal N_M=o(n^5)$ suffices. This argument does not count the other three roles as marked. It applies unchanged to unrelated Latin relations as the three other roles.

In any linear triple system on $n$ points a Pasch is four blocks on six points with each point used twice and each pair of blocks meeting. If a positive cubic number of ambient Pasches meet a mark, some tripartition retains a positive cubic number as genuine intercalates. In detail the six points are the edges of a $K_4$ on the blocks, and its three perfect matchings supply a valid part assignment of probability at least $3^{-6}$ under independent uniform classes. Pad each class by isolated vertices. The same argument proves that $O(n^2)$ monochromatic four-sets on at most seven points within the mark precludes this many ambient Pasches touching the mark. Distinct rectangle orders for a given unordered four-set cost at most an absolute factor.

There is a uniform local form. Suppose $M$ meets at least $\delta n^3$ ambient Pasches. Some $\Omega_\delta(n^2)$ marked blocks each belong to $\Omega_\delta(n)$ such Pasches, since a block lies in $O(n)$ Pasches by specifying one other point and the incidence pattern. Every subset of this family of size at least $\eta n^2$ still meets $\Omega_{\delta,\eta}(n^3)$ ambient Pasches. Every fixed colouring of that subset has a colour with $\omega(n^2)$ four-sets. Using [signed boards](signed-boards.md) after the same part choice and the largest-colour chart restriction gives the analogous conclusion for each fixed $k\ge4$ with at most $k+3$ vertices, in one colour independent of $k$. Only the growth over $n^2$ is asserted. For cubic conclusions with additional hypotheses see [Pasch grids](ramsey/pasch-grids.md).

## 4. Finite checks

[Direct checker](code/check_codex_intercalate_trace.py) computes $A,B$ separately from rectangle multiplicities. Among 1,888 small cyclic and binary examples including partial tables, 1,608 have strict inequality in (2). For $S_3$ it gives $(I,\mathcal N_{\rm tr},\mathcal N)=(27,3888,7776)$. On orders $4,8,16$ from the signed star example the outputs are $(12,1024,1024)$, $(112,32768,32768)$, $(624,510976,510976)$. These tests check trace orientation, (3) with the coarser right side and the centred comparison (4) on full examples. They do not test the asymptotic implications of the metric argument.
