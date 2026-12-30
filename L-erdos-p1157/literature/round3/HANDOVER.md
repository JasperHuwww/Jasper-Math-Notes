# Round 3 handover (end of 2026-12-29)

External optimisation / limitation / audit round for the Ramsey quarter-deletion problem
(BES(7,4) companion). No ProofMesh operation, posting, git, installation or Codex-file
edit. Records checked: ramsey/progress.md **item 688**, attack-log **§12.395**.

Mid-round redirect (coordinator, via user): stop old-framework parameter search and full
Pareto tables; keep the ceiling study; audit Ramsey 656–676+; test whether the 25%
relaxation counterexample survives all new constraints. Agents A and B hit a usage limit;
A had already written its deliverable; B was resumed and finished.

## Answers to the six questions

1. **Surviving candidates.** A (h≤3.0625e−6, γ=1/120000, >.00027), B (4e−6, 1e−6, >.001),
   C (6.25e−6, 1/4e7, >.00006) all survive (exact: .0002734, .0010476, .0000622; lead and
   Agent A independently) [PROVED LOCALLY relative to item-637 inputs]. All are superseded
   by Codex 664–666 (path-conditional h up to 4.0e−4).
2. **Strongest certified parameter set.** Headline: Codex **684** — N=O(n²), K₊^Y=o(1), half
   regime ⇒ original excess above C v_*^{4·10⁻¹⁰} has liminf > 1/4, hence arbitrary quarter
   deletion; scalar certificate independently re-implemented (slack ≈6.25e−5 vs η≈5.48e−5)
   [CONDITIONAL on occupied-diagonal §8 endpoint atoms, arm-baselines (1),(3), balanced-
   columns (7), arm-symmetry (14)]. At N=o(n³): arbitrary deletion **.141818** at γ=1e−10
   (recomputed independently twice) [CONDITIONAL], and 685 (quarter if h_arm ≤ 2e−5).
3. **Ceiling of the current method.** Pre-arm record formula: ≈.1449 (≈.1515 uncapped,
   ≤.2118 loss-free) [NUMERICAL EVIDENCE / RELAXATION]. Conditional two-list branch: sup h ∈
   [4.0e−4, 9.73e−4], absolute cap h < .0039–.0054 [RELAXATION OBSTRUCTION, exact]. With
   arm inequalities (682–685): no uniform-S obstruction at subcubic count found; the only
   open relaxation route needs non-uniform arm averages (l>0).
4. **Optimisation alone?** No for the pre-682 framework: witness W2 (exact) satisfies every
   constraint of items ≤681 at e=1/4 with zero excess [RELAXATION OBSTRUCTION]. 25% required a
   new structural inequality — arm-baselines' bound of the masked baseline by arm statistics
   (682), which excludes W2 already at subcubic count.
5. **Highest-value new inequality.** Now: an independent proof of occupied-diagonal §8's
   endpoint-atom half (or any subcubic substitute giving h_arm small), which would extend 684
   from N=O(n²) toward N=o(n³). Secondary: replace T ≥ s−b−h by rotated arms (11a) in 685.
   For the old path branch: an omission charge counting only outside-cut omissions landing on
   the protected list (B).
6. **Next steps.** Ramsey: audit/prove the named lemmas of 684; extend 685; test non-uniform-S
   witnesses; audit 686–687. p1157: self-contained occupied-diagonal §8 (endpoint atoms).

## Result classes (round 3)
- [PROVED LOCALLY] h/3 parity charge (C, E; Codex 657); Reformulation R; candidate arithmetic.
- [CONDITIONAL] 684, 685, record .141818, Theorem Br (retention + coupling lead-checked),
  Theorem D, deficit branch (C), D2 stability constants.
- [RELAXATION OBSTRUCTION] W1 (killed by 670), W2 (killed by 682), B's 3-atom obstructions
  (h=9.73e−4, 1.09e−3), A's obstructions (superseded by 664), label-cycle exponent ρ⁴ ceiling
  of its relaxation (E), large-h branch not derivable from six-cycles/rare strips (E).
- [NUMERICAL EVIDENCE] record-formula ceilings .1449/.1515; no uniform-S W3.
- [CONJECTURE] (11a) extends 685; letter-averaged conflict walk bound (D).
- [COUNTEREXAMPLE] none. [UNRESOLVED] non-uniform-S subcubic witness; unaudited lemmas above.

## Files
optimization-frontier.md (A) · framework-limitations.md (B) · arbitrary-deletion.md (C, §7
= W2 follow-up) · rare-strips-audit.md, audit-656-681.md, audit-682-684.md (D) ·
structural-bridges.md (E) · for-ramsey.md · for-p1157.md · experiments/lead_check_candidates.py ·
agentX/ scripts (python3 stdlib; run agentB with -I -B; agentD/experiments/*.py; agentC/
cert.py, w2_cert.py; agentA/certify.py candidates).

## Resume here (round 4)
1. Re-read progress after item 688 and attack-log after §12.395.
2. Audit, in order: occupied-diagonal §8 endpoint atoms; arm-baselines (3) + joint profiles
   (2); balanced-columns (7); arm-quarter §§7–8 (items 686–687); arm-symmetry §§1–4.
3. Non-uniform-S (l>0) witness search against 680–685 at N=o(n³) (agentD/experiments/
   w3_search.py is the starting point).
4. Do NOT redo: pre-682 scalar optimisation, A's Pareto tables, rectangle parity, W1/W2.
