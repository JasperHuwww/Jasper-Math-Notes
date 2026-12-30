# Products of Latin tables covered by cyclic subsquares

[PROOF, provisional hand proof] The step replacement in [product steps §§2–3](product-steps.md) needs very little global algebra in a bounded-order factor. The following extension includes nonassociative factors and a family of Steiner triple systems.

## 1. Criterion

In a full Latin table $B$ of order $b$ write a matched rectangle as
$$
     (x,y),\ (x',y),\ (x,y'),\ (x',y'),\qquad B(x',y)=B(x,y').    \tag{1}
$$
Under the uniform law, $x,x',y$ are independent uniform choices and determine $y'$. There are $b^3$ ordered outcomes including the $b^2$ trivial ones. A subsquare means a subtable obtained by restricting all three parts and closed under determining any third coordinate from the other two. Call a subsquare cyclic if it is obtained from a cyclic group table by independent bijections of its rows, columns and entries. Assume each nontrivial matched rectangle lies in at least one cyclic subsquare.

For every fixed order bound $b_0$, every product of tables satisfying this assumption with $b\le b_0$ has the uniform square bound. In other words, for each fixed $\delta>0$ any set of density at least $\delta$ in a product of order $n$ gives at least $c(\delta,b_0)n^3$ matched rectangles. The factor count is unrestricted. A further outside table satisfying the uniform square bound is allowed. At large orders this gives cubic counts of four distinct cells on at most seven points, with the same conclusion for each fixed palette by choosing a largest class. It is not assumed that each table is a group isotope.

## 2. A schedule for a single factor

Every matched rectangle has a unique smallest subsquare containing it. Indeed intersect the three respective parts of all such subsquares. Each determining operation still takes values in the intersection, and the parts are nonempty. The closure property gives a full Latin square on them by bijectivity of each slice.

In a cyclic subsquare use coordinates $B(i,j)=j-i$ in an additive cyclic group $H$. Translate the first position of a given rectangle to $(0,0)$ and its entry to $0$. The rows are then $0,g$ and columns $0,-g$. The smallest subsquare in these coordinates has all three axes equal to $\langle g\rangle$: closure from the origin makes the three sets equal and closed under subtraction, and this subgroup suffices. The intrinsic smallest subsquare is the same since it is contained in this cyclic subsquare. Thus it is cyclic, and the rectangles whose smallest subsquare is a specified cyclic square $D$ are exactly the ones in it whose step generates the whole underlying group in any one fixed coordinatization of $D$.

Process the distinct nontrivial cyclic subsquares in nonincreasing order. Keep the mass of each ordered full-table rectangle in units of $1/b^3$. Initially every rectangle has mass one. At the round for $D$ of order $d$, every rectangle inside $D$ still has mass at least one. Earlier removals affected only rectangles with smallest subsquare equal to a different processed square of size at least $d$, which could not be contained in $D$. Trivial rectangles have only gained mass.

Select the sublaw $(d/b)^3$ times the uniform rectangle law of $D$. In this sublaw replace the generator steps by step zero, leaving all other steps alone. In particular the step law after the change is still independent of the two uniform starting coordinates in $D$. The residual sublaw outside this selection is unchanged. The four single-cell marginals do not change, since each step separately has the same uniform cell marginals in $D$. At completion every nontrivial rectangle has been removed once, and the law is the uniform distribution on the trivial rectangles by the first-cell marginal. There are at most $b^3$ rounds since distinct cyclic subsquares of order at least two own disjoint nonempty sets of nontrivial generator rectangles.

## 3. Simultaneous rounds

Pad the individual schedules to $b_0^3$ rounds. Both before and after each round, use the product of the current laws over all factors. At each factor choose the selected sublaw of §2 with its indicated probability and otherwise sample from the normalized residual law. Make these choices independently. Condition on the flags, all unselected rectangles and any outside rectangle. On the selected coordinates the original law is a uniform matched rectangle of one abelian group, the product of the cyclic groups for these choices. The modified law uses the same uniform starting coordinates with a different independent step law. Use [product steps (3)–(4)](product-steps.md) for the four resulting tests. This gives one comparison per round, including when a test depends on all the other coordinates. At completion only a single common starting cell is used on the product. If an outside table is present, average over the starting cell, then use its uniform square bound on the positive fraction of fibres of density at least $\delta/2$. This proves §1. The proof also gives the palette version with one outside table having only the corresponding monochromatic bound: compare each colour separately and sum over a fixed palette at the end.

## 4. Moufang loops

Take the full multiplication table of a finite loop, with identity $1$, satisfying the Moufang identity
$$
                           (a u)(v a)=(a(u v))a .                  \tag{2}
$$
Use $L_a,R_a$ for left and right multiplication. The three permutations $L_a,R_a,R_a L_a$ form an autotopism by (2). Apply the inverse autotopism with $a=x$ in (1). Thus the first row becomes $1$, and the two rows and columns are now $1,p$ and $w,pw$ respectively. No associativity is being assumed for the original table.

Equation (2) also gives $L_{a u}R_a=R_a L_a L_u$ and, setting $u=1$, $L_a R_a=R_a L_a$. Put $p_j=L_p^j1$ for $j\ge0$. By induction $L_{p_j}=L_p^j$, since $L_{p p_j}=R_p L_p L_{p_j}R_p^{-1}$. A power of $L_p$ with a fixed point is the identity: the corresponding $p_j$ acts like $1$ on that point and hence equals $1$ by Latin uniqueness. Thus all cycles of $L_p$ have its full permutation order $d$. The rows $p_i$ and columns $L_p^j w$ for $0\le i,j<d$ give entries $L_p^{i+j}w$. This cyclic subsquare contains the normalized rectangle. Apply the original autotopism. This proves the criterion for every finite Moufang loop and its isotopes using only (2). The bound of §1 still needs bounded individual orders.

## 5. A Steiner application without tripartite copies

For a Steiner triple system use its symmetric Latin table $B(x,y)$ equal to the third point for $x\ne y$, and $B(x,x)=x$. A coordinate product is again such a table because commutativity, idempotence and $B(x,B(x,y))=y$ hold coordinatewise. In particular two distinct points and their product are three distinct points and determine a unique block.

Suppose each factor has the property that any three points outside a single block lie in a subsystem isomorphic to the affine plane of order three, with the lines as blocks. This includes Hall triple systems with their usual defining property. For a rectangle (1) take $x,x',y$. If these lie in one block, that three-point subsystem contains the rectangle by Latin closure. Otherwise take the indicated affine subsystem. There its table is $(a,b)\mapsto -a-b$ on $\mathbb F_3^2$ since on every line the three points sum to zero. The rows and columns of (1) lie in two translates of the same one-dimensional subspace generated by $x'-x$. These translates with the resulting entries give a cyclic subsquare of order three. The criterion therefore holds, including the three-point case itself.

Let the resulting product system have $n$ points, the factor orders bounded as in §1. Any subset of a fixed positive fraction of its unordered blocks gives a fixed positive density of ordered off-diagonal cells by taking all six orientations. A uniform matched-rectangle lower bound then gives $\Omega(n^3)$ distinct four-block sets on at most seven points in the original **single** point set. Here are the losses on passing from cells to blocks.

* Trivial rectangles cost at most $n^2$. In any remaining rectangle supported on the six orientations the row and column pairs are disjoint, since no diagonal cell was marked. Thus there are four distinct inputs. No three of them lie in one block: otherwise the three-point subsystem is closed under the Latin operations, so (1) puts the fourth point there too.
* In particular the entries are disjoint from all four inputs, so the four blocks are distinct and the span is six or seven. Each final set of distinct blocks has at most $4!\,6^4$ ordered descriptions. In the full off-diagonal table the exact number of ordered nontrivial rectangles is $n(n-1)(n-3)$, from choosing the two rows and any column off their common block.

For a fixed finite palette apply this inside a largest colour. No assumption on how the colour depends on the coordinates was used. This does not prove the same bound for products of unrestricted Steiner systems.


### Binary projective factors

The binary projective system on $\mathbb F_2^r\setminus\{0\}$ also satisfies the criterion. For $x\ne x'$ either $x,x',y$ lie in a block or these three vectors are independent. In the first case use the cyclic subsquare on that block, including when $y=x$ or $y=x'$. In the second case $y'=x+x'+y$ is distinct from $x,x',y$ and nonzero. The off-diagonal rule for the table is addition, so
$$
                 B(x',y')=x+y=B(x,y),\qquad B(x',y)=B(x,y').
$$
This gives a cyclic subsquare of order two. In particular the Fano plane passes the criterion. One can mix binary projective and affine-plane-containing factors in a single product with bounded individual orders.

## 6. A system not covered by the criterion

The Bose construction on 15 points illustrates the restriction. Use labels $3a+i$ with $a\in\mathbb Z/5$, $i\in\mathbb Z/3$ represented by their least nonnegative residues. Take the five vertical blocks with $a$ constant, and, for $a\ne b$, take the blocks
$$
          \{(a,i),(b,i),((a+b)/2,i+1)\}.
$$
Each pair with different first coordinates at a common level gives one such block. For adjacent levels the point of the preceding level and the midpoint determine the other point of the preceding level uniquely. This verifies the Steiner property.

Take $(x,x',y,y')=(0,1,3,7)$. Starting with the two rows and columns, first add their entries, then all rows determined by the columns and current entries, then all columns determined by the new rows and current entries. This yields respectively
$$
      \{5,10,12\},\qquad \{0,1,2,4\},\qquad \{3,7,8,9,11,14\}.
$$
The second pass gives all 15 rows and columns. But the full table cannot be isotopic to a group. In any table $B(i,j)=\gamma^{-1}(\alpha(i)\beta(j))$ of this form, put $q(i)=B(i,0)$ and $p(j)=B(0,j)$. The operation $z\circ w=B(q^{-1}z,p^{-1}w)$ becomes $\gamma(z)\gamma(B(0,0))^{-1}\gamma(w)$ in group coordinates and hence is associative. In this example $q^{-1}=p^{-1}=B(0,\cdot)$, and
$$
                   1\circ(1\circ3)=11,\qquad(1\circ1)\circ3=14.
$$
This obstructs the cyclic-subsquare criterion, not the desired counting result.

[DATA] [check_cyclic_subsquares.py](check_cyclic_subsquares.py) enumerated minimal subsquares for the cyclic group of order six, the symmetric group on three letters, the nonassociative Chein loop of order twelve, the binary projective systems of orders seven and fifteen, the affine system of order nine and the Bose system above. For each of the first six examples it checked the generator rule, nonnegativity and all four cell marginals at every stage in integer units. There were 2,520 nontrivial ordered rectangles failing the criterion in the Bose example. The separate block test also covered products of orders 21 and 63. At order 63 it found 13,608 ordered descriptions on six points and 220,752 on seven, yielding 55,755 unordered four-sets in total. These tests are exhaustive on the listed tables only.
