# Simultaneous extensions at different positions on all four original circles

The [one-part construction](quadrangle-induced-trees.md)
starts with the four gaps of a single rectangle. This note
uses positions **away from the root** in both directions
along its four original circles. The additional gaps need
not lie in a common separator part. We use the ordered
tests of [ordered depth](quadrangle-ordered-depth.md)
at depth one. All incidence and lens inputs use the
JJMT branch of that argument.

## 1. Statement

Use $P=n^{1/3}$, $w=P k^{1/3}$, $I=nw$ and
$k=w^3/n$ in the excess regime, $k\ll P^{3/11}$.
There are fixed positive constants $c_0,c_1,c_2$ with the
following property. Set
$$
   m=\lfloor c_0 k\rfloor,\qquad
   u=\left\lfloor c_1
             \min\{P^{1/6}k^{61/18}, k^7\}\right\rfloor .     \tag{1}
$$
There is a family of original certified roots of original
weight $\gg w^6$ with all the following conditions.

* The four actual root gaps remain in the common pool of
  [ordered depth §1](quadrangle-ordered-depth.md) at depth
  one. On each root circle, starting just after its root
  gap in either direction, at least $d/4$ of the next $d$
  gaps are available anchors for **every** $100\le d\le u$.
  These positions are on the original list, with no gaps
  bypassed in the indexing. They can avoid every endpoint
  lying on another root circle and all original root marks.
* Preselect up to $m$ of these anchors over the four circles,
  with pairwise disjoint endpoints. The four root gaps
  themselves are also usable for attachments. Prescribe
  adaptively up to $m$ attachments overall on this enlarged
  system, using either the crossing or completing role,
  with repetition of anchors allowed. Every step has
  remaining four-factor load at least $c_2w^2 k$. Each
  attachment is a full-rank crossed rectangle in the
  ordered event family. Every active crossing gap in that
  family has the grids of ordered occurrences.
* All initial marks are the four root marks and the
  preselected endpoints. Their only initial incidences
  are with their specified root circles. Each step adds
  two fresh original marks, three fresh supports, and
  its distinguished crossing as one more recorded point.
  The latter has precisely the two prescribed crossing
  incidences. Among all of these points and supports the
  only geometric incidences are the specified ones.

This is a simultaneous first-level conclusion. Section 7
extends the density assertion to the entire lists and
gives an adaptive version with fresh anchors. For any
opposite pair of the four root circles the initial choices
on the two cyclic lists are independent subject to the
total budget. Taking a positive fraction of $m$ different
anchors on each of the four lists is permitted because
$u/k\to\infty$.

## 2. A pool distributed on the original lists [PROOF]

Use the preparation of ordered depth with $j=1$ and
parameter $m$ in (1). We record the available constant
choices. For any sufficiently small fixed $\epsilon_0>0$
all preliminary losses other than the original pruning
and the large-carrier matching can be made $\le\epsilon_0 I$.
This includes a sufficiently large constant in the separator
budget and the lens cap
$$
                  R\asymp P^{1/3}k^{-2/9}.
$$
Additionally drop gaps incident to marks of full incidence
degree exceeding a large constant times
$H=n^{2/3}w^{-5/6}=P^{7/6}k^{-5/18}$. The charge is
arbitrarily small compared with $I$ by summing the
[rich-point estimate](quadrangle-connector-codegrees.md)
above that threshold, since $n^{9/5}/H^{6/5}=I$ and
$n^2/H^2=o(I)$. The one-round losses can also be made
$\le\epsilon_0 I$ by taking the common failed class at
density $\epsilon_0$ in ordered depth §2, then choosing
$c_0$ and the load constant sufficiently small depending
on this density. Write the load threshold as
$\tau=\delta w^2 k$ with $\delta>0$ fixed. These losses
are estimated inside the prepared graph, with all weights
frozen. The following argument uses the original
multiplicity cutoff **only when recounting the roots**.

For precision about the original constants, run this
depth-one preparation on **all original gaps**, omitting
the intersection with the old pruned graph until §3.
The proof of ordered depth §§2–3 uses no old pruning in
its failed-class lower bound. It uses the within-part
multiplicity floor after class selection. Thus the pool
$\mathcal H$ of depth-one survivors misses only a matching
on each list and a set $\mathcal B$ of size at most
$2\epsilon_0 I$ in total, apart from $O(n)$ positions
on very short lists that can be included in $\mathcal B$.
Its attachment events use the larger preparation.
The eventual **root** copies must also pass the original
pruning. The windows are not required to pass that pruning.

Discard as root candidates all positions on lists of
length at most $4u+4$. Their cost is $O(nu+n)$, arbitrarily
small compared with $I$ for small $c_1$ because
$$
    P^{1/6}k^{61/18}/w=P^{-5/6}k^{55/18}\ll1 .
$$
Also discard every root candidate $h$ for which one of
the two next-$d$ windows, $1\le d\le u$, has more than
$d/16$ positions of $\mathcal B$. This costs $O(|\mathcal B|)$.
Indeed include the tested $h$ in each witnessing interval.
Select disjoint such intervals greedily in decreasing order
of length. Each selected interval has more than $1/32$
of its length in $\mathcal B$. Every remaining tested
position is within an enlargement to three times the length
of some selected interval. This proof works in cyclic order
as well. The losses can be made less than any specified
small constant fraction of $I$ before choosing $c_0,c_1$.

Consequently either next-$d$ window at a retained candidate
contains at least $d-\lceil d/2\rceil-d/16$ members of
$\mathcal H$. On a given root circle, the other three
circles meet it in at most six points in all. Removing
all positions with an endpoint at one of these or any
root mark costs at most twenty positions and in fact at
most twelve since the root marks on this circle belong
to the six points. This leaves $\ge d/4$ usable gaps
for $d\ge100$. These removals are for choosing anchors,
not for redefining the neighborhoods used below.

## 3. Recounting the original roots [PROOF]

Intersect the root candidates with the original retained
copies. The nonmatching losses in addition to the latter
can be made $< I/100$. At a good original mark $p$ the
matching costs at most $D_p^0/2$ and $D_p^0\le1.1D_p$.
Thus the surviving degrees on good marks sum to at least
$0.4I$. The full recount of
[induced extensions §5](quadrangle-induced-trees.md)
applies. Indeed all remaining adjacent endpoints are in
the part of $p$ and each carrier through a remaining edge
has fewer than $P^{39/100}$ marks there. The repeated-path,
rich-line and low-$W_{ab}$ estimates are unchanged, with the
same original $U,\gamma,W_{ab}$. This gives a fixed positive
lower bound $c_* w^6$ for certified root weight. Here
$c_*>0$ can be taken independently of subsequent decreases
of $c_1$. We will impose one additional root exclusion.

## 4. A list of supports dangerous at a future endpoint [PROOF]

In the prepared pool **before** the depth-one test let
$m_{vy}$ count physical gaps, $d_v=\sum_y m_{vy}$.
Then $m_{vy}\le R$, $d_v\ll H$ and $g_vd_v\le 2w$
for the selected-incidence weights of ordered depth.
For any circle $G$ define
$$
        N_v(G)=\sum_{y\in G}m_{vy}.
$$
There is no requirement that $G$ contain $v$. Let
$\mathcal D_v(r)$ consist of original supports with
$N_v(G)> Rr$. For $r$ sufficiently large put
$D=H/R\asymp P^{5/6}k^{-1/18}$. Then
$$
       |\mathcal D_v(r)|
          \ll D/r+D^2/r^3+D^3/r^{11/2}.                    \tag{2}
$$
Independently sample $y$ with probability $m_{vy}/R$.
For any $G$ counted, the mean sampled degree exceeds $r$
and the variance is at most that mean. Thus with probability
at least $1/2$ at least $r/2$ of its marks are sampled for
large $r$. Apply the rich-circle estimate of
[cyclic fans (2)](quadrangle-cyclic-fans.md) to the sampled
marks. The first three moments of the sample size are
$O(D), O(D^2), O(D^3)$ respectively by expanding factorial
moments and using $D\gg1$. Taking expectations proves (2).

Two different thresholds are useful. Let
$$
       r_0=\epsilon_1 P^{1/3} k^{16/9},
       \qquad r_1=P^{1/3},
$$
where $\epsilon_1>0$ will be small depending on $\delta$.
These are unrelated to the letter $r_0$ used in the
one-part construction. Substitution gives
$$
 \begin{split}
 |\mathcal D_v(r_0)|&\ll_{\epsilon_1}
     P^{1/2}k^{-11/6}+P^{2/3}k^{-49/9},\\
 |\mathcal D_v(r_1)|&\ll P^{2/3}k^{-1/9}.
 \end{split}                                                 \tag{3}
$$
Indeed the third term at the higher threshold is
$P^{2/3} k^{-179/18}$, and at the lower threshold it
is $P^{2/3} k^{-1/6}$. The first term at the lower
threshold is absorbed since $k\ll P^{3/11}$.

## 5. All initial circles tested against the windows [PROOF]

For each candidate gap $h$ let $V_h$ be all endpoints of
positions at cyclic distance at most $u$ from it on its
own list, including its own endpoints. Put
$$
              \mathcal S_h=\bigcup_{v\in V_h}\mathcal D_v(r_0).
$$
By (1) and (3),
$$
       |\mathcal S_h|
          \ll_{\epsilon_1} c_1 P^{2/3} k^{14/9}
          \asymp_{\epsilon_1} c_1 wk/R                     \tag{4}
$$
for large $n$. Drop every root in which another side at
$h$ has its support in $\mathcal S_h$, using all four
choices of $h$. For each prescribed other support at fixed
$h=ap$ the original weight is $O(Rw)$:

* For $D$ through $p$ there are at most two choices of
  $pb$. Sum the other path with its frozen denominator
  for a bound $2U\gamma_p=O(Rw)$ since $k\ll R$.
* For $E$ through $a$ there are at most two choices of
  $aq$. For each, use $R$ choices of $bq$ after summing
  $pb$ with $\gamma_p D_p\le w$.
* For $F$ opposite, first sum $pb$ with $\gamma_p$.
  At each $b$ there are at most two original gaps of
  $F$ and at most $R$ choices of $aq$ afterwards.

Orient $h$ with its intermediate endpoint at $p$ for these
counts. Dropping original eligibility is harmless. Hence
the entire cost is $O_{\epsilon_1}(c_1 I w^2 k)
=O_{\epsilon_1}(c_1 w^6)$. Choose $c_1$ last to keep
at least $c_* w^6/2$ weight. Every other initial circle
now has $N_v(G)\le Rr_0$ at every window endpoint $v$.
The window's own circle, when it carries the chosen anchor,
contains fewer than $\lceil P^{1/4}\rceil$ marks of that
anchor's part by the preparation of induced extensions §3,
so its own cost can be handled directly.

## 6. Preselecting and extending across different parts [PROOF]

Fix the preselected anchors. Let $V$ be their endpoint set
together with all four original marks. Then $|V|\le2m+4$.
Require every **new** support to avoid the list
$$
            \mathcal S=\bigcup_{v\in V}\mathcal D_v(r_1).
$$
This list has size $O(mP^{2/3}k^{-1/9})=o(wk/R)$.
At a fixed attaching side a prescribed support at any
one of the three remaining positions costs $O(wR)$ in
four-factor weight, by the same adjacency counts using
$g_vd_v\le2w$ at both ends. This charge also applies to
the opposite position when the attaching side is completing.
Thus the extra cost per request is $o(w^2 k)$.

Use [ordered depth §4](quadrangle-ordered-depth.md) for
the fresh choices and crossing-point tests, with the
following modifications. Include all preselected marks
and the four root supports in the initial history.
After fewer than $m$ steps there are at most $4+4m$
ordinary old marks, $m$ recorded sites and $4+3m$ old
supports. The $20m$ conditional choices per support
are enough for the old points and the proposed new site.
The old-mark lists also fit the sequential budgets.
The new crossing must avoid extra old supports and old
sites. Its allowed list of exceptions on the chosen
crossing arc has size $O(P^{1/4}+m)<K_z$ as before,
counting the original marks **of that part** on its own
support and the intersections with other old supports.
An old crossing on a reused anchor already lies on a
second old support and is covered. Old marks on a reused
anchor from the other parts cannot be the new point
if the mark is geometrically on the current open gap:
all original marks are vertices of the full arrangement,
and this uncut gap lies in its own part. They can also
be put explicitly on the exception list at cost $O(m)$.

It remains to prevent a new ordinary mark from lying on
any old support, since these supports need not have sparse
traces in the current part. For the anchor's own circle
use the usual list of its marks in this part. For another
initial circle $G$ use §5, and for each support previously
added use the choice outside $\mathcal S$. For example
with anchor $ap$ and new endpoint $b$ of $pb$, the total
number of $pb$ copies contributing such an unwanted
incidence is
$$
                  O(Rr_0 + m Rr_1).
$$
For each fixed $pb$ the remaining count is $O(wR)$:
sum $aq$ with $g_a$ and use $R$ for $bq$. Similarly
for $q$. The resulting cost at this single request is
$$
 O(w R^2(r_0+m r_1))
       \ll (\epsilon_1+k^{-7/9})\, w^2 k .                   \tag{5}
$$
This is where using two thresholds avoids having to bound
the number of incidences of every external support in
the new part. Choose $\epsilon_1$ sufficiently small
relative to $\delta$ before choosing $c_1$. After all
extra costs at least $\delta w^2 k/2$ weight remains.
The exclusions just made by weight subtraction need
not fit the internal list budgets. The internal tests
alone leave more than $\tau$ by construction.

Induction proves the induced incidence condition throughout.
All sites on different preselected open gaps of a specified
root circle occur in the actual order of these positions,
regardless of the chronological order in which the requests
are made. The argument does not force any of these extra
circles to be shared by two different anchors. That absence
of a reuse conclusion still limits the global upper bound.


## 7. Upgrade to the whole cyclic lists [PROOF]

The independent collaborator obtained the same use of the
cyclic maximal estimate for each external support and the
online upgrade independently. The improved numerical bound
for fresh anchors below is theirs.

The restriction $d\le u$ in the density conclusion of §1
can be removed. In addition the anchors can be chosen online
from positive-density sets in the directions requested at
each step. This argument needs only the smaller threshold
$r_1$ of §4. The value of $u$ in (1) still gives a scale
at which **no** window endpoint is dangerous at the higher
threshold, by taking the intersection with the earlier test.

Here are the stronger quantifiers. Take root lists of lengths
$N_C\ge \epsilon_2 w$ for small fixed $\epsilon_2>0$. There
is original weight $\gg w^6$ on roots for which the anchor
sets of §1 may be taken on the **entire** lists, with at
least $d/4$ eligible positions among the next $d$ in either
direction for every $100\le d<N_C$. One may preselect any
vertex-disjoint set as in §1. Alternatively at step $i+1$
after $0\le i<m$ attachments one may request a root circle,
a direction and any
$$
                       100+90i\le d<N_C .
$$
At least $d/4$ of the next $d$ positions are available for
a new anchor at this time. The eligible set may change with
the history. Each such anchor permits either requested role
with the same induced conclusion as before. The allowed
$N_C$ are much larger than $m$ since $k/w\to0$.
This does not require the intervening positions on $C$
to be retained. No claim concerns arbitrary length-$d$
windows not starting beside the root.

**Maximal counting at the original occurrences.** Perform
the cyclic maximal deletion of §2 on $\mathcal B$ for
all $1\le d<N_C$. The proof by disjoint intervals still
applies on the circle, capping the size of a tripled interval
by $N_C$. Delete short lists at cost $O(\epsilon_2 I+n)$.
For each original support $G$, on each circle $C$, flag
the positions with some endpoint $v$ for which
$G\in\mathcal D_v(r_1)$. Put $\mathcal L_h(\theta)$
equal to the set of $G$ for which $h$ is flagged or in
one of the two next-$d$ windows of $h$ the number of flagged positions exceeds
$\theta d$, for some $1\le d<N_C$. Apply the same disjoint
interval bound to each pair of supports separately. Include
$h$ in the witnessing interval to charge the base position.
Then
$$
 \sum_h |\mathcal L_h(\theta)|
 \ll \theta^{-1}\sum_{h=ap}
      (|\mathcal D_a(r_1)|+|\mathcal D_p(r_1)|)
 \ll \theta^{-1} I P^{2/3} k^{-1/9}.                         \tag{6}
$$
In the middle expression sum over all original positions,
using empty neighborhoods at endpoints of zero prepared
degree. There is no factor for dyadic scales.

Take $\theta=1/(1000(m+1))$. Discard root candidates
with $|\mathcal L_h(\theta)|>P^{2/3}k^{11/9}$.
By (6) the cost is $O(I k^{-1/3})=o(I)$. Repeat §3
with these losses. Drop roots in which another initial
support is in $\mathcal L_h(\theta)$ at any root gap.
By the $O(Rw)$ estimate in §5 the cost is
$O(w^6 k^{-1/3})=o(w^6)$. Thus each remaining other
root circle is flagged on at most $\theta d$ positions
in every tested interval. For the preselection version,
simply exclude all such flagged positions for the three
other root circles. The count from §2 now loses at most
$3\theta d$ additionally. The density $1/4$ still holds
for $d\ge100$. Use §6 with the threshold $r_1$ for every
other old support. The same proof works without knowing
any radius $u$.

**Adaptive version.** At every attachment exclude every
new support in the union of $\mathcal L_h(\theta)$ over
the four fixed root gaps $h$. This costs
$O(wR P^{2/3}k^{11/9})=o(w^2 k)$ per request and does not
require knowing any future anchors. Consequently at step
$i+1$ at most $(3+3i)\theta d$ positions are flagged by
the other initial and previously added supports together.
At most $2(3+3i)$ points of $C$ are contacts with those
supports. Avoid gaps having one of these points as endpoint.
This already covers all root marks on $C$. Each previously
chosen anchor on $C$ excludes at most three positions through
its endpoints. Anchors on other circles had no endpoints on
$C$ by construction. Ordinary new
marks of the attachments are off all four root circles.
This leaves at least
$$
 d-\lceil d/2\rceil-d/16-(3+3i)\theta d-12(1+i)-3i
                         \ \ge\ d/4
$$
positions for the indicated $d$. Every such new anchor
has no unplanned incidence on its endpoints with the
previous drawing. Add its endpoints to the history.
The earlier list accounting of §6 is unchanged, and
$O(mw R^2 r_1)=o(w^2k)$ pays all other old supports
at this anchor. This proves the online guarantee. The
assertion about online requests uses fresh anchors, not
arbitrarily many returns to unreserved previous anchors.
If particular previous anchors are to remain open for
repeated use, one may also keep the exclusions of §6
for their already known endpoint sets.

The improved conclusion applies to both opposite circles
in every root of this subfamily and uses their actual
cyclic distances throughout. It still gives no upper bound
on the weight of the subfamily itself.
