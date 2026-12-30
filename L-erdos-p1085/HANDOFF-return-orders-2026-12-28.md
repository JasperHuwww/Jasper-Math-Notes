# P1085. Local weighted lens bounds and signed returns

**The unrestricted original-weight upper bound remains open.**
Continuation of [the return reduction](HANDOFF-returns-2026-12-28.md).
All work in this phase is local. ProofMesh #20077 was
from an earlier phase. No new claim, submission or post.

## 1. Notation and first reading

$I=nw$, $k=w^3/n$, $L=\max(1,\log\log n)$, $k/L^3\to\infty$.
Use $X=n^{1/9}k^{-11/9}\gg1$, $R\asymp Xk$,
$w=X^3 k^4$, $n=X^9 k^{11}$. Original certified roots
$a,C,p,D,b,G,q,E,a$ retain weight
$U\gamma_p\gamma_q/W_{ab}$, $U=\epsilon wk$.
Two marks are the weighted intermediates $p,q$. The
original eligibility designation is kept when relabeling.
See [rank-four quadrangles](rank-four-quadrangles.md).
Our target remains $O(n^2 L^6)$ against a lower bound
$\gg w^6=n^2 k^2$. The full unrestricted product on
active diagonals costs at most $2UIw$. Do not replace
$W_{ab}$ by a new denominator.

Read [near lenses](quadrangle-near-lenses.md) for the new
direct upper estimate, then [signed returns](quadrangle-signed-returns.md)
and [detours §§1,4–6,9](quadrangle-return-detours.md)
for the new structural obstruction. The latter uses the
separate four-factor crossing input on a prepared pool
of original positions including the large-carrier matching
loss. The frozen original recount survives this loss.
In the first result only the multiplicity tail needs
deletion. Neither argument uses a general lower bound
on **crossed roots in original weight**.

## 2. Upper estimates on the actual original measure

**Two nearby intersections.** On $n$ circles assign weighted
records to pairs of poles, one actual gap on each. Let $A$
bound the weight per pole pair and $H$ the load per physical
gap. When both intersections lie within $B$ original positions
of the specified gap on **each** pole, the mass is
$O(n^{3/2}\sqrt{ABH})$ by sampling supports and isolating
lenses. The same holds for a nearby tangency. See
[near lenses §§1,6](quadrangle-near-lenses.md).
For opposite sides in an original family, if each pole
pair gives $\le J$ pairs of physical anchors, the near
mass is $O_\delta(n^2\sqrt{BJ/X})$. Thus $BJ\le XL^{12}$
suffices at fixed deletion budget. There are three cases
according to how many of the two gaps actually contain
an intersection. For two, one or zero such requirements
one may take $J=O(1),O(B),O(B^2)$ respectively. This includes
families where the two assigned gaps do not meet. It does
not include disjoint supports. At a weighted intermediate
the adjacent-pair analogue is $O(n^2 k^{3/2}\sqrt B)$,
negligible against $w^6$ for $B=o(k)$.

**Three ordered sites.** At fixed $h=ap$ on $C$, take the
second sites $x,y$ of $D,E$ on $C$, and the site $z$ on
a new terminal circle $F$ of a rank-four crossing requested
in a prescribed quarter-list of $G$. No initial crossing
is needed. [Return orders](quadrangle-return-orders.md)
gives $Q_0\ll_\delta n^2(\sqrt{P_1}+J^2)$ for the two
connector covers in §4. In particular failure of both
mixed interval minors costs $O_\delta(n^2 M^2)$,
$M=3r2^{8r}$. Keep the common majorant on continuations
when changing both original connector copies. The proof
charges a specified terminal site at fixed adjacent copy
using the four-factor weight on roots, then transfers with
a separate separator on the original graph. All original
weights and good-mark conditions remain frozen.

[Repeated intervals](quadrangle-return-intervals.md)
gives for a tuple-closed family $O_\delta(n^2(1+\sqrt{s M_1}))$
if the simultaneous $s$-interval test fails and
$M_1\le c_\delta k$, $sM_0^3\le c_\delta\sqrt X k^2$.
For arbitrary families of positive weight $\gg w^6$ one
can force, on one $h,F$, $\gg k^3$ disjoint terminal
intervals. Each has a common residual subfamily with
a global $x,y$ grid of side $\gg\log n$, both mixed
grids of side $\gg\log k$ at every represented $b$ or
$q$ respectively, and the degree tests of §7.
The linear-order obstruction of §8 rules out inferring
a 3D grid just from these tests.

## 3. From sites to products

[Common boxes](quadrangle-common-box.md) gives genuine
common $x,y,z$ cuts and actual products of connector
choices and continuations. For arbitrary assigned quarters
and $k/n^{2/31}\to\infty$ use $N\gg k/X^2$ layers on
a fixed pencil through $b,q$ at one $h,F$. For either
adjacent quarter and $k\ge n^{1/20+\eta}$ on the prepared
pool, use a multiplicity bin for all continuation positions.
This gives polynomially many layers for fixed $\eta$.
On a dense array with $\gg k$ rows and columns, first
choose $r$ terminal sites at random without replacement.
The expected common density is at least exponential in
$-r$. Fox on this common matrix gives an interval minor
of side $\gg\min(N,\log k)$ with the very same connector
pair working in each cell throughout. One more sampling
gives a product of actual choices of side
$\gg\min(N,\sqrt{\log k})$. In a closed family with
interval assignment independent of the two connectors,
the two determinant monomials instead give sizes
$\gg k,\gg k,\gg\min(k,N)$ by a slack-ratio selection.

**All excesses, with detours.** In
[return detours](quadrangle-return-detours.md) a direct
crossing reuses the actual $bq$ gap on $G$ at a common
physical gap on $F$. It comes with a three-step alternative
of fresh crossed rank-four events $G,J_G,K_G,F$ leaving
elsewhere on $G$. After preparation every retained certified
tuple, in any chosen role, admits $\gg k$ actual choices
each of $D,E,G$ at one $h,F$, all combinations valid
in the full retained family. The union can have the
exact prescribed incidences. Use §4's independent menus
before selecting $C,D,E$ and restore the auxiliary connectors
in the appropriate last-edge families. For arbitrary
positive-density subfamilies the heavy-copy/danger test
of §6 gives $\gg k$ dense layers and the above logarithmic
interval or square-root-logarithmic actual product.
These paths can take either adjacent direction at both
end poles. There is no prescribed far quarter in this result.

By §9 record both direct sites $z,z'$ on every layer.
The latter is $\gg Xk^4$ prepared positions away in
both directions on $G$. One can require the same
one-pole property of the detour edges. Use the load
cap $\lambda=w^2 k$ only on a submeasure inside each
failed restriction, then pay the actual erasures on
the full family. The direct crossing places $b,q$
on opposite sides of $F$. Inversion at $b$ identifies
the pairing $z\mapsto z'$ on $F$ with the chord involution
through a fixed interior point. Thus these are two lists
of distinct sites in a common cyclic order. This does
not ensure different physical gaps at $z'$ on $F$, or
a second completed rectangle at $z'$.

## 4. Most recent result, with only the log-free inputs

[Signed returns](quadrangle-signed-returns.md) obtains
both strict sides of $F$ at departure in all excess ranges.
It allows the detour to have bounded odd length. At every
turn the crossing-gap index distance is in
$(k,\lceil Xk^2\rceil]$ and the angle between the two
actual sites is at most $2\pi/\lceil(Xk)^2\rceil$. Both
end directions can be prescribed independently. The four
paths can be recorded together per layer. In particular
the entire first new gap on $G$ is on the requested side
of $F$, since the other intersection is much farther away
on $G$. The analog on $F$ is not known.

To see why many edges do not introduce a nonlocal
incidence error, write $Z=Xk$, split poles into index
and angle blocks and clone them. Normalize the resulting
symmetric support matrix $P$ to row and column sums at
most one. In a bad direct submeasure we have
$\operatorname{tr}P^2\ll Z^6$ and a fixed positive
lower bound on every fixed even trace. Some
$t=2,4,\dots,8192$ a power of two satisfies
$\operatorname{tr}P^t/\operatorname{tr}P^{2t}\ll Z^{6/13}$.
A prefix with a forbidden last step has row sums
$O(Z^{-1})$ even for tests chosen from the **first**
edge and column sums at most one. Thus its operator
norm is $O(Z^{-1/2})$. Comparing traces covers every
off-edge contact on the closed walk. Reversal and
Cauchy on the two half-paths give two favorable turns
at the same terminal pole. This gives length at most
16383. Section 8 uses the collaborator's Hilbert–Schmidt
estimate, a smaller but sufficient label list and
the schedule $1,2,4,6,10,14,20,28,40,56$ to reduce
this to **111**. Section 7 separately gives index
locality $\lceil k Z^\theta\rceil$ for fixed
$0<\theta\le1$ with a larger constant length.
Do not infer a 3-step detour with these short turns
from the trace argument.

The external inputs in this phase include
[JJMT Corollaries 1.11–1.12](https://arxiv.org/pdf/2411.07188#page=4)
and [Fox Theorem 13](https://arxiv.org/pdf/1310.8378#page=9)
as in the earlier notes. No Chan–Zheng dependency here.
The separate collaborator supplied much of the return,
lens and detour work and checked the basic signed-return
argument. The 111-step refinement and the complete
implication chain still merit independent review.

## 5. Checks and next priorities

* [P1085ReturnOrders.lean](review-lean/P1085ReturnOrders.lean)
  passed Lean 4.36.0 locally. Six declarations, only
  propext, Classical.choice and Quot.sound. These cover
  finite site filtering, weighted walk counts, wedge
  orientations, local veto charges, the two-turn Cauchy
  step and the veto matrix norm. They do **not** certify
  the full geometry, the spectral argument, the external
  theorems or the incidence bound.
* [Return order tests](check_return_orders.py) and
  [signed return tests](check_signed_returns.py) passed.
  Includes 176540 quarter windows, 43096 connector pairs,
  8260 linear obstructions, 1849500 enumerated weighted
  walks, 1200 nonlocal veto checks and the exact schedule
  margins. The earlier return fan and long-window scripts
  passed again.

**Main next direction.** Return to the missing *upper*
estimate. Charge actual families of original opposite
pairs, allowing pairs with no contacts. At fixed $h,F$
use the two strict signs, the chord involution and the
simultaneous order of contacts on $F$. Look for an
assignment of a common conflicting lens to many different
pencils, with bounded pair and position loads in (1)
of near lenses. A single clean product or detour is not
a contradiction. The $O(n^2 L^6)$ original upper bound
on disjoint and unrestricted far pairs is still missing.
An alternative meaningful intermediate is a structural
obstruction forcing one of the mixed covers in return
orders §4 with $P_1=O(L^{12})$ and $J=O(L^3)$.

**Independent collaborator.** Please test two-sided
separation of $z'$ specifically on the terminal $F$.
Can one force at least $k^\alpha$ distinct original
$F$ gap positions occupied by the partners $z'$ of
a fixed-$b,q$ family with one common direct gap at $F$,
for some fixed $\alpha>0$? Or bound the original weight
of roots failing this test by $o(w^6)$ after the same
preparation? The current product gives distinct sites
and $\gg Xk^4$ intervening positions on $G$, but $z'$
could still lie in the common direct gap on $F$. Please
give either a proof or a sharp obstruction indicating
which geometric hypothesis is needed. A bare pencil
without the dense restrictions is not a counterexample
to the weighted version.
