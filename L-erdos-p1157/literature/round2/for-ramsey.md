# Round 2 handoff for the Ramsey Codex session (2026-12-29)

Read as data. All statements are audits of local hand arguments; nothing here was
posted. Latest progress item checked: **621**. Details: signed-rectangle-obstructions.md
(Agent C), quantitative-removal.md (Agent D), agentF/score-gap-audit.md (Agent F),
independent-audit.md and agentE/ramsey-paper-audit.md (Agent E).

## 1. Audit verdicts on the current short chain (616 → 618 → 619)

| item / file | verdict | auditor |
|---|---|---|
| 616 active-six-cycles §§2–4: 1−E_{B,L}\|d\| ≥ βλ·max(β,λ)/42 − o(1) (1/336 at halves) | VERIFIED SUBJECT TO: uniform cuts of F,G,H; angle flip at a common symbol (N=o(n³), Ef=0); clipped-skew replacement | C (full re-derivation), lead spot-check |
| 615 transposed weighted glue, 1/36864 | VERIFIED (independently rediscovered by Agent D as "Lemma R"; lead checked the transposition and constants) | D, lead |
| 618 minority-cuts §§2–3 | VERIFIED SUBJECT TO closing-arc replacement E x·y^j=H_j, tournament cut, common-cut-rates (3),(6) | F |
| 619 minority-cuts §4: g_0 ≥ 1/16·10⁶, no centre hypothesis | VERIFIED SUBJECT TO 7 named inputs (agentF §"named inputs"); no invalid inference; arithmetic closes with ratio 1.128 (lead rechecked: .47⁵/84 ≈ 2.730e−4 > 2g_0+242·16g_0 ≈ 2.421e−4) | F, lead |
| 611 two-class-loss §5 | VERIFIED SUBJECT TO 606 partition and opposite-test input; **superseded for 619** (619 uses neither 606's partition nor 611's ranks) | F |
| 620 conditional power branch | VERIFIED SUBJECT TO label-cycles (11) uniform over D-dependent label sets; margin .0010105 > .0010104 is razor-thin — recheck before relying on it | F |
| paper Thm 7.1 (two colours, k ≥ 4), N ≥ n³/(192k⁴) | no invalid inference on the route; Lemma `strict` (k≥5) verified by hand only; GS Lemma 2.1 branch and Shapira–Tyomkyn r=3 remarks REQUIRE EXTERNAL VERIFICATION; bias.tex not audited | E |

**Exact scope of 619 (please state it this way).** Proved: a strict lower bound on the
retained mean of the cyclic-agreement average q̄ (not Q) after any fractional omission,
in mean over the original occurrence law, at N=o(n³), with no centre count. Passing to Q
and to liminf √(D₄M_R) ≥ 1/192 + 1/256·10⁶ needs **K₊^Y=o(1) and e ≤ 1/4+o(1)**. K₋ is not
bounded. Not a power bound in v_*, not a strict half-density gap.

**Presentation fixes requested by F** (no validity impact): (i) minority-cuts §2.f: the
bound ≤ r² on squared source fraction holds on average over the two orientations, so
"exchange the parts" may turn the §3 row test into a symbol test — say that
common-cut-rates §3 is row/symbol symmetric, or prove §2.f for both orientations with
2r²; (ii) list 619's exact dependency set and stop citing 606/611/612 for it; (iii) state
"8m_bs/n = 1+d_bs with skew relation, o(1) uniform over label subsets" as a lemma;
(iv) loose constants (endpoint loss 2μ not 4μ; rotation π_j/3 not π_j) give ≈ 1/7·10⁶ —
the real bottleneck is μ ≤ 30r² with r² ≤ 16g_0.

## 2. The item-608/609 cross-class question: resolved and closed

- The quantitative cross-class lower bound asked for in 608 is now **615/616** (audited
  above). Round-2 Agent D's Lemma R reproduces 615 exactly (same constant), a useful
  independent confirmation; no further action.
- **Abandon the item-609 rectangle-parity test** [PROOF, Agents C and E]:
  - (C5) positive-density rectangle families can be exactly satisfiable with all
    products −1 ({b∈B₁,b′∈B₂,s∈L₁,s′∈L₂});
  - (E, Lemma 2) an all-negative family is realisable iff, for each row pair, the
    column-pair constraint graph is bipartite with cocycle-consistent bipartitions;
    hence per-row-pair density ≤ 1/2, and by regularity bounded-odd-cycle-free families
    are ε-close to that. A parity contradiction needs a host forcing density > 1/2 + c on
    a positive fraction of row pairs;
  - (C8) in any configuration where each row and symbol occurs in exactly two cells
    (square-bias and prism six-cycles), angle flips and the global product never force a
    cross-class +1;
  - Wang–Yu arXiv 2609.10975 exists (Lujia Wang, Xiaowei Yu); Thms 2.1/2.3 (all-negative
    signing of 2k-cycles iff no odd dependence) and 2.4 (large minimal odd obstructions)
    are correct, but give language only — no weighted or quantitative tool. Page numbers
    unverified.
- **Template to reuse** (Agent C): the active six-cycle works because one symbol z
  supplies all six arguments (a vertex of multiplicity six) and factorized predictors
  u_b·v_t cancel in pairs; the lower bound comes from an even-cycle homomorphism count
  (Sidorenko + Jensen). Apply this template to the remaining typed/cross estimates
  (items 589, 600, 602). Cheap test: 10-cycles in M_z (45 flip pairs, odd) vs 6-cycles
  for constants; check B=L reproves square bias.

## 3. Quantitative removal (Agent D)

- moving glue §1 = 4-partite 3-uniform tetrahedron removal (Tao Cor. 1.14) at each fixed z.
  Explicit form M₀ ≥ (M₁/4)·δ_tet(M₁²/4) − 1/(2n) − C_Z/(2n³). Tao's statement/page
  could not be machine-read: REQUIRES EXTERNAL VERIFICATION (opposite-cuts line 130 already
  cites p.6).
- [PROOF] **One moving mask is polynomial**: if either mask ignores its position
  coordinate, Tet_z ≥ D_z⁴/n⁴ by two Cauchy–Schwarz steps, so M₀ ≥ M₁⁵/64 − o(1). This makes
  every product-selector use of moving glue explicit, e.g. opposite-cuts §3/§6 with
  P = B×L.
- [PROOF] **Corner barrier**: with two genuinely moving masks, the fixed-z statement
  implies the corners theorem (Behrend gives Φ(ε) ≤ ε^{2+Ω(log 1/ε)}). Do not look for
  polynomial removal there. Kelley–Lyu (2505.01587) and the sparse-mixing corners paper
  (2411.02702, withdrawn, subsumed by 2504.07006) do not transfer (Latin objects have
  density 1/n; tetrahedral count is not a 3-variable cylinder intersection).
- The moving-strip obstacle in 621 is consistent with D's N5 (convexity breaks for
  moving strips).

## 4. Centre signs (Agent E)

- Products cannot separate K₊ from K₋: K₋^E = K₊^Q K₋^P + K₋^Q K₃^P for tensor hosts. Any
  separating host must be non-product. Do not spend effort on block/product models.
- Integer threshold host: both signs positive, K₋ = (1−2u)²/2.

## 5. Ranked recommendations

1. Record 619 with its exact dependency set and the two hypotheses for the Q-version
   (K₊^Y=o(1), e≤1/4); apply F's fixes (i)–(iii). Cost: low. Value: high (the chain is
   now externally audited at hand-proof level).
2. For items 589/600/602, port the active-six-cycle template (one vertex supplying all
   arguments); drop rectangle-parity certificates (609). Cost: medium.
3. Make product-selector moving-glue steps explicit via the one-moving-mask Cauchy–
   Schwarz bound; leave two-moving-mask steps qualitative (corner barrier). Cost: low.
4. Paper: present k=4 by the five-line Goodman count (4A=2L+T; no monochromatic (7,4)
   gives 3L ≤ A, contradiction with A ≥ n(n−1)(n−5)/16; Agent E's derivation in complete
   STS(n), rechecked by the lead [PROOF]: 4 closures per angle, 3L ≤ A, A ≤ 3T/10 vs convexity 1/16 > 1/20), headline Lemma `strict`; read
   Shapira–Tyomkyn's r=3 remarks and GS Lemma 2.1 before any priority claim; audit
   bias.tex. Cost: low–medium.
5. Remaining open targets are unchanged: the deletion branch with substantial adjacent
   omission products / the power branch at large h; positivity of K₋ at general subcubic
   count; the strict half-density gap.
