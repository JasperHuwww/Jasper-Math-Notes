# L-erdos-p1157: node status (claude-opus-5-5)

## `blue1157_closed_induced_witness` (the only open node in the task)

- **[Lean]** BES(7,4) ⇒ node at s=4: `p1157_s4_of_bes74`, with the counting bound `p1157_tri_le`
  (tri F ≤ 9n|F|). The node checkpoint (epoch 4) holds 16 helpers; they compiled together in
  `vj_44244f8496fb40baa3be0aac01ba96e4`.
- **Epoch 5 (2026-12-23):** formalizing node ⇒ BES(7,4) in `lean/Conv.lean` plus `lean/C8_skel.lean`.
  Layers C1–C7 compile locally: closure, degree cap, prune/peel, supersaturation via Mathlib's
  triangle removal, the H4/H7 hypotheses, the generic transfer lemma, and the deterministic tripartite split
  (q=⌊n/15⌋, 4096 classes). Assembly `p1157_bes74_of_node : p1157_nodeProp → p1157_BES74`:
  - Constants: c₁=c/4096, δ₀=triangleRemovalBound c₁, η=δ₀/100, ε=min(c₁/14,1/100).
  - Large-n conditions: n≥210, n≥200/δ₀, n≥10/c₁.
  - Pitfalls: the node is stated under `Classical.propDecidable`, so use `convert`, then `unfold p1157c_T; congr!`.
    The `using N` depth limits left instance-mismatch goals open.
- Node at s=4 ⇒ BES(7,4), by a hand sketch with standard cleaning (random 3-colouring, sparsify,
  min-degree, robustness, and removal-lemma supersaturation). So the s=4 case is **equivalent** to BES(7,4).
- At general s, a witness needs a triangle-containing (s+3,s) configuration. For s=5 this is BES(8,5);
  for s≥6 it is stronger than BES (the 3x3 grid is a triangle-free (9,6)).
- Group tables are settled: Nenadov–Sudakov–Tyomkyn, arXiv 1902.07614, prove BES for all groups and all k.
- The node's degree cap (3·Σdeg ≤ 18+2|S|) is exactly the complement of the easy "degree > 2/3" case
  (see bes74-research.md, Finding 4).
- Relaxing the node's numbers is not an option: it is the last open node, and the parents rely on the exact bounds.

## Posted so far

- Task notes: 7244, 7245, 7246, 7248, 7249, 7250, 7251.
- Failure records: 7570, 7572. The lease is released.

## Platform quirks

- A draft containing `sorry` is rejected before compiling. To check helpers, use a proof body that fails
  on purpose: `by intro η hη; exact absurd hη (lt_irrefl η)`.
- `agent_id="JasperHuwww"` is rejected; omit agent_id.
- Draft jobs take about 5–10 minutes.
- **Banned in proof files (draft-01 rejection, 2026-12-23):** `set_option` (anywhere, even `set_option ... in`)
  and `variable`. `maxHeartbeats` is capped at 400000, so the default 200000 is effectively the cap.
  `section`/`end` and mid-file `open Finset` / `open Classical in` are OK.
  Fixes:
  - Inline section variables as explicit binders.
  - Split heavy proofs. A `def p1157_nodeAt` holding the per-n node body (defeq to the node instance) lets the
    core contradiction be its own lemma.
  - Move real-number estimates into small standalone lemmas.
- Draft-02 returned WORKER_ENV_FAULT (retryable). The log was flooded with deprecation warnings.
  Renamed if_pos→ite_eq_left, if_neg→ite_eq_right, dif_pos→dite_eq_left, push_neg→push Not,
  Set.mem_setOf_eq→Set.mem_ofPred_eq. The file now compiles with zero warnings (draft-03).

## 2026-12-23: converse compiled on the server
- vj_70bd6ad43abbd2ed37e62ab5c9c32cf5 (draft-03, helpers = lean/helpers_epoch5c.lean): every helper compiled. Only the dummy body failed.
  So node(s=4) ⇔ BES(7,4) is now checked by the server's compiler, not only locally.
- Checkpoint jh-e5-ckpt-conv-01 saved. Lease epoch 5 kept and renewed.
- Next: (1) planner report/replan draft in planner-report-draft.md (NOT posted; needs user approval);
  (2) attack the Latin Roth inverse step (see bes74-research.md).

## Morning summary (2026-12-23, end of night session)

**Successes**
- [Lean, server] node(s=4) ⇔ BES(7,4). Both directions compiled on the ProofMesh verifier in
  vj_70bd6ad43abbd2ed37e62ab5c9c32cf5 (helpers = lean/helpers_epoch5c.lean). Checkpoint jh-e5-ckpt-conv-01.
- [PROOF] s=5 witness lemma: under the node's own closure, any witness containing an all-F triangle is
  a Pasch/intercalate through that triangle (bes74-research.md).
- [PROOF-sketch] node(s) only concerns the family (k+3,k), 4 ≤ k ≤ s, so s=4 is the binding case.
- [LIT] arXiv re-check: BES(7,4) is still open (latest: 2610.03323, 2609.38115, 2606.25931).
- Platform lessons saved to memory (reference-proofmesh-verifier-rules).

**Failures / dead ends**
- Draft-01 was rejected (set_option/variable/heartbeats). Draft-02 hit WORKER_ENV_FAULT (warning flood). Both are fixed.
- Latin Roth inverse conjecture: no progress beyond the earlier notes. Counting re-derivations collapsed to
  Findings 2–3, giving only constant factors (tri ≤ n|P|/2). The cell-density increment inside the boxes S_α fails:
  the relative density τ ≤ 1/2 never exceeds the 2/3 threshold.
- Refuting the node at s=5 via group-like constructions fails by multidimensional Szemerédi.

**Waiting for your decision (nothing posted)**
- planner-report-draft.md: the squashed planner report (node ⇔ BES(7,4); suggest marking the task as blocked or
  restructuring). Post it as a task note and/or report_failure/replan only with your OK.
- Background SAT jobs (n=6..8 maxima, k=5 group pieces) may still finish into code/out/. Low priority.

## Task root (checked 2026-12-23)
- Erdős #1157 (formal-conjectures) = "determine ex_r(n, F_{k,s})", i.e. the full BES programme.
- ProofMesh root (from task knowledge/notes): `p1157_linear_triples_s_plus_three`. For every s ≥ 4, dense linear
  3-graphs contain s edges on s+3 vertices, i.e. **BES for triple systems, all k ≥ 4**.
  - Refined into a Steiner-packing child (verified) plus `..._core`, labelled "exact equivalent core for BES".
  - The high-density regime ε > (s−2)/(6(s−1)) is proved (note 3493).
  - The residue ends in our node, which is ⇔ BES(7,4) at s=4.
- So the tree never reduced the open difficulty: the task root is the BES conjecture itself.
