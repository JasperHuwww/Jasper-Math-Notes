# A cutting-based transfer for rich pairs and weighted opposite circles

This is a **separate literature-dependent branch** of the
[strip](quadrangle-strip.md), [visit](quadrangle-visits.md) and
[annular](quadrangle-annuli.md) calculations. The earlier branch
does not require the December 2026 preprint used here.
All exponents denoted by $o(1)$ allow an arbitrarily small
fixed power loss, with its own constant.

## 1. Input and transfer [LIT + PROOF]

Use the cutting theorem of [Chan and Zheng, Cutting Circles and
Parabolas into Fewer Pseudosegments, Theorem 1.1 and §5,
arXiv:2612.08300v1](https://arxiv.org/pdf/2612.08300).
This preprint gives $O_\epsilon(N^{13/9+\epsilon})$
pseudosegments for any $N$ circles. I use that assertion as a
literature input. I have not independently verified its full proof.
The argument below follows the cell reduction in
[Ezra, Raz, Sharir and Zahl, §3](https://arxiv.org/pdf/2012.04204),
with a direct multiplicity proof on the partition wall.

Suppose a circle family has a cutting bound $O_\rho(N^\rho)$
hereditary on all subfamilies, $\rho>1$. For a system of $N$
distinct ordinary circles equipped with nonoverlapping short
lenses, the total degree of the lenses of multiplicity at
least $k\ge2$ satisfies
$$
 \boxed{\quad M_k\ll_\rho N+N^\rho/k^{3\rho-3}.\quad} \tag{1}
$$
Here a lens is a pair of distinct endpoints with its specified
subcollection of circles carrying the minor arc between them.
Use disjoint **closed** arcs on each circle for the proof.
For consecutive arcs with common endpoints one can color gap
positions with three colors, retain a largest class per rich
pair and apply the estimate separately by color for $k$ above
an absolute constant. In applications to bounded $k$ with
closed arcs touching only at endpoints, one can instead use
the direct cutting observation below, charging each cut twice.

**Cutting observation.** For each lens at most one constituent
can contain both endpoints in one uncut piece. Otherwise two
pseudosegments have two common points. Thus at least half the
degrees of any collection of lenses of multiplicity at least
two are paid by cuts. Counting endpoints of pieces as cuts
avoids any convention on open pieces. This already proves
(1) for bounded $k$. For a general-position reading of the
cutting input one can pair off the arcs in each fixed lens,
losing at most one constituent. Since the two intersections
of any paired circles are transverse, small generic perturbations
preserve their two intersections near the specified endpoints.
The finitely many assigned closed arcs on any one circle
remain disjoint after this perturbation. Each paired lens now
needs a separate cut, still paying a constant fraction.

**Dual lines.** Use the coordinates $v_C$ of
[the plane calculation](quadrangle-plane-fibers.md), §2.
Each endpoint pair $x,y$ defines the parameter line $P_x\cap P_y$.
Distinct lenses after merging identical endpoint pairs have
different lines. Indeed every real circle on the line contains
$x,y$, and two distinct such circles share no other points.
At a parameter point $v_C$ any plane through it contains at
most two of its assigned lines. This is the nonoverlap property
of [Ezra et al., Lemma 3 and Corollary 4](https://arxiv.org/pdf/2012.04204).
Here is a short check. With center coordinates as the first
two parameters, translate the physical center of $C$ to zero.
The directions of a line through $v_C$ for chord $xy$ satisfy
$u x_1+v x_2+r=u y_1+v y_2+r=0$ in the affine coefficients
$(u,v,r)$ of a difference of circle equations. Coplanarity
of the parameter lines thus means that the supporting straight
lines of the chords are concurrent in the projective plane.
Disjoint arcs of a circle permit at most two such chords. For
an interior concurrence each such arc contains at least one of the
two endpoints of a fixed diameter through it. For exterior concurrence use the
two points of tangency. At infinity use parallel tangencies.
At a point on the circumference all chords have that endpoint.

**Wall.** For any nonzero real polynomial $f$ of degree $D$ in
parameter space, with $\mathcal L$ the assigned rich lines,
the assigned incidences on its zero set number at most
$$
 2N+D|\mathcal L|. \tag{2}
$$
For each line $l$ take the least order $r_l$ of a partial
derivative of $f$ not vanishing identically on $l$, allowing
order zero. Fix one such derivative. Its restriction has at
most $D-r_l$ roots. Charge those assigned incidences to the
line. At every remaining point $v$ on $l$ the vanishing
order of $f$ at $v$ equals $r_l$. If $f(v)=0$ this common
order $r$ is positive. Choose **once at this point** a partial
derivative of order $r-1$ with nonzero gradient there.
For every uncharged line through this point that derivative
vanishes on the whole line since $r_l=r$. All such lines
lie in one tangent plane, and at most two were assigned.
This proves (2) also at singular points and for repeated
polynomial factors. It uses no classification of ruled surfaces.

**Cells.** For $k$ sufficiently large up to $c N^{1/3}$ use
the same polynomial partition of points in real three-space
as [Ezra et al., §3, p. 8](https://arxiv.org/pdf/2012.04204#page=8)
with parameter $d=\lfloor\alpha k\rfloor$. Its degree $D$ is
$O(d)$, its open cells contain at most $O(N/d^3)$ points each
and their total size is at most $N$. Choose $\alpha$ small
enough that $2D+1\le k/2$. A line has incidences in at most
$D+1$ open cells. Charge cells containing just one assigned
incidence on that line by $(D+1)|\mathcal L|$. All other
incidences in each cell are covered by the cutting observation
on its subfamily. Since $|\mathcal L|\le M_k/k$, we obtain
$$
 M_k\le 2N+M_k/2+O_\rho(N(N/d^3)^{\rho-1}).
$$
For larger $k$, monotonicity at $k\asymp N^{1/3}$ gives $O(N)$.
This proves (1).

In particular, for the preprint exponent,
$$
 M_k\ll_\epsilon N+N^{13/9+\epsilon}/k^{4/3}. \tag{3}
$$
This conclusion is a transfer from the cutting bound, not a
claim that (3) was stated in the preprint.

## 2. Incidences and the new working caps

The point-circle estimate in
[Chan and Zheng, §6, p. 13](https://arxiv.org/pdf/2612.08300#page=13)
can also be recovered from (3). For $m$ points and $N$ circles
at most $n$, draw consecutive minor arcs on selected lists.
The discarded long arcs and short lists cost $O(N)$.
After removing multiplicities at least $k$, the multigraph
crossing inequality gives
$$
 I(m,N)\ll_\epsilon k m+k^{1/3}(m N)^{2/3}
                +N+N^{13/9+\epsilon}/k^{4/3}.
$$
Take $k$ comparable to $\max(10,N^{7/15}m^{-2/5})$ for
positive $m,N$. When the second term of this maximum exceeds
10, $km\ll k^{1/3}(mN)^{2/3}$ since $k^2 m\ll N^2$
in that range. Thus
$$
 I(m,N)\ll n^{o(1)}
 (m+N+(mN)^{2/3}+m^{8/15}N^{37/45}). \tag{4}
$$
For clarity in tail applications, the linear terms in the
crossing argument are absolute up to the factor in (3).
One may allow $n^{o(1)}$ on all terms and absorb the relevant
linear term whenever the threshold grows by a fixed power.

As before $I=nw$ and assume $w\ge n^{1/3}$. Now
$w\le n^{16/45+o(1)}$. At a cost of $o(I)$ original
occurrences one may impose the simultaneous caps
$$
 H=n^\delta n^{2/3}w^{-7/8},\qquad
 h_* =n^\delta(n^2/w)^{8/37},\qquad
 R=n^\delta n^{1/3}w^{-3/4} \tag{5}
$$
for full mark degree, selected list length and short gap
multiplicity respectively. Here $\delta>0$ is any fixed small
number. Use (4) and the two tails for incidences on marks
of degree at least $H$ and on circles with at least $h_*$
selected marks respectively,
$$
 n^{o(1)}(n+n^2/H^2+n^{37/21}/H^{8/7}),\qquad
 n^{o(1)}(n+n^2/h_*^2+n^3/h_*^{37/8}).
$$
Use (3) for $R$. All hidden power losses can be chosen
sufficiently small in terms of $\delta$. Each occurrence
deletion affects at most two original gaps. The original
$W,\gamma,U$ and reference lists stay frozen.

## 3. Other consequences of the caps

In [the visit cutoff, §1](quadrangle-visits.md), the usable
gap cutoff is now $n^{1/24+o(1)}$ for $A=\log(2n)$, in
the sense of allowing any fixed positive power slack.
The [raw single-crossing sum](quadrangle-strip.md) after
the additional multiplicity cutoff is at most
$O(n^2 R^2)=O(n^{13/6+2\delta})$. This is still above the
required order. The more useful estimate is the weighted
tail below.

## 4. A weighted opposite-pair upper cutoff [LIT + PROOF]

For each fixed $\eta>0$, after $o(I)$ extra gap deletions
the original weight on ordered opposite pairs $C,F$ carrying
weight at least
$$
 \boxed{\Lambda=n^{29/74+\eta}} \tag{6}
$$
each is $o(n^2)$. The same holds for the other opposite pair.
This improves the previous exponent $93/200$ to any exponent
greater than $29/74=0.391891\ldots$. The new ingredient beyond
(3) is a length-dependent multiplicity bound within the class
of the **first** circle. Taking just the global multiplicity
in the visit test does not give (6).

### Pruning the length classes

Use (5) with $\delta$ sufficiently small in terms of $\eta$.
Fix the partition at $A=\log(2n)$ from
[the separator proof](quadrangle-planar-partition.md), §7.
Delete the cut gaps. Group the supports by original list
length in dyadic classes above $w$, using a single bottom
class for lengths at most $w$. For a class with
$h_C\le 2wX$, use $X=1$ for the bottom class and
$wX<h_C\le2wX$ otherwise. There are at most $n/X$
supports in the class. By (3), delete pairs of class
multiplicity above
$$
 M_X=n^\delta n^{1/3}w^{-3/4} X^{-13/12}.
$$
Indeed $M_X^{4/3}=n^{4\delta/3}n^{4/9}w^{-1}X^{-13/9}$,
so the loss is $O(n+I n^{-\delta})$ per class with a small
enough preprint loss. The thresholds grow polynomially over
the allowed range. Keep the global cap $R$ too.

Apply [the visit tail (1)](quadrangle-visits.md) separately
to each class. One can discard $o(I)$ more gaps to ensure
that the number of usable gaps on each $C$ in any one part
is at most
$$
 b_X=\ell^3\max\{1,\sqrt{M_X/K_0}\},\qquad K_0=w^3/n.
$$
The cost per class is $O(n M_X+I/\ell^4)$, so all these
losses sum to $o(I)$. The original lower bound remains robust
under the union of deletions.

### Summing the genuine weights

Let $m_{pb}$ count all surviving copies at $p,b$ in the full
family. For a $C$ in the class use the weights of
[the visits proof](quadrangle-visits.md), §3, with $P_C^*$
the endpoints of its usable gaps:
$$
 Z_C(b)=\sum_{p\in P_C^*}\gamma_p m_{pb},
 \qquad T_X=2R b_X,\quad S_C=\sum_b Z_C(b).
$$
They satisfy $Z_C(b)\le T_X$ because only the part of $b$
is relevant, $S_C\le w h_C$ and
$$
 X(C,F)\le 4R\sum_{b\in P_F}Z_C(b).
$$
Here $X(C,F)$ denotes the **original** surviving weight.
For the upper bound drop $U/W_{ab}\le1$ and $\gamma_q\le1$,
use two neighbor choices on each fixed list and the global
cap on $aq$. This step needs no reassignment of a connector,
and the class cap is used only in the visit bound for $C$.

For each $C$ consider the $j$ opposite supports with
$X(C,F)\ge\Lambda$. Sample each mark independently with
probability $Z_C(b)/T_X$. From (4) and concavity their total
weight $V_C$ is at most
$$
 O\left(n^{o(1)} R
 (T_X^{1/3}S_C^{2/3}j^{2/3}+
 T_X^{7/15}S_C^{8/15}j^{37/45}+S_C+T_X j)\right).
$$
Use $j\le V_C/\Lambda$, absorb the linear term in $j$, and
solve for $V_C$ as in the trace proof. With $h=2wX$ and
$\sum S_C^k\le w^k h^{k-1}I$ in the class for $k=1,2,3$,
the result after summing over $C$ in the class is
$$
 O\left(n^{o(1)}\left[
 Rnw^2+\frac{R^3 T_X n h w^3}{\Lambda^2}
 +\frac{R^{45/8} T_X^{21/8} n h^2 w^4}{\Lambda^{37/8}}
 \right]\right). \tag{7}
$$

### Power check

Write $w=n^v$, $X=n^x$. Suppress losses of $O(\delta)$ in
the exponents for this calculation. The limiting triangle is
$$
 1/3\le v\le 16/45,\qquad 0\le x\le (16-45v)/37 .
$$
The exponents for $R,M_X,T_X,h$ are respectively
$$
 r=1/3-3v/4,\qquad m=r-13x/12,\qquad
 z=r+(m-3v+1)/2,\qquad v+x.
$$
In fact $m-3v+1=(16-45v-13x)/12\ge 2x$ on the triangle.
The positive-part operation in $b_X$ causes only an
$O(\delta)+o(1)$ perturbation even near its boundary.

The first term of (7) has power $1+2v+r<2$. The constraints
on the exponent of $\Lambda$ from absorption and the last
two terms are that it strictly exceed
$$
 r+z,\qquad (3r+z+x+4v-1)/2,\qquad
 (45r+21z+16x+48v-8)/37 .
$$
Their respective maxima are $5/24$, $40/111$ and $29/74$,
by checking the three vertices. The last maximum is attained
at $v=1/3,x=1/37$. This proves (6) by taking $\delta$ and
then the preprint loss small enough. Logarithmically many
classes preserve the strict savings. Reversing the cycle
gives the identical argument for the other opposing pair,
since the upper calculation drops both eligibility tests.

## 5. Longer distance scales [LIT + PROOF]

In the [annular lower bound](quadrangle-annuli.md) one may replace
$n^{1/125}$ by $n^{1/30}$ under the same new literature input.
The low-multiplicity cutoff for rank still needs $t\le c_1K_0$
in the original candidate system. In [the plane
calculation](quadrangle-plane-fibers.md) with its broader
crossing arcs the rank range becomes
$$
 t_0\le t\le\min(n^{1/30}, c K_0^2).
$$
All the label exclusions of §7 there remain valid. The
absolute constant $t_0$ may have to increase.

Here are the changes to the estimates. Use (5) for $H$ and put
$$
 R_t=n^\delta n^{1/3}(t/w)^{3/4},\qquad u=n^{7/40}.
$$
Global sampling of physical marks in §2 of the annular proof
and (3) cost $O(t^2(n^{13/9+o(1)} R_t^{-4/3}+n))=o(It)$.
The relevant thresholds in the local rich-circle tail now have
exponent $37/8$ instead of $9/2$ by (4). In the following
power checks take the limit $\delta=0$, $w=n^{1/3}$,
$t=n^{1/30}$. Bounds after division by their target are worst
at these endpoints, since all expressions below are nondecreasing
in $t$ and nonincreasing in $w$ after substitution. As before
a sufficiently small positive $\delta$ and smaller literature
losses suffice.

* In §3 of the annular argument the powers of $s_i,R_t$ are
  bounded by $2/5,13/120$. For the rich carrier ratio
  $J_i/s_i$ the power is at most
  $\max(0,2/5-7/20,4/5-37\cdot7/320)=1/20$.
  Hence the distinct-label test uses
  $2(13/120+1/20)=19/60<1/3$.
* For §4 the bound $R_t^2 t^2 HI$ has power at most $239/120$.
  The other carrier error after dividing by $t^2$ is
  $IR_t^3u^2/t$ of power $79/40$. Both are below two.
* For §5 use
  $r_h=n^\delta(1+(S_h/v)^{1/2}+(S_h^2/v)^{8/37})$,
  with the notation of that section only, so $v=\max(h,w)$.
  The discarded incidences per degree level are
  $O(n^{o(1)}(I/w+I n^{-2\delta}))$ with (4).
  The remaining bound divided by $t^2$ is
  $$
  O\left(n^{\delta+o(1)} I R_t^2
   \big(H+t(n/w)^{1/2}+t^{32/37}(n/w)^{16/37}H^{13/37}\big)\right).
  $$
  At the stated endpoints the largest exponent before slack is
  $3/2+373/888+(3/2+32/37)/30=2-1/888$.

The original proofs of the marking, matching, orientation,
recombination and plane estimates need no change.
