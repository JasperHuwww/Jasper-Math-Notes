# P1085 local checkpoint · paused 28 December 2026

**Paused at the user's request. The unrestricted upper bound remains
open.** Start with [the external handoff](EXTERNAL-HANDOFF-P1085-2026-12-28.md).
It contains the mathematical target, normalization, result, proof map
and open questions. The accompanying local archive is
[P1085 research handoff](P1085-research-handoff-2026-12-28.zip).
Nothing was sent externally this cycle. No new ProofMesh operations,
claims, leases or submissions. The earlier post #20077 concerned
the preceding digit and grid work. The separate collaborator has
finished the review and paused. No pending task for them.

## 1. Changes since the projected-pair phase

* [Double separation](quadrangle-double-separation.md) now forces
  the two strict sign orders **simultaneously** at two fixed poles,
  allowing ordinary marks to repeat on the same pole. The effective
  scale for the average block pair at positive mass is $n/X^8$.
  This corrects the $n/X^6$ heuristic in §5 of the previous
  [checkpoint](HANDOFF-projected-pairs-2026-12-28.md).
* [Joint restoration §§6–7](quadrangle-joint-restoration.md) gives
  the test-internal upper bound (5) and inverse (7). The collaborator
  checked both and supplied the consecutive-neighbor simplification
  and nested core idea. Use the displayed bottom-residue argument
  also for very thin tests. The incidence argument alone does not
  give linear recovery for $N\le s$. Use greedy recovery there.
  The version requiring all distinct endpoints has scale
  $d^4/(X^3 k^4)$ for $d=Q_0/n^2$.
* [Four turns](quadrangle-four-turns.md) preserves the collaborator's
  last separate result. The $Xk^4$ actual crossing block above
  $k\ge Cn^{5/298}$ has one eligible turn after reorientation.
  At small $k$ the alternative (2) is an obstruction, with four
  forbidden turns. Do not count it as original certified mass.
  The previous $k^4$ statement with two eligible paths still applies.

## 2. Checks and resumption

Both [P1085Double](review-lean/P1085Double.lean) and
[P1085FourTurns](review-lean/P1085FourTurns.lean) compiled locally
on Lean 4.36.0 with Mathlib. All eight axiom reports contained
only propext, Classical.choice and Quot.sound. The three four-turn
lemmas were supplied by the collaborator, saved and recompiled here.
No assertion of full formal verification.

[New deterministic checks](check_double_separation.py) passed
81,499 matrix entries, 1,188 nested layers, 9,200 cyclic tests,
3,721 inverse exponent comparisons and the exact four-turn
thresholds and clipping exponents. The projected-pair and
signed-pole scripts passed again. These runs are finished.
There is no long-running computation to recover.

On resumption, target the repeated-anchor obstruction described
in §5 of the external handoff and preserve the original $W$.
A possible additional question is to control the two further
intersections of each connector with the designated poles, using
that its end marks are actual original neighbors. This has not
been worked out. Do not assume that the site intervals contain
the corresponding physical anchors in the projected case.
The rank-five spread branch requires separate work.
