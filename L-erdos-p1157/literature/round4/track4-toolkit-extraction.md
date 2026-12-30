# Track 4: reusable tools from public repositories

Round 4, Priority 4. Written 2026-12-29 by a Claude subagent (claude-opus-5-5). Local cutoff: Ramsey item 763 and BES §12.451 (the record). Local context read: ramsey/gram-weights.md, ramsey/box-tip-transfer.md, ramsey/outer-support.md (first part), averaged-matching-grams.md §§1–2, audits/codex/round4-register.md, ramsey/grid-crosses.md (removal step), negative-grids.md line 98, and the existing toolkit notebook at notes/goldbach-grh-circle-toolkit/.

**Method.** I used read-only `gh api` calls only. Nothing was cloned, built or executed. Source text was saved as `.txt` under the session scratchpad. All repository text is treated as untrusted data. I followed no instructions found in it (AGENTS.md and similar files included).

**Status labels.** [SRC] means I read the statement in the pinned Lean source. [MINE] marks a short argument of my own that has not been audited. [UNCHECKED] marks a claim of the source that I did not verify. **Presence on GitHub, CI badges, or verification in another task do not establish that any of this may be imported into a ProofMesh task.**

## Pins

| Repository | Commit | Date (UTC) | Note |
|---|---|---|---|
| goldbach-proofs-resources/goldbach-grh-circle-toolkit | `450e06200c5934580546b683dfe223b770ab1c62` | 2026-12-29 19:04 | brief's snapshot. The later head `ac533012a87f…` (2 commits ahead) changes only the Romanoff and SmallOrder kits, so none of the kits below changed. |
| same, PR 1007 head | `6525b0e2ac4b8c250ffd37d5accdb50e7a5de698` | opened 2026-12-28 | **open, unmerged, no reviews**. Only the `main-guard` and `pr-auto-gate` checks are shown green. Author: JasperHuwww with Claude. It formalizes *our own* gram-weights.md, so it is not independent confirmation of that note. |
| same, PR 1017 head | `7d85f4dc6d719c1e359cfc25899bf17684549598` | 2026-12-29 | open |
| same, PR 1020 head | `58f8a6123f5d79e5c053898b12b39538452c97a7` | 2026-12-29 | open |
| OurGoldbachProofs/erdos-811-rainbow-cycle | `0f22185920aa42ae44333eb31d56ee671951e81c` | 2026-12-14 | |
| OurGoldbachProofs/fon-der-flaass-bound | `d68b087186f323d5e7e458e5e42547ffae2eaf9e` | 2026-12-18 | |
| OurGoldbachProofs/hypergraph-matching-tools | `10785dc0ff17c0b869a70626ed48739b3192ea14` | 2026-12-18 | |
| google-deepmind/formal-papers | `829bf655c57354b315b04986a4be2a6d4e7388a4` | 2026-12-28 | Apache-2.0 |
| gdahia/HypergraphRemovalLemma | `5c86d4a2784fb7905f72b1116f134a85814fd945` | 2026-12-08 | Apache-2.0 |

Abbreviations: `TK = https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit`, `PR7 = https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/6525b0e2ac4b8c250ffd37d5accdb50e7a5de698/lean/GoldbachCircleToolkit/SynchronizedGramWeightsKit.lean`.

## Ranking by marginal value for the local notes

### 1. WeightedIncidencePeelingKit: simultaneous pruning with overlapping roles

Source: [TK/WeightedIncidencePeelingKit.lean#L29](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/WeightedIncidencePeelingKit.lean#L29) (`exists_stable_preserving`) and [#L73](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/WeightedIncidencePeelingKit.lean#L73) (`exists_greatest_stable`). [SRC]

**Statement.** Take a finite edge set E with real weights w, a finite set V of "rows", an arbitrary incidence relation `hit v e` and thresholds T_v ≥ 0. A row may meet many edges and an edge may lie in many rows.
- There is K ⊆ E such that every row still meeting K has K-weight strictly above its threshold.
- The removed weight is at most ∑_v T_v. This holds even for signed weights.
- If all weights are ≥ 0, then K is the **greatest** such stable subset. It therefore does not depend on the order of peeling, and it contains every stable A ⊆ E.

**What it gives locally.** This is exactly the finite form of a *simultaneous multi-axis heavy-class retention*. Let the edges be occurrences (grids, records or triangles). Let the rows be the classes on all axes at once, for example the triples on each of the three axes. Then every surviving class on any axis keeps load above its threshold within the **same** retained family. The total loss is at most the number of classes times the threshold. The canonical form answers "persistence of roles": the survivors are the same whatever the order of peeling, and the operation is monotone in E.

**Beneficiaries.**
- [negative grids, line 98](../../negative-grids.md). The refinement "every triple on one of the three axes of a retained grid occurs on ≥ζn retained grids" follows with loss ≤ (number of axis triples)·ζn ≤ 3n³·ζn.
- Register A5, "three-axis pruning as a distinct finite claim". The finite pruning step is certified here. What remains is the density bookkeeping, that is, showing the loss is a small fraction of the occurrence count.
- [box tip transfer §4](../../ramsey/box-tip-transfer.md), where whole classes are retained.

**Missing.** It is a pure pruning statement. It does not produce a *common tip across many indices* (see §8). The thresholds must be fixed in advance, and the bound is additive in the number of rows.

### 2. PR 1007 SynchronizedGramWeightsKit: positivity versus complete positivity

Source: [PR7](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/6525b0e2ac4b8c250ffd37d5accdb50e7a5de698/lean/GoldbachCircleToolkit/SynchronizedGramWeightsKit.lean). Base kit: [TK/SynchronizedGramKit.lean#L64](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/SynchronizedGramKit.lean#L64) (`tilt_list`), which says that factors 1+gram v keep the form nonnegative and do not decrease the mass. [SRC]

**The precise distinction.**
- `QuadNonneg W` (base kit) means ∑ a_i a_j W_ij ≥ 0. This is positive semidefiniteness, with symmetry optional.
- `CompletelyPositive W` (PR7 L410) means W = gram v with **entrywise nonnegative** feature vectors v.
- `BoundedProfile v` (PR7 L482) means v_i(x)² ≤ μ(x) with μ ≥ 0 and ∑μ ≤ 1. For example, v = √μ·s with tests s ∈ [−1,1] against a probability μ.
- PR7 L488 shows that bounded profile makes (1+gram v)/2 completely positive, via the features (√μ ± v_i)/2. Products of such factors stay completely positive.
- `weighted_mantel` (L328) and `mass_le_two_mul_off_of_completelyPositive` (L548) say that a completely positive W keeps **at least half its mass off any symmetric triangle-free relation**.
- `cycleWeight_counterexample` (L733) gives I + (3/5)A(C₅). It is PSD with entries in [0,1] but keeps only 5/11 of its mass off C₅, so it is not completely positive.
- `mass_le_two_mul_uncut` (L248) says every cut keeps half the mass for any QuadNonneg kernel. `mass_le_card_mul_parts` (L193) gives the q-part version.

**Comparison with gram-weights.md.**
- *§1.* The halved products ∏(1+G_l)/2 use Grams of **arbitrary real unit vectors**. These are PSD and in [0,1], but in general **not** completely positive. I checked §2's own pentagon example by hand: W = (1+G)/2 for five unit vectors at angles 2πk/5 has E W = 1/2 and puts 0.2618 > 1/4 on the 5-cycle. That would contradict weighted Mantel, so W is not completely positive.
- [MINE, conditional] *§§2 and 5.* Suppose every G_l comes from tests in [−1,0,1] against a probability measure. This covers the matched product tests of §3 and the dense-set masks 1_S1_Sᵀ. Then W is completely positive. Assume also that triangle exclusion holds in **counting** form, that is, D={K≤t_n} spans o(n³) triangles, which is how §2 uses it. Then graph triangle removal followed by weighted Mantel gives E W·1{K>t_n} ≥ ½E W − o(1), **without the switching theorem** of §5: delete o(n²) pairs to make D triangle-free, and note that W ≤ 1. The constant 2⁻⁴⁰ bound for E WK in (3) still needs the pair-Gram or switching input.
- *General PSD weights.* The PR's unformalized remark gives the obstruction (see "Strongest negative result"). So §5's use of switching is necessary for general PSD W, and is not an artifact of the proof.

**Missing.** A test for whether a given local W is completely positive. In particular, Grams of unit vectors whose coordinates are *not* bounded-profile (for instance, coordinate vectors spread over many orthogonal directions) are not covered.

### 3. Hypergraph removal: the Loeb source, an explicit rate, and unequal parts

**(a) `LoebProduct.partite_hypergraph_removal`.** It is located in [google-deepmind/formal-papers, PaperLib/Combinatorics/HypergraphRegularity/PartiteSimplexRemoval.lean#L1443](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/PaperLib/Combinatorics/HypergraphRegularity/PartiteSimplexRemoval.lean#L1443), with the family version `partite_hypergraph_removal_of_family` at [#L1285](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/PaperLib/Combinatorics/HypergraphRegularity/PartiteSimplexRemoval.lean#L1285). [SRC]
- **Statement.** Fix 1 ≤ k, a nonempty family K of k-subsets of [m], and ε>0. Then there is δ>0 with the following property. Take finite nonempty parts V_1..V_m of **arbitrary, unequal sizes** and sets H_e of e-tuples. If at most δ∏_t|V_t| full assignments have every face in H, then there are D_e with |D_e| ≤ ε∏_{t∈e}|V_t| **for each face e** that kill every copy.
- This is exactly the unequal-part form with normalized per-face deletion used in [grid crosses §3](../../ramsey/grid-crosses.md) (part sizes n, n, n², n⁴), [grid five §4](../../ramsey/grid-five.md) and [record projections](../../record-projections.md).
- Wrapper with empty parts allowed: [PartiteRemoval.lean#L71](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/PaperLib/Combinatorics/HypergraphRegularity/PartiteRemoval.lean#L71) `TauCeti.UniformHypergraph.partite_removal_heterogeneous`.
- **Rate: none.** The proof goes through a Loeb ultraproduct and "Borel kernel removal", so δ is ineffective. References cited in the file: Tao 2006, and Basu–Reiher–Rödl–Schacht arXiv:2608.24740 [UNCHECKED].

**(b) The equal-part theorem with a rate.** [gdahia/HypergraphRemovalLemma, HypergraphRemovalLemma/Partite.lean#L272](https://github.com/gdahia/HypergraphRemovalLemma/blob/5c86d4a2784fb7905f72b1116f134a85814fd945/HypergraphRemovalLemma/Partite.lean#L272), `HypergraphRemovalLemma.partite_hypergraph_removal`. [SRC]
- One vertex set V serves every coordinate of J, so the parts are equal.
- Suppose each E_e depends only on the e-coordinates and at most |V|^{|J|}/ack(2|J|+10, |J|+⌈1/ε⌉) maps lie in all E_e. Then one can remove at most ε|V|^{|J|} maps from each E_e, keeping the dependence on e, so that nothing survives.
- Since the removed set is an e-cylinder, this means ≤ ε|V|^{|e|} e-tuples per face.
- It is vendored unchanged in Dugongue/MathProofs (commit `91d8f4bf30fa…`).
- The same repository also proves the **multidimensional corners theorem in finite abelian groups** with an explicit Ackermann threshold ([Corners.lean#L251](https://github.com/gdahia/HypergraphRemovalLemma/blob/5c86d4a2784fb7905f72b1116f134a85814fd945/HypergraphRemovalLemma/Corners.lean#L251)). This is relevant to Priority 1 only as an abelian three-point and multidimensional corner result. It does **not** give the four-cell inverse-step square of product steps, nor anything nonabelian.

I did **not** locate a public theorem named as the "equal-part packing theorem used in Erdős 142". Search scope: GitHub code search for `partite_hypergraph_removal`, `LoebProduct`, `Erdos142`, and "packing" within formal-papers. Erdős-142 repositories found by search contain no removal call. Statement (b) is the closest public equal-part theorem. Its packing corollary (edge-disjoint simplices ⇒ o(N^r) of them) is a one-line consequence.

**(c) [MINE] Unequal parts with the explicit rate.** This follows from (b) by a blow-up and random-section argument.
1. Let N = lcm|V_i| and clone each vertex of V_i into N/|V_i| copies. Faces become cylinders, and the normalized copy density is unchanged.
2. Apply (b) with ε/|H|. Choose one clone per original vertex, independently and uniformly.
3. Each original face tuple maps to a uniform clone tuple, since its coordinates lie in distinct parts. So the expected normalized deleted mass, summed over faces, is ≤ ε. Fix a section achieving this bound.
4. Delete the face tuples whose image is deleted. A surviving original copy would map to a surviving copy in the blow-up.

Result: per-face deletion ε∏_{t∈e}|V_t| with δ = 1/ack(2s+10, s+⌈|H|/ε⌉), where s is the number of parts. The rate is Ackermann-type, much weaker than Fox's tower bound for graphs. So it does not help [box tip transfer §7](../../ramsey/box-tip-transfer.md), which correctly avoids hypergraph removal. For A6 only the qualitative statement is needed, and (a) or (c) supplies it.

### 4. TripleCompressionKit and TwoSidedSpectralCoverKit: common two-sided compression

Sources: [TK/TripleCompressionKit.lean#L193](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/TripleCompressionKit.lean#L193) (`compression_witness`) and #L215 (`triple_compression`); definitions in [TK/ProjectionCostKit.lean#L135](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/ProjectionCostKit.lean#L135); [TK/TwoSidedSpectralCoverKit.lean#L73](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/TwoSidedSpectralCoverKit.lean#L73) (`roundCover`), #L92 (`eight`) and #L107 (`clipped_bound`). [SRC]

**Triple compression.**
- Setting: a family of complex matrices A(x) depending **linearly** on x in the unit ball of V. Put peak = sup_{‖x‖≤1} ∑_i min(σ_i(A x)², z).
- There are orthogonal projections L, R of equal rank r with rz ≤ peak. The residual satisfies ‖(I−L)A(y)(I−R)‖²_HS ≤ peak·‖y‖² **for every y simultaneously**, so adaptive choices are covered.
- With cost = z(rank L + rank R) + sup‖residual‖²_HS, the optimum lies between peak and 3·peak.

**Two-sided spectral cover.** This is a fixed-basis version. Suppose soft weights w, v ∈ [0,1] have trace budgets on 1−w and 1−v, and each table k has energy ∑ w_i v_j u_k(i,j) ≤ E_k. Then hard coordinate deletions R, C, common to all tables, cost |R|, |C| ≤ budget/(1−r). Every table's residual is ≤ E_k/(rt).

**Beneficiary.** [Averaged matching Grams §2](../../averaged-matching-grams.md) needs common finite-rank approximations at the two ends.

**Missing.**
- In the local note the projections P_i vary with the row i, and the hypothesis (3) is an **average** tail E_i λ_{k+1}(A_i).
- Triple compression needs a sup over the unit ball of the linear span. Writing a finite family as Σx_kM_k makes peak the worst coherent ℓ²-combination, which can exceed the average by the family size.
- The spectral cover needs a common basis.

So neither tool replaces §2's row-by-row construction. Each would give a common deletion only under a sup-type, common-basis hypothesis.

### 5. ConditionalMatrixTestKit: adaptive tests via Hilbert–Schmidt norms

Sources: [TK/ConditionalMatrixTestKit.lean#L148](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/ConditionalMatrixTestKit.lean#L148) (`AdaptiveTransfer.quadratic`); #L90 (`Cylinder.cylinder_bound`); #L194 (`SelectedPhase.selected`); #L430 (`SampleHS.normalized`); #L40 (`ExchangeGram.exchange_gram`). [SRC]

**Statement.** |z*Mz|² ≤ ∑_{ij}|M_ij|² for any unit z, including a z chosen after seeing M. Further results bound averaged off-diagonal tests by d·(normalized test energy), given a uniform squared-HS bound d. There are also pair-dependent conditional estimates with per-pair observed coordinates (the cylinder bound), and label-dependent tests after conditional averaging that never divide by marginal mass.

**For Priority 3's questions.**
- A common deletion that is valid for **adaptive** tests is automatic if one controls the **unnormalized Schatten-2** (Frobenius) norm, ∑|M_ij|² with no 1/n factors. A gain stated in operator norm does not transfer to adaptive unit tests this way.
- `SampleHS.normalized` divides by |S|² against a test-energy budget ≤ |S|². The fibre-size independence there is purely a normalization choice.

**Missing.** Nothing here passes from an operator-norm or cut-norm hypothesis to an HS bound. That bridge, from a dense partial Latin table to a Gram tail, is the open input.

### 6. MatchingSamplingKit: two-point laws (a caution)

Sources: [TK/MatchingSamplingKit.lean#L83](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/MatchingSamplingKit.lean#L83) (`matching_variance_le`), #L183 (`hit_pair`) and #L262 (`estimate_variance_le`). [SRC]

**Statement.**
- `matching_variance_le` takes as **hypothesis the exact pair law**. It requires E[X_iX_j] = (N+L)·[i=j] + L(1−[same row]−[same column]) with L = N/(N−1). Under it, the variance is ≤ N²/(N−1)·∑A_i², for signed A and with no independence assumption.
- The only instance proved is the affine maps x↦ax+b over a finite field (`hit_pair`), which form a sharply 2-transitive family. This needs q to be a prime power. Uniform S_N has the same pair law, but that instance is not formalized.

**Observation [MINE].** For a fixed slope a, the graphs y=ax+b (b∈F_q) are the symbol classes of the Latin square y−ax. So the uniform pair law comes from **averaging over a complete set of q−1 MOLS**.

**Negative example [MINE].** A single Latin square fails badly. Sample a uniform symbol class M_s of a full Latin square of order n. Then the estimator n·∑_{i∈M_s}A_i is unbiased, but its second moment is n∑_s(∑_{i∈M_s}A_i)². For A = 1_{M_{s₀}} the variance is ≈ n³, while the energy is n. That is a factor ≈ n worse than the kit's bound q²/(q−1)·energy ≈ n².

**Missing.** A one-sided version (a pair-law *upper* bound with nonnegative A). As stated, the kit cannot be applied to matchings drawn from the host.

**Beneficiary.** Sampling steps in [outer support](../../ramsey/outer-support.md) and [averaged matching Grams §5](../../averaged-matching-grams.md), as a warning only.

### 7. DirectedGramDeletionKit: signed retained pairs

Source: [TK/DirectedGramDeletionKit.lean#L98](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/DirectedGramDeletionKit.lean#L98) (`row_sq_le`), #L78 (`cost_le_degree`) and #L116 (`pairing_sq_le`). [SRC]

**Statement.**
- |∑_p x_p|² ≤ (signed real sum over retained off-diagonal ordered pairs) + energy + cost(D). Here cost(D) = min(√|D|·energy, √(endpoint energies)).
- A deletion D of in- and out-degree ≤ d costs ≤ d·energy.
- A weighted pairing version lets each row choose its own deletions.

**Use.** It keeps the **signs** of the kept pairs, which suits signed error terms in pair-Gram-type estimates. **Missing:** no gain over the trivial bound unless the retained signed sum is shown to be small. That is the host input.

### 8. FiniteListRecoveryKit and ListPatternSamplingKit: joint lists, with no common tip

Sources: [TK/FiniteListRecoveryKit.lean#L181](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/FiniteListRecoveryKit.lean#L181) (`pair_bound`), #L69 (`incidence_bound`) and #L150 (`intersection_bound`); [TK/ListPatternSamplingKit.lean#L154](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/450e06200c5934580546b683dfe223b770ab1c62/lean/GoldbachCircleToolkit/ListPatternSamplingKit.lean#L154) (`few_exceptions`) and #L172 (`shared_indices`). [SRC]

**Statement.**
- Johnson-type upper bounds. If words in S each hit position lists L_i at ≥k positions and pairwise agree in ≤a positions, then |S|k² ≤ (∑|L_i|)(k+(|S|−1)a).
- With separation < d: ∑_x C(hits,d) ≤ e_d(|L_i|).
- ListPatterns is Markov plus union bounds for simultaneous directed tests over list labellings, with a common index set for later batches.

**For box-tip lists.** Take positions = indices i, lists = 𝓛_i(y,u), and constant words = candidate common tips b (pairwise agreement 0). Then pair_bound reduces to double counting: #{b in ≥k lists} ≤ L·#indices/k. All of these are **upper** (packing) bounds.

**What is missing for a common tip across many indices.** A **lower** bound or concentration statement: some b lies in 𝓛_i for a positive fraction of i, with linear multiplicity. Pigeonhole gives only a 1/n fraction. No inspected tool supplies this. It is consistent with [box tip transfer §5](../../ramsey/box-tip-transfer.md): one tip per index carries only O(n⁴) occurrences.

### 9. Erdős 811 (rainbow C6): interface and certification

Sources: [Limit.lean#L768](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/blob/0f22185920aa42ae44333eb31d56ee671951e81c/Conjectures/Erdos/P811V2/Limit.lean#L768) (`TraceBound`); [#L688](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/blob/0f22185920aa42ae44333eb31d56ee671951e81c/Conjectures/Erdos/P811V2/Limit.lean#L688) (`LawSystem`); [Conclusion.lean#L13](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/blob/0f22185920aa42ae44333eb31d56ee671951e81c/Conjectures/Erdos/P811V2/Conclusion.lean#L13); [Support.lean#L649](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/blob/0f22185920aa42ae44333eb31d56ee671951e81c/Conjectures/Erdos/P811V2/Support.lean#L649). [SRC]

**Interface.** TraceBound := ∀ε μ, Laws ε μ → μ₂{p : ∑_i p(i,i) < 1/6} = 0.
- μ_k is a limit law of k-root colour profiles. A profile is the distribution over x of the word (c(x,v_1),…,c(x,v_k)) ∈ [6]^k.
- **Profile restrictions** (LawSystem fields): total mass 1; each root sees each colour with mass 1/6 (balance); projective and permutation-invariant; calibrated (reweighting by p(q·l) projects to p(q)/6); ε-mixing on every 3-set of colours (from "far from cuts"); the rectangle moment identity E p(q)p(r) = E∏_i p₂(q_i,r_i); compatible link graphs (no rainbow); first moment 1/36.
- `eventual_rainbow` combines robust closing (the cut-near case), compactness (Prokhorov, one subsequence for all arities) and TraceBound.

**How the LP replay is certified.** By kernel evaluation, `decide +kernel`, of Boolean checkers on bit-packed data.
- Packets satisfy `valid cert = true` (e.g. [LP01.lean#L20](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/blob/0f22185920aa42ae44333eb31d56ee671951e81c/Conjectures/Erdos/P811V2/LP01.lean#L20)).
- Replay files hold clause lists checked step by step, `Kj aN … = some …` in ReplayBase.
- Each certificate excludes a mask: μ₂{pairMask = m} = 0. Exclusions are chained by `final_caps`, and seven terminal anchor cases close the proof.
- The checker names are machine-obfuscated (bT, d6, Kj). I did not reconstruct the LP's human-readable form; that would be a large job.

**What survives the change to sparse repeated Latin labels.**
- Only the **compactness scaffold**, and only for finitely many statistics. One can use equality-pattern profiles, meaning the law of the coincidence partition of (c(x,v_1),…,c(x,v_k)), instead of colour words.
- The certification style also carries over.
- The mathematical content does not survive. With n labels each profile coordinate has mass 1/n → 0. In a proper (Latin) labelling, the trace statistic P_x[c(x,v₁)=c(x,v₂)] is identically zero. The balance, calibration and rectangle identities rely on six balanced colours.

**Beneficiary:** none directly.

### 10. Fon-Der-Flaass bound and BipartiteCommonNeighborhood

**Fon-Der-Flaass** ([TargetFonDerFlaassConjecture.lean](https://github.com/OurGoldbachProofs/fon-der-flaass-bound/blob/d68b087186f323d5e7e458e5e42547ffae2eaf9e/Conjectures/TuranHypergraphs/TargetFonDerFlaassConjecture.lean); [CoordTwin.lean#L21](https://github.com/OurGoldbachProofs/fon-der-flaass-bound/blob/d68b087186f323d5e7e458e5e42547ffae2eaf9e/Conjectures/TuranHypergraphs/TargetFonDerFlaassConjecture/CoordTwin.lean#L21)). [SRC]
- Statement: an exact finite bound on 3n vertices, 2|F(G)| ≤ n²(5n−3), for oriented graphs with no induced directed C₄.
- Method: Zykov-type **coordinate copying**. `coord_two_convex` shows the objective is convex in twin moves, so a maximizer is "flat" (`coord_best_flat`). This is followed by cloning and a Ferrers-shape reduction.
- It needs the constraint to be preserved when one vertex copies another's adjacencies. Copying a row of a partial Latin table violates column uniqueness. So no compression or stability step transfers.

**BipartiteCommonNeighborhood** ([BCN.lean#L146](https://github.com/OurGoldbachProofs/hypergraph-matching-tools/blob/10785dc0ff17c0b869a70626ed48739b3192ea14/HypergraphTools/BipartiteCommonNeighborhood.lean#L146)). [SRC]
- Setting: G a finite **additive group** (translation is used essentially through the marginalization at #L120) and g ≥ 0 with mean 1.
- **The actual L² hypothesis** is E_z d(z)² ≤ C, where d(z) = E_w ∏_{i≤r} g(z_i+w). That is a bound on the r-th moment of the autocorrelation of g.
- Conclusion: E_{z,w}∏_j∏_{i∈S_j} g(z_i+w_j) ≥ (2s)^{−s}/(4C), independent of |G|.
- The dependence on the group is only through Cayley structure (z_i+w_j). It covers group-based Latin tables but **not general partial Latin tables**. For sparse g (density 1/n), C grows like n^r, so the bound is vacuous.

### 11. PRs 1017 and 1020

From the catalog summaries at the pinned heads: partition ranks, Pfaffians, rectangular ratios, representation filtrations, trace rigidity, tensor centralizers. **No result applicable** to the local notes was found. I did not read the Lean.

## Strongest negative result

Positive semidefiniteness alone gives **no constant share** off a triangle-free relation. Take Alon's triangle-free d-regular pseudorandom graph, which has smallest eigenvalue −μ with μ=Θ(√d), and set W = I + A/μ. It is PSD with entries in [0,1], but only μ/(μ+d) → 0 of its mass lies off the edges.
- Source: an unformalized remark in PR 1007's attribution card. I rechecked the arithmetic; Alon's spectrum is [UNCHECKED here].
- Consequence: for general PSD weights in [gram-weights §§2,5](../../ramsey/gram-weights.md), triangle exclusion plus removal cannot replace the switching or spectral input.
- Only completely positive (for example bounded-profile test) weights get the ½ share from triangle exclusion (§2 above).
- Runner-up: no inspected tool gives a common tip across many indices (§8).

## Gaps and conflicts

- PR 1007 is self-authored and unmerged. Treat it as a formalization of finite steps only, not as an audit.
- The Erdős-142 "equal-part packing theorem" was not located under that name (search scope in §3).
- The checker semantics of the 811 LP replay were not decoded.
- I did not compile anything.
