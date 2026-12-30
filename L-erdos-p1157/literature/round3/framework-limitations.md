# Round 3, Agent B: limits of the conditional quarter-deletion framework

Auditor: Claude (round 3, Agent B), 2026-12-29. This was resumed under the coordinator's updated mandate.

Ramsey progress was read through item 688. Agent A's `optimization-frontier.md` was read and spot-checked, and Agent C's `arbitrary-deletion.md` §7 (witness W2) was read. I did not audit items 682–688; that is Agent D's task.

All Codex material is a provisional hand proof. Every obstruction below was verified in exact rational arithmetic and is a **statistic-level relaxation obstruction**. That is, it is a limitation of every argument that uses only the listed inequalities. It is **not** a host and **not** a counterexample.

Scripts are in `literature/round3/agentB/` and need only the Python 3.9 standard library. Run each with `python3 -I -B <script>`.

| script | content |
|---|---|
| `certify_nsys.py` | exact obstructions for the **current** (item 664–665) inequality set. Output: ALL VALID |
| `check_agentA.py` | independent re-check of A's two obstructions, plus a test against item 664 (7) |
| `certify_f1.py` | exact ceilings of the original item 636–637 scalar system, the candidates, and α = 1 at h = 9e-6. Output: ALL PASS |
| `certify_atoms.py`, `common.py` | exact checker for label-atom configurations, and helpers |

## 0. Answers

1. **Agent A's ceilings are superseded.** Agent A found 7.84e-6 for the unchanged framework and 3.6e-5 for the refined one. I re-verified both of A's exact obstructions with my own code, against A's own relaxations, and both are valid. **Both violate the newer two-label inequality** of two-label-budget (7) (item 664), by a factor of about 5–10 (see §1). Items 664–665 already certify the conditional branch up to h ≤ 4e-4.
2. **Ceiling of the current conditional quarter branch** (items 658–666, at e = 1/4 + o(1), K_+^Y = o(1), N = o(n³)). Results are stated in the theorem's normalisation, limsup h ≤ .36r².
   - [CONDITIONAL, Codex] A positive excess is certified for r ≤ 1/30, that is h ≤ 4.0e-4.
   - [RELAXATION OBSTRUCTION, exact] At r = 13/250 (h = .36r² = 9.73e-4) a 3-atom label configuration satisfies **every** inequality that the item 665 proof uses, in its sharpest stated form, and every protected set has excess ≤ −1.9e-3.
   - So no re-optimisation of constants, splits, multipliers or protected sets in this inequality set can pass **h ≈ 9.7e-4**.
   - [NUMERICAL EVIDENCE] Local search finds the first obstruction at r² ≈ .0023–.0027, that is h ≈ 8.3e-4–9.7e-4. None was found at r² = .002304. **Bracket: sup h ∈ [4.0e-4, 9.73e-4].**
3. **Ceiling for any improvement of α-control.** An exact obstruction with **no balanced labels at all** (α = 0) exists at r = 11/200, that is h = 1.09e-3. Every label has minority u = 2.8r², paid by the mismatch budget and the variance leak.
   - It satisfies every two-label inequality trivially, so **no strengthening of (7) or of the J-side** can push this branch past h ≈ 1.1e-3.
   - Only the minority accounting, the omission charge ω, or the label-cycle gain can push it further.
4. **Absolute cap of the two-list strategy** [PROVED LOCALLY, trivial]. Protecting one majority class already beats protecting both, because the j-list gains little. So positivity needs ω + u < g(1/2)/1.6 = .0104. The method controls ω only through ω ≤ E m ≤ h/c, with c ≤ 3/8 for the pointwise bracket method. So **h < .0039 always**, and h < .0054 even with the two-list total of .01436.
   - Arbitrary quarter deletion has h = Θ(1): constant D = 1/4 gives h = 1/8, and item 670 gives h < .3407. Optimisation of this branch therefore **cannot** reach arbitrary quarter deletion. This is a limitation of the framework (type ii), not a counterexample.
5. **Arbitrary quarter deletion, by regime.** I did not duplicate D's or C's work. Classification is in §4.
   - **N = o(n³)**, items 651–681: the record is .141818 at γ = 1e-10. Agent D estimates the formula ceiling at about .1449 under the cap g ≤ 2min(α, .04), and about .1515 without the cap. Agent C's W2 (h = 1/8, all arm averages 0, excess exactly 1/4 deleted) satisfies all of 651–681. This is a [RELAXATION OBSTRUCTION]: the statistics of 651–681 cannot close 25%.
   - **N = O(n²)**, items 682–684: these claim excess > 1/4 at exponent 4e-10 through arm statistics. That is a different regime, and Agent D is auditing it. Since W2 has every arm average equal to 0, whatever excludes it must come from the new arm inequalities (683's h + l). The small-h branch analysed here plays no role there.
6. **Smallest new inequality with real value** (§5). Within the conditional branch, the binding terms are:
   - the omission charge ω ≈ r² together with the variance leak (1/2)√V·√(E m*²) in two-label-budget (5);
   - the ε/8 term (signed source deficit) in φ_s, which lets about 19% balanced labels pass (7).
   Removing ε/8 only raises the ceiling to the α = 0 level, about h ≈ 1.0e-3. Removing the leak raises the α = 0 ceiling by about 27%. Neither reaches the absolute cap of item 4. **The ω-charge is the decisive term.** An inequality that charges only the part of the outside-cut omissions that actually falls on the protected list would move the cap by a constant factor. Ultimately, though, a separate large-h argument is required.

## 1. Spot-check of Agent A (requested)

`check_agentA.py` copies A's rational atoms and re-implements A's codex and refined relaxations independently.

- **Codex relaxation, h = 49/6250000:** mass, θ placement, both budgets, α²/32 ≤ (1+32α)Φ and excess = −9.48e-5 < 0 all pass. **CONFIRMED.**
- **Refined relaxation, h = 9/250000:** ε² + ρ² ≤ r², the shared budget, the R2 count and excess = −1.95e-4 all pass. **CONFIRMED.**
- I also ran A's `obstruction.py` for both cases. It reproduces the same atoms.
- **Against item 664 (7), first form** (α δ_J/4 ≤ (1+4α)Φ, using b_s = u_s, which is the most favourable choice for A):
  - codex configuration: 8.78e-3 vs 8.63e-4;
  - refined configuration: 1.14e-2 vs 2.10e-3.
  - Both are **violated**, so both configurations are excluded by the current inequality set.
- **Agreement:** I agree with A's verdicts on the candidates. My own exact run of the item 636–637 scalar system (`certify_f1.py`, with the α-root of (7) solved exactly, μ ≤ 14r² and c = 29) gives a ceiling of 6.505e-6 for γ → 0. That is lower than A's [7.56, 7.84]e-6, because A also optimises the μ multiplier.
- **One addition to A:** that relaxation also uses each (7)_θ for **all** thresholds at once. A uses a single θ. In my item 636–637-type LP this raises the relaxation sup from about 1.6e-5 (single θ, A-type) to about 2.6–3.0e-5 [NUMERICAL EVIDENCE]. This is now moot.

**Corroboration of item 664.** Before I saw item 664, I derived independently that the pair term 32αΦ of common-cut-rates (6) can be replaced by 8αΦ. The idea is to localise the failures of label s to its common support with s′, which carries mass (α/4)φ_s by the same L¹ cut used for the left side. Item 664 obtains 4αΦ by placing both labels' diagonals in one matching. The mechanism is the same and the coefficient is sharper, so I adopt 664.

**α = 1 at h = 9e-6** (the original task's lead). This is exact: f₇(1, 3/500) = −23189/31250000 ≤ 0. So equation (7) as written in item 636 admits α = 1 there, and the excess bound becomes −29r².
- This is an artefact of the crude bound Φ ≤ (2+16r)r² + α(r/8 + 4r²), whose per-label 4r² should be about d₀² ≈ r², and of the coefficient 32.
- Either 664 (7), or the exact per-label envelope, excludes α = 1 at that h.
- It is a relaxation phenomenon, not evidence of hosts with all labels mixed.

## 2. The current inequality set (reconstruction used for the obstructions)

**Globals.**
- ω, the omitted mass outside the forward cuts, satisfies ω ≤ E m ≤ r², with h = .36r² (two-label-budget (3), valid while l < .10).
- V is the mean squared matching imbalance, and ε = 1/2 − σ. They satisfy ε² ≤ V ≤ ω.

**Per label.** Here u = min(a_s, b_s), d = 1/4 − u, M = mismatch mass, and the side is B or L.

| tag | inequality | source |
|---|---|---|
| (6/R3) | u(1/4−u)/2 ≤ M + (uε + √u ρ′)/4, with ρ′² = V − ε² | 664 verified A's R3 |
| (5agg) | for **every** label set I: E_I u(1/4−u) − ½√V·√(μ_I/4 + μ_I²/2) ≤ M_I | two-label-budget (5) before its AM–GM step |
| (4) | E M ≤ r²/2 − V/4; φ_s = d² + ε/8 + 2M (an identity) | two-label-budget (4) |
| (7) | for **every** label set J: αδ_J/4 ≤ Φ_D + 4αΦ − 16E e², with E e² ≥ Φ_D²/δ_J + (Φ−Φ_D)²/(1/2−δ_J) and 0 ≤ Φ_D ≤ min(Φ, αδ_J/4) | two-label-budget (7), sharpest form; implies both displayed forms |
| σ | 2E a_s = 1/2 − ε exactly | definition; implies (9) |

**Excess** (section 6 of two-label-budget, b₀ → 0). The prover may protect **any** label set, split into B and L by majority. The excess is then
max(g(β) + j(λ), g(λ) + j(β))/1.6 − 2μ_P − ω.
I allow both assignments, and one-sided protection, so that the obstruction does not depend on the asymmetric list choice M_{Y,B}, M_{L,L}.

**What the exact checker proves.**
- All per-atom, budget and σ conditions are checked exactly.
- (5agg) is checked exactly at all vertex sets. This suffices because the left side is convex in the set weights: √(μ/4 + μ²/2) is concave.
- The excess is checked exactly at every protected vertex set. This suffices because the excess is convex in the excluded masses (g, j convex).
- (7) is checked exactly on the 21³ rational grid of fractional label sets. **Caveat:** off-grid fractional sets are not covered by an exact argument. They are covered by the float search and by concavity along each single-atom direction.

## 3. The two exact obstructions (`certify_nsys.py`)

| | r (h = .36r²) | ε, ρ′ | low class (all labels in it) | balanced class | E M / budget | max excess over all protected sets |
|---|---|---|---|---|---|---|
| (i) | 13/250 (9.73e-4) | .0478, .019 (V = .979r²) | mass .811, u = 3.33r², split .416/.584 | α = .189, d = .04684, M = 1.9e-4 | 6.888e-4 / 6.905e-4 | **−1.89e-3** |
| (ii) | 11/200 (1.09e-3) | 0, .0419 (V = .58r²) | mass 1, u = 2.80r², balanced split | none | 1.074e-3 / 1.074e-3 | **−1.08e-3** |

**Mechanism of (i).**
- With ε ≈ .92√V, the identity term ε/8 makes Φ ≥ αε/8. Item 664 (7) then admits about 19% balanced labels at almost no budget.
- The low labels carry minority ≈ 3.3r², paid by (6), (5agg) and the shared budget.
- Protecting one side gives g(.41)/1.6 against u + ω. Protecting both sides adds j(·), which is smaller than its minority cost.

**Obstruction (ii)** uses no J-side input. It is the ceiling for every possible α-control. It is a limitation of type (iii) for the statistics (6), (5agg), (4) and the item 665 excess pricing.

**Conversion h ↔ r².** The constant .36 comes from the step l < .10, which is justified only up to h ≤ 4e-4. For larger h the prover must re-derive c (c ≈ .35 still works near 6e-4). The pointwise bracket method cannot exceed c = 3/8, so the h-values in the table may be scaled by up to 1.042.

## 4. Classification

| claim | class |
|---|---|
| A's two obstructions are valid for A's relaxations | [PROVED LOCALLY], exact |
| ...and are excluded by item 664 (7) | [PROVED LOCALLY], exact, conditional on 664 |
| Item 636 (7) admits α = 1 at h = 9e-6 | [RELAXATION OBSTRUCTION] of that scalar framework only (type ii) |
| Item 636–637 framework (1): ceiling 6.505e-6 (c = 29, γ → 0); 3.80e-6 at γ = 1/120000; candidates A, B, C consistent | [PROVED LOCALLY], exact bisection certificates |
| Current branch: sup h ≥ 4e-4 | [CONDITIONAL], Codex 665, not re-derived |
| Current branch: sup h ≤ 9.73e-4 for any argument using the §2 set | [RELAXATION OBSTRUCTION], type (iii) for those statistics; (7) exact on a grid |
| Any α-control: h ≤ 1.09e-3 | [RELAXATION OBSTRUCTION], type (iii) |
| First obstruction near h ≈ 8.3e-4–9.7e-4 | [NUMERICAL EVIDENCE], local search over 3-atom families; more atoms could lower it |
| Two-list cap h < .0039 (one side), < .0054 (two sides) | [PROVED LOCALLY], trivial, type (ii) |
| Small-h branch cannot reach arbitrary quarter deletion | [PROVED LOCALLY], type (ii); not a counterexample |
| W2 blocks 25% for the statistics of 651–681 | [RELAXATION OBSTRUCTION] (Agent C), type (iii) |
| Items 682–684 (N = O(n²)) | [UNRESOLVED] here; Agent D audits |
| No genuine counterexample has been found | — |

## 5. Which inequality would move the ceiling

These are float scans of the §2 model, so they are [NUMERICAL EVIDENCE].

- **Removing ε/8 from φ** (for example, via a sign or size bound on ε finer than ε² ≤ V): the full ceiling rises only to the α = 0 level, about r² ≈ .0027–.0029.
- **Removing the variance leak in (5agg)** (minority rows uncorrelated with row deficits): u/r² falls from about 2.8 to about 2, and the α = 0 ceiling rises by about 27% (h ≈ 1.25e-3).
- **The decisive term is ω.** Both the omission charge in the excess and the budget scale with ω ≤ h/c. Even with u = 0, the cap is h < .0039. So the highest-value structural inequality for this branch is a **charge on the protected lists smaller than ω**: only the outside-cut omissions that land in M_{Y,B} should be charged. The difficulty is the skew pair law. Item 4 of minority refinement shows that the β-factor needs per-cell control of d_bs, which is not available.
- **Past h ≈ 4e-3** no inequality of this type helps. A large-h branch is needed: the N = O(n²) arm route of items 682–684 under audit, or a new N = o(n³) input that kills W2.

**Recovery point.**
- `certify_nsys.py` contains the configurations.
- The float search code (`nsys.py`, `refine.py`) is in the session scratchpad and was not copied here. The model is fully specified in §2 and is about 60 lines to rebuild.
- To tighten the bracket [4e-4, 9.73e-4]:
  1. search 4- and 5-atom families, including K-class labels with .04 ≤ u < .188;
  2. replace the J-grid check of (7) by an exact argument;
  3. derive the prover-side dual for r ∈ (1/30, .048).
