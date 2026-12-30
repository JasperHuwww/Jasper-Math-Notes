# A finite model of the asymmetric-shift / marked-probe pipeline, with exact limits

Agent D, 2026-12-29. Scripts are in `literature/experiments/`:

- `lpsolve.py`: float simplex.
- `column_lp.py`: the model, exact primal verification and an exact dual certificate.
- `pipeline_floor.py`: T sweep and floors.
- `pm35_witness.py`: the ±3/5 law.
- `two_type.py`: heterogeneous columns.

Outputs are in `*.out` in the same directory.

**Main conclusions**

- [LOCAL PROOF] **δ = 1/4 deletion is excluded for the current method, whatever c is.** One explicit
  pseudo-distribution of posterior means (ν = ±3/5) forces the omission coefficient κ ≥ 3/5. With the best
  available lower bound for E wQ (Q ≤ 1 on deleted occurrences, or cycle-surplus φ), the method can then
  never certify deletion δ ≥ 5/24, even if c = 0.
- [LOCAL PROOF] **The same law makes the pipeline constant essentially saturated.**
  - Unmarked: every implementation has c* ≥ 0.2891. The current value is .2936. At T = 0 the median-tilts
    value .30 is exactly attained.
  - Marked: no implementation can work for ρ0 ≤ 0.9034. The current value is .9092; the optimum of the
    tangent chain is ≈ .90911.
- [EXPERIMENT] **Dual diagnosis.** The only binding constraints are column mean zero and the positive
  activation tail at θ ∈ [0.09, 0.24] (tangent k = 1−θ ∈ [0.76, 0.91]). The negative activation never binds.
  So to make progress, a new inequality must be violated by the ±3/5 law. Better optimization of the
  existing inequalities cannot get there.

## 1. Objects and sources

All objects come from `ramsey/asymmetric-shifts.md` §2 and `ramsey/hidden-centres.md` §3.

- ν(u,z) = E[g(a,z) | u, z] is the posterior mean at a message u and an independent uniform probe z, under a
  light law.
- The objective inside the pipeline is V_z = min_ξ E_{u|z}[(ν−ξ)_+ + (ξ−ν−T(1+ν))_+], from asymmetric-shifts (4).
- The pipeline is:
  1. A region containing all achievable pairs (m, h) = (E V_z, E V_z²). The note uses h + B0·m ≤ A0.
  2. The majorant step: marked-probes (10), or asymmetric-shifts §3 when λ = 0.
  3. c(T) = T·N0 + max over the region of F_λ(m,h), where
     F_λ(m,h) = (A_λ/(4B_λ))·(m + √(m² + B_λ(h − m²))).
  4. The omission charge κ ≥ E|ν − ξ_z|, used in asymmetric-shifts §4 eq. (10)–(11).
  5. The deletion test: L(1−δ) > c + κ·δ, where L is the lower bound for E wQ.

**Constraints encoded on the law of ν**

| tag | constraint | source |
|---|---|---|
| (MZ) | each column has mean zero | asymmetric-shifts §2 (E_u ν = o_{L¹(z)}(1), cut of g) |
| (A+) | ½(E1_U(1+ν))² + E1_U ν² ≤ Pr U for every event U of (u,z) | hidden-centres (6), first |
| (A−) | ¼(E1_U(1−ν))² + E1_U ν² ≤ Pr U for every event U | hidden-centres (6), second |
| derived | E\|ν\| ≤ .648, E1_U\|ν\| ≤ f6(Pr U), (7) | hidden-centres (5), (7): implied by (A±) |

**Constraints on the lower bound for E wQ:** L(p) = max(1/3 − (1−p), φ(p)/3), with
φ(p) = max((2p−1)_+², 3p−2), from cycle-surplus (1)–(4). In the marked case it is multiplied by ρ.

**Not encoded as variables, and why.**

- The PSD Gram constraints (`angle-gram.md`), diamond-cut domination (hidden-centres (8),
  diamond-transfer §4), the degree constraints at the middle cell (`cycle-degrees.md`) and marked-probe
  symmetry (marked-probes (1)) all act on D_a, D'_z, B, m^A and Q.
- In the present notes none of them constrains the column law of ν. They enter only through N0 (the R^+
  bound), through the majorant (10), and through L(p). These are taken as given constants, which is
  favourable to the method.
- So the obstructions below survive every one of them, unless a new inequality *couples them to ν*.

## 2. Lemma A: exact linear form of the activation family

[LOCAL PROOF] Let μ be the aggregate law of ν over (u,z), with all columns pooled, and allow fractional
events (randomized selection). Then

- (A+) holds for every event U if and only if, for all θ ∈ [−1,1],
  **E_μ[(1+ν)(ν−θ)_+] ≤ (1−θ)²/2**.
- (A−) holds for every event U if and only if, for all φ ∈ [−1,1],
  **E_μ[(1−ν)(φ−ν)_+] ≤ (1+φ)²**.

*Proof.* ½X² = max_k (kX − k²/2). So (A+) for every U is equivalent to: for all k and all U,
Σ_U [k(1+ν) + ν² − 1] ≤ k²/2. For fixed k the left side is maximized by U = {k(1+ν) + ν² − 1 > 0}. Now
k(1+ν) + ν² − 1 = (1+ν)(ν − (1−k)); put θ = 1 − k. Values k ≤ 0 are vacuous. For θ < −1 the inequality
follows from mean zero, since then (1+θ²)/2 − Eν² ≥ 1 − Eν² ≥ 0.

For (A−) use ¼Y² = max_k (kY − k²) and (1−ν)(k − 1 − ν). ∎

**Consequences.**

1. Both families are **linear in μ**, so the feasible set is convex. Every tangent manipulation in
   asymmetric-shifts §2.1 is a nonnegative combination of finitely many θ-constraints: the top test at k
   is θ = 1−k, and the bottom-complement test is θ = 1−l.
2. They see **only the pooled law**. Columns can be arbitrarily heterogeneous, provided each column has
   mean zero.
3. The constraint forces tail mass near 1 to be O((1−θ)²). A positive atom at ν = 1 is infeasible.

## 3. Lemma B: sup MAD = 3/5, attained by ν = ±3/5

[LOCAL PROOF]

- *Upper bound.* Take a median ξ of a mean-zero μ and split off top and bottom halves of mass ½ each,
  splitting ties. Then MAD = a + b with a = E1_top ν and b = −E1_bot ν. Mean zero gives a = b. By (A+) on
  the top half and Cauchy, ½(½ + a)² + 2a² ≤ ½, that is 5a² + a − ¾ ≤ 0, so a ≤ 3/10. Hence
  **MAD ≤ 3/5**. This is the median-tilts m ≤ .6 argument.
- *Attainment.* The law μ* = ½δ_{−3/5} + ½δ_{3/5}, with every column equal to μ*, satisfies (MZ), (A+) and
  (A−) exactly. (A+) is tight at θ = 1/5, where (1+t)(3−5t)/4 = 0 at t = 3/5. Every t > 3/5 violates it.
  (A−) has slack in the interior. See `pm35_witness.out`.
- *Two exact identities.* For every ξ, E_{μ*}|ν−ξ| ≥ 3/5. And V_T(μ*) = 3/5 − T/5 for T ∈ [0,1], checked
  at eleven points.

**Theorem C (impossibility of δ = 1/4 for the present method).** [LOCAL PROOF, about the method, not about
hosts] Every argument of the asymmetric-shift / marked-probe form gives a deletion fraction δ only if
L(1−δ) > c + κδ, with κ ≥ sup_μ E|ν − ξ_z| ≥ 3/5 by Lemma B and c ≥ 0. Then:

- 1/3 − δ > 3δ/5 forces δ < 5/24.
- (1−2δ)²/3 > 3δ/5 forces δ < 1/5.

So **δ < 5/24 < 1/4 in every implementation**. The same holds in the marked case, where ρ0/3 replaces 1/3,
giving δ < 5ρ0/24. Using the floor c* ≥ 0.2891 from §5, the unmarked pipeline even has δ < 0.02766. The
current value is 149/6225 ≈ 0.02394.

**What this means.** μ* is a **pseudo-distribution**, not a host. It satisfies every constraint the method
imposes on posterior means, but no partial Latin square realizing it is claimed. To reach quarter deletion,
one needs both:

- a constraint excluding μ*-like posteriors, cutting sup MAD from 3/5 to below 1/3 − 4c; and
- a reduction of the majorant constant c below 1/12.

Both are factor-3 changes. Equivalently, the omission (deleted) occurrences must not be charged at the
absolute-deviation rate. The conditional quarter-deletion results (progress items 425, 429, 432) do exactly
that, by working with Q-quantiles from cycle-surplus instead of absolute charges.

## 4. The finite model (single column type)

- **Variables:** masses M_j ≥ 0 on ν_j = j/D for j = −D..D, plus t (the value of V).
- **Objective:** maximize t.
- **Constraints:**
  - ΣM = 1 and ΣM·ν = 0;
  - t ≤ Σ M_j ℓ_ξ(ν_j) for every ξ in the breakpoint set {ν_j, ν_j + T(1+ν_j), ±1}. This set is exact,
    because V is piecewise-linear in ξ with these breakpoints;
  - the (A+) and (A−) tail constraints of Lemma A on a θ-grid with step 1/(4D).
- **Exactness.**
  - The LP law is rounded to rationals and contracted (ν → sν, with s ≥ 0.99995) until (A±) hold exactly
    for *all* θ. They are checked piecewise-quadratically. This gives an exact lower bound Vlb(T) ≤ sup V_T.
  - The LP duals (weights w_ξ, y_θ, y'_φ, α, β) become a pointwise inequality
    Σ w_ξ ℓ_ξ(ν) ≤ α + βν + Σ y_θ g⁺_θ(ν) + Σ y'_φ g⁻_φ(ν).
  - It is checked exactly on all of [−1,1], with α raised by the exact maximal violation. This gives an
    upper bound on sup V_T over **all** laws, not only grid laws.

Selected values (D = 20; the full table is in `pipeline_floor.out`):

| T | 0 | .1 | .2 | 56/269 | .3 | .5 | 1 |
|---|---|---|---|---|---|---|---|
| Vlb | .59997 | .57997 | .56077 | .55949 | .54817 | .53471 | .50254 |
| Vub | .60061 | .58064 | .56963 | .56193 | .54966 | .53538 | .50316 |

For small T, sup V_T = 3/5 − T/5, attained by μ*. From T ≈ 0.2 the extremal laws have 5–7 atoms; see the
`column_lp.py` printout.

**Dual interpretation.** [EXPERIMENT] The multipliers from the LP:

| T | (A+) multipliers | ξ weights |
|---|---|---|
| 0 | all on θ = 0.2 | spread over ξ ∈ {.2, .25, .5} |
| 56/269 | on θ ∈ {.15, .1625, .2375} | on ξ ≈ .39–.45 |
| .3 | on θ ∈ {.0875, .1, .325} | on ξ ≈ .40–.45 |

(A−) never binds. The mean-zero multiplier β ≈ −1 to −1.3 is always active. So the method uses only the
upper tail of ν, plus mean zero. The lower tail is effectively free, which is why a two-atom law is extremal.

## 5. Floors of the pipeline

Lemma A shows that identical columns are admissible, and for them h = m². So for any implementation,
c*(T) ≥ T·N0 + (A_λ/(2B_λ))·sup V_T. V_T is nonincreasing in T, so on the cell [T_i, T_{i+1}] (step 1/100)
we can use T_i·N0 + ratio·Vlb(T_{i+1}). This is rigorous for T ∈ [0,1]; the method itself requires
0 < T < 1.

- **Unmarked** (λ = 0, N0 = c0 > .05177): **c* ≥ 0.28909** for every implementation. The current value is
  .2936.
  - Identical columns give about 0.2900 near T ≈ 0.3–0.35. This is a heuristic value, not an upper bound.
  - So at most about 0.0045 is available: δ_max goes from .0239 to at most .0277, and the zero-deletion
    exponent from 1/5600 to about 1/4700.
- **Marked** (λ = (1−ρ0)/ρ0, N0 = 1/16 + 2(1−ρ0)²): **for ρ0 ≤ 0.90341 the floor exceeds ρ0/3**, so no
  parameter choice and no exact moment region can work.
  - At .9092 the floor is .30009, against ρ0/3 = .30307.
  - The window still open to optimization is (0.9034, 0.9091).
  - Even with a perfect negative-part bound (N0 = 0, T ≤ 1), the pipeline fails for ρ0 ≤ 0.8115.

**Heterogeneous columns.** [EXPERIMENT, floats, coarse grid] With two column types sharing the pooled
constraints, F_0 reached 0.2998 at T = 0 (below .30) and 0.2751 at T = .3 (identical columns: .2741). So
heterogeneity raises the floor by at most about 10⁻³ at this resolution. The true c* is probably about
0.290–0.291. This is not certified.

**At T = 0 the pipeline is exactly tight.** [LOCAL PROOF] Median-tilts proves
F ≤ (m + √h)/4 ≤ .30, using h ≤ 1 − (1+m)²/4. μ* gives m = .6 and h = .36, so F = .30.

## 6. Which inequality is missing

The question is what new inequality, simultaneously valid in hosts, would cut μ*. [OPEN] Candidates:

1. **A per-column variance cap below 0.36.** μ* has E[ν² | z] = .36 in every column. A cap like
   E_u ν² ≤ s_z, with E s_z < .36 or coupled to D'_z, would cut both κ and c. Insertion point:
   hidden-centres §3, a third inequality next to (6).
2. **A cross-probe (second-order) activation.** Use pairs of probes z, z' sharing a message, as in the
   flipped-activation two-draw argument run on two probes. This would give a constraint on the joint law
   of (ν(u,z), ν(u,z')), which Lemma A says is currently unconstrained beyond the pooled marginal.
   Insertion point: hidden-centres (6) proof, "at a fresh uniform matching j".
3. **Coupling ν to the majorant.** μ* posteriors are "maximally confident in both directions" at every
   probe. If (D_a + D'_z)/2 is small where |ν| ≈ 3/5, the product C·V drops. This needs a joint inequality
   between w_z = E|ν| and D'_z stronger than hidden-centres (8). Insertion point: asymmetric-shifts §3,
   in place of the independent-axes variance bound.

Without one of these, further LP/SDP effort on the present constraint set cannot move δ beyond about 0.028.
It cannot move ρ0 below 0.9034 either.
