# Two simultaneous strict orders by counting repeated contacts

This is a weighted strengthening in a different direction from
[two-pole families](quadrangle-two-pole-families.md). Both fixed
poles now have the separating order. The proof uses the global
support budget before fixing either pole. The price is that
ordinary endpoints of gaps on the same recorded pole can be
shared. All sites and the full incidence checks are retained.

## 1. Statement

Use $I=nw,\ k=w^3/n,\ X=n^{1/9}k^{-11/9}\gg1$,
$w=X^3 k^4,\ n=X^9k^{11},\ R\asymp Xk,\ \lambda=w^2 k$.
Use original certified records from
[projected pairs](quadrangle-projected-pairs.md), designating
their two intersecting opposite supports. The site $z$ is the
one used by the locator and $z'$ the other. The ordinary marks
are endpoints of their two physical gaps. We call the two
other supporting circles the connectors. Only the original
weight $Q=U\gamma_p\gamma_q/W_{ab}$ is used.

There is a prepared ambient family with total weight $\gg w^6$.
Test any subfamily of weight $T=n^2 d$ with $1\le d\ll k^2$.
Put
$$
                 H_* = X^{1/4} k^{1/2} d^{5/2}.
$$
There are two distinct fixed poles $P_1,P_2$ and $\gg H_*$
different common opposite supports $K_i$. Each $(P_j,K_i)$
has a record of the tested subfamily, with these properties:

* On **each** $P_j$ there is an interval containing every
  first site and no partner site. All $K_i$ cut that interval
  transversely in one common direction. In particular every
  $K_i$ strictly separates all earlier from all later first
  sites in that order. The orders on the two poles need not
  be the same.
* All four sites per $i$ are distinct throughout. On the fixed
  and common opposite supports the full incidence relation with
  all ordinary marks and sites is exactly the prescribed one.
  A site is on its two prescribed circles. An ordinary mark
  belongs to only one of these poles. Multiple records can use
  the same mark on the same pole. The anchor gaps on $P_j$
  need not contain their first sites if that side was located
  by projection.
* On $\gg\min(k,H_*)$ indices one may restore **all** connectors
  jointly and distinctly with no unintended incidences. These
  records, with the same four marks and both opposite copies,
  belong to the ambient family and meet its original rank and
  eligibility tests. Only the connector choices may change.
  If testing the ambient family itself this distinction disappears.

One can also keep any monotone comparison of the two first-site
orders obtained by Erdős–Szekeres on the first selection, retaining
$\gg\min(k,\sqrt{H_*})$ after restoration. At $T\gg w^6$
even this last bound is $\gg k$. By a finite split on each fixed
pole the role containing the actual first site is common to the
records selected as left incidences, or all left incidences have
the other role. Actual crossings are allowed.

In particular absence of the first two conclusions for size $r$
bounds the tested weight by
$$
       Q_0\ll n^2\max\{1,(r/(X^{1/4} k^{1/2}))^{2/5}\}.        \tag{1}
$$
This holds also for the restored ambient test with
$r\le c k$ for sufficiently small absolute $c>0$.
Taking $r$ at most a small multiple of
$\min(k,X^{1/4} k^{1/2} L^{15})$ gives the target $O(n^2L^6)$
on that restricted problem. A simultaneous separating order
is no longer an open alternative at this size. No impossibility
of such families is asserted.

## 2. Preparation and availability of connectors [PROOF]

Use [signed poles §2](quadrangle-signed-poles.md). We may
sharpen the maximum full degree of every ordinary mark and
site to
$$
                  H=C_H X^{7/2}k^4=C_H n^{2/3} w^{-5/6}.
$$
For marks remove incident gaps before selection. The loss is
$O(n\log n+n^2/H^2+n^{9/5}/H^{6/5})$, an arbitrarily small
fixed fraction of $I$ for large fixed $C_H$. This uses the
full rich-point inequality there. For sites use the same
extreme-site removal as there. The additional range from $H$
to $n^{3/4}$ costs at most
$$
 O(R^2(n^{7/4}+n^2/H+n^{9/5}/H^{1/5}))=o(w^6).
$$
Indeed $w^6/R^2\asymp X^{16}k^{22}$ and the three powers
inside parentheses are at most $X^{63/4}k^{77/4}$,
$O(X^{29/2}k^{18})$ and $O(X^{31/2}k^{19})$. Both sites
are unmarked and avoid the connectors of their own record.

In this ambient family iteratively erase a fiber if it has
at most $\eta k$ choices at either connector after fixing the
other three physical copies, marks and bounded designation data.
A fiber is charged once. In the full original product on that
active ordered tuple the missing list has $\gg k$ choices at
the original frozen weight. Summing over the other three
positions costs $O(\eta UIw)$ by the full product bound, also
after earlier deletions. Choose $\eta$ small so $\gg w^6$
survives. Freeze this family for restoring connectors. Later
orders, blocks and sampling need only the two designated copies
and marks.

## 3. The matrix of blocks [PROOF]

Divide weights by $A=C R^2$ so that the mass per unordered pole
pair is at most one by the locator. The initial divided total
is $M=T/A\asymp X^{16}k^{20}d$. In these units the cap per
specified physical gap is
$$
                   G=O(\lambda/A)=O(X^4 k^7).
$$
Take $G$ at this scale with a sufficiently large constant.
In particular $H=O(G)$.

Put mass at the actual first sites at each end of every edge,
keeping these measures fixed. With a sufficiently small fixed
$\delta>0$ set
$$
            D=\delta M^2/n^3\asymp X^5 k^7 d^2 .
$$
By [signed poles §3](quadrangle-signed-poles.md), records on
which some closed joining arc between $z,z'$ at **each** end
has divided first-site mass at most $D$ cost
$O(n^{3/2}\sqrt D)$ divided mass. This is less than $M/4$.
Here $D\gg1$ and the site atoms are $O(H)=o(D)$.
Assign every remaining edge to a long end as its left pole.
Keep a common choice of left role and passage direction and
bipartition the physical supports into disjoint left and right
shores retaining $\gg M$ by random coloring.

On each left pole partition first sites in cyclic order into
blocks of divided mass at most $D$ by maximal prefixes in the
original measure. There are in total
$$
           b\ll n+M/D\ll n^3/M
$$
blocks, since $M=O(n^2)$ and only one block per pole can be
small. Each retained left incidence has its partner outside
its block. Thicken each block span slightly to avoid partner
sites while retaining all the designated first sites there.
This is possible since every assigned record in that block
is long there. A row is a left block, and a column a right
pole. A matrix entry $F_{uK}$ is the sum of the divided
weights of the retained records at that pair. Each entry
is $\le1$. Even summed over all blocks of one physical pole
against a given column it is $\le1$. Each row sum is $\le D$.

For clarity, at $d\asymp k^2$ the Cauchy scale per pair of
blocks for common-column mass is $M^2/(n b^2)$ with
$b\asymp n X^2$ at the worst scale, namely $n/X^8$.
The earlier heuristic $n/X^6$ missed one refinement factor.
We will not divide the one-gap cap by this average.

## 4. A square with two exceptional matrices [PROOF]

Write $C=F F^{\mathsf T}$ on the left blocks and $C'=F^{\mathsf T}F$
on the right poles. The total weighted count of ordered four-cycles,
with repetitions and choices of an individual record at every corner,
is
$$
 \mathcal E=\sum C_{uv}^2=\sum (C'_{KL})^2
       \gg \frac{M^4}{b^2 n^2}
       \gg \frac{M^6}{n^8}
       \asymp X^{24}k^{32}d^6.                               \tag{2}
$$
Use Cauchy first on the column sums, then on the $b^2$ entries.

We describe the local conflicts **before** restoring connectors.
At a shared right pole $K$, let two records have distinct left
poles $P,Q$. A conflict is a recorded point on the edge $P,K$
also lying on $Q$, or the reverse. Include both sites of each
record. At a shared left block on $P$, define conflicts symmetrically
between records with different right poles $K,L$. Repeating an
ordinary mark of the common pole is allowed. An ordinary mark on
the common pole cannot lie on the other incident pole: that would
be one of its two intersections, which are unmarked. This last
restriction is why the site cleanup matters.

Let $B_{uv}$ be the product weight of conflicting wedges at a
right column, summed over all columns for the indicated left
blocks with different physical poles. Set it to zero otherwise.
Let $B'_{KL}$ be the analogous matrix of conflicting wedges at
a left block for distinct right poles. For **both** matrices,
$$
          \sum B\ll M H,\qquad \max B\ll G.                   \tag{3}
$$
To prove the first bound fix a record and one of its six
points. There are at most $H$ other incident supports through
the point and price at most one per support pair. Include the
reverse order too. For the second bound fix the two noncommon
poles. A violating point must be one of their at most two
intersections. If it is an ordinary mark, it must belong to
the first noncommon pole by the unmarked observation. There
are at most two anchor gaps on that pole with this endpoint.
Sum their entire prices, paying at most one for the opposite
leg of the wedge at the shared pole. This costs $O(G)$.
If it is a site, the common support passes through that fixed
point, giving at most $H$ choices. For $B'$ sum **all** left
blocks of each such support using the physical pair cap.
This proves (3) without assuming an upper bound on the number
of other support pairs whose anchors are in a specified block.

A four-cycle with a conflict on one indicated side costs
$\sum B C$ or $\sum B'C'$. By Cauchy and (3) each is
$O(\sqrt{M H G\,\mathcal E})$. In relative units this is
$$
         O\left(\sqrt{M H G/\mathcal E}\right)
              = O(X^{-1/4}k^{-1/2}d^{-5/2})=O(1/H_*).         \tag{4}
$$
The use of the actual four-cycle square on the other factor,
rather than a maximum completion count, is essential.

The contribution with the same left pole (including different
blocks) is at most $D M$: the entries there are at most $D$,
and their sum is at most $M$ by the physical pair bound.
For a repeated right pole the contribution is
$\sum_K(\sum_u F_{uK}^2)^2\le\sum_K(\sum_u F_{uK})^2
=\sum_{uv} C_{uv}\le b\sqrt{\mathcal E}$.
After division by (2) these costs are respectively
$O(X^{-3}k^{-5}d^{-3})$ and $O(X^{-1}k^{-3}d^{-4})$,
both $O(1/H_*)$.

## 5. Obtaining common opposite supports [PROOF]

Choose an ordered pair of blocks $u,v$ with law $C_{uv}^2/\mathcal E$.
Conditional on them, draw two independent wedges with law
proportional to the product weights on their two legs.
This realizes the entire four-cycle law. By (4) and the repeated
bounds, some pair of positive mass with distinct left poles has
conditional failure probability $O(1/H_*)$. Fix it. Remove
internally conflicting wedges and condition on the rest, losing
$O(1/H_*)$ probability. For two remaining draws the failure
probability is still $O(1/H_*)$.

Any unintended incidence in two wedges is detected. For a point
from the first row and first column, its possible extra pole is
the second row or the second column. These tests are made at its
column and its row respectively. Two coincident sites would give
such an incidence, including coincidences across diagonally
opposite records. Sites never equal marks. Equal marks off their
common pole would give an extra incidence as well. This argument
applies to all pairs of wedges. Draw a sufficiently small constant
times $H_*$ independent wedges and remove one per failure in
an outcome with fewer than half as many failures as draws.
This leaves the claimed family with both strict orders.

To restore connectors, restrict to at most $c_1 k$ indices.
At each record fix its opposite copies and the four ordinary
marks. Starting with a representative, replace the first
connector, then the second, within the ambient fibers of §2.
Forbid all poles, all previously finalized connectors, and all
unprescribed ordinary marks and sites of the retained union.
Each forbidden point distinct from the assigned endpoints
excludes at most one pencil member. Shared endpoints are tested
as single geometric points. The number of exclusions is $O(c_1 k)$
plus a constant, below $\eta k$ for $c_1$ small. The current record
always belongs to the ambient family, so both replacements are
available and rank and all original tests persist. No condition
refers to a future connector before it is fixed. This proves §1.
