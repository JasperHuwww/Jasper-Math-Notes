# The two factors cannot be replaced freely by different local Latin tables

[PROOF, provisional hand proof for independent audit] Compare [triangle products §§1–3](triangle-products.md). In that argument a grid on nine points needs the same second triangle above all three first edges. Here every individual replacement is even an isotope of one fixed elementary abelian group table. The choice of the isotope at each cell matters.

## 1. Statement

Let $A$ be any partial Latin table of order $m$. Replace its vertices by fibres of size $l$ and every cell by a full Latin table on the three corresponding fibres, independently labelled at that cell. Call the result $U$ of order $n=ml$. Write $I$ for the intercalate count, $N_6$ for unordered sets of six cells on at most nine points and $K$ for grids (intersection graph $K_{3,3}$). All counts include only distinct cells.

For large $m$ one can take $m^{9/10}\le l<3m^{9/10}$ a power of three and choose the replacement tables so that
$$
          N_6(U)\le C\big[l^3 N_6(A)+l^3 I(A)+m^2l^4\big].        \tag{1}
$$
In the same construction
$$
                     K(U)\le C\big[l^3 K(A)+m^2l^4\big].           \tag{2}
$$
Here $C$ is absolute. The linear part of each table can be chosen before the random translations used to bound the count. The estimates also apply to any specified subtable of the base, in expectation over translations with the same linear parts. In particular (1) can be summed across a partition into colours with the last cost charged at most once per base cell.

Consequences include the following.

* Cubic supersaturation at $(9,6)$ for arbitrary fixed positive-density subsets in these variable Latin replacements, as both orders grow, is **equivalent** to the same exponent for unrestricted linear triple systems. It suffices to assume the bound when the subset consists of full fibres over a dense set of base cells. One can even require full ambient Steiner systems on the base and on the enlarged vertex set. This reduction does not assert that a counterexample to the unrestricted problem exists.
* For every fixed $q$ the same equivalence holds between cubic monochromatic supersaturation in all full Latin squares and in this class of full Latin replacements. The palette size does not increase.
* Unconditionally there are dense such examples with $K(U)=o(n^3)$. This uses the existence of dense grid-free linear triple systems due to [Gishboliner and Shapira](https://www.math.tau.ac.il/~asafico/grid.pdf#page=1). It contrasts with the cubic grid lower bound for genuine products in [triangle products](triangle-products.md). It says nothing about eliminating prisms or other six-sets in the same example.

## 2. Simultaneously preventing the triangle construction

Use the field of order $l$ with generator $g$ of its multiplicative group. Write the three axes of the base as $X,Y,Z$. At a base edge $e$ put the table
$$
                       x+r_e y+r_e^2 z=b_e,                       \tag{3}
$$
in the inner coordinates, with $r_e\ne0$. All choices give full Latin tables. They contain no intercalate since the characteristic is odd. Indeed an intercalate would force the same two nonzero coordinate differences to cancel both with the same and with opposite signs.

Consider a loose triangle of the base with shared vertices in the three parts. Label its edges $e_{XY},e_{YZ},e_{XZ}$ by the parts of their two shared vertices. These labels are well defined since each pair of intersections belongs to one edge. Suppose two distinct cells are chosen over each edge, using just two representatives at every shared vertex and one at each private vertex. Over each edge both shared values must change. Write $d_X,d_Y,d_Z$ for fixed oriented differences of the two representatives at each shared vertex. Subtracting the two copies of (3) at each edge gives
$$
      d_X=\pm r_{XY}d_Y,\qquad d_Y=\pm r_{YZ}d_Z,\qquad
      d_X=\pm r_{XZ}^2 d_Z,
$$
so necessarily
$$
                         r_{XY}r_{YZ}=\pm r_{XZ}^2.                \tag{4}
$$
This remains necessary for every choice of the three translations and both possible pairings at each edge.

Choose a set $D$ of integers with ternary digits in $\{0,1\}$ in positions $0,\ldots,j-1$, with $j$ maximal such that $3^j\le (l-1)/4$. Its size $2^j\gg l^{\log_3 2}$ is much larger than $\sqrt m$ because $9\log_3 2/10>1/2$. For $r_e=g^{a_e}$ with $a_e\in D$, condition (4) forces $a_{XY}+a_{YZ}=2a_{XZ}$ over the integers. Indeed the difference has absolute value less than $(l-1)/2$, excluding the minus sign and nonzero wraparound. Since the digit sums have no carries, this forces equality of all three labels.

Here is a short local lemma argument to avoid every such equality. Choose all labels independently uniformly in $D$. A monochromatic loose triangle has probability $p=|D|^{-2}$ and is independent of the joint family of events sharing no base edge with it. Each base edge belongs to at most $3m$ loose triangles, since one can choose its two intersection parts and the third intersection. The dependence degree is at most $d=9m$. For large $m$ take $x=1/(2d)$, so $p\le x(1-x)^d$ since $(1-x)^d\ge1/2$.

For clarity, the conditional probability of any event given avoidance of any list of other events is at most $x$. Induct on the list length, conditioning first on avoidance of the non-neighbours. This does not change the event probability. The additional conditioning on avoidance of at most $d$ neighbours has denominator at least $(1-x)^d$ by successive use of the shorter-list bounds. If the neighbour list is empty use independence directly. The same induction ensures positive conditioning probabilities by the chain rule. Thus there is a choice avoiding every event. Fix one from now on. One may use the full ambient Latin table in this step even when later counting only a subset.

## 3. Projections of six-sets

For a lifted six-set use its distinct projected edges as support. A base vertex with $a$ different representatives costs $a-1$ **extra** points beyond the support span. A base edge with $s$ lifted cells uses three parts and every pair determines a cell. Within one such edge the minimum numbers of extra points for $s=1,2,3,4,5$ are bounded below by
$$
                             0,\ 2,\ 3,\ 4,\ 5.
$$
For $s=4$ the only way to use six points is an intercalate, excluded by (3). For $s=5$ the two smallest part sizes have product at least five. For two distinct base edges their sets of projected vertices overlap in at most one vertex. Thus a second edge of multiplicity two costs at least one further extra point beyond any one earlier edge. A second edge of multiplicity three costs at least two further extra points, since its two parts away from a possible intersection must have size product at least three.

Consider all possible support sizes at total span at most nine.

1. With one edge the whole set is internal to one table.
2. With two edges the support span is at least five. The multiplicities $5+1,4+2,3+3$ all require at least five extra points. None works.
3. With three edges the support span is at least six. Multiplicities $4+1+1$ and $3+2+1$ cost at least four extra points. For $2+2+2$ at least six incidences with doubled vertices are required. If the span of the support exceeds six then at most two doubled vertices are possible. Even if all three edges shared both of them this would violate linearity. Thus the support is a loose triangle, the only linear three-set spanning six. Each of its vertices has degree at most two. The six required incidences now force exactly its three shared vertices to be doubled, with one representative at each private vertex. This is precisely what §2 excludes.
4. With four edges, $3+1+1+1$ and $2+2+1+1$ cost at least three extra points. The support must therefore be an intercalate. In the first case three lifted cells over the same base edge use exactly six vertices, giving a loose triangle. In the second case a base vertex shared between an edge of multiplicity two and an edge of multiplicity one has total degree three across its representatives. Neither case is possible in a grid, whose vertices all have degree two and whose intersection graph is triangle-free.
5. Five projected edges have span at least eight, excluding a doubled cell.
6. Six different projected edges give a base six-set on at most nine points. For a grid they give a grid. Indeed each of the three rows already intersects each of the three columns of the grid. If two different grid points were identified, either two points of one edge would coincide or one pair of distinct projected row and column edges would have a second intersection. Both are impossible.

Thus the only possible projection sizes are one, four and six. For grids only one and six remain.

## 4. Counting the lifts

Choose the $b_e$ independently uniformly in the field. For a fixed projection and a fixed pattern of identifications of the 18 vertex occurrences, assign one variable to each of the at most nine distinct lifted vertices, with the base coordinates fixed by projection. We can bound the number of solutions without enforcing inequalities once the pattern has been fixed. There are at most an absolute constant number of ordered roles, projection assignments and identification patterns per support.

* With six different edges the six independent translations give probability $l^{-6}$ of satisfying (3) for any assignment. Thus the expected count per support is $O(l^3)$.
* With four, eliminate the four independent translations by taking differences inside each repeated edge. In type $3+1+1+1$ the three copies form a loose triangle, so the two differences are independent by the private points. In type $2+2+1+1$ each difference involves a noncancelled variable away from the single vertex shared by the two repeated base edges. Those variables cannot occur in the other difference. Thus in either case there are at most $l^7$ assignments satisfying the two independent linear equations. The remaining probability is $l^{-4}$, giving $O(l^3)$ again.
* With one base edge the six linear equations on lifted vertices have rank at least five. A dependence supported on at most five edges would have no degree-one vertex in its support because coefficients in (3) are nonzero. Supports of size at most three cannot achieve this by linearity. A four-edge support would need at most six vertices and hence be an intercalate. A five-edge support would need at most seven vertices. Both are impossible. Thus any five rows are independent, leaving at most $l^4$ assignments per pattern.

Summing proves (1) and (2) in expectation. They hold simultaneously up to a constant by Markov, treating zero expectations separately. The same proof counts within a specified subtable, with the last term $|A|l^4$ if $A$ denotes that subtable. For any partition sum the expectations first.

## 5. Deductions and scope

If $N_6(A)=o(m^3)$, then $I(A)=o(m^3)$. Indeed a given pair of rows has at most $m/2$ intercalates, on disjoint column pairs by Latin uniqueness. Any two on that row pair give a six-set by taking three of their four columns, with at most two rows, three columns and four symbols. For instance keep both columns of the first intercalate and one of the second. Its missing partner is determined by the two rows and that column by Latin uniqueness if it exists. Thus each resulting set has bounded multiplicity. A positive fraction of $m^3$ intercalates would supply $\Omega(m^4)$ such choices by Cauchy. This proves the claimed implication. Since $m^2l^4/n^3=l/m=o(1)$, (1) transfers the subcubic count at unchanged density. The converse in the supersaturation equivalence follows immediately from linearity.

Start a putative counterexample on arbitrary linear triples by taking a positive-density transversal part. For a full ambient Latin or Steiner host use the completion in [triangle products §5](triangle-products.md) at a constant factor cost. Keep only the lifted tables over the chosen partial base. For a Steiner enlargement take the affine system on $l$ points within each fibre and fill all other base blocks by arbitrary Latin tables. The retained cells use three disjoint parts, so all their point counts and multiplicities persist. For the fixed-palette Latin statement use a counterexample colouring of a full Latin square and give every cell over a given base edge its base colour. Use the simultaneous translation estimate for the sum over colour classes. This gives another counterexample at the same palette. No full Steiner colouring statement is claimed at six.

For the unconditional grid example use a positive-density transversal part of a dense grid-free system in the reference of §1. Apply (2), keeping full tables over all these base edges. No estimate on $I$ is needed for this conclusion. This is suppression at the cubic scale, not exact grid freeness of the lifted example. Finally, although each individual table in (3) is an isotope of an abelian group table, a relabelling chosen separately for each incidence of a base vertex need not be consistent on its whole fibre. If instead a single choice of coordinates at each vertex turns every table into the same one, the positive product result applies.

## 6. Finite checks

[DATA] [check_variable_tables.py](check_variable_tables.py) enumerated 395 labelled six-edge patterns, normalizing the last axis by first occurrence and sorting the three part sizes. The only possible part sizes are $2,3,3$, $2,3,4$ and $3,3,3$, since the two smallest have product at least six. It tried all partitions of each part as projections, requiring linearity of the support and no intercalate over one cell. The surviving counts for support sizes $1,3,4,6$ were respectively $284,36,516,509$, including 30 grid projections. It checked the ranks in the repeated-cell cases at unit slopes over the field of order five, the signed condition over 1,280 slope triples at orders five, seven and eleven, and the digit claim on 698,027 distinct pairs. This computation does not certify the local lemma or the existence of the initial dense grid-free systems.

## 7. A half-dense base with all grids confined to single cells

[PROOF, direct application of prior work] One can take a particularly simple balanced base from [Gishboliner and Shapira, Construction 2.1, Lemma 2.2 and the first part of the proof of Theorem 1](https://www.math.tau.ac.il/~asafico/grid.pdf#page=2). For any odd prime power $m$ take $x,a\in\mathbb F_m^*$ and triples
$$
                              (x,\ x+a,\ xa).
$$
Keep one ordering for each unordered pair with repetition. The sum and product determine the unordered pair, and $x$ with either other coordinate determines $a$. Thus this is a partial Latin table with $m(m-1)/2$ cells after padding to order $m$. The cited lemma proves the grid exclusion before taking the subset. No claim is made that this base has a small four-set count.

In §2 choose the slopes on this base. For **every** assignment of translations, each grid in the lift lies inside a single table. Indeed the only other possible grid projection in §3 is an actual base grid. Hence the exact grid count is
$$
                   K(U)=\frac{m(m-1)}2\,
                                  \frac{l^2(l-1)(l-2)}6.           \tag{5}
$$
To check the second factor directly, use the additive table. A grid uses three rows, three columns and three symbols, each of degree two. Choose the three rows in order and the column common to the first two. The other columns are determined by the equalities of symbols on opposite edges of the six-cycle of row-column positions. More explicitly write the rows as $a,b,c$ and the columns for the pairs $ab,bc,ca$ as $u,v,w$. Then $a+u=c+v$, $b+v=a+w$ and $c+w=b+u$, so $v=u+a-c$ and $w=u+b-c$. Distinct rows ensure distinct columns and three distinct symbols. Each grid has six row orders. Isotopy preserves this count.

The original product of the same base with the **same additive table everywhere** has identical shadows, density and ordered four-cell crossing totals in all three conventions by [Latin lifts §1](latin-lifts.md), but has $\Omega(n^3)$ grids by [triangle products §§1–3](triangle-products.md). The modified lift has density $(1-1/m)/2$ and $K(U)/n^3=O(l/m)=o(1)$. This comparison does not impose the small-reversal hypothesis of the half-density problem.

The exponent $9/10$ in the choice of fibre size is inessential. For any fixed $\alpha\in(1/2,1)$ take $m^\alpha\le l<3m^\alpha$. For a fixed integer $b\ge2$ use $j$ digits in base $2b$ with each digit in $\{0,\ldots,b-1\}$, where $(2b)^j\le(l-1)/4$ is maximal. Restrict to a common squared Euclidean norm of the digit vector. At least $b^j/(1+j(b-1)^2)$ choices remain. An arithmetic progression would be coordinatewise by absence of carries, and equal squared norms exclude any nonconstant one by strict convexity. Choose $b$ so that $\alpha\log_{2b} b>1/2$, which still gives $|D|\gg\sqrt m$ with ratio tending to infinity. This is the usual sphere argument for progression-free sets. In (5) this gives examples with $K(U)=O_\varepsilon(n^{8/3+\varepsilon})$ for each fixed $\varepsilon>0$, since $(2+4\alpha)/(1+\alpha)$ tends to $8/3$ as $\alpha$ decreases to $1/2$.

## 8. Exact contribution of the base triangles

Still take a grid-free base and (3), but allow **any** nonzero slopes before the local lemma. Let $L_+$ count loose triangles of the base for which $r_{XY}r_{YZ}=r_{XZ}^2$, with the plus sign. Then
$$
      K(U)=|A|\frac{l^2(l-1)(l-2)}6
                 +L_+\frac{l^3(l-1)}2.                           \tag{6}
$$
This formula does not depend on translations. To see it, the only extra possibility before excluding (4) is a projection onto a loose triangle. Name the two representatives of each shared vertex by subscripts $0,1$. Use $x_i,y_i$ together and $y_i,z_i$ together for $i=0,1$. This can always be done and leaves exactly the simultaneous exchange of both indices. A grid must use $x_i,z_{1-i}$ together, since the parallel pairing gives a triangle of edges. Conversely the crossed pairing gives the six-cycle of shared incidences with opposite edges additionally matched by the three private vertices. This is $K_{3,3}$.

With $d_X=x_1-x_0$ and likewise on the other parts, the three equations are $d_X=-r_{XY}d_Y$, $d_Y=-r_{YZ}d_Z$, $d_X=r_{XZ}^2d_Z$. Thus the positive condition is necessary and sufficient. Choose $x_0,y_0,z_0$ freely and $d_Z\ne0$, then all remaining values including the private points follow. Divide by two for the index exchange. This proves (6). The negative sign in (4) gives the parallel pairing and a triangular prism instead. On the base of §7 the constant slope one therefore gives exactly the second term with **all** loose triangles counted, in addition to the internal term. At positive base density triangle removal makes the extra term $\Omega(m^3l^4)$, stronger than the cubic lower bound alone.

[DATA] The [checker](check_variable_tables.py) additionally enumerated grids directly by ordered row triples and a first column (using increasing row order for uniqueness). It checked that all three ordered crossing counts are identical to the expected base totals multiplied by $l^3$, with three translation choices on each modified lift. The following finite tests use prime fields and greedy individual slope selection. They do not use the asymptotic label construction.

| Base order | Fibre order | Base triangles | Grids with constant table | Grids after modification |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 5 | 7 | 2,250 | 500 |
| 7 | 11 | 27 | 217,800 | 38,115 |
| 11 | 17 | 147 | 6,413,488 | 635,800 |

An initial greedy choice at orders $(7,7)$ ran out of permitted slopes at one edge. This was a failure of that ordering and greedy rule. The proof uses a different asymptotic selection argument, and the finite experiment uses the indicated larger field for that row.

## 9. The transition for slowly growing fibre orders

[PROOF, provisional] If the goal is a subcubic count, one need not exclude every compatible triangle. Let $l$ tend to infinity through **any odd prime powers**, at any rate with $l=o(m)$. Take each slope independently from the label set of §2. For each loose triangle either sign in (4) requires equality of all three labels, with probability $|D|^{-2}$. Over a compatible triangle the number of six-sets as in §3 is at most $O(l^4)$, by the two pairings of §8. All other cases in §§3–4 are unchanged. Thus in expectation
$$
 \frac{N_6(U)}{(ml)^3}
    \ll \frac{N_6(A)+I(A)}{m^3}+\frac lm+\frac{l}{|D|^2},
 \qquad
 \frac{K(U)}{(ml)^3}
    \ll \frac{K(A)}{m^3}+\frac lm+\frac{l}{|D|^2}.                \tag{7}
$$
This is also simultaneous for a suitable choice of the local tables. The last term tends to zero already for the ternary digits, independently of $m$. In §7's sphere variant it is $O_\varepsilon(l^{-1+\varepsilon})$ for each fixed $\varepsilon>0$. Thus the variable-table reduction and the grid obstruction persist with arbitrarily slowly diverging $l$. For the Steiner ambient variant take powers of three as before. In the grid-free case the exact expectation is the internal term of (6) plus the number of base loose triangles times $l^3(l-1)/(2|D|^2)$.

Here is a precise converse about **full** local tables. Consider a prescribed sequence of orders $m\to\infty$ and odd prime powers $l\ge3$. At each base cell use an arbitrary isotope of the additive table on the field of order $l$. Ask whether for every fixed $\delta>0$ there is $c>0$ uniform along this sequence so that every partial Latin base of size at least $\delta m^2$ yields at least $c(ml)^3$ grids in the full lift. This holds if and only if there are constants $L<\infty$ and $\eta>0$ such that eventually
$$
                            l\le L \quad\text{or}\quad l\ge\eta m.
$$

* If $l\le L$, identify each fibre once with the same labelled set. There are finitely many local tables. Take a most frequent table. The corresponding base cells have fixed positive density, hence $\Omega_{\delta,L}(m^3)$ loose triangles. A fixed loose triangle in that one inner table gives a grid over each by [triangle products §3](triangle-products.md). A full table of order at least two contains such a triangle by choosing two cells of one symbol and an opposite corner. Distinct projected triangles give distinct grids. This direction works for any full local Latin tables.
* If $l\ge\eta m$, the internal additive grids alone yield $\gg\delta m^2l^4\gg_{\delta,\eta}(ml)^3$. Here the additive-table hypothesis matters.
* Otherwise take a subsequence with $l\to\infty$ and $l/m\to0$. Use §7 at the largest power of three at most $m$, padding the three parts to order $m$. Its density stays bounded below by an absolute positive constant. Equation (7) gives $o((ml)^3)$ grids on this subsequence, disproving uniformity.

This is a statement about retaining the **whole** table above each selected base cell. With arbitrary inner deletions one cannot assume either of the two lower bounds without further input. For instance, for a bounded order a fibre could keep just a single cell. The upper examples in (7) need no inner deletion at all.
