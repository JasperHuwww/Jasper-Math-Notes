# Handover: external methods team (literature/), end of round 1, 2026-12-29

## State
- One intensive round is complete. Five parallel agents ran:
  - A: coding theory;
  - B: additive combinatorics;
  - C: information theory;
  - D: optimization;
  - E: frontier search and audit.
- No agents are running. Nothing was posted or claimed on ProofMesh, nothing was installed, and no Codex file was
  modified.
- Read up to: attack-log §12.298 and ramsey/progress.md item 456.

## Read in this order
1. [for-p1157.md](for-p1157.md) and [for-ramsey.md](for-ramsey.md): the actionable handoffs. Each is self-contained.
2. [negative-results.md](negative-results.md): dead routes R1–R6 and P1–P7.
3. [lead-verification.md](lead-verification.md): the lead's checks, Γ strengthening V1(a)–(e).
4. [FRONTIER.md](FRONTIER.md): the objectives A–E table and the entries added during the round.
5. Agent folders, each with a `summary.md` holding ranked directions and insertion points:
   - `coding-theory/` (gamma-strengthening, extractions, experiments/);
   - `additive-combinatorics/` (extractions E1–E10, abelian-labelling-audit);
   - `information-theory/` (accounting-diagnosis, candidate-inequalities, extractions);
   - `optimization/` (lp-model, marked-probes-calibration, extractions);
   - `adversarial-audit/` (frontier-2023-2026, audit-12-286-296, counterexamples, scripts/).

   Scripts are in `experiments/`. Use stdlib python and run with `python3 -I`.

## Round-1 headline results
- **Ramsey, quarter deletion.** The current mean-score / activation framework provably cannot reach $\delta=1/4$.
  - It needs $c<1/9$.
  - The ±3/5 column law forces $\kappa\ge3/5$, so the cap is $\delta<5/24$.
  - Item 454 already sits at $\kappa=.60$.
  - The only open doors are listed in for-ramsey §1(c).
  - The exact duality criterion is $C_T$ (CE-1).
- **p1157.**
  - The Γ strengthening is proved locally in §12.297; the counting step was checked here. It cannot come from moments
    or table-only data.
  - **The octahedron dichotomy with Gowers–Long Theorem 1.9 is the main new external lever.** The "approximate abelian
    labelling theorem" is a local result (ramsey/metric.tex) and was audited OK at sketch level.
  - $\tau_B/n$ is a Latin-square commuting probability ($\tau_B=k(G)$ in group tables).
- **Literature frontier.** No published strict half-density gap, and no Ω(n³) (7,4) result at fixed density, was found
  for general hosts. Abelian group tables have Ω(n³) by hypergraph removal.

## Resume here (round 2 plan)
1. **Re-read the frontier first.** grep `^###` in attack-log.md for entries after §12.298, and progress.md for items
   after 456. Update FRONTIER.md and drop any recommendation the sessions have already acted on.
2. **p1157, cheap and high value.** Check whether the weight in word-repetitions (1) at $m=4$ totals $\Omega(n^4)$
   (octahedron-rich). If yes, extract GL Theorem 1.9 and Lemma 2.6 / Theorem 2.2 fully from arXiv:1904.08732 and draft
   a "metric Solymosi" attempt. If no, characterise the octahedron-poor branch via prism-overlap (6) and determine
   whether its UI hypothesis can be removed.
3. **Ramsey.** Look for literature on **upper tails** of conditional scores or "local count" variables. One candidate is
   upper-tail large deviations for subgraph counts in random-like structures (Chatterjee–Dembo, Harel–Mousset–Samotij).
   Target: $\mathrm{CVaR}^\uparrow_{1/4}(Q)<.15$. Separately, try to construct a cross-probe constraint that the ±3/5
   law violates. Extend `experiments/column_lp.py` with a two-column coupled variable.
4. **Audits left undone:**
   - word-repetitions, local-completion and profile-shifts, the inputs of block-diagonal (5) and (10);
   - the local STS $(k+3,k)$ two-colour theorem in ramsey/paper.tex, which goes beyond the literature found;
   - the exact identity and $1/n^3$ atom bound in fourth-lists.md.
5. **Agent A follow-ups.** Compute $c(t)$ vs $n\tau_B$ on random Latin squares, and the level-2 Kikuchi eigencount vs
   $\tau_B$ (coding-theory/summary.md "Resuming").

## Conventions
- Write only in `literature/`. Tag every claim.
- Reports to the user are in Chinese; the mathematics is in English.
- Agents' write-scopes are one subfolder each. Coding theory put its scripts in `coding-theory/experiments/`.
