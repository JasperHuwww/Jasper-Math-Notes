# Towards f(N) ≫ (ln N · lnln N)²: a hierarchical second-moment closure for Konyagin's greedy (JasperHuwww, 2026-12-24)

Status: **PROOF SKETCH / HEURISTIC, not verified.** Nothing here is for posting. It is the most promising route found so far to the
random-sieve-uniformity lemma (research-log rows 194, 196). The target would improve Konyagin's 2004 lower bound
f(N) ≫ (ln N)² lnln N (still the record per van Doorn–Tao 2025) by a factor lnln N.

## 1. Setting (Konyagin 2004, §6–7; text in scratchpad ext/kony)
- z₁ = δ₄ ln N lnln N. S₂ ⊂ [1,N] is the set of survivors of random halves mod p² for p < z₁, with |S₂| = N^{1−δ₅+o(1)}. Lemma 12 makes
  S₂ equidistributed in classes mod d² (d coprime to the halves primes) up to level d ≤ N^{α}, α = α₂ + α₃ ≤ 1/4.
- Greedy: a_{j+1} is uniform in R_j, and R_{j+1} = R_j \ ({a_{j+1}} ∪ N(a_{j+1})). Here N(a) = ∪_{p ≥ z₁} (−a mod p²) and R₀ = S₂.
- Konyagin certifies R_j ≠ ∅ with Brun's sieve (Lemma 5). That caps the sifted mass at s ≲ ln N/lnln N (row 49), hence his
  k ≈ s·z₁ ln z₁ ≈ (ln N)² lnln N.
- Target: mass s = c′ ln N, i.e. k = ηz₁² with η = c′/δ₄ (dilute regime, row 196: ν_p ≤ k ≤ ηp² for every p ≥ z₁).
  The kill rate is λ ≈ 1/(z₁ ln z₁) and the number of steps is K = s/λ = s·z₁ ln z₁.

## 2. Statistics tracked
- A **cell** of level ℓ is a choice of ℓ primes r₁ < … < r_ℓ in [z₁, N^{1/2}] together with classes c_i mod r_i². Its modulus is
  M_C = ∏ r_i². The cell is alive at time j iff no c_i is the antipode of a class of A_j mod r_i².
- **Type** of C: which c_i coincide with A_j mod r_i². A coincident prime contributes no kill, so its rate drops by about 1/r_i².
  The type-predicted mean is n̄_C(j) = γ_C(j)·|D ∩ C|, where γ_C solves a deterministic ODE. Over the whole process,
  γ_C/γ ∈ [e^{−O(c′ℓ)}, e^{O(c′ℓ)}] (row 196).
- **Relative deviation** ε_C = |R_j ∩ C|/n̄_C − 1, and **level uniformity** U_ℓ(j) = weighted average of ε_C² over alive level-ℓ cells
  (weights ∝ |D ∩ C|). Deviations are measured relative to D ∩ C, so equidistribution of D itself is needed only at level 1 (degrees).

## 3. One step, exact algebra (the core mechanism)
Let C be alive, m = |R ∩ C|, and a uniform in R. The kill in C is X = Σ_{q ∉ P_C} X_q − (overlaps), where X_q = |R ∩ C ∩ (−a mod q²)|.
For each q, the sub-cells n_{c′} = |R ∩ C ∩ c′| (c′ mod q²) and π(c′) = P(a ≡ −c′) give
- E X_q = Σ π(c′) n_{c′}, and Var X_q = Σ π n² − (Σ π n)² ≈ (m²/q⁴)·U_{C,q}, where U_{C,q} is the relative variance of C's
  sub-cells mod q² (a level-(ℓ+1) statistic, including the Poisson part ≈ q²/m).
- Noise: the per-step relative variance of C is ≈ Σ_q U_{C,q}/q⁴ ≲ U_{ℓ+1}/z₁³. Over K steps this is
  s·ln z₁·U_{ℓ+1}/(3z₁²) ≈ (c′/(3δ₄² ln N (lnln N)²))·U_{ℓ+1}.
- Coherent drift. C's own sub-cells determine its coincidence fractions β_q(C), so its rate deviates by
  Σ_q q^{−2}(β_q(C) − β̄_q), with β_q(C) − β̄_q = q^{−2} Σ_{c′∈A mod q²} ε_{c′}. This is ≈ √(Σ_q ν_q U/q⁸) ≤ √(ηU)·z₁^{−5/2} per step.
  Applied coherently over K steps it gives s·ln z₁·√(ηU)/z₁^{3/2} ≈ c′√(ηU)/√(ln N lnln N). So it too is suppressed (by about 1/ln N
  in U-units).
- Upward feed. C's rate also depends on the level-1 classes (−c_i mod r_i²) of its own primes. Over K steps this gives
  ε_C ⊇ Σ_i (K/r_i²)·ε_{(−c_i)} ≈ c′·Σ_i ε^{(1)}, so U_ℓ ≲ ℓ²c′²U₁ + (downward terms). Upward feed is harmless for the closure
  (see §4).
- Deaths: a cell dies when a pick hits the antipode of one of its classes. This is independent of C's own count, so it creates no bias
  among alive cells.

## 4. Closure
Take expectations over the process. With θ₀ := C·c′/ln N,
  E U_{ℓ}(end) ≤ θ₀·(1 + sup_j E U_{ℓ+1}(j)) + ℓ²c′²·E U₁ + (Poisson terms, small while cells hold ≫ s points).
- **Top level.** Cells of modulus up to N^{1−δ₅−c′−ε} still hold many D-points. The crude bound |R ∩ C| ≤ |D ∩ C| gives
  U_top ≤ γ^{−2}e^{O(c′ℓ)} ≤ N^{2c′+o(1)}. With primes ≤ z₂ = ln³N this allows ℓ_top ≈ (1−δ₅−c′)·ln N/(6 lnln N) levels.
- Iterating: E U₁ ≲ θ₀ + θ₀^{ℓ_top}·N^{2c′} ≈ c′/ln N + N^{2c′ − (1−δ₅−c′)/6 + o(1)}.
  So **E U₁ = o(1) provided 2c′ < (1 − δ₅ − c′)/6** (roughly c′ < 1/13 − δ₅/12).
- Why this beats Brun: Brun's depth-K error is (e·s/K)^K, which needs K ≳ s. Here the per-level factor is s·ln z₁/z₁² ≈ 1/ln N,
  independent of K, because the random picks average every irregularity over ≈ z₁² classes per step.
- Large primes q ∈ [z₂, N^{α/2}]: cells containing such a prime have fewer levels left, but enter the degrees with weight 1/q². For
  q² = N^β the net contribution is ≈ N^{c′ − β − (1−β)/6} → 0. For q > N^{α/2}, use Konyagin's Lemma 7 counting (needs
  z₃ = N^{α₃/2} > N^{δ₅+c′}).
- Primes q beyond the top level inside a near-top cell: U_{C,q} ≤ N/(M_C m) + q²/m, from the interval bound
  |[1,N] ∩ class| ≤ N/M + 1. The resulting noise, transmitted down, is ≲ N^{δ₅+c′−(1−δ₅−c′)/6}(ln N)², which is fine if δ₅ + c′ < 1/7.

## 5. Conclusion (if §3–4 hold)
- With U₁ = o(1) in expectation, most survivors have degree (1 + o(1))·λ_j|R_j|.
- |R_j| is then a single martingale with relative per-step noise ≈ λ (total ≈ √(sλ) → 0), so |R_K| ≥ |S₂|·e^{−(1+o(1))s} with positive
  probability.
- Hence k = ηz₁² = c′δ₄(ln N lnln N)² picks exist, i.e. **f(N) ≫ (ln N · lnln N)²**. This would match the first-moment prediction of
  row 49 up to the constant.

## 6. What must be checked before this counts as a proof (honest list)
1. Make the conditional-variance identity rigorous, including overlaps (elements killed through two primes), the cross-covariances
   Cov(X_q, X_{q′}) (these need level-2 uniformity of R itself), and dead sub-cells.
2. Make the type ODE precise, with the e^{O(c′ℓ)} spread of γ_C.
3. The recursion is in expectations of averages. Check that the sup over j and the random alive-cell weights do not break linearity
   (stopping-time argument: stop once U₁ exceeds a threshold).
4. The coherent-drift estimate assumes the sub-cell deviations ε_{c′} are not aligned with A mod q² beyond the global tilt.
   Systematic alignment through degree tilt is global, so it is absorbed into the type means. This needs a real argument.
5. Poisson terms near the top level, and the choice of cell weights.
6. Parameters: Konyagin's (6.25)–(6.27) together with δ₅ + c′ < 1/7 and z₃ > N^{δ₅+c′}.
Most likely failure point: item 4 or item 1 (cross-covariances). If either transmits deviations with an O(1) rather than O(1/ln N) factor
per level, the closure fails exactly at Konyagin's threshold s ≈ ln N/lnln N. That would also be a meaningful explanation of why his
bound has stood.

## 7. Item 1 examined: cross-covariances need level-2 uniformity of R and a bootstrap (2026-12-24, later)
Cell C alive, m = |R∩C|, kill X = Σ_q X_q with X_q = f_q(a mod q²), f_q(c) = |R∩C∩(−c mod q²)|, a uniform in R. σ_q² := Var X_q ≈ (m²/q⁴)U_{C,q}.
- **Worst case (Cauchy–Schwarz only).** Var X ≤ (Σ_q σ_q)² ≤ (Σ_q q^{−2})(Σ_q q²σ_q²) ≈ λ²m²U. Over K = s/λ steps the relative
  variance is s·λ·U, with sλ ≈ c′/(δ₄(lnln N)²). That per-level factor is only (lnln N)^{−2}. Over ℓ_top ≈ ln N/(6 lnln N) levels it
  gives N^{−o(1)}, which does NOT beat the top-level crude bound N^{2c′}. **So the closure fails if cross-covariances are bounded
  crudely.**
- **With level-2 uniformity of R.** Write R's joint law mod q²q′² as (product of marginals)·(1 + ε^R_{c,c′}) and let
  U₂^R(q,q′) = Σ p_c p_{c′}(ε^R_{c,c′})². Then
  |Cov(X_q, X_{q′})| = |Σ p_c p_{c′} ε^R_{c,c′}(f_q(c) − f̄_q)(g_{q′}(c′) − ḡ)| ≤ √U₂^R(q,q′)·σ_q σ_{q′}.
  Summing with Cauchy–Schwarz (weights q^{−2}), the cross part is ≲ λ²m²U·√(avg U₂^R). The per-level factor becomes
  θ₁ := max(θ₀, sλ√U₂^R) ≈ (ln N)^{−1/2}(lnln N)^{−2}, provided U₂^R ≈ θ₀ ≈ 1/ln N.
  Then θ₁^{ℓ_top} = N^{−(1−δ₅−c′)/12 + o(1)}, and the closure holds if **2c′ < (1−δ₅−c′)/12**.
- So the scheme is a coupled bootstrap: global level-2 uniformity of R (U₂^R = O(1/ln N)) is needed to control the cross terms at every
  level, and it is itself an output of the hierarchy at ℓ = 2.
  Natural formulation: stopping time τ = first j with U₁^R(j) > C/ln N or U₂^R(j) > C/ln N. Show that before τ the recursion gives
  E U ≤ (C/2)/ln N, and conclude by Markov/Doob that P(τ < K) is small.
- Diagonal terms (Var X_q itself) use only R's level-1 marginal, which is type-uniform. No issue there.
Net: item 1 reduces to item 3 (the stopping-time bookkeeping). The constant budget shrinks by a factor 2 in the exponent. The decisive
open point is still item 4 (alignment of sub-cell deviations with A mod q²).

## 8. Item 4 examined: does selection bias align A mod q² with sub-cell deviations? (2026-12-24, later)
Picks are uniform in R, so a class c′ mod q² enters A_q with probability ∝ |R∩c′| = (|R|/q²)(1+ε^R_{q,c′}). Elements of classes in A_q
become q-immune, which is a rich-get-richer feedback.
- **First pass (pessimistic, WRONG scaling).** Take the correlation between ε^R_q and C's sub-cell pattern as ρ ≈ 1. Then
  β_q(C) − β̄ ≈ η√(U^R U), and over the process the log-survival deviation of C is ≈ η²√(U^R U)·Σ_q(z₁/q)²·ρ_q. That gives a per-level
  factor of order a constant (random signs in q) or ln N (coherent signs). Either would kill the closure.
- **Correct bookkeeping.** Use the product decomposition |C∩c′| = (m/q²)(1+ε^R_{q,c′})(1+ε′_{C,c′}). The interaction pattern
  ε′_C averages to 0 over cells (weights m), class by class. Then C's drift relative to the global (type) drift is
  q^{−2}Σ_{c′∈A_q}(1+ε^R_{c′})ε′_{C,c′}. Selection depends on R's populations, not on ε′_C (picks inside C have weight m/|R| ≈ 1/M_C).
  So the biased part is (ν_q/q⁴)Σ_{c′}(2ε^R_{c′} + (ε^R_{c′})²)ε′_{C,c′}. For most C this sum has random signs over the q² classes:
  Σ_{c′}ε^R ε′_C ≈ q√(U^R U′).
  Hence biased part ≈ η√(U^R U′)/q, versus random part q^{−2}√(ν_q U′) ≈ √(ηU′)/q.
  **Ratio biased/random ≈ √(ηU^R) ≪ 1.** The random part was already shown to be suppressed: its square over the process is ≈ η³λU′.
- **Floors.** "Coincidence shocks" give U_ℓ an additive floor ≈ θ₀η ≈ 1/(ln N(lnln N)²) at every level: whether the pick lands in a q-coincident
  class is a fresh per-step event. So the recursion is U_ℓ ≲ θ₀η + θ₁U_{ℓ+1}, with fixed point U = O(1/ln N), and the top seed decays
  as in §7. That is enough: degrees average ε^R over ≈ z₁/ln z₁ effective primes.
- **What a rigorous version needs from this item.** A second-moment bound over cells,
  E_C[(Σ_{c′}ε^R_{c′}ε′_{C,c′})²] ≲ q²U^R U′. This needs the off-diagonal sub-cell correlations E_C[ε′_{C,c′}ε′_{C,c″}] (c′ ≠ c″) to be
  ≲ U′/q², i.e. a pair-correlation statistic at level ℓ+1, of the same kind as the cross-covariances of §7. The only structured pair is
  c″ = −c′ (picks in c′ kill −c′), and it enters only through picks inside C. That is negligible.
Net: item 4 is not the obstruction I feared. The sketch survives at the heuristic level. Rigour now rests on (i) the stopping-time
bootstrap (item 3), with statistics U^R_1, U^R_2 and the pair-correlations, and (ii) Konyagin's parameter bookkeeping. All of these are
technical, not conceptual. Status: still HEURISTIC; nothing proved.

## 9. Literature positioning (2026-12-24)
- Bennett–Bohman, "A note on the random greedy independent set algorithm" (arXiv 1308.3732). For D-regular r-uniform hypergraphs with
  codegree conditions, with D > N^ε, the random greedy independent set has size Ω(N(log N/D)^{1/(r−1)}). This needs **r ≥ 3**: graphs
  are excluded, because disjoint cliques defeat any degree/codegree-only hypothesis.
- Joos–Mattos (arXiv 2512.08899, Dec 2025) run the same process on G(n,p), n^{−1+ε} ≤ p ≤ n^{−ε}, getting Ω(p^{−1}log pn). They use the
  differential-equation method to show non-edges are covered roughly uniformly. That uses the randomness of G.
- Our graph (x ~ y iff p² | x+y for some p ≥ z₁, a Cayley sum graph) is deterministic with codegrees o(d). Graph-only hypotheses
  (local sparsity, Alon–Krivelevich–Sudakov) give only (n/d)·ln(1/λ) ≈ (n/d)·lnln N, which is worse than Konyagin.
  So the target (n/d)·ln d·c′ needs arithmetic pseudorandomness in place of G's randomness. The cell hierarchy (§2–8) is exactly the
  arithmetic substitute for the "extension statistics" tracked in Bohman–Keevash / Bennett–Bohman / Joos–Mattos. A rigorous write-up
  should follow their template (tracked variables, trajectories, error functions growing along the process, a supermartingale per variable),
  with the cell levels as the family of tracked extensions.
- Search found no improvement of Konyagin's (ln N)² lnln N lower bound (consistent with van Doorn–Tao 2025).

## 10. DE-method formulation (draft of the rigorous skeleton)
**Model.** Use this to isolate the mechanism before adding Konyagin's small-prime layer.
- D ⊆ [1,N], P = primes in [z, N^{1/4}], with z = δ ln N lnln N.
- Graph: x ~ y iff p² | x+y for some p ∈ P. Random greedy as in §1.
- Time t = j·λ, with λ = Σ_{p∈P} p^{−2} ≈ 1/(z ln z). Run to t_max = s = c′ ln N.

**Tracked variables (cells).** A cell C = (r₁,c₁;…;r_ℓ,c_ℓ) with r_i ∈ P_small := P ∩ [z, z^{3}] and ℓ ≤ L := ⌊κ ln N/lnln N⌋
(κ ≤ 1/7).
- Y_C(j) := |R_j ∩ C| if C is alive, else ⋆.
- Its trajectory is y_C(t) := |D∩C|·exp(−t + Σ_{i≤ℓ} τ_i(t)), where τ_i(t) is the immunity correction. If class c_i mod r_i² is
  coincident (c_i ≡ some a ∈ A) from time t_i on, then τ_i = (t − t_i)/(λ r_i²); otherwise τ_i = 0.
  The coincidence times are random, so the trajectory depends on the history only through the type: this is standard in DE
  applications with "random trajectories", e.g. the triangle-free process.
- Error function: Y_C = y_C(1 ± e_ℓ(t)), with e_ℓ(t) = e_ℓ(0)·exp(Kt) + (accumulated noise). Hierarchy: e_ℓ ≈ θ^{1/2}e_{ℓ+1}, the
  top level is trivial (|e_L| ≤ N^{c′}), and θ ≈ 1/√ln N (§7).
  This is the non-standard part. In Bohman–Keevash every tracked variable has its own a priori bound with errors that decrease up the
  hierarchy. Here errors INCREASE up the hierarchy to a trivial bound at the top, as in "multi-scale" or "nested martingale"
  arguments.

**One-step expectation (to be proved).**
E[Y_C(j+1) − Y_C(j) | F_j] = −Σ_{q∉P_C} Σ_{c′} π_j(c′)·|R_j∩C∩(−c′ mod q²)| + O(overlap) − (death term).
- Write π_j(c′) = |R_j∩(c′ mod q²)|/|R_j|. With the level-1 and level-(ℓ+1) variables inside their error windows, this equals
  −λ·y_C·(1 − Σ_{q∉P_C} β̄_q/(λq²))·(1 + O(e_{ℓ+1}·…)) + (immunity terms).
- The "…" factors are exactly those of §3, §7 and §8: the noise term (e_{ℓ+1})²·λ/z², the cross term √U₂^R·e_{ℓ+1}·λ, and the bias term
  √(ηU^R)·(random part).

**Variance and Freedman.** The per-step variance of Y_C is ≤ y_C²·λ²·(e_{ℓ+1}² + U-floor) + y_C·λ (Poisson).
- Freedman's inequality applies per cell and needs a union bound over cells.
- Number of cells ≤ (z^{6}·#classes)^{L} = exp(O(L lnln N)) = N^{O(κ)}. The union bound needs failure probability N^{−O(κ)−1} per cell.
- Freedman with variance ≈ θ·e² gives tails exp(−Δ²/(θe²)). For a deviation Δ ≈ e/2 that is exp(−1/(4θ)) = exp(−√ln N/4), which is
  NOT ≤ N^{−O(κ)}.
- **So a per-cell w.h.p. bound with a union bound FAILS.** This is the same phenomenon as row 196 ("per-class fluctuations too big for
  union bounds"). The argument must stay in L²: track the averages U_ℓ, not every cell.
- Consequence: the conclusion is "most survivors have degree (1+o(1))λ|R|". That suffices if the process can tolerate a small set of
  atypical survivors. Modify the greedy so that picks are uniform among typical survivors (degree within (1 ± ε)). Atypical vertices
  only stop being picked; they are still killed. The process then needs only lower bounds on |R_typ|.
  This "typicality pruning" is a standard device, used in nibble arguments.
**Open in this skeleton:**
- the L² Freedman analogue for the averages U_ℓ (supermartingale for Σ_C w_C ε_C²);
- the effect of typicality pruning on π_j (picks no longer uniform in R);
- the top-level crude bound under pruning.

## 11. L² closure with a stopping time; no typicality pruning needed (2026-12-24, later)
- **Normalization.** Put ε_C := Y_C/(|R_j|·|D∩C|/|D|·Γ_C(j)) − 1, where Γ_C is the type factor (immunity of C's own classes relative to
  the average). Global rate fluctuations (common to all of R) then cancel exactly. At j = 0, ε_C ≡ 0, so **Φ_ℓ(0) = 0 for every
  level**. Measuring relative to D means no equidistribution input is needed beyond level 1.
- **Potential.** Φ_ℓ(j) := Σ_{alive C, level ℓ} w_C ε_C² / Σ w_C, with w_C = |D∩C|. Deaths depend on antipodal-class populations, not on
  ε_C beyond a random-sign correlation. So in expectation they do not bias the normalized average.
- **Per-cell dynamics.** dε_C = −(1+ε_C)r_C dt + dM_C. No mean reversion, so ε_C is a drifted martingale. Taking expectations,
  E Φ_ℓ(t) ≤ ∫₀^t [2√(E Φ_ℓ·E R_{ℓ+1}) + E V_{ℓ+1}] du,
  where R_{ℓ+1} = avg r_C² (rate deviations, §8) and V_{ℓ+1} = avg quadratic variation rate (§3, §7). Both are linear in level-(ℓ+1)
  statistics times θ-small factors, plus floors.
- **Stopping time.** τ := first j with Φ₁ > C/ln N or Φ₂^R > C/ln N. The nonlinear coefficients (√U^R in the cross term of §7 and the
  bias term of §8) use only the pre-τ bounds. Iterating the integral inequality over levels ℓ = 1…L (top: Φ_L ≤ N^{2c′} trivially)
  gives E Φ₁(τ∧s) ≤ floor + θ^{L}N^{2c′} ≤ (C/10)/ln N. Since per-step jumps of Φ₁ are tiny, Φ₁(τ) ≥ C/ln N on {τ < s}, so
  P(τ < s) ≤ 1/10 by Markov.
- **Conclusion without pruning.** The pick a is uniform in R, so E[kill] = average degree. By Cauchy–Schwarz this is
  λ|R|(1 + O(√Φ₁) + immunity), and Var(deg a) ≲ λ²|R|²Φ₁. Then |R_j| is a martingale with relative noise ≈ λ√Φ₁ per step, and
  √(s/λ)·λ√Φ₁ → 0. So |R_s| ≥ |D|e^{−(1+o(1))s} on {τ ≥ s}. **Per-vertex control is never needed**: the union-bound obstruction of
  §10 is bypassed.
- **The one essential extra statistic** (from §8; this cannot be avoided). Bounding the bias term crudely by Cauchy–Schwarz
  (ρ = 1) gives a per-level factor ≈ c′²η²C·ln N, which is FATAL. One needs the *tested* statistic
  Ψ_{ℓ+1}(g) := avg_C (Σ_{c′} g(c′)ε′_{C,c′})² ≲ U′·‖g‖₂² for the global test functions g = ε^R_q.
  Equivalently: the cross-cell covariance matrix Cov_C(ε′_{C,c′}, ε′_{C,c″}) has operator norm O(U′), i.e. no deviation pattern is
  shared by many cells beyond what the product decomposition removes. Common shocks (a pick kills a whole class mod q in every
  cell) are exactly multiplicative, so they sit in ε^R, not ε′. The non-multiplicative residue comes from level ℓ+2.
  So Ψ satisfies a recursion of the same shape, with test functions g ⊗ (level-1 data). This makes a second hierarchy of "tested"
  potentials. That it closes is plausible but NOT verified.
**Status:** the architecture is complete: L² potentials, a stopping time, no union bound, no pruning. The proof reduces to (a) the
one-step drift/variance lemmas (§3, §7, §8, with overlaps and types), (b) closure of the tested hierarchy Ψ, and (c) Konyagin's
small-prime layer and parameters. Still a SKETCH; (b) is now the main risk.

## 12. Risk (b) quantified: the tested hierarchy does not close by naive truncation (2026-12-24)
- **Recursion for Ψ.** A step's non-multiplicative residue in C∩c′ is the kill of C∩c′∩(−a mod q′²), deviating by
  (|C∩c′|/q′²)·ε″_{C,c′,−a}. So the drift of Ψ_{ℓ+1}(g) involves Ψ_{ℓ+2}(g⊗ε^R_{q′}) (a tensor test function), and its variance involves
  Ψ_{ℓ+2}(g⊗δ_{c″}).
- **Each tensor factor.** It carries ‖ε^R_{q′}‖² = q′²U^R. The target bound is Ψ(G) ≲ U·‖G‖², but a crude Cauchy–Schwarz at the top level
  gives Ψ_L(G) ≤ ‖G‖²·(∏ q_i²)·U, which loses q² per tensor factor.
- **Net per-level factor if truncated at the top:** θ·q²U^R ≈ (ln N)^{−1/2}·(ln N lnln N)²/ln N ≫ 1. **DIVERGES.** A one-level
  truncation (crude bound at level ℓ+2 inside the drift of Ψ_{ℓ+1}) does not obviously help either; I have not fully worked it out.
- **What would rescue it:**
  - (i) a structural reason that ε^R is "independent" of each cell's interaction pattern. ε^R is the weighted average of the ε′_C, and
    distinct cells share only common shocks, which are multiplicative. This is a decorrelation statement across disjoint cells.
  - (ii) a different process that removes selection bias, e.g. reweighted picks. The naive reweighting ∏_q(1+ε^R_{q,a})^{−1} has
    log-variance ≈ π(z³)U₁ ≫ 1, so it is useless.
  - (iii) restricting the bias analysis to primes where it matters. The bias enters with weight ν_q/q⁴, so only q ≈ z matters, but
    the tensor growth is in the number of levels, not in the primes.
**Verdict:** the lnln route is now reduced to one clean probabilistic statement, decorrelation of interaction patterns across disjoint
cells under common multiplicative shocks. That is believable but unproved, and the simplest closure attempt diverges. Pausing this
thread; everything is logged.

## 13. Attack on the decorrelation lemma (2026-12-24, later): reformulation, a clean non-adaptive lemma, and where the difficulty sits
**13.1 Tested statistics and sibling correlations.**
- avg_C⟨G, e_C⟩² = ⟨G, Cov·G⟩ with Cov(c,c′) = avg_C e_C(c)e_C(c′). So the needed bound Ψ ≲ U‖G‖² holds iff the off-diagonal
  "sibling" correlations satisfy |avg_C e_C(c)e_C(c′)| ≲ U/q² (c ≠ c′).
- After the product decomposition, siblings have NO direct seed: they are disjoint, and all common shocks are multiplicative. Their
  covariation comes only from the shared pick a, through Σ_{c″} e″_{C,c}(c″)e″_{C,c′}(c″) at the next level.
- But the drift terms re-introduce one global test factor ε^R per step. The depth-d test functions have norm ∏q_i·(U^R)^{d/2}.
  - Random-sign propagation from depth d+1 to depth d gains γ = s√U^R/z ≈ (ln N)^{−1/2}/lnln N.
  - A crude Cauchy–Schwarz at the truncation depth D loses s√U^R·∏_{i≤D} q_i.
  - Net: z(γz)^D with γz ≈ √ln N ≫ 1. **Truncation at any depth diverges** (this confirms §12 with the exact bookkeeping).
**13.2 Exact sieve form of the process [PROOF, trivial].**
- R_j = D ∩ Π(A_j), where Π(A) := {x : x mod q² ∉ −A_q for all q ∈ P} is a product set (box) in Ω = ∏_q Z/q².
- The greedy is exactly a random sieve whose removed classes −A_q are the antipodes of points drawn from the current sifted set. Cell
  deviations measure how far D ∩ Π(A) is from |D|·μ(Π(A)) on sub-boxes. In the product model (D = Ω) everything is exact: there are no
  deviations, and the process lives below the CRT level. All difficulty comes from D being a thin (N ≪ ∏q²) sample of Ω.
**13.3 Non-adaptive lemma [PROOF given equidistribution].**
- Let each A_q be a uniformly random ν_q-subset of Z/q², independent over q and independent of D, with ν_q ≤ ηq². Put X = |D∩Π(A)|.
- Then E X = |D|·μ, with μ = ∏(1 − ν_q/q²). Also P(x, y survive) = μ²·∏_{q: q²|x−y}(1 − ν_q/q²)^{−1}·(1 + O(Σ_q ν_q/q⁴)) for x ≠ y.
- Hence Var X/(EX)² ≤ 1/EX + avg_{x≠y∈D}[e^{η′ω_P(x−y)} − 1] + O(ηλ/z), with ω_P(m) = #{q ∈ P : q² | m}.
- If D is equidistributed mod q² (pairs with q² | x−y number ≈ |D|²/q², up to Konyagin's level, plus the trivial bound N/q² + 1 above it),
  the average is O(ηλ + N^{δ₅−α/2}).
- **So a sieve with non-adaptive random classes concentrates, at relative error O(√(ηλ)), all the way to mass s = c′ln N.** The same
  holds for biased-but-independent class laws P(c ∈ A_q) ∝ 1 + b_q(c), with b deterministic.
**13.4 Diagnosis.**
- The whole lnln question is the adaptivity of A: the classes are antipodes of points drawn FROM D ∩ Π(A), so A may align with D's fine
  structure.
- Bias alone is harmless (13.3). Dependence on the realized sifted set is not obviously harmless, and an adversarial A (row 196) shows it
  can be fatal in the worst case.
- Change-of-measure to an independent law fails: the likelihood ratio involves Σ_j Σ_q ε^R_q(a_j) over all q, whose variance is
  ≈ k·π(N^{1/4})·U ≫ 1.
- Promising next idea (not done): a *weighted* change of measure that only needs to match the class laws for q ≲ z^{O(1)}. The large-q
  coordinates enter the second moment with weight (ν_q/q²)² and could be handled by 13.3 conditionally on the small-q history. This
  splits the problem into "small primes adaptive, large primes effectively non-adaptive", a hybrid of Konyagin's two-stage design.

## 14. Hybrid and one-sided variants (2026-12-24)
- **Hybrid ("large primes non-adaptive by alteration").** Run the greedy against conflicts at primes ≤ Z only, then delete pairs that
  conflict at q > Z.
  - Expected conflicts per new pick ≤ Σ_{q>Z} max_c|D∩Π∩c|/|D∩Π| ≤ N^{δ₅+c′}/Z by the crude bound |D∩Π∩c| ≤ N/q² + 1.
  - So Z ≥ k·N^{δ₅+c′} is needed. The adaptive range must extend to N^{δ₅+c′+o(1)}, which contains all the weight-carrying primes
    q ≈ z. **No gain**; this is just Konyagin's z₃.
- **One-sided target suffices.** By the union bound, |R_{j+1}| ≥ |R_j| − 1 − deg(a) and E[deg a | F] ≤ |R|^{−1}·Σ_q Σ_c n_c n_{−c}
  (n_c = |R∩c mod q²|). So only the antipodal sum-pair energy needs control:
  **(SPE)** Σ_c n_c n_{−c} ≤ (1+o(1))|R|²/q² on q²-weighted average over q, for all j ≤ k.
  This is one-sided and level-1 only, so it is strictly weaker than U₁ = o(1). Dead classes (c ∈ A_q ⇒ n_{−c} = 0) only help.
- **Self-correction in SPE.** An alive antipodal pair dies with probability (n_c + n_{−c})/|R|, so heavy pairs die preferentially. The
  normalized energy r_q = S_q/(|R|²/q²) therefore has a negative drift ∝ (2/q²)·Cov(class size, pair product). But its total strength
  over the process is K·2/q² ≈ 2η = O(1): a bounded damping, not a contraction ≪ 1. Level-2 deviations still drive r_q through the
  other primes' kills. **So SPE does not close on its own.** It does show that level-1 deviations push the degrees down (favourable
  sign), so the failure mode, if any, must come from level-2 alignment, i.e. the same decorrelation lemma.
**Thread status:** paused at a precise statement. The lnln improvement ⇐ decorrelation of disjoint cells under the adaptive sieve
(§11–13). Everything else is technical.

## 15. Second attack on decorrelation (2026-12-24, later)
**15.1 Martingale-at-selection (rigorous).**
- Normalize the interaction pattern of a cell w.r.t. the current R-weights: Σ_{c′}|R∩c′|·e_C(c′) = 0.
- A pick selects class c′ with probability |R∩c′|/|R|, so E[e_C(selected class) | F_j] = 0 EXACTLY. Hence
  Σ_{c′∈A_q} e_C^{(at its selection time)}(c′) is a martingale (Freedman applies), and the same holds jointly over all primes q (one
  filtration).
- So the "selection bias" of §8 has **no first-order part**. What remains is the drift-after-selection
  Σ_{c′∈A_q}(e_C,now(c′) − e_C,sel(c′)), which is driven by the level-(ℓ+2) immune-fraction deviations, and so on.
- With exact bookkeeping, the chain has per-level gain ≈ s√η/z (coherent over primes) or ≈ (ln N)^{−1/2} (random over primes, using
  §7). A crude (absolute-value) bound at any depth replaces √ν by ν and loses √ν ≈ z√η per index. That is the same divergence as
  §12–13: z(γz)^D. **The core obstruction is unchanged**: sums over immune classes of deeper interaction deviations must have random
  signs, and that is a sibling-decorrelation statement at the next depth.
**15.2 Exponential-moment reduction (rigorous) — constant-factor slack is enough.**
- Put f_j(x) = |N(x)∩R_j|/|R_j| (defined for all x, alive or not), Λ_x = Σ_{j<k} f_j(x), and W_x = ∏_j(1 − f_j(x) − 1/|R_j|)^{−1}.
  Then 1[x∈R_j]·∏_{i<j}(1 − f_i − 1/|R_i|)^{−1} is a P-martingale, so E[1[x∈R_k]W_x] = 1.
- Hölder with p = 1+ε gives P(x∈R_k) ≥ (E W_x^{(1+ε)/ε})^{−ε}. Jensen over x gives
  **E|R_k| ≥ |D|·(E avg_{x∈D} e^{(1+ε+o(1))Λ_x/ε})^{−ε}.**
- **Exact double counting:** avg_{x∈D} f_j(x) = avg_{y∈R_j} deg_D(y)/|D| ≤ (1+o(1))λ, using only D's degree regularity (level-1
  equidistribution of D, Konyagin's Lemma 12). So avg_x Λ_x ≤ (1+o(1))s **regardless of how adaptive the process is**.
- Hence the lnln bound follows from a *no-heavy-tail* statement **(A′)**: E avg_x exp(q′Λ_x) ≤ e^{Cs} for some constant C. Losing a
  constant factor in s is harmless for the order (ln N lnln N)².
  - Sufficient: a one-sided sup bound with CONSTANT slack on time-averaged class densities, Σ_j |R_j∩c|/|R_j| ≤ C·k/q², for all
    c mod q² and q ≤ N^{δ₅+c′+o(1)}. Larger q are handled by the trivial bound |R∩c| ≤ N/q² + 1.
  - For (A′), the martingale (noise) part of a class's log-density has variance ≈ θ₀ ≈ 1/ln N. Constant-size deviations therefore have
    tails N^{−C²/2}, and **a union bound over all classes works** (unlike the o(1) version, §10).
  - Only the drift needs care: it must integrate to O(1) over time s ≈ ln N, i.e. average O(1/s) per unit time. The selection part is
    the rigorous martingale of 15.1. The drift-after-selection part is again the residual: a crude level-2 sup bound gives O(η) per
    unit time, i.e. O(ηs) = O(ln N) in total. **Still fatal without random signs.**
- Net: (A′) is a much weaker target than the o(1)-uniformity hierarchy (constant slack, level 1 only, union bound allowed, mean
  exactly controlled), but it still needs the same residual cancellation.
**15.3 Toy numerics (code/lnln_alignment_sim.py; pre-asymptotic, an indication only).**
- Setup: greedy on [1, 8·10⁶], kill rule q² | x+a with q ∈ [11, 300]; cells = classes mod 11², sub-classes mod 13².
- Tested statistic E_C[⟨ε^R, e_C⟩²] / random-sign prediction = 1.27, 0.96, 0.80, 0.88, 1.01, 0.92 at |R|/N = e^{−0.5} … e^{−3}. The
  shuffled-label control gives 0.93–1.05. **No alignment beyond random sign.**
- Var(immune fraction across cells)/Poisson = 0.10 → 0.64 (sub-Poisson). For an interval D the initial counts are exact, so deviations
  are generated by the process alone and stay below the Poisson scale here.
- This is consistent with decorrelation, but the regime (η_q ≲ 1, few levels) is far from asymptotic.

## 16. Breakthrough (sketch level): the decorrelation lemma is an artifact of IMMUNITY — remove it with the "double-kill" greedy (2026-12-24)
**16.1 Diagnosis.**
- Every O(1) inhomogeneity in §3–15 came from immunity (coincidence). In the single-kill greedy, a survivor x with x ≡ a (mod q²) for some
  pick a has a dead antipodal class, so it is never killed via q. This creates:
  - the 0/1 "coincidence shocks" (the floor U ≳ θ₀η, §8);
  - the O(1) test functions 1_{A_q} in every drift term (§8, §12–15);
  - hence the selection-sum chains whose crude truncation always diverges.
- In the exact one-step drift, the pick law π(c″) vanishes on −A_q while survivors still occupy A_q. That asymmetry is the whole problem.
**16.2 The modified process (double-kill greedy).**
- Pick a uniformly in R. Remove a and every x with x ≡ **±a** (mod q²) for some q ∈ P. Killing extra vertices is always allowed: the
  picks stay pairwise non-conflicting, since a later pick b has b_q ∉ {a_q, −a_q}.
- Survivors: R_j = {x ∈ D : x_q ∉ ±A_q ∀q}. Every survivor's classes AND antipodal classes are alive. All picks have distinct residues
  mod every q² (q ≥ z), so k ≤ z²·η/2. That is consistent with k = ηz²/2.
- Cost: the kill rate doubles (λ → 2λ), so k = s/(2λ). That is only a constant factor.
**16.3 Why every bias is now ∝ √(global variance).**
- Every survivor has rate Σ_q 2/n_alive(q)·(1 + O(ε^R)): there are NO types.
- Cell drift. With π = ρ_R and Δ = ρ_C − ρ_R (where Σ_alive Δ = 0), rate_C − rate_R = Σ_q Σ_{c′} ρ_R(c′)(Δ(c′) + Δ(−c′)), and
  |Σ_{c′}(ρ_R(c′) − ρ̄)Δ(±c′)| ≤ q^{−2}√(U^R_q·U′_{C,q}) by Cauchy–Schwarz.
  So |drift_C| ≤ 2√(U^R·U′_C) per unit time, and its contribution to U_ℓ over the whole process is ≤ 4s²·U^R·U_{ℓ+1}.
  **A crude bound suffices once U^R is polynomially small.**
- Cross-prime covariances (§7): ≤ √U₂^R·σσ′, so the total is ≤ (1 + √U₂^R·z/ln²z)·Σσ², which is fine if U₂^R ≪ z^{−2}.
- Deaths: a class pair (±c) dies with probability ρ(c) + ρ(−c). That is global, so sub-cell deaths are multiplicative across cells.
  Correlation with ε_C enters only through ε^R(c_i) (√U^R-small). Removing heavy classes does not create deviations.
- **No floor:** whichever classes ±a_q a pick hits, both are alive with ≈ proportional sub-cells. Dynamic deviations at level ℓ are
  generated only by level-(ℓ+1) deviations, seeded at the top (crude |ε| ≤ N^{c′}) and by D's static inhomogeneity.
**16.4 Static inhomogeneity of D = S₂ (antipode-free random halves H_p, p < z₁) [PROOF SKETCH, second moment over the halves].**
- Pair law: P(x,y ∈ H_p) = 1/4·(1 + [p² | x−y] − [p² | x+y]) exactly (x, y ≢ 0). So E|D∩P|² = 4^{−π}Σ_{x,y∈P}K(x,y) with
  K = ∏_{p<z₁}(1 + [p²|x−y] − [p²|x+y]).
- For an AP P of length L, the local factor is exactly 1 per prime, using the counting (1/(p²−1))·2 + ((p²−2)/(p²−1))(1 − 1/(p²−2)) = 1.
- The global errors are:
  - the sifted density of {x+y} given Δ, by the fundamental lemma (dimension 0, u = ln L/(2 ln z₁)): error e^{−u ln u} ≈ L^{−1/2+o(1)};
  - the average of 2^{ω_{<z₁}(Δ)} over an AP: error L^{−1/2+ε}.
- Hence Var/E² = 1/E + O(L^{−1/2+ε}). The relative L² deviation of S₂ over sub-APs of length ≥ N^{ε} is polynomially small in expectation
  over the halves, and w.h.p. by Markov. This is Konyagin's Lemma 12 pushed to all levels in L² (not sup), which is all we need.
**16.5 The closure (all ingredients now crude-safe).**
- Hierarchy over cells of modulus ≤ N^{1−δ₅−c′−ε} (primes in [z₁, N^{δ₅+c′+ε}]). Larger primes are handled by the max·mean bound
  X ≤ N/(Mq²) + 1 and the crude degree bound (needs δ₅ + c′ < 1/2).
- Noise factor per level θ₀ = s/(3z²) ≈ c′/(3δ² ln N (lnln N)²). Top: U_L ≤ N^{2c′}. Levels L ≈ (1−δ₅−c′−ε)ln N/(2 ln z), so
  θ₀^L = N^{−(1−δ₅−c′−ε)/2 + o(1)}.
- Stopping time τ: U₁^R or U₂^R > N^{−κ}. Before τ, the bias and cross factors 4s²N^{−κ} and N^{−κ/2}z/ln²z are ≪ θ₀. Hence
  E U₁, E U₂ ≤ N^{2c′ − (1−δ₅−c′)/2 + ε} + (static part) =: N^{−κ′}. Choose κ < κ′ (needs **c′ < (1−δ₅)/5**). Then P(τ < s) ≤ N^{κ−κ′}.
- On {τ ≥ s}: the level-1 class densities are uniform to N^{−κ/6} for q ≤ N^{κ/3}, with crude bounds for larger q (small weights).
  So the cumulative relative degrees satisfy Λ_x ≤ (1+o(1))s for all x, and §15.2 gives E|R_k| ≥ |D|e^{−(1+o(1))s} > 0 with
  k = s/(2λ).
- **Conclusion (if 16.3–16.5 survive a full write-up): f(N) ≫ (ln N · lnln N)²,** which would improve Konyagin's 2004 bound
  (ln N)² lnln N by a factor lnln N. Constant: k ≈ (c′δ₄/2)(ln N)²(lnln N)² with c′ < (1 − δ₄ ln 2)/5.
**16.6 What must still be checked (honest list).**
- (a) Write out the one-step drift/variance identities for the double-kill process, including overlaps (two primes), the pick's own
  removal, and dead-class normalization (n_alive).
- (b) The stopping-time bookkeeping with alive-weighted averages, and the death–deviation correlation term (uses fourth moments,
  crude N^{4c′}; needs κ > 2c′).
- (c) Lemma 16.4 in full (Konyagin's S₂ has extra conditions, e.g. odd and squarefree; adapt the halves to his exact construction).
- (d) Parameters: Konyagin's (6.25)–(6.27) with z = z₁, δ₅ = δ₄ ln 2, c′ < (1−δ₅)/5, δ₅ + c′ + ε < 1/8 (Lemma-12 range for level 1).
- (e) Re-check that no other O(1) inhomogeneity survives (I found none: dead classes have no survivors; survivors' antipodes are alive).
Status: SKETCH. The conceptual obstruction (decorrelation) is gone; what remains is technical. NOT for posting until (a)–(e) are done.
