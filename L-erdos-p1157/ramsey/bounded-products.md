# Arbitrary bounded Latin factors and all fixed numbers of blocks

[PROOF, provisional, independent audit wanted] Use the equal-marginal principle of [dense fillings](dense-fillings.md). There is no assumption about subsquares, associativity, or the presence of a group chart.

## 1. Statements

Fix an order bound $b\ge2$, a palette size $q$ and an integer $k\ge4$. For every sufficiently large table of order $n$ which is a direct product of Latin tables each of order at most $b$, every colouring of its cells with $q$ colours has a **single colour** with the following properties. Count vertices in the three disjoint parts of the Latin system.

1. For each $4\le h\le k$ there are $\Omega(n^3)$ distinct sets of $h$ cells on at most $h+3$ vertices.
2. For each $1\le j\le\lceil\log_4 k\rceil$ and $2\le h\le\min(k,4^j)$ there are $\Omega(n^3)$ distinct sets of $h$ cells on at most $2^{j+1}+3^j$ vertices.
3. For each $h,j$ from part 2 and $l\ge0$ with $h+l\le k$, there are $\Omega(n^{3+2l})$ distinct sets of $h+l$ cells on at most $2^{j+1}+3^j+3l$ vertices. In particular at total size $k$ one may take $j=\lceil\log_4 k\rceil$, $l=\lfloor(k+3-2^{j+1}-3^j)/3\rfloor$ and $h=k-l$ for sufficiently large fixed $k$. This gives exponent $2k/3-O(k^{\log_4 3})$ at span at most $k+3$. The extra cells need not be connected to the initial array.

If each factor is the symmetric idempotent table of a Steiner triple system, all three conclusions also hold for a colouring of the **unordered blocks of the product system**, now counting points in a single set. Arbitrary dependence on all vertex alignments is allowed. All constants may depend on $b,q,k$ only. One may delete a sufficiently small fixed proportion before colouring. The proof does not give the result for an arbitrary positive-density subfamily.

At size four one also gets a mixed family with **unbounded binary projective factors**. Take their joint law of a matched rectangle from [parallel fillings §1](parallel-fillings.md) as the outside law of [dense fillings §3](dense-fillings.md). The bounded product uses the four slots of a uniform matched rectangle, with single-cell marginals uniform and probability $1/b_i$ of a trivial rectangle at order $b_i$. The whole product thus has the uniform palette bound at size four. In the Steiner case the loss in converting cells into blocks is as in [cyclic subsquares §5](cyclic-subsquares.md). This application includes, for instance, arbitrary powers of the Bose system of order fifteen multiplied by arbitrary binary projective systems.

## 2. A joint distribution of arrays

Singleton factors can be ignored. Label each factor of order $a$ on three copies of $[a]$, using the same labels on all three parts for a Steiner factor. There are finitely many possible tables. Keep the types occurring at least $R$ times, for a sufficiently large fixed $R$ to be chosen. All factors of the other types will use a common uniform cell at all slots, independently at each factor. The product order $n_1$ of the kept types is at least $c(b,R)n$, since only boundedly many factors are dropped. There is at least one kept type when $n$ is sufficiently large.

For a pair of rows $x,u$ of any kept type define the column permutation $P_{x,u}$ by
$$
                         B(x,P_{x,u}y)=B(u,y).
$$
Let $s$ be the least common multiple of the lengths of all cycles of all these permutations on all kept types. It is at least two by Latin uniqueness and divides $\operatorname{lcm}(1,\ldots,b)$. The product permutation has period dividing $s$. Put
$$
          t=\lceil k/2\rceil,\quad m=\lceil t/s\rceil,\quad
          d=\lceil\log_4 k\rceil .
$$
Distribute the copies of each kept type among $d$ groups as equally as possible. On a kept factor take independent uniform $x,u,y_1,\ldots,y_m$. Collect these choices to give two product rows $X,U$ and starting columns $Y_1,\ldots,Y_m$ on the kept factors. Use the same random choices for the following two arrays.

* **Two rows.** Take consecutive lists $Y_i,P Y_i,\ldots,P^{s-1}Y_i$ in that order, stopping once $t$ columns have been taken, where $P$ is the product permutation for the chosen rows. Use both rows at every column.
* **A compact array.** The rows and columns are indexed by binary strings of length $d$. In group $j$ the row is $X$ or $U$ according to the row bit, and the column is $Y_1$ or $P Y_1$ according to the column bit. There are at most three different entry projections in that group by the defining relation for $P$. The number of cells before checking distinctness is $4^d$.

At the dropped factors append the previously specified common cell to every position. Each position of the combined list has uniform cell marginal. Indeed conditional on both rows the relevant column permutation preserves uniform measure. In a kept factor of size $a$, the event $x=u$ and $y_1=\cdots=y_m$ has probability $a^{-m}$, and then all positions take a common uniform cell. Thus [dense fillings (1)](dense-fillings.md) holds with $\tau=b^{-t}$ on alphabets of size at most $b^2$, with $2t+4^d$ slots. The single-colour event has probability at least a constant $\kappa>0$ depending only on $b,q,k$, independently of $R$, the types kept, or the group assignments. This independence permits all the exceptional estimates below.

## 3. Distinct cells and the point counts

For any given starting column, a given local table of order $a$ and any specified triple $(x,u,y_i)$ the chance of failing to see that triple on any of its copies is at most $(1-b^{-3})^R$. Thus except on probability tending uniformly to zero as $R$ increases, every starting column has period **exactly** $s$, since every local cycle length is witnessed in some coordinate. Two lists from different starting columns have an intersection with probability at most $s^2/n_1$, by conditioning on the rows. The probability of equal rows is $1/n_1$. For the compact array, in each group the probability that the two row projections coincide is at most $2^{-\lfloor R/d\rfloor}$, and the two column projections coincide exactly in the same event. Hence all the required positions are distinct within each of the two arrays with arbitrarily small error. Overlap between the arrays is intentional.

Use the first $\lceil h/2\rceil$ columns of the two-row array, removing the last cell of the second row for odd $h$. In a full list of $s$ columns there are at most $s$ symbols between the two rows. A partial list of length $v$ contributes at most $v+1$ symbols, or $v$ if the last second-row cell was removed. Thus in either parity the total number of rows, columns and entries is at most $h+3$. The appended constant projections do not increase these numbers.

For the compact array and any $j\le d$ use a surjection from $[d]$ to $[j]$ to repeat $j$ bits in the $d$ coordinates of each row and column index. This gives $4^j$ positions. In each of the $j$ resulting groups the four choices still have a common off-diagonal entry between the two mixed slots, so there are at most $3^j$ entries. Keep any $h$ positions including the two with all-zero and all-one row strings and the same all-zero column string.

## 4. Distinct unordered blocks

Now suppose the tables come from Steiner triple systems. Give off-diagonal cells their block colour and initially fill the diagonal arbitrarily. At any individual slot diagonal probability is $1/n$. In two distinct positions of the same row, if the unordered block is the same and columns differ, the two columns must multiply with that row to one another. In a kept coordinate where $x=u$ and the two starting columns in question coincide at a point different from $x$, this is impossible, since each power of $P_{x,x}$ is the identity. Such a coordinate event has probability bounded below in terms of $b$ even for two different starting columns. Across at least $R$ independent copies absence costs $o_R(1)$. For different rows $X\ne U$, equality of blocks forces $U$ to equal the first column in the comparison or its entry in row $X$. Conditional on both rows these two chances on the kept factors are at most $2/n_1$ in total.

For two different positions of the compact array take a group on which their local slot choices differ. The local four positions are $(x,y_1),(u,y_1),(x,P y_1),(u,P y_1)$. One can distinguish the two projected unordered point sets by a triple in that factor. For the first and fourth slots take $x=y_1\ne u$, giving two different singletons. This also distinguishes a first or fourth slot from either middle slot. For the two middle slots take $u=y_1\ne x$, making only the second slot a singleton. Each choice has probability at least $b^{-3}$, independently over the copies of any kept type in this group. Thus coincident block images cost at most $(1-b^{-3})^{\lfloor R/d\rfloor}$ for a fixed pair. All union bounds involve only a bounded number of tests.

Take $R$ and then $n$ large enough to keep the total exceptional cost below $\kappa/4$. For missing cells, or missing blocks together with their orientations, lose at most the missing fraction times the slot count by the marginal laws. Allow this cost to be at most $\kappa/4$ as well. Choose a colour of probability at least $\kappa/(2q)$ of realizing **both** arrays with all the stated distinctness properties. In the three-part version the same choice follows already from §3 and the missing-cell estimate. The passage to one point set cannot increase the spans.

## 5. Multiplicity and augmentation

For the two-row $h$-set the positions recover both rows and the first $m_h=\lceil\lceil h/2\rceil/s\rceil$ starting columns on the kept factors. Their independent uniform law gives $\Omega(n_1^{2+m_h})$ different assignments admitting completion. Here the implicit fraction before orientation losses is at least $\kappa/(2q)$. For the compact sets the two designated slots recover $X,U,Y_1$, giving $\Omega(n_1^3)$ assignments. In either version a final unordered set has at most $h!6^h$ ordered and oriented descriptions, even in the single point set. Thus the cubic bounds follow. The exponent $2+m_h$ is also valid with $s$ as chosen, which can be small for some families.

The chosen colour has density bounded below by the probability of the event, using just the first slot. Choose $l$ additional distinct cells or blocks of that colour, avoiding the initial compact set. There are $\Omega(n^{2l})$ choices and at most $\binom{h+l}{h}$ choices of the original set within the final set. This proves part 3. The displayed choice for size $k$ works because $3^{\lceil\log_4 k\rceil}\le 3 k^{\log_4 3}$ and $2^{\lceil\log_4 k\rceil+1}\le4\sqrt{k}$.

## 6. Further results and checks

[Row orbits](row-orbits.md) gives a shorter two-row proof including unrestricted binary projective factors and a sharper compact span for large sizes. [Triangle products](triangle-products.md) proves density statements at all sizes from six onwards, with exact span, and for compact sets. The joint arrays of §2 here provide a separate approach using only the bounded-factor law.

[DATA] [check_bounded_products.py](check_bounded_products.py), seed 1157779, checked 19,054 local periods and 26,620 marginal entries, with permutation orders $3,6,6,3,6,126,6,6$. On 189 simulated products it tested 84,903 unordered positions, 3,213 two-row prefixes and 462 compact arrays. This checks local formulas and example realizations, without estimating the asymptotic constants.
