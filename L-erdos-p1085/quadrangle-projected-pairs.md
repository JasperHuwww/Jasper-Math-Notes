# Locating both opposite gaps by one circle intersection

This is a reduction for the original frozen weight. The new selection
removes **all pairs of disjoint opposite supports from the required
upper-bound problem** in the following sense. In every surviving root
one can designate an opposite pair which intersects transversely.
Either its two physical gaps meet, or a full supporting circle crosses
the other physical gap, and **the projection of one endpoint locates
the missing gap**. Thus a fixed pair of supports gives only boundedly
many possible pairs of designated gaps even without any actual
gap-gap meeting. No upper estimate on the mass of discarded roots
is claimed.

## 1. Statement [PROOF below]

Use the original setup of [rank-four quadrangles](rank-four-quadrangles.md),
choosing the fixed constant $\epsilon$ in $U=\epsilon wk$ sufficiently
small at the outset. Write $I=nw,\ k=w^3/n,\ X=n^{1/9}k^{-11/9}$,
$R_*=\lceil n^{1/8}\rceil$. Keep the original good marks, eligibility,
multiplicities, $\gamma$ and $W_{ab}$, including all their contributions
from positions later deleted. One may discard another sufficiently
small constant fraction of $I$ physical gaps. In particular use the
[log-free tail](quadrangle-induced-trees.md) to have current
multiplicities at most $R=O(Xk)$.

In the excess regime there is a family of original certified roots of
weight $\gg w^6$ with both paths eligible. After one rigid coordinate
choice all its gaps are lower graphs of slope at most one in absolute
value and angle at most $1/100$. Some one of the following two tests
holds throughout. We use $a,C,p,D,b,G,q,E,a$ for the cycle, ordering
the two intermediates by $x_p<x_q$. Strict inside and outside refer
to the **full disks**.

* **Inside.** $x_a<x_p<x_q<x_b$. At $p$, $a$ is inside $D$ and
  $b$ inside $C$. At $q$, $a$ is inside $G$ and $b$ inside $E$.
  Both switched paths are strictly convex.
* **Outside.** $x_a<x_b<x_p<x_q$. At $p$, $a$ is outside $D$ and
  $b$ outside $C$. At $q$, $a$ is outside $G$ and $b$ outside $E$.

A designated ordered pair of opposite circles $(J,K)$ has two
transverse intersections. Write $e,f$ for their designated gaps.
We have either

1. an intersection in the open interiors of **both** $e,f$, or
2. an intersection in the open interior of $e$ and an endpoint
   $v$ of $e$ with $x_v$ strictly inside the horizontal projection
   of $f$. In this case $v$ can always be taken to be a weighted
   intermediate. In the absence of an actual opposite gap meeting,
   it is outside $K$ for the inside test and inside $K$ for the
   outside test.

The two tests may overlap. The counting conclusion only uses the
open intersection and projection in (2). The projection is in the
single chosen frame. Replacing the cyclic lists by compressed lists
is unnecessary.

## 2. Local switching [PROOF]

At good $p$ use paired occurrences as in
[convex paths §1](quadrangle-convex-paths.md), requiring both original
adjacent gaps to survive, now also with angle $\le1/100$. This last
restriction costs $O(n)$ positions. Divide the inward unit normals
at $p$ into eight fixed sectors of width $\pi/4$. For each sector
choose a frame with its middle direction vertical up. A small generic
rotation avoids coincident abscissae simultaneously in the finitely
many frames. The two gaps give a left and a right lower graph in
the frame, with slopes of absolute value $\le1$.

Consider two such occurrences on distinct circles $i,j$, ordered
by strictly increasing derivative at $p$. Their left and right
neighbors are $L_i,R_i,L_j,R_j$. In a small deleted neighborhood
of $p$, the left arm of $i$ and right arm of $j$ are inside the other
disk. The other two arms are outside. We ignore ties and contacts
at any neighboring mark. Ignore also the case where the second
intersection belongs to the two incident gaps on **both** circles,
one gap on each. The costs are given in §3.

Each one of the four signs persists to the corresponding neighbor
unless the second intersection lies on that arm. At most one arm
changes. Use the following rule.

| Arm that changes | Selected endpoints | Result |
|---|---|---|
| none, left of $j$, or right of $i$ | $L_i,R_j$ | both inside |
| left of $i$ | $L_i,L_j$ | both outside |
| right of $j$ | $R_i,R_j$ | both outside |

In the last row reflect the horizontal coordinate, so both endpoints
are on the left. Order outside endpoints by abscissa. Keep the
original sector and rule as a bounded class label. In the first row
the jump is upwards and the incoming and outgoing arcs are strictly
convex. This table uses the **two adjacent positions** on each
circle at $p$. A matching that has already removed one of the two
positions at nearly every incidence would not suffice.

## 3. Keeping eligibility and original weight [PROOF]

Here are details because the outside test uses two same-side
neighbors, where the mixed-endpoint triangle-free argument alone
does not apply. If $N_{ps}$ is the number of paired occurrences
in sector $s$, then $\sum_{p,s} N_{ps}\gg I$ on good vertices by
[convex paths §1](quadrangle-convex-paths.md), also after a sufficiently
small additional loss. Since $\sum_{p\ {\rm good}}1/\gamma_p\le3n$,
$$
       \sum_{p,s}\gamma_p N_{ps}^2\gg Iw.                     \tag{1}
$$

The following losses in the weighted pair count are $o(Iw)$.

* Slope ties cost $O(\sum_p\gamma_p D_p^2/K_0)$ by the original
  multiplicity floor $K_0=\lceil\alpha k\rceil$ and the distinct
  neighbors in a tangent group. At a fixed occurrence each of its
  two neighbors lies on at most $R_*$ other circles **as an adjacent
  neighbor**. For a contact anywhere on another paired circle, use
  instead the following count. Invert at $p$. The original neighbor
  points have weights $\le R_*$ totaling at most $D_p$, and the
  $\le D_p$ paired supporting lines are distinct. Their weighted
  incidence count is $O(R_*^{1/3}D_p^{4/3}+D_p+R_*D_p)=o(D_p^2)$
  uniformly for good $p$, by the same weighted line estimate as in
  the original proof. This includes coincident neighbors.
* The ignored double-gap contacts have weight $O(n^{3/2}\sqrt w)$
  in this **path** count. Apply [near lenses §1](quadrangle-near-lenses.md)
  to the two circles with one incident position each, $B=1$.
  Each pole pair has bounded weight since there are at most two
  possible $p$. Each gap costs $O(w)$ since $\gamma_p D_p\le w$.
  The bound is $O(Iw/\sqrt k)$. In fact one can insist that the
  partner is farther than $c k$ positions on at least one circle,
  at cost $O(\sqrt c\,Iw)$, if $c>0$ is sufficiently small.

For a fixed small $\eta>0$ consider the inverted lines with at
least $\eta U/R_*^2$ points in the original punctured two-step
ball of $p$. As in [convex paths §1](quadrangle-convex-paths.md),
for any fixed $\xi>0$ these lines split into $O_\xi(1)$ heavy
lines and lines of summed squared neighbor weights at most
$\xi D_p^2$. The latter exclude at most $O(\xi Iw)$ weighted pairs,
since there are four arm choices. Delete individual occurrences
whose inverted supporting line is heavy or either inverted neighbor
lies on two distinct heavy lines. There are $O_\xi(1+R_*)=o(D_p)$
such occurrences at $p$. Each remaining arm has at most one heavy
label, and the two labels of an occurrence, if both present, differ.

At each $p$ color heavy lines independently red or blue with equal
probability. Keep an occurrence if its labeled left arm is red and
its labeled right arm blue, imposing no test on unlabeled arms.
Further order each heavy line arbitrarily in one of its two linear
directions. At a labeled neighbor its own inverted supporting line
cuts the heavy line there. On one open side along the heavy line
points are outside the original disk, on the other inside. This is
the affine disk test after inversion at a boundary point. For each
of the two arm roles independently prescribe a fair choice of which
direction on the heavy line leads outside. Keep only occurrences
whose labeled arms agree with these prescriptions. A single
occurrence survives with probability at least $1/16$. By Jensen
the expected sum in (1) for retained occurrences is at least
$1/256$ of the preceding sum. The linear diagonal term is $O(I)$.

No mixed pair $L_i,R_j$ remaining can be on a common heavy line.
For an outside pair on the same side, the two distinct images on
a common heavy line would each have to be in the **outside**
direction from the other. The prescribed directions agree, which
is impossible. Thus every selected path after the stated losses
passes the strengthened line test. This argument bounds the
nonheavy and other pair losses absolutely, without conditioning
their estimates on random retention. Choose $\xi$ small enough.

The path total with weights $\gamma_p$ is now $\ge c_0 Iw$ with
an absolute $c_0>0$ independent of fixed $\epsilon,\eta$. The
original support bound discards at most $C_0\epsilon Iw$ on
$W_{ab}<U$. Fix $\epsilon$ small enough for this step **when
defining the original weights**. On each remaining diagonal and
bounded class let $Z$ be the selected path sum. Each labeled
ordered path determines the two paired occurrences up to bounded
multiplicity. By Cauchy and $\sum W_{ab}\le2Iw$,
$$
                \sum_{a,b,{\rm class}} U Z^2/W_{ab}\gg UIw.
$$
For each first path, at most $1+\eta U/R_*^2$ intermediate marks
of the second path give repeats or a generalized circle, hence an
absolute normalized loss $O((\eta+R_*^2/U)UIw)$. Take $\eta$
sufficiently small compared with the lower constant. Extra
incidences and rank failures cost $o(UIw)$ by comparison with the
entire noncyclic original product as in
[rank-four quadrangles §4](rank-four-quadrangles.md). No independence
of the selected copies is used. Retain one class, order $p,q$ and
use its frame. These operations cost at most a constant factor.

## 4. Locating the designated gaps [PROOF]

Write $f_J$ for the lower graph of a used gap on $J$. Contacts
at other marks are excluded. For either test, an actual opposite
gap meeting gives case 1 if transverse. The proof below also
works under a tangential meeting with no crossing. In every use
of a **change of sign** there is a transverse intersection, since
two different circles cannot change sides at a tangency.

**Inside.** Compare $f_D,f_E$ on $[x_p,x_q]$. Different signs
of $f_D-f_E$ at the two ends give case 1. If both are positive,
$q$ is below $D$ while $a$ is inside $D$. Thus the open $aq$ on
$E$ crosses the full $D$. The endpoint $q$ projects strictly
inside $pb$. In fact the crossing is in $(x_a,x_p)$ since $E$
is below $p$ at $x_p$. If both are negative, $p$ is below $E$
while $b$ is inside $E$. Use $pb$ crossing the full $E$ and
the endpoint $p$ projecting inside $aq$. This crossing lies in
$(x_q,x_b)$. These choices give case 2 with $v$ outside $K$.

**Outside.** Use only $C,G$. We have $f_C(x_b)>y_b$. Indeed
$|f_C(x_b)-y_b|\le 2(x_p-x_b)$ by the slope bounds on $C,D$.
This is at most $2r_C/100$ since $x_p-x_b<x_p-x_a$. The vertical
thickness of the disk at a used point of slope in $[-1,1]$
is at least $\sqrt2 r_C$, so $b$ being exterior forces the stated
sign. If $y_p<f_G(x_p)$ we have a sign change between $b,p$ and
case 1. Otherwise $p$ is strictly inside $G$, since
$$
      0<y_p-f_G(x_p)\le2(x_p-x_b)\le2r_G/100
$$
by $x_p-x_b<x_q-x_b$ and the slope bounds on $D,G$. As $a$ is
outside $G$, the open $ap$ crosses the full $G$, and $p$ projects
strictly inside $bq$. In fact the crossing is before $x_b$ since
$f_C(x_b)$ also lies strictly between the two branches of $G$
there, by the same height bound. This proves case 2.

Thus in all nonmeeting cases there is a crossing on the **flank**
of the first gap, outside the projection of the second, and the
two gaps have strictly interleaving abscissae. The first gap has
one endpoint strictly inside the second disk, the other outside.
In the inside case this is also apparent from the two fixed signs
at $a,b$. The outside argument uses the order $p<q$ essentially
to bound the height error relative to the radius of $G$.

## 5. Upper bounds and an exact residual sum [PROOF]

A fixed ordered $(J,K)$ determines at most two sites, each
giving at most one open gap of $J$. In case 1 it also gives
at most one open gap of $K$. In case 2 either endpoint of the
first gap determines at most one used lower gap of $K$ whose
projection contains it in its interior. Indeed the horizontal
projection is injective on the lower semicircle. This bounds
the number of designated pairs of physical gaps by **six**
per ordered support pair. No list-length factor occurs.

For each such pair order its endpoints in the boundedly many
ways consistent with the cycle. Denote the two missing endpoint
pairs by $uv,st$, and their current multiplicities after deletions
by $m_{uv},m_{st}$. Define on an active tuple
$$
        B_*=\frac{U\gamma_p\gamma_q}{W_{ab}}\,m_{uv}m_{st}.    \tag{2}
$$
This bounds the total price of the connectors with the assigned
opposite copies. Consequently
$$
 \begin{split}
 Q_0(B_*\le H_0)&\ll n^2 H_0,\\
 Q_0(\text{both sites within }B\text{ positions on both poles})
   &\ll n^2\sqrt{B/X}.                                     \tag{3}
 \end{split}
$$
The second line is [near lenses §2](quadrangle-near-lenses.md)
with **constant** $J$ in its notation, since this is now proved
even for the nonmeeting test. Use the original lists with no
change of indices. More precisely, if also $B_*\le H_0$, the
second line improves to $O(n^{3/2}\sqrt{B H_0 wU})$ from the
original gap load $O(wU)$ and constant pair multiplicity.

In particular $H_0=L^6$ or $B=XL^{12}$ suffices for the
target on the corresponding part, with $L=\max(1,\log\log n)$.
A positive fraction of the selected original mass must satisfy
**simultaneously** $B_*\gg k^2$ and some second-site or first-site
distance $\gg Xk^4$ on at least one pole. Choose small constants
in both restrictions and subtract (3) from the lower bound.
This leaves the following sufficient upper-bound problem. Enumerate
only the bounded list from the two actual intersections of an
ordered pair, in the chosen frame. Sum (2) over active, properly
ordered tuples passing the two disk tests where applicable, the
completion floor and the far condition. An $O(n^2 L^6)$ estimate
even after relaxing the remaining connector tests would suffice.
Alternatively bound the actual certified weight there. The latter
is weaker and still sufficient. Neither estimate is proved here.
