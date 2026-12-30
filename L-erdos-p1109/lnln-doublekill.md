# f(N) ≫ (ln N · lnln N)² via the double-kill greedy: semi-formal proof outline (JasperHuwww, 2026-12-24)

> **CORRECTION (2026-12-26).**
> This outline is the pre-repair Theorem G. It has defects D4–D7 (and feeds D1–D3 via propG).
> Defects found in the pre-repair proof (D1–D8): level-1 additive terms in the stopping-time closure are ≈ N^{2β−κ}, not o(N^{−κ}); the squarefree pick law adds a drift; the big-prime C-vs-R difference is additive (no parameter choice fixes it in this architecture); overlap bias is not negligible; noise assumed near-uniform at every depth; survival conditioning; class-0 picks give a polylog variance floor; big-prime noise in large cells.
> The repaired proof is revision 3, in `rev3/` in this folder: read `rev3/RECORD-theorem-g.md` first, then `rev3/theoremG-completion.md` (wins where files disagree). Public: https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/951. Claimed bound unchanged: f(N) ≥ (1.25·10⁻⁴ − o(1))(ln N lnln N)². Reviewed by Claude subagent referees only; not checked by a human.

Status: **PROOF OUTLINE, written to be checkable step by step. Not verified. Not for posting.** It continues lnln-hierarchy.md §16.
Notation follows Konyagin, "Problems on the set of squarefree numbers" (Izv. 2004), §6.

## 0. Parameters
- z₁ = δ₄ ln N lnln N, P₁ = {2 < p < z₁}, t = |P₁|, 2^t = N^{δ₅+o(1)} with δ₅ = δ₄ ln 2.
- S₁ = {n ≤ N : n ≡ 1 (4), p² ∤ n for p ∈ P₁}. S₂ = Konyagin's random-halves set (B(p) antipode-free, P(n ∈ B(p)) = ½).
- D := S₂ \ {n : q² | n for some prime q ≥ z₁}. Class 0 mod q² is then empty, so every class c mod q² that is used satisfies c ≢ −c.
- Hierarchy primes P_H = [z₁, Q₁] with Q₁ = N^{δ₅+c′+ε}. Big primes P_B = (Q₁, √(2N)].
- Target mass s = c′ ln N, number of steps k = ⌊s/(2λ)⌋ with λ = Σ_{q∈P_H∪P_B} q^{−2} ≈ 1/(z₁ ln z₁).
- Cell moduli: M_top = N^{1−(5/3)(δ₅+c′)−3ε} < M_max = N^{1−δ₅−c′−2ε}. The gap N^{(2/3)(δ₅+c′)+ε} is needed in Lemma D: crude sub-cells cost
  N^{δ₅+c′}·(M_C/M_max)^{3/2}. (Corrected 2026-12-24; the first draft forgot δ₅ here.)
- Constraints (provisional): c′ < (1−δ₅)/6 (with room), δ₅ + c′ + ε < 1/8, κ chosen in 0 < κ < κ′ (§6).

## 1. The process
- R₀ = D. Step j: draw a uniform in R_j. Put K_j = {x ∈ R_j : ∃q ∈ P_H ∪ P_B, x ≡ ±a (mod q²)}, and R_{j+1} = R_j \ K_j.
- The picks A = {a₁, a₂, …} satisfy a_i + a_j squarefree:
  - for p ∈ P₁ by the halves B(p) (antipode-free);
  - for p = 2 since every element is ≡ 1 (mod 4);
  - for q ≥ z₁ because a later pick b has b ∉ ±a (mod q²).
- Also 2a is squarefree: a is odd, p² ∤ a for p < z₁ (from S₁), and q² ∤ a for q ≥ z₁ (from D).
- Survivors: R_j = {x ∈ D : x mod q² ∉ ±A_q for all q}. The alive classes mod q² are exactly the n_q(j) := q² − 1 − 2ν_q(j) classes
  outside ±A_q ∪ {0}.

## 2. Exact one-step identities (Lemma A)
For x ∈ R_j let N^±(x) = {y : ∃q, y ≡ ±x (mod q²)} (this contains x). The relation is symmetric, so
  P(x ∈ K_j | F_j) = |N^±(x) ∩ R_j| / |R_j|  (exact).
Write n_q(c) = |R_j ∩ (c mod q²)|, ρ_q(c) = n_q(c)/|R_j|, and m_q(x) = n_q(x) + n_q(−x). By inclusion–exclusion,
  Σ_q m_q(x) − O_x − (|P|−1) ≤ |N^±(x)∩R_j| ≤ Σ_q m_q(x) − (|P|−1),
- O_x = Σ_{q<q′} |R_j ∩ (±x mod q²) ∩ (±x mod q′²) \ {x}|.
- The (|P|−1) corrects for x itself being counted once per prime; it is the same for every x and is ≤ √N ≪ λ|R_j| when δ₅ + c′ < 1/2.
- O_x counts y ≠ x with y ≡ ±x modulo q²q′². Only pairs with q²q′² ≤ 2N contribute. So Σ_x O_x ≤ |R|·(4λ²|R| + O(√N lnln N/ln N))
  (hierarchy pairs via Lemma F, the rest crude), which is O(λ)·(main term).

## 3. Cell dynamics (Lemma B)
- A cell is C = {(r_i, c_i)}_{i≤ℓ} with distinct r_i ∈ P_H, c_i alive mod r_i², and modulus M_C = ∏ r_i² ≤ M_max. Put Y_C = |R_j∩C|.
- Death: if a ≡ ±c_i (mod r_i²) for some i, then Y_C → 0. This has probability h_C = Σ_i(ρ_{r_i}(c_i) + ρ_{r_i}(−c_i)) − (overlaps).
- On survival, x ∈ C is killed only via q ∉ P_C. Define, for q ∉ P_C,
  κ_q(C) = Σ_{c′} ρ_C(c′)(ρ_q(c′) + ρ_q(−c′)), with ρ_C(c′) = |R∩C∩c′|/Y_C, and κ_q(R) = Σ_{c′} ρ_q(c′)(ρ_q(c′) + ρ_q(−c′)).
- Then E[Y_C′ | F_j, survive] = Y_C(1 − Σ_{q∉P_C} κ_q(C) + O(λ²) + O(Ō_C/|R|)).
- Normalization: Ŷ_C(j) = |D∩C|·(|R_j|/|D|)·Γ_C(j), with Γ_C(j) = ∏_{j′<j}(1 + Σ_i κ_{r_i}(R_{j′}))(1 + O(λ²)). Γ_C is adapted, depends on
  C only through {r_i}, and satisfies Γ_C ≤ e^{O(ℓη)}.
- Put ε_C = Y_C/Ŷ_C − 1. Then
  E[Δε_C | F_j, survive] = −(1+ε_C)·Σ_{q∉P_C}(κ_q(C) − κ_q(R)) + O(λ²(1+|ε_C|)) + overlap terms.

## 4. Bias (Lemma C) — the step that used to need decorrelation
- Since Σ_{c′ alive}(ρ_C − ρ_q) = 0, for any constant ρ̄,
  κ_q(C) − κ_q(R) = Σ_{c′}(ρ_C(c′) − ρ_q(c′))·(ρ_q(c′) + ρ_q(−c′) − 2ρ̄).
- Take ρ̄ = 1/n_q. Cauchy–Schwarz gives |κ_q(C) − κ_q(R)| ≤ 2·n_q^{−1}·√(W_C(q)·U_q^R), where
  - U_q^R = n_q^{−1}Σ_c(n_qρ_q(c) − 1)² is the global level-1 relative variance;
  - W_C(q) = n_qΣ_c(ρ_C(c) − ρ_q(c))².
- Decompose ρ_C(c′)/ρ_q(c′) = [(1+ε_{C∪c′})/((1+ε_C)(1+ε_{c′}))]·[(1+e^D_C(c′))/(1+e^D(c′))]. Here e^D are the static deviations of D. The
  Γ-factors cancel because Γ_{C∪(q,c′)}/Γ_C = Γ_{(q,c′)} is the same for all alive c′.
- Hence W_C(q) ≲ avg_{c′}ε_{C∪c′}² + ε_C² + U_q^R + (static) + (higher order).
- **No O(1) term appears.** In the single-kill process, ρ_q vanished on −A_q while ρ_C did not, which produced the 1_{A_q} test functions.
  Here dead classes carry neither R- nor C-mass.

## 5. Noise (Lemma D) and deaths (Lemma E)
**Lemma D (noise).**
- Per step, Var(Y_C′/Y_C | F, survive) ≤ Σ_q σ_q² + Σ_{q≠q′} √U₂^R(q,q′)·σ_qσ_{q′}. Here:
  - σ_q² ≈ 4n_q^{−2}·U_C(q), with U_C(q) the relative variance of C's distribution mod q²;
  - U₂^R(q,q′) is the relative χ²-distance of the joint law of a mod (qq′)² (that is, R's level-2 law) from the product of marginals.
- The cross term is ≤ √(max U₂^R)·(z₁/ln² z₁)·Σσ_q² (Cauchy–Schwarz with weights q^{−2}).
- Primes with M_C q² > M_max, and q ∈ P_B, use the max·mean bound Var X ≤ max X·E X with max X ≤ 2(N/(M_Cq²) + 1). Their relative
  contribution per step is ≤ 4e^{s}2^{t}γ₁^{−1}(q^{−4} + M_C/(Nq²)).
**Lemma E (deaths).**
- Deaths remove whole cells with probability h_C. In the normalized potential, the change per step is ≤ max_C|h_C − h̄|·Φ.
- Also |h_C − h̄| ≤ Σ_i 2r_i^{−2}·sup_c|ε^R_{r_i}(c)| ≤ 2ℓN^{−κ/2}/z₁ before τ, because sup ≤ √(n_r·U_r^R) ≤ r·N^{−κ/2}.
- Over k steps this gives a factor ≤ exp(sℓ ln z₁·N^{−κ/2}) = 1 + o(1). No higher moments are needed.

## 6. Static input (Lemma F) = Konyagin's Lemma 10, verbatim
- For (d, P(z₁)) = 1 and d² ≤ N: E|B_{d,l}(S₂)| = (γ₁N/d² + O(N^ε))2^{−t} and Var|B_{d,l}(S₂)| = O(2^{−t}N^{4ε}·N/d²).
- The key point in his proof: q₁²q₂² | n₀² − n² forces q ≤ N, so only O(N^ε) moduli q contribute. The main terms cancel by
  Σ_{q₂|q} μ(q₂) = 0, which is my "local factor exactly 1" (§16.4).
- Applied to all cells (and to D = S₂ minus the multiples of large squares, by the same proof), the static relative deviation of every
  cell with E|D∩C| ≥ N^{5ε} has expected square ≤ N^{−ε}. By Markov, with probability 1 − o(1) the weighted averages of the static
  deviations at every level are ≤ N^{−ε/2}.
- This **replaces my §16.4 sketch by a published, refereed lemma.**

## 7. The recursion (Prop G) and conclusion
- Potentials: Φ(C) := E[ε_C(j∧τ)² ; C alive], with τ = first j at which U₁^R > N^{−κ} or U₂^R > N^{−κ} (both are w-averages of level-1 /
  level-2 ε², plus static parts), or |R_j| < |D|e^{−(1+N^{−κ/4})·2λj}.
- Combining Lemmas B–E, for every cell with M_C ≤ M_top:
  sup_j Φ_j(C) ≤ Σ_{q∉P_C} w_q·sup Φ(C∪q) + η₁·sup Φ(C) + N^{−ε/2}, with
  w_q ≤ C₀·s·z₁ ln z₁·q^{−4}·(1 + 4s²N^{−κ}) and η₁ = O(s√(N^{−κ})) = o(1).
  Here Φ(C∪q) is the average over the sub-classes c′ mod q². Cells with M_C ∈ (M_top, M_max] use the crude bound Φ ≤ N^{2c′} (valid
  before τ).
- **Rankin iteration.** Σ_q w_q q^{2σ} ≈ C₀ s z₁^{2σ−2}/(3−2σ). This is ≤ ½ for σ = ½ − o(1). Summing over all paths from C to the top,
  Φ(C) ≤ 2(M_C/M_top)^{1/2−o(1)}·N^{2c′} + O(N^{−ε/2}).
- **Level 1** (M_C = q² ≤ Q₁²): Φ ≤ N^{2c′ − (1−(5/3)(δ₅+c′)−3ε)/2 + β + o(1)}, with β = δ₅ + c′ + ε. For level 2, use M_C ≤ Q₁⁴.
- Set κ′ := (1−(5/3)(δ₅+c′))/2 − 2c′ − 2β − O(ε). This is > 0 for δ₅, c′ small (e.g. δ₅ = c′ = 0.02 gives κ′ ≈ 0.35).
- Markov: P(τ < k) ≤ N^{κ−κ′} + o(1). The jump size of U per step is tiny, so U(τ) ≥ N^{−κ} on {τ < k}. The |R_j| clause fails with
  small probability by Freedman: the relative drift error is ≤ √U^R and the per-step noise is ≤ λ.
- **On {τ ≥ k}:** |R_k| ≥ |D|e^{−(1+o(1))s} = N^{1−δ₅−c′+o(1)} > 0. So k = s/(2λ) ≈ (c′δ₄/2)(ln N)²(lnln N)² picks exist, and
  **f(N) ≥ (c′δ₄/2 − o(1))·(ln N · lnln N)².**

## 8. Remaining checks (sharper than §16.6)
- (a′) Lemma B: the second-order terms (Jensen for Y′/Y and |R|′/|R|), and the covariance of the C-kill with the R-kill. Routine; all
  are O(λ²) or √U^R-small.
- (b′) Prop G's sub-cell averaging: Φ(C∪q) must be the ρ_q-weighted average over alive c′, matching W_C and U_C. Check that the weights
  w_C = |D∩C| are consistent across levels (they are, up to static N^{−ε}).
- (c′) Lemma F for D = S₂ \ (large square multiples): rerun Konyagin's proof with the extra sieve condition; it is a fundamental-lemma
  sieve of dimension 0. Alternatively keep class 0 and treat it as a single exceptional class with half rate. Its mass is ≤ Σ_q q^{−2} =
  λ, and it contributes O(λ) to every bias term. Simplest: just remove it.
- (d′) The constant C₀ in w_q (depends on how σ_q² relates to Φ(C∪q); a factor ≤ 8).
- (e′) Make sure the stopping time's |R_j| clause is consistent with the normalization Ŷ_C (it is used for the crude top bound).
None of these looks conceptual. The genuinely new points are: (1) the double-kill rule removes immunity; (2) Lemma C then holds with
Cauchy–Schwarz alone; (3) Konyagin's Lemma 10 supplies all-level static equidistribution in L²; (4) the Rankin iteration over the
modulus.

## 9. Fix for (c′): keep D = S₂ and pick only squarefree elements (2026-12-24)
- Removing large-square multiples from S₂ would need equidistribution of squarefree numbers in APs of modulus up to N^{1−δ₅−c′}. That is
  beyond Hooley's N^{2/3} individually; it is known only on average (Barban–Davenport–Halberstam type). **Avoid it.**
- Instead let D = S₂ (so Lemma F applies verbatim) and draw a uniformly from R_j ∩ SF. Non-squarefree survivors are never picked, but
  are killed normally. Then 2a is squarefree for every pick.
- The only new inhomogeneity: elements in class 0 mod q² are never killed via q (their antipode is class 0, which is never picked).
  This is a single class per prime, of mass 1/q², not the ηq² classes of the old immunity.
  - By Cauchy–Schwarz, |Δ_q(0)| ≤ n_q^{−1/2}√W_C(q). The per-prime contribution to E ε_C² is ≤ 4s²z₁²ln²z₁·q^{−6}·W_C(q).
  - Its Rankin weight is Σ_q 4s²z₁²ln²z₁·q^{2σ−6} ≈ 4s²ln z₁·z₁^{2σ−3} = O(1/lnln N) at σ = ½. Harmless.
- The pick law is ρ^{SF}_q, which equals ρ_q on nonzero classes up to static and dynamic deviations (Lemma F applied to S₂∩SF∩C is
  not needed: the SF-density of R∩c for c ≠ 0 enters only through the same W-type deviations).
- One subtle point to re-check: the SF condition at primes q′ ≠ q makes ρ^{SF}_q(c) depend on the fraction of R∩c that is squarefree,
  which is a level-2 quantity (classes 0 mod q′²). Its deviation is bounded by the level-2 potential plus static terms. Fine, but write
  it out.

## 10. Adversarial pass over the outline (2026-12-24)
1. **Crude top bound.** ε_C ≤ |D|/(|R_j|Γ_C) ≤ e^{(1+o(1))s} since Γ_C ≥ 1. It is valid before τ, by the |R_j| clause. ✓
2. **Lemma B second order.** Expand (1−x_C)/(1−x_R) = 1 − x_C + x_R + x_R(x_R − x_C) + O(x³), with x_R ≈ 2λ(1+O(√U^R)) and
   x_R − x_C = O(λ√W_C) (Lemma C form). The Jensen and covariance terms are O(λ²√(U^R W_C)) per step, which is negligible after k ≈ s/λ
   steps. ✓
3. **Bias inside the expectation.** E[2ε_C·drift] ≤ 4N^{−κ/2}·E[|ε_C|·Σ_q n_q^{−1}√W_C(q)]. Cauchy–Schwarz, then AM–GM: per process
   ≤ η₁Φ(C) + η₁·avg Φ(sub-cells) with η₁ = O(sN^{−κ/2}). ✓
4. **Per-prime stopping time.** Lemmas C and E need U^R_q for EACH q ∈ P_H, and Lemma D needs U₂^R(q,q′) for each pair. Define τ with
   max_q and max_{q,q′}. The union bound over N^{β} primes and N^{2β} pairs requires level-1 margin κ′ − κ > β and level-2 margin
   (1 − (5/3)(δ₅+c′))/2 − 2c′ − 4β > κ. With δ₅ = c′ = 0.02, β = 0.04 + ε: 0.467 − 0.04 − 0.16 ≈ 0.27. ✓
5. **Class budget.** We need 2ν_q/q² ≤ 2k/z₁² = c′ ln z₁/(δ₄ lnln N)·(1+o(1)) → c′/δ₄ < 1. With δ₅ = δ₄ ln 2 = 0.02 (δ₄ ≈ 0.029) and
   c′ = 0.02, the ratio is 0.69. ✓ (The rate grows over time by at most 1/(1 − c′/δ₄); this only changes constants.)
6. **Pick law ρ^{SF}.** Its deviation from ρ_q on nonzero classes is the SF-fraction variance U^{SF}_q ≤ Σ_{q′} q′^{−2}·(level-2
   potentials of cells containing (q′, 0)) + static. The class-0 cells are legitimate cells, immune at q′, with a deterministic type
   factor in Γ. Include U^{SF}_q in τ. ✓
7. **Static terms along Rankin paths.** Lemma F gives E_halves[static²] ≤ N^{−ε} per cell with E|D∩C| ≥ N^{c′+2ε}. Every cell up to
   M_max qualifies. The path-weighted total has expectation ≤ N^{−ε}·Σ(weights) = O(N^{−ε}), so Markov over the halves works. ✓
8. **Does any other O(1) inhomogeneity exist?**
   - Survivors' classes: alive, and so are their antipodes.
   - The pick's own class dies, which is a death and creates no deviation.
   - Class 0: handled (single class, item 9 of §9).
   - mod 4 and small primes: fixed by S₁/S₂, uniformly.
   I find none. ✓
**Verdict after this pass:** no conceptual gap found. What remains is writing the proof of Prop G with explicit constants: a
bookkeeping exercise of a few pages. The claim f(N) ≫ (ln N lnln N)² stands at the level of a detailed outline. It should still be
regarded as unverified until fully written and checked by someone else.
