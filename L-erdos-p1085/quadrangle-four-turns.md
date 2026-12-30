# Actual crossings with eligibility in either orientation

This records the final argument supplied by the independent
collaborator. It concerns a separate branch from the projected
pair upper bound. It uses the two published incidence and cutting
inputs of [induced extensions §1](quadrangle-induced-trees.md).
Throughout, use the *original* weights and eligibility definitions
of [rank-four quadrangles](rank-four-quadrangles.md). Write
$g_x=\gamma_x$ on positive frozen degrees, $g_x=1$ otherwise,
and $Y=g_a g_b g_p g_q$ for the auxiliary four-factor weight.

## 1. Statement

Set $w=I/n,\ k=w^3/n,\ X=n^{1/9} k^{-11/9}\gtrsim 1$,
$\lambda=w^2 k$, $R\asymp Xk$ the current cap, and
$R_*=\lceil n^{1/8}\rceil$ the original cap. Choose the fixed
$\epsilon$ in $U=\epsilon wk$ sufficiently small in advance.

For $k\ge C n^{5/298}$ with $C$ sufficiently large, the block
size in [crossed blocks §1](quadrangle-crossed-blocks.md)
can be increased to $h=Xk^4$ up to absolute factors, provided
**one** original eligible first path in some orientation suffices.
All the quadrangles are original rank-four roots with an actual
single transverse crossing of the two opposite open gaps. There
is one block of $O(h)$ original positions on a common pole with
$\gg h$ distinct anchor gaps. Partner intersections are at distance
$\gg h$ on that list and outside the block. The joint family
has distinct ordinary points, both sites and exactly the required
incidences. A common direction of passage can be retained. No
lower bound of order $w^6$ for the *normalized* crossing weight
is asserted. The proof uses the raw $Y$ to find the support.

For every $k$ in the excess range, either this conclusion holds
or §4 gives a specific obstruction. In all ranges the earlier
$k^4$ block theorem with both paths eligible remains available.

## 2. Two good ends and the forbidden lines [PROOF]

Write $\beta I$ for the sum of frozen degrees $D_x$ at nongood
marks. The three losses in rank-four quadrangles §2 give
$\beta\le0.61$ by choosing the ball constant large enough.
At least $(.995-\beta)I$ original pruned gaps have two good
ends. In [induced extensions §4](quadrangle-induced-trees.md)
the matching takes at most $D_x^0/2$ ends at a good mark.
Counting each lost good-good gap twice, this costs at most
$(2-\beta)I/4$ of these gaps, since
$\sum_{\rm good} D_x^0\le 2I-\beta I$. The two further losses
cost at most $.02I$. Thus at least
$$
      (.995-\beta-(2-\beta)/4-.02)I\ge 7I/400
$$
gaps survive. Choose a fixed oriented bipartite strip and branch
with a positive fraction of $I$ as in
[homogeneous stars §3](quadrangle-homogeneous-stars.md).
Small additional losses below can be taken relative to this
fraction. In particular remove supports with three or more
concurrences of full degree at least $n^{17/25}$ as in crossed
blocks §2. Use current strip multiplicities $m$, viewed symmetrically
when considering the other orientation. Their total at $p$ is
at most $D_p$. Every carrier through a current side contains at
most $u=n^{13/100}$ marks of its part by the preparation.

Put $t=U/(4R_*^2)$ and define
$$
 \Delta =
 \left(\frac{R^2}{k^2 t^3}\right)^{1/3}
 +\left(\frac{R^2}{w k t}\right)^{1/3}+\frac{R u}{w}.
$$
At a good $p$ the forbidden inverted lines are exactly the lines
containing at least $t$ points of the original punctured two-step
ball. Their number $J$ is $O(D_p^2/(k^2 t^3)+D_p/(kt))$.
For their current neighbor masses $M_\ell$,
$$
                    \sum_\ell M_\ell^2\ll\Delta D_p^2.         \tag{1}
$$
Indeed $M_\ell\le Ru$. For $J>0$ split at
$z_0=R(D_p^2/(J R^2))^{1/3}\gg R$, with ratio tending to infinity
by the original line count. Below it pay $J z_0^2$.
Above it sum the weighted rich-line estimate
$O(RD_p^2/z^3+D_p/z)$ dyadically, at cost
$O(RD_p^2/z_0+D_p Ru)$. This works also when $z_0>Ru$.
Use $D_p\ge w/2$. When $J=0$ the sum is zero.

Call a turn $a,p,b$ forbidden if the distinct neighbors $a,b$
determine such a line at $p$. For each directed end $a,p$ let
$f_{ap}$ sum $m_{pb}$ on forbidden continuations. By (1),
$\sum_a m_{ap} f_{ap}\ll\Delta D_p^2$. Remove gaps for which
at either end $f_{ap}>C_1\Delta D_p$. Summing the resulting
bound $O(D_p/C_1)$ costs an arbitrarily small fixed fraction
of $I$. Keep all line tests and thresholds frozen.

## 3. Four failures at once [PROOF]

On every remaining physical $ap$, a failure at all four turns
requires both $a,p,b$ and $p,a,q$ forbidden. Sum their choices
independently and pay $R$ for the last side $bq$. The total
$Y$-cost per physical $ap$ is at most
$$
                R g_p g_a f_{ap} f_{pa}
                     \le R (C_1\Delta w)^2 .
$$
Thus the total is $O(X\Delta^2 w^6)$, uniformly on all later
restrictions. In the exact powers $t\asymp X^{3/4} k^{9/4}$,
the three terms of $\Delta$ have orders
$$
 X^{-1/12} k^{-9/4},\qquad X^{-7/12} k^{-7/4},\qquad
 X^{-83/100} k^{-157/100}.
$$
The three squared terms multiplied by $X$ have thresholds
$k=X^{5/27}, X^{-1/21}, X^{-33/157}$, respectively. Thus
$k\ge C n^{5/298}$ makes the total loss an arbitrarily small
fixed fraction of $w^6$ for sufficiently large $C$.

In every fixed dense restriction use homogeneous stars (2)
with $g$ on both shores. Its degree and reciprocal bounds hold
for these frozen weights by [reverse moment §2](quadrangle-reverse-moment.md).
The repeated and geometric errors use $g_x\sum_y m_{xy}\le w$,
the same part and carrier bounds, and the same cap. For either
diagonal the cost of $W_{ab}<U$ is at most $U\sum W_{ab}\ll
\epsilon w^6$, by bounding its current path square by the frozen
one. Exclude contacts of either pole site with a connector and
the two possible extreme sites of either pole. Each test excludes
$O(1)$ choices with the other three fixed on clean records, so
[path charge (1)](quadrangle-path-charge.md) costs $O(w^6/k)$.
Both sites are different from the four vertices by exact incidence.
All bounds apply with constants fixed for the density in use.

There remains $\gg w^6$ in $Y$ of actual crossed records with
one eligible turn. Reorder the cycle to put that turn first.
Both diagonal thresholds were retained, so this is a certified
root of positive original weight. Use §5 below with $r=R$ and
gap capacity $\lambda$.

## 4. Alternative for smaller $k$ [PROOF]

Split the current strip at multiplicity $r_0=X^{2/3}k$
(up to rounding and fixed constants). If the low side carries
at least half, run [reverse moment](quadrangle-reverse-moment.md)
with this cap on every dense restriction there. As in crossed
blocks §2 we can impose the site tests, using only the two
extreme-site exclusions per pole and the connector tests.
Use the lower bound $\gg w^6/X^{2/3}$ in original weights
with $U/W_{ab}\ll g_a g_b$ on those records. Apply §5 with
$r=r_0$ and gap capacity $\lambda/X^{2/3}$.

Otherwise use the high side. Try to take $c w^6$ in $Y$ of
the certified records of §3 with gap cap $\lambda$.
If this fails, discard all saturated gaps, at most $4c I$.
On the residual graph all certified records in the test were
taken fully, so their total is less than $c w^6$. Fix the
density for further restrictions, say half the remaining copies,
and choose $c$ small compared with the uniform lower bound
there. On every such restriction first drop pairs of multiplicity
below $\xi r_0$ at additional cost $O(\xi I)$ since there were
at most $I/r_0$ initial pairs. Use the same homogeneous-stars
bound and site and diagonal exclusions. Now $\gg w^6$ in $Y$
must fail at **all four** turns.

For the high-side parent graph define
$W^{\rm bad}_{ab}=\sum_p g_p m_{ap}m_{pb}
\mathbf1_{\{a,p,b\ {\rm forbidden}\}}$, and similarly on the
other shore. Both sums over pairs are $O(\Delta Iw)$ by (1).
The four-failure records may be required to satisfy
$$
        g_a g_b W^{\rm bad}_{ab}\ge c' wk/\Delta,\qquad
        g_p g_q W^{\rm bad}_{pq}\ge c' wk/\Delta.              \tag{2}
$$
Indeed their cost on the first failure of (2) is at most
$(c'wk/\Delta)\sum W^{\rm bad}_{ab}\ll c'w^6$, and the
second is identical. These tests are in the fixed parent graph.
Thus §5 also applies to the obstruction with $r=R$ and cap
$\lambda$, using only sides originally above $r_0$. These
actual rank-four records have all four turns forbidden.
They do **not** give eligible original roots.

## 5. From a dense lower bound to the long block [PROOF]

In each case denote the stated gap cap by $H_0$. The fixed
candidate family has available mass $\gg I H_0$ after any
sufficiently small fixed loss of physical gaps. Greedily take
fractional mass up to a small fixed multiple of $I H_0$, with
cap $H_0$ in every gap role combined. If it stalls, deleting the
saturated gaps leaves a dense restriction with all available
records taken fully, a contradiction. This argument uses a
single fixed candidate family, even when a lower-bound proof
first drops extra pairs inside the restriction.

The pole-pair price is $O(r^2)$ by the crossing sites. In both
cases $r^2/H_0\lesssim R^2/\lambda$. Delete records with either
site of degree above $H=X^{7/2}k^4$ below the extreme cutoff.
The relative cost is bounded as in crossed blocks §3 by
$$
   O\left(\frac{R^2}{w^6}
   (n^{42/25}+n^2/H+n^{9/5}/H^{1/5})\right)=o(1).
$$
Extreme sites were excluded earlier. With $h=Xk^4$ one has
$n^3 r^2 H_0 h\lesssim (I H_0)^2$. Hence
[near lenses §1](quadrangle-near-lenses.md) at distance $b h$
for a small fixed $b$ removes only a small fraction for the
two-short event. Partition the lists into blocks of length at
most $b h/4$, assigning surviving events toward a distant end
and fixing its direction. There are $O(I/h)$ blocks as
$w\gtrsim h$. One has mass $\gg h H_0$.

At the fixed pole in that block the anchor endpoints have atoms
$O(1/h)$, and either site and off-pole ordinary points have atoms
$O(H r^2/(h H_0))\ll h^{-7/5}$ since
$H R^2/\lambda\asymp X^{-1/2}k^{-3}$. A private support has
atom $O(wr/(h H_0))\ll h^{-2}$. For a connector fix its boundedly
many shared mark and adjacent gap choices with the fixed pole,
sum one remaining side using $g_x D_x\le w$ and pay $r$ for the
other. This uses $Y$ or the dominated original weights of the
low side. The opposite support uses just the pair cap.
The sampling proof of [signed poles §4](quadrangle-signed-poles.md)
now gives the joint block of size $\gg h$, as asserted.
