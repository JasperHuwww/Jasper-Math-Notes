# A witness cost for a linear family of repeated labels

[PROOF, provisional hand proof] We use $N=O(n^2)$ and density tending to half for an order-$n$ partial Latin table. Let $P$ count the Pasches, so $N-P$ is the count on exactly seven points.

## 1. Bound

For $k\ge2$ fixed define
$$
      v(2t)=\frac{t-1}{2},\qquad v(2t+1)=\frac{t^2}{2t+1}.
$$
Suppose one part contains $\Omega(n)$ disjoint $k$-sets, each of diameter $o(n)$ in **both** incident shadow neighbourhoods, uniformly. Then
$$
                     N+3P\ge(v(k)-o(1))n^2.                       \tag{1}
$$
In particular $\liminf N/n^2\ge v(k)/4$, and this last inequality is **strict** unless $k$ is a power of two. There is no uniform margin here as the positive fraction of $k$-sets tends to zero.

For $k=3$ this first gives $N/n^2>1/12$ in lower limit. Sections 4–5 strengthen this to **strictly above $1/8$**. This threshold concerns three near-identical labels on one part. It does not exclude many pairs.

## 2. Two classes of angles

Take the repeated labels on $Z$. Use [companion pairs §§7–8](companion-pairs.md). Apart from $o(n)$ exceptions the rows split into classes with at least $k$ members and $G$ diameter $o(n)$, and the columns into classes with at least $k$ members and $H$ diameter $o(n)$. To make the first statement explicit, choose the distance threshold of §7 first and then an empty interval in the sense of class records §2 above it, counting only $G$ distances. Remove the interval endpoints. Rows losing any required partners this way are $o(n)$ by the square-sum and neighbourhood argument of class records §2. Keep the classes of size at least $k$. Their squared sizes have sum $O(n)$ by the one-sided pair estimate of companion pairs §8. All vertices in the retained classes may be taken to have both degrees $n/2+o(n)$.

Fix a row class of size $l$ and let $d_y$ count its cells at column $y$. Then the number of ordered pairs in the class at common columns is
$$
             \sum_y d_y(d_y-1)\ \ge\ nl\big(v(l)-o(1)l\big).
$$
Indeed the lower convex interpolation of $d(d-1)$ on the integers has value $l v(l)$ at $l/2$ and slopes bounded by $2l$ up to $l$. The mean differs from $l/2$ by $o(l)$ uniformly. For each pair of rows all but $o(n)$ common columns give both-positive angles by $G$ proximity and injectivity. Sum over classes, using their square-sum bound. This gives at least $(v(k)-o(1))n^2$ ordered both-positive angles at column pivots, by monotonicity of $v$. Interchange rows and columns for the same bound at row pivots.

A seven-point witness contributes at most two ordered angles across these two pivots together. Each Pasch contributes eight. Hence the sum is at most $2(N-P)+8P$, proving (1).

## 3. Equality forces a binary size

If $N/n^2\to v(k)/4$ along a subsequence, (1) gives $N-P=o(n^2)$. Also $v$ is strictly increasing, so in each of the two partitions only $o(n)$ vertices belong to classes of size larger than $k$. We can choose the input distance tolerance of §2 to include the agreements in [companion orbits §§1–3](companion-orbits.md), which apply after the exact-seven estimate is known. Repeating §2 at that tolerance gives the same equality conclusions.

The orbit theorem furnishes order $\Omega(n^2)$ actual incidences on elementary abelian orbits of size at least $k$ on both sides. The rows of each orbit have mutually close $G$ neighbourhoods. If $k$ is not a power of two, every orbit uses more than $k$ rows. The orbits meeting discarded rows have $o(n^2)$ incidences since each row occurs in only $O_k(n)$ incidences and each orbit has bounded size. All remaining orbits lie in classes larger than $k$ by the choice of tolerance. This contradicts the preceding size conclusion. The argument applies after passing to any lower-limit subsequence.

## 4. A Pasch charged twice cannot use a three-member class

Take $k=3$. We choose the two partitions of §2 a little more carefully. For each of the prescribed disjoint triples of symbols, and each common row, mark the three corresponding columns as a set to be kept together. Include the transposed prescription for rows. By companion pairs §7, simultaneous occurrence and pairwise closeness hold outside $o(n^2)$ exceptions among the triple and vertex choices that have any occurrence. The initial tolerance for §2 can incorporate these tests. The partitions therefore contain all but $o(n^2)$ of these sets in individual classes. A discarded vertex costs at most $O(n)$ occurrences by the disjoint prescription and Latin uniqueness.

Among sequences of partitions with these properties, take the total fraction of vertices in classes of size three as small as possible in the limit, passing to subsequences. More explicitly take the infimum of all subsequential limits with vanishing diameters, vanishing discarded and failed-prescription fractions, and minimum size three. It is attained along a subsequence by diagonal choice. The squared-size bounds are uniform for all such choices by the common $.01$ one-sided graph bound, after keeping only typical vertices. We can start on a subsequence attaining any proposed lower limit for $N/n^2$.

Say that a Pasch is counted on both sides when its two rows belong to one row class and its two columns to one column class. We claim only $o(n^2)$ such Pasches use a size-three row class, and likewise for columns. Otherwise take a uniform one with ordered display
$$
      (x,y,z),\quad (x',y',z),\quad (x,y',s),\quad (x',y,s),
$$
with rows in a class of three. Each actual cell has atom $O(1/n^2)$ since given any cell there are only two choices for the other row in the class, and the Pasch is then determined. By [companion pairs §8](companion-pairs.md), $z,s$ have **both** neighbourhoods close in mean, since the rows agree on $G$ and columns agree on $H$. Write $u$ for the third member of the row class.

At almost every such record $(u,v,z)$ is actual for some $v$, since the law on $x,z$ has bounded pair atoms and $G_x,G_u$ agree. The new cell also has atom $O(1/n^2)$ by bounded choices of the other two rows. We want to take the row $w$ with $(w,v,s)$ actual. Here is the extra atom check.

Restrict to a positive fraction on which the degree of $s$ in the two-sided $.01$ proximity graph of symbols is bounded by a fixed constant and both labels are typical and within $.01$. This is possible by the $O(n)$ graph bound and the symbol marginals $O(1/n)$. For given $v,s$, there are now boundedly many $z$, after which $u$ and the remaining two rows are determined up to a bounded choice. So $(v,s)$ also has atoms $O(1/n^2)$. The near equality of the column sets of $z,s$ applies at $v$ here. To justify that test directly, for each fixed $s$ sum the sizes of the difference sets over its bounded list of retained $z$, discarding a vanishing fraction first so that all retained distances vanish uniformly. Thus $w$ exists except at vanishing cost and its cell has the same atom bound.

Apply companion pairs §8 in its forward direction to the two actual cells at $v$. This yields $G_w\simeq G_u$ in mean without requiring any new Pasch. Yet $w$ cannot be $x$ or $x'$ since their columns at $s$ are $y,y'$, already different from $v$ by the matching at $z$. Nor can $w=u$ by Latin uniqueness. This is the obstruction to a two-cycle in a derangement of three letters.

The resulting pairs $u,w$ have vertex atoms $O(1/n)$ on both sides. Apart from vanishing probability $w$ belongs to a different retained row class. We may restrict further to bounded sizes of its class at positive mass by the square-sum bound. A linear matching of disjoint class pairs now exists by greedy selection, with all selected distances tending uniformly to zero. Merge the two classes in each pair. The diameters still tend to zero, no prescribed set is lost, and the fraction in classes of size three decreases by a fixed amount, contradicting minimality. This proves the claim on each side.

## 5. The improved cost and its endpoint

Give weight two to each ordered both-positive angle counted in §2 if its nonpivot pair comes from a size-three class, and weight one otherwise. A Pasch counted on only one side contributes at most $4\cdot2=8$. One counted on both sides contributes eight, except for the $o(n^2)$ exceptions in §4. A seven-point set contributes at most four. If $s_X,s_Y$ are the fractions in size-three classes, the lower estimate of §2 therefore gives
$$
  4(N-P)+8P
      \ \ge\ n^2\big(1+(s_X+s_Y)/6-o(1)\big).                   \tag{2}
$$
In fact the per-vertex rates are $2v(3)=2/3$, $v(4)=1/2$ and $v(l)\ge4/5$ for $l\ge5$. Thus $\liminf N/n^2\ge1/8$.

At equality in this last bound, almost all vertices must be in classes of size four on each side. In any class of four the excess in the interpolation step is exactly the sum of $(d_y-2)^2$ over pivots if we include the linear term $3(d_y-2)$ in $d_y(d_y-1)=2+3(d_y-2)+(d_y-2)^2$. That linear term sums to $o(n^2)$ over the classes. Hence at all but $o(n^2)$ pairs of a row and a four-member column class, exactly two of its columns occur in that row. However the prescribed disjoint triples of symbols give $\Omega(n^2)$ incidences of a triple at a common row. Outside $o(n^2)$ exceptions the three distinct columns here belong to the same retained class of four by §4, using the bounded incidence per discarded column. This gives degree at least three. At a fixed row the different prescribed triples use disjoint columns, so each such class of four is charged at most once. This contradiction proves strictness at $1/8$.

[Finite tests](code/check_codex_orbit_cost.py) check the lower supports of $d(d-1)$ through class size 256, the size-three derangements and the binary filling count below. In (1) the interpolated cost is divided by the **whole class size**. In particular $v(3)=1/3$, not $2/3$. The latter rate in (2) uses the new weighting and §4.

## 6. The filling index up to budget $1/8$

For $\limsup N/n^2\le1/8$ the total fraction of vertices in classes of size at least three in any one of the three two-sided partitions of [class records](class-records.md) tends to zero. Otherwise splitting into disjoint triples supplies §1 along a subsequence. We can drop these classes and their incidences at cost $o(n^2)$ edits. The same applies to the approximating record since its distance to the true table is $o(n^2)$ under some filling. We may also discard discrepant blocks at subquadratic bit cost as in class records §3.

Each remaining realizable block has at most two vertices on each part. A choice between two distinct fillings with the same three projections requires a changed symbol at some occupied row-column pair. The row projection at the two symbols forces the other column in this row also to change. The column projection forces the same in the other row, giving changes at all four pairs. Thus the only nontrivial block has all three complete pair projections and admits exactly the two order-two Latin tables, each a Pasch. Consequently apart from the short records the filling index has precisely one bit per such block and no other costs. This statement concerns independent Latin realizations of the projection data. Changing a bit need not preserve the total witness count.

If the covering cost is positive per $n^2$ in this range, a positive fraction of the $n^2$ positions must be accounted for by these pair-block Pasches on some subsequence. In particular every axis supplies the linear disjoint pairs needed in [orbit rigidity §1](orbit-rigidity.md).

## 7. Extension to all odd sizes

The size-three argument extends to every odd $k\ge3$. We obtain
$$
                     \liminf N/n^2> v(k+1)/4=(k-1)/16.           \tag{3}
$$
This includes the prescribed disjoint triples of §§4–5. It is an improvement only for odd $k$.

Use exactly the minimization of §4 with minimum class size $k$, minimizing the fraction in classes of size **exactly** $k$. Require retention of the prescribed sets of $k$ outputs in the two partitions. For a Pasch counted on both sides whose row class $U$ has size $k$, the atom argument of §4 extends to all the other rows in $U$. In detail, suppose on a positive fraction in units $n^2$ the following closure fails. Both labels $z,s$ are active throughout $U$ and their matchings send $U$ onto the same column set. Order the two symbols and rows, choosing a failing direction if necessary. Given a cell there are at most $k-1$ choices for its second row. Companion pairs §8 again gives both agreements at $z,s$. For each of the $k$ choices of $u\in U$, its pair with $z$ has bounded atom in units $1/n^2$, since $u$ fixes the class and two of its rows together with $z$ specify the ordered Pasch. Thus both labels are active on all of $U$ in measure. For each $v=M_z u$ apply the bounded-degree truncation at $s$ and the atom check of §4. The row $w=M_s^{-1}v$ exists and agrees on $G$ with $u$ up to vanishing errors. If any $w$ leaves $U$ with positive mass, use that choice of $u$ and the class merging argument of §4. This contradicts minimality. Thus outside $o(n^2)$ counted Pasches the closure holds, and likewise on the column side.

Let $T_U$ count all ordered both-positive angles at a common column between rows of $U$, and $D_U$ the number of these counted also on the other side in the sense that their Pasch has its columns in one retained class. At a fixed $U$ of size $k$ group angles by unordered pair of symbols. If any double charge occurs in a group with the closure, there is a derangement of all $k$ rows relating the two label matchings. All $k$ common columns supply both-positive angles, with two orders each. At most $k-3$ of these columns can lie on transpositions since $k$ is odd. Only transpositions can give Pasches. The groups with a double charge but no closure cost $o(n^2)$ double charges in total. Hence
$$
              \sum_{|U|=k} D_U \le (1-3/k)\sum_{|U|=k} T_U+o(n^2).
$$
The identical estimate holds for columns. For the other classes take $D_U\le T_U$.

Charge weight $1$ to each double angle and $2$ to each remaining angle, meaning weight $2T_U-D_U$ in a class. A Pasch costs at most eight and a seven-point witness costs at most four in total over both sides. By §2 the per-vertex lower rate for size $k$ is now
$$
                (1+3/k)v(k)>v(k+1).
$$
Indeed $v(k)=(k-1)^2/(4k)$ and $v(k+1)=(k-1)/4$, so the strict inequality reduces to $2k>3$. All larger sizes cost at least $v(k+1)$ and there is a fixed additional gap above size $k+1$. Thus $8N\ge(2v(k+1)-o(1))n^2$. Equality requires almost all classes to have size $k+1$, with degree $(k+1)/2$ on all but $o(n^2)$ class-pivot pairs by the squared deviations from the interpolation point. This contradicts the prescribed $k$-sets as in §5 since $k>(k+1)/2$. This proves (3).
