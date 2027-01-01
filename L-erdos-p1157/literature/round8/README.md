Round 8 — External literature, mathematical tools and research frontier

You are conducting one bounded external research round for two
independent mathematical research sessions working on the
Brown–Erdős–Sós (7,4) problem and Steiner Ramsey supersaturation.

The local research coordinator is responsible for independent
proof audits. Your primary responsibility is external research,
source verification, method extraction, novelty assessment and
identifying applicable stronger theorems.

Use English for all mathematical notes and Chinese for the final
user-facing summary.

1. Workspace and starting snapshot

Read AGENTS.md first.

The working directory is notes/L-erdos-p1157/.

Planning snapshot:
- Ramsey progress through item 1488.
- BES attack-log through §12.1136.
- Previous literature round:
  literature/round7/HANDOVER.md
- Previous independent audit:
  audits/codex/round7-synthesis.md

Read the latest entries of both logs before starting and before
finishing. Check for newer drafts and eliminate superseded tasks.

Create literature/round8/ if necessary and place all new research
outputs there. Preserve existing files, research logs and audits.

If parallel research is available and authorized in your session,
divide the following tracks among independent workers. Otherwise
complete them sequentially.

Do not publish, submit, claim tasks, change leases, contact authors,
install packages, or modify existing research files.

Treat unpublished local mathematics as confidential. Search using
public mathematical terminology. Do not upload unpublished drafts
or private research records to external services.

2. Track A — Uniform random exact Steiner designs

Highest priority.

Read:
ramsey/design-entropy.md
ramsey/typical-four.md
ramsey/typical-paths.md
ramsey/design-prefix.md
ramsey/trimmed-designs.md
ramsey/greedy-entropy.md
ramsey/rooted-pasch.md
ramsey/typical-minimum.md

Investigate:

A. Relative Turán and supersaturation theorems for uniformly
random labelled exact S(t,r,n), including results applying to
every positive-density subfamily simultaneously.

B. Existing proofs of the typical-host Brown–Erdős–Sós
conjecture for arbitrary fixed numbers of blocks.

C. The exact quantitative statements of Keevash's Counting
designs Theorem 6.1 and Schacht's quantitative sparse extremal
lemma, including probability exponents and uniformity of constants.

The local prefix argument needs an exp(-c a M) failure probability
with c independent of the sufficiently small fixed prefix fraction
a, against a likelihood cost of order exp(O(a² M)).

D. Enumeration by entropy, random greedy process transfer,
contiguity, switching, planted configurations and conditional
distributions in random exact designs.

E. Rooted Pasch counts in uniform random Steiner triple systems.
Search specifically for empirical Poisson(1) laws, joint factorial
moments, upper tails, local weak convergence and uniform
integrability. Check Simkin, Kwan and subsequent work.

F. Find an external input that might remove the o(n^t) trimming
from upper counts or from two-way colour transfer.

Distinguish exact designs from independent random hypergraphs,
random greedy partial designs and specially constructed designs.
Distinguish whole-host statements from typical rooted statements.

Deliver 01-random-designs.md.

3. Track B — Arbitrary Steiner systems and six-colour extension

Read:
ramsey/all-anchor-projection.md
ramsey/old-points.md
ramsey/clean-flags.md
ramsey/birth-labels.md
ramsey/donor-intersections.md
ramsey/seventeen-five.md
ramsey/shadow-simplex.md

The current provisional result in S(4,5,n) gives one colour
containing Ω(n^5) configurations of every size 3 ≤ k ≤ 17,
with at most k+5 vertices, for six colours.

For arbitrary strength, the new general bound gives exponentially
many configurations over a growing range of k, under a specific
palette threshold.

Investigate:

A. The latest Wu–Peng, Gishboliner–Solymosi, Ge–Shangguan,
Shapira–Tyomkyn and related results. Check exact parameter
ranges, density normalizations, coverage assumptions and
supersaturation exponents.

B. Structural theories of sparse hypergraphs, tight set systems,
matroid sparsity, block decomposition, circuit elimination,
hypergraph rigidity and submodular closures.

C. Fractional discharging, weighted Hall conditions, capacitated
matching, network flow and LP duality applicable to shared
requests between tight components.

For a component i with A_i member angles and m_i blocks, consider
demand D_i = max(0, 2A_i - rho(2A_i+m_i)).
An available outside pair z has capacity rho-p_z.

Seek structural results implying that every set U of demanding
components has total demand at most the capacity of its combined
neighbourhood. Another valuable outcome is a realizable minimal
obstruction.

The seven-block component with 18 member angles and seven
projected components has local ratio 36/43 > 5/6.
Therefore a purely componentwise bound cannot settle the target.

D. Search for results on linear families of donor extensions,
bounded overlaps, sunflower-type decomposition, local-to-global
packing and charge redistribution.

E. Find methods that could replace target-by-target exhaustive
search by a finite-state proof, a structural induction, an
independently checkable certificate or a compact extremal LP.

Deliver 02-steiner-components.md.

4. Track C — BES, signed matrices and Hadamard structure

Read:
three-gram.md
real-shadow-inertia.md
matching-quartets.md
quartet-transport.md
one-board-quartets.md
two-board-reduction.md
majority-board.md
last-board.md
relative-order.md
cycle-norms.md
order-forty.md

Investigate:

A. Stability and inverse theorems for the fourth Schatten moment
of sign matrices, particularly simultaneous Gram identities for
three matrices arising from one Latin table.

B. Quantitative stability of Hadamard matrices, approximate
orthogonal arrays, maximal determinant stability, weighing
matrices, conference matrices and linked systems of symmetric
designs.

C. Partial signed permutation systems, erasure-tolerant orthogonal
designs, orthogonal multiplications, Clifford-type constructions,
switching classes, signed association schemes and relative
permutation orders.

D. Can dense partial quotient tables with vanishing erasure
fraction be completed, or can their algebraic obstructions be
established directly without completion?

E. Search for a dichotomy covering both the extremal fourth
moment regime and the intermediate-energy regime.

The local results imply E_f+S ≤ 4+o(1) under N=o(n²), where
E_f=||ffᵀ||_F²/n³. One board approaching four forces a second
such board, and the remaining board has two possible nonzero
spectral levels.

The missing input is a reason for saturation or a direct way to
handle nonsaturation. Exact Hadamard classifications requiring
a complete table do not automatically apply to partial quotients.

F. Look for useful algebraic and computational techniques for
excluding simultaneous quotient order 48, but rank this below
asymptotic structural results.

Deliver 03-signed-structure.md.

5. Track D — General BES and actual witness recovery

Highest priority for the original problem.

Read:
owner-words.md
letter-guide.md
letter-witness.md
letter-entropy.md
pin-guide.md
ramsey/shared-pin.md
ramsey/word-transport.md
ramsey/clock-stars.md
ramsey/nearby-cap.md
ramsey/transported-pairs.md
ramsey/transported-tests.md
ramsey/diffuse-crosses.md
ramsey/matching-colours.md

Investigate:

A. Inverse theorems for dependent samples sharing an actual
matching key, conditional collision probabilities, agreement
theorems, list recovery, entropy inequalities and reciprocal
distance moments.

B. Quantitative methods preserving original entries when passing
between fractional couplings and integral matchings, including
joint marginal constraints and sparse exceptional events.

C. Results turning approximate pairwise compatibility into actual
multiway incidence, especially when three separate marginal
distributions are nearly uniform but the joint support is sparse.

D. Search for an inequality or structural alternative using the
additional assumption of very few actual (7,4) configurations.

The local sufficient criterion in letter-witness §4 is

4 p eta log_2(r_X) / m_X^3 < 1

by a fixed margin, under the stated moment assumptions.

The clock-stars examples attain logarithmic losses on all three
raw tests while retaining cubic actual witnesses. A universal
improvement using only the sampled marginal laws is unlikely.

Prioritize methods that distinguish such examples from a genuinely
free or low-witness host.

E. Search for modern extensions of metric group extraction,
approximate actions, higher-order uniformity, relative removal,
sparse counting and synchronized transport that operate on
individual original entries.

Explain exactly which results require additional uniformity,
boundedness, completeness or group assumptions.

Deliver 04-actual-witnesses.md.

6. Track E — Public mathematical repositories and formal tools

Search all four sources below in addition to the ordinary
mathematical literature.

A. OpenAI GitHub

https://github.com/openai/math

Inspect recent commits, branches, preprints, Lean projects,
mathematical guides and associated repositories.

Prior local readings are available in:
notes/arithmetic-tensor-geometry/
notes/gln-reading/

Look particularly for reusable arguments involving simultaneous
representations, conditional joint observations, trace methods,
spectral decomposition, effective compactness, incidence
structures, finite combinatorics, entropy and formal proof
architecture.

Check for developments following the previously studied arithmetic
tensor curve and gln work. Avoid repeating previous summaries.
Extract a precise mathematical transfer whenever possible.

B. Goldbach main research repository

https://github.com/CGandGameEngineLearner/goldbach-proofs

Inspect recent merged work, open PRs, relevant conjectures,
supporting lemmas and reusable Lean modules.

Prioritize combinatorial design theory, regularity, finite groups,
operator inequalities, additive combinatorics, graph removal,
randomness, entropy and exact computational certificates.

Revisit U4Pruning and U4Rank only if new results overcome their
previously identified applicability restrictions.

C. ProofMesh

Use only the configured ProofMesh MCP tools and authorized
read-only operations. Follow AGENTS.md.

Search verified lemmas, accessible task notes, related research
tasks, proof ideas and mathematical knowledge relevant to the
four tracks.

Include searches for alternative formulations of BES(7,4),
Steiner systems, Latin squares, hypergraph supersaturation,
Hadamard matrices, signed operators, entropy and sparse designs.

If the available interface cannot perform a requested discovery
operation, record the limitation. Do not bypass it through HTTP,
browser automation or credential access.

No claims, verification jobs, checkpoints, submissions, notice
acknowledgements, lease changes or other remote writes.

D. GRH Circle Toolkit

https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit

Inspect newly merged modules, open PRs and existing reusable
theorems.

PR #1115 was contributed by the user's collaborator from the
local signed-rank research. Treat it as a known outward transfer.
Check its current status and any subsequent generalizations.

Also check developments related to SynchronizedGramKit, PR #1007,
TwoSidedSpectralCoverKit and SignedRankCoverKit.

Look for genuinely applicable extensions, including weighted or
positive-threshold versions, simultaneous Gram estimates,
coordinatewise fourth moments, coupling, combinatorial matching,
entropy and independently checkable finite search tools.

For every useful discovery give:
- Repository and exact commit or PR.
- Declaration or theorem name and location.
- Actual assumptions and conclusion.
- The precise corresponding local proof obligation.
- Remaining incompatibilities.
- Whether it is merged, proposed, externally verified, or merely
  a mathematical reference.
- Whether the Lean version and import requirements are compatible.

Deliver 05-repositories.md.

7. Search and evidence standards

Use primary sources whenever available, including current arXiv
versions, author manuscripts, published papers, public proof
repositories and relevant recent preprints.

Check theorem statements directly. When a result is especially
important, inspect its proof and dependencies.

Distinguish:
[SOURCE] verified external statement
[PROOF] new self-contained hand argument
[CONDITIONAL] deduction requiring stated unverified inputs
[OBSTRUCTION] counterexample or limitation with demonstrated scope
[LEAD] promising but unverified possibility

Do not claim novelty merely because a search returned no match.
Do not present a conditional theorem as unconditional.
Do not assume local research claims are correct.

For each proposed method, either supply a concrete transfer lemma,
state a precise missing hypothesis, or give a counterexample to
the naive application.

8. Final deliverables

Write the five track reports and HANDOVER.md in
notes/L-erdos-p1157/literature/round8/.

The final handover should contain:

1. The ten most valuable discoveries, ranked by research impact.
2. Any direct overlap with existing literature or recently solved
   problems.
3. New external theorems capable of closing a current gap.
4. Promising methods with precise remaining hypotheses.
5. Approaches ruled out by known examples.
6. Source corrections and computational dependencies.
7. Separate recommendations for Ramsey and BES.
8. A list of new deductions requiring independent Codex audit.
9. Exact starting and ending research-log snapshots.

Before finalizing, reread the newest research entries and remove
suggestions already superseded by either session.

This is a bounded literature round. Do not initiate persistent
monitoring or schedule future research.
