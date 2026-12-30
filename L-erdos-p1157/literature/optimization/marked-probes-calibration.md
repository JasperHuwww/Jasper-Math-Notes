# Calibration of marked-probes §4 (the ρ0 = .9092 row)

Agent D, 2026-12-29. Source: `ramsey/marked-probes.md` §4 (eq. (11) and the table), with inputs from
`ramsey/asymmetric-shifts.md` §§2–3, `ramsey/marked-probes.md` (5), (10) and `ramsey/cycle-surplus.md` (4).
Script: `literature/experiments/calib_marked_probes.py` (exact Fractions, written independently of
`check_marked_probes.py`), output in `calib_marked_probes.out`. Parameter search:
`experiments/opt_marked_params.py` (floats), output in `opt_marked_params.out`.

## 1. Derivation audit, step by step

Every step below was re-derived by hand. The tags apply to the scalar algebra only. The asymptotic inputs it
cites stay provisional.

1. **Linear system for P, Q0, T.** [LOCAL PROOF] The two activation tests are applied to the top set and to
   the complement of the bottom set, with hidden-centres (6), first inequality. They are linearized by
   tangents of x²/2 at k and at l. Each tangent is a valid lower bound for every k and l, with no sign
   condition. The square errors are retained at the centres u0 and v0. This gives the two affine forms in
   asymmetric-shifts §2.1, with u0, v0, k, l as symbols. Taking multipliers P, Q0 > 0, the a-, b- and
   r-coefficients of P·(first) + Q0·(second) must equal 1, 1+T and −T, so that the sum is V_z − M0. This is
   exactly the system in marked-probes §4. Then m + E R_z ≤ M0 + o(1), the generalization of
   asymmetric-shifts (6). The second form uses E_u ν = o_{L¹(z)}(1) (column mean zero) for its affine terms.
   This is legitimate because the bottom/middle split is only used through b − a = middle integral.
   Check: the general formula gives T = 56/269, P = 70/269, Q0 = 250/269 at the unmarked parameters, which
   reproduces asymmetric-shifts.
2. **Bound κ on E|ν−ξ_z|.** [LOCAL PROOF] κ = (1−T)M0 + T. This needs 0 < T < 1, which is checked, and
   V_z ≤ a + r, which holds because b ≤ r.
3. **D0, J0 and the Cauchy step.** [LOCAL PROOF] Both are maxima of functions affine in r on [0,1/2], so
   endpoint evaluation is exact. The combined Cauchy uses the weights P+Q0 and Q0, as in asymmetric-shifts
   §2.2.
4. **(1−e)h + (L0−D0)m ≤ L0·M0.** [LOCAL PROOF] This uses V_z ≥ 0 and AM-GM with the parameter e. It gives
   h + B0·m ≤ A0 with A0 = L0·M0/(1−e) and B0 = (L0−D0)/(1−e). The step needs B0 > 0, which is checked.
5. **Step (10), with λ0 = (1−ρ0)/ρ0.** [LOCAL PROOF of monotonicity] The variance bound r(A_λ − B_λ·r)
   increases in λ for r ∈ [0,1], so any λ ≥ the true operator bound is valid. Marked-medians (1) gives
   λ ≤ (1−ρ)/ρ ≤ λ0 for every ρ ≥ ρ0. N0 = 1/16 + 2(1−ρ0)² bounds marked-probes (5) for every ρ ≥ ρ0.
   For this ρ0 it is the smaller branch of (9), since 0.0790 < 0.1093.
6. **Completion of the square.** [LOCAL PROOF] The test is
   d0² − B_λ·A0 − (B_λ·B0 − 2d0)²/(4B_λ) > 0. This is exactly
   max_m [−B_λ·m² + (2d0 − B_λ·B0)m + B_λ·A0 − d0²] < 0, the negative-leading quadratic. Together with
   d0 > 1 ≥ m, it gives m + √(m² + B_λ(h − m²)) ≤ d0 whenever h ≤ A0 − B0·m.
7. **Is the parameter dependence legitimate?** Yes. u0, v0, k, l, e, and hence P, Q0, T, are absolute
   constants depending only on the fixed floor ρ0. They do not depend on the host, the label set S, n, the
   bin or the probe. Only ξ_z is host-dependent. It is the pointwise minimizer of (4) at the fixed T, which
   is allowed because every inequality used is pointwise in z, or a global inequality valid for every
   event U. The bins in asymmetric-shifts §4 are formed *after* T is fixed. The note itself stresses that
   R_a^+ must be binned before the optimizer. Nothing is chosen after seeing the host.
8. **The final conclusion.** E Q_τ ≥ ρ/3 ≥ ρ0/3 comes from cycle-surplus (4) on the full marked list, and
   Q ≤ 1 holds on deleted occurrences. This gives the stated β condition. The exponent test is
   d*·(ρ0/3 − c)² > 2.967².

**Two small observations.**

- [LOCAL PROOF] The final step never uses h ≤ m, which follows from v ∈ [0,1], or h ≥ m². Adding them
  changes the minimal c by less than 10⁻⁷ at .9092, because the maximizer m* already satisfies
  A0 − B0·m* ≤ m*. So there is no gain here.
- [OPEN, minor] At .9092 the actual κ is 0.64540, below the .66 used for the tilt constant
  (E k* ≤ (1+κ)/2 = 0.8227 < .83). Re-deriving 2.967 with .8227 would shave the √(pθ) coefficient
  slightly. Insertion point: asymmetric-shifts §4, the line "E k* ≤ .83".

## 2. Exact recheck of the .9092 row

[LOCAL PROOF] All quantities are exact rationals; values are shown rounded.

| P | Q0 | T | M0 | D0 | J0 | A0 | B0 | κ |
|---|---|---|---|---|---|---|---|---|
| 0.369562 | 0.893031 | 0.125219 | 0.594646 | 0.396438 | 1.788603 | 1.902305 | 2.722565 | 0.645404 |

| λ | A_λ | B_λ | N0 | d0 | square slack | gap ρ0/3 − c |
|---|---|---|---|---|---|---|
| 0.099868 | 0.604855 | 0.594881 | 0.078989 | 1.153222 | 2.0425·10⁻⁵ | 11/300000 |

Every check passes. The exponent test gives 7·10⁹·gap² = 9.411 > 2.967² = 8.803. The largest admissible
1/β at zero deletion is β < (gap/2.967)², that is 1/β > 6.548·10⁹. So d* = 7·10⁹ is valid.

**Conclusion.** [CONDITIONAL on the provisional hand proofs cited in §4] On every label square with
ρ ≥ .9092, with no deletion and no spectral hypothesis, a positive proportion of occurrences has multiplicity
greater than C·v*^(1/(7·10⁹)). This is the result already stated in the table: the row was already
incorporated. Relative to the .9095 row it lowers the density floor by 3·10⁻⁴, at the cost of a much smaller
exponent. It gives nothing for missing centres, for a strict half gap, or for deletion beyond
1.66ε < ρ0/3 − c ≈ 3.7·10⁻⁵.

## 3. Is .9092 optimal for this chain?

[EXPERIMENT] I ran a Nelder–Mead search over (u0, v0, k, l, e) at each ρ0 (floats; see `opt_marked_params.out`).

- At ρ0 = .9092 the best c is 0.3030232, gap 4.3·10⁻⁵, at parameters ≈ (.4322, .2041, .7399, .8518, .1675).
  The suggested parameters are essentially the optimum.
- The smallest ρ0 at which the five-parameter chain works is ≈ 0.909111 (the bisection in the output file
  gives the interval (0.9091114, 0.9091115), floats). A valid row at, for example, ρ0 = .90912 would need
  an exact recheck. **The .9092 row is within 2·10⁻⁴ of the best this tangent/Cauchy chain can do.**
- For the structural limit of *any* implementation of the same pipeline, see `lp-model.md` §5: no choice can
  work for ρ0 ≤ 0.9034.
