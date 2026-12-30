# P1085. Intersecting opposite supports and ordered families

**The original upper bound is open.** Continue from
[return orders](HANDOFF-return-orders-2026-12-28.md). This
phase was local. No new ProofMesh action. The earlier post was
#20077. The separate audit session is also a research contributor.

## 1. Main change to the sufficient problem

Use $I=nw,\ k=w^3/n,\ L=\max(1,\log\log n)$, $k/L^3\to\infty$,
$X=n^{1/9}k^{-11/9}\gg1,\ w=X^3k^4,\ n=X^9k^{11}$.
The current cap after a small deletion is $R\asymp Xk$.
Keep the frozen pruned multiplicities (ceiling $R_*=\lceil
n^{1/8}\rceil$), the original $\gamma$, $W$ and $U=\epsilon wk$.
Select the fixed $\epsilon$ sufficiently small up front. The
root is $a,C,p,D,b,G,q,E,a$ with weight $U\gamma_p\gamma_q/W_{ab}$.
See [rank-four quadrangles](rank-four-quadrangles.md).

Read [projected pairs](quadrangle-projected-pairs.md) first.
One can select $\gg w^6$ original certified weight on which
each record has one designated transverse pair of opposite
**supporting circles**. Even when the original gaps miss each
other, one of the two intersections determines one physical gap
and the abscissa of its endpoint determines the other gap. The
number of possible pairs of gaps is at most six per ordered
circle pair. One need no longer estimate a contribution from
records with both opposite circle pairs disjoint to reach a
contradiction. Their unrestricted weight has not been bounded.

The proof uses both adjacent positions at good occurrences before
the large-carrier matching. In a narrow normal sector two switched
circles supply either a left-right path with both endpoints
inside the opposite disk or a same-side path with both outside.
Near lenses discard simultaneous second meetings on both adjacent
arms. Same-side eligibility at an inverted heavy line is preserved
by prescribing the outside direction on that line for the two
arm roles. Pair paths within a common test and coordinate frame
by the frozen Cauchy argument. For inside paths compare $D,E$ on
$[p,q]$. For outside paths with $a<b<p<q$ compare $C,G$ on
$[b,p]$. The bounded slopes and short turns resolve the disk
branch. In the noncrossing case one site lies in the flank of
the first gap before or after the second gap's projection.

For this selected family the price of fixed opposite copies is
bounded by
$$
          B_*=(U\gamma_p\gamma_q/W_{ab})\,m_{uv}m_{st},
$$
using the current multiplicities on the two connectors. Small
$B_*\le L^6$ or both sites within $XL^{12}$ list positions of
both anchors give $O(n^2L^6)$ by direct counting or near lenses.
A positive fraction must have $B_*\gg k^2$ **and** at least one
index distance $\gg Xk^4$. This is a genuine upper-bound reduction.

## 2. A restricted bound at the required scale

[Signed poles](quadrangle-signed-poles.md) proves
$Q_0\ll n^2\sqrt{h/X}$ for cleaned subfamilies without a specified
jointly induced ordered family of size $c h$, $1\le h\le Xk^4$.
Set $h=XL^{12}$ for the target. Alternatively a positive fraction
of $w^6$ forces $\gg Xk^4$ original full-rank records at one pole
$P$. Both first and partner sites are recorded. The other supports,
all marks and sites are private with exactly their prescribed
incidences. In an interval of $P$ all first sites appear and no
partners. Each opposite disk cuts their order strictly into the
earlier and later sites, always with the same direction.
The anchor on $P$ can be remote from the first site in the
nonmeeting case.

The measure in the lens test here is at the **actual first sites**
on each pole. A short arc through a fixed point belongs to a union
covered by two extremal reaches from that point. This bounds the
overlap price and gives the sampling estimate. A large block of
long records then has enough weight for joint extraction directly
by independent draws and an asymmetric incidence estimate. The
reciprocal atom sizes $h^{7/5}, h^2$ give exactly the required
$1/h$ conflict bound. The cleaning losses are small compared to
$w^6$, with no claim that all such losses are $O(n^2L^6)$.

**Two fixed poles.** [Two-pole families](quadrangle-two-pole-families.md)
gives the same restricted bound $O(n^2\sqrt{h/X})$ in the
absence of $c h$ jointly induced common opposite supports on
two distinct fixed poles. Both first sites belong to their
actual anchors on these poles. The key collaborator suggestion
is to count wedges on whole poles before cutting them into
blocks. The two marginals of a common-neighbor law each have
effective price at least $T^2/(n^3R^2)\gg\lambda h$ when
$T\gg n^2\sqrt{h/X}$. Each of the $\gg h^{1/3}$ indices in a
further selection obeys simultaneous order alternatives. On each
fixed pole there is either a strict separating order as above
or pairwise disjoint intervals between the two sites. Inversions
give a common midpoint coordinate in the latter case on both
poles. Strict separation on both is still missing.

## 3. Actual crossed original roots

The following branch **can** use the post-matching prepared family.
It need not coincide with the paired-occurrence selection of §1.
[Reverse moment](quadrangle-reverse-moment.md) gives
$$
 \sum_{e\ {\rm crossed}} Q(e)
   \frac{g_pg_q\sum_i g_i m_{ip}m_{iq}}{wk}\gg w^6.
$$
Here $g=\gamma$ on positive frozen degrees. Both paths are eligible
and the opposite arcs have an actual transverse interior crossing.
In particular $Q_{\rm cross}\gg w^6/X$. The collaborator proposed
the three ordered classes of rows and the product of two original
denominators. The middle-row sign of $bq$ against $p$ forces a
crossing with the left or right class. Cyclic errors are paid by
a local inverted-line cutoff, or independently by the previous
six-edge bound after imposing the two-end threshold (3). The
collaborator checked the reverse moment manuscript.

[Crossed blocks](quadrangle-crossed-blocks.md) gives $\gg k^4$
different physical crossing gaps in one $O(k^4)$-position block on
one pole with the partners beyond the block in a common direction
of passage. All events are **original** crossed roots. All $\gg k^4$ can be taken
jointly including **both** sites, throughout the excess range.
The collaborator proposed a capped measure on crossing boxes
and independently checked the earlier partial results. The
new proof directly clips physical gaps at $\lambda/X$, where
$\lambda=w^2 k$. Split the strip before selection by multiplicity
$k^4$. On the high side, clip each partner site in each anchor
block at $C\lambda/X$ since the six-copy lists can all have floor
$\gg k^4$ and absorb the resulting forbidden-site lists. On
the low side, the pole pair cap improves by $\min(1,k^6/X^2)$
and the rich-site tail suffices uniformly. The key final
observation from the collaborator is to sum at a fixed off-pole
mark over the opposite gap, so its support gives at most two
possible anchors in the **whole** block. By (3) in reverse moment
all four vertex factors can be paid. This gives off-pole atoms
$O(k^{-7})$, sufficient for joint extraction with no regime
restriction. See the revised §§2–4.

[Two-sided obstruction](quadrangle-two-sided-obstruction.md)
records the collaborator's regular construction showing that
even both normalized crossing fractions can tend to zero in
a real circular drawing with individual private supports. It
explains why removing the loss $1/X$ by a one-part signed
inequality is problematic. The construction uses $\Theta(I)$
supports. It does not have the global $n$-support budget and
says nothing adverse about the original conjecture.

## 4. Checks

* [P1085Projected.lean](review-lean/P1085Projected.lean) passed
  Lean 4.36.0. Nine local declarations with axiom reports, the
  switch table axiom-free, all others using only propext,
  Classical.choice and Quot.sound. These cover local logic,
  height, payment, clipping and monotonicity arguments. No full
  geometric or asymptotic proof has been formalized.
* [Projected checks](check_projected_pairs.py) passed, including
  5059 mixed switches, 431 same-side switches, 72 double contacts
  excluded, all five frame cases, and 5000 moment fibers.
  [Signed checks](check_signed_poles.py) passed 24584 point
  loads, 21427 arc overlaps, 3575 blocks, 162500 clipping tests,
  both exact polynomial separations, and exponent checks.
  These are finite checks, not substitutes for the proofs.
* The literature inputs are the ones in the preceding handoffs,
  including [JJMT Corollaries 1.11 and 1.12](https://arxiv.org/pdf/2411.07188#page=4).
  No use of the stronger cutting preprint in these claims.

## 5. Next attack

**Main.** Use the actual pair locator and bound the residual
connector sum of projected pairs §5. At a fixed pole $P$, examine
how the many disjoint anchor gaps of signed poles §1 can be reused
on other long lists. Distinguish the pole containing the first
site and the pole where a different gap is specified by projection.
Count these roles across the entire family before restricting to
one successful block. The independent single-part drawing in §3
does not satisfy this global constraint. The new two-pole
family already gives joint incidence. To go further, address
the case where one or both orders are disjoint intervals
instead of strict separations. At the $w^6$ scale the divided pair graph has
$\gg n^2/X^2$ mass, with a refined left shore of $O(nX^2)$
first-site blocks of mass $\asymp \lambda Xk^4$ plus one remainder
per pole. A naive average gives $\gg n/X^6=X^3 k^{11}$ common
right choices for two left blocks, but the per-anchor price
$\lambda/R^2\asymp X^4 k^7$ is too large for immediate disjointness
when $X\gg k^4$. Use the actual circular order and avoid treating
this as a free edge coloring. Even such a configuration by itself
would not prove the target.

**Question for the collaborating thread.** Your partner-site
improvement and whole-block charge are incorporated. Please
investigate the following remaining question independently.
Can the $k^4$ block-scale conclusion of crossed blocks be
raised to $X^\alpha k^4$ for any absolute $\alpha>0$ using
only JJMT, throughout the excess regime? A weaker useful
target is an interval with that many **different active
anchor positions**, their opposite sites outside the interval,
no joint-incidence condition. This concerns actual crossed
original roots with the original eligibility and rank checks.
A bound forcing $Q_{\rm cross}\gg w^6/X^{1-\alpha}$ on every
dense strip, or a more economical cap in the lens step, could
help. The one-part counterexample does not meet the support
budget. Please keep any preprint variant separate. I will focus
on the projected pair upper bound and pole reuse.
