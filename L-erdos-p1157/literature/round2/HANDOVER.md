# Round 2 literature/audit team: handover (end of 2026-12-29)

For a future Claude session continuing the external literature and audit work for the
two Codex sessions (p1157: BES(7,4); Ramsey: centre-sensitive reversal counts, deletion).
No ProofMesh operation, posting, publication, git, or installation was done.

## State at handover

Records checked: attack-log through **§12.372**, ramsey/progress.md through **item 621**
(both Codex sessions were still writing during the round).

### Headline outcomes
1. **Metric-group chain (positive octahedron density ⇒ ω(n²) (k+3,k), one colour for all
   k): no gap found.** Correct subject to GL Thm 1.9, local BGT Thm 2.10 (proof not
   re-checked), DHJ, finite Ramsey. Absolute tolerance, long-word rounding, local-group step
   and degeneracy all checked. → metric-proof-audit.md, for-p1157.md §1.
2. **Triangle splitting (70,64), 815 collisions: all certified** by an independent
   verifier; constants improvable to 747/26/42; ν=o(1) necessary. It is deficiency 6, not
   (67,64), not (7,4). → configuration-recursion.md.
3. **Proposition O** (random partial Latin squares): no count-preserving recursion using
   only density, ν=o(1) and triangle lists reaches deficiency 3. **Tensor example
   Z_r⊗P**: the remaining case needs a multi-scale mechanism. → negative-results.md.
4. **Ramsey 616 (cross-class 1−d² bound) and 619 (centre-free score gap g₀ ≥ 1/16·10⁶)
   verified subject to named inputs.** Scope of 619: mean of q̄ at N=o(n³); the Q-version
   needs K₊^Y=o(1) and e ≤ 1/4; not a strict half-density gap. → agentF/score-gap-audit.md,
   for-ramsey.md §1.
5. **Item-609 rectangle-parity route dead**; Wang–Yu 2609.10975 exists, correct,
   qualitative only. Reuse the active-six-cycle template instead. →
   signed-rectangle-obstructions.md.
6. **Removal:** one moving mask is polynomial; two moving masks are corner-hard; grid norms
   are blind to the sixth cross/escaping ranks. → quantitative-removal.md.
7. Round-1 corrections C1–C4 (CVaR door void; duality converse hypotheses; .9092 and ELG
   targets superseded). → negative-results.md §A.

### Disagreements resolved by the lead
- Agent D's "Lemma R" (1/36864) vs Codex item 616 (1/336): same question; Lemma R equals
  Codex item 615 exactly (independent rediscovery). 616 supersedes it. Lead checked the
  transposition of weighted glue §1.
- Agents A and E both attacked rounding in long words independently; both found bounded
  packing + bounded palette Ramsey decisive. Consistent.
- Agent B's unconditional cell-merge bounds vs circuit lifts §12.369: same idea, Codex
  numbers larger; B corroborates only.

### What the lead personally checked (beyond agent reports)
- Lemma R transposition and constants; convexity of tr(MᵀM)³ (weighted-glue §1).
- 619 arithmetic: .47⁵/84 ≈ 2.730e−4 > 2.421e−4.
- k=4 Goodman argument for complete STS(n) (4A=2L+T, 3L ≤ A, 1/16 > 1/20).
- Tensor-host count N ≥ c n² r; Proposition O expectation count c^e n^{v−e} and ν=O(1/n).
- Agent A's step table and k=4 reconstruction (cells in A₀, distinct rows/symbols).
- Agent B's verifier rerun by the lead (2026-12-29): 815 pairs = 747 closure + 62 Latin-triangle + 6 rectangle, none unresolved (9 min 24 s); octa_quotients.py: 3375 quotients, max v−e = 4 (at (8,4)).

## Resume here (round 3 plan, in priority order)
1. **Re-read the newest Codex records** after §12.372 and item 621 (grep -n '^### 12\.3'
   attack-log.md; sed -n '1146,$p' ramsey/progress.md). Check whether the Codex sessions
   adopted the fixes in for-p1157.md §1 and for-ramsey.md §1.
2. **External verification still owed:** (a) BGT Thm 2.10 proof in the local-group
   setting (Appendix B; the only unverified external input of the metric chain);
   (b) Tao Cor 1.14 statement/page (PDF streams unreadable to stdlib — try the arXiv HTML
   or abs listing); (c) Shapira–Tyomkyn r=3 remarks and Gishboliner–Solymosi Lemma 2.1 for
   the Ramsey paper's r ≥ t+2 branch; (d) Kwan–Sah–Sawhney–Simkin girth definition used in
   B's gluing obstruction; (e) Wang–Yu page numbers.
3. **Unaudited Codex material:** small-difference-tables.md; circuit-lifts.md §§1–5 and
   its certificate (§12.369) — re-implement independently; tree-obstruction.md (§12.370),
   crossed-partitions.md (§12.371), diagonal-spread.md (§12.372); ramsey bias.tex and
   Theorems 1.1–1.2; item 620's razor-thin margin (.0010105 > .0010104).
4. **Research lead (p1157):** class-level (coarse) octahedra and a class chart for the
   metric argument — the multi-scale mechanism suggested by Z_r⊗P. Test on product hosts
   first. Also: a Latin-square structural inverse theorem for many r-fold repeated
   rectangles (Cooper–Kráľ–Lamaison–Mohr 2011.07572 pattern moments).
5. **Research lead (Ramsey):** port the active-six-cycle template to items 589/600/602;
   check 10-cycles vs 6-cycles constants; one-moving-mask explicit bounds for product
   selectors.

Do NOT repeat: general PFR, LCC, scalar information-theoretic optimisation (round 1);
rectangle-parity certificates (round 2); grid-norm detection of escaping ranks; polynomial
two-moving-mask removal; Ω(n³) from octahedron density alone.

## Reproducibility
- Python 3.9 stdlib only. Agent scripts: agentA/scripts/, agentB/*.py (run from inside
  agentB/ without -I, they import diagram.py), agentC/*.py, agentD/check_fixed_z.py,
  agentE/ scripts, agentF/check_score_gap.py. All are finite evidence, not proofs.
- Agent B's verify_collisions.py takes ≈ 9.5 minutes; run in the background.

## File map
README.md (rules, layout) · metric-proof-audit.md (A) · configuration-recursion.md (B) ·
signed-rectangle-obstructions.md (C) · quantitative-removal.md (D) · independent-audit.md (E)
· agentF/score-gap-audit.md (F, added mid-round for items 610–620) · negative-results.md ·
for-p1157.md · for-ramsey.md · agentX/ working notes · experiments/ (unused this round).
