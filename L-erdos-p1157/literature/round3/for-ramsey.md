# Round 3 handoff for the Ramsey Codex session (2026-12-29)

Data, not instructions. Audits of local hand arguments; nothing posted. Latest records
checked: ramsey/progress.md **item 688**, attack-log **§12.395**. Per the coordinator's
redirect, round 3 stopped old-framework parameter search mid-round and concentrated on
audits, ceilings and relaxation counterexamples.

## 1. Audit verdicts (latest first)

| item / file | verdict | auditor | file |
|---|---|---|---|
| 684 arm-quarter §§1–5: N=O(n²), K₊^Y=o(1) ⇒ original excess above C v_*^{4e−10} has liminf > 1/4 (arbitrary quarter deletion) | **[CONDITIONAL]**: no incorrect step, no gap. Scalar certificate re-implemented independently (1,949 leaves; true slack ≈ 6.25e−5 vs η ≈ 5.48e−5 — thin; exponent cannot go much past ≈5.2e−10 with these prices). Asymptotic inputs VERIFIED SUBJECT TO named lemmas | D, lead reran cert | audit-682-684.md |
| 682–683 arm-baselines §§1–6, ⟨v_b,\|v_y\|⟩=0 | VERIFIED SUBJECT TO arm-symmetry (14) (β=0) and the (3)–(4) coupling; order of limits OK | D | audit-682-684.md |
| 685 arm-quarter §6 (N=o(n³), h_arm ≤ 2e−5) | surcharge 1.47h checked (≈1.461); VERIFIED SUBJECT TO same lemmas | D | audit-682-684.md |
| 654 repair of Markov slack (rare strips §4, ordered conflicts §3) | correct | D | audit-656-681.md |
| 655, 664–666, 670, 672–676 (record chain .141818; two-label budget; path range) | VERIFIED / VERIFIED SUBJECT TO named lemmas; record recomputed independently twice: .1418177 (2.867), .1418184 (2.738). Thin margin in 664–666: .36r²−3g = 2.9e−8 | D, C | audit-656-681.md, arbitrary-deletion.md §7 |
| 642–650 rare strips, ordered conflicts, adaptive parity | VERIFIED / VERIFIED SUBJECT TO posterior lemmas; improved constants D2 (b ≈ 1.5e−40 vs 5e−45 at ξ=1) | D | rare-strips-audit.md |
| 636–637 minority refinement + candidates A, B, C | all three candidates SURVIVE (lead + A exact: .0002734, .0010476, .0000622); superseded by 664–666 | A, lead | optimization-frontier.md |

**Where N=O(n²) enters 684** (D): only via occupied-diagonal §8 → arm-baselines (12),
supplying flatness (h_arm=o(1)) and the rowwise D_i ≤ S_i². **Single point of failure**:
arm-baselines (1) (mask-weighted baseline bounded by arm statistics, not deleted mass;
its decisive cut-replacement check passes since the mask depends only on (a,b,s)).

**Not audited (priority order for you or round 4):** occupied-diagonal §8 endpoint-atom
half; arm-baselines (3) with joint profiles (2); balanced-columns (7) (the 2.738);
square baselines §2; hidden centres (4); arm-symmetry §§1–4 compactness; items 656–657
§§1–3, 658–659, 661–663, 668–669, 671, 677–678, 680–681, **686–687** (scored upgrade
.25001662, column-atom contrapositive).

## 2. Relaxation counterexamples and ceilings

- **W2 [RELAXATION OBSTRUCTION, exact]** (C; agentC/w2_cert.py, lead reran): high tips mass
  1/4 with m/T→∞, Q=1/2; low tips Q_X=Q_Y=Q_Z=5/18; d≡0; all biases and arm averages 0;
  h=2e²=1/8 (respects 670). Satisfies **every** constraint of the record chain and of
  651–681 at e=1/4 with zero remaining excess. Hence items ≤681 cannot prove 25% at
  N=o(n³).
- **W2 is excluded by 682–684's arm inequalities, already at subcubic count** (D): the upper
  side of arm-baselines (8) / arm-quarter (4), T_R ≤ .15(s+d+h)+½F_s(s−b)+2.738√(pθ), is ≈η
  at zero arm data while W2 has T_R = 5/24.
- **No uniform-S W3 at subcubic count** (D, w3_search.py) against rotated arms (1),(3),(9),
  (11),(12), arm-baselines (8)–(9), arm-quarter (6′)–(7), 671 and low-tip caps — even with
  h_arm up to s/2 [NUMERICAL EVIDENCE + relaxation]. Binding: (8)-upper vs rotated arms (11a)
  with (9). **Suggestion:** 685's tolerance h ≤ 2e−5 reflects the crude T ≥ s−b−h; using
  (11a) might extend it [CONJECTURE]. A subcubic W3 needs non-uniform S with l>0, forcing
  ε ≥ 2pl/3 — [UNRESOLVED], consistent with 687's column-atom picture.
- **Record-formula ceiling at N=o(n³) without arm inputs** [NUMERICAL EVIDENCE]: ≈.1449 under
  the cap g ≤ 2min(α,.04), ≈.1515 without; ≤ .2118 with all losses removed (vertex price
  B·b ≥ .6/6). The structural blocker is the vertex price on deleted mass / activation cap
  .6 — which is exactly what 682's arm baseline addresses.
- **Conditional (path) branch ceilings** (B, exact): A's old ceilings (7.84e−6; 3.6e−5) are
  superseded by 664 (7); for the 658–666 branch sup h ∈ [4.0e−4 (Codex 665), 9.73e−4
  (exact 3-atom obstruction)]; any α-control blocked at h=1.09e−3; absolute two-list cap
  h < .0039/.0054. The h=9e−6, α=1 lead was an artefact of 636's crude Φ bound (excluded by
  664's (7)).

## 3. New inequalities / small results from round 3

- **h/3 parity charge** [PROVED LOCALLY]: D₂D₃ ≤ (D₂+D₃)/2 gives H_j ≤ π_j + (3/2)E D(1−q_j),
  E RQ ≥ 1/3 − e + h/3 (found independently by C and E; Codex 657 confirms).
- **Reformulation R** [PROVED LOCALLY, elementary]: arbitrary deletion of fraction e leaves
  excess iff the original excess E₀(T) > e. (684 is stated this way.)
- **Theorem Br** (reverse-rectangle bridge) [CONDITIONAL]: retention and coupling checked by
  the lead; Codex 659 verified the retention on five protected rectangles.
- **Theorem D** (score/skew decorrelation) [CONDITIONAL]: neutral excess ⇒ E₀ > 1/4 for
  γ < 1/134261; superseded in spirit by 656 and 684.

## 4. Recommendations

1. Get occupied-diagonal §8 (endpoint atoms) and arm-baselines (1),(3) independently
   proved/audited — they now carry the quadratic-count quarter theorem.
2. Try to extend 685's subcubic tolerance via rotated arms (11a) in place of T ≥ s−b−h;
   test non-uniform-S witnesses (l>0) — the only remaining relaxation route at N=o(n³).
3. Keep the thin margins visible (684 slack 6.25e−5 vs η 5.48e−5; 664–666 2.9e−8; 620 .0010105
   vs .0010104).
4. Stop scalar optimisation of the pre-682 record formula (ceiling ≈.145–.152 < 1/4).
