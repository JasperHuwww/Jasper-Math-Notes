# Fine coordinates and the cost of descending (H)

[PROOF, provisional hand proof] The bounds of [simultaneous descent](crossing-descent.md) are attained on full coarse Latin squares at every inverse square density. This also separates the unrestricted image of a projection from the subtable in that result. The examples have many actual witnesses.

## 1. The conclusion

For any fixed $q\ge2$ and $j\in\{1,2,3\}$ choose $j$ of the three axes. There are full Latin squares $M$ of orders $n\to\infty$ and partial Latin refinements $T$ of orders $qn$, with (H) on **all three** fine axes, with common density $d=q^{-\min(j,2)}$ over every coarse entry. Every $D\subset M$ having (H) at the $j$ selected axes satisfies
$$
                      |D|/n^2\le q^{-j}+o(1).                       \tag{1}
$$
This is attained. Thus the loss from $d$ to $d^{3/2}$ at three axes cannot in general be reduced, even with bounded fibres. Taking $q^2$ choices for one axis gives that case also at $d=1/q^2$. For one or two axes the entire image can fail (H) even though a subtable retaining the fine density always exists. At one axis the example with $q=2$ has fine density exactly $1/2$ everywhere.

## 2. Two group observations

Use groups $G$ of diverging minimum dimension of a nontrivial complex irreducible representation. For an explicit choice take $\mathrm{SL}_2(\mathbb F_p)$ as the odd primes grow. The normal closure of the upper unipotents contains the lower unipotents, hence the whole group by elementary row operations. Indeed for nonzero $a$, multiplying the three elementary matrices with entries $a,-1/a,a$ in alternating upper, lower, upper positions gives the antidiagonal matrix with entries $a,-1/a$. Such matrices also generate the determinant-one diagonals. A nontrivial representation must contain a nontrivial weight of the upper unipotents. Diagonal conjugation supplies at least $(p-1)/2$ distinct weights. Finite products of these groups have the same lower dimension bound by restriction to a factor acting nontrivially.

The multiplication tables of these products have (H) at all three axes. See the [group argument §2](structure-randomness.md) and [the projection estimate §4](scalar-extensions.md). In brief, use $xy=s$ and the independent simultaneous translations on the two row and two column coordinates. On the complement of the invariants the squared walk has norm at most the inverse square of the minimum dimension, by conjugacy averaging and Schur orthogonality. On the invariants the projection of $\Box f$ is within $2/\sqrt{D_0}$ of its mean in $L^2$, where $D_0$ is that minimum dimension. Indeed fix $x^{-1}x'$ and vary $y'y^{-1}$. The projection is an average over $x$ of matrix coefficients of the regular action on a bounded column function. The variance in that shift is at most $1/D_0$ by orthogonality on the mean-zero space. Interchange the axes for the other shift and use commuting averages. Cyclically permuting $xyz=1$ gives all orientations.

The following elementary observation applies to **any** sequence with (H). Give each vertex one of a bounded list of additional coordinates in the sense of replacing it by all its tagged copies. Above each entry put an arbitrary partial Latin table on the tags, possibly different at every entry. The result has (H) at each original good orientation. To see it, split the product of a test with its move at each pivot by the tags at the two input endpoints and the two output endpoints. At fixed pivot tag each term on the original endpoints is $f_{a,b}(g_{c,d})_s$ restricted to a set of rows and a set of columns. Whether a row has the specified column tag depends only on the row, the pivot and its tag, and likewise for the inverse. The arrays $f_{a,b}$ and $g_{c,d}$ are the individual tagged slices. Vanishing box power on the full grid implies it for every slice by restriction. Monotonicity then bounds the box power of a term using the original one-step test. Sum the bounded number of terms by the triangle inequality for the box norm (the normalized Schatten four-norm). Apply [one-step signs](one-step-signs.md). All normalizing ratios here are bounded. This argument also allows fixed permutations of the tagged vertex sets.

## 3. Attaching the signs

Let $B$ be the full table $abc=1$ in a group as in §2 of order $b_0\to\infty$. At each of the $j$ selected incidences of every entry $e=(a,b,c)$ assign a colour in $[q]$. These colours can be chosen so that every assignment of one colour to each selected base vertex agrees at **all** selected incidences of at most
$$
                      (q^{-j}+o(1))b_0^2                         \tag{2}
$$
entries. Choose the incidence colours independently uniformly. For each assignment the successes are independent Bernoulli variables of mean $q^{-j}$. An excess fraction $b_0^{-1/4}$ has probability at most $\exp(-2 b_0^{3/2})$ by the exponential moment bound, and there are at most $q^{3b_0}$ assignments.

Encode $[q]$ injectively by strings of $l=\lceil\log_2 q\rceil$ signs. Use all plus signs at each unselected incidence. Write $\alpha_e,\beta_e,\gamma_e$ for the three strings. Put the inner variables $x,y,z$ in $G^l$ above $a,b,c$, with $G$ also as in §2 and $|G|\to\infty$. The coarse table $M$ is given by
$$
       x^{\alpha_e} y^{\beta_e} z^{\gamma_e}=1                    \tag{3}
$$
coordinatewise, with exponent $-1$ meaning inversion. Given two inputs one recovers the third base vertex first and then uniquely the missing inner variable. This is a full Latin square, $n=b_0|G|^l$.

In the refinement, the tag at each selected incidence must equal its prescribed colour. If two axes remain unselected, let their tags agree with each other and be free. If one remains, fix its tag to 1. This gives respectively $q$ tag triples above each coarse entry for $j=1$ and one for $j=2,3$, hence the stated $d$. In each selected part relabel the inner variable at a vertex by inverting its coordinates according to its tag. Equation (3) becomes ordinary multiplication, because all retained entries have the prescribed tags. The refined table is now a bounded-tag refinement of a product group, so §2 applies.

## 4. What a good coarse subtable must remember

Consider the selected pivot $c,z$ and one sign coordinate. Suppress the other inner coordinates. At this pivot classify the retained arms of $D$ by their three signs $(\alpha,\beta,\gamma)$ in this coordinate. Use $r_{+},r_{-}$ for the two fractions of arms with the two values of $\gamma$, always relative to $n$. We show
$$
                   \mathbb E_{c,z} r_+^2 r_-^2=o(1).                \tag{4}
$$
Fix patterns $(\alpha,\beta,+)$ and $(\alpha',\beta',-)$. For one arm of each type, named $(x,y)$ and $(x',y')$ in the given coordinate, (3) gives
$$
 y^{-\beta}=z x^\alpha,\qquad
 (y')^{-\beta'}=z^{-1}(x')^{\alpha'},\qquad
 (x^\alpha)^{-1}(y')^{-\beta'}=(y^{-\beta})^{-1}(x')^{\alpha'} .
$$
Choose signs $u$ on $G$ such that the matrix $u(v^{-1}w)$ has vanishing box power. Independent signs have expected box power at most $3/|G|$, since without an equality among the four differences the expectation vanishes and each equality has probability $1/|G|$. More precisely one of the other three must equal the first. On the initial endpoint pair $(x,y')$ use the array $f=u((x^\alpha)^{-1}(y')^{-\beta'})$. On its move $(x',y)$ use $g=u((y^{-\beta})^{-1}(x')^{\alpha'})$. These formulas define tests on the **whole** grid, ignoring the other coordinates, with the same small box powers by permutations and transposition.

At the fixed pivot the product $f g_s$ is identically one on the rectangle of rows from the first type and columns from the second. Its box power is at least the product of the squares of the two type fractions by restriction. But the mean box power is $o(1)$ by (H) for $g$ and Cauchy against $\Box f$. Sum over the bounded list of patterns, using Cauchy within each sign class. This proves (4). The cyclic forms of (3) give the same conclusion at the other selected pivots.

Thus discarding $o(n^2)$ entries suffices to have a single sign at each actual pivot in that coordinate, since the smaller fraction has fourth power at most $r_+^2 r_-^2$. Take the union of the exceptions for all fixed coordinates and axes. The remaining entries agree with a single colour assigned at each selected **actual** vertex, filling unused vertices arbitrarily. Fix all three inner variables by sampling two independent uniform ones for an entry in each base cell and determining the third by (3). The three actual colours need not be independent under this sampling. We address that issue next.

At each base vertex let its distribution be the empirical distribution of its assigned colours over the inner group. In any base cell the probability to agree in all the required positions differs by $o(1)$ from the product of those incidences' prescribed colour probabilities, uniformly in the base and the assignments. For at most two tests this is equality by pair independence. For three, invert the fixed coordinates in (3) and apply the following elementary estimate on $G^l$. For $|u|,|v|,|w|\le1$,
$$
  \left|\mathbb E_{X,Y}u(X)v(Y)w(XY)
                     -\mathbb E u\,\mathbb E v\,\mathbb E w\right|
                     \le D_0^{-1/2}.
$$
Indeed, the normalized convolution operator by $v-\mathbb E v$ has Hilbert–Schmidt norm at most one, kills constants and commutes with the left action. A nonzero top singular space on the input side has dimension at least $D_0$. Apply Cauchy after writing the integral against $w$ as the convolution pairing. Inversion of the third coordinate just changes $w$.

Now choose a colour independently at each selected **base** vertex with its empirical law. By (2) the expected fraction of agreeing cells is at most $q^{-j}+o(1)$. The preceding estimate proves (1), including for assignments made after seeing the entire coarse subtable. Conversely independent uniform colours on the base vertices give some assignment agreeing on at least $q^{-j}$ of the base cells. Keep all entries in those cells. Inverting inner coordinates by the assigned vertex colours identifies the result with a subtable of a product group. This proves attainment.

## 5. More general interpretation

With any choice of incidence colours the largest possible density along (H) subtables equals, up to $o(1)$, the optimum fraction in the finite assignment problem (2). The upper bound uses (4) and independent rounding on the base. The lower bound keeps the cells agreeing with a maximizing assignment. There is no claim of an algorithm for finding this optimum. The assertion is asymptotic along sequences with fixed alphabet. In particular the same tests need not distinguish two strings whose first disagreement recedes to infinity when the alphabet grows.
