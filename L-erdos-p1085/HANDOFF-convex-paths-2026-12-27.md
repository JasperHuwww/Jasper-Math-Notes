# p1085. Convex path checkpoint

This follows [the previous upper-bound handoff](HANDOFF-quadrangle-upper-2026-12-27.md).
The full $O(n^2L^6)$ weighted bound and the planar excess contradiction
are **open**. This round is local. No ProofMesh operation or independent
review. Several components were checked in local Lean as detailed below.

## Main new result on real, unshifted gaps

Read [the convex selection proof](quadrangle-convex-paths.md) first.
Use the ordinary [rank-four construction](rank-four-quadrangles.md),
$w=I/n=\tau n^{1/3}L$, $\tau\to\infty$, $U=\epsilon w^4/n$.
Preserve $D,\gamma,W$, all original thresholds and rank tests.
There still exists mass $\Omega(w^6)$ on the following subclass.
This suffices for a contradiction if the subclass is bounded by
$o(w^6)$. An upper bound on this subclass alone is not an upper
bound on every originally counted tuple.

Choose generic horizontal projection, reflect vertically once if
needed, and order the cycle $a,C,p,D,b,F,q,E,a$ so
$x_a<x_p<x_q<x_b$. Both two-step paths are strictly convex graphs
made of lower-circle gaps. At each intermediate there is a strictly
upward jump of the tangent slope. Both paths are eligible. There is
one fixed slope $t_v$ at each vertex with
$$
 t_u < f'_G(x_u) < s_{uv} < f'_G(x_v) < t_v
$$
on every used gap $uv$ in the left-to-right orientation, where
$s_{uv}$ is the secant slope. The used gaps on each circle form
a matching. Directed switching is always convex. The endpoint
relation $u\prec v$ defined by $x_u<x_v$ and $t_u<s_{uv}<t_v$
is transitive.

**Proof mechanism.** At each good intermediate pair the two gaps
belonging to the same circle. Order these circles by tangent
slope within each semicircle class. Splice the left gap of an
earlier circle to the right gap of a later one. After inversion at
the intermediate, the dominant exceptional lines forbid a triangle-free
graph of ordered splices. The light line error is $o(1)$ in the
sense of an arbitrarily small fixed fraction. A tangent tie costs
$O(1/K)$ since tied circles share no second mark. The two
semicircle classes, good-vertex degree estimate and half of the
**ordered** support budget leave at least $Iw/200$ path weight.
Cauchy with denominator $W$ retains same-class pairs. Use the
stricter fixed threshold $10^{-7}U/R^2$ inside the proof and
charge all rank losses absolutely against the unrestricted product.
Rank separation gives a common random slope selection with a
positive absolute success probability. It can supply populated
windows on both sides of $t_v$.

## Exact split for the upper-bound problem

Only the opposite arcs $pb$ and $aq$ can meet. On their shared
interval $[x_p,x_q]$ compare $f_D$ and $f_E$. There are three cases.

1. **Actual meeting.** The part with
   $B=(U/W_{ab})\gamma_p\gamma_q\bar\mu_{ap}\bar\mu_{bq}\le L^6$
   costs at most $8n^2 L^6$, with surviving multiplicities in $B$.
   The case $t_p>s_{pq}>t_q$ forces a meeting. Large $B$ is open.
2. **Disjoint arcs, strictly crossing chords.** One point lies
   in an opposite circular segment. Each slope in an explicit
   interval at this point gives a line cutting the opposite gap
   twice. Every fixed test point, or direction at infinity, witnesses
   at most two such gaps per circle. Hence if a probability law
   gives the union of those lines measure at least $\zeta$,
   the weight costs $O(nwU/\zeta)$. See §§8–10. When $p\prec q$,
   many actual tangent slopes at the marked intermediate lie in
   this interval. If that case carries positive normalized mass,
   a set of vertices of total original degree $\gg I$ has assigned
   windows obeying the uniform bound (4) of §9 at **every** test
   point and direction. There is no global lower measure bound.
3. **Disjoint arcs, no strict chord crossing.** One intermediate
   lies in the closed triangle formed by the other three vertices.
   The two possible orders are explicit in §10. In particular
   this is not a general four-point configuration. The
   [two-gap test](quadrangle-nested.md) uses lines through the inner
   point. They meet both outer gaps. If a line also cuts a companion
   gap on one of the outer circles, a fixed test point on that line
   sees only $O(1)$ candidate gap copies per circle. A window of
   positive test measure $\zeta$ costs $O(nwU/\zeta)$. One can
   follow $r$ original marks at cost $O(rnwU/\zeta)$. Empty
   windows require fans of at least $r\eta K$ distinct marked points
   from each of the two outer pencils below both inner secant lines,
   outside an $O(\eta w^6)$ exceptional weight. Small nonempty
   windows and the large fans remain uncontrolled.

A separate [cap discrepancy estimate](quadrangle-caps.md) works
without convex selection. For genuine gap copies, the error from
straightening is at most $4wU(4n+V)$ in the crossing argument,
where $V$ measures changes along original lists of the two exact
conditional laws on cyclic intervals of caps. The trivial $V\le4I$
has no saving.

## Four simultaneous cyclic shifts

[The shift estimate](quadrangle-four-shifts.md) extends the previous
one-side calculation. Change any $s=1,2,3,4$ sides to arbitrary
marked chords at coefficient at most $J/h$ per oriented list of
length $h$. Keep distinct circles, original degrees and denominator.
After $o(I)$ deletions the absolute weight is
$O(n^{2-s/9}(J\log^3(2n))^s)$. This uses the weighted point-line
estimate after inversion for one changed side of a path, and the
two intersections of distinct circles for two changes. Thus up to
$n^{1/10}$ normalized frequencies per list can be subtracted on
every side simultaneously at cost $o(n^2)$. With the additional
original endpoint support mask, $n^{3/25}$ frequencies per side
are allowed. A single genuine shift remains beyond these estimates.

## Checks and next target

[Exact shift tests](check_four_shifts.py) passed for all endpoint
exponents and 160,860 paths over 600 diagonals on a small grid.
[Convex and cap tests](check_convex_paths.py) passed for 117,649
heavy-line label words, 274 polygons, 3,425 point/circle tests,
7,950 longer arc tests, 1,442 convex paths, 2,813 triangle
containments and 135 twice-cut cases. The original geometry
and order test scripts passed too. Finite tests leave asymptotic
and selection arguments to mathematical review.

[Heavy-line labels](review-lean/P1085Splice.lean) and
[double cuts](review-lean/P1085Cuts.lean) passed Lean 4.36.0 with
Mathlib. The declarations `P1085Review.splice_triangle_free`,
`P1085Review.splice_bad_pairs`, `P1085Review.cuts_between_secants`,
`P1085Review.overlap_or_cuts` and `P1085Review.nested_below`
each report only `propext`,
`Classical.choice` and `Quot.sound`. The first pair takes uniqueness
and separation of heavy labels as hypotheses. The second pair
applies to continuous graphs on the prescribed intervals. It
allows empty secant intervals, so the strict chord-crossing test
must still be checked in the application. Neither file verifies
the entire geometric reduction, the asymptotics or the target node.

For continuation use the actual paths in §§5–10. One concrete
problem is to bound the number of ordered pairs of intermediates
at a fixed diagonal for which the triangles are nested. For an
intermediate $z$ use the point $(s_{az},s_{zb})$. In the order
$x_p<x_q$, the crossing of straight chords is precisely simultaneous
increase in both coordinates. Triangle containment reverses one
of the two comparisons. One must retain the conditional path
weights and exploit reuse of a whole circle on many diagonals.
An isolated diagonal with a decreasing sequence of slopes does
not supply a bound. In the twice-cut case try testing (4) against
the tangent lines and incidences of the selected circles themselves.
Any argument for just one class must exclude positive normalized
mass in the other classes before it can settle the contradiction.
