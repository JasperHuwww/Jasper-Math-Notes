# Reading log (append; one entry per module or doc, with exact names)

## 2026-12-22 (JasperHuwww, main window): sieve-related parts

Sieve kits (all classical, fixed sieve dimension):
- SelbergSieveKit / SelbergApp: instance of Mathlib's Selberg sieve for "all n <= N sifted by p | M"
  (nu d = 1/d, dimension 1). Names: isUpperMoebius_moebius, stdSelberg, siftedSum_stdSelberg,
  stdSelberg_mainSum_ge_inv_G, stdSelberg_lambdaSquared_bound. Pitfalls: ArithmeticFunction `1` is delta_1;
  the constant-one function is zeta; nu must be a ZeroHom. Good template for setting up any Selberg upper bound in Lean.
- SelbergSieveWheelKit: wheel-admissible residue counts (card_wheelAdmissible_eq_prod,
  squarefree_wheel_residue_bound), power-of-two sum representations, Linnik bridges.
- LargeValuesRankinSieveKit: Halasz-Montgomery duality (halasz_montgomery_card_le), Boas-Bellman,
  moment-to-tail Markov bounds, dyadic shells, and Rankin's trick (rankin_smooth_count_le,
  smooth_rpow_inv_sum_le_euler_prod). Rankin is relevant to class-sparsity bounds.
- AsymmetricMultiMarkSieveKit: kernel-checked numeric certificates for Buchstab/Chen switching
  (Goldbach 1+a, shifted twins 1-a) at BV / BFI / Fouvry-Wu / Lichtman / Pascadi levels. Numeric
  bookkeeping on top of literature distribution levels.
- ChebyshevKernelSieveKit (+ docs/research/CHEBYSHEV_KERNEL_SIEVE_KIT.md): computational
  infrastructure (64-bit log grid, mod-30 wheel, SWAR bit tricks, psi/theta certificates).
  Tip recorded there: in the Lean kernel use Nat.mul/Nat.div by 2^s, not shiftLeft/shiftRight, on huge Nats.
- DIHybridLargeSieveKit: Deshouillers-Iwaniec hybrid large sieve (n^{it} x e(nd/c)).
- GreedyHittingSet: greedy_hitting_set, a deterministic replacement for a probabilistic covering argument.

Exponential sums over 2-power orbits:
- DyadicExpSumOrbitCountingKit: G(L, a) = sum_{u<L} e(2^(u+1) a): Hoeffding moment bound,
  Gaussian tail, odd-modulus large-value counting card_large_dyadicExpSum_odd_mod_le, x2 orbit retention.
  Closest thing in the repo to equidistribution of 2^u mod q.
- PadicOrbitIndexKit: p-adic lattice index and tame-extension tools (padicInt_diag_lattice_relIndex, ...).
- PrimitiveRootsSumKit: sum of primitive roots = Moebius.

Barrier docs:
- PARITY_BARRIERS_AND_2026_ROUTES.md: five route-barrier classes for binary Goldbach (sieve parity,
  GRH pointwise single-log gap, averaging, beyond-1/2 level needing a fixed residue class, algebraic signs).
  Parity-breaking discussion relies on Lichtman arXiv:2611.28392 and Lu-Wang-Wu arXiv:2610.20242
  (unrefereed preprints); only the elementary identities are formalized (RamareParityIdentityKit).
- MASTER_TECHNIQUES_HANDBOOK.md, "architecture A": Holder 8th-moment window plus additive energy E_4,
  for SPARSE TARGET sets with dense primes (Goldbach exceptional sets on polynomial values).

Literature cards worth knowing:
- sernau-alpoge-2026-grh-lean: the GRH that the cluster uses is for Dirichlet L-functions only
  (Main: riemannHypothesis, LFunction_eq_zero_re, ...). It is NOT ERH for Dedekind zeta functions.
- alpoge-2026-41-lean-statements-announcement: 41 statement-only files (ERH, Artin holomorphy, abc, ...),
  all ending in `sorry`. Not usable as theorems.

## 2026-12-23 (JasperHuwww): openai/math, ERH for Dedekind zeta (not part of the toolkit)
Source: https://github.com/openai/math at commit 25d68c071b48 (2026-12-19). Sparse-cloned only lean/ metadata and
lean/OAI/NumberTheory/ExtendedRiemannHypothesis/. Repo README: "raw research data", output of an unnamed internal
OpenAI model, ~42% of top-line results formalized, "some of the unformalized results could have issues".
- Toolchain leanprover/lean4:v4.34.1 (cluster and toolkit use 4.36.0, so a port is needed).
- ERH directory: 631 .lean files, ~78k lines. Static audit: no `sorry`/`admit` tactics, no `axiom` declarations,
  no native_decide. NOT compiled here, so kernel status is unverified by me. The toolkit card (written ~2026-12-13) says
  not yet externally kernel-reverified.
- Comparator challenge ComparatorChallenges/ExtendedRiemannHypothesis.{lean,json}, permitted axioms
  propext / Quot.sound / Classical.choice. Solution module OAI.NumberTheory.ExtendedRiemannHypothesis.FormalConjectures.
  Theorems:
    OAI.NumberTheory.ExtendedRiemannHypothesis.riemannHypothesis : RiemannHypothesis
    OAI.NumberTheory.GRH.generalized_riemann_hypothesis (primitive Dirichlet chi, nontrivial zero => re = 1/2)
    OAI.NumberTheory.ERH.extended_riemann_hypothesis (K) [NumberField K] : ExtendedRiemannHypothesis K
  where ExtendedRiemannHypothesis K := forall Z, IsDedekindZeta K Z -> forall s, 0 < re s < 1 -> Z s = 0 -> re s = 1/2,
  and IsDedekindZeta K Z := DifferentiableOn C Z {1}^c and Z = NumberField.dedekindZeta K on re s > 1.
  The statement quantifies over continuations (Mathlib's dedekindZeta is only the Dirichlet series), so it is non-vacuous
  only together with existence of a continuation. The proof uses dedekindZeta_criticalLine, which supplies one.
- Second challenge HeckeArtin: exists_heckeLFunction / exists_artinLFunction (Main.lean). The preprint's Cor. 1.2 covers
  Hecke and Artin L zeros (NOT Artin poles on the line). Appendix A claims a short-interval Chebotarev under ERH (paper only).
- Toolkit status: NOT imported. Only the literature card docs/literature/index.d/openai-2026-erh-dedekind-zeta.json
  (also AxiomMath erh-totally-real, conditional on 3 literature axioms, and Liu arXiv:2612.00545, totally real and CM).
- For p1055: see sieve-assessment-p1055.md, Barrier 3 (updated).

## 2026-12-23 (c): sixth-moment / C6 material, read for L-erdos-p1085 (WebFetch of main branch, not cloned)
- Literature card cushman-demeter-wu-2026-threefold-energy.json: arXiv 2608.12316 (preprint, v3 2026-08-24).
  - Thm 1.1: J_3(γ(X)) <= C_eps |X|^(3+eps) for every finite X ⊂ R and every strictly convex curve γ,
    with C_eps uniform in γ. Interpolation gives J_k <<_eps |X|^(2k-3+eps) for k >= 4.
  - Cor 1.3: lattice points on a circle have J_3 <<_eps N^(3+eps).
  - Method: alternation (Karamata) plus recursion, with no well-spacing needed.
  - Caveats on the card: unrefereed, the eps loss is unavoidable (log loss for parabolas), and
    C_eps is not explicit.
- PlanarRestrictionKit.lean: Lean proof of a uniform sixth-moment bound sixthEnergy(A) <=
  C width(A)^ρ |A|^3, for subsets of integer-rounded curved graphs (example x^2 + u x^3), under a
  `Bending` collision hypothesis.
  - Structure: a `Peak` (a subset maximising energy / (|A|^3 width^ρ)), then localisation to
    bands, a near/far split, a bilinear iteration, and finally a contradiction.
  - It is the curve-critical template of "extremal-density piece + induction on scales".
  - Mixed-moment tools: mix, mixed_cs, mixed_cube.
- HexCycleKit.lean: a C6 count for bipartite graphs (ordered 6-tuples, each cycle counted 6
  times), plus trace_cube_add_rankOne:
    tr((A + x x^T)^3) = tr(A^3) + |x|^6 + 3(x^T A^2 x + |x|^2 x^T A x),
  and a variance identity. Useful for "principal part + deviation" hexagon arguments.
- SixthMomentPartitionKit.lean: integral_sum_le. If ∫|f_i|^6 <= (a_i b_i)^3, then
  ∫|Σ f_i|^6 <= ((Σa_i)(Σb_i))^3 (Minkowski plus Cauchy–Schwarz).
- Also seen, not relevant here: BipartiteFourCycleKit (selected-C4 cube bound
  <= 2Q m^3 D^2 E^2), TranslationIncidenceKit (translate incidences via E_k), DesignRectangleKit,
  SharedHalfCircle (phase collisions, not geometry).
- Not found: anything on lattice spheres, E_3 on S^2, or unit distances.

## 2026-12-23 (b): arithmetic tensor geometry
Separate notebook: ../arithmetic-tensor-geometry/ (README, method.md, insights.md). It covers how 382-1/382-2 feed the ERH preprint 384.
Toolkit status unchanged: literature cards only, no Lean.

## 2026-12-24 (JasperHuwww): TwistedPrimeSumGRH + the "Twisted*" kits, read for L-erdos-p1157 (fresh clone, commit 70e6f4c)
- lean/TwistedPrimeSumGRH/TwistedPrimeSumGRH.lean (6247 lines). It imports
  `Conjectures.Goldbach.GmSmoothedExplicitFormula`, so it is not pure Mathlib.
  - Hypothesis: `TwistedGRH.GRHH` := ∀ N χ s, 1/2 < re s → (χ ≠ 1 ∨ s ≠ 1) → χ.LFunction s ≠ 0. This has the shape of
    `LFunction_ne_zero_of_half_lt_re`.
  - `TwistedGRH.TP K` (line 4716): for primitive χ mod q ≤ N, the smoothed twisted sum
    ‖Σ_{n<M} χ(n)Λ(n) wt(N,H,n) e(nη) − [q=1] Wm‖ ≤ K log²N (√N + √|η| N). Here wt is a C⁴ B-spline cutoff
    (`S`, `wt`).
  - Explicit results: `twisted_prim_explicit : TP 825000`, `sharp_twisted_bound_explicit`,
    `residue_twisted_bound_explicit`, `major_arc_explicit`, `main_bound_explicit`, `all_beta_bound_explicit`,
    `exp_twisted_bound_explicit`, `eps_bound`.
  - Route: explicit formula, then van der Corput first/second derivative tests per zero (`vdc_first`, `vdc_second`),
    then window zero counts (`window_count`).
  - Reusable generic pieces in namespace `TwistedGRHResidue`:
    - `parseval` over Dirichlet characters, `sum_char_mul_conj`;
    - `ramanujan_units_eq_moebius`, `variance_bound`, `le_two_mul_totient_sq`.
- MajorArcGRH / MajorArcSingular / MajorArcDesk: major-arc assembly on top of the above (not read in detail).
- GoldbachCircleToolkit/TwistedFiberShiftsKit.lean (856 lines, Chinese header). Elementary finite-sum inequalities:
  - `ShiftPairBudget.sum_mul_le_of_equiv_family`: Σ_s Σ_r x_r y_{move_s r} ≤ (#s/2)(‖x‖² + ‖y‖²) for any family of
    bijections. This is exactly the "each single bijection condition only gives ½" bound (BES 12.16/12.46).
  - `norm_sum_twisted_translate_le`;
  - `TripleBoxCorrelation.*` (difference/Bessel bounds for weighted correlations on a shift-point table);
  - `ResidueVariance`, `GeometricResidueHitCount`, `MersenneSlotMoments`.
- TwistedRegularizedLKit.lean: L-function of χ with the pole removed (entire, nonvanishing on re ≥ 1, log-derivative).
- FiniteFourierTwistKit.lean (45 lines): multiplicative twists of finite Fourier polynomials via prefix sums.
- **Verdict for BES(7,4) / L-erdos-p1157: not applicable.**
  - The toolkit's "twist" means Dirichlet-character twists of prime sums.
  - The character-sum inputs our special classes need are Weil/Deligne bounds over F_q: Theorem C (cyclotomic
    hosts) and twisted fields (12.47). Those are finite-field RH, which neither GRH for Dirichlet L-functions nor
    this kit supplies.
  - Only the generic inequalities above would be reusable, if any BES step were ever formalized in Lean.
