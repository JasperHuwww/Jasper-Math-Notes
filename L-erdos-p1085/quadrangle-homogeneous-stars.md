# Constant-sign stars and a quadratic bound on genuine crossings

This local proof removes the $K_0/R$ loss in (6) of
[the cubic argument](quadrangle-three-columns.md) for circular
arcs. It does not use a covering bound for abstract $K_{3,3}$.
The finite result is independent of the circle cutting estimates.
Its application needs only the earlier incidence inputs.
For precursors compare [Janzer, Janzer, Methuku and Tardos,
Corollary 1.8 and Lemmas 2.3 and 2.7](https://arxiv.org/pdf/2411.07188).
Their proof uses a signed square with diagonal subtraction
and a quantitative pair count in a problem on linear orders.
Here the application is a weighted crossing lower bound on
every dense restriction of the cleaned original gaps, with
the additional geometric incidence and actual rank tests.

## 1. A local sign lemma [PROOF]

Consider a multiset of strictly horizontally monotone circular
arcs from row marks to a single column mark $p$. All rows lie
strictly to the left of $p$. Horizontal coordinates of different
marks are distinct. For arcs from $a,b$ with $x_a<x_b$ the sign
$S$ is the sign of the height of the $ap$ arc at $x_b$ minus
$y_b$, with zero given sign $+1$. This is precisely the row
sign in [the strip proof](quadrangle-strip.md). Assume all arcs
are upper branches, or all are lower branches. Give arc copies
arbitrary nonnegative masses totaling $d>0$, no row carrying
more than $d/8$ at $p$.

There are two submultisets $F_p,N_p$, each of mass at least
$d/64$, such that every row in the first is farther to the left
than every row in the second and **all** comparisons between
the two have the same sign. The sets consist of whole copies.

Take the rows in increasing horizontal order until their
total first reaches $3d/8$. The overshoot is at most $d/8$.
This furnishes a far group of mass in $[3d/8,d/2]$ and a
disjoint near group of at least $d/2$ using the remaining rows.

For an arc of the far group let $c$ be its center. Compare
$c_y$ with the near mark height $y_b$. Comparing the two
weighted medians and taking the appropriate upper and lower
halves gives two subgroups of at least half the respective
masses with $c_y\ge y_b$ throughout or $c_y\le y_b$ throughout.
On an upper branch the first case already gives $S=+1$.
On a lower branch the second gives $S=-1$. The point $x_b$
is strictly internal to the far arc, so its vertical offset
from its center is nonzero.

In the other case the sign is determined by the sign of
$$
   |b-c|^2-|p-c|^2=|b-p|^2-2(b-p)\cdot(c-p).
$$
For an upper branch use the negative of that sign, and for
a lower branch the sign itself, consistently making $S=+1$
at equality. The expression is affine in the center $c$.
Hence this is a planar point-line sidedness test. Infinitesimally
shift each test line to realize the specified tie rule while
retaining all strict signs. These changes are only for selecting
the two groups. No geometric arc is modified.

**Point-line test.** This is a finite weighted planar version of
[Yao–Yao equipartition](https://arxiv.org/pdf/1011.2123#page=2).
For a qualitative homogeneous-pair result compare
[Fox, Pach and Suk, Theorem 1.1](https://arxiv.org/pdf/1502.01730#page=3).
Given two finite positive weighted lists of
points and directed lines with no point on a test line, there
is a constant-sign submatrix with at least $1/4$ of the point
mass and $1/8$ of the line mass. To see it, first take rational
weights, represent the points by equally weighted copies in
a total divisible by four and perturb the copies within the
strict sign cells. Choose a vertical bisector with exactly half
on each side and a line bisecting the points on both sides.
Here are elementary details of the second bisection. As the
slope runs from negative to positive infinity, the difference
of the midpoints of the two median intervals of $y-mx$ is
continuous and changes sign since the two clouds are strictly
separated in $x$. At a zero use the common midpoint. We may
assume no three copies collinear. At the zero neither
median interval can have length zero. Otherwise the line at
the median of one half passes through a pair there and the
midpoint of a pair in the other half. Avoid this additional
finite list of collinearities in the generic perturbation.
The two bisectors give four open quadrants of exactly equal
mass. Each test line misses at least one open quadrant.
Assign it a missed quadrant and the sign there, and use the
largest of eight classes. Include all original point copies
with the selected original indices, since the signs were
preserved. For arbitrary real weights approximate by rational
ones and pass to a constant subsequence of the finitely many
index sets. This proves the test. Applied to the centers and
near marks the retained fractions give the asserted $d/64$.
Reflection handles rows to the right of $p$ as well.

## 2. Passing from individual columns to a global strip [PROOF]

Take a bipartite graph drawn with the arcs in §1. All row arcs
lead right, and take one branch type throughout. Each copy
has a mass $h_e\in[0,1]$. Write $m_{ap}$ for the sum of these
masses on an endpoint pair. Give every vertex a factor
$0<g_x\le 1$. Put $d_p=\sum_a m_{ap}$, and call $p$ usable
when $d_p>0$ and $\max_a m_{ap}\le d_p/8$. Let
$$
 P=\sum_{p\ \mathrm{usable}} g_p d_p^2,\qquad
 B=\sum_{a\ne b:\ \sum_p m_{ap}m_{bp}>0}(g_ag_b)^{-1}.
$$
Let $X$ count ordered rectangles on four distinct vertices
with an opposite endpoint contact or a strict sign change on
an opposite pair, with weight $\prod_x g_x\prod_e h_e$.
Use $u_e=\sqrt{g_ag_p}\,h_e$ for strip edge weights, and
$E_c,E_r$ as in the strip proof evaluated on the whole graph.

For $P>0$ one has
$$
 \boxed{\quad X+(E_c+E_r)/2\ \ge\
           \frac{P^2}{(8\cdot 64^2)^2 B} .\quad} \tag{1}
$$
In particular no choice of direction on the two sides of the
same occurrence is required.

Apply §1 at every usable column and keep the columns of one
sign carrying at least half of $P$. **Color rows once globally**
red or blue with independent fair bits. At $p$ keep only the
red copies of $F_p$ and the blue copies of $N_p$. Drop all
unspecified copies. Let $\widehat m$ be the resulting pair
masses and put
$$
 V_{ab}=\sum_p g_p\widehat m_{ap}\widehat m_{bp}
 \qquad(a\text{ red},\ b\text{ blue}).
$$
Because the two groups at $p$ have disjoint row sets, the
expected sum of $V_{ab}$ is at least $P/(8\cdot64^2)$.
Fix a coloring attaining that bound. The signed strip sum
$B_{ab}$ for such a pair is exactly
$\pm\sqrt{g_ag_b}\,V_{ab}$ with the common chosen sign.
The colors are not the two horizontal tags of the old argument.
Here every row has the **same** horizontal tag.

Use (3) and §4 of the strip proof on this restricted drawing.
All non-red-blue row squares and all column squares are
nonnegative, and both orders of each red-blue pair occur.
Restoring the original nonnegative weights on the upper side
can only increase the charged sum and the errors. This yields
$$
 X+(E_c+E_r)/2\ge\sum_{a\ \mathrm{red},b\ \mathrm{blue}}
      g_ag_b V_{ab}^2\ge (\sum V_{ab})^2/B.
$$
This proves (1). The global coloring ensures that the products
whose signs are controlled exhaust the signed sums for these
row pairs. Independently recoloring a shared row at different
columns would not give this implication.

## 3. Application with original gaps [PROOF]

Write $I=nw$ and $K_0=w^3/n$ in the planar excess range.
Use the first row of [the extended scale argument](quadrangle-extended-scales.md)
with the [Ezra et al. input](https://arxiv.org/pdf/2012.04204)
at $t=1$. The lower bound there used large $t$ only to afford
deleting the matching while keeping paired occurrences.
Here use §§2–3 of that argument with
$$
 R=n^{1/3+\delta}w^{-2/3},\quad u=n^{3/20},\quad
 S=O(n/w^2),\quad V=n^\delta\sqrt{n/w^2}
$$
and sufficiently small fixed $\delta>0$. Degrees $d_x^0$
are original selected degrees, with $g_x=\min(1,w/d_x^0)$
on positive degrees and 1 otherwise. Use a sufficiently
large fixed separator constant, so the cuts cost at most
$I/100$. We can begin with the original pruned family, delete
nonmonotone gaps and the heavy pairs and make all the medium
and large carrier deletions, **including** the entire $I/2$
matching. Some fixed positive fraction of $I$ genuine
original gaps remains. If $u>V$, omit the empty medium range
and apply the matching deletion to all labels above $V$.
This only strengthens the exclusion. All uncut endpoints in the same part
satisfy the reciprocal cost bound in the four-weight note.
Every carrier through a remaining side has fewer than $u$
marks in its part.

For transparency, with $v=\log_n w$, $r=1/3-2v/3$ and
$s=1-2v$, the medium bound relative to $I$ has power at most
$$
 r+\max(s/2,s-3/20,2s-21/40)-v\le -7/180
$$
before small losses. The different-label test uses
$2r<4v-1$. The squared absolute-error tests of §6 there
are $3r+3/10<5v-1$ and
$r+\max(0,(r+v)/3)<4v-1$, with margins at least $1/30$
and $2/27$ respectively. All worst powers occur at $v=1/3$.

Now take **any subfamily** of at least $\beta I$ of the
remaining gaps, for fixed $\beta>0$. Bipartition the physical
marks to retain at least half the copies between shores.
Choose one orientation of the bipartition to ensure at least
half of those lead right from the row to the column. Retain
a most numerous branch type. These steps leave at least
$\beta I/8$ copies. Put $h_e=1$. Unusable columns have
total mass at most $8nR=o(I)$, so Cauchy with
$\sum g_p^{-1}\le 2n$ gives $P\gg_\beta Iw$.
Every two-step row pair lies in one part. Thus
$B\ll n^2/w^2$ by the reciprocal cost bound. The repeated
index error is $O(R^2 w I)=o(w^6)$, as in §4 of the
extended scale argument. Equation (1) gives $X\gg_\beta w^6$.

The total cyclic or collinear cost and all extra incidences,
including endpoint contacts and coincident supports, are
$o(w^6)$ by §§4–5 of the extended scale proof at these
parameters. Only single transverse interior crossings remain.
Rank failure costs $O(n^2K_0)=o(w^6)$ by the plane relation
estimate at $t=1$ in [the four-weight proof, §2](quadrangle-four-weights.md):
use the diagonal relation, the whole original connector lists
and supports with at least eight original marks (shorter
lists may be deleted at $O(n)$ cost). The plane bound itself
has no lower restriction on the scale. Alternatively discard
endpoint pairs of multiplicity below $c_\beta K_0$ before
applying §1, at cost $O(c_\beta I)$ by the same part bound,
and use the full completion pencils after (1). The rank
argument for each crossing then loses only $O(1/K_0)$ of
the choices up to a constant depending on $\beta$.

Consequently, in **every** such dense subfamily,
$$
 \boxed{\quad
 \sum_{\mathrm{original\ full\ rank\ crossed\ rectangles}}
        g_ag_pg_bg_q\gg_\beta w^6.\quad} \tag{2}
$$
The sum may require all four arcs of one branch type in one
horizontal orientation between the two shores. These are
genuine original consecutive gaps with the exact eight zeros
and noncyclic marks. The method is uniform over all dense
restrictions after the initial cleaning. There is no $K_0/R$
loss and no dependence on the new cutting preprint.

## 4. Relation to the upper bound

The necessity in (2) is stronger than the four-factor
consequence of the cubic moment and permits the three-column
condition as a separate simultaneous test. In particular a
proof of $o(w^6)$ on **one** dense restriction of the cleaned
gaps suffices for a contradiction. This is a new weight on
actual full-rank crossed rectangles. The result does not say
that the restriction of the original $U/W_{ab}$ weights to
such crossings has that size.
