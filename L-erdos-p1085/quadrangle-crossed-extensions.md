# Preserving a physical crossing in a noncyclic extension

**Update.** [The path charge](quadrangle-path-charge.md) proves
the stronger $\gg w^6$ bound without a multiplicity decomposition
and works in both orientations. Sections 2–5 below record
the separate cubic argument, which gives a codegree-weighted
comparison for large product mass.

Use [cyclic fans](quadrangle-cyclic-fans.md) and its notation.
This note uses the JJMT input alone. The goal here is to
retain a **prescribed actual crossing** on root copies along
with an induced extension. In the previous original-measure
lower bound the root did not have to cross. The weights here
are $g_ag_bg_pg_q$, with $g$ frozen as there.

## 1. Statement

Let $L=\max(1,\log\log n)$, $k=K_0=w^3/n$ with $k/L^3\to\infty$.
Start with any fixed positive density restriction of the prepared
original gaps in [induced extensions, §§4–5](quadrangle-induced-trees.md).
We only need its cleaning properties and the degree and part
bounds of [cyclic fans, §4](quadrangle-cyclic-fans.md).
After further pruning we obtain crossed rectangles of weight
$$
                 \boxed{\quad \gg w^6/L^3 .\quad} \tag{1}
$$
Every such physical rectangle extends, on at least one choice
of shores, to a $K_{3,2+\lfloor c k\rfloor}$ of original gaps
in the given restriction, with these four copies fixed.
All four-cycles are noncyclic and have actual rank four. Among
all the marks and supports so chosen there are no other
incidences. The crossing is a single transverse interior
intersection of a pair of opposite root arcs, with no other
contact of that pair. The constant $c>0$ may depend on the
fixed density. No eligibility or original diagonal weight
is asserted for the crossed root.

In fact the roots can be taken from disjoint classes of
endpoint pairs. Each extension uses only its own class.
Both the number of classes and the factor $L^3$ can be
reduced when the multiplicities fill fewer intervals of
the kind below.

## 2. Selecting the classes

Remove entire pairs with fewer than $\xi k$ current copies
for a sufficiently small fixed $\xi>0$. This loses
$O(nS\xi k)=O(\xi I)$ copies. The ceiling remains
$R\asymp P^{1/3}k^{-2/9}$, $P=n^{1/3}$.
Group by current multiplicity in successive intervals
$$
       [A,A^2),\qquad A=\xi k,(\xi k)^2,(\xi k)^4,\ldots .
$$
Thus the number of nonempty classes is $O(L)$. We may drop
all classes with fewer than $b I/L$ copies for a sufficiently
small fixed $b>0$. The total size remains $\gg I$.

Fix a remaining class, with $\beta I$ copies, $b/L\le\beta\le1$,
minimum multiplicity at least $A$ and maximum at most
$B=\min(R,A^2)$. Write $m$ for its symmetric multiplicities.
Let $Y$ be the four-factor weight of **all** ordered rectangles
on distinct marks in this class, including the cyclic and
uncrossed ones. For a fixed choice of row and column names
the underlying graph can be used in both roles. We prove
the contribution $\gg\beta^4 w^6$ to (1). All constants are
uniform in the retained classes.

## 3. First test using actual crossing density [PROOF]

The [constant-sign star proof](quadrangle-homogeneous-stars.md)
gives crossed full-rank weight $\ge c_0\beta^4 w^6$ in this
class. Indeed bipartition, direction and branch selection cost
constant factors. At most $8nR=o(\beta I)$ copies are lost
at unusable columns. The path lower bound is
$\gg \beta^2 Iw$ by the reciprocal weight bound and the
support denominator is $O(nS)$. The repeated-index, cyclic
and extra-incidence errors are bounded by
$$
 O(I[R^2 w\log(2n)+R^3 u^2+Rw((Rw)^{1/3}+1+R)])
          =o(w^6/L^4).
$$
These are the estimates in [adaptive lists, §3](quadrangle-adaptive-lists.md)
at round one. For the inversion count at a mark use only
supports of current copies, bounded in number by its frozen
degree. For actual rank restore completing choices from the
whole class, keeping the crossing pair fixed. All endpoint
pairs have at least $A$ copies, so at most a vanishing fraction
of completions are excluded at each fixed crossing.

Use the weighted fan test with the **original common ceiling**
$R$, even in this class. In (5) of the cyclic fan proof take
$\theta=1/10$, $J=\lceil k\rceil$, $M=k^2$,
$T=k^{-2/3}T_0$. The deficient four-factor cost is at most
$O(w^6 k^{-4/3})=o(\beta^4 w^6)$, by the excess hypothesis.
For each nondeficient vertex tuple fix independently of the
root copies a third row and $\lceil k\rceil$ extra columns
for a noncyclic extension on simple endpoint pairs.

We can bound by $O(Y/A)$ the additional cost of roots that
cannot keep their **particular** four supports in such an
extension of size $\lfloor c k\rfloor$. For a fixed tuple
take the full product of its four lists. Each extra mark is on
an old support for at most a $4/A$ fraction of these products.
Exclude choices hitting the third row or at least half the new
columns. The union bound on the row and averaging on columns
give a fraction at most $12/A$. This uses the full product
before the crossing test. For a remaining crossed full-rank
root keep any $\lfloor c k\rfloor$ of the clean columns. Choose
the other copies greedily as in [weighted fans, §3](quadrangle-weighted-fans.md).
Every new edge has $\ge\xi k$ choices, so this works with
small $c$ independent of the class.

It follows that the required lower bound holds unless
$$
                       Y\ge c_1 A\beta^4 w^6                 \tag{2}
$$
for a small absolute $c_1>0$ depending on the fixed preparation.
We have used just one orientation for the extension test.

## 4. A cubic test in the large product case [PROOF]

For all ordered column pairs $p,r$, including the diagonal, let
$$
 h_{pr}=\sum_a g_a m_{ap}m_{ar},\quad
 H_{pr}=\sqrt{g_p g_r}\,h_{pr},\quad
 Z=\sum_{p,r} H_{pr}^3.
$$
Since $\sum H_{pr}\le2\beta I w$ by the frozen degree cap,
$$
 Z\ge \frac{Y^2}{2\beta I w}
 \gg A^2\beta^7 w^7 k .                                    \tag{3}
$$
Here $Y\le\sum H_{pr}^2$. The opportunity is to spend $Bw$
per charged crossed rectangle in this cubic count. The inequality
$B\le A^2$ is the reason for the interval widths.

Equivalently, on an ordered row triple $a,b,c$ use masses
$l_p=g_p^{3/2}m_{ap}m_{bp}m_{cp}$ and total $t=\sum_p l_p$.
Then $Z$ is the sum of $g_a g_b g_c t^2$ over all row triples.
Discard repeated columns at cost at most
$O(n R^3 w^3)=O(w^7 k/k^3)$.
For repeated rows use
$O(R^2\sum H_{pr}^2)$, since each summand in $H_{pr}$ is
at most $R^2$. By Cauchy and (3) the ratio of this last
quantity to $Z$ is
$$
 O(R^2\sqrt{\beta Iw/Z})\ll R^2/(A\beta^3 w k)=o(1).
$$
Both estimates hold even at $\beta=b/L$.

On the remaining row triples ignore those with $t\le R^3 k^2$.
Their total cost is at most $O(n S^2 R^6 k^4)=O(w^7 k/k^2)$.
On each triple define conflicts of columns as in the weighted
fan proof, using any cyclic subrectangle. Put
$Q=\sum_{p,r:\,\mathrm{conflict}}l_p l_r$.
The sum of $g_a g_b g_c Q$ is at most
$3R^6\mathcal B\ll R^6 n(w/R)^3$ by the cyclic fan lemma.
Restrict to triples with $Q\le t^2/(1000\lceil k\rceil)$,
at cost $O(k n R^3 w^3)=O(w^7 k/k^2)$.
These losses are $o(Z)$ by (3), since
$A^2\beta^7 k^2\gg k^4/L^7\to\infty$.

On any remaining triple draw three columns independently with
law $l_p/t$. With probability $1-o(1)$ they are distinct, have
no conflicts and each has conflict-neighbor mass at most $t/16$.
Indeed each atom is at most $1/k^2$, and the degree and pair
failures follow from the bound on $Q$. Extend these columns
to a conflict-free list of size $2+\lfloor ck\rfloor$,
using the greedy independent-set argument of weighted fans §1
with three initial columns. Explicitly remove the three closed
neighborhoods, then the columns of neighbor mass above
$t/(16\lceil k\rceil)$, then greedily select extra columns.
The removed mass in the first two steps is below $t/2$ for
large $k$. Make the choices before sampling the physical copies.

For the initial three columns choose all nine support copies
independently uniformly on their endpoint pairs. By uniqueness
through three distinct marks the probability of any unintended
incidence with the entire extension is $O((1+ck)/A)$. On
avoiding extra incidences the chance cost of rank failure
on the initial nine four-cycles is $O(1/A)$ by fixing the
other three supports of each cycle and charging the unique
possible singular completion in the unrestricted product.
For sufficiently small $c$ a fixed positive probability of
successful choices remains. Complete the drawing greedily,
as in §3. Every initial three-column drawing obtained this
way has a crossed four-cycle by
[the parity argument](quadrangle-three-columns.md). Its
physical root extends by construction.

Let $X$ count the desired extendible physical crossed
rectangles with their four factors. Take a union bound over
the nine possible row and column pairs in the initial drawing.
For a specified pair of columns, forgetting the third column
leaves exactly $l_p l_r$ after multiplying the probability by
$t^2$. The two copies at the unused third row sum out with
the factor $h_{pr}$, after dropping its distinctness and the
remaining tests. Thus the cost per fixed physical crossed root
relative to its four factors is at most
$$
        \sqrt{g_p g_r}\,h_{pr}=H_{pr}\le B w.
$$
Consequently $B w X\gg Z$, whence
$$
       X\gg \frac{A^2}{B}\,\beta^7 k w^6\gg\beta^4 w^6
$$
since $k\beta^3\to\infty$. This proves the alternative to §3.

## 5. Summation and what is missing

The class masses add because an event has a unique class if
all four sides belong to it. We have $\sum\beta\gg1$ on
$O(L)$ classes, so $\sum\beta^4\gg L^{-3}$. This proves (1).

In particular, at every ordered pair of crossing supports
there are at most two crossing sites. Summing over those
with four-factor contribution $<\eta k^2/L^3$ each loses
$O(\eta w^6/L^3)$. It is enough for a contradiction to prove
$o(w^6/L^3)$ on one dense restriction of the prepared gaps
for the extendible crossings here. The actual choice of
which opposite pair crosses can be made deterministically
when both do. The problem of bounding the dispersed high
completion counts on the two cyclic lists persists.
