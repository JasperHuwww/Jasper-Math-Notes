# Iterating the two roles along original cyclic lists

Local manuscript. This strengthens [the occurrence bound](quadrangle-occurrence-tail.md).
All stars, crossings and counts use the same positions and fixed
vertex weights as there. This is a finite depth assertion.
No infinite core is assumed.

## 1. Repeated deletion and the quantitative bound

Fix $c\le n$ reference supports $\mathcal S$ and a threshold $t\ge0$.
Let $\mathcal A_0$ consist of all their original gaps.
At round $j$ keep a gap $h\in\mathcal A_{j-1}$ in $\mathcal A_j$
exactly when
$$
 \min\{L_\times(h;\mathcal A_{j-1}),L_\circ(h;\mathcal A_{j-1})\}>t .
$$
A gap at depth $j$ can be used in either prescribed role with
total weight greater than $t$ in **each** role. All three other
gaps of each witness are themselves available at depth $j-1$.
This also holds for a sequence of different role requests made
as the witnesses are chosen.

For $c>n^{3/4}$ set $P=(c^2/n)^{1/3}$ and $\ell=\log(2n)$.
The following bound holds for every integer $j\ge1$ in the
indicated range:
$$
 \boxed{\quad
 \#\{(x,C): C\in\mathcal S,\ \text{neither incident gap belongs to }\mathcal A_j\}
 \ll_B n+j^{1/3}(nc)^{2/3}+(j^3t n^4c^2)^{1/5}.
 \quad} \tag{1}
$$

* With [Ezra et al.](https://arxiv.org/pdf/2012.04204) alone,
  take $j\le P^{3/11}/\ell^4$.
* With [Chan and Zheng, Theorem 1.1](https://arxiv.org/pdf/2612.08300)
  through [the cutting transfer](quadrangle-cutting-transfer.md),
  the bound holds for **all** $j$. For $c\le n^{3/4}$ no
  restriction on $j$ or new preprint is needed by §2 of the
  occurrence proof.

Here $B$ bounds $\sum g_x^{-1}/n$ for the original fixed
vertex weights. As before short lists count on the left.
The conclusion is uniform over the chosen supports, without
a union over support classes.

## 2. Selecting one round and one role [PROOF]

Let $\mathcal E$ be the set counted on the left, $e=|\mathcal E|$.
Unless the first two terms of (1) suffice we may assume
$$
 W=e/n,\quad k=e^3/(n^2c^2),\quad W=P k^{1/3},\quad
 k\ge C_B j
$$
with $C_B$ arbitrarily large but fixed. Prepare the clean
family $\mathcal G\subseteq N(\mathcal E)$ of size at least
$e/3$ as in §2 of the occurrence proof with the powers in §3
below. The matching deletion is made **once**. Every copy
of $\mathcal G$ was removed by round $j$ in the original
process, since it is incident to an occurrence of $\mathcal E$.
Classify each by its first round of removal and one failing
role. From the largest of the $2j$ classes choose exactly
$\lfloor e/(6j)\rfloor$ copies and call them $\mathcal H$.
This number is $\asymp e/j$.

Every member of $\mathcal H$ was present immediately before
that common round, so by monotonicity of the load in the
chosen role
$$
 2Y(\mathcal H)\le t|\mathcal H|\ll et/j . \tag{2}
$$
This avoids any assumption that the first deletion of a
rectangle must occur at a copy failing in its role in that
rectangle. That assumption would generally be false.

The quantitative form of the star estimate needed below is
$$
 Y(\mathcal H)\gg_B e^6/(j^4 n^4 c^2). \tag{3}
$$
Equations (2) and (3) give (1).

## 3. Details of the changing density [PROOF]

Use the same separator at total occurrence scale $e$ as in
the occurrence proof, with maximum part cost $O_B(P k^{-2/3})$
and reciprocal square bound $O_B(c^2 n^2/e^2)$. In particular
the part size is $O_B(P)$. Use
$$
 u=P^{39/100},\qquad V=P^{51/100}.
$$
Take one of the following multiplicity cutoffs, rounded up:
$$
 R_E=\ell^{4/3} P^{1/3} k^{-2/9},
 \qquad
 R_C=P^{1/4+1/1000} k^{-1/4}.
$$
The second is used only with the new cutting theorem.

For the first cutoff $c^{3/2}\ell/R_E^{3/2}\le e/\ell$,
since $c^{3/2}\le nP^{3/2}$. The incidence input gives
$k\ll P^{3/11}\ell^{6/11}$. Indeed the full incidence count
is at most
$$
 O(n+(nc)^{2/3}+n^{6/11}c^{9/11}\ell^{2/11})
 \ll n P^{12/11}\ell^{2/11}
$$
using $c\le n$ and $P\le n^{1/3}$. For the second cutoff
$c^{13/9}\le n P^{4/3}$, so the lens loss
$O(c+c^{13/9+o(1)}/R_C^{4/3})$ is $o(e)$. The corresponding
incidence bound gives $k\le P^{1/5+o(1)}$: the mixed term
$n^{8/15}c^{37/45}$ is at most $nP^{16/15}$ since $c\le n$.
All $n^{o(1)}$ losses here can be made arbitrarily small
powers of $P$ because $P\ge n^{1/6}$. In particular both
cutoffs grow polynomially.

The medium carrier loss relative to $e$ is at most
$$
 n^{o(1)} R\max(P^{51/100},P^{61/100},P^{127/200})/P=o(1)
$$
by the earlier incidence bound, using $1/3+127/200<1$.
The large-label calculation still uses $R^2P=o(W^2)$
with room for logarithmic losses. All the preparatory
deletions before the matching cost $o(e)$ plus the fixed
separator allowance as before. No loss at this stage needs
to be $o(e/j)$.

Apply the bipartition, direction and branch selection to
$\mathcal H$, retaining $\gg e/j$ copies. Remove pairs
of multiplicity below $\alpha_B k/j$. By the reciprocal
support bound this costs $O_B(\alpha_B e/j)$. Choose the
constant small and then $C_B$ large enough for the final
multiplicities to be at least 100. Unusable columns in the
star calculation cost $O(nR)=o(e/j)$ since $jR/W=o(1)$
in both ranges.

In both proofs keep the factors $f_x$ of the occurrence
calculation, so $f_xd_x\le W$ for the initial degrees
in $N(\mathcal E)$. In the first proof only, decrease $f_x$
also to be at most $H/\widetilde d_x$ for positive full
geometric incidence degrees on the $c$ circles, using
$H=P^{12/11}\ell^{2/11}$. Make this change **before**
the separator. By the full incidence bound the added
reciprocal sum is $O(n)$, so all part estimates remain valid.

The usable path sum is $\gg_B e^2/(j^2 n)$. The
[constant-sign star inequality](quadrangle-homogeneous-stars.md)
thus gives the right-hand side of (3) before paying the
errors. This target is also $e W^2 k/j^4$. In the error
bounds the number of copies is $O(e/j)$ while the
weighted degree cutoff is still $W$. Therefore the ratios
to the target of the repeated-index and cyclic errors
are bounded by constant multiples of
$$
 \frac{j^3 R^2\ell}{kW},\qquad
 \frac{j^3 R^3 u^2}{kW^2}. \tag{4}
$$
The first expression includes the logarithmic term of the
truncated cubic moment. These estimates use no longer lists.

### First input

For extra incidences at this step it suffices to exclude a
crossing pair of supports sharing a rectangle vertex. This
includes all opposite endpoint contacts. For a common vertex
$x$ one of the two arcs ends there. There are $O(\widetilde d_x)$
other supports through $x$, and only $O(1)$ of their original
gaps per support can meet the fixed gap, by the intersection
bound. If the two supports coincide, two original gaps with
four distinct endpoints cannot meet. Keep the factor $f_x$,
and pay $R^2$ for the two completions. The cost is at most
$O((e/j) H R^2)$. The ratio to the target is bounded by
$$
 \frac{j^3 H R_E^2}{kW^2}. \tag{5}
$$
Estimates (4), (5), using $k\ge j$, are at most
$$
 \ell^{11/3}P^{-1/3}j^{11/9},\quad
 \ell^4P^{-11/50}j^{2/3},\quad
 \ell^{8/3+2/11}P^{-8/33}j^{8/9}.
$$
At $j\le P^{3/11}/\ell^4$ all tend to zero. For the last
bound the residual power of $\ell$ is $-70/99$.

### Second input

Use the full inversion argument of the extended scales
calculation for extra incidences. In addition to (4) it costs
a ratio at most
$$
 O\left(\frac{j^3 R_C^{4/3}}{k W^{2/3}}\right). \tag{6}
$$
Here $R_C\ge1$, and the extra linear terms are covered by
(4). The estimates in (4), (6), using $k\ge j$, are at most
$$
 \ell P^{-1/2+2/1000} j^{7/6},\quad
 P^{-47/100+3/1000} j^{7/12},\quad
 P^{-1/3+4/3000} j^{13/9}.
$$
These are $o(1)$ throughout $j\le k\le P^{1/5+o(1)}$.
This proves the requisite absorption in both cases.

Finally for a fixed surviving crossing pair, restore all
completions up to the last multiplicity cutoff on
$\mathcal H$. At most two choices on each side introduce
a third vertex. After their removal at most one last choice
is singular for each valid first one. This costs a bounded
factor, since there are at least 100 choices on each side.
The crossing pair does not change and its four vertex
weights are fixed. Increasing $f_x$ to the original $g_x$
proves (3).

## 4. Consequence for the target weight

With $\lambda=w^5/n$ and $t=\theta\lambda$, the original
weight with at least one of its eight occurrences on the
left side of (1) is at most
$$
 O_B\left(w^6\left[
 w^{-1}+(j/K_0)^{1/3}(c/n)^{2/3}
       +(j^3\theta)^{1/5}(c/n)^{2/5}\right]\right). \tag{7}
$$
Use the original per-copy load and the two incident gaps per
occurrence. No weight on the original quadrangles has been
changed by the iterative test. In particular with $c=n$,
$j=o(K_0)$ in the indicated range and $\theta=o(j^{-3})$
this is $o(w^6)$. One can also take $j$ a small constant
times $K_0$ in the second branch, and $\theta$ a sufficiently
small constant times $j^{-3}$, retaining a fixed fraction of
the original certified mass.

At every one of the eight occurrences of a remaining original
quadrangle there is now a physical gap on that list at that
mark available to depth $j$. Either role can be prescribed,
and at every step all other gaps of the chosen witness are
available one level lower. Repetitions across steps are allowed
by this statement. The estimate does not by itself rule out
the existence of long such sequences.

## 5. Choosing fresh vertices and circles at successive steps

Here use the second literature input and $c=n$ in the excess
range. Use the fixed $g_x=\min(1,w/d_x^0)$ from the original
selected degrees, with value 1 for degree zero. Fix any
$1\le j\le K_0$ and use the following modified initial list.
Before the rounds remove copies on endpoint pairs with
multiplicity above
$$
 M=n^{1/12+1/1000} j^{-1/4}.
$$
The cost is $o(n^{4/3}j^{1/3})$ by the lens transfer since
$n^{13/9+o(1)}M^{-4/3}=n^{4/3-1/750+o(1)}j^{1/3}$.
This does not change (1) or (7) for this process. In fact
either their first two terms suffice, or each such lost gap
spoils at most two of the $e\gg n^{4/3}j^{1/3}$ occurrences in
the preparation, so we still have $e/3$ cleaned gaps there.
In particular those gaps are present at time zero.

For a fixed gap $h=ap$ in either role, still allow any ordered
roles of the other points and supports. An extra specified mark
in one of the two new positions costs at most $O(wM^2)$
total event weight. For example fix $b$ in the cycle
$a,p,b,q$. This costs $M$ choices of $pb$ and at most
$2wM$ weighted choices via $q$, using
$g_b\sum_q m_{bq}\le 2w$. Here $m$ counts at most the initial
surviving multiplicities. An extra specified support in any
of the other three positions costs only $O(wM)$. If adjacent
to $h$, there are at most two possible copies there and the
same two-step estimate applies. If opposite, for each $b$
there are at most two $bq$ on this support, at most $M$
choices of $aq$, and $g_p\sum_b m_{pb}\le 2w$. Every bound
ignores rank and orientation tests for the upper estimate.

Take $t=c_*\lambda/j^3$ with any small fixed $c_*>0$.
Even if the forbidden sets are chosen **after** the gap and
its requested role, one may exclude any $j n^{1/100}$ further
marks and as many further supports and retain weight $>t/2$.
Indeed
$$
 \frac{t}{jwM^2} =
 c_* n^{1/6-2/1000} K_0^{4/3}j^{-7/2}
 \ge c_* n^{1/45-2/1000-o(1)}
$$
using $K_0\le n^{1/15+o(1)}$. This grows faster than $n^{1/100}$.

In particular, beginning with any surviving depth-$j$ gap,
one may extend a tree of choices by gluing a new rectangle
to a designated gap, specifying either role at that attachment.
The three new gaps each have the next lower depth. Subject to
depth at most $j$ and at most $\lfloor j n^{1/100}/10\rfloor$
rectangles altogether, choose the two new marks and three new
supports fresh at every step. Indeed forbid all previous marks
and supports other than those of the attachment itself. The
rectangle tests forbid using those attachment objects again
in any new position. No assertion about unselected incidences
between objects from different steps follows. We can also apply
this construction starting at one of the two available positions
of an occurrence passing the depth test in (7).
