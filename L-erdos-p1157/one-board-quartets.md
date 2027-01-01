# One large fourth moment and a fourfold list of odd matchings

[PROOF, provisional hand proof] Suppose $N=o(n^2)$ in a full two-colouring and just $\mathcal E_f\to4$ in [three Gram matrices §9](three-gram.md). There is no condition on the ranks of the other two boards. We obtain quartets on $X,Y$, a near-Hadamard board on the quotient and an almost full fourfold list of odd matchings per colour. We also obtain nearly negative whole rows **and** columns at the two-opposite comparisons on all three parts. Sections 6–8 recover the third quotient, permitting additional sign choices in its lift.

## 1. Sparsity of nearly parallel vectors

In the following all Hamming tolerances are $o(n)$. They may be increased by any fixed factor or chosen by passing to slowly shrinking relative tolerances. We give details to control negligible sets even in sums with multiplicities.

For any board, consider distinct rows equal up to $o(n)$ errors, here without negation. For example take $f_x,f_t$ on $Y$. Except for $o(n)$ ordered pairs their $g$ rows must be negatives up to $o(n)$ errors. Indeed every agreement of $g_x,g_t$ costs a true hit at $Z$ unless one of the two corresponding $f$ columns is exceptional, at cost at most twice the Hamming distance. Use $\sum J_Z^X=o(n^2)$ and a slowly shrinking cutoff. In particular there are $o(n)$ ordered pairs with both rows nearly equal on the two boards.

In the graph of near equality of the $f$ rows, remove the $o(n)$ exceptional pairs. Two different neighbours of a vertex now have both rows nearly equal. Thus the two-step argument of [energy quartets §3](energy-quartets.md) gives at most $n+o(n)$ ordered edges in all, and $o(n)$ on every induced set of $o(n)$ vertices. The same holds after restoring the exceptions. In the graph of near **negatives**, two different neighbours are nearly equal on $f$. Consequently it has $O(n)$ ordered edges and again $o(n)$ on induced sets of size $o(n)$ by the same two-step argument. These bounds also apply to columns and the other boards.

We will use two consequences. In the union of the near-equality and near-negative graphs, or in the graph between columns of $f$ and columns of $g$ on the same part with either relation, at most $o(n)$ edges touch any given $o(n)$ vertices. In fact for the bipartite graph the two-step argument first gives $O(n)$ edges in total and $o(n)$ on induced small sets, using both same-board bounds. To deal with edges leaving the small set, no three rows of one board can be pairwise nearly equal without containing a pair with a substantial true-hit cost. Indeed among three such rows some pair agrees on the other board on at least $n/3$ positions. Remove the endpoints of all pairs costing at least $n/5$ hits. This removes $o(n)$ vertices. In the rest each vertex on either side, including a removed vertex, can have at most four remaining neighbours of either sign combined, by splitting them by the sign relative to that vertex. Edges between removed vertices and the specified small set cost $o(n)$ by the induced-set bound. This proves the incidence assertion. It also shows that after discarding $o(n)$ vertices any bounded-radius connected piece of the near-parallel graph of one board has at most two vertices of either relative sign. Apply the argument with a tolerance enlarged to cover the paths under consideration.

## 2. Cancellation on the $Z$ matchings

We have $S,H_Z=o(1)$ and $B_Z\to1$ by [three Gram matrices §9](three-gram.md). All but $o(n^2)$ ordered two-opposite comparisons through $Z$ have nearly negative $f$ rows and nearly negative $f$ columns. The comparisons meeting the exceptional row sets in §1 cost $o(n^2)$ since each row pair occurs on at most $n$ matchings. Among the others, each row has at most two nearly negative candidates. Two candidates have nearly equal $f$ rows and therefore nearly opposite $g$ rows after the exceptional pairs of §1 have been removed by deleting their endpoints. Hence simultaneous occurrences of both candidates at the same $z$ cost $o(n^2)$ in total, since their $g$ signs must agree there. Thus almost every entry has exactly one such partner, and the total multiplicity at exceptional entries is $o(n^2)$.

There are sets of good $x,y$ omitting $o(n)$ letters each, such that for all but $o(n)$ symbols $z$,
$$
              \max_{y\;\mathrm{good}} |C_X(y,z)|+\max_{x\;\mathrm{good}} |C_Y(x,z)|=o(n).          \tag{1}
$$
In proving this cancellation one must account for the column being queried. The row pairing at $z$ gives $g_{xz}=g_{tz}$ and $f_x\approx-f_t$. The latter relation alone has exceptions at individual columns, so we first record the precise exceptional-set version of (1). The total number of Hamming exceptions over all eligible row pairs is $o(n^2)$ by §1. Thus outside $o(n)$ **columns** $y$ at most $o(n)$ row pairs are exceptional at $y$. For such $y$, pairing all but $o(n)$ entries at a good $z$ gives the bound on $C_X(y,z)$. Interchange rows and columns for $C_Y$. In (1) the maxima are henceforth over these good letters only. In particular both conclusions hold on the product of the three good sets. We do not need a bound at a bad column on a good $z$.

## 3. Large incidence degrees disappear on the other parts too

Write $u=u_X$, $v=u_Y$, using the entry as implicit argument. The saturation of the estimate for $U_X+U_Y$ and $H_Z=o(1)$ give
$$
     4(H_X+H_Y)=U_X+U_Y+o(1)=8n^{-3}\sum_p(u-v)^2+o(1).          \tag{2}
$$
Indeed in (2) of the input the whole squared contribution of the line sums, constants and hits is $o(n^3)$, and $\sum u_Z^2=o(n^3)$ by the large cutoff. Also $\max_i|d_i|=o(n)$ uniformly over all letters since $S=o(1)$. Hence $u,v\le(1/2+o(1))n$. Equality in (2) forces $\sum uv=o(n^3)$, and except for mass $o(n^2)$ every large incidence counted in $H_X,H_Y$ has degree $(1/2+o(1))n$. This follows by summing the nonnegative slacks using the common upper cap, since subthreshold terms have negligible squared mass.

Consequently, if $H_X+H_Y$ is bounded below along a subsequence, there are $\Omega(n)$ entries at which exactly one of $u,v$ is $(1/2+o(1))n$ and the other is $o(n)$, with hits and $u_Z$ also $o(n)$. Both $|C_X|,|C_Y|$ must be $(1-o(1))n$ there by the product identity. But by (1) every such pair $(y,z)$ has a bad endpoint and the $f$ column at $y$ and $g$ column at $z$ agree up to sign with $o(n)$ errors. There are only $o(n)$ such pairs by §1, and each fixes the actual entry. This contradiction proves $H_X+H_Y=o(1)$. In particular $T=o(1)$ and $U=o(1)$.

## 4. The two partitions and their matching lists

On the $Y$ matchings almost all ordered two-opposite comparisons now have nearly equal $f$ rows, by (12) of the input. Among these pairs all but $o(n)$ have nearly opposite $g$ rows. Such a pair works on $n-o(n)$ matchings at $Y$ by Latin uniqueness. Its relation is transitive with the signs multiplied along bounded-length paths, so outside the exceptional sets of §1 each vertex has at most one such partner. As $B_Y\to1$, this is a pairing outside $o(n)$ vertices and the total exceptional multiplicity is $o(n^2)$. The same holds for columns at $X$.

On $X$ combine this row pairing with the nearly negative row edges at $Z$ of §2. Almost every vertex has an edge of the second kind. Use the bounded-radius assertion of §1 with a common enlarged tolerance. After dropping the exceptional vertices each component has at most four vertices, since a connected set of five has diameter at most four inside a spanning tree on those five. Thus all but $o(n)$ vertices lie in components of size four with two pairs of nearly equal rows, the pairs being nearly negative to one another. The same holds on $Y$. As in [energy quartets §§4–5](energy-quartets.md) we obtain (2) there and a common sign board $A$ of order $m=(1+o(1))n/4$ with $\|AA^\top-mI\|_*=o(m^2)$, from just $\mathcal E_f\to4$. There is no need to identify the two $g$ directions inside a row quartet.

For each physical $z$ and colour, the two-opposite partners at that symbol give an almost perfect partial matching between the two sets of quartets, with the size assertion in mean. Indeed the two nearly equal row pairs in a quartet have opposite $g$ signs within each pair at almost all $z$. Thus it uses two rows of each colour, one per pair. Its two same-colour rows go to the same column quartet by the negative column relation at $Z$. The corresponding column assertion gives uniqueness on both sides. All failures of these tests and of the full rectangle description affect only $o(n^2)$ entries. Keep complete partner pairs at good quartets, and discard an affected quartet on the given list whenever the two-row assertion fails. This loses $o(n^2)$ entries as well. A quotient position occurs at most four times per colour since the eight physical pairs in that rectangle are used two at a time. Almost all positions occur four times by counting.

Delete a matched edge for each remaining equal-cross comparison between distinct pairs on a list, at cost $o(n^2)$ by §2 and the true-hit bound. If both crossed rectangles obey the full sign description, distinct positions $(i,j),(i',j')$ on the same list satisfy
$$
                       A_{ij}A_{i'j'}A_{ij'}A_{i'j}=-1.
$$
This follows by multiplying the physical four signs, in which every vertex sign cancels. In general take all $2\times2$ comparisons between the selected physical pairs. Their crosses have opposite signs for every choice, including through exceptional rectangles. This is a fourfold list on the original physical symbols. We have not grouped those symbols into quartets.

## 5. The other ends of the paired comparisons

For all but $o(n^2)$ ordered two-opposite comparisons on the $Y$ matchings, the two columns of $g$ are nearly negative on **all** rows. By symmetry at $X$ the same assertion holds with $h$. This requires more than the sign relation on the matching where the comparison arose.

Write the entries at $y$ as $(x,y,z),(t,y,w)$ of sign $a$. By §4 we can restrict to comparisons with $f_x,f_t$ nearly equal. In addition at each of the two ends and all three pivots we may require exactly one two-opposite partner and no true hit. The number of discarded comparisons is $o(n^2)$ by the multiplicity estimates. Consequently, up to $o(n)$ exceptional rows uniformly on the retained comparisons,
$$
     g_{bz}=-g_{bw}\quad\text{for all } b\notin\{x,t\}
                                        \text{ with } f_{by}=a.    \tag{3}
$$
Indeed at the entry in row $b$ through $y$ with symbol $v$, the other crosses against the two original entries have opposite signs in each comparison. The readings $g_{xv},g_{tv}$ are opposite with $o(n)$ possible exceptions since the $g$ rows are nearly negative. Thus (3) is used with **up to $o(n)$ exceptional rows**, uniformly over the retained comparisons.

First consider symbol pairs with at least $\gamma n$ retained occurrences, for fixed $\gamma>0$. At least $\gamma n/2$ of the distinct $y$ use the same sign $a$. The agreement set of the two $g$ columns has $o(n)$ elements by (3) and cut discrepancy $o(n^2)$ for $f$, from (7) of the input. This also applies with a sufficiently slowly shrinking $\gamma$.

The remaining pairs give only $o(n^2)$ comparisons. To see this, there are $O_\delta(n)$ column pairs with either $g$ or $h$ normalized inner product greater than $\delta$ in absolute value, by (7). Thus on the remaining comparisons outside $o(n^2)$ exceptions both inner products are $o(1)$, by taking $\delta$ to zero sufficiently slowly relative to $\gamma$. Equation (3) and the near half line sizes then imply
$$
                     g_{bz}g_{bw}=-a f_{by}                        \tag{4}
$$
for all but $o(n)$ rows. There are $(1/4+o(1))n$ columns $y'$ with $h_{y'z}=h_{y'w}=a$. Write $b,b'$ for the actual rows through $y'$ at $z,w$. Outside $o(n)$ choices the comparisons at $z,w$ with the respective original entries give
$$
                  f_{by}=-f_{xy'}=-f_{ty'}=f_{b'y}.
$$
Each original entry has only one exceptional same-colour partner at its symbol, and the middle equality uses the near agreement of $f_x,f_t$. By (4) and $g_{bz}=g_{b'w}=a$, the crosses $g_{bw},g_{b'z}$ therefore agree. For almost all of the original comparisons this is impossible at more than $o(n)$ choices of $y'$. Indeed the number of ordered same-colour comparisons with equal crosses on the $Y$ matchings at a given symbol pair is $(R_Y^Z+J_Y^Z)(z,w)$. Summed over the present sparse pairs, the number of **unretained** such comparisons is $o(n^2)$, whereas the retained number per pair is below $\gamma n$. Pairs with at least $n/8$ total therefore contribute $o(n^2)$ retained comparisons. This proves the assertion.

In particular almost every actual entry has its three unique opposite partners, and on the board opposite each pivot the two matched rows and the two matched columns are approximately negatives. For the other incident board, equality of a pair of rows is known only at the two pivots controlled directly by $f$ in §4. It does not follow from approximate negativity on the first board alone.

## 6. Four actual symbols at a time

In fact the fourfold lists admit a further common grouping. We describe the potentially varying signs on the resulting quotient in §8. The argument here and in §7 uses all three pivots.

Label the $X$ quartets by $(r,u)$ with $r=x_Y$ the row sign of $f$. The pair of equal $r$ has opposite $g$ rows with $o(n)$ errors, so label its two vertices by $u=\pm1$ in either order. Likewise label $Y$ by $(s,v)$ with $s=y_X$ the column sign. In a good rectangle $i,j$ and colour $\sigma$, take $r,s$ with $rs A_{ij}=\sigma$. The resulting $2\times2$ array on $u,v$ contains four **different** symbols, except on a negligible set of such arrays. In fact at $z$ in a good row quartet only one row of this $r$ has sign $\sigma$. Each of its two column choices gives a different output by the Latin property. Bad incidences affect $o(n^2)$ arrays since an incidence $(i,z)$ involves only four actual entries. Use the same observation at $j,z$.

In this array name the symbols
$$
                          \begin{pmatrix}z&b\\a&c\end{pmatrix}
$$
where $u$ indexes rows. At a fixed physical column the two entries are the partners of §4, and similarly at a row, outside $o(n^2)$ arrays. Write $G_z,H_z$ for the columns of $g,h$. With $\simeq$ denoting agreement up to $o(n)$ errors, §5 gives
$$
       G_a\simeq-G_z,\quad G_c\simeq-G_b,\qquad
       H_b\simeq-H_z,\quad H_c\simeq-H_a.                         \tag{5}
$$
All four symbols also occur in the array at $-r,-s$ in the same colour, in some order. Indeed at each of these symbols the $Z$ partner is in the same two quartets and flips both of $r,s$ by §§2,4. These facts apply simultaneously outside $o(n^2)$ arrays since the tests are on a bounded number of actual entries per array.

## 7. Uniqueness of the four-set

Use the following cleaning conventions on $Z$. Take a common vanishing relative tolerance $\delta$ for (5), and consider the sets
$$
        P(z)=\{a:G_a\simeq-G_z\},\qquad
        D(z)=\{b:H_b\simeq-H_z\}
$$
at this tolerance. Avoid exceptional symbols so that the following hold.

* Each set has size at most two. Two distinct elements of $P(z)$ have nearly opposite $H$ columns, and the rotated statement holds for $D(z)$.
* If $P(z)$ has just one element $a$, then $H_a\simeq H_z$. Likewise $D(z)=\{b\}$ gives $G_b\simeq G_z$.
* Distinct symbols cannot have both columns nearly equal. In a retained array adjacent in a row as $z,b$, we can exclude $G_b\simeq-G_z$ at the enlarged tolerance used below. Likewise we can exclude $H_a\simeq-H_z$ in a column.

For precision, restrict $P,D$ to vertices after the first cleaning in §1. Remove endpoints of the $o(n)$ pairs with at most $10\delta n$ differences in one board that are not nearly opposite in the other, say within $\delta' n$ of opposite, for $\delta'\to0$ sufficiently slowly and $\delta'\ge 10\delta$. This follows from the actual hit count in §1. After this removal two neighbours of one type are nearly opposite on the other board. Three are impossible. We may also exclude endpoints of distinct pairs agreeing on both boards to within $100\delta' n$. Each removed letter costs $O(n)$ actual incidences. By counting incidences with missing arrays, all but $o(n)$ symbols have (5) at all but $o(n)$ of their occurrences, with neighbours in the cleaned sets. This proves the singleton assertion, since for instance a column neighbour has the same $h$ sign at the actual $y$. Increase a further tolerance $\delta''\ge 100\delta'$ tending to zero to cover these singleton errors, and exclude distinct twin pairs up to $10\delta'' n$ in both boards from the arrays. In particular comparisons below use only the original cleaned candidate sets, without redefining singletons after deleting arrays. Finally an adjacent pair $z,b$ with $G_b$ within $10\delta'' n$ of $-G_z$ can occur on only $o(n)$ physical rows. There are $O(n)$ candidate pairs. This justifies the last exclusion, also with rows and columns interchanged. All uses of exceptional sets in these conventions cost $o(n^2)$ arrays.

We claim every remaining array has
$$
                  G_b\simeq G_z \quad\text{or}\quad H_a\simeq H_z. \tag{6}
$$
In the singleton case this is immediate. Otherwise take $a'\ne a$ in $P(z)$. Then $H_{a'}\simeq-H_a\simeq H_c$. If $a'\ne c$, the first cleaning implies $G_{a'}\simeq-G_c$, since the $H$ distance is at most $(\delta'+\delta)n$. Here one must apply the close-pair test at this latter tolerance as well. This is obtained by excluding endpoints of its exceptional pairs with opposite error above $\delta''n$, costing $o(n)$ vertices, **including** their neighbours in the already bounded-degree graphs $P,D$. Then $G_b\simeq-G_z$, excluded. Hence $c=a'$ and $G_b\simeq G_z$.

Now the unordered set of the four symbols depends only on $z$, among all retained arrays containing it. In the first case of (6), $b$ is unique since both of its columns are specified up to small errors and there are no twins. The pair $a,c$ is also unique as a set. Both have $G$ column nearly $-G_z$ and they have opposite $H$ columns. A third such symbol appearing in another array is impossible by the size-two bound at enlarged tolerance. For this last bound remove from the arrays the endpoints of pairs equal to within $10\delta''n$ in one board without being opposite to within $o(n)$ in the other, again by §1. The second case gives the symmetric uniqueness. If the two choices of case occur at the same $z$, compare the two arrays. In the first case the pair $a,c$ with $G\simeq-G_z$ must include the second array's $a$ with $H\simeq H_z$, and the other one has $H\simeq-H_z$. Similarly the second array's pair $b,c$ includes the first array's $b$ with $G\simeq G_z$. The two remaining symbols agree up to signs $(-G_z,-H_z)$ and coincide by the exclusion of twins. These bounds use at most a fixed number of additions of the indicated errors. For example in the first case $G_b\simeq G_z$ has error at most $2\delta n$ when $c=a'$, or $\delta''n$ from a singleton. The estimates for the last comparison are within $10\delta''n$.

The proof applies with any corner as $z$. Thus intersecting four-sets agree and we obtain a partition covering all but $o(n)$ symbols. The number of quartets may be equalized with the first two parts by discarding $o(n^2)$ entries. By §6 each retained $XY$ rectangle and colour uses just one $Z$ quartet in its eight entries.

## 8. Form of the lift

Fix a $Z$ quartet $k$ using one array in §6 for its labels. In the first case of (6), label $z,b,a,c$ by $(p,q)=(+,+),(+,-),(-,+),(-,-)$, respectively. Then $G$ is specified up to the factor $p$, and $H$ up to the factor $q$ at each fixed $p$. In the second case the roles are reversed. On all but $o(m^2)$ whole rectangles the sign laws consequently have the following form, with sign-valued functions:
$$
\begin{aligned}
 f&=rs A_{ij},\\
 g&=up\, B_{ik}(r,q),\\
 h&=vq\, C_{jk}(s,p).
\end{aligned}                                                       \tag{7}
$$
For each $k$ either every $B_{ik}$ is independent of $q$, or every $C_{jk}$ is independent of $p$. Indeed the first case of (6) makes $B$ independent of $q$, and the second makes $C$ independent of $p$. Use the near oppositions on each row pair of equal $r$ and on each column pair of equal $s$ for the factors $u,v$. Every approximation here has $o(n^2)$ total error, and a single failed reading spoils at most one rectangle on that board.

For a prescribed colour $\sigma$, take all lifts with the three answers in (7) equal to $\sigma$ on a retained quotient entry. There are exactly eight. For fixed $r$ first solve for $s$. For given $p,q$ solve for $u,v$. Conversely given $u,v$ one can solve uniquely for $p,q$ since at least one of the two dependencies is absent. Thus these are exactly the entries obtained above. Each projection on two parts consists of all eight pairs of that sign. For example $x,z$ fix $s$ and hence $v$. This proves Latin uniqueness in every direction. Discarding entries using a failed rectangle costs $o(n^2)$ by physical Latin uniqueness. Retain only entire eight-entry cells. The partial quotient for either sign has density $1-o(1)$.

Finally delete one cell per same-colour equal-cross comparison between distinct cells, as in [energy quartets §5](energy-quartets.md). This is allowed because almost every entry has exactly one two-opposite partner on each matching and these partners stay inside the cell. At $Z$ this was proved in §6, and the other two partners are in the four-symbol array itself. Each retained pair at common $Z$ now gives the exact erased comparison of [quartet transport §7](quartet-transport.md) on $f$. Indeed for fixed $x$ and $y'$ the bits $s,r'$ are determined in the two cells. The original $u,v'$ then fix $p,q$ by the same one-way dependency in (7), even when the cells differ. This gives a unique comparison and the reverse mapping works equally well. The same multiplication of the $f$ answers proves the averaged identity on all quotient crosses.

Thus even a **single** board attaining the fourth-moment threshold forces a dense partial Latin table with one near-Hadamard board and the exact signed transport through erased cells in its orientation. The [majority argument](majority-board.md) makes one further function in (7) constant in its bit arguments up to negligible error. In particular a result excluding a single such system would already yield a uniform fourth-moment gap below four for each physical board under $N=o(n^2)$.
