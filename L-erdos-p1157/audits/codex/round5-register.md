# Round 5 audit register

Local review on 2026-12-29. Starting checkpoints were [Ramsey 814](../../ramsey/progress.md) and [BES §12.482](../../attack-log.md). The review also covers the group arguments recorded through BES §12.486 and named portions of the concurrent unnumbered Ramsey drafts. The entries below specify the scope. This is a set of independent mathematical checks, with finite tests where useful. No formal certification, external peer review or priority determination is claimed.

## Follow-up after the literature round

* [Four-position theorem](round5-four-hit.md). The lifting, complex perturbation, pinned second moment and removal argument pass local review. This strengthens the bounded-product four-edge result to **any fixed positive density** in a specified orientation, also giving the single-set count in bounded Steiner products. The host order bound remains fixed. No arbitrary-host BES conclusion follows.
* [Review of all five tracks](round5-literature.md). Includes the higher-arity result under pairwise connectivity after removing duplicate slots, the sharper separable estimate, the group-box repair and the embedding obstruction. [Independent tests](round5-literature.py) cover 576 pinned-law identities and 2,247 sail examples.
* [Sail correction and improvement](round5-sails.md). Track 05's finite substitution loses a factor of three. A degree-weighted argument gives the stronger sufficient coverage \(58/59\) for two colours. The statements below describe the earlier audit before this literature handover.

## What to read first

1. [Full matching estimate](round5-transport.md). This is the shortest new argument here. Under exact full transport, one incident shadow of operator error \(\alpha_X\) and active flip error \(\beta\) give
   \[
      \|D\|^2\le6\alpha_X+2\sqrt{2\beta},\qquad
      \|D\|\le3(\alpha_X+\beta)^{1/4}.
   \]
   The proof takes a real part after averaging the full matchings. It also bounds the squared \(L^\infty\)-to-\(L^2\) norm by \(6\alpha+2\beta+12\eta\) for the mean Hamming error in averaged flips (13). A separate [group proof](round5-group-operator.md) checks the mixed term via Bessel. Neither estimate supplies the two-colour input.
2. [Finite group tables](round5-groups.md). I found no gap in the new three-pivot, tripartite two-colour argument or the resulting strict half gap conditional on the stated external inputs. This includes the order of the middle representation, simultaneous equality spaces, one-row restriction before the two-row comparison, and the final quotient. The note gives a smaller cube test. [Reconstruction](round5-reconstruction.md) verifies the partial-table criterion with its actual coverage tests. Without either further test, the reconstruction in §4 still allows multiplicity two. The progression alternative is conditional.
3. [Return comparison and two completions](round5-returns.md). The four-slot estimate works on separated tests. The proof needs the distinction between an actual and a freshly sampled pivot. Section 3 improves the conditional same-set bound from \(\nu(S)^{2b}\) to \(\nu(S)^b\) for \(b\ge2\). [Mixed restrictions](round5-scope.md) explains why the final limiting argument works without uniformity in small positive support points.

## Coverage of the original priorities

| Draft family | Scope checked and conclusion |
|---|---|
| [Counts and lifts](round5-products.md) | Triangle products §§1–5,8. No gap found in the six-and-higher count, four- and five-edge density equivalences or four-block palette equivalence. Added an exact weighted four-count and an explicit five-count inequality after pruning. |
| [Fixed palettes](round5-orbits.md) | Row orbits §§1–6 with parallel fillings and the small-factor schedule. The active multiplicities are independent of the number of profile colours. The same-colour conclusions hold under the named inputs. |
| [Common analytic input](round5-operators.md) | Twisted local projections, tensorization, low-degree vertex estimates and Fourier conditioning for fixed orders. Includes a concrete separable majorant. This dependency is shared by the two completions. |
| [Bounded-product proof](round5-phases.md) | Product phases §§1–7 and the low-degree and skew estimates. No gap found for bounded full products using all three pivots. The [finite filling theorem](https://arxiv.org/pdf/2612.30251#page=2) was checked at statement level. |
| [Histograms and masks](round5-returns.md) | Ramsey 809–812 and BES §12.481. No gap found at the indicated fixed complexities and iterated limits. The bounded single-orientation statement and the mixed three-orientation statement have different hypotheses. |
| [Subsquare and near-closure arguments](round5-scope.md) | BES §§12.480–482 and phase masks §§4–5. The bounded-part repair and the mixed near-closure proof work with the fixed floor on ambient vertex density. The mixed comparison needs both kinds of errors. |

These are results for structured hosts, palette counts or equivalences. The review does not give a strict half gap on arbitrary partial Latin tables, an arbitrary-density four-edge theorem, or the general BES conjecture.

## Resource checks

I compared the following public toolkit statements with the hypotheses of this round. This is an interface check, with no Lean replay in this round.

* [FiniteProductCoupling](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/ca39071f38/lean/GoldbachCircleToolkit/FiniteProductCoupling.lean) gives a Latin coupling with at most \(d\) missing vertices per side and \(7d\le N\). This allows nearly complete vertex restrictions. A positive fixed density floor or a ternary class does not imply the three size hypotheses.
* [MultinomialModeKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/ca39071f38/lean/GoldbachCircleToolkit/MultinomialModeKit.lean) gives a polynomial lower bound \((n+1)^{-|S|}\) at the integral mean. This alone cannot justify a positive return probability independent of word length. The weighted statement retains an explicit weight ratio.
* [CouplingReuseKit](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/ca39071f38/lean/GoldbachCircleToolkit/CouplingReuseKit.lean) requires exact row and column sums and two further weighted cancellation identities for the swap bound. Separated-test approximation of the two ends does not supply these identities. For example, on two fair bits the identical and independent couplings have the same marginals but different conditional means of the second bit.
* The earlier excerpt for the research-desk result bg299_latin_defects was incomplete. I used no unstated clause from it. The [previous check](round4-tools-review.md) of three corner statements is separate. The [round 5 literature task](../../literature/round5/README.md) handles the broader source and release search.

## Reproducibility

All three independent Python files use the standard library with assertions enabled. All passed locally.

* [Counts and the plane](round5-finite.py) checks 11,776 order-three partial tables exhaustively, 80 order-four examples, nine product tests, 680 trims, three systems of order 21 and 19,683 plane signs.
* [Group matrices](round5-groups.py) checks the rational nullities for eight groups, 1,728 ordered identities and 156 direct signed evaluations in the tetrahedral representation.
* [Full transport](round5-transport.py) checks the averaging identity and discrepancy accounting for 1,600 tests across both orientations, including two hosts with positive transport defect.

## Remaining work for a future audit

* Independently challenge (A) and (B) of the new [full matching estimate](round5-transport.md). The crucial hypothesis to preserve in any attempted extension is the full average over all host matchings.
* The later [exact](../../ramsey/exact-histograms.md) and [weighted](../../ramsey/weighted-histograms.md) return drafts need their own checks. The fixed-order proof above does not automatically pass to growing constraints.
* The class-proportion step of [sparse fibres](../../ramsey/sparse-fibres.md) and the group crossing calculation were inspected. The full fixed-base selection, Boolean period and hybrid inverse chain still need a separate audit. Other outstanding extensions include product phases §§8–10, later phase-mask families and the positive examples of doubled rows §3.
* [Exponential stability](../../exponential-stability.md), [paired budget](../../paired-budget.md) and [quadratic refinement](../../quadratic-refinement.md) remain outside this priority round. No inference about their correctness follows from the audits above.
