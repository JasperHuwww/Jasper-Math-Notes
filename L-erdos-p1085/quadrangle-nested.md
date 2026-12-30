# The triangle-containment case and a test on two consecutive gaps

Local continuation of [the convex selection](quadrangle-convex-paths.md).
Keep the selected convex paths and the notation of §§5–10 there.
All gaps, including the unused companions below, refer to **original**
cyclic positions. The original weights and eligibility are unchanged.

## 1. Separation by the inner vertex [PROOF]

Write $z$ for the inner intermediate and $v$ for the outer one.
Thus $z$ lies in the closed triangle $avb$, and both intermediates
are strictly below $ab$. At $z$ use a closed interval $J_z$ of
slopes strictly inside the jump, for example $[l_z,r_z]$ from §8.
For $t\in J_z$ let $T_t(x)=z_y+t(x-x_z)$. Then
$$
 a_y>T_t(x_a),\qquad b_y>T_t(x_b),\qquad v_y<T_t(x_v).
$$
The first two inequalities follow from the strict jump and
convexity of the two arcs at $z$. For the last, express $z$ as a
convex combination of $a,v,b$ and apply the affine height above
$T_t$. The coefficient of $v$ is positive since $z$ is strictly
below $ab$, and at least one other coefficient is positive since
$z\ne v$. The result holds on the boundary of the triangle too.
Each line therefore meets the two actual gaps $av,vb$ in their
interiors.

On the supporting circle $G$ of $av$ let $y_G$ be the other
original neighbor of $v$. Define $y_H$ on the supporting circle
$H$ of $vb$ in the same way. From the paired selection at $v$
these companions are to the right and left of $v$, respectively,
and both companion gaps were retained in the original multigraph.
They need not survive subsequent deletions.

## 2. A fixed-point count [PROOF]

For either outer circle $G$ define
$$
 J_{z,G}=\{t\in J_z:(y_G)_y>T_t(x_{y_G})\}.
$$
Use the analogous definition on $H$. For each of these intervals
take the union of complete lines of those slopes through $z$,
including the corresponding directions at infinity. Denote the
union of the two resulting sets by $V$. If $u\in V$ there is an
outer circle such that a line through $u$ cuts **both** of its
original gaps at $v$ in their interiors. This follows by the sign
change on each gap. Directions at infinity specify the corresponding
parallel line through $z$.

For a fixed circle and fixed test $u$ there are at most six such
middle marks $v$. Indeed color the cyclic marks properly with
at most three colors. The arcs consisting of the two gaps at each
middle mark of one color have disjoint interiors. For $u$ inside
the disk, the two cuts put $u$ in the open circular segment of
the corresponding two-gap arc. These open segments are disjoint
within one color, since any other arc is on the other side of
the chord. A test on the circle must be one of the cuts. For $u$
outside the disk one of the two tangents from $u$ touches the
open two-gap arc, by the polar-angle argument in §8 of the convex
note. For a direction at infinity use a parallel tangent. Thus
each color costs at most two marks. This proof includes the
possibility that a two-gap arc is longer than a semicircle.

At each counted mark the outer side copy is one of two original
gaps. Consequently for any prescribed probability law $\sigma$
on points and directions the total weight of the nested case with
$\sigma(V)\ge\zeta$ is at most
$$
 96 n w U /\zeta. \tag{1}
$$
This is again $O(n^2 L^6)$ at $\zeta=w^5/(n^2L^6)$ and $o(w^6)$
at $\zeta=A/w$ for $A\to\infty$. The count works directly with
the genuine gap load. It uses no shifted chord.

## 3. Failure of the companion test [PROOF]

If $V$ is empty then both companion marks lie in the closed region
$$
 Q_z=\{(x,y): y\le \min(T_{l_z}(x),T_{r_z}(x))\},
$$
when $J_z=[l_z,r_z]$. The same holds for $v$ with strict inequality.
There is a multiplicity consequence even though the choice of
supports in the selected family is correlated.

For each fixed vertex tuple with its inner and outer roles, count the
**distinct possible circles** on $av$ for which $v$ is paired,
the prescribed gap is oriented correctly, and the companion
$y_G$ lies in $Q_z$. Use the corresponding count for $vb$.
For any $0<\eta<1$, the total weight of the empty-$V$ events where
either count is less than $\eta$ times its original pair multiplicity
is at most $4\epsilon\eta w^6$. In fact, for the fixed vertices
the choices in the unrestricted product are independent, and
at most a $2\eta$ fraction survives the specified small count.
Sum this upper bound against $U\gamma_p\gamma_q/W_{ab}$ using
the full product estimate $2\epsilon w^6$. Membership in $Q_z$
uses the globally chosen slopes and is fixed by the vertex tuple.

For the other tuples $v$ has at least $\eta K$ distinct neighbors
on **each** side in $Q_z$. Two circles through $a,v$ cannot share
a third marked point, so all their right companions are different.
Use $v,b$ for the left companions. More precisely the neighbors on
each side are witnessed on circles sharing one of the fixed outer
edges. This conclusion persists for $\eta=K^{-1/2}$ at a cost
$o(w^6)$, or for sufficiently small fixed $\eta$ if retaining a
positive fraction of a hypothesized positive normalized mass.

The count does not bound the contribution from those many-neighbor
tuples. It also leaves nonempty windows whose test sets have small
measure. The separation, fixed-point count and multiplicity consequence
are necessary conditions, not a proof of the total upper bound.

## 4. Long lists and a larger choice of slopes [PROOF]

One may use the entire open slope interval $(s_{az},s_{zb})$
in §1. The proof only needs the signs at $a,b$ and the convex
combination. For this choice replace $l_z,r_z$ by $s_{az},s_{zb}$
in $Q_z$, using continuity at the two boundary slopes. This
region depends just on $a,z,b$.

On $G$ follow the original list from $a$ through $v$ for another
$r$ marks, and on $H$ follow it from $b$ through $v$ for another
$r$ marks. Restrict to lists with at least $r+2$ marks, with
$r\ge1$ an integer. Include a slope if **any** of those $r$ marks
on its respective list lies strictly above the test line, and
call the resulting union of lines and directions $V_r$. No later
step of a run has to be retained. Then
$$
 \text{weight with }\sigma(V_r)\ge\zeta
 \le 32(2r+1) n w U/\zeta. \tag{2}
$$
In fact the line cuts the open $(r+1)$-gap arc twice, once in the
first gap and once between $v$ and a later mark. For each of the
two traversal directions color the cyclic start indices so that
arcs of the same color have disjoint interiors. The conflict
graph has degree at most $2r$, so $2r+1$ colors suffice. Count two
arcs per color as in §2 and charge just the first gap copy.
This gives (2). Lists too short for this argument cost at most
$(r+1)n$ gap deletions. For $r=o(w)$ this is allowed.
For any $\zeta$ with $r=o(w\zeta)$ the right side is $o(w^6)$.

For the empty-$V_r$ class the conclusion of §3 strengthens to
$r\eta K$ distinct marked points in $Q_z$ from each family of
pencils, outside the same exceptional weight bound. Indeed each
of the $r$ marks from a run is different from the two fixed
pencil points, and the sets from different circles of that pencil
are disjoint. Only the first companion is guaranteed to be an
original retained neighbor, or to be on a particular horizontal
side of $v$. The two pencil families need not be mutually disjoint.
