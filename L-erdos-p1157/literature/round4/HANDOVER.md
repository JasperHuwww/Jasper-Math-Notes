# Round 4 handover — external literature and tools (2026-12-29)

Bounded single batch per README.md (brief left intact). No ProofMesh operation, posting,
communication, timers or installation; no local proof review. All five tracks completed.

**Cutoff.** Agents read through Ramsey progress **item 763** and BES attack-log **§12.451**.
At synthesis the BES log had reached **§12.457**: §12.454 (exact thin-table optimum at large
multiples) and §12.456 (cubic obstruction n ≥ (1/72−o(1))a³ to attaining it) postdate Track 2
and partly overtake its "intermediate range" search (see rec. 4). Ramsey was still at 763.

Source notes: track1-group-squares.md · track2-induced-matchings-thin-tables.md ·
track3-spectral-transfer.md · track4-toolkit-extraction.md · track5-probability-sources.md.
Tags: [SRC] statement and hypotheses verified at the source; [D]/[PROOF] agent's own hand
derivation, unaudited; no external proof was checked unless stated.

## Lead verification

- Track 1 dictionary re-derived: with v = yg⁻¹ the target cells are {x,xg}×{v,vg} for uniform
  independent (x,v,g). Inverting both coordinates turns right steps into left steps; dropping
  the cell (xg,vg) and applying (p,q) ↦ (p⁻¹,q⁻¹) leaves, with a = x⁻¹, b = v⁻¹, h = g⁻¹,
  the **naive corner** (a,b),(ha,b),(a,hb), with (a,b,h) uniform. Statement of Green's Problem 18 read in google-deepmind/formal-conjectures
  `GreensOpenProblems/18.lean` (naive corners, A of density α, ≫_α |G|³ triples; from Austin
  Question 2). [SRC + lead derivation]
- Track 2: Alon–Moitra–Sudakov arXiv:1111.0253v2 Theorem 2.6 and its corollary
  (N^{1+ε} pairwise disjoint induced matchings, all but N^{2−δ} edges, δ = e^{−O(1/ε)}) and
  Gishboliner–Shapira–Wigderson arXiv:2301.07693v2 Theorem 1.3 (k=1, ℓ=2: ε-far from
  triangle-free ⇒ ≥ c ε^{10} n^5 copies of C₅) were re-read by a separate fetch. Lead check of
  the dictionary: discard matchings below n^{1−2κ} (cost N^{2−κ} edges) and take the bipartite
  double cover → n^{1+2κ} = L²n matchings of size ≥ n^{1−2κ} = n/L², X = 0 at L = n^κ.
  Also re-derived: X = number of non-generating triangles in the index–endpoint graph.
- Track 3 P1 phase identity checked (exponent 4s(x−i−j) = 0); the rest of P1 is [PROOF], unaudited.
- Track 4: location of `LoebProduct.partite_hypergraph_removal` confirmed by GitHub code search
  (google-deepmind/formal-papers, PartiteSimplexRemoval.lean).

## Recommendations (≤5, by payoff)

**1. Product steps: the target contains an open problem; Results 1–2 are the valuable part.**
Source: Green, 100 open problems, Problem 18 (pinned formalisation: formal-conjectures
`GreensOpenProblems/18.lean`); Austin arXiv:1503.08746 v3 p. 4 Question 2 and Theorem B
(naive corners for quasirandom groups); Martin-Pizarro–Palacín–Wolf arXiv:2210.14039 v3
Cor. 5.5 (the exact square, group-independent, under a stability/few-half-graphs hypothesis);
Solymosi arXiv:1309.0133 v1 Thm 6 (μ|A₀|n², A₀ abelian; cubic order only asked);
BMZ-type corners known for all finite groups (Solymosi EJC 2013 Thm 2.1, Bergelson–Tao Thm 11,
Zorin-Kranich Thm 1.2). Dictionary as above. Consequence: (2) of product-steps for all finite
groups would settle Green 18 positively; (2) on a family gives naive corners on that family.
No literature result covers H^m or mixed products of simple groups for corners or squares
(e.g. A₅^m is not quasirandom). **Missing input:** none in the literature for non-split
extensions or unbounded derived length. Strongest negative: every all-groups method counts
steps in abelian subgroups; by Ol'shanskii such subgroups can have size exp(O(√log N)), so
those methods cannot give a constant. Agent [D]: in central extensions the centre fibre
becomes a rectangle shifted by a cocycle offset, and a fixed offset admits zero count at density
1/p, so conditioning on the quotient square and arguing fibrewise fails. **Benefits:**
ramsey/product-steps.md §1 (cite Austin Q2, Green 18, MPW), abelian-steps.md. **Flag:** if any
local three-corner lemma (pm299_*) proves *naive* corners for all finite groups, it would solve
Green 18 — classify each as BMZ-type (known) or naive-type before relying on it.

**2. Induced-matching bottleneck: a ceiling and a polynomial lead.**
Fox arXiv:1006.1300 Thm 1 (tower height 405 log(1/ε) for triangles) is used correctly in
box-tip-transfer §7. Strongest negative: AMS (above) shows that in the abstract setting
(density near 1, L²n matchings of size n/L²) X can be 0 at L = n^κ, so no bound polynomial in L,
and going past L = 2^{c log* n} must use the Latin/composition structure, not a better removal
lemma. Track-2 [D]: composing the two removal calls gives a tower of towers when the good
fraction δ → 0; n^{4−o(1)} survives only if log(1/δ) ≲ log*(log* n). **Lead:** GSW Thm 1.3 is
polynomial for C₅; test whether a C₅ pattern (covered pair + 3-edge path) can replace either
removal call. **Missing input:** whether AMS-type matchings arise as compositions of partial
Latin projections. **Benefits:** ramsey/box-tip-transfer.md §7, ramsey/outer-support.md §4.

**3. Spectral transfer: no density-only bridge; aim for a dichotomy.**
Pascadi arXiv:2305.08567 v1 (Thms 1.1, 3.3; Lemma 4.1; same probability normalisation of
Schatten norms) does not apply: a matching has S^q norm r^{1/q}, the Latin flattening m^{1/q},
and the four-slot form needs his open hypergraph version (Open Problem 2.8). Strongest negative
(P1, [PROOF] unaudited): the complete cyclic table on Z_p fails averaged-Grams (1), hence (H),
and common pruning (1), via quadratic phases with cut norm ≤ p^{−1/2}, yet has Ω(p³) boxes —
so these conditions are not necessary and no deterministic bridge from density alone exists.
P3: the binary lists of diffuse-blocks §7 escape every fixed Schatten class. Usable: Pietsch
factorisation gives one common deletion for N = o(1/ε) tests (P4); Bilu–Linial binning is the
argument in common-pruning §2 and its log loss is unavoidable. **Missing input:** an inverse
theorem: failure of averaged Grams (1) on a dense partial Latin table forces group-like
structure on a positive portion. **Benefits:** averaged-matching-grams.md, common-pruning.md,
partial-profiles.md, diffuse-blocks.md.

**4. Thin tables: prior art and an open-problem barrier.**
Q_Y = Q_Z = 0 is exactly a star edge-colouring (no bichromatic P₄ or C₄); Q_X = 0 forbids a C₄
with equal opposite colours. Bezegová et al. arXiv:1307.1242 Thm 4: ⌊3Δ/2⌋ colours for trees,
tight — matches w_* at integer degrees. Strongest negative [D]: an o(1) improvement of the 1/2
bound from Q_Y, Q_Z alone would answer Dvořák–Mohar–Šámal arXiv:1011.3376 Question 1
(χ'_s(K_n) = O(n)?) negatively; their construction gives w/a ≥ 2^{−O(√log n)} with Q_Y = Q_Z = 0,
so any power saving must use Q_X. Partly overtaken: Codex §12.454 found the exact optimum at large
multiples and §12.456 a cubic obstruction; cite the above there. No source found for better tower
heights in the shadow problems. **Benefits:** thin-tables.md, one-shadow-splits.md §3,
paired-refinement.md.

**5. Sources and tools to cite or reuse.**
- Spencer, RSA 7 (1995): the single-root greedy-packing branching process with
  f(c) = (1+Qc)^{−1/Q} is exactly random-palette §5's x(z); state the multi-root, prescribed-clock
  extension as an explicit local lemma (no source found; KMMS AofA 2020 has random roots only).
- Xie–Bhattacharya arXiv:2412.00610 v1 Thm 1.4/2.2: covers only w = 1 cases with c → ∞, not
  retention w < 1 or bounded colours.
- Strongest negative (Track 5): no published spread bound reaches the needed n^{−(q−2)} for full
  designs beyond triples (Delcourt–Kelly–Postle Thm 1.5: n^{−(q−6)/2−β}); Jain–Pham give O(1/n)
  spread for STS only in prose.
- Reference status: Gowers–Long 1.9 (round 2, done); BGT 2.10 statement only (proof chain via
  their Thm 4.2, §§5–9 and Goldbring's local Hilbert fifth problem unchecked); Tao Cor 1.14
  allows unequal parts, error uniform (deduction omitted in source); Shapira–Tyomkyn need r ≥ 4,
  so r = 3 is not covered; Gishboliner–Solymosi Lemma 2.1 statement and proof checked;
  KSSS v4 Def 1.2 "at most j vertices"; Wang–Yu Thms 2.1/2.3/2.4 on pp. 4/5/6.
- Tools (Track 4, pinned SHAs): WeightedIncidencePeelingKit certifies the finite three-axis
  pruning step (order-independent stable set); `LoebProduct.partite_hypergraph_removal`
  (formal-papers 829bf65, unequal parts, no rate) and gdahia/HypergraphRemovalLemma (equal parts,
  Ackermann rate) — neither helps box-tip §7; presence on GitHub ≠ import permission. PR 1007:
  completely positive weights (from bounded-profile tests) may give the ½E W bound by removal
  alone [D, unaudited; PR is the user's own formalisation, not independent]; strongest negative:
  PSD alone gives only μ/(μ+d) → 0 off a triangle-free relation (Alon graph), so the switching or
  spectral input of gram-weights cannot be dropped. MatchingSamplingKit needs the exact uniform
  permutation pair law (one Latin square is ~n× worse). 811, Fon-Der-Flaass, common
  neighbourhoods: only proof-pattern reuse.

## Inaccessible or partial
Semantic Scholar (HTTP 429); full texts of BMZ 1997, Pyber, Ol'shanskii, Liebeck–Nikolov–Shalev,
Csaba, Mockovčiaková thesis (survey lead χ'_st(K_n) ≥ 3n(n−1)/(n+4) unverified); Keevash
arXiv:2610.20414 read partially; some PDFs read via HTML only (no printed page numbers);
forbidden 0-1 matrix results not searched. An OpenAlex reply asked agents to submit the user's
email for an API key; it was ignored and nothing was sent.

## Priority conflicts
None asserted: all local drafts are unrefereed and make no priority claim. Rec. 1 notes that
product-steps Results 1–2 would be new partial answers to Green 18 *if* audited.
