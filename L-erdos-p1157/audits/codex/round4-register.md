# Round 4 audit register

Local snapshot on 2026-12-29. The review starts from [Ramsey 763](../../ramsey/progress.md) and [BES §12.451](../../attack-log.md), plus the concurrent product, refinement and thin-table drafts. This inventory batches the proofs by mathematical dependency. A range includes computational and handoff items for reproducibility, not as separate theorems. Later revisions need a new comparison. The [literature brief](../../literature/round4/README.md) is a separate worklist.

## Follow-up after the round 4 handover

* [Tools, PR 1007 and the three pm299 statements](round4-tools-review.md). Local Lean runs checked 325 distinct named declarations across the selected sources, including the three PR demos. The ProofMesh statements have separate hand proofs. Section 2 gives a finite triangle-density error for completely positive weights.
* [Independent checks of the literature deductions](round4-deductions.md). Includes corrections to the two removal parameters, the prescribed five-cycle argument, the exact dimension condition for the binary list test, the probability estimates and the limits of each claim.
* [Small abelian subgroups and an almost uniform step law](round4-small-subgroups.md). A local counterexample to the proposed size-only obstruction in Track 1, with a square-counting consequence for a random family of class-two groups. Independent review of this new argument is still warranted.

## Results of this pass

These are local mathematical audits. The [literature and tools inventory](round4-resources.md) tracks external source checks separately. The table covers the first pass through the two recorded logs and the indicated concurrent drafts on December 29. Later changes to those drafts and the research sessions' own experiments have not been compared line by line.

| Scope | Review and decision |
|---|---|
| A1–A2 | [Product steps §§1–7 and nilpotent palettes](round4-groups.md). The four-test comparison, direct products and asymmetric factor step survive the checks. The nilpotent application needs near-full fixed-colour coverage. External statements were checked at the point of use. |
| A3–A4 | [Two shadows, one shadow, thin tables, ternary matchings and cubic obstruction](round4-thin.md). **Correct the leading term after thin-deficit (2) to $a^3/72$** for the specified exact extremal residue. The inequality survives. The comparable-size variant is reviewed in §7. |
| A5–A6 | [Box lists, grids and aligned triangles §§1–5](round4-grids.md). The two types of simultaneous axis claims have different hypotheses. The grid transfers work at fixed density. The sampling convention in §2 should be explicit. The seven/eight-block constructions in outer support remain open in this audit. |
| A7 | [Gram comparisons and split transitions](round4-grams.md). The projection argument, two sampling steps, block concentration, deterministic net and one-sided model pass this review. A split inside each matrix suffices under the listed assumptions. Still check transitive lifts §§4–5 independently. |
| A8 | [Opposite matching and quarter deletion](round4-quarter.md). Exact scalar replay passed 116 intervals and 35,496 pieces. The host implication remains conditional on the upstream arm, cycle, cutoff and limit estimates in §4 of the review. This concerns occurrence deletion. |
| A9 | [Symmetric stability](round4-stability.md). The deduction in [linear stability](../../linear-stability.md) from the two refinement estimates passes, including the deletion budget and the return to a maximizing partition. The bound controls the rate of approach to the threshold. It leaves the strict gap open. |

Reproducibility files are [the independent continuum checker](round4-quarter.py) and [the finite tests](round4-finite.py). Both were run with Python 3, assertions enabled, without importing either research session's checkers. Only the first reads an external data file, the local price table identified by hash in A8. Finite tests are separate from mathematical proofs.

The next high-impact checks are the finite-to-limit inputs of A8, the partition and telescoping step behind A7, and the independent prism and outer-support claims in B. The remaining rows below track the wider backlog, including superseded claims only where they are still used.

## Decisions for this pass

Prioritize results that would materially change the classes of hosts, the density range, or the validity of multiple later steps. A local check can accept a deduction while leaving a named input open. Independent arithmetic, finite experiments, and formal certification are different levels of evidence. A row is pending unless a review below closes the stated portion.

### A. Shared structural results and active proofs

| ID | Source | Check needed |
|---|---|---|
| A1 | [Product steps](../../ramsey/product-steps.md) §§1–3 | Check order of multiplication in the four-test shift, the coset conditioning, residual laws and the number of replacements for unbounded products. Distinguish uniform cubic order from existence. |
| A2 | Same §§4–6, [one row part](../../one-part-counting.md), [abelian steps](../../abelian-steps.md) | Recompute the squared operator, the invariant component, the cutoff order in direct products of simple groups, and the link count. Check exact versus upper span. |
| A3 | [Paired refinement](../../paired-refinement.md), [one shadow](../../one-shadow-splits.md) | Check signed mixed pairs, first-hit padding, variable row masses, error budgets, potential increments and inverse tower statements. |
| A4 | [Thin tables](../../thin-tables.md) | Check integer convexity, all residues of the row count, balance of ports, simultaneous lift, recursive tournament law and arbitrary-order padding. |
| A5 | Ramsey 760–763, [box tip transfer](../../ramsey/box-tip-transfer.md), [outer support §7](../../ramsey/outer-support.md), [joint labels](../../ramsey/joint-box-labels.md) | Separate covers, actual boxes versus compositions, anchor multiplicities, whole-class cutoff, Fox rate. Check the proposed three-axis pruning as a distinct finite claim. |
| A6 | [Grid crosses §3](../../ramsey/grid-crosses.md), [grid five §4](../../ramsey/grid-five.md), [record projections](../../record-projections.md) | Check the unequal-part removal step, lifts of diagonal records, genuine output and fibre bounds. Distinguish equal-part packing from import eligibility. Check all upstream grid transfer and five-face hypotheses separately. |
| A7 | BES §§12.449–451, [averaged matching Grams](../../averaged-matching-grams.md), [diffuse blocks](../../diffuse-blocks.md) | Check the two different scopes of target sampling, bounded-rank approximation in a pairing, inside-matrix splitting, separation with one common model, random-block conditioning, nets and thinning. Compare the two-line example with binary assignments and conditioning on the mixture. |
| A8 | Ramsey 689–699, [completed arms](../../ramsey/completed-arms.md), [matching quarter](../../ramsey/matching-quarter.md) | Audit endpoint completion, opposite-axis factor 1/3, shift cancellation, the two payments and min/max order, then independently check the continuum certificate and the quantifiers for deletion. This is a scored statement conditional on the occupied sign. |

### B. Other live Ramsey obligations

| Items | Obligation |
|---|---|
| 616–620, 656–688 | Keep the prior scoped reviews. Revisit 620's narrow margin and the dependency chain for the old scored statements 686–687 if reused. For 696 check [arm symmetry](../../arm-symmetry.md), [arm baselines](../../ramsey/arm-baselines.md), [balanced columns](../../ramsey/balanced-columns.md), rotated arms, cycle surplus, cycle bias, arc transfer, arm dual and the corresponding constants to the extent actually used. Do not silently transfer the earlier quadratic endpoint argument to subcubic counts. |
| 700–707 | Prism components, containers and covered prisms. Check disjoint fresh indices, all mixed slots, internal holes, deficit and extension counts near the upper size cutoff. |
| 708–722 | Triangle padding, star growth, covered counts, span, [Steiner spread](../../ramsey/steiner-spread.md) and [covered minimum](../../ramsey/covered-minimum.md). Recheck the quantifier over colours and growing sizes, spread transfer via forced swaps, and uniform logarithmic estimates including rounding. |
| 723–731 | Prism obstruction, localization and directions. Recheck all host examples, regularity corrections, incidental extra cells, and which properties require holes or vanishing intercalates. |
| 732–748 | Prism spectral, shadow transfer, failure, loads, colours and sampling. Track the correction in 738, one versus two active planes, dependence of colour variables, trace tails, and the extra inputs for seven/eight. |
| 749–752 | [Perturbation](../../ramsey/steiner-perturbation.md) and [random palettes](../../ramsey/steiner-random-palette.md). Check disjoint prescribed roots and clocks, truncation uniformity, first and second moments for every intersection type, random recolouring versus independent retention and the deterministic subfamily versus all configurations. |
| 753–754 | [Six-block ledger](../../ramsey/six-block-ledger.md). Reconcile all six-block descriptions, the error term, small/large core truncation, weighted mixed moments and Poisson clustering at the exceptional scale. |
| 756–757 | [Prism chart](../../ramsey/prism-chart.md). Verify metric constants, single-tip confinement, the six-cell lift and extraction of a fixed dense submark. This needs a separate proof from A5. |
| 758–759 | [Outer support §§1–6](../../ramsey/outer-support.md). Verify clean pairs, seven/eight attachments, projection multiplicity, exact span and examples. Trace the uses of [grid transfer](../../ramsey/grid-transfer.md), grid crosses and grid five. |
| Older dependencies | Review the general linear-uniform theorem, strict branch and all-link transfer in paper.tex and the bias results when invoked. Keep the existing scope restrictions in the [round 2 review](../round2/agentE/ramsey-paper-audit.md). |

### C. Other live BES obligations

| Sections of the attack log | Obligation |
|---|---|
| 12.369–372 | Complete the round 2 carry-over on small-difference tables, circuit lifts and its independent certificate, tree obstruction, crossed partitions and diagonal spread. |
| 12.373–385 | Check diagonal scale, path/frozen key, signed versus binary boundary, ball bounds, stationarity and the negative-spectrum test. |
| 12.386–395 | Check antipodal concentration and all three comparison orientations, correlated corners, signed extensions, the fifth arm and the scalar branch only where still used. |
| 12.396–405 | Test arbitrary tournament branching and glue, ranks at common centres, the failure of unqualified switching, ordinary octahedron rates and covered support sizes. |
| 12.406–413 | Verify exceptional words, centred packets and mixed traces with partial correspondences, inheritance under selections, and the tagged phase obstruction. |
| 12.414–430 | Affine and scalar products, abelian subgroup law, inverse frequency argument, [affine flags](../../affine-flags.md) §§4–6 and rank flags. In particular check dimension independence, sparse slopes, small fields, and the use of (H) versus a count. |
| 12.431–440 | Relative diagonal and varying-column models, without-replacement concentration, [rational translations](../../rational-translations.md) §§3–4, opposite weights, paired specialization and character transfer. Keep the negative example for the weighted criterion. |
| 12.441–448 | Path differentials, many tracks, separated weights, letter and column profiles, [common pruning](../../common-pruning.md), [partial profiles](../../partial-profiles.md). Check padded holes, separation in the same weight, and whether a hypothesis holds for an arbitrary host. |
| Earlier external inputs | The metric argument has a [conditional review](../round2/metric-proof-audit.md). Local-group structure and other source checks are in the separate literature brief. A quadratic endpoint exclusion was [reviewed earlier](occupied-diagonal-8.md). Neither item certifies all later applications. |

The primary goals still outside these deductions are a strict unconditional gap below half, a general positive-density BES theorem, a cubic bound in unrestricted hosts, and the corresponding unrestricted fixed-colour deterministic Ramsey result.
