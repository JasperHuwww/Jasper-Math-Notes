# Four endpoint weights and the first moment of the connector counts

Local manuscript. This argument works with the original incidence
inputs. The [cutting transfer](quadrangle-cutting-transfer.md)
separately enlarges the available scales. In particular the
improvement here does not require the new cutting preprint.

## 1. The weighted support inequality [PROOF]

Use $I=nw$, $K_0=w^3/n$ in the planar excess range. Put
$d_x$ equal to the original selected incidence degree and choose
$g_x\in(0,1]$ with
$$
 \sum_x g_x^{-1}\ll n,\qquad g_x d_x\le w.
$$
For example $g_x=\min(1,w/d_x)$ on positive degrees and 1
at the other marks. This choice differs from the original
$\gamma_x$ in [rank-four quadrangles](rank-four-quadrangles.md),
which was defined on the pruned graph.

Use the separator construction of
[the partition proof, §7](quadrangle-planar-partition.md) with
**additional** terminal costs $g_x^{-1}$ and $A=A_0t$ for a
sufficiently large absolute constant $A_0$. These costs still
total $O(n)$. Retain the original costs including $d_x/w$.
Discard cut candidates. In all sums below endpoints refer
only to nonsingleton parts. Then
$$
 \sum_i\left(\sum_{x\in i}g_x^{-1}\right)^2\ll t^2n^2/w^2. \tag{1}
$$
This follows by the uniform upper bound $O(t^2 n/w^2)$
on each nonsingleton part cost. No second-moment hypothesis
on individual terminals is needed for this version.

In the strip proof give every oriented arc $ap$ weight
$\sqrt{g_a g_p}$, using its physical marks. For mixed tags write
$$
 V_{ab}=\sum_p g_p m_{ap}^0 m_{bp}^0,\qquad
 Z_{ab}=\sqrt{g_a g_b}\,V_{ab}.
$$
With $t$ in the [annular calculation](quadrangle-annuli.md)
we have
$$
 \sum V_{ab}\ge\sum_p g_pN_p^2\gg Iw t^2.
$$
This uses only the paired forward and backward counts after
deletions and $\sum g_p^{-1}\ll n$. Each pair supporting
$V_{ab}$ lies in one part. Cauchy with (1) gives
$$
 \boxed{\qquad \sum Z_{ab}^2
 \ge\frac{(\sum V_{ab})^2}{\sum_{a,b:V_{ab}>0}(g_ag_b)^{-1}}
 \gg w^6t^2.\qquad} \tag{2}
$$
All strip and absolute deletion errors from the annular proof
decrease. Thus a weight $\gg w^6t^2$ of genuine noncyclic
single-crossing events with the exact eight zeros is forced
with weights $g_a g_p g_b g_q$. **Both** the rows and columns
receive their weights. The partition estimates the reciprocal
row weights only after squaring.

## 2. A first moment and an absolute plane-relation bound [PROOF]

Use the sites and plane classes from
[the plane calculation, §3](quadrangle-plane-fibers.md).
Write $A_\Pi$ for the connector count $(p,D,b)$ in plane
$\Pi$ at the site, now weighted by $g_p g_b$, and $B_\Pi$
for $(q,E,a)$ weighted by $g_q g_a$. One can count the
**whole relaxed lists** there, with no pruning or recombination.
All the quantities below are summed over ordered sites. Then
$$
 \sum_{C,F,z}\sum_\Pi A_\Pi\ll I t w^2=n^2K_0 t, \tag{3}
$$
and similarly for $B$. Indeed there are at most $4It$ choices
of $p,D,b$ in the longer original lists at distance up to $2t$.
For each one there are at most $d_p d_b$ choices of $C,F$
and two crossings, and $g_p d_p,g_b d_b\le w$. This is an
absolute bound that does not use any angular distribution.
The former one-end plane count dominates this new count,
so its upper tail (2) there continues to hold.

For any relation $\mathcal R$ of maximum degree at most $r$ in
**both directions** between the two sets of plane labels,
possibly chosen separately for every site, one obtains the
direct upper bound
$$
 \boxed{\quad
 \sum_{C,F,z}\sum_{(\Pi,\Pi')\in\mathcal R} A_\Pi B_{\Pi'}
 \ll r n^2 K_0 t^{5/2}.\quad} \tag{4}
$$
To prove it take $T=C_0t^{3/2}$. Products of entries below $T$
on both sides cost at most $rT$ times (3). For all remaining
products charge the larger square, at most $r$ times each.
The two plane tails cost $O(r n^2 K_0(t^4/T+t^2))$.
This proves (4) **without absorbing any part of a larger
unknown product**. It applies even to different labels,
for instance any prescribed union of $r$ matchings.

In fact the total second moment of the individual labels is
$O(n^2K_0t^{5/2})$ by using (3) below $T$ and the tail above.
Thus (4) also holds when the bound $r$ on degrees is replaced
by a bound $r$ on the Euclidean operator norm of the matrix
of the relation at each site, using Cauchy over sites. In
particular, degrees $(r_1,r_2)$ permit $r=\sqrt{r_1r_2}$
by Cauchy on the edges. This allows unbalanced relations.
The same reasoning applies to arbitrary real matrices using
the absolute value of each site's **sum** and the operator
norm of its coefficient matrix.

## 3. Full rank with the original four annular distances [PROOF]

Include the equality relation among the forbidden plane labels.
The event weight in (2) is the product of the two weights of
§2. Events map injectively to choices of the two connectors
with their endpoints at their site. By (4), a forbidden
relation of norm at most $c K_0/\sqrt t$ costs at most
$O(c w^6 t^2)$. With $c$ small enough a positive fraction
remains. In particular one may take
$$
 t_0\le t\le \min(n^{1/125},c^2 K_0^2).
$$
All four arcs now have their distances in $[t,2t)$ and belong
to the original pruned annular candidates. The crossing arcs
have not been reconstructed. Distinct connectors are counted
at most 16 times per ordered pair of supports at a site. Hence
$\gg w^6t^2$ weighted events give the same order lower bound
for the number of ordered connector pairs with full rank and
all original annular restrictions, even outside the forbidden
relation. With the new preprint input one may replace $1/125$
by $1/30$ by [the transfer proof, §5](quadrangle-cutting-transfer.md).

The recombination construction of the earlier plane argument
still gives independent lists. It is not needed to obtain
this rank conclusion. The current proof also gives the
following concentration requirement. Write $a=\sum A_\Pi$
and $b=\sum B_\Pi$ at a site. The entire sum of products at
sites where $\min(a,b)\le\epsilon K_0t$ is at most
$\epsilon K_0t\sum(a+b)\ll\epsilon w^6t^2$ by (3). Thus
one may require **both** weighted connector populations to
reach $\epsilon K_0t$ at every used site, even when the
summands count only internally compatible choices in the
lower bound. To use the last statement restrict the lists
first to choices participating in the lower-bound events.

## 4. A comparison for the original weighted convex family [PROOF]

Here use scale one, genuine gaps and the original $U,\gamma,W$.
Take $A=A_0$ a sufficiently large constant, and delete cut gaps,
at a cost of an arbitrarily small fixed fraction of $I$.
This preserves $\Omega(w^6)$ of the originally certified convex
weight by its gap load. Denote the weight surviving all the
strip deletions and this cut by $Q$. For this section put
$g_x=\min(1,w/d_x)$ as above. The original degree $D_x$
used to define $\gamma_x$ satisfies $D_x\le 2d_x$ and may
be much smaller than $d_x$. To avoid replacing $\gamma_x$
by a smaller number for free, we can first make the following
harmless change to the **comparison** weights only:
$$
 g_x'=\min(1,w/D_x)
$$
on positive original degrees, and 1 otherwise. Then
$\sum (g_x')^{-1}\le3n$. One may use $g_x'$ in (1)
and in (2) with the appropriate added terminal weight.
Only surviving endpoints with $D_x>0$ are used below.

Use all the surviving gaps as in the original strip comparison.
The convex subset consists of mixed paths counted by
$V_{ab}=\sum_p\gamma_p m^0_{ap}m^0_{bp}$. Because $V_{ab}\le W_{ab}$,
$$
 Q\le\sum_{W_{ab}\ge U}\frac{U}{W_{ab}} V_{ab}^2
 \le U\sum V_{ab}.
$$
This time Cauchy with (1) gives
$$
 Q^2\ll U^2(n^2/w^2)\sum_{a:+,b:-}g_a'g_b' V_{ab}^2
 \ll w^6(2Y'_1+o(n^2)), \tag{5}
$$
where $Y'_1$ uses the actual transverse crossings and
$P'(e,f)=g_a'g_p'g_b'g_q' m^0_{aq}m^0_{bp}$. The strip squares
use the arc weights $\sqrt{g_a'g_p'}$. The absolute errors
still decrease. There is no insertion of a diagonal-dependent
$U/W_{ab}$ in the signed squares. The original denominators
and tests have not been redefined.

For this scale-one sum even the use of (3) extends to $g'$,
by using only actual surviving copies in the connector count.
Each fixed endpoint on a crossing arc has at most $D_x$
available incident copies in the two row-to-column roles per
fixed endpoint role. Thus fixing one of the opposite connector
copies costs at most $O(w^2)$ in the weighted choices of the
other two incident arcs. In particular (5) suffices for a
contradiction if $Y'_1=o(w^6)$, and
$$
 \sum_{e,f:\ \min(g_a'g_q'm^0_{aq},g_b'g_p'm^0_{bp})\le s}
 P'(e,f)\ll s I w^2=s n^2K_0. \tag{6}
$$
This improves the bound by a factor $s/K_0$ relative to the
needed scale. For a sufficiently small constant $c$, the
case where either factor is below $c K_0$ can be absorbed in
(5). In particular $Y'_1\ll n^2K_0 R$ when all multiplicities
are at most $R$, by taking $s=R$. With the
[new cutting input](quadrangle-cutting-transfer.md) one can
use $R=n^{\delta+1/3}w^{-3/4}$, after $o(I)$ extra deletions.
At $w=n^{1/3+o(1)}$ this gives power $25/12+\delta+o(1)$.
The cap for the unweighted intersection budget alone gives
$13/6+2\delta+o(1)$ there.

## 5. Further applications

[The extended scale proof](quadrangle-extended-scales.md)
uses the four weights to remove all extra incidences, including
endpoint ties, by one point-line estimate. It also improves
the admissible carrier thresholds.

The lower bounds are consistent with both connector populations
being of order $K_0 t$ at many sites, spread over many
different plane labels. An estimate for this diffuse case
must use additional geometry or dependence between sites.
