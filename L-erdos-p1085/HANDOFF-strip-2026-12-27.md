# p1085. Opposite crossings, matching, and the remaining weight

After [the convex-path checkpoint](HANDOFF-convex-paths-2026-12-27.md).
**The weighted upper bound is open.** No ProofMesh operation in this
round. The strip argument and the short-list argument below make
different statements. Keep their weights separate.

## 1. A direct upper comparison on the original convex family

[The strip inequality](quadrangle-strip.md), §§1–4. Split each
endpoint into a left and a right row tag. Every row sees all its
gaps to the same horizontal side. On each common interval measure
height order at both ends. For a rectangle without an opposite
meeting the product of its two row signs is minus the product of
its two column signs. Summation gives two nonnegative squares after
paying the repeated-index errors. The row sign on a mixed-tag path
is identically positive, so this controls the whole mixed sum by
single transverse interior crossings. This comparison bypasses
separate upper bounds on nested triangles and straightening errors.

With $Q$ the originally weighted convex subfamily of mass
$\Omega(w^6)$, one obtains
$$
 Q\le 2Y_1+o(n^2),\qquad
 Y_1=\sum_{ap\;\mathrm{crosses}\;bq}
       \gamma_p\gamma_q m^0_{aq}m^0_{bp}.
$$
The sum uses genuine surviving monotone gap copies, their tags, and
a single transverse interior crossing of the indicated opposite
arcs. The other opposite pair need not cross. The two other
multiplicities respect the two row tags. This is a raw sum with
no $U/W_{ab}$, eligibility or rank restrictions. In particular it
can involve two rows of the **same** tag. Dropping $U/W_{ab}$ on
the original family **before** completing the signed squares is
necessary to this proof. At most $32n^2$ ordered pairs enter, so
the part of $Y_1$ with completion weight $\le L^6$ is settled.
The remaining part is not controlled by the intersection budget.

## 2. A separate necessary full-rank crossing family

[The carrier moment](quadrangle-carrier-pruning.md), §3, and
[the short matching argument](quadrangle-short-matching.md).
After $o(I)$ candidate deletions, short pairs spanning one to three
original gaps that lie on locally rich circles or lines form a
matching on each list. The argument distributes carrier incidences
over graph balls, then repacks paths whose two endpoints have
exceptionally many carrier labels. This saves the small exponent
$11/1800$ in the two-label path count. One can choose one position
in each block of two avoiding every forbidden pair. The new lists
retain $I/2-o(I)$ usable gaps before the last small fixed loss.

On the newly selected graph the full raw weight of cyclic or
collinear events is $o(n^2)$ by the truncated cubic moment.
A crossing support passing through a third vertex is negligible
by the full degree second moment. Each available completion pencil
has growing multiplicity, so excluding the remaining third vertices
and singular slacks costs a vanishing fraction. The strip argument
now forces $\Omega(w^6)$ **full-rank events with a single actual
opposite crossing**. The events use sublists of step length at
most three, so they need not be original consecutive gaps.

[Distributed crossing family](quadrangle-crossing-core.md). A
capacity packing yields weights of total order $w^6$ and loads at
most $\lambda=w^5/n$ per physical gap. After pruning, each active
crossing pair carries $\gg w^6/n^2$ mass. Each active crossing gap
meets $\gg n^{4/9}\log^{-8/3}(2n)$ distinct partner circles.
With one adjacent copy fixed there are still
$\gg n^{1/9}\log^{-8/3}(2n)$ or
$\gg n^{1/18}\log^{-11/3}(2n)$ different fourth marks according
to the role. This is a new necessary witness, not a renormalization
of any old weight. A contradiction for this witness would also
exclude the planar excess range.

## 3. Verification and independent input

The separate audit session checked the strip signs, factors and
diagonal errors, proposed the direct paired lower bound and
single-crossing cleanup, and suggested the capacity argument.
It reported checking the carrier-pruning calculation. Further
review of short matching and its consequences was requested via
the local checkpoint. The full argument is a manuscript.

[Strip Lean](review-lean/P1085Strip.lean) and
[short matching Lean](review-lean/P1085Short.lean) passed locally
with Lean 4.36.0 and Mathlib. The declarations
`P1085Review.strip_equal`, `P1085Review.strip_mixed`,
`P1085Review.strip_squares`, `P1085Review.short_transversal`
and `P1085Review.ball_distribution` report only propext,
Classical.choice and Quot.sound. The strip formalization takes
the continuous differences and the aggregate array comparison as
inputs in separate lemmas. The matching proof in Lean uses Hall
with a label shared by each forbidden pair. The distribution
lemma verifies only the finite double count. No incidence theorem
or full asymptotic argument is machine checked here.

[Strip checks](check_strip.py) passed for 90 sign patterns and
39,396 weighted test rectangles, including 12,456 mixed ones.
[Matching checks](check_short_matching.py) passed for 48,926
ordered matchings, 1,865 ball recipient/radius tests, 14,000
weighted line moments and the endpoint exponent checks.

## 4. Next investigation

The target remains $O(n^2 L^6)$ or an excess contradiction.
Control $Y_1$ above the $L^6$ completion threshold or derive an
incompatibility with the distributed witness. Exploit repeated
use of a circle at many different crossings. In particular
the core cannot be ruled out just by the caps and local graph
counts. The auditor suggested a relaxed example with disjoint
blocks of $m=k^3$ convexly positioned marks and $k$ private
circles per chord, at external scales $n=m^3 k^2$ and $w=mk$.
It has the local crossing counts but needs order $nw$ circles
at those scales. Its global incidence density is insufficient.

A concrete next test is a routing graph subdivided at actual
crossings. The old packing consumes entire gaps. Try allowing
edge-disjoint subsegments of a gap to serve several different
routes, with switches through dense crossing neighborhoods. The
crossing budget is still quadratic if every local port is used
at most once. What is missing is a proof of sufficient routing,
or a restrictive small-cut alternative on a family of only $n$
long circles. An alternate approach is to give a scale-sensitive
bound on the two completion multiplicities along one recurring
supporting circle in $Y_1$.

## 5. Connected partitions of the full arrangement

[Planar partition](quadrangle-planar-partition.md). The routing
test in §4 above has a useful small-cut alternative. All simple
routes across elementary segments, with arbitrary switches,
unit segment capacities, and terminal pair capacities $k u_a u_b$,
admit total fractional mass $O(kn+k^{1/3}n^{4/3})$ even for $k<1$.
Fractional rounding uses a second factorial moment. The dual
plus Filtser's decomposition theorem yields connected parts.

**Use §7 first for localization.** The independent auditor checked
§§1–6, the short matching proof and the distributed family, and
suggested a stronger direct separator proof. Replacing vertices
by grids and using the weighted Lipton–Tarjan separator, cut
$O(I/A)$ elementary segments. All surviving gaps and contacts
are internal to connected parts. Simultaneously, every part carrying
a gap has at most $O(A^2 n/w^2)$ marks, $O(A^2 n/w)$ incidences
and $O(A^2 n^2/w^2)$ possible ordered crossing pairs. Each circle
has at most one plus its cuts many runs. Use $A=\log(2n)$ for
$o(I)$ losses or a sufficiently large constant for a small fixed
fraction. This improves the short matching threshold to
$n^{5/36}\log^{10}(2n)$ in a whole part. Apart from $o(I)$
incidences each circle supplies fewer than $n^{2/27}\log^2(2n)$
marks per part at the logarithmic scale. No new bound yet on the
two remaining completion factors. The separator alternative and
its simultaneous incidence and contact bounds are new since the
audit of §§1–6.

## 6. Repeated visits and the improved original heavy-pair cutoff

[Visits proof](quadrangle-visits.md). For multiplicity cap $M$,
let $q_{iG}$ count usable uncut gaps of support $G$ in part $i$.
The total count on entries $q_{iG}\ge r$ is
$O(Mn+M A^2 n^2/(w^2r^2))$. Indeed the number of supports in
the restricted drawing in a part is at most its own edge count
divided by $r$. This self-contained crossing estimate improves
the cutoff for **usable gaps** to $O(n^{1/18}\ell^{8/3})$ at
$A=\ell$. It also yields a second moment of return counts
without the multiplicity cutoff via the global lens tail.

For the original weighted events after $o(I)$ gap deletions,
the weight on ordered opposite circle pairs of weight at least
$n^{93/200}$ is $o(n^2)$, improving $n^{13/25}$. Two competing
bounds on $Z_C(b)$ in §3 meet at $w=n^{52/155}$ up to logs.
The first uses the new visit cutoff. The second keeps the
original denominator to bound the total over $F$ for given
$b,C$ by $2U Z_C(b)$, and uses the weighted rich-circle tail.
After removing those large indices the old weighted incidence
estimate applies. The threshold exponent required is at most
$17486/37665<93/200$. The conclusion applies to both opposite
positions. It concerns a whole ordered circle pair across all
its positions. It does **not** make the raw crossing sum small.

## 7. A simultaneous test on actual crossings and on the two pairs

[Common parts](quadrangle-common-parts.md). For a partition at
scale $A$ let $h_i(C)$ be the number of original selected marks of
$C$ in part $i$. Use $B_A(C,F)=A^{-2}\sum_i h_i(C)h_i(F)$,
$J=O(L)$ scales starting at a sufficiently large constant and
repeatedly squaring up to $w$, $B=1+\max_A B_A$.
The portion of $Y_1$ with $P(e,f)\le L^6 B(C,F)/J$ costs
$O(n^2 L^6)$, even if the common parts are unrelated to the
actual crossing. Prune the distributed family with simultaneous
minimum loads on each crossing pair and on each complementary
support pair in every active part. This gives
$P(e,f)\gg (w^3/n)^2 B(C,F)/J$ on each used ordered crossing
pair, with the appropriate new weights. See §3 for the distinct
position count on the two completing lists.

**Priority for independent checking.** Please check §7 of the
partition proof, both tails and the two different normalizations
in the visits proof, and the simultaneous load statements in
common parts. The separate audit has checked through §§1–6 of
the partition proof. No Host verification or new ProofMesh
operation was made.

All eight local Python scripts from the rank-four, orders,
four-shifts, convex, strip, matching, partition and visit
calculations passed. [Partition tests](check_planar_partition.py)
cover 729 path draws and 64,417 grid deletion patterns.
[Visit tests](check_visits.py) check 30,000 tail splits and the
power maxima above. [Lean](review-lean/P1085Visits.lean) checks
four finite steps in Lean 4.36.0 with Mathlib. The declarations
in namespace P1085Review are local_visit_bound, fixed_path_cancel,
heavy_survives_or_paid and common_part_budget. Only propext,
Classical.choice and Quot.sound appeared. Neither separator
theorem nor the full asymptotics were formalized.

## 8. Next problem

**The desired upper bound remains open.** Use the two actual
crossing supports $C,F$ and keep the order of the other two
lists $D,E$ simultaneously. The remaining case allows
$B_A(C,F)=O(1)$ across scales despite many completions.
For each fixed $D,E$ one can count the different pairs of
positions where crossing support choices satisfy this sparse
common-part condition. The minimum load in each part in §7
forces a positive lower bound depending on $K_0/R$ and on the
scale. Test whether a large set of these positions forces more
common-part occurrences on the crossing pairs or more returns
of the completing supports than the second moment in §6 permits.
The fixed-pair construction uses private connectors. A proof
must use the reuse of the **same** connectors across other
positions, or an additional geometric restriction.
