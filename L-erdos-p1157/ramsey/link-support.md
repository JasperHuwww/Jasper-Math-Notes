# Two densities for the link graph at the six-block threshold

[PROOF, provisional, high priority independent review] This is a necessary condition at the older threshold $4/25$ for a six-block witness in a strength-four quintuple system. It does not assume or prove attainability. The [six-block argument](six-block-gap.md) uses this classification to exclude the limiting regime. The graph argument uses the one-entry matching squares of [simplex squares](simplex-squares.md). The averaging step is related to the one-sided argument in [half cap §1](../half-cap.md). Here the other two cells of the square and a face-degree identity are essential.

## 1. Statement

Consider a sequence of partial $S(4,5,n)$ systems with four-set coverage at least $4/25-o(1)$ and $o(n^5)$ six-block sets on at most eleven points. Let $F$ be the covered four-sets. At an unordered pair $S$ form the graph $G_S$ of all $xy$ with $Sxy\in F$. Keep the two vertices of $S$ isolated. Then for all but $o(n^2)$ choices of $S$, **every subsequential cut limit** of these graphs is
$$
                  W=\tfrac12 H,\qquad H\in\{0,1\}\quad\text{a.e.}      \tag{1}
$$
where $H$ is a symmetric measurable kernel on the probability interval. It satisfies
$$
   \int H(x,z)\,dz=\frac8{25},\qquad
   \int H(x,z)H(y,z)\,dz=\frac4{25}\quad\text{on }\{H(x,y)=1\}.        \tag{2}
$$
All kernel statements are up to null sets. In the first assertion the exceptional pairs can be discarded once at each order so that the limit conclusion holds for *every* sequence of retained pairs. In particular the usual triangle shadow cap alone would permit intermediate values of $W$ which are excluded here.

## 2. Finite reductions

The blocks containing $S$ give an edge partition of $G=G_S$ into **designated** triangles. For each vertex $a$ the designated triangles through $a$ give a matching of its neighbours into pairs. Use $d=4/25,\ \alpha=d/4=1/25$. After discarding the exceptional choices of $S$ the following hold uniformly.

1. The degrees divided by $n$ are $d+o(1)$ in mean absolute error.
2. On the edges of $G$ the numbers of common neighbours divided by $n$ are $\alpha+o(1)$ in mean absolute error.
3. Over all pivots $a$ and two different matched pairs at $a$, all but $o(n^3)$ choices have exactly one of the four joining edges in $G$.

For (1) use twice the triple degrees in [full angle §1](full-angle.md). For (3) use [simplex squares §1](simplex-squares.md) at the triple $Sa$. For (2), a common neighbour of $x,y$ on an edge $xy$ gives at least three covered faces on $Sxyz$. If the five-set is incomplete, the two owners of any two of these faces have a bad angle, since the third owner would recover the whole simplex at a good angle. There are $o(n^5)$ such five-sets. Each angle determines at most four five-sets, and each set has only boundedly many roles. The remaining common neighbours count exactly one internal completion and the proper simplex completions of $Sxy$. The latter are $\alpha n+o(n)$ in the required mean by simplex squares §3. Apply Markov with slow thresholds to these three sums of errors. The use of full angle here includes its hypothesis on actual six-block counts.

## 3. Limits and a matching test on rectangles

For clarity, represent a graph by its adjacency matrix on equal subintervals of $[0,1]$. The cut norm of a kernel is the supremum of the absolute integral on measurable rectangles. Subsequences have cut limits after relabelling. One short proof constructs nested partitions with cut errors at most $1/j$ at stage $j$. When a rectangle has larger error, refine by both sides of that rectangle, using vertex sets in the finite graph. The squared norm of the block means increases by more than $1/j^2$ by orthogonal projection. The number of parts at each stage is bounded independently of the graph. By a diagonal subsequence the sizes and edge masses of each nested system converge, using interval order by refinement. The limiting step kernels are conditional averages of the later ones. Their squared norms are increasing and bounded, so they are Cauchy in $L^2$. The limit $W$ has the required cut convergence by the triangle inequality. These arguments also work for several graphs by common refinements.

Conditions 1 and 2 give
$$
 \int W(x,z)\,dz=d,\qquad
 K(x,y):=\int W(x,z)W(y,z)\,dz=\alpha\quad\text{on }\{W>0\}.           \tag{3}
$$
For the second assertion pass the integral of $G(x,y)(K_G(x,y)-\alpha)^2$ to the limit. Every term is an integral of a simple graph, so telescoping and fixing the other variables leave two one-variable tests on the replaced edge. The finite errors are bounded and tend to zero in mean.

We need the following two-sided version of a matching average. Suppose $I,J$ are disjoint measurable sets or the same set, with $W=h_I$ on $I^2$ and $W=h_J$ on $J^2$. Then
$$
             W(x,y)=\frac{1-h_I-h_J}{2}
        \quad\text{a.e. on } (I\times J)\cap\{W>0\}.                 \tag{4}
$$
The same formula applies to the positive part of one diagonal square. In particular if $h_I>0$ then $h_I=1/4$.

Here are details to control the conditioning implicit in (4). It suffices to show
$$
        \int_{U\times V} W(2W+h_I+h_J-1)=0                           \tag{5}
$$
for arbitrary measurable $U\subset I,\ V\subset J$. Take a fixed finite partition of $U$ into $U_i$. For each pivot $a$ collect the **oriented** matched pairs $(b,c)$ at $a$ with $b\in U_i,\ c\in V$. Write $r_{ai}$ for their number. With nonzero $r_{ai}$ choose two independently with replacement from that list. Sum expectations with weight $r_{ai}/n^2$. The total weight is at most one since every ordered edge has just one pivot. A step-kernel representation can use vertex sets approximating the finitely many test sets to vanishing measure. For this, use the interval representation above and approximation by finite unions of intervals. Equivalently a split vertex may use the fractions of its interval lying in the test sets, with product weights for its two endpoints.

Discard lists with $r_{ai}<\epsilon |U_i|n$, where $|U_i|$ denotes probability measure. This costs at most $\epsilon+o(1)$ in weight. Ignore null parts. For fixed partition and $\epsilon>0$, all remaining lists have size at least a constant times $n$. Thus equal underlying matching edges have total weight $o(1)$, including opposite orientations of one matching edge. Condition 3 implies
$$
         G(b,b')+G(b,c')+G(c,b')+G(c,c')=1
$$
in mean absolute error over the retained experiments. Replace the first and fourth entries in mean by $h_I,h_J$. Indeed the first endpoints within one list are uniform over a set of size $r_{ai}$ and so are the second endpoints, by matching. Independence between draws permits the cut test on each of the four rectangles, so we may also replace each mixed entry **in mean** by $W$ on that rectangle. These cut replacements do not assert pointwise agreement.

Let $P$ average $W$ in the first variable over each $U_i$, retaining the second variable. In the mixed entry $W(b,c')$ the total cost of changing $W$ to $P$ is at most
$$
                    \epsilon^{-1}\int_{U\times V}|W-P|+o(1).
$$
Indeed conditional on a list, $b$ has density at most $1/(\epsilon |U_i|)$ on $U_i$. Summing the weighted marginal of $c'$ over all pivots for this $i$ gives density at most $|U_i|+o(1)$ on $V$, because each ordered edge from $U_i$ occurs just once. Use symmetry for the other mixed entry. This is the reason to refine only the **first** variable. The mixed expectations of $P(b,c')$ now equal the ordinary expectations of $P(b,c)$ on the very same lists. Restore the discarded lists at bounded cost and sum over ordered edges. The resulting integral is $\int_{U\times V} G(2P+h_I+h_J-1)$, up to the indicated errors. It converges to the corresponding integral with $W$ in place of $G$ by cut convergence, since $P$ is constant in the first variable on each fixed part. First take the subsequential limit, then refine $U$ so $\int|W-P|\to0$ there for fixed $\epsilon$, and finally send $\epsilon$ to zero. This proves (5). In particular no assumption about the distribution of the third vertex of an edge conditional on the endpoints is used.

## 4. Classification

Write $r(x)=\|W(x,\cdot)\|_2^2$. The set where $r\ne\alpha$ is a countable union of measurable sets on each of which $W$ vanishes almost everywhere on the square. Indeed for any row vector $f$ of norm squared different from $\alpha$, all inner products of two vectors in a sufficiently small ball about $f$ differ from $\alpha$. Use separability of $L^2$ and (3), then make the sets disjoint.

On $\{r=\alpha\}$, two rows joined by positive $W$ must be equal in $L^2$ by (3). There are at most countably many positive-measure classes of equal rows. Outside these classes the set of equal pairs has product measure zero by Fubini, giving one further zero square. On each positive-measure class the internal value is constant by symmetry. Thus the whole interval is partitioned up to null sets into countably many pieces as in (4), with internal value zero or $1/4$.

* On a piece of internal value $1/4$, every positive entry to a zero piece is $3/8$ by (4). A positive entry to another quarter piece is $1/4$. But the row has $r=\alpha=d/4$. Consequently it can only see values zero and $1/4$. It cannot have a positive entry to a different quarter class, by equality of the rows on a positive pair. Each such piece is therefore an isolated square of measure $4d=16/25$.
* On the remaining set all values are zero or $1/2$ by (4). There $H=2W$ has degree $2d$ and common-neighbour measure $4\alpha=d$ on edges, computed in the original probability space. If this remaining set has positive measure $s$, inclusion-exclusion at any typical edge gives $s\ge 4d-d=3d=12/25$.

A quarter square would leave positive measure $9/25<12/25$, impossible. This proves (1)–(2).

## 5. Directly testable consequences

For a fixed shadow edge $xy$ the common-neighbour count by itself does not reveal the limiting support. The following finite approximations are stronger. For every retained sequence one can choose binary symmetric masks $H_n$ with
$$
     \|G-H_n/2\|_{\rm cut}=o(1),\qquad
          \mathbb E[G(1-H_n)]=o(1)
$$
in normalized measures, with the two degree relations (2) in mean absolute error. On a convergent subsequence take finite step approximations of $H$ with values in $\{0,1\}$ in $L^1$, then realize the fixed partitions on the vertices before taking a slow diagonal. Cut convergence against the fixed zero rectangles gives the second conclusion. The errors in degree and common-neighbour conditions follow by $L^1$ approximation. A subsequence contradiction gives the same existence assertion without picking an initial limit. The number of parts can be required to grow arbitrarily slowly. For this last assertion take the interval relabellings in the compactness proof.

Here is a useful safeguard for joint comparisons. In fact **any** sequence of binary masks with the first cut error tending to zero has the support and degree properties above. Along any cut-convergent subsequence of the original graphs the masks then converge in cut norm to the binary support $H$. This implies $L^1$ convergence under the same relabelling. Indeed test the masks against a fixed finite union of rectangles approximating the ones of $H$, then approximate the zeroes as well. This avoids multiplying a cut error by a growing partition size. For the second conclusion on $G(1-H_n)$ replace $H_n$ by $H$ in $L^1$ and test against fixed rectangles again.

At a pivot $a$, two distinct matched pairs have exactly **two** joining edges of $H_n$ for all but $o(n^3)$ choices over all pivots. On a convergent subsequence fix a binary step approximation of $H$ to $L^1$ tolerance $\epsilon$ and realize its fixed number $m$ of parts on vertices. Partition oriented pairs in each matching by their two endpoint parts. For each pair of types the sum of the four observed entries of $G$ is one on average up to the exception and repetition costs. The sum of the four step approximations is constant there. Telescope using the cut norm against $W$ on the four rectangles of actual endpoints, one for each pair of types and pivot. Summing the absolute discrepancies after this grouping costs at most $4m^4\|G-W\|_{\rm cut}$ in the full denominator, plus $O(\epsilon)$ from approximating $W$ by the scaled step mask **without** a part-count multiplier. For the latter error each ordered pair of vertices is used at most once in each position at a fixed pivot, using both orientations. An incorrect binary count differs after division by two by at least $1/2$. Replacing the step mask back by $H_n$ costs $O(\epsilon)+o(1)$ by the same multiplicity bound. Let $\epsilon$ tend to zero after the limit.

Finally for a triple $T$, compare the three masks $H_{T-u}$ on the matching support $U_T$. Their restrictions agree in mean on all but $o(n^3)$ triples, with discrepancies measured on the full $n^2$ denominator. Indeed the three **actual graphs** agree there up to $o(n^5)$ errors in aggregate by simplex squares §1, including $O(n^4)$ repeated pairs. All but $o(n^3)$ triples use retained anchors and have $o(n^2)$ disagreements. If a sequence of these triples has positive limiting mask discrepancy, extract a common cut-convergent subsequence of all three graphs starting the nested partitions by $U_T$ and its complement. The marked sets then converge in measure to an interval. The limits agree on its square by cut testing. All three binary masks converge in $L^1$ to twice the respective limits. This contradicts the assumed discrepancy.

These are restrictions at $N_6=o(n^5)$ and $d\ge4/25-o(1)$. The one-entry condition is on the actual graph. The two-entry condition is on its limiting support. Neither a seven-colour conclusion at $1/7$ nor an exclusion of all such supports is implicit.
