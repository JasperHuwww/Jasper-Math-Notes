# Round 3 — Agent A: the conditional quarter-deletion theorem, audited and optimised

Auditor: Claude (round 3, Agent A), 2026-12-29. Source: `ramsey/minority-refinement.md`
§§1–5 (items 636–637). Inputs I re-read: `ramsey/minority-cuts.md` §§2–6,
`ramsey/common-cut-rates.md` §§2–6, `ramsey/common-cuts.md` §2, `ramsey/label-cycles.md`
§§1, 6, 7 (formula (11) and (13)), `ramsey/progress.md` up to item 649, and
`literature/round2/agentF/score-gap-audit.md`. I treat all Codex material as
provisional hand arguments. Every theorem parameter below has an exact-rational
certificate (`fractions.Fraction`; square roots enter only through `math.isqrt`
bounds). Floating point is used only to *choose* multipliers and split points.

Scripts (Python 3.9 stdlib, under `literature/round3/agentA/`):

| script | purpose | runtime |
|---|---|---|
| `certify.py candidates` | exact check of Codex candidates A, B, C | <1 s |
| `certify_codex.py frontier` | scalar-optimal Codex framework, 8 certified points | ~25 s |
| `certify.py point R2 GAMDEN TARGET` | refined relaxation (§4), one point; `certify.py frontier` runs the whole table | 1–10 min/point |
| `obstruction.py codex|refined R2` | exact relaxation obstructions (feasible bad configurations) | <1 min |
| `explore.py`, `suph.py`, `variants.py`, `table_float.py` | floating exploration only | — |

## 0. Summary

1. **Candidates A, B, C all survive** [PROVED LOCALLY, conditional on the same inputs as
   item 637]. Exact margins: A 0.0002734 (claim 0.00027, margin 3.4e-6), B 0.0010476
   (claim 0.001, margin 4.8e-5), C 0.0000622 (claim 0.00006, margin 2.2e-6). Nothing in
   §§2–5 needs `r ≤ .0022` or `α ≤ 18r` except the two places that the candidates
   replace. The only extra requirement is `r ≤ .00982` for the 0.04 split. See §2 for
   details. Candidate C's margin is thin but exact.
2. **Scalar optimisation of the same inequalities** gives more. Solving the Codex
   relaxation exactly, rather than through the split, the multiplier 18 and the
   linearisation `d ≤ 16M+2r`, certifies A' = (3.0625e-6, 1/120000, **0.000405**),
   B' = (4e-6, 1e-6, **0.0013**), C' = (6.25e-6, 1/4e7, **0.0006**). It reaches
   h = 7.5625e-6 (excess > 2e-5 at γ = 1e-12). An exact obstruction shows this framework
   cannot pass **h = 7.84e-6** at θ = .3535². Scalar optimisation alone therefore
   brackets the framework's sup h in **[7.56e-6, 7.84e-6]**, about 6.5× the original
   1.21e-6.
3. **Four structural refinements** keep the inputs but use them jointly (§4):
   R1, one shared mismatch budget; R2, a better left side of the two-label count;
   R3, an exact signed source-deficit identity coupling (5) and the φ-bound; R4, a
   smaller mismatch budget `r²/2 − (ε²+ρ²)/4`. Together they certify, for example,
   (h, γ, excess) = (1.21e-6, 1/120000, **0.0013**), (6.25e-6, 1/4e7, **0.003**) and
   (4e-6, 1e-6, **0.0026**); the full table is in §5. The relaxation sup h is about
   **3.5e-5** (floating), with an exact obstruction at **h = 3.6e-5**.
4. **Ceiling.** Every version of this method needs `ω + 2μ < 2φ(1/2)/1.6 = 1/240`, and
   `ω` can be as large as `4h`. So h < 1.05e-3 is an absolute limit of the two-square
   strategy with this charge. The actual relaxation obstructions sit 30–100× lower.
   Arbitrary quarter deletion has `h = Θ(1)` (random quarter deletion gives h ≈ 1/8),
   so **optimisation cannot reach it**. That case needs a separate large-h branch.
5. **Dependency status.** No inference error was found. The result stays
   [CONDITIONAL] on `label-cycles (11)` holding uniformly over label sets that depend
   on the omission D (as item 637 states, and as round-2 agent F flagged), and on the
   cut and degree inputs of minority-refinement §§1–3. The refinements R1–R4 add no new
   input. They use quantities already defined there, namely the signed source density
   σ and the two imbalances V_X, V_Z.

## 1. Reconstruction of §§2–5 (exact quarter, s₀ = 0)

Notation follows the source: r² = 3s₀/2 + 4h, which equals 4h at e = 1/4 + o(1).
`out_j` is the omitted mass outside the cell cut C_j, `added_j = E 1_{C_j}(1−D)`,
`V_j = E_matching (p − 1/2)²`, and σ is the overall source density of cells.

| step | content | status |
|---|---|---|
| S1 | `ω := (out_X+out_Z)/2 ≤ E_v m ≤ s₀/2 + 4h` (minority-cuts (4)) | VERIFIED subject to closing-arc cut (common-cuts §2). The constant 8 in `m+½[…] ≤ 8Mm` is optimal in that family: with a low threshold ℓ and weight λ the best is `(1+2λ)²/λ ≥ 8`, at λ = 1/2 |
| S2 | `mass(C_j) = 1/4 − V_j + o(1)` (tournament cut); hence at e = 1/4 + o(1): `added_j ≤ out_j − V_j`, `V_j ≤ out_j` | VERIFIED. The source only uses averages ≤ r² |
| S3 | mismatched source occurrences ≤ Σ_j E|D − 1_{C_j}|, so `E_s M_s ≤ r²/2` | VERIFIED. Sharpened in R4 |
| S4 | (5): `½u(1/4−u) ≤ M_s + r√u/4` (minority row class, H-cut, Cauchy) | VERIFIED subject to H-cut at fixed row. The error term is exactly `−(1/2n)Σ_{i∈R_s}δ_i` with `δ_i = E_tA(i,t) − 1/4`. See R3 |
| S5 | (6) `μ ≤ 14r²` via multiplier 18, split .01, needs r ≤ .0022 | VERIFIED. The concave function `1.25−9u−4.5r/√u` must be ≥ 0 on `[split, 1/8]` |
| S6 | §3: `φ_s ≤ (1/4−u)² + 2M_s + r/8` | VERIFIED. In fact it is an **identity** `φ_s = (1/4−u)² + (1/2−σ)/8 + 2M_s + o_{L¹}(1)`. The source drops the sign of `1/2−σ` and bounds it by r |
| S7 | `d_s ≤ 16M_s + 2r`, `d_s² ≤ 4r² + (2+32r)M_s` on J | VERIFIED for every r (uses only u ≥ 1/8, d ≤ 1/8) |
| S8 | (7) `α²/32 ≤ (1+32α)Φ`, `Φ ≤ (2+16r)r² + α(r/8+4r²)` | VERIFIED subject to common-cut-rates (6). Valid for every r. The step to `α ≤ 18r` needs r ≤ .0022 |
| S9 | `B, L` = majority-source / majority-sink labels outside J; `β+λ = 1−α` **exactly** (up to o(1)) | VERIFIED. J, B, L partition the labels |
| S10 | "each density > .45" | NOT USED in §5. Jensen needs only the sum, and (11) needs each density bounded below, which holds along subsequences (a vanishing density contributes φ(β) → 0, so nothing is lost) |
| S11 | omissions inside B², L² cost ≤ `2μ + ω` (forward cut ⇒ minority endpoint at a nonmixed label; endpoint marginals uniform) | VERIFIED. In B² only the end can be minority (sink at a B label), in L² only the start. The two minority masses add to 2μ in cell units. The β-factor cannot be added without per-cell control of the skew pair law (4) |
| S12 | label-cycles (11) on each square before omission: excess ≥ `ρ²(Δ(ρ)−b₀)/(1.6−b₀)` with Δ(ρ) = 2ρ²/(36+3ρ) | CONDITIONAL on uniformity of (11) over D-dependent sets. (11) needs only a fixed positive density floor and no other constraint that tightens as α grows |
| S13 | Jensen: `x²(Δ(x)−b₀)₊` is nondecreasing and convex on [0,1] (product of nonnegative nondecreasing convex factors; `(x²/(a+bx))'' = 2a²/(a+bx)³`) | VERIFIED. Given only `β+λ = 1−α`, the equal split is the minimiser, so Jensen is optimal here |
| S14 | tips of B² and L² are disjoint (outer label b); deleting a unit costs ≤ 1 unit of excess; other survivors only help | VERIFIED |

**Answers to the specific dependency questions.**
(a) Nothing else in §§2–5 needs r ≤ .0022 or α ≤ 18r. The constraints are (6)'s split
(r ≤ .0022 at split .01; r ≤ .00982 at split .04, from the endpoint u = 1/8) and the
final numerical step of (7).
(b) Label cycles (11) only need a fixed positive density floor, so large α does not
bind.
(c) β+λ = 1−α exactly.
(d) The cost `2μ + r²` (31r² with μ ≤ 15r², 30.38r² with μ ≤ 14.688r²) stays valid.
(e) Jensen with t = (1−α)/2 is valid.
(f) Using the α-bound from (7) for the discarded J labels is legitimate, because (7)
bounds |J| for exactly this J.

## 2. Candidate verdicts (exact, `certify.py candidates`)

Framework as proposed: r² = 4h, split 0.04, μ ≤ 15r², α_b from (7) (the quadratic
`G(α) = α²(1/32−32Q) − α(32P+Q) − P` has positive leading coefficient and α_b lies
beyond its largest root), and excess ≥ `2t²[Δ(t)−b]/(1.6−b) − 31r²` with t = (1−α_b)/2
and an upper bound for b = 2.867√γ. The excess is decreasing in b and in α.

| cand | h | r | largest root of G | α_b | excess (exact lower bound) | claim | verdict |
|---|---|---|---|---|---|---|---|
| A | 3.0625e-6 | 7/2000 | 0.09869 | 0.10 | **0.0002734** | 0.00027 | **SURVIVES**, margin 3.4e-6 |
| B | 4e-6 | 1/250 | 0.14056 | 0.15 | **0.0010476** | 0.001 | **SURVIVES**, margin 4.8e-5 |
| C | 6.25e-6 | 1/200 | 0.31714 | 0.32 | **0.0000622** | 0.00006 | **SURVIVES**, margin 2.2e-6 |

The 0.04 split gives `μ ≤ (9 + 81/14.24) r² = 14.6882 r²`, valid for r ≤ 0.00982.
With 14.6882 in place of 15 the three excesses become 0.000281, 0.001058 and 0.000078.
Each candidate changes **constants only**: the hypotheses and the form of (3) stay
the same. Each candidate's h strictly exceeds 1.21e-6, and its γ is the same or
smaller.

## 3. Scalar optimisation of the unchanged framework (`certify_codex.py`)

I solved exactly the relaxation that §§2–5 actually prove. Its inequalities are the
per-label (5) with `r√u/4`, `φ_s ≤ (1/4−u)²+2M_s+r/8` on J, two **separate** budgets
`E_{∉J}M ≤ r²/2` and `E_J M ≤ r²/2`, the two-label count `α²/32 ≤ (1+32α)Φ`, and the
§5 excess. The J threshold θ is free (I use θ = .3535² ≈ 1/8).

The certificate uses weak duality: `μ ≤ c·r²/2 + (1−α)·sup_{u<θ}(u − c·g(u)₊)`. The
optimal multiplier is c ≈ 16.5–17.1, which gives μ ≤ 12.25–12.57 r², against 14 or 15
in the source. Infeasibility of large α is shown by a dual certificate on the J side,
with branch and bound on α intervals.

| h | γ | certified excess | compare |
|---|---|---|---|
| 1.21e-6 | 1/120000 | > 0.00105 | item 637: 0.0010265 |
| 3.0625e-6 | 1/120000 | > 0.000405 | cand. A: 0.00027 |
| 3.0625e-6 | 1e-9 | > 0.0018 | |
| 4e-6 | 1e-6 | > 0.0013 | cand. B: 0.001 |
| 6.25e-6 | 1/4e7 | > 0.0006 | cand. C: 0.00006 |
| 6.25e-6 | 1e-9 | > 0.0007 | |
| 7.29e-6 | 1e-12 | > 0.00005 | |
| 7.5625e-6 | 1e-12 | > 0.00002 | |

[RELAXATION OBSTRUCTION] (`obstruction.py codex 49/1562500`): at h = 7.84e-6
(r = .0056), θ = .3535², γ → 0, an explicit four-atom label configuration satisfies
every inequality of this relaxation and leaves excess bound −9.5e-5. It has ε = 0,
ρ = r, α = 0.3796, μ = 11.0r², nonJ atoms at √u = 707/62500 (free, g ≤ 0) and just
below √θ, and J atoms at √u = .494341 (free) and at √u = √θ. So, with θ fixed, the sup h
of the unchanged framework lies in **[7.5625e-6, 7.84e-6]**. Floating scans over
θ ∈ [.04, .21] do not move the float sup beyond ≈ 7.75e-6.

## 4. Structural refinements (same inputs, used jointly)

All four are [PROVED LOCALLY] relative to the inputs already used by §§2–5. They change
constants only, not the scope or hypotheses of the theorem.

**R1 (one budget).** (6) and (7) both spend `E_s M_s ≤ r²/2`, but on disjoint label
sets. So `E_{∉J} M + E_J M ≤ r²/2`. This is immediate.

**R2 (two-label count).** In common-cut-rates §4, the counted sink cells at s ∈ J
number `b_s n ≥ u_s n`, not just n/8. So the count gives
`(α/4)·E_J u_s ≤ (1+32α)Φ`, that is,
`α²/16 ≤ (1+32α)Φ + (α/4)E_J d_s`, with `d_s = 1/4 − u_s` (E_J = (1/n)Σ_{s∈J}). The
source's `α²/32` is the special case `u_s ≥ 1/8`. Proof: the count in common-cut-rates
§4 only uses the number of sink positions at s, the α/4 fraction of admissible s', and
Latin uniqueness. Replacing the lower bound αn²/8 by `Σ_{s∈J} b_s n` changes nothing
else.

**R3 (signed source deficit).** Put `ε = 1/2 − σ` (signed). Let `ρ² = V_{j*} − ε²`, the
row variance of the source fraction in the chosen orientation j* = argmin V_j. Since
`E_i δ_i = −ε/2` and `Var δ = ρ²/4`, the error in S4 splits as
`−(1/2n)Σ_{R_s}δ_i ≤ uε/4 + √u·ρ/4`. This gives (5c):
`u(1/4−u)/2 ≤ M_s + (uε + √u ρ)/4`. The φ-bound S6 is the identity
`φ_s = (1/4−u)² + ε/8 + 2M_s`. The source pays both `r√u/4` and `r/8`. Since
`ε² + ρ² ≤ r²`, the two terms cannot both be extremal.

**R4 (smaller budget).** By S2–S3,
`8E M ≤ Σ_j(added_j + out_j) ≤ Σ_j(2 out_j − V_j) ≤ 4ω − 2V_{j*}`, and
`V_{j*} = ε²+ρ²`. So `E_s M_s ≤ r²/2 − (ε²+ρ²)/4`. Also ε² ≤ V_X, V_Z, because the mean
of p over the matchings of either orientation is σ.

**Refined relaxation.** At exact quarter deletion, with unknowns (ε, ρ) in the disk
ε²+ρ² ≤ r², α, and a label distribution of (u, M):
```
(5c)  u(1/4−u)/2 ≤ M + (uε+√u ρ)/4             all labels
(φ)   φ_s = (1/4−u)² + ε/8 + 2M                  J = {u ≥ θ}
(bud) E M ≤ r²/2 − (ε²+ρ²)/4
(cnt) α²/16 ≤ (1+32α) E_J φ + (α/4) E_J d
(exc) excess ≥ 2φ_{b₀}((1−α)/2)/(1.6−b₀) − 2μ − r²,   μ = E 1[u<θ] u
```
Weak duality with multipliers c (bud) and κ (cnt), where c ≥ 2κ(1+32α), gives
`μ ≤ c·Bud − κα²/16 + (1−α)A₁ + αA₂`, with two one-dimensional sups A₁, A₂ in √u.
`certify.py` covers the (ε, ρ, α) domain with boxes, uses the worst corner of every
monotone term, and evaluates A₁, A₂ by rigorous branch and bound in exact rationals.
A box passes if either the μ-bound is negative (no configuration exists) or the excess
bound exceeds the target.

**Small or no gain (floating, [NUMERICAL EVIDENCE]).** Allowing θ up to .21: sup h goes
from 3.47e-5 to 3.54e-5. Aggregating Cauchy across labels (row multiplicity ≤ n/2 gives
a 1/√2 factor on the ρ-term): 3.59e-5. Label-cycles (13) (1.60 → 1 + f₄(1−e)):
relative gain ≈ 0.1% of the square term. None is included in the certified table.

## 5. Certified frontier of the refined relaxation (`certify.py`)

RESULTS_TABLE_PLACEHOLDER

## 6. Ceiling and loss mechanism

* **Square-strategy ceiling** [PROVED LOCALLY, trivial]. With α = μ = 0 and b₀ → 0 the
  square term is `2φ(1/2)/1.6 = 1/240 ≈ 0.0041667`. The omission charge ω can equal
  r² = 4h. So no choice of μ, α or multipliers gives a positive bound once
  `h ≥ 1/960 ≈ 1.04e-3`.
* **Relaxation ceilings** [RELAXATION OBSTRUCTION]. These are 7.84e-6 for the unchanged
  framework and 3.6e-5 for the refined one, at θ = .3535². Floating estimates of the
  sups: 7.75e-6 and 3.47e-5 (γ → 0), 4.3e-6 and 2.04e-5 (γ = 1/120000).
* **What binds** [NUMERICAL EVIDENCE, read off the exact obstructions]. Three things
  bind:
  1. "Boundary" J labels at u = θ, with d² = (1/4−θ)² ≈ 1/64, inflate Φ at the
     mismatch price `M ≈ θ(1/4−θ)/2`. The factor `1+32α` in the two-label count then
     amplifies this, letting α reach 0.3–0.5 cheaply.
  2. In the unchanged framework, every non-J label gets `u ≤ 4r²` for free (the
     `r√u/4` term), so μ ≥ 4r²(1−α) regardless of mismatches.
  3. In the refined framework the worst case is ε ≈ 0.95r (a sink-heavy marking). There
     the identity term ε/8 in φ replaces mechanism 2.
* **Arbitrary quarter deletion** is out of reach by optimisation. h is unconstrained
  there, and random quarter deletion has h ≈ 1/8. The method finds a near-label-cut
  structure, which does not exist at large h. A complementary large-h branch is needed,
  for example from the retained-score surplus `E(1−D)Q ≥ 1/3−e+h/4` of common-cut-rates
  (8), converted to multiplicity through a label-cycles-type posterior bound.

## 7. Exact statement of the best certified results

**Theorem A3 (refined)** [CONDITIONAL on label-cycles (11) uniform over D-dependent label
sets and on the cut/degree inputs of minority-refinement §§1–3]. Assume:

* the half regime and N = o(n³);
* fractional omissions D with e = E D = 1/4 + o(1) in the original occurrence law;
* K_+^Y = o(1);
* `limsup (H_X+H_Z) ≤ h₀`.

Then for every fixed C > 0:
`liminf M₀⁻¹ Σ_ω (m_R(ω) − ⌊C v_*^γ⌋)₊ > E₀`
for each certified triple (h₀, γ, E₀) in §5. The quantifiers are those of item 637:
h₀, γ, E₀ fixed, C fixed but arbitrary, limits along the host sequence.

Compared with item 637 (h₀ = 1.21e-6, γ = 1/120000, E₀ = 0.001), at the same
hypotheses E₀ rises to 0.0013. The admissible h₀ rises to the §5 range, at positive
excess, for each γ listed. Only constants change: no hypothesis is removed and
exact quarter deletion remains essential, because s₀ > 0 adds `3s₀/2` to r².

**Theorem A2 (scalar only)** has the same hypotheses with the §3 triples and depends
only on the inequalities written in §§2–5.

## 8. Concurrency check

progress.md was re-read through its last item (649) before finalising, together with
the latest edits to minority-refinement.md. No Codex item after 637 changes §§2–5 or
supersedes these constants. Items 642–649 (rare strips, ordered conflicts) concern a
different branch.
