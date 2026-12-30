# Optimization team (Agent D): summary and ranked directions

2026-12-29. Details are in `marked-probes-calibration.md`, `lp-model.md` and `extractions.md`. Scripts and
outputs are in `literature/experiments/`: `calib_marked_probes.py`, `opt_marked_params.py`, `lpsolve.py`,
`column_lp.py`, `pipeline_floor.py`, `pm35_witness.py`, `two_type.py` and the `*.out` files. Everything is
stdlib Python, run with `python3 -I`.

## Results, most important first

1. **[LOCAL PROOF, about the method] Quarter deletion is impossible for the asymmetric-shift /
   marked-probe method.**
   - The pseudo-distribution ν = ±3/5 has every column equal, with mass ½ on each value. It satisfies
     column mean zero and both activation inequalities of hidden-centres (6) exactly. (A+) is tight at
     θ = 1/5.
   - It forces the omission coefficient κ ≥ E|ν − ξ| ≥ 3/5 for every shift ξ.
   - Hence δ < (1/3 − c)/(1+κ) ≤ 5/24 < 1/4, even with c = 0. In the marked case the bound is 5ρ0/24.
   - It is a pseudo-distribution, not a host.
   - Proof: `lp-model.md` §3 (Lemma B, Theorem C). Exact check: `experiments/pm35_witness.out`.
2. **[LOCAL PROOF] Lemma A: exact linearization of the activation family.**
   - (A+) holds for all events if and only if E[(1+ν)(ν−θ)_+] ≤ (1−θ)²/2 for all θ ∈ [−1,1].
   - (A−) holds for all events if and only if E[(1−ν)(φ−ν)_+] ≤ (1+φ)² for all φ ∈ [−1,1].
   - Both involve only the pooled law of ν.
   - So all tangent choices (u0, v0, k, l) are finite subfamilies of the θ-family, and any column
     heterogeneity is unconstrained.
3. **[LOCAL PROOF] The pipeline is saturated.**
   - Unmarked: every implementation (exact moment region, any T ∈ [0,1]) has c* ≥ 0.28909. The current
     value is .2936, so δ_max ≤ 0.0277 against the current 0.0239.
   - At T = 0, median-tilts' .30 is exactly tight.
   - Marked: no implementation works for ρ0 ≤ 0.90341.
4. **[LOCAL PROOF + EXPERIMENT] Task 1 calibration.**
   - The .9092 derivation is correct step by step. The parameters are absolute constants depending only on
     ρ0, and only ξ_z depends on the host, as it should.
   - The exact recheck passes: square slack 2.04·10⁻⁵, gap 11/300000, admissible 1/β > 6.55·10⁹.
   - The row is already in the table, so it does not improve the stated result.
   - The optimum of the five-parameter tangent chain is ρ0 ≈ 0.909111, so .9092 is within 10⁻⁴ of it.
   - Adding h ≤ m gives nothing.
   - Minor: κ = .6454 < .66, so the tilt constant 2.967 can be slightly recomputed.
5. **[EXPERIMENT] Dual diagnosis.** Only mean zero and the (A+) tail at θ ≈ 0.09–0.24 bind. (A−) never
   binds. Heterogeneous columns gain at most about 10⁻³.

## Ranked directions

| # | direction | confidence | benefit | main obstacle | complexity | insertion point |
|---|---|---|---|---|---|---|
| 1 | Abandon the absolute-charge route for δ = 1/4. Put effort into removing the spectral/product hypothesis from the cycle-surplus quarter-deletion route (items 425/429/432). | high (Theorem C is a proof) | avoids wasted work | the hypothesis removal itself | — | `ramsey/cycle-surplus.md` §3; `ramsey/progress.md` 425 |
| 2 | Find an inequality violated by ±3/5 posteriors: a per-column variance cap E_u ν² < .36, or one coupled to D'_z | medium-low | the only way to move c or κ materially | needs a new host argument | high | `ramsey/hidden-centres.md` §3, next to (6) |
| 3 | Cross-probe activation: a joint constraint on (ν(u,z), ν(u,z')) from a two-probe version of the two-draw argument | low-medium | breaks the "pooled-law only" weakness of Lemma A | unclear whether the two-draw argument gives it | high | hidden-centres (6) proof ("fresh uniform matching j"), flipped-activation §1 |
| 4 | Joint w_z–D'_z inequality, so that confident probes carry small majorant | low-medium | cuts c directly | needs diamond-transfer §4 at weighted level | medium-high | `ramsey/asymmetric-shifts.md` §3 independent-axes variance step |
| 5 | Exact moment region in place of tangents (Lagrangian decoupling, E5) | high | c from .2936 to about .290, δ to about .027, ρ0 to about .904 at best | none serious | medium | asymmetric-shifts (5); marked-probes §4 (A0, B0) |
| 6 | Recompute 2.967 with κ = .6454 | high | tiny | none | low | asymmetric-shifts §4, line "E k* ≤ .83" |

## Resuming

- Run `python3 -I literature/experiments/pipeline_floor.py 20 100`. It takes about 45 s and reproduces the
  floors.
- Run `column_lp.py D T` for a single T.
- To test a candidate new inequality, add its rows in `column_lp.build`. If it is linear in the pooled law,
  it fits directly. A per-column constraint needs a column-type index, as in `two_type.py`. Then rerun the
  floor and check whether ±3/5 becomes infeasible.
