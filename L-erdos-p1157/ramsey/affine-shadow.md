# Low-degree certificates on a pair shadow force cubic counts

[Provisional hand proof for independent audit.] The rank input is the one-mark argument of [shadow rigidity §§1,3–4](../shadow-rigidity.md). We restrict it to a pairwise uniform sample of rows before computing any ranks. For a fixed degree this removes the dependence of the lower bound on the ambient dimension. The polynomial condition is on the shadow. No compatibility of the labels with the operation or the block design is needed.

## 1. Statement for linear systems

Let $\mathcal H$ be a linear $b$-uniform hypergraph on $n$ vertices, $b\ge3$. Let $F(x,y)$ be the indicator of its ordered pair shadow, zero on the diagonal. Give the vertices distinct coordinates in $\mathbb F_q^p$ with $N=q^p$, $C=N/n$. Suppose for each second vertex $y$ there is a polynomial $U_y$ of total degree at most $D$ in the coordinates of the first vertex. The coefficients can depend arbitrarily on $y$. One may use an extension field of $\mathbb F_q$ for the values. Put
$$
 \delta=n^{-2}|\{(x,y):F(x,y)=1,\ U_y(x)\ne0\}|,\qquad
 e=n^{-2}|\{(x,y):F(x,y)=0,\ U_y(x)\ne0\}|.
$$
No symmetry is required of the certificate. With $W$ the number of unordered sets of four **distinct** edges on at most $4b-5$ points, for every integer $\ell\ge1$ put $M=q^\ell$ and $R=\binom{\ell+D}D$. Then
$$
 \boxed{
 \frac{24 W}{(b-2)^2 n^3} + 2e+(b-1)/n+C^2/M
                      \ \ge\ \frac{\delta^2}{R^2}.}      \tag{1}
$$
In particular for $b,C,D$ bounded, $\delta$ bounded below by a positive constant and $e=o(1)$, there are $\Omega(n^3)$ such sets. The certificate may vanish at arbitrarily many occupied pairs. Even a sufficiently small fixed $e$ works, depending on the parameters. The field size need not be fixed if the padding factor $C$ stays bounded.

The same inference for an arbitrary partial Latin table of order $n$ uses its row-column occupancy $F$, and only the rows need coordinates. Let $Q$ count ordered pairs with a common symbol and both crossed positions occupied, including repeats. In this case
$$
             Q/n^3 +2e+C^2/M\ \ge\ \delta^2/R^2 .                \tag{2}
$$
At most $n^2$ descriptions repeat a position. Every other success gives a genuine four-set on at most seven vertices. There are at most four ordered descriptions per set at this orientation.

## 2. A sampled matrix

Choose independently a uniform pivot and a uniform affine **map** $L:\mathbb F_q^\ell\to\mathbb F_q^p$ with independent uniform offset and matrix entries. For distinct inputs $a,c$ the rows $L(a),L(c)$ are independent uniform since $(1,a),(1,c)$ are independent. There is no requirement of injectivity, and $\ell$ can exceed $p$. Use all $M$ inputs. Discard a sampled location if the row is padding or has no entry at this pivot. For the Latin case the pivot is the symbol and $y_a$ is its matched column. For a linear system the pivot is a vertex $s$, and for each retained $x_a=L(a)$ the pair $s,x_a$ has a unique owner. Select $y_a$ uniformly among the other $b-2$ points of that owner, independently at each sampled location. In both cases the corresponding pair $(x_a,y_a)$ is occupied.

Keep only the locations with $U_{y_a}(x_a)\ne0$, writing $t$ for their number. The matrix
$$
                          V_{ac}=U_{y_c}(L(a))
$$
on the kept indices has rank at most $R$. Each column lies in the span of evaluations of monomials in $\ell$ variables of total degree at most $D$. This remains true when the retained indices and columns depend on the sampled map. Repeated rows are allowed.

Let $H_{ac}=V_{ac}V_{ca}$, of rank at most $R^2$ by expanding products of rank-one summands. Its diagonal is nonzero. Its ordered nonzero entries, including the diagonal, number at least $t^2/R^2$. Indeed, an independent set in the simple support graph gives an invertible diagonal submatrix and has size at most $R^2$. Keeping vertices earlier than all their neighbours in a random ordering gives an independent set of expected size $\sum(1+d_i)^{-1}\ge t^2/\sum (1+d_i)$. This proves the claimed support bound, also valid for $t=0$.

For a uniform pivot the expected fraction $t/M$ equals $\delta/C$ in both cases. In a Latin table each occupied pair has one symbol. In a linear system each shadow pair $(x,y)$ has $b-2$ possible pivots and weight $1/(b-2)$ at each.

## 3. Accounting on sampled pairs

The contribution from identical sampled indices is at most $1/M$ in the normalized support count. For distinct sampled indices, conditional only on the pivot, the sampled rows and their independent extra choices have the product law before the support tests. Each row or column point has subprobability at most $1/N$ at one draw. For the linear system there are $b-2$ possible rows in the pivot block contributing to each eligible column, each with conditional choice probability $1/(b-2)$. Thus each directed false positive costs at most $e/C^2$. We use an upper bound from the full draws without conditioning on retention.

For a Latin table the actual successes at distinct sampled indices cost at most $Q/(nN^2)$. Combining with the lower bound $\mathbb E(t/M)^2/R^2\ge(\delta/C)^2/R^2$ and multiplying by $C^2$ gives (2).

In a linear system, the probability of choosing two rows in the same pivot block is at most $n(b-1)/N^2$. For different pivot blocks $B_1,B_2$ all four nonpivot endpoints are distinct by linearity. If both crosses are occupied, their owners are neither pivot block, and are distinct from each other since a common owner would meet $B_1$ in both its selected points. The union has size at most $2b-1+2(b-2)=4b-5$. For a fixed four-set there are at most 12 ordered choices of the two pivot blocks, which then determine the pivot uniquely. Order the other two blocks as the owners of the two directed crosses. All four selected nonpivot points are now determined by intersections of the respective blocks. There are at most two choices of this order. Each such description receives the two conditional factors $1/(b-2)$. Hence the probability of these successes is at most
$$
                        \frac{24W}{(b-2)^2 nN^2}.
$$
The rank lower bound and the preceding error costs give (1).

## 4. Explicit cost and Steiner consequence

For $0<\delta\le1$ one may take
$$
     \ell=\left\lceil32D+2\log_2(2C^2/\delta^2)\right\rceil .
$$
Indeed $R\le32^D(33/32)^{\ell+D}\le 2^{\ell/4}$, by retaining a term of the binomial expansion and using $(33/32)^{33}< 8$. Thus $C^2/M\le\delta^2/(2R^2)$ and
$$
        \delta^2/R^2-C^2/M\ \ge\
                 2^{-16D}\delta^4/(4\sqrt2\,C^2).               \tag{3}
$$
This is a coarse choice of parameters. For fixed $D$ and small $\delta/C$ one can instead keep the polynomial dependence of $R$ on $\ell$ in (1). The bound is uniform over all prime powers with the indicated padding factor.

Take any $S(t,r,n)$ with fixed $2\le t<r$. A $t$-set reads the colour of its unique block. At an anchor $A$ of size $t-2$, remove the anchor from the blocks through it. The result is a linear $b=r-t+2$ system on $n'=n-t+2$ vertices. For a chosen colour at this anchor use the link restricted to that colour, so its ordered pair shadow off the diagonal is exactly the colour test on $A\cup\{x,y\}$.

Suppose at a fixed positive fraction of anchors some colour has certificates as in §1 with $\delta$ bounded below, $C,D$ bounded above and $e=o(1)$ uniformly, or with $e$ below a sufficiently small fixed constant from (3). The coordinates and even the chosen colour may vary with the anchor. Then there are
$$
                   \Omega(n^{t+1})
       \quad\text{monochromatic four-block sets on at most}\quad
                    4(r-t)+t+1\quad\text{vertices}.             \tag{4}
$$
Indeed apply (1) at those anchors. The successes from different pivot blocks counted in §3 have no common point in the link, since their two pivot blocks meet only in the pivot and a cross owner cannot contain that pivot. Thus their common intersection in the original design is exactly $A$, avoiding any multiplicity from other anchors. The span is at most $4b-5+t-2$. There are $\Omega(n^{t-2})$ contributing anchors. For $t=2$ this uses the single empty anchor.

For example, (4) holds for every fixed number of colours when each anchored colour indicator off the diagonal is polynomial of bounded degree in the first point, for each fixed second point, in one common coordinate system per anchor with bounded padding. Choose a largest colour, giving $\delta\ge(1-1/n')/k$ for $k$ colours, and charge arbitrary diagonal values by $e\le1/n'$. Over any fixed finite field this includes a fixed number of bounded-degree readings followed by an arbitrary decision function for each second point. Interpolation of that function has total degree at most the number of readings times $q-1$. The hypothesis is on the colouring in the stated coordinates. Arbitrary colourings need not satisfy it.

## 5. More general sampling and the role of the field

The proof only needs a pairwise uniform row sample of size $M$ and a rank upper bound on the resulting matrix. It even allows the matrix to be selected after the sample. In this case let $a$ be the expected fraction of the $M$ sampled locations that are retained and have nonzero diagonal, and $b_0$ the expected number of directed false-positive matrix entries on those locations divided by $M^2$. If the rank bound on that retained matrix is $R$, the linear-system estimate is
$$
   \frac{24W}{(b-2)^2 n^3}+\frac{b-1}{n}+\frac{C^2}{M}
                                  +2 C^2 b_0\ \ge\ C^2 a^2/R^2 .
$$
For a Latin table use $Q/n^3$ for the first two terms. The false-positive cost here must be computed under the sampled law. For the fixed column polynomials one can ignore identical indices since they have true occupied diagonals. That is why the ordinary error $e$ suffices in (1)–(2).

For instance a common surjective labelling by $\mathbb F_q^p$ with equal fibre sizes also works in (1)–(2) with $C=1$ if for each $y$ the test is polynomial in the label of $x$. Sample affine labels, then take independent uniform lifts at each input. For unequal fibres one must verify the individual atom bounds and the retained diagonal mass anew. A low polynomial degree over an unrelated characteristic is not automatically preserved by the affine substitution.

## 6. Finite checks

[Integer checker](check_affine_shadow.py), seed 11571372. The test visits 187 linear systems from subfamilies of the projective planes of orders 2, 3 and 4 and the links of the eight-point Steiner quadruple system. It enumerates 359,256 ordered descriptions, detects 14,969 occurrences of the maximum multiplicity 24, and identifies 56 distinct successes with their unique anchors in the quadruple system. These counts include repeated instances in the test suite. It also checks 11,248 pair atoms from 1,622 affine maps, 450 sampled rank inequalities and 3,072 instances of (2) over all subboards of the ternary addition table. The script tests the finite inputs and accounting, without certifying the asymptotic conclusion.
