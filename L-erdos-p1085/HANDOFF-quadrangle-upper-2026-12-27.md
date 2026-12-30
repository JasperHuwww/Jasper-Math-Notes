# p1085. Weighted upper bound, current checkpoint

Follow-up to [the real-rank handoff](HANDOFF-real-rank-2026-12-27.md).
The full weighted upper bound is **open**. All changes this round
are local. No ProofMesh action or new independent review.

## Exact objective

Use the family in [the quadrangle lower bound](rank-four-quadrangles.md).
With $I=nw=\tau n^{4/3}L$, $L=\max(1,\log\log n)$, $\tau\to\infty$,
it has total mass $\Omega(w^6)=\Omega(\tau^6 n^2 L^6)$. A deletion
of $o(I)$ gap copies is permitted because each has load
$O(w^5/n)$. Prove $O(n^2 L^6)$ for the surviving weight, or obtain
a contradiction in the excess range. Preserve the original point
degrees, $W_{ab}$, eligibility and $\gamma_p,\gamma_q$ in **every**
weight. Write $F$ or $C'$ for the other fixed circle in the cycle
$a,C,p,D,b,F,q,E,a$.

## Main reductions and checks

1. [Two cyclic lists](quadrangle-orders.md) [PROOF]. The sum for a
   fixed pair is, up to a relative $O(1/K)$ error, the sum of
   diagonally adjacent products of the connector multiplicity
   matrix with the original weights and specified tests.
   The full-rank and third-vertex exclusions are too weak to
   remove the multiplicity factors. Contributions from short rank
   separations about either diagonal and in vertex tangent lists
   satisfy $O(n^2)$ bounds.
2. [Global trace estimates](quadrangle-rich-traces.md) [LIT + PROOF].
   The incidence input is [Ezra, Raz, Sharir and Zahl, Theorem 1 and
   §5.1](https://arxiv.org/pdf/2012.04204). For an oriented side
   $x,y$ and the other side at $y$ on circle $G$, the contribution
   where $G$ carries $\ge n^{3/20}$ marks reachable from $x$ is
   $o(n^2)$ after $o(I)$ gap deletions. The reachability can include
   up to $\lfloor\min(\log(2n),L\sqrt{\tau})\rfloor$ steps with
   switches at interior intersections. Once this exceptional
   contribution is excluded, opposite pairs of total remaining
   weight at least $n^{13/25}$ together carry only $o(n^2)$.
   The tightest power in that last estimate is $2-11/5400$.
3. [Averaging one cyclic shift](quadrangle-shift.md) [PROOF using
   the incidence estimate]. Replace one successor by a kernel with
   coefficients bounded by $J/h$ on its $h$-mark list, retaining
   the other three actual gaps. Summed absolute weight is
   $O(J n^{17/9}\log^{20}(2n))$. In particular any selection of up
   to $n^{1/10}$ normalized frequencies per list contributes
   $o(n^2)$ in total. This removes wide shift averages, not the
   actual shift by one. The key cancellation is summation of the
   genuine other path against the original denominator.
4. [Disjointness and crossings](quadrangle-sectors.md) [PROOF].
   Disjoint opposite circles force a short side relative to the
   diagonal or a near-parallel pair of directions. The remaining
   upper bound is explicit in the angular masses of the conditional
   two-step laws. Away from angle bands, connector crossings are
   inversions in the two base-angle orders. The unweighted
   intersection budget bounds the contribution with completion
   factor $B_{apbq}\le L^6$ by $8 n^2 L^6$. The angular mass and
   the high completion factors are uncontrolled.
5. [Local construction](quadrangle-fixed-pair.md) [PROOF]. Two
   disjoint concentric circles can support an arbitrary binary
   connector matrix multiplied by $k$, giving all $k^2$ transverse
   crossing choices with full rank on reversed adjacent cells.
   There is a version with many intermediates, local eligibility and
   bounded-below individual weights at **external** ambient scales.
   Its actual global average degree is bounded. It does not refute
   the desired global inequality.

The [exact checks](check_quadrangle_orders.py) cover the exponent
calculations, 2,880 instances of the normalization identity, 36,100
normal-direction inequalities, 196 rational crossing configurations
including the full slack rank, and small dense and masked weight
tables. The earlier finite geometry tests still pass. No theorem
of this round has been formalized in Lean. The finite checks do not
verify the global asymptotics.

## Remaining problem and continuation

After these exclusions the principal unestimated contribution can
come from many different pairs of long lists. Their participating
rows and columns may have only a few hits. The local construction
precludes relying only on cyclic order inside a single pair. Even
the case where both opposite pairs of full circles intersect but
neither pair of chosen opposite gaps intersects needs a bound.

The next test is to exploit reuse of each connector on its own long
list, across several different opposite pairs. A concrete object is
the array of sums $f(j)$ in the shift note, with one endpoint fixed
at a marked point $q$ of $F$. For a fixed gap $a,q$ on $E$ the
support in $j$ is inside $P_F\cap B_a$. Apart from the exceptional
terms this set has fewer than $n^{3/20}$ entries. The actual shift
selects one prescribed entry, and the same arc is used in three
other roles when the opposite pair is changed. The challenge is to
couple these roles without randomizing a second gap of the genuine
two-step path. If one does so, the proof of (2) in the shift note
loses the cancellation of $W_{ab}$. A direct estimate by the number
of occupied frequencies also loses the required saving.
