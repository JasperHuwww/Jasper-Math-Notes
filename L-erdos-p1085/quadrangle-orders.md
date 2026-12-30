# Cyclic orders and the weighted quadrangle sum

Local manuscript, continuing [the quadrangle lower bound](rank-four-quadrangles.md).
We work with the same retained gaps, the same eligible paths, and the same
weights throughout. None of the exclusions below changes a denominator.

## 1. The sum for two fixed circles [PROOF]

Write $(a,p,b,q)$ for the ordered vertices. Denote the four supporting
circles by $C,D,C',E$ in this order. A retained gap is a short arc with
two consecutive original marks. Let $G_C$ be the set of its oriented
copies, one in each direction for every retained gap on $C$. Deleting
gaps does not make new pairs consecutive. Write

$$
 w=I/n,\qquad K=\lceil\alpha w^3/n\rceil,\qquad R=\lceil n^{1/8}\rceil,
 \qquad U=\epsilon w^4/n,\qquad L=\max(1,\log\log n).
$$

Use the excess regime, so $K\to\infty$ and all nonzero $\mu_{xy}$
are in $[K,R]$. At a point $x$ put $D_x=\sum_y\mu_{xy}$ and
$\gamma_x=\min(1,w/D_x)$ if $D_x>0$, zero otherwise.
Put $W_{ab}=\sum_p\gamma_p\mu_{ap}\mu_{pb}$. The weight for a valid
choice of all four circles is $U\gamma_p\gamma_q/W_{ab}$.

Fix distinct opposite circles $C,C'$ with cyclic lists $(x_i),(y_j)$.
Choose directions independently for the lists. For consecutive indices
write $a=x_i,p=x_{i+1},b=y_j,q=y_{j+1}$. On this product of two cyclic
lists define $M_{ij}=\mu_{x_i y_j}$, with zero for equal points.
Let $T_{ij}$ require

* retained gaps $(a,p),(b,q)$ and four distinct vertices,
* the eligibility of $(a,p,b)$ and $W_{ab}\ge U$,
* four points neither concyclic nor collinear, and neither fixed
  circle containing a third vertex.

Let $X(C,C')$ be the total weight of valid ordered choices with these
opposite circles. For the sum over both directions of each list put

$$
 Y(C,C')=\sum_{\mathrm{directions}}\sum_{i,j:T_{ij}}
 \frac{U\gamma_p\gamma_q}{W_{ab}} M_{i+1,j}M_{i,j+1}.
$$

Then

$$
 (1-2/K)(1-3/K)Y(C,C')\le X(C,C')\le Y(C,C'). \tag{1}
$$

The upper bound forgets tests on $D,E$. For the lower bound at most
two choices for $D$ contain a third vertex and at most two for $E$ do.
After fixing the first three valid circles at most one remaining $E$
makes the slack singular. This is the coordinate two-plane argument in
[§4](rank-four-quadrangles.md). No coincident circles survive the
third-vertex tests. Both inequalities hold for **every** subset of
the indices and directions, provided those restrictions do not refer
to $D,E$.

Thus a nonzero cell and its diagonal neighbor have to be counted
together with their multiplicities. Simply bounding the number of
geometrically allowed pairs of cells and replacing their product by
one can lose a factor of at least $K^2$. Condition (1) shows precisely
why rank alone cannot give this saving.

## 2. A degree tail used only for the second diagonal [LIT + PROOF]

The estimate in [the switching note, §4](rank-four-switching.md)
follows from [Ezra, Raz, Sharir and Zahl, Theorem 1 and §5.1](https://arxiv.org/pdf/2012.04204).
Write $\ell=\log(2n)$. It gives $w\ll n^{4/11}\ell^{2/11}$.
For $h\ge h_0$ let $m_h$ count points of retained degree at least $h$.
Since each marked circle contributes at most two to the degree,
$m_h h/2$ bounds the full incidences with these points from below.
Use the threshold form of the cited estimate with
$k=\lceil 2+A(n^{3/2}\ell/(m_h h))^{2/3}\rceil$ when $m_h>0$.
Here $A$ is a sufficiently large absolute constant. Its lens term
is absorbed into the left side. Equivalently one can use the optimized
incidence bound for $m_h$ points and $n$ circles. We record the result
and check the linear term in the threshold argument:

$$
 m_h\ll n/h+n^2/h^3+n^{9/5}\ell^{2/5}/h^{11/5}
 \qquad(h\ge n^{4/11}\ell^{2/11}). \tag{2}
$$

Indeed the terms $n$ and $(m_h n)^{2/3}$ yield the first two bounds.
For the mixed term $(m_h n)^{2/3}(n^{3/2}\ell/(m_h h))^{2/9}$
one gets the third bound by rearrangement. If $m_h k$ dominates
and $h$ is large, then $m_h\ll n^{3/2}\ell/h^{5/2}$, bounded by the
third term in this range. The same calculation allows absolute
constants in the inequality for $h$.

Delete the gaps incident to points of degree above $n^{1/2}$.
By summing $2h m_h$ dyadically from there to $2n$, their number is
$O(n\ell+n^{6/5}\ell^{2/5})=o(I)$. Any such deletion leaves
$\Omega(w^6)$ of the mass since the load of one gap is at most
$8wU$. On the undeleted points the **old** degrees satisfy

$$
 \sum_{x:D_x\le n^{1/2}}D_x^2\ll n^{19/11}\ell^{4/11}. \tag{3}
$$

Use the trivial count $n$ below $h_*=n^{4/11}\ell^{2/11}$.
Summing $4h^2m_h$ from $h_*$ up to $n^{1/2}$ costs
$O(n^{3/2}+n^2/h_*+n^{9/5}\ell^{2/5}h_*^{-1/5})$, giving (3).

## 3. Short separations in the ordered lists [PROOF]

Here and below the estimates are for the weights remaining after §2.
All lists can be formed before this deletion. Circular distance in a
list is the smaller number of steps between positions, counting
elements individually and resolving ties in any fixed order.

**At one end of a diagonal.** Fix distinct $a,b$. Order all common
intermediate vertices $z$ with $\mu_{az}\mu_{zb}>0$ by the generalized
circle through $a,b,z$. A line is included as a generalized circle.
For example, inversion at $a$ orders the lines through the image of
$b$ by direction modulo $\pi$. The mass with $p,q$ at circular
distance at most $s$ in this list is at most

$$
 4s R^2 w I. \tag{4}
$$

In fact, for each first path, at most $2s$ choices of $q$ have the
required separation, with at most $R^2$ choices for its gap copies.
The weight of a choice is at most $\gamma_p$. Sum
$\sum_p\gamma_p D_p^2\le2wI$. Equivalently one may use any prescribed
set of at most $2s$ candidate second vertices per first path.
In particular one can select the closest $s$ on either side in any
ordering of the actual candidates, without losing the estimate.

For the other diagonal instead fix $p,q$ and first choose $a$ and its
two supporting gaps. Each weight is at most one. Bound the total first
choices by (3), giving

$$
 O\big(s R^2 n^{19/11}\ell^{4/11}\big). \tag{5}
$$

As $19/11+1/4=2-1/44$, both sums are $O(n^2)$ even for
$s=\lfloor n^{1/44}\ell^{-4/11}\rfloor$. There is no assumption of
angular equidistribution. A bound on actual angles would require
control of the number of entries per angular interval.

**Order of supporting circles at a vertex.** At each vertex order
incident gap copies by their outgoing tangent, with ties resolved
individually. At $p$ or $q$ the mass with the two used copies within
$s$ places is at most $4s I U$ per position. There are at most
$2sD_p$ ordered choices at $p$ and each has weight at most
$\gamma_p U$ after summing over the other path, since its total
unnormalized weight is $W_{ab}$. The estimate at $q$ follows by
dropping the eligibility restriction on the other path. This gives
$O(n^2)$ for $s=\lfloor n^{2/11}\ell^{-10/11}\rfloor$.

At $a$ or $b$ a fixed ordered choice of the two gap copies determines
$p,q$. For instance at $a$ the remaining sum is bounded by

$$
 \gamma_p\gamma_q\sum_b\mu_{pb}\mu_{qb}
 \le R\gamma_p D_p\le Rw.
$$

The corresponding total is at most $4s I Rw$, which is $O(n^2)$ up
to $s=\lfloor n^{13/88}\ell^{-4/11}\rfloor$. These estimates apply
equally to a list sorted by chord direction instead of tangent.

**Consequence.** In an excess sequence one can impose all these
separations simultaneously for any bounded number of fixed order
rules and keep $\Omega(w^6)$ certified mass. The estimates remove
the short separations. They leave the sum of the diagonally adjacent
products in (1) at large separations open.
