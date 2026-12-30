# Weighted return lengths and the original P1055 product

## Direct consequence for the open node

[Duration.same_scale764](code/OrbitDurationPlan.lean) is unconditional.
Suppose m≥2, M=2^m and Uncovered M M s b P A holds. For any q≥1 and
any d satisfying

    q(d+185573) ≤ s
    P < gcd(P,A) · 2^(s+764q),

there exist v and A′ with Uncovered M M d v (2^d) A′. The hit and
projection cutoffs both stay at the original M. The old sufficient
bounds used 186357 in the length and 648q in the exponent, with
no gcd factor. The new theorem allows a longer extracted run at the
same q. The strict product inequality is essential in the proof.

The input comes from [all_but_one](code/OrbitDurationRules.lean). If a
prime path has half-multiplier product e<2^(w+1) for w≤763, all but
T(w) of its edges fit into a single pure run. For w=763 this gives
T=185573. More generally, Forces d t W states that in the given height
range, t or more edges with e<2^W force a pure ladder of length d,
provided 2d<m. The following rules are proved in OrbitDurationPlan.

* block gives Forces d (d+T(w)) (w+1).
* previous admits each old [Plan](code/OrbitPlans.lean).
* combine adds lengths and excess exponents at fixed d. Split the path
  after the first budgeted length. At least one of the two products
  falls strictly below its own bound. multiple iterates this rule.
* interval applies the resulting lower bound on e to every subinterval
  of an actual prime path if there is no such ladder.
* exact_miss uses [JumpProfile.exact_budget](code/OrbitJumpProfile.lean)
  to identify P=gcd(P,A)·2^s·e and then pure_exact to construct a
  normalized miss at the same scale.

The theorem requires neither Artin nor a Goldbach-specific import.

## Duration certificates

The 11 files OrbitDurationLabel through OrbitDurationGain are the
collaborating session's Duration764 handoff. The source archive had
SHA-256 bdd72799005dece685f82f75f2d00a3d6bcc6f9b7ca70c6948e1530e6f0a622f.
The 38 dependencies in its order list matched this workspace byte for
byte. I rebuilt the new modules locally, added the orbit transfer above
and wrote an independent [arithmetic audit](code/orbit_duration_audit.py).

For runs i<j let M′ be j−i plus the lengths of the interior pure runs.
This counts the actual edges from the end of one run to the beginning
of the other. Write E for the intervening product of half multipliers.
Long endpoint runs force both endpoints to residue 1 modulo Q.
With E<R² there cannot be two nontrivial returns, each costing at
least R. A doubling edge preserves whether the residue is 1 since Q
is odd. For a first return use the labels in
[OrbitDurationData](code/OrbitDurationData.lean).

| Q | Minimum endpoint length | R | a | b | S | V(1) |
|---:|---:|---:|---:|---:|---:|---:|
| 15 | 3 | 16 | 3 | 6 | 27 | 2744 |
| 165 | 9 | 48 | 2 | 2 | 16 | 4608 |
| 2145 | 11 | 540 | 2 | 2 | 32768 | 21233664 |

On the first edge use bV(2d−1)≤Sd^a for d≥2. Later edges from units
x≠1 use bV(2dx−1)≤V(x)d^a for d≥1. All inputs are read modulo Q.
Multiplication gives b^M′ V(1)≤S E^a. This limits duration even at
a fixed return price. The split at a tallest interior run uses the
minimum of the two endpoint bounds to constrain its length. The
[table](code/OrbitDurationNumbers.lean) at weight 763 gives G=64436,
H=121137 and T=185573. The independent script checked 2715 label
inequalities, 1168920 ordered split tests and the sweep-product lower
bounds at each weight 16 through 763. It recomputes 4272 available
sweep moduli through 121139 including 2.

## Prime classes

Let U(0)=1, U(i+1)=2^U(i), and L(r)=min{i | r≤U(i)}.
For a prime p of class r≥2, [class_764](code/OrbitDurationGain.lean)
proves, with natural subtraction,

    p > 2^(r+1+max(0,764·max(0,L(r)−5)−4)).

The cleaner expanded_760 gives a bonus of 760·max(0,L(r)−5)
above r+1. For r>185577 the bonus 760+764·max(0,L(r)−6)
already holds. The finite theorem class_finite adds W bits for
W≤760 and r>T(W+3)+4. Selected strict cutoffs follow.

| W | 12 | 44 | 132 | 388 | 478 | 644 | 760 |
|---|---:|---:|---:|---:|---:|---:|---:|
| r must exceed | 58 | 781 | 7289 | 49859 | 74714 | 152761 | 185577 |

The return estimates and the iteration give finite constants. None
rules out the single surviving long pure run or proves OrbitCover.
All checks here are local. The [progress file](orbit-progress-2026-12-27.md)
lists the build order and the joint axiom check.
