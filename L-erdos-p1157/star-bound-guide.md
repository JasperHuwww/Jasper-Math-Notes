# Complete bipartite star colourings and the third BES test

Research guide to [log §§12.710–719](attack-log.md), 2026-12-30. These are local hand arguments and finite checks, without a publication, priority or formal verification claim.

## Results and dependencies

| Conclusion | Input |
|---|---|
| $\chi'_{\rm star}(K_{16,16})=31$ | [Star factorization §§1–3](star-factorization.md). Direct proof on two copies of binary three-space. |
| At $2n-1$ colours a perfect colour forces a signed one-factorization, and conversely | [Star factorization §§2,4](star-factorization.md). The sign test is odd on two projections of a symmetric Latin table. |
| A perfect colour is necessary at the bound for all sufficiently large $n$ | [Star defects §§1–6](star-defects.md). Cubic moment, degree concentration and a four-column contradiction. No effective cutoff used. |
| A perfect colour is necessary at the bound through $n=16$ | [Star prices](star-prices.md). Uses only the finite identities of the preceding note. |
| The indices at 12 and 14 are at least 24 and 28, respectively | Finite defect bounds, [tournament enumeration](star-factorization.md) at 12 and Hadamard divisibility at 14. |
| The optimum at 16 is unique up to relabelling | Finite defect bounds, tournament enumeration and [simultaneous transports](star-orbits.md). |
| Every complete ambient Latin table retaining the explicit signed subsystem of order 16 under a single odd signing has $n\equiv16\bmod 8192$ | [Star orbits §§1–2](star-orbits.md). Three signed permutation products suffice. |
| The largest free mark in the optimum at eight has size 42. Every free mark in the optimum at sixteen has size at most 165. | [Star marks](star-marks.md). The upper bound at sixteen is not claimed sharp. |

## Interface with BES

A bipartite face of a linear tripartite system records an edge for each triple, with the third point as its colour. Star edge-colouring excludes two orientations of a witness. The remaining orientation requires every four-cycle to be rainbow. In particular the entire 31-colour board has 960 witnesses on exactly seven points. The mark problem asks how many cells can be retained without completing any of these rectangles.

Even a sequence at $2n-1$ colours with $n$ unbounded would address only the star part. For BES it would additionally require positive-density free marks. Conversely the absence of such a sequence would leave the partial faces and larger linear palettes open. The [weighted column tests](column-results.md) are a separate route to the unrestricted problem.

## Checks

The [factorization checker](code/check_codex_star_factorization.py) generates the normalized cores and validates the direct formula by bicoloured components. The [orbit checker](code/check_codex_star_orbits.py) tests the three words, their diagonal span and the finite transports. The [defect checker](code/check_codex_star_defects.py) tests the identities including on refinements with excess colours. The [price search](code/check_codex_star_twelve.py) and [second evaluator](code/check_codex_star_prices.py) use distinct spectrum and list generation routines. The second evaluator takes only the prices and claimed bound from the first routine. The [C++ mark search](code/check_codex_star_marks.cpp) checks hitting sets and disjoint certificates in the remaining quadrants. Its one-extra-argument mode enumerates the maximum marks, and with a second extra argument it checks the transposed eight-board.

The main unresolved structural issue in this branch is whether signed one-factorizations satisfying the two tests (2) in star factorization exist in unbounded order. Neither the rank obstruction to the explicit formula nor the extension obstruction for the signed subsystem applies to a putative family avoiding that subsystem.
