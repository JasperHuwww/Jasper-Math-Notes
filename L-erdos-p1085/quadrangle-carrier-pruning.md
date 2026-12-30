# Removing light carriers from the enlarged crossing problem

Local manuscript for [the strip inequality](quadrangle-strip.md).
Use genuine gaps, the original $\gamma$, and the horizontal row tags
there. This note distinguishes rank failures of the enlarged count
from the actual rank tests on the original quadrangles.

## 1. Parameters and large rectangle events

Write $\ell=\log(2n)$, $I=nw$ and take the additional deletions in
[the four-shift note](quadrangle-four-shifts.md), namely
$$
 H=n^{2/3}w^{-5/6}\ell,\qquad
 R_0=\lceil(n^{1/2}\ell^2/w)^{2/3}\rceil .
$$
Surviving vertices have full incidence degree at most $H$, original
gap degree $D_x\le 2H$, surviving pair multiplicities $m_{xy}\le R_0$,
and $\sum_{x,y}m_{xy}\le2I$. Here $m$ is symmetric before tagging.
Extra deletions do not change the original denominator or $\gamma$.
Put
$$
 \lambda=w^6/I=w^5/n,\qquad
 T=\ell^{-1}\sqrt{\lambda/R_0}.
$$
The following estimates are uniform for $w\ge n^{1/3}$ in the
excess range:
$$
 H\ll n^{7/18}\ell,\quad R_0\ll n^{1/9}\ell^{4/3},\quad
 \lambda\ge n^{2/3},\qquad R_0^2 H\ell^2=o(\lambda). \tag{1}
$$
In the last comparison the power of $n$ on the left is $11/18$.
In particular $T\gg R_0$ and $R_0 H=o(T^2)$.

An event of $Y_1$ consists of four chosen copies in a rectangle
with the first indicated opposite pair crossing once transversely.
The event weight is $\gamma_p\gamma_q\le1$. All four marks are
distinct. In this note a carrier is an ordinary circle or a straight
line. A cyclic event has all four marks on the same carrier,
which is necessarily unique. Such events cannot have full slack
rank four.

For each mark $x$ and carrier $J$ through it use
$$
 M_x(J)=\sum_{y\in J}m_{xy}.
$$
Call $J$ heavy at $x$ when $M_x(J)>T$. Freeze these tests before
the following deletions.

## 2. At most one heavy choice per incident pair end [PROOF]

Inversion around $x$ sends the carriers to lines with inverted
neighbors of weights $m_{xy}\le R_0$ and total weight at most $D_x$.
The weighted point-line calculation in
[the original construction, §3](rank-four-quadrangles.md) yields
$$
 \#\{J:M_x(J)\ge h\}\ll R_0D_x^2/h^3+D_x/h
 \qquad(h\ge C R_0). \tag{2}
$$
Since $R_0D_x=o(T^2)$ uniformly, at most $O(D_x/T)$ carriers are
heavy. Two distinct such carriers have at most one common mark other
than $x$. Delete the gap copies $xy$ for which two carriers through
$x,y$ are heavy at the same endpoint. Their number is bounded by
$$
 O\left(R_0\sum_x D_x^2/T^2\right)
 \ll I R_0 H/T^2=o(I).
$$
The sums of original degrees here and below are on the surviving
vertex set. Every remaining physical pair has at most one heavy
label at each end. These need not be the same label.

## 3. A truncated cubic moment [PROOF]

The following version avoids counting any of the infinitely many
lines carrying only one neighboring mark. At a fixed $x$,
$$
 \sum_{J:M_x(J)\le T}\ \sum_{y\in J:m_{xy}>0}
     m_{xy}\big(M_x(J)-m_{xy}\big)^2
 \ll R_0 D_x^2\ell + T^2D_x. \tag{3}
$$
Only carriers through $x$ carrying at least two other neighbors
contribute. Below $C R_0$ bound one factor by $C R_0$ and use
the uniqueness of the carrier through three distinct marks. This
costs at most $C R_0 D_x^2$. Above that level bound the inner sum
by $M_x(J)^3$ and sum (2) dyadically, which gives (3).

Fix a side copy $xy$ of a cyclic event on $J$. The two incident
sides at its ends have at most $M_x(J)-m_{xy}$ and $M_y(J)-m_{xy}$
choices. The opposite copy costs at most $R_0$. Thus the total
weight of cyclic events with **some side light at both ends** is
at most
$$
 O\left(R_0\sum_x (R_0 D_x^2\ell+T^2D_x)\right)
 \ll I(R_0^2 H\ell+\lambda/\ell^2)=o(w^6). \tag{4}
$$
Here apply $2uv\le u^2+v^2$ on the two light ends before (3).
The constant includes all positions and orientations. No assumption
about the two crossing positions was used.

Every remaining cyclic event therefore has a carrier that is heavy
at both vertices of **at least one opposite pair**. Indeed the
heavy vertices cover the four sides, and the light vertices are
an independent set in the four-cycle. Moreover each side is labeled
by that carrier at one or both ends, with the uniqueness of §2.

## 4. A product threshold per physical side [PROOF]

Write $A_x(J;y)=M_x(J)-m_{xy}$ for $J$ through $x,y$. The cyclic
events may additionally be required to satisfy
$$
 A_x(J;y) A_y(J;x)\ge \lambda/(R_0\ell)
 \quad\text{on every side }xy, \tag{5}
$$
at cost $o(w^6)$. Indeed each side has at most two candidate labels
after (4). A failing label in a prescribed position costs at most
$\lambda/\ell$ per copy. Sum over the at most $I$ physical gaps.
In particular $A_x(J;y)\ge\lambda/(2H R_0\ell)$ at either end.
The product condition is stronger than a single incidence count.

This leaves heavy cyclic rectangles and noncyclic ones. No claim
that heavy labels at different ends agree follows just from (5).
