# Saturated triples rule out both isolated halves

[PROOF, provisional, priority independent challenge] This strengthens [pencil levels](pencil-levels.md). Use its hypotheses in the introduction, **without (S)**. Thus the missing fraction and the normalized monochromatic six-block count tend to zero in fifteen-coloured partial $S(4,6,n)$ systems. In addition the normalized edge codegrees have vanishing mean squared error about a separate number $\alpha_{K,i}$ for each anchor and colour. Put $d=1/15$, $\rho_{K,i}=\alpha_{K,i}/d$ and $p_{K,i}=\rho_{K,i}/d$.

There is an absolute $\xi>0$ such that outside $o(n^2)$ anchors every colour satisfies
$$
                          p_{K,i}\le 2-\xi .                         \tag{1}
$$
In particular the entire conclusion of pencil levels §5 holds **without** its auxiliary isolated-set hypothesis. This still assumes the within-link edge-codegree approximation. It does not settle the fifteen-colour problem for unrestricted links.

## 1. A local configuration of tests

We give a local exclusion first. Use one fixed colour and write $G_{ab}(x,y)=1$ when $abxy$ is a covered face in this colour, using zero at repetitions. The same letter $a$ will be held fixed in each of the tests at a chosen pair $ab$. Use the actual groups of three at a triple $T$, from the blocks through $T$ in this colour. Call a comparison of two distinct groups saturated if its angle is good and it gives three occupied cells in total across the three axes of $T$, counted separately on each axis. By [pencil counts §2](pencil-counts.md) there are just two cases.

* A full simplex gives a single cell in each axis, at the same pair of positions.
* A pencil member and its transversal give a full three-cell star on one axis and nothing on the other two.

Two members would give a single cell in total. Recall that a joining edge $G_{ab}(y,z)$ at $T=abc$ is a cell on the $ab$ axis for $y,z$ in the two groups. Each group consists of the three points in its block outside $T$.

The following data cannot occur along any sequence of orders tending to infinity.

1. There is a pair $ab$ and a set $C$ of at least $\delta n$ other points for some fixed $\delta>0$. Each $T=abc$ with $c\in C$ has $(d+o(1))n$ extension points in the colour, with only $o(n^2)$ unsaturated comparisons. The errors are uniform in $c$.
2. At $ab$, and uniformly along all choices $c\in C$ at $ac$, the graphs have normalized degree $d+o(1)$ in mean absolute error and vanishing mean squared edge error for codegree $2d^2$ in the full denominator. At $bc$ the cut distance from the constant $d$ tends to zero uniformly in $c$.

In particular no condition on $G_{ce}$ for two points $c,e\in C$ is required. The argument will use every comparison on the same groups for all three axes and the same set $C$ for all pivots.

## 2. A forced positive internal class at each neighbour

Take a cut limit $W$ of $G_{ab}$ with the set $C$ retained as a mark of measure at least $\delta$, writing $C$ also for its limit. All limits below may be taken along subsequences. Use the ordered nested partition representation as in [pencil links §§2–4](pencil-links.md). The degree of $W$ is $d$ and its common-neighbour kernel equals $2d^2$ on the support. Thus there is a countable partition of the space into two kinds of parts.

* On a positive internal class every row is $2d\,1_N$ for an isolated set $N$ of measure $1/2$ containing the class.
* The other parts are independent. Write $R$ for their union.

Different sets $N$ are disjoint up to null sets by pencil levels §2. Both halves are allowed to have positive internal classes, and a half need not yet be a constant square. The same partition description applies at $ac$ along any sequence of chosen pivots.

We claim
$$
                           \int_{C\times R} W=0 .                   \tag{2}
$$
If the integral is positive, some fixed independent part $I$ has $\int_{C\times I} W>0$. Approximate it by sets of whole vertices as in pencil links §3. Choose $c\in C$ at each order with at least $\lambda n$ neighbours in this part for some fixed $\lambda>0$. These neighbours belong to the extension set $U$ at $abc$. Pass to a joint cut limit of $G_{ab}$ and $G_{ac}$ preserving the relevant parts. More explicitly, before this last extraction one can fix a finite initial segment of the parts at $ab$ containing $I$ and missing less than $\lambda/100$ measure. Retain the parts as marks. On independent squares the edge densities are still zero in the limit, and on rows of a positive internal class the cut upper bound by $2d$ on arbitrary rectangles still holds. These are all the properties needed of the first graph after extraction.

Likewise retain finitely many parts at $ac$ missing less than $\lambda/100$ measure, transferring them to the vertices with vanishing errors. There are at least $\lambda n/3$ groups meeting $I$ in the first graph. Discarding any group with a point in either omitted tail costs at most $(2\lambda/100+o(1))n$ groups. Order the remaining groups meeting $I$ with a point in $I$ first. There is a list of $\Omega(n)$ such groups with identical ordered part names on each of the two axes. The finite partitions are fixed before this pigeonhole step.

Draw two independent uniform groups from the list. Repetitions and unsaturated comparisons have probability $o(1)$. Write $M_h$ for the number of occupied cells on axis $h$ of their $3$ by $3$ comparison. Every individual cell has a product test for its mean, since the groups are drawn independently and each position is uniform on a set of linear size. In particular
$$
        \mathbb E M_{bc}=9d+o(1),\qquad
        \mathbb E(M_{ab}+M_{ac}+M_{bc})=3+o(1).                      \tag{3}
$$

For either high axis $h=ab,ac$ let $k$ count the positions in positive internal classes on that axis. A diagonal cell at an independent position has mean $o(1)$. Any cell involving a positive position has mean at most $2d+o(1)$. The following three bounds give the needed strict loss.

* If $k=3$, all nine cells have that upper bound, giving $18d+o(1)$.
* If $k=2$, the one remaining diagonal is negligible, giving $16d+o(1)$.
* If $k\le1$, a star on this axis hits a diagonal position. Its probability is at most $2kd+o(1)$. A simultaneous single requires a hit on $bc$ and hence has probability at most $9d+o(1)$. Therefore $\mathbb E M_h\le 9d+6kd+o(1)\le15d+o(1)$.

The first axis has an independent first position. The total is at most $(16+18+9)d+o(1)=43/15+o(1)<3$, contradicting (3). This proves (2). The bound on a simultaneous single is important even when the axis has just one positive position.

## 3. Three saturated pivots on one link triangle

By (2) almost every point of $C$ sends its entire degree $d$ to positive internal classes. It must lie in an isolated half containing such classes, since their rows vanish off their own halves. Within its half it sees just the positive classes there, each with value $2d$ by symmetry. Thus those classes have total measure $1/2$ and fill the half. The kernel is constant $2d$ on that entire square. In particular there is a positive-measure subset of $C$ in one such square. Transfer it to $D\subset C$ of at least $\delta' n$ points, $\delta'>0$ fixed, with cut error $o(1)$ from $2d$ on $D^2$ in the full denominator. This uses the original marked limit, irrespective of the extractions in the proof of (2).

For $c\in D$ put $U_c=D\cap N_{G_{ab}}(c)$. We claim that summed over $c$ there are only $o(n^3)$ ordered pairs $y,z\in U_c$ for which
$$
                      G_{ab}(y,z)=1,\qquad G_{bc}(y,z)=0 .          \tag{4}
$$
Indeed $c,y,z$ give a triangle of $G_{ab}$, so the three faces $abcy,abcz,abyz$ are active. If two owners agree then that block contains all five points and the last face $bcyz$ is also active. Otherwise the three owners are distinct, and the three angles occur at $abc,aby,abz$ respectively. Each of these has a pivot from $D\subset C$. If all comparisons are saturated, none of the angles can join two pencil members. The three blocks lie in the same angle component by the common boundary. A pencil has only one transversal, so three blocks in it include two members. Thus the component must be a simplex. Its boundary is precisely $abcyz$ since it is the union of the three pairwise intersections of these three owners. This forces $bcyz$ active. Every exception therefore uses an unsaturated comparison at one of the three pivots. A comparison at a given pivot uses at most nine choices for the other two points up to order, so the total exception count is $o(n^3)$.

On the other hand $|U_c|=2d|D|+o(n)$ for all but $o(n)$ points of $D$, by the row test of the constant square. The cut estimates on $D^2$ at $ab$ and on the whole space at $bc$ give
$$
    \sum_{c\in D}\sum_{y,z\in U_c}(G_{ab}(y,z)-G_{bc}(y,z))
                   =d\sum_{c\in D}|U_c|^2+o(n^3)=\Omega(n^3).
$$
The positive part was bounded by (4). This contradiction proves the local exclusion. The cut test at $bc$ may choose $U_c$ after seeing the entire link at $ab$.

## 4. Global consequence

By pencil levels §1, outside a negligible set of anchors the upper excess of $p_{K,i}$ over two tends to zero. First suppose that along a subsequence there are graphs $B$ of pairs in one fixed colour with $p_{K,i}=2+o(1)$ uniformly, the densities bounded below. Among ordered wedges $ab,ac\in B$ a positive fraction of all triples have $bc$ low in the sense of pencil levels §1, by the Ramsey bound inside the neighbourhoods of vertices of positive degree fraction. On all but $o(n^3)$ such triples, the three-axis count of pencil links §5 gives mean total $9(2d+2d+d)+o(1)=3+o(1)$ on a pair of groups. The good comparisons have at most three cells. Uniformly away from further negligible errors the number of unsaturated comparisons is therefore $o(n^2)$ per triple. The codegree and degree estimates at both high anchors and the low cut estimate at $bc$ also hold uniformly after discarding negligible fractions, by slow thresholds. Averaging over $ab$ gives one pair with a set $C$ of linearly many such pivots. This contradicts §§1–3.

What this proves directly is absence of any positive limiting atom at two. In particular for every $\epsilon>0$ there is some $\zeta>0$ such that the upper limiting density of anchors with any $p_{K,i}>2-\zeta$ is less than $\epsilon$. It does not yet justify a single $\xi$ in (1). We give the additional argument next.

Take the fixed finite list $\mathcal P$ of positive vectors allowed by [pencil levels (4)](pencil-levels.md) with all coordinates strictly below two. This includes the all-ones vector. Let
$$
          \xi=\tfrac12\min_{p\in\mathcal P}(2-\max_i p_i)>0 .
$$
For each **fixed** $\zeta>0$, restrict the initial typical anchors to those with $\max_i p_{K,i}\le 2-\zeta$. Every simultaneous limit on that restricted collection satisfies (S) because each isolated set has measure strictly greater than $1/2$. Pencil levels §§2–3 apply to this individual limit and put its vector in $\mathcal P$. By compactness the distance to $\mathcal P$ tends to zero uniformly on this restricted collection. Thus the upper limiting fraction violating (1) is at most $\epsilon$ by choosing $\zeta$ as above. The list and $\xi$ are independent of $\epsilon$, so (1) follows.

After discarding the exceptions, (S) holds for every typical limit. Pencil levels §5 now gives the four possible nonconstant profile sizes and in each case at least one residual of infinite trace norm with a gap against lower rectangular step approximation. In particular a hypothetical low-count sequence with the within-link approximation must have genuinely non-step limits on a positive proportion of anchors in the sense of that section. A bounded number of parts per link, even with no common partition between anchors, cannot work. No uniform bound on the complexity of arbitrary actual links has been established.

[DATA] [check_saturated_wedges.py](check_saturated_wedges.py) constructs both types on five blocks and reads the faces back from the blocks. It checks 720 ordered comparisons, 3,024 high-axis versus low-axis choices on saturated comparisons, all 64 choices of which positions meet positive classes, ten external simplex triangles and six external pencil triangles. The pencil triangles have exactly two saturated pivots, which explains the need for the third pivot in §3. These checks cover local assertions only. The compactness and density arguments are hand proofs.
