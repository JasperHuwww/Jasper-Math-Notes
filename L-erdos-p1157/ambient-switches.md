# Ambient counts when one, two or three matching directions are sparse

[PROOF, provisional hand proof] The input is [triangle switches](triangle-switches.md), using graph triangle removal. [Ramsey, ambient parity](ramsey/ambient-parity.md) now gives simultaneous sharpness with an actual complementary sparse mark. See also [ambient joins](ambient-joins.md) for arbitrary connected cubic diagrams.

## 1. Three tests

Fix a partial Latin table $T$ of order $n$ and a mark $E\subset T$ of size $(1/2+o(1))n^2$. Suppose on $k\ge1$ distinct choices of matching axis the number of ordered distinct matched pairs in $E$ with both crossed positions in $E$ is $o(n^3)$. A tested shadow is the pair of axes complementary to such a matching axis. Let $D=T\setminus E$.

Use the three normalized counts below, in each case on the **whole** table $T$.

* $J=(|T|+4I)/n^3$ for unordered intercalates $I$, counting the ordered four-cell pattern including degeneracies.
* $P=n^{-4}\sum_{x,y,b} m(x,y,b)^2$, where $m$ counts triangles $(x,t,a),(r,y,a),(r,t,b)$ as in [two pivot prisms](two-pivot-prisms.md).
* $\nu=\mathcal N_T/n^5$ for ordered pairs of rectangles with labels equal in corresponding positions.

Then, up to $o(1)$,
   
| $k$ | $J$ | $P$ | $\nu$ |
|---|---:|---:|---:|
| 1 | $1/4$ | $1/8$ | $1/16$ |
| 2 | $1/8$ | $1/32$ | $1/64$ |
| 3 | $1/8$ | $1/32$ | $1/128$ |

The entries are upper bounds. In particular with any fixed slack above a first-row entry, there is a uniform strict half gap with cubic supersaturation on **every prescribed pivot**. Above a second-row entry the same holds on at least two pivots, and above a last-row entry on at least one. For each assertion take a contrary sequence with density at least $1/2-o(1)$ and the requisite number of normalized counts tending to zero. The [one-pivot half cap](half-cap.md) also bounds the density above by $1/2+o(1)$. The number of choices of direction is fixed. These criteria concern one common mark throughout.

## 2. Passing to the complement

Each of the three patterns contributes only $o(1)$ in normalized units if even one specified role is required to lie in $E$. For the cube use [metric switches (9)](metric-switches.md) and [triangle switches §5](triangle-switches.md). For the intercalate use the four-table test of triangle switches directly, with axes permuted to put $E$ at the designated role. For the prism, the constraint graph consists of two triangles with corresponding vertices joined. To keep any specified vertex as a branch of a $K_4$ subdivision, keep its whole triangle and its opposite vertex. The other two vertices are internal on two paths from the opposite vertex. Freeze their common edge variable in at most $n$ ways. Both now act as partial bijections along their paths. This leaves four partial Latin constraints on the edges of a $K_4$ with the specified role unchanged, using separate reindexings of the other roles. Apply triangle switches again. This is the special case of [mixed four-table tests §2](mixed-four-tables.md) we need.

Thus we can compute all three counts on $D$ up to $o(1)$. For a tested shadow $UV$, the indicator of $D_{UV}$ is bounded pointwise by $H_{UV}=1-1_{E_{UV}}$ with
$$
                  \|H_{UV}-1/2\|_{\rm cut}=o(n^2)
$$
by the one-sided half cap and total mass. Here the cut norm is unnormalized. Degrees in $D$ in either part of a tested shadow are at most $n/2$ in mean positive excess divided by $n$. Always $|D|\le(1/2+o(1))n^2$.

## 3. Intercalates and prisms

Write $\Delta=\sum m_D(x,y,b)$ for the raw number of triangles. This is exactly the number of triangles on the three shadows of $D$. Indeed the internal vertices $(r,t,a)$ give shadow edges $rt,ra,ta$ and conversely each edge gives the unique actual cell in that role. Replace tested edges by the dominating $H$ and then by $1/2$ one by one at cost $o(n^3)$. For each replacement, fix the remaining vertex to obtain a product of one-variable factors. With one tested edge, the count on the remaining path is at most $n |D|$. With two tested edges, the remaining edge has at most $|D|$ choices. This proves
$$
                  \Delta/n^3 \le
            \begin{cases}1/4+o(1)&k=1,\\1/8+o(1)&k\ge2.\end{cases}
$$
An ordered intercalate including degeneracies amounts to a triangle with the closing cell $(x,y,b)$ present. Hence $J(D)\le \Delta/n^3$.

With one tested edge, say $XY$, we have $m_D(x,y,b)\le\deg_D(x)$, since $t$ determines $a,r$. For each fixed $x$, the sum of these multiplicities is at most $n^2$, by choosing $t,r$. Thus $P(D)\le\Delta/(2n^3)+o(1)$.

With two or more, name the common part of two tested edges $Y$, so the tested edges include $XY,YZ$. We have
$$
            m_D(x,y,b)\le\sum_t H_{XY}(x,t)H_{YZ}(t,b).
$$
The right side differs from $n/4$ by $o(n)$ in absolute mean over $(x,b)$. Replace the first factor at each fixed $b$, taking a sign in $x$ for the absolute error, and then use the degree estimate for the second factor. For fixed $x,b$ there are at most $n$ triangles, since $t$ determines $a,r$ and then $y$. This proves $P(D)\le\Delta/(4n^3)+o(1)$.

## 4. Ordinary octahedra

With one tested edge, the ordered rectangles in the corresponding shadow number at most $(1/16+o(1))n^4$ by replacing each of the four edges by its upper bound and using the cut estimate on the four-cycle. Each first rectangle has at most $n$ corresponding copies by propagation from a first row.

With at least two tested shadows every part has the degree upper bound of §2. Use the fixed-cell representation of [triangle switches §1](triangle-switches.md) for $D$. At a fixed cell $(x,y,b)$ the three free variables range over sets of sizes $\deg_D(x),\deg_D(y),\deg_D(b)$ from the adjacent partial bijections. Each of the three auxiliary cells is required on a pair of free variables reindexed separately by injections. Its two inputs are on the two axes complementary to its output, and the three outputs are on distinct axes. Thus $k$ of these tests have the cut upper bound via the corresponding $H$. This bound is uniform under the separate injections, even if they are different for the two appearances of a variable. Drop the other tests and replace the $k$ edges by $1/2$ successively as for a triangle. This gives
$$
       \mathcal N_D\ \le\
         2^{-k}\!\!\sum_{(x,y,b)\in D}
                     \deg_D(x)\deg_D(y)\deg_D(b)+o(n^5)
                \ \le\ (2^{-k-4}+o(1))n^5 .
$$
For the last estimate each exceptional vertex is charged at most $n$ times in the sum of its excess, the other two degrees being bounded by $n$.

## 5. Sharpness of the shadow calculation

Consider just the relaxation on $D$ consisting of $|D|/n^2\to1/2$ and cut discrepancy $o(n^2)$ from half on $k$ specified shadows. In all three rows the bounds hold simultaneously with equality in the limit under this relaxation.

Take $n=2^d$ and the binary addition table $x+y+b=0$. Choose a set $S$ of $k$ axes. Put independent uniform signs on every vertex of each selected axis, independently across axes. Keep a cell when the product of its selected signs is $+1$. The tested shadows are those opposite the selected axes. Their discrepancies from half tend to zero in probability in normalized cut norm. Indeed on a tested shadow the centred indicator is half a random sign of the sum, times separate signs on the two inputs. The operator norm in probability units is bounded by half the maximum absolute normalized Fourier coefficient of the selected sum sign, by the character basis. This tends to zero by the union bound and the sign tail bound (or summing the fourth moments over the $n$ coefficients). The conclusion includes the density.

For any of the three diagrams use its constraint graph, respectively $K_4$, the triangular prism and the cube. Its edge colours are the variable axes, forming three perfect matchings. On the full binary table all assignments are flows with zero sum at each vertex. For a graph with $v$ vertices and $e$ edges there are $n^{e-v+1}$ such assignments, by prescribing all edges outside a spanning tree and eliminating leaves. This is precisely the normalization in §1. Two distinct edges have independent uniform values, since removing them leaves a connected graph and one can use a spanning tree avoiding both. For completeness, in $K_4$ every nontrivial cut has size at least three. In a prism, a cut splitting both triangles uses at least four edges, splitting just one uses at least two internal edges and one joining edge, and separating the triangles costs three. In a cube the same argument applies to two opposite four-cycles with four joining edges.

Thus on all but $O(1/n)$ of the assignments, the vertex signs read on the selected edges are independent bits, one per edge. The probability of passing all cell tests is $2^{c-v}$ where $c$ is the number of connected components after retaining only the selected matchings. Indeed the sign equations are the binary incidence equations of that graph, of rank $v-c$ by elimination on a spanning forest. For one matching $c=v/2$. For two matchings the union is an even two-factor, a single cycle for $K_4$ and the prism, two four-cycles for the cube. For three it is connected. These values give exactly the table in §1. To obtain simultaneous convergence, two independent assignments have no selected edge values in common on a given axis outside probability $O(1/n)$. Thus each normalized count has variance $O(1/n)$ over the random signs. This proves existence by the second moment bound.

This particular example optimizes the calculation **after** deleting all patterns touching $E$. For the additional compatible Latin completion use the quotient order in [ambient parity §§2–3](ramsey/ambient-parity.md).

## 6. Finite checks

The [finite checker](code/check_codex_ambient_switches.py) enumerates all binary flows of each constraint graph and checks all marginals on two different edges. For each of the seven nonempty sets of axes it independently enumerates the sign equations to recover the denominators in §1. The same file samples the [ordered-trail reconstruction](triangle-switches.md) on three larger cyclic groups. Among 15,000 draws it checked 6,898 trails with distinct labels and nontrivial steps, retaining 1,397 by a greedy disjoint packing within each group. This verifies small instances of the finite identities only.
