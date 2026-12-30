# Agent F — audit of the centre-free score gap (Ramsey items 610, 611, 616, 618, 619, 620)

Auditor: Claude (round-2 external audit, Agent F), 2026-12-29.
Scope: `ramsey/minority-cuts.md` §§1–6, `ramsey/two-class-loss.md` §5, use of
`ramsey/active-six-cycles.md` (4)–(6). Background read: `ramsey/opposite-cuts.md`
§§1–4, 6–7, `ramsey/common-cut-rates.md` §§1–6, `centre-split.md` §§1–3.
Latest progress item checked: **621** (`ramsey/progress.md`, 1147 lines, tail
re-read before finalizing). Items 610 and 612–615 were not re-derived here.

Status words follow the round-2 protocol. All Codex material is a provisional hand
argument. The script below checks finite arithmetic only.

Script: `literature/round2/agentF/check_score_gap.py` (stdlib, exact rationals
where possible). Rerun with `python3 -I -B check_score_gap.py`: 22/22 PASS.

---

## 0. Verdict in one paragraph

I found **no invalid inference** in the new steps of 618/619 (minority-cuts §§2–4).
Each step re-derives with the stated constants, which are often conservative. The
contradiction `.47^5/84 > 2g_0 + 242 r^2` holds with ratio 1.128.
Item 619 is **VERIFIED SUBJECT TO** the named inputs I1–I7 below. None of them
was introduced in 618/619, and 616 (I1) was audited by another agent. 619 does
**not** depend on the 606 partition or on 611's rank bound. It reuses only the
*machinery* of common-cut-rates §3 (3) and §4 (6), with z replaced by r.
Item 611 is VERIFIED SUBJECT TO the partition (1) of 606, which I did not
re-audit, and to I2, I6. It is superseded by 619. Item 620 is VERIFIED SUBJECT TO
label-cycles (11) holding uniformly over label sets, which I did not audit.

What is proved (conditionally on I1–I7) is a **strict lower bound on the
retained mean of the cyclic-agreement average** q̄ after any fractional omission,
with no centre hypothesis. Passing to the actual score Q and to the second moment
needs **K_+^Y = o(1)**, i.e. vanishing of the occupied-centre count; see §4. This
is not a power bound in v_* and not a strict half-density gap.

## 1. Named inputs (not re-proved here)

| id | statement used | source | status here |
|---|---|---|---|
| I1 | `1 - E_{B,L}|d| >= βλ max(β,λ)/42 - o(1)`, uniform over label sets of density bounded below (here B,L depend on D) | active-six-cycles (4) | audited by another agent; uniformity over D-dependent sets is implicit (all errors are cut/angle errors). VERIFIED SUBJECT TO that audit |
| I2 | simultaneous X-test on τ and Z-test on reversed ρ with equal agreement bits on the negative bit g(r,u)=-1; both maps to (cycle, distinguished arc) injective; the 1/2 from the cut of g | opposite-cuts §§2, 6 | REQUIRES the opposite-cuts audit; I checked the sign bookkeeping and that the tested arcs have labels (b,s) and (s,b) |
| I3 | `8 m_bs / n = 1 + d_bs + o_{L^1}(1)` and `d_sb = -d_bs + o_{L^1}(1)` (skew/clip replacement) | two-class-loss §5, tournament-cuts §2 | consistent with the count of n³/8 occurrences (m_bs ≈ n/8). Not re-derived |
| I4 | closing-arc replacement `E_v x y^j = H_j + o(1)`; forward-cut mass on a matching ≤ σ(t−σ) ≤ t²/4; uniform endpoint marginals of arcs | common-cuts §2 | input |
| I5 | the degree test behind common-cut-rates (3), now with an L² row-deviation bound, and the two-label count (6) `α²/32 <= (1+32α)Φ` for any mark | common-cut-rates §§3–4 | I checked the sign logic of (6) (sink cells at s, r_i = l_t forces failure at s'); constants not re-derived |
| I6 | `E q_j = 1/3 + 2π_j/3`; three agreement indicators sum to `1+2I`; `H_j <= π_j + 2 E D(1-q_j)` | opposite-cuts §1, common-cut-rates §6 | I re-derived the last inequality: with I = 0, two consecutive arcs cannot both agree |
| I7 | `E RQ + B_R = E R q̄ + o(1)`, `0 <= B_R <= 64 K_+ + o(1)`, `E RQ <= (16+o(1)) sqrt(D_4 M_R)` | opposite-cuts §7, centre-split (3),(3a) | input |

## 2. Step table — minority-cuts (items 618, 619, 620)

| step | claim | status | notes |
|---|---|---|---|
| §2.a | omitted mass outside C_j (average over j) ≤ E_v m, with m = min(x, y), y = (y^X+y^Z)/2 | VERIFIED SUBJECT TO I4 | Tail in T contributes x = m. Head in S contributes y^j, which averages to y = m |
| §2.b | `e - 1/4 <= E[1_high m + 1_low(M+m-1/4)] + o(1)` | VERIFIED SUBJECT TO I4 | Split: arcs touching low cells ≤ E 1_low(x+y); high–high arcs outside the high cut ≤ E 1_high m; the high forward cut ≤ t²/4 ≤ t/4 per matching |
| §2.c | pointwise `m + ½[...] <= 8Mm` | VERIFIED | For M ≥ 1/4 it needs only M ≥ 3/16. For M < 1/4 the expression is linear in m, with value M/2−1/8 < 0 at m=0 and −8(M−1/8)² at m=M. Grid check in script |
| §2.d | (4) `E m <= s_0/2 + 4h` | VERIFIED SUBJECT TO I4 | E Mm = E xy = h/2. For e > 1/4 the bound is even better |
| §2.e | avg_j `E 1_{C_j}(1-D) <= r²`, avg_j `E|D-1_{C_j}| <= 2r²` | VERIFIED | `|C_j| <= 1/4` and `E D 1_{C_j} >= e - E D 1_{C_j^c}`, so the first is ≤ 1/4 − e + E m ≤ 1.5 s_0 + 4h |
| §2.f | squared source-fraction deviation ≤ r² for one orientation; `E_i(E_tA−1/4)² <= r²/4`; `||S|/|E|−1/2| <= r` | VERIFIED SUBJECT TO a symmetry remark | `|C_j| = 1/4 − E(p_j−1/2)²` holds only on average over j. "Exchange the parts" transposes the host, so §3's *row* test may become a *symbol* test. common-cut-rates §3 is symmetric in R_s, Z_s. It should say this explicitly |
| §2.g | mismatched end marks at a source middle cell have probability ≤ 4r², hence `E_s M_s <= r²/2` | VERIFIED | A mismatched occurrence lies in exactly one of C_X, C_Z, so it costs ≥ 1 in Σ_j E|D−1_{C_j}| ≤ 4r². Density 1/8 on (s,i,t) |
| §3 (5) | `½u_s(1/4−u_s) <= M_s + r sqrt(u_s)/4`; `φ_s <= (1/4−u_s)² + 2M_s + r/4` | VERIFIED SUBJECT TO I5 | Cauchy on the smaller row set: (1/n)Σ_{i∈R}|dev_i| ≤ sqrt(u_s)·(r/2). The H-cut gives a factor ½ |
| §3 (6) | `μ <= 30 r²` | VERIFIED | `u_s <= 16M_s + 4r sqrt(u_s)` off J. Jensen gives sqrt μ ≤ (2+√12) r, so μ ≤ 29.86 r² |
| §3 d_s | `d_s <= 16M_s + 2r`, `d_s² <= (2+32r)M_s + 4r²` | VERIFIED | Uses u_s ≥ 1/8, sqrt(u_s) ≤ 1/2, d_s ≤ 1/8 |
| §3 (7) | Φ bound; `α <= 20r` for r ≤ 1/1000 | VERIFIED SUBJECT TO I5 (6) | Exact: α(1−363.3r) ≤ 11.35r, so α ≤ 17.83r at r = 10⁻³ (script) |
| §3 (3) | label cut within `2r² + 4μ + α <= 20r + 122r²` | VERIFIED | Not used by 619. Used by §5 |
| §4 identities | `g_0 = s_0 + u + π/3`, `h <= π + 4u`, `r² <= 16 g_0` | VERIFIED SUBJECT TO I6 | No case split is needed: g_0 ≤ 1/16 000 000 already forces r ≤ 10⁻³ |
| §4 densities | `β, λ >= 1/2 − r − α − 2μ >= .47` | VERIFIED | `|S|/|E| = 2E_s a_s ≤ β + 2μ + α` (with a_s+b_s = 1/2). Symmetric for λ. Numerically ≥ .4789 |
| §4 (8) | `βλδ/2 <= E1_P(1−q̄) + E1_{P^-} q̄` with P = B×L on nonmixed majorities only | VERIFIED SUBJECT TO I2, I3 | `Σ_{B×L} m_bs m_sb = βλδ n⁴/64`. Half are activated. Cycle count is n⁴/64 = M_0·(n/8), which converts to occurrence-law expectations. No partition is needed. The transposed host keeps the labels (b,s) |
| §4 charge | RHS ≤ `2u + 2r² + π/2 + 8μ` | VERIFIED SUBJECT TO I6 | Each q_j is paired with its own C_j. The P∖C_j and P^-∖C_j^- losses are minority endpoints at nonmixed labels. Rotation gives `E1_{C_j^-}q_j <= E1_{C_j}(1−q_j) + π_j`, using the full cell cut, so the third label is arbitrary. Then `E1_{C_j}(1−q_j) <= u_j + E1_{C_j}(1−D)`. Conservative in two places: the endpoint losses total ≤ 2μ per term, not 4μ, and the rotation term is ≤ π_j/3 |
| §4 LHS | `>= β²λ² max(β,λ)/84 >= .47^5/84` | VERIFIED SUBJECT TO I1 | δ = E(1−d²) ≥ 1−E|d|. The constraint β+λ ≥ .98 would even give .49^5/84 |
| §4 contradiction | `.47^5/84 = 2.7303e−4 > 2/16e6 + 242e−6 = 2.4213e−4` | VERIFIED (arithmetic) | As written, the argument closes for every g_0 < 1/14 188 928 |
| (2) | `liminf sqrt(D_4 M_R) >= 1/192 + 1/256 000 000` | VERIFIED SUBJECT TO I7 | (1/12)/16 = 1/192 and η/16 = 1/256e6. **Requires** K_+^Y = o(1) and e ≤ 1/4 + o(1). For e > 1/4 one subtracts (e−1/4)_+ |
| §5 | conditional power bound with 20r + 122r² | VERIFIED SUBJECT TO label-cycles (11) and common-cut-rates §5 | not re-derived |
| §6 (620) | `E D 1_{P_2} <= 121 r²`; (9) > 1/1000 | VERIFIED SUBJECT TO label-cycles (11) uniform over (D-dependent) label sets | Arithmetic: .0010105 > .0010104, very tight. t²(Δ−b_0)_+ is monotone and convex on the grid. Jensen plus β+λ ≥ .98 gives 2f(.49) |

**First gap:** none found in 618/619. The weakest presentational point is §2.f
("exchange the parts if necessary"), which is not stated symmetrically in §3. It is
a fix of wording, not of mathematics.

## 3. Item 611 (two-class-loss §5)

| step | status | notes |
|---|---|---|
| z ≤ sqrt(g_0 + 2 sqrt g_0) ≤ 2w, w = g_0^{1/4} | VERIFIED SUBJECT TO I6 | s_0 ≤ g_0 and h ≤ 4g_0. **The exponent 1/4 comes from the sqrt(h) inside z in 606.** z ≤ 1.415 w |
| 606 partition applies (z ≤ 10⁻⁴), balance error ≤ 10⁻³, τ ≤ 2z²+48z ≤ 49z ≤ 98w | VERIFIED SUBJECT TO common-cut-rates (1) | 606 itself was not audited here |
| `βλδ/2 <= 2u + 2τ + π/2 <= 2(g_0+τ)` | VERIFIED SUBJECT TO I2, I6 | the label cut is a cell cut, so rotation applies |
| `δ <= 17·99w`, `a <= 26·17·99 w = 43758 w < 50000 w` | VERIFIED (arithmetic) | 4/(βλ) ≤ 16.00006 |
| (6) `g_0 >= (a/50000)^4` | VERIFIED SUBJECT TO two-class-loss (2) | **Superseded**: 619 needs neither the 606 partition nor the ranks |

active-six-cycles §5 (`570000^{-4}`): the arithmetic was rechecked. It is superseded by 619.

## 4. What is and is not proved (conditional on I1–I7)

* g_0 := lim [E(1−D) q̄ + (e−1/4)_+] − 1/12 along any convergent subsequence, with
  q̄ = (q_X+q_Z)/2 the **cyclic designated-agreement** average, not the score Q.
* **Proved:** g_0 ≥ 1/16 000 000 for every fractional omission D, in the half
  regime with **N = o(n³)**. The bound holds **in mean** over the original occurrence law, not
  on every pair. It uses **neither centre count** (K_+ or K_−).
* **Score version:** E RQ ≥ 1/12 + 1/16e6 − B_R − o(1) with B_R ≤ 64K_+. So an
  unconditional retained-score gap needs **K_+^Y = o(1)**. That means a vanishing
  **occupied**-centre count, which is the hard branch; centre-split (1) handles
  K_+ bounded below. Nothing here bounds the missing-centre count K_−.
* **Second moment:** √(D_4 M_R) ≥ 1/192 + 1/256e6 under K_+^Y = o(1) and e ≤ 1/4.
  This sits on the 1/D_4 scale. It gives **no** polynomial multiplicity in v_*, no
  strict half-density gap, and no positivity of both centre signs. Progress items
  611/621 agree that these remain open.
* §§5–6 (620) give a power-type multiplicity statement only under limsup r ≤ 10⁻³,
  i.e. small adjacent omission product h (at an exact quarter: h ≤ 1/4 000 000).

## 5. Recommendations for the Ramsey Codex session

1. Treat 619 as the current short chain. Record its exact dependency set:
   minority-cuts §§2–4 + 616 (4) + opposite-cuts §§2, 6–7 + common-cut-rates §3 (3)
   and §4 (6). Do not cite 606's partition or 611/612 ranks for it.
2. Promote I3 to a stated lemma: `8m_bs/n = 1 + d_bs`, the skew relation, and the
   o(1) being uniform over all label subsets. Note that 616 (4) is applied to
   D-dependent sets B, L.
3. Rewrite §2's "exchange the parts if necessary" so that §3 is run in whichever
   orientation the squared-deviation bound holds. Alternatively, prove the bound for
   both orientations with r² replaced by 2r².
4. Optional constant polishing, low value: the endpoint losses (2μ, not 4μ), the
   rotation (π_j/3), and the density bound (.49^5 using β+λ ≥ .98) together give
   roughly g_0 ≥ 1/7·10⁶. The real bottleneck is μ ≤ 30r² with r² ≤ 16g_0.
5. State (2) with both hypotheses visible: K_+^Y = o(1) and e ≤ 1/4 + o(1). Keep
   the wording "retained cyclic-agreement mean" for (1).
6. The open targets are unchanged: the unrestricted power branch (large h), K_−
   positivity at general subcubic count, and the strict half gap. The 616 moving-strip
   obstruction in 621 is a limitation of one technique, as stated there.
