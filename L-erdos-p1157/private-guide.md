# Private tests near the half-density cap

Local research checkpoint, 2027-01-01. The arguments below are provisional hand proofs. They use the local [half cap](half-cap.md), elementary finite-dimensional arguments and limiting Hilbert spaces. No formal certification, external submission or priority claim.

## 1. Main statements

Let $M$ be an arbitrary partial Latin table of order $n$ and density tending to $1/2$, with $o(n^3)$ unordered witnesses of four entries on at most seven vertices. Use $f(x,y)=2\,1_{\rm occupied}(x,y)-1$. All assertions permit a common arbitrary bounded multiplier on the tested columns. The maps used in a row may be chosen after seeing that multiplier.

* [Private quotients §§1,7,8](private-quotients.md). At each row $x$ choose a bounded finite Latin quotient of the actual entries. In mean over rows, $f$ has vanishing correlation with **every function of the selected column name**. The allowed name function also depends on the row. Approximate charts suffice under two mean error bounds, global and on their own row. One can give just three finite pair-to-third predictors, without specifying the Latin operations.
* [Private phases §§1–5](private-phases.md). The same correlation conclusion holds for row-dependent unit phases $A^x(u),B^x(v),C^x(z)$ with product near one on the actual entries globally and on the chosen row. In particular any common additive label $t(y)$ belonging to a global approximate equation $s(x)+t(y)+r(z)=0$ can be split as $p+(t(y)-p)$ with $p$ uniform. Occupation has asymptotic mean half against **any product** of tests on $(x,p),(x,t(y)-p),(y,p)$, in additive error. There is no density or order assumption in the label group.
* [Matching parallelograms §§2–4](matching-parallelograms.md). For an arbitrary abelian labelling by a bijection, no global equation is required if the additive energies of the two-matching graphs are small enough. A failure forces a bounded list of reference matchings predicting the chosen row frequencies up to bounded lists on almost all of the specified high-bias incidences. This last assertion is necessary, with no inverse classification.
* [Adaptive characters](adaptive-characters.md) and [finite reading transport](finite-reading-transport.md) treat abelian and bounded-exponent nonabelian splitting respectively when the matchings have suitable group coordinates. Here no equation involving the third part is required. Partial matching domains and pivot-dependent linear parts are allowed. The finite-group reading assertion itself permits unbounded exponents.
* [Phase transport](phase-transport.md) gives a separate criterion for general sets of phases with a cut dichotomy for their ratios and bounded-type transitions. It includes a bicharacter application.

The statements make no assertion that arbitrary zero-count examples would have density approaching $1/2$, or that they would supply a biased private test. The step to BES at arbitrary fixed positive density is open. The qualitative [moving glue](ramsey/moving-glue.md) holds for more general splittings and at other densities. The quantitative conclusions here use different assumptions.

## 2. Reading path and points to check

1. [Compact diagonal §§1–7](compact-diagonal.md) transfers a relation of two compact kernels from a matching square to the actual diagonal. The comparison can be restricted at its first argument. Gaussian distance kernels are rescaled to have row sums one, which preserves positivity. On each bad set use the smaller of the two scalings. This compares the two smoothing costs on singularly coupled points without a rate of compact approximation.
2. [Adaptive characters §§2–5](adaptive-characters.md) describes the Hilbert-space convention and the local lists. Coverage uses **all** positive weights before thresholding, and only the retained list is summed. The representatives of the sum require an extra typicality test. The diagonal comparison is applied to fixed listed kernels.
3. [Finite reading classes](finite-reading-classes.md) and [finite reading transport §§2–4](finite-reading-transport.md) give the finite-output version using the least nonzero conditional size and an actual permutation of names. [Private quotients §§2–5](private-quotients.md) builds the corresponding congruences from joint images of charts on a partial table. Its §7 separates the three budgets on a typical pivot and checks the principal joint name at a prescribed input.
4. [Private phases §§2–4](private-phases.md) instead uses the three-product relation on the table and the dichotomy of phase means. At a matched pair the fixed comparison chart can depend on the pivot but is fixed on each unary piece. Its global error then controls the required average local error. This is the unbounded-alphabet branch.

## 3. Finite checks

The checks test finite steps and negative controls. They do not prove the limiting selection or the full assertions.

* [Phase transport checker](code/check_codex_phase_transport.py) tested 5,664 positive-kernel subset bounds, 5,604 entropy comparisons, 768 rotated distances, 32 scaling comparisons, 93,312 transports on $S_3^2$, 803 conditional bijections, 246 proper quotient cases and 6,652 cyclic splitting identities. Reversing offset order failed 46,656 times. Omitting the anti-isomorphism correction failed 15,552 times.
* [Quotient checker](code/check_codex_private_quotients.py) tested 27 congruences on four tables including a nonassociative loop, 897 commutation tests, 4,275 joint order triples and 1,404 smaller-block cases. It also checked the thinned comparison on 45 boards and the fourth moments on 2,640 pivot pairs. Altering the chosen row's own name gives 336 failures at the diagonal even though each chart has defect fraction $1/n$.
* [Private phase checker](code/check_codex_private_phases.py) tested 30,455 phase ratios including 2,375 diagonal substitutions, 2,327 degree bounds, 1,264 convolutions with nonuniform labels and 32 split inequalities. The conjugation negative control failed on every sampled ratio.

## 4. Separate review

The [shifted-plane check](shifted-planes-check.md) concerns only the last comparison in the separate Ramsey draft. Its high-$p$ scalar branch can dispense with the additional bound $v\le a$. No result here uses that draft.
