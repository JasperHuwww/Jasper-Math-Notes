# What the cyclic order on a fixed pair of circles can realize

Local test of [the adjacent-product formula](quadrangle-orders.md) and
[the crossing criterion](quadrangle-sectors.md). This is a construction
in real geometry. The large ambient parameters specified below are
**external to the construction**. Section 4 records the global conditions
it does not realize.

## 1. Statement [PROOF]

Take an integer $k\to\infty$ and put

$$
 s=k^3,\quad N=s^3 k^2,\quad w_*=sk,\quad
 K_*=\lceil\alpha w_*^3/N\rceil,\quad R_*=\lceil N^{1/8}\rceil,
 \quad U_*=\epsilon w_*^4/N=\epsilon s k^2 ,
$$

with fixed $0<\alpha,\epsilon<1$. For any $s$ by $s$ zero-one
matrix $H$ one can arrange two concentric circles $C,C'$ with
marked points $x_i,y_j$ in increasing circular order and additional
circles with selected short gaps so that

* $\mu_{x_i y_j}=kH_{ij}$ and every consecutive pair in either linear
  list has multiplicity $k$, including the gap on its fixed circle.
  The two closing gaps are omitted. Every positive retained
  multiplicity in the construction equals $k\in[K_*,R_*]$.
* For $i,j<s$ let $a=x_i,p=x_{i+1},b=y_j,q=y_{j+1}$. Whenever
  $H_{i+1,j}=H_{i,j+1}=1$, **all** $k^2$ choices for the connecting
  gaps on $D,E$ meet in their interiors, one intersection per pair.
  Each resulting quadrangle has exactly the cyclic incidences and
  actual slack rank four.
* With the above external scales, every such first path is eligible
  in the sense of [§§2–3 of the lower bound](rank-four-quadrangles.md).
  There are $\ge40s$ intermediates for each diagonal, and
  $20s k^2\le W_{ab}\le42s k^2$. The weight
  $U_*\gamma_p\gamma_q/W_{ab}$ is bounded below by
  $\epsilon/42^3$ independently of $k$ and $H$.

For example $H$ all ones gives $\Omega_\epsilon(s^2 k^2)$
weight on just this fixed pair in this orientation. The number of
matrix cells is $\Theta(s^2)$. Even restricting the connectors to
interior crossings and the fixed circles to disjoint ones gives
no per-cell saving in the factor $k^2$ in this local test.

## 2. Geometry

Take $C,C'$ centered at zero with radii $1,2$. On their right-hand
sides choose the $x_i$ with increasing arguments in $(0,\zeta)$
and $y_j$ with increasing arguments in $(2\zeta,3\zeta)$ for
$0<\zeta<1/(10^5 sk)$. These subarcs are strictly convex graphs
in the vertical coordinate. A pair of chords, one on each, cannot
be parallel because their directions modulo $\pi$ are $\pi/2$
plus the respective mean arguments. Consequently every pair of
points from each list gives four independent point lifts. Indeed
collinearity is impossible, and a common circle would have its
center on both perpendicular bisectors through zero, hence be
concentric with both circles, which is impossible.

For every required pair $p,b$ or $a,q$ place $k$ distinct circles
through its endpoints whose short arcs are sufficiently close in
position and tangent to the segments. For each consecutive fixed
gap do the same with $k-1$ additional copies. This is possible
by taking centers far out on perpendicular bisectors. Make each
new arc turn less than $1/(sk)$. Choose the parameters in open
intervals with the following simultaneous properties.

1. For the indicated opposite orders on the two lists the connector
   segments cross transversely in their interiors. For example
   $x_i,x_{i+1},y_{j+1},y_j$ in that order form a strictly convex
   quadrilateral. Its two nearly vertical sides have horizontal
   displacement at most $4\zeta$ times their vertical displacement.
   The segments between the two circles are nearly horizontal with
   horizontal displacement at least $1/2$ and vertical displacement
   at most $6\zeta$. These inequalities give strict turns of the same
   sign at all four vertices. There are finitely many such crossings,
   so take the arcs close enough to preserve them. For each pair
   the graphs over the horizontal coordinate can be chosen with
   derivative difference of constant nonzero sign on their common
   domain, giving uniqueness. In the reverse order, with endpoints
   matched instead of reversed, the segments are disjoint and can
   likewise be kept disjoint.
2. No additional pair circle contains any other original point. For
   each third point at most one parameter is forbidden. Choose the
   circles successively. Whenever the last connector for a given
   quadrangle is being chosen exclude the at most one parameter
   causing rank loss, by the coordinate two-plane argument in
   [§4 of the lower bound](rank-four-quadrangles.md). This applies
   to either connector by cyclic relabeling. There are finitely
   many exclusions at every step.

On each added pair circle mark a third private point off the short
arc, retaining only the intended short gap. The next step ensures
that these extra marks cost little **at each original point**.

## 3. Adding many common intermediates with controlled degrees

Choose $g=20s/k$ groups, each consisting of $k$ points $u$ very close
to $(-1,0)$ and $k$ points $v$ very close to $(3,0)$, using open
disks of radii less than $\zeta$ and distinct points. For each of
the $2s$ original points $x$ and each pair $u,v$ in the same group,
mark exactly the triple $u,x,v$ on its circumcircle, retaining the
gaps $u,x$ and $x,v$. Indeed the angle at $x$ is $\pi-O(\zeta)$
since the horizontal distances from $x$ to either outer point are
at least $1/2$ and the vertical differences are at most $7\zeta$.
The arc from $u$ to $v$ through $x$ turns at most $56\zeta$.
All the retained gaps therefore turn less than $1/(sk)$.
Choose the auxiliary points generically, avoiding collinear triples
used here, any coincidence between these circles, and auxiliary
points on any of the circles through three original points. These
are finitely many proper incidence conditions. For instance, any
four points with at least one free point can be kept off a common
circle by choosing the last free point outside the circle through
the other three. One can choose the private marks after these
choices to avoid coincidences of marked points.

Every link from an original vertex to an auxiliary vertex now has
multiplicity $k$ by the choice of its partner in that group. The
auxiliary vertices have retained degree $2sk$, so $\gamma=1/2$.
An original vertex has degree between $40sk$ and $42sk$, and its
original cyclic degree before deleting unwanted gaps exceeds the
retained degree by at most $(s+2)k+2$. Thus

$$
 D_p\ge w_*/2,\qquad D_p^0\le1.1D_p,\qquad
 b_p\le42s\le 2D_p N/w_*^3.
$$

Here $b_p$ counts distinct other vertices in its two-step ball,
and private points are isolated after the deletions. The degree
comparison for $D_p^0$ uses both incident gaps on every auxiliary
circle at $p$. For each indicated triple $a,p,b$ its generalized
circle contains at most two points of each original list and no
auxiliary vertex. After inversion at $p$ its line is therefore
below the rich-line threshold $U_* /(4R_*^2)\to\infty$.
All $40s$ auxiliary vertices serve as common intermediates for
$a,b$, giving the lower bound on $W_{ab}$. There are at most $42s$
active vertices altogether, giving its upper bound. This proves
the claims including the stated lower bound on each weight.

## 4. What fails globally

The construction uses $\Theta(s^2 k)$ circles and $\Theta(s^2 k)$
marked incidences, far below $Nw_*$. Most circles have only three
marks. Many unwanted gap deletions are necessary at auxiliary and
private vertices. For the actual global value $I/n$ the weights
would be different. The construction is **not** a counterexample to
the global upper bound or a realization of an excess sequence.

It tests a proof that tries to bound a fixed pair using only the two
cyclic lists, short turn, their connector multiplicities, crossing
orders, local eligibility, ranks and the displayed local weights.
Any improvement must use further information, for example the need
to reuse the connectors many times as ordinary long lists in the
global arrangement.
