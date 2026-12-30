# A lower bound on actual crossings with a reverse codegree factor

The independent collaborator proposed the three ordered classes,
the two-denominator Cauchy sum, and a short local way to remove
cyclic failures. Here is a derivation including a second proof
using the existing six-edge estimate. The two-end threshold and
the reverse moment were also obtained independently in the
collaborator thread. This result uses the log-free inputs of
[induced extensions](quadrangle-induced-trees.md). It does not
require the stronger cutting preprint.

## 1. Statement

Use the original setup $I=nw,\ k=w^3/n,\ U=\epsilon wk$,
$X=n^{1/9}k^{-11/9}$ and $R\asymp Xk$,
$g_x=\gamma_x$ at positive frozen degree and $1$ otherwise.
Write $Q(e)=U\gamma_p\gamma_q/W_{ab}$ for an original certified
root $e$ with rows $a,b$ and columns $p,q$. Throughout this note
$m$ denotes **current** physical multiplicities, distinguished
from the frozen ones in $W$. Write
$$
          H_{pq}=g_p g_q\sum_i g_i m_{ip}m_{iq}.
$$
With sufficiently small fixed $\epsilon$ at the outset, there is
a subfamily of the original certified roots with both paths
eligible, an actual single transverse interior crossing of
opposite gaps, and
$$
 \boxed{\quad \sum_{e\ {\rm crossed}} Q(e)
             \frac{H_{pq}}{wk}\gg w^6 .\quad}                \tag{1}
$$
This holds on the prepared graph of induced extensions §§4–5,
and also on any subgraph retaining a fixed positive fraction of
$I$ ends at original good marks, with constants adapted to that
fraction. For the latter formulation choose $\epsilon$ for the
given fraction. The moment can use only a specified third class
of helpers with the tests in §2. Since $H_{pq}\le Rw$, this gives
$$
       \sum_{e\ {\rm crossed}} Q(e) \gg (k/R) w^6.             \tag{2}
$$
If the current cap on such a dense subgraph is $r\le R$, (2)
improves to $k/r$. In particular $r=O(k)$ gives a constant
fraction even if the original denominator includes much larger
multiplicities. More generally the same constant-fraction
conclusion holds with $H_{pq}=O(wk)$ on the relevant crossed
pairs. Neither of these two additional bounds is assumed in (1).

## 2. Three ordered row classes [PROOF]

The good columns of the prepared graph carry $\gg I$ ends.
The reciprocal weights satisfy
$$
 \sum_x 1/g_x\le 3n,\qquad
 \sum_{\mathcal P}(\sum_{x\in\mathcal P}1/g_x)^2\ll n w/k
$$
over parts, by the separator preparation. The original weights
on gap degrees cost at most twice those on incidence degrees.
Every current edge lies inside a part, and a generalized circle
through its endpoints has at most $u=n^{13/100}$ marks of that
part. Use the horizontal decomposition of
[homogeneous stars](quadrangle-homogeneous-stars.md). Retain a
positive fraction with columns on the right, one branch and
disjoint row and column vertex sets by taking a random bipartition
and reflecting axes as needed. Ignore $O(n)$ extremum gaps first.
Restrict to columns carrying at least a sufficiently small fixed
fraction of $D_p$ retained copies. This leaves $\gg I$ since
$\sum D_p\le2I$. At such columns $D_p\ge w/2$ and $R=o(w)$.

In the row order at a fixed column take six consecutive groups
each having $\gg D_p$ copies, without splitting any row between
groups. For each of the fifteen pairs shrink the two current
groups to make their comparison $S$ in [strip §1](quadrangle-strip.md)
constant. The far/near proof of homogeneous stars §1 works for two
already separated groups with constant relative retention at each
step. Keep three groups whose three pair signs agree. Indeed among
the five edges from one vertex at least three have one color,
giving a triangle with that vertex or a triangle in the other color.
Retain columns of one resulting sign carrying $\gg I$ copies.

Color row marks independently in three colors once globally. Keep
each group only on rows of its assigned color in the ordered triple.
At any fixed column the retained count of each group has expectation
a third of the original and variance $O(R D_p)=o(D_p^2)$.
Hence some coloring retains $\gg I$ ends at columns with all three
counts $\gg D_p$. Call the ordered classes $A,B,C$. Delete pairs
with fewer than $\xi_0 k$ copies, for a sufficiently small constant.
The part moment bounds the total loss by $O(\xi_0 I)$. Again ignore
columns losing too large a fraction of a class. We still have
$\gg I$ ends, with the three class sizes $\gg D_p$ there.

For $a\in A,b\in B,c\in C$ allow $p$ for the triple when the
three pairs at $p$ exist and the paths on $ab,cb$ pass both
the original eligibility and the tests
$$
       W_{ab}\ge \xi wk/(g_a g_b),\qquad
       W_{cb}\ge \xi wk/(g_c g_b).                            \tag{3}
$$
Fix $\xi$ small enough, then $\epsilon\le\xi$.
The loss in weighted paths for (3) is $O(\xi Iw)$ by the
reciprocal moment. The eligibility loss is $o(Iw)$ by
[induced extensions §5](quadrangle-induced-trees.md).
One may additionally require that the generalized circle through
each of these two triples have current neighbor mass at $p$ at
most $C_1R$. Inversion at $p$ gives line counts
$O(RD_p^2/z^3+D_p/z)$ above mass $z\ge C_1R$. The maximum
mass is $Ru=o(w)$. Summing squares dyadically, failures cost
$O(D_p^2/C_1+D_pRu)$ in unweighted paths per column. Choose
$C_1$ sufficiently large. This optional condition is used in
the first cyclic estimate below.

## 3. Cauchy and exclusions [PROOF]

Set $d_b=w/g_b$ and
$$
 L_{abc}=\sum_{p\ \mathrm{allowed}}
         g_p^2 m_{ap}m_{bp}m_{cp},\qquad
 S=\sum_{a,b,c:L_{abc}>0}\frac{d_b L_{abc}^2}{W_{ab}W_{cb}}.
$$
Before the path tests the sum of $L$ is $\gg Iw^2$ since
$g_pD_p\ge w/2$ at good columns. Each failed path costs at most
$w$ times its usual path weight, so this lower bound persists.
Now
$$
 \sum_{abc:L_{abc}>0} W_{ab}W_{cb}/d_b
 \le \sum_b (wD_b)^2/d_b\le 2 Iw^2,\qquad S\gg Iw^2            \tag{4}
$$
by Cauchy. The row sum bound on $W$ uses all frozen copies.

For fixed $b,p,q$ let
$$
 X_{bpq}=\sum_{a\in A}m_{ap}m_{aq}/W_{ab},\qquad
 Y_{bpq}=\sum_{c\in C}m_{cp}m_{cq}/W_{cb}
$$
with both respective path tests at both columns. The two sets
of tests separate exactly. Then $S$ is the sum of
$d_b g_p^2g_q^2 m_{bp}m_{bq} X_{bpq}Y_{bpq}$. Both $X,Y$
are at most $R\min(D_p,D_q)/(\xi k d_b)$. Terms $p=q$ cost
$O(n R^3 w^2/k^2)$: substitute these bounds, use
$g_pD_p\le w,\ d_b\ge w$ and $\sum m_{bp}^2\le2RI$.
This is $O(Iw^2/k^3)$ since $R^3\asymp w/k$.

For $p\ne q$ the generalized circle through $b,p,q$ is fixed.
Thus the cyclic portion of $X$ is at most
$C_1R^2/(\xi k d_b)$ by the additional test at $p$. Bounding
$Y$ as before gives total at most
$$
 O\left(\frac{R^3 w}{k^2}\sum_b
         \frac{(\sum_p g_p m_{bp})^2}{d_b}\right)
   \ll IR^3 w/k^2 = O(Iw^2/k^3).
$$
Similarly for the other cyclic failure.

**Alternative without the extra path test.** By (3),
$d_b/(W_{ab} W_{cb})\le g_a g_b g_c/(\xi^2 w k^2)$.
Also $(g_pg_q)^2\le(g_pg_q)^{3/2}$. Apply
[cyclic fans (1)](quadrangle-cyclic-fans.md) on the symmetric
graph of current pairs with weights $m/R$ and $d=w/R$.
Its carrier and degree hypotheses hold exactly as there in §4.
The two cyclic costs together are at most
$$
       O(R^6 n d^3/(wk^2))=O(Iw^2/k^3).
$$
Both estimates are absolute in the expanded sum, before
conditioning on any circle choices.

## 4. Paying by the actual crosses [PROOF]

Order $p<q$ by horizontal coordinate, recovering a factor two.
Fix the five marks and expand the six lists of physical choices
before testing incidence or rank. For each of the two rectangles
$ab;pq$ and $bc;pq$ at most $O(1/(\xi_0 k))$ of the full product
is lost to extra incidences or singularity. For the former use
uniqueness through three marks, and for the latter fix the other
three valid supports and use the original slack determinant.
The union bound applies even though the two rectangles share
two copies. Thus $\gg Iw^2$ of the sum has both certified.

For a surviving choice the order is $a<b<c<p<q$. Let $\sigma$
be the common sign at columns. Compare $bq$ with the point $p$
and call the sign of its height minus $y_p$ there $T$. There
are no ties. If $T=\sigma$, then $ap-bq$ has signs $\sigma,-T$
at $b,p$. Otherwise $bq-cp$ has signs $\sigma,T$ at $c,p$.
In either case there is exactly one transverse interior crossing
on this overlap, by the two-intersection bound. The rectangle
paying for the term is certified in the original measure.

For a fixed physical crossed rectangle on $ab$, sum all choices
of $c$ and its two copies, dropping their final geometric tests.
The ratio to its original weight is at most
$$
     \frac{d_b g_p g_q}{U}\, Y_{bpq}
       \le \frac{g_pg_q}{\xi kU}
                \sum_{c\in C}g_c m_{cp}m_{cq}
       \le \frac{H_{pq}}{\xi kU}.
$$
The analogous estimate uses $X_{bpq}$ on $bc$. Together with
(4) this gives (1) since $UIw\asymp w^6$. In the first sum
one may keep the full allowed-path tests on $c$ from both
columns. The $g_i$ in the moment is on the **third** row.
No multiplicity floor on the frozen denominator after restricting
to a color class is needed.

## 5. What remains

Equivalently the proof forces
$\sum Q(e)\,d_b g_pg_q Y_{bpq}/w$ plus the analogous $X$ sum
to be $\gg w^6$ with the indicated assignment of crossings.
Thus a putative failure of constant normalized transfer requires
unbounded average reverse load even when the helper tests and
the true frozen denominators of the helper paths are retained.
The high load is required on the crossed subfamily. An unrestricted
average over all pairs would give less information.
The estimates do not show that these loads are bounded.
