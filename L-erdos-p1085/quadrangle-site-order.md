# Cyclic orders of all intersection sites on the four root circles

Work in [the path-charge setting](quadrangle-path-charge.md),
including its minimum positive current multiplicity $\xi k$.
The input to that setting is JJMT via [cyclic fans](quadrangle-cyclic-fans.md).
This strengthens [pencil blocks](quadrangle-pencil-blocks.md).
It also gives a proof of the block result without a local lemma.

## 1. Statement

Fix $t,h\ge1$ integral, $k=w^3/n$ in the excess range and
$th\le c_\xi k$. Outside a family of roots of four-factor mass
$$
                 O_\xi(w^6(k^{-4/3}+th/k)),                  \tag{1}
$$
both extensions separately have the following property.

Keep the prescribed four physical copies in their own blocks.
There is an induced $K_{3,2+t}$ with one block of $h$ consecutive
current choices in branch order at every edge. Every simultaneous
choice has the same signs of all four-cycle determinants, all
nonzero, and the same exact incidences with the chosen vertices.
For each pair of edges, the number of intersections of their
**whole circles** is fixed, zero or two, all transverse. Label
the two sites by the sign of the oriented intersection, giving
each circle the counterclockwise orientation.

On **each of the four root circles**, the cyclic order of all
these labeled sites and the two assigned marks is constant under
every independent substitution. The only ties are prescribed
shared marks. This includes sites on the complementary arcs.
On every edge the same pieces of the circle are the selected gaps
relative to the labeled intersections with each other edge. More
precisely, an individual site always belongs to the interior of
a selected gap, to its boundary, or to its exterior, consistently.
The actual single-crossing tests are therefore constant.

With $t^2 h\le c_\xi k$ the cyclic-order conclusion holds
on **every** circle in the extension, at exceptional cost
$$
                 O_\xi(w^6(k^{-4/3}+t^2h/k)).                \tag{2}
$$
Both estimates are uniform over restrictions satisfying the
hypotheses. In particular with suitably small constants depending
on density, the crossed lower bound $\gg w^6$ still holds in
each case by [the path charge, §3](quadrangle-path-charge.md).
By [cyclic fans (4)](quadrangle-cyclic-fans.md) the corresponding
original certified exceptional fractions relative to $w^6$ are
bounded by the square roots of the expressions inside parentheses.

Only sites induced by the chosen extension are included. The
cyclic positions relative to *other* marks in a full ambient
list are not asserted to persist when a support is replaced.

## 2. A finite polynomial test on closed boxes [PROOF]

Let $P$ be a nonzero real polynomial of bounded total degree $D$
in $r$ variables. Each variable has a finite list of closed
bounded intervals, possibly singletons, of depth at most $b$.
A box is one interval per coordinate. All boxes meeting $P=0$
can be covered by $r$ families of boxes $\mathcal A_i$ such that
for fixed intervals in all other coordinates at most $C(r,D,b)$
intervals in coordinate $i$ are charged to $\mathcal A_i$.
No comparability of the list lengths is needed.

Induct on $D$, starting with nonzero constants. For every variable
on which $P$ depends, cover all boxes meeting $\partial_i P=0$
by the induction hypothesis. On any remaining box all these
derivatives have constant strict signs. Hence $P$ is monotone
in each variable, and attains its extrema at corners. If it has
a zero on the box, some cube edge has a zero, by connecting
corners of minimum and maximum along edges in the dependent
coordinates. In the case of equality at a corner take any
incident edge in a dependent direction, allowing zero length.

For a fixed direction and the other intervals there are at most
$2^{r-1}$ choices of the other endpoint coordinates of the edge.
At each such choice the one-variable polynomial cannot vanish
identically on a remaining box since its derivative there is
nonzero. Its at most $D$ real roots give at most $bD$ charged
intervals for that corner. Thus
$C(r,D,b)=rC(r,D-1,b)+2^{r-1}bD$ suffices, starting with zero.
The use of the derivatives is important when a zero occurs in
the interior and no corner signs disagree.

## 3. Circle tests [PROOF]

The variables are the independent affine pencil parameters
in [pencil blocks, §2](quadrangle-pencil-blocks.md), using
normalized equations $x^2+y^2+u x+v y+r=0$. Each edge has
different endpoints, and two distinct edges have at most one
endpoint in common. Use the following nonzero polynomials.

1. For a mark outside the two endpoints, evaluate the circle
   there. The result is not identically zero by uniqueness
   through three marks. For each four-cycle use its actual slack
   determinant. It is not identically zero by the noncyclic
   mark condition and the last-pencil argument after choosing
   three clean sides.
2. For every pair of circles use
   $(|c_1-c_2|^2-R_1^2-R_2^2)^2-4R_1^2R_2^2$, with centers
   $c_i$ and squared radii $R_i^2$. Its zeros include tangencies
   and coincidence. To see it is nonzero as a polynomial, choose
   the first support avoiding all unassigned marks. Pick a point
   on it outside the line of the second edge and outside the
   marks, and take the second support through that point.
   The supports are distinct. If a mark is shared, they already
   have two different intersections. Otherwise at most two
   members of the second pencil are tangent to the first.
   Indeed inversion at one endpoint of the second edge sends
   the first circle to a circle and the pencil to lines through
   the other endpoint's image. Distinct choices of the auxiliary
   point give infinitely many possible members since each
   member meets the first circle at most twice. Thus a transverse
   pair exists in either case.
3. For each triple to be tested, if there is no common assigned
   endpoint, subtract the first normalized equation from each
   of the other two. Form the cross product $(X,Y,Z)$ of the
   coefficient rows of the two affine differences in homogeneous
   coordinates. Use
   $$
              X^2+Y^2+u_1XZ+v_1YZ+r_1Z^2 .
   $$
   A common finite point forces this to vanish, including the
   case of dependent differences. It is not the zero polynomial.
   Choose the first two circles with two transverse intersections,
   avoiding every unassigned mark. This is possible by openness
   and the first test. Neither intersection is a prescribed
   endpoint of the third edge, since otherwise all three edges
   would have the same assigned mark there. Choose the third
   circle avoiding both sites. The differences are independent,
   since dependence would put both sites on the third circle.
   If $Z=0$ the expression is positive, and if $Z\ne0$ it
   is nonzero by absence of a common point.
4. For three edges sharing an assigned endpoint use the signed
   area determinant of their centers. The three lines of centers
   are distinct perpendicular bisectors, as reflecting the shared
   mark in one recovers its other endpoint. The determinant is
   nonzero for some choice. A second common point would put
   all centers on a single perpendicular bisector.

All degrees and variable counts are absolutely bounded. For (1)
test only triples containing at least one root edge. For (2)
test all triples. In both cases test every mark, pair and
four-cycle as in items 1 and 2, omitting only the prescribed
incidences from the mark tests.


## 4. Paying for the tests by deleting columns [PROOF]

For each root vertex tuple fix the noncyclic simple extension
from [the path charge, §2](quadrangle-path-charge.md) before
choosing any root copy, using $2t$ extra columns. This is possible
outside the $O(w^6 k^{-4/3})$ exception by making $c_\xi$ small.
The two original columns are called fixed. The edges to these
columns include two edges of the third row besides the four
root edges.

At every edge divide the lists by branch and split each list
into successive blocks of $h$ copies, dropping only the final
remainder. At root positions the total dropped cost is
$O(hw^6/k)$ by the path charge. Every edge retains at least
$\xi k/(2h)$ blocks. Use their closed parameter hulls, of
depth at most two. Apply §2 to each test, which gives a bounded
number of forbidden blocks per direction for any fixed other
blocks. Each test is assigned all columns needed for its edges
**and its tested marks**. This includes a tested column mark
even when it is on no edge variable of that test.

Tests using only fixed columns number $O(1)$. The rest
number $O(t^2)$ in (1), and $O(t^3)$ in (2). Set $a=1$
or $2$, respectively. Give each test involving only fixed columns
cost one, and every other test cost $1/t$. Thus total possible
cost is $O(t^a)$, even if counting each direction separately.

Fix the root copies. Independently sample a uniform block at
each nonroot edge. Let $Z$ be the sum of costs for all directional
charges occurring. If $Z<1$, no test using only fixed columns
fails and fewer than $t$ other tests fail. Delete one extra
column per failed test, and trim to $t$ remaining extra columns.
Every surviving test now holds over its entire box. Thus for an
impossible root $\mathbb E Z\ge1$.

The expected contribution of nonroot directions is at most
$O_\xi(t^a h/k)\le1/2$ for each root, by conditioning on the
other variables and using the hypothesis on $t^a h$. For root
directions, first fix a sample independently **of all root
copies** for each ordered vertex tuple. One test in a root
direction excludes at most $O(h)$ copies with the other three
prescribed, so its integrated cost before the factor $1/t$
is $O(hw^6/k)$ by the path charge. Index tests by positions
in the fixed extension, allowing their actual polynomials to
depend on the vertex tuple. Sum the costs and average back over
the samples. This gives
$$
 \tfrac12 Y(\text{impossible roots outside initial exceptions})
               \le O_\xi(t^a h\, w^6/k).
$$
Combining both choices of shores proves the exceptional estimates.
In particular no upper bound for the total unrestricted mass of
root products was used for the nonroot charges.

## 5. The cyclic orders and their projection [PROOF]

On the connected product of real parameter intervals for the
retained blocks, all tested polynomials are nonzero. All circles
remain genuine, with positive radii because their two marks
are distinct. Pairwise sites vary continuously using the two
oriented labels. An assigned shared endpoint is one fixed
label. A site cannot become a new assigned mark by item 1.
Along an observed circle no two distinct sites can merge
by items 2–4. This proves constancy of the indicated cyclic
orders, including the orders of the other intersections of
connectors sharing a mark with an observed circle. For gap
membership, the branch selects the same oriented subarc
between the two endpoints throughout the block. Indeed the
center lies on the same side in height of both endpoints
throughout the branch interval, a convex condition. The
positive and negative orientations stay tied to that branch.
An individual site cannot move through either endpoint.
At a shared mark it stays there. This also proves the claim
about every pair of selected gaps even in (1).

In particular fix an actual root circle $C$ on $ap$, and
look at the blocks on $ar$ for the extra columns $r$.
On $C$ each block sweeps a closed interval of second sites
disjoint from $a,p$. The $t$ such intervals are pairwise
disjoint. Each contains at least $h$ distinct sites from actual
supports, in pencil order or its reverse. Indeed the second
site determines the circle through $a,r$ uniquely, and so is
a continuous injection of the parameter interval into
$C\setminus\{a,p\}$. An overlap between two blocks would cause
a second triple incidence at independent choices of their
parameters, excluded by item 4. In the same way, at $b$ on
the actual opposite root circle $F$ on $bq$ the blocks $br$
sweep $t$ disjoint intervals with the same column labels.
This gives a permutation between ordered interval lists on
two fixed circles. The intervals for the original connector
blocks $aq,bp$ obey the same disjointness at the respective
marks. The result also applies at $p,q$ in the other extension.
For the two extensions no joint choices are asserted.

By restricting the columns one can keep $\gg\sqrt t$ labels
in increasing or decreasing order between the lists, cutting
the circles at $a,b$. Indeed the lengths of the longest
increasing and decreasing subsequences ending at each entry
form distinct pairs. For $r$ labels there are at least
$\binom r2$ ordered comparisons in one of the two senses
when both orientations of each comparison are counted.
A monotone sublist alone still provides no global bound on
the number of times long original lists can realize this
configuration.
