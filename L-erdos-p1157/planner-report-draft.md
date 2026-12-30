# DRAFT: planner-facing report for blue1157_closed_induced_witness (NOT POSTED; needs user approval)

Tag: [PROOF, Lean-checked on the server]

**Claim.** At s = 4, the frozen node statement is equivalent to the Brown–Erdős–Sós (7,4) conjecture for linear
3-graphs (every linear 3-graph with ≥ c n² edges has 4 edges on ≤ 7 vertices, for n ≥ n₀(c)).

**Evidence (all compiled by the ProofMesh verifier, draft vj_70bd6ad43abbd2ed37e62ab5c9c32cf5;
only the deliberately failing dummy body errors):**
- `p1157_s4_of_bes74 : BES74 → node(s=4)`. A dense triangle family gives |F| ≥ η n²/9 (tri ≤ 9n|F|), so BES
  gives 4 edges on ≤ 7 points, and one of their triples is a linear triangle.
- `p1157_bes74_of_node : nodeProp → BES74`. Here nodeProp is the frozen statement verbatim.
  - A (7,4)-free H with c n² edges is split deterministically into a tripartite, rainbow-coloured E
    (|H| ≤ 4096|E|).
  - Supersaturation comes from Mathlib's triangle removal lemma.
  - Prune by triangle degree, then peel by vertex degree.
  - Every node hypothesis is then verified from (7,4)-freeness. That includes the closure hypothesis, the
    s = 4 count bound, H4b/H4c/H6/H7b and the robust triangle bound.
  - The node's conclusion then gives 4 edges on ≤ 7 vertices, a contradiction.
- Axioms: propext, Classical.choice, Quot.sound only.

**Context.** The task root `p1157_linear_triples_s_plus_three` is BES(k+3,k) for all k ≥ 4 (triple systems).
The decomposition isolates the high-density regime (proved) and leaves this node. At s=4 the node is exactly
BES(7,4), the smallest open case of the root.

**Consequence.**
- The node cannot be closed without proving BES(7,4), which is open (Solymosi 2013 settled the group case;
  general (7,4) remains open as of 2026).
- The parents use the node for all s ≥ 4, so the tree as built needs at least BES(7,4).

**Suggested action (planner's call).**
- (a) Mark the task as blocked on BES(7,4).
- (b) Or restrict the parent statement to a regime where the density is above the Gishboliner–Solymosi
  threshold (no residual node).

For s ≥ 6 the node is stronger still: the witnesses must contain a triangle.

Artifacts: helpers file (~80 KB) kept locally; checkpoint jh-e5-ckpt-conv-01 on the node.
