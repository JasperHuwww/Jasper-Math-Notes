# Round 6 independent proof audit

2026-12-30. Closing scope for this pass is Ramsey 1087 plus local sails §11, and BES §12.709. The [literature brief](../../literature/round6/README.md) is a separate assignment. This is a local audit. No source draft edits, remote verification, submission or priority assessment.

## Main findings

* [Pinned path test, §6](round6-shadow.md). The stated \(10^{-30}\) works. Direct summation of the diagonal tent with 2000 shared fresh columns gives \(c_*=10^{-20}\) by the same proof with revised parameters. Under zero count the deletion cost is at most \(8\cdot10^{20}\Gamma/d\). A spread path law still has to be produced at the same weights.
* [Ambient profile, §3](round6-ambient.md). A two-strip charge with explicit overlap subtraction improves \(479107/2400000\) to \(97987/495000\). The coefficient applies on the positive part under the small-loss hypothesis, and on the whole ground set at \(d_0=1/2\).
* [Exact strips](round6-transfer.md). The new equivalences are conditional constructions starting from failure of BES. Prescribing logarithmic independent lists alone can leave a dense problem on other groups. There is no unconditional dense free input.
* [Arbitrary finite arity](round6-hitting.md). The algebraic lifting was independently replayed locally in Lean. The analytic implication, varying column laws and one-sided comparison pass the hand check under the cited inputs. The overlap with external work remains a separate question.
* [Two-colour Latin and sixteen-colour STS](round6-stars.md). The exact transverse counts, full-system exception budget and recursive gluing pass the checks. [All-order designs](round6-designs.md) covers the order adjustment, larger block sizes and fixed anchors. For \(t>2\) empty common intersection is a genuine obstruction to the naive extension.
* [Latin constructions](round6-latin.md). The cyclic example excludes six-point witnesses in the unchanged marks. The lower comparison at the same host scale follows from matched slices. The binary compression and independent factors give the asserted logarithmic improvements.
* [Private readings](round6-sails.md). A marked selector of density \(5/16\) in the difference alphabet is compatible with the more restrictive simultaneous colouring results. The four-colour sail proof depends on the reading hypotheses. Pairwise independence alone fails. The change of conditioning in local sails §11 allows prediction of just the colour under the positive box assumption.

## Reproducibility and boundaries

The new checkers use only the Python standard library, with assertions enabled. [Star samples and enumeration](round6-stars.py), [pinned rational certificate](round6-pins.py), [ambient certificate](round6-ambient.py) and [cyclic group-level transfer](round6-transfer.py) can each be run independently. They check finite parts and scalar arithmetic. The arguments in the notes are needed to pass to general systems. The formal replay covers the four statements listed in [the algebraic audit](round6-hitting.md), with the standard three axioms. The two revised numerical bounds are local hand deductions supported by the exact certificates. They have not been independently formalized.

For future review, prioritize genuinely new extraction or obstruction results after this checkpoint. The full proofs of cited external theorems, later optimality sections of compressed stars, the separate digit variants, and the final fixed-phase or shared-frequency inputs to middle private §6 were outside this pass. The established half-cap bound is used as an input. General BES existence, the gap between positive and negative STS palettes and unanchored higher-strength counts remain separate questions.
