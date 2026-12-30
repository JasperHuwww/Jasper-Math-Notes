# Erdős #1109 — sharp local slicing and common Gaussian laws, rows 303–307

Follow-up for rows 308–313 in [the dimension and integrated energy handoff](HANDOFF-dimension-codex.md). It refines the bounded remainder below and adds an arithmetic inverse statement.

2026-12-27. Local proof drafts. This continues [the exact-lift handoff](HANDOFF-lift-walks-codex.md). The sparse Sidon problem and the polylogarithmic upper bound remain open. No ProofMesh operation by this session for these rows.

## Main size result

Assume every sum from $A\subseteq[1,N]$, including each double, is squarefree. Let $M=|A|\ge1$, $\ell=\log\log(2N)$ and $c_*=\log(3\sqrt3/4)$. The current upper estimate in the local notes is
$$
 \frac{\log M}{\log N}\le
 \frac8{11}
 -\frac{4c_*}{121\ell}
 -\frac{c_*\log\log\ell}{121\ell^2}
 +O(\ell^{-2}).
$$
The two constants are approximately $0.00864873$ and $0.00216218$. The last displayed logarithm in the numerator is a fourfold iterated logarithm of $2N$. This does not give a fixed exponent below $8/11$.

For verification, read the following in order.

1. [Three-prime energy alternative](three-prime-energy.md), (2). The bound $M^{11}\ll N^8 L^{36} E(A)/M^3$ for $M\ge N^{7/10}L^4$, $L=\log(2N)$, is the dense input. Its local counting argument and the separate AI check were recorded in [the earlier handoff](HANDOFF-eight-eleven-codex.md).
2. [Sharp slicing](sharp-slicing.md). With support on at most half the classes modulo $p^2$, and maximum first-residue mass $\nu$, the four-variable energy of $\mu^{3/4}$ is at most $\kappa+O(\nu^{3/4})$, $\kappa=4/(3\sqrt3)$. This uses the largest actual fibre in the truncated convolution estimate, then comparison with centred intervals and an explicit heat-flow calculation. Applying the induction of [Cinna Davis, §§1–2](https://itsdavis.com/solved-conjectures/results/erdos-1109-squarefree-sumsets/slicing/) gives the first correction coefficient alone.
3. [Compactness in the common-law note, §4](sharp-slicing-inverse.md). For the sharper size proof only the single-prime compactness and width statement in this section is needed. It follows from a vanishing cap, asymptotic equality in the sharp bound and the finite tilted energy lower bound. It has no dependency on the existence of an integer population near the new estimate.
4. [Next term, §§1–9](sharp-slicing-next-term.md). The local exponent at the transition of $\mathcal E(\mu^{(3-\beta)/4})$ past one is $c_* /(2u-\tfrac12\log\log u)+O(u^{-2})$, $u=\log p$, with a sufficiently small fixed cap. The lower side uses the projected first-residue bound to exclude macroscopic fibres, a scale split to avoid uncontrolled tiny errors, and a quantitative heat-flow argument on a compact support. An energy tail bound for the sorted real model in §8 reduces the final error to $O(u^{-2})$. Local truncated Gaussians centred away from their reflections give matching examples. For the global induction use a sufficiently large fixed multiple of $L$ as the slicing scale. The local examples do not assert sharpness for a common set of integers.

## Inverse results and the two regimes

* [General joint inverse](gaussian-endpoints.md). For $E(A)=M^{3-o(1)}$, maximize the weighted energy with an $\ell^r$ normalization, $r$ approaching $4/3$ from above. Its optimizing vertex probability is the common marginal of a law on actual additive quadruples. That law satisfies (3) there. The most useful short argument is §§3–4. Translate a Gaussian kernel by each endpoint and integrate the four-linear inequality on the equation hyperplane. Exact equality in real Young is forced in the limit. Every fixed number of tight real coordinates respecting the equation up to a vanishing error then has a jointly Gaussian limit along subsequences. The block covariance is $(4/3)P_H\otimes\Sigma$, allowing singular $\Sigma$. A compactification and the shortest interval with mass $3/4$ give a nondegenerate normalization of the real integer coordinate. The proof does not give this assertion for the uniform law on $A$.
* [Near the first correction coefficient](sharp-slicing-inverse.md). This uses the stronger size hypothesis (1) there. It remains consistent with the new size bound because its $o(1/\ell)$ tolerance includes the second correction. The optimizing weights are chosen once before all primes. At most a vanishing proportion of primes in $(Y,2Y]$ are exceptional when $Y/L\to\infty$ and $\log Y/\ell\to1$. Sorted level sets have the real Gaussian profile and their arithmetic differences have nearly triangular representation counts. This forces many primitive Fourier peaks of modulus arbitrarily close to one.
* [Restoring the arithmetic order](sharp-slicing-arithmetic.md). Use one primitive peak to lift the popular differences to short integer intervals. Ratios of near-exact doubling, uniqueness of the common step and maximality of the mixed interval counts then give one affine coordinate $[a_p x-b_p]_{p^2}/s_p$ per prime. In that coordinate the actual law is close in total variation to a discrete Gaussian at scale $s_p=p^{2-o(1)}=o(p^2)$. First residues are nearly uniform. Formula (6) provides actual lower bounds at individual sums modulo $p^2$ via thinning. There are $\gg s_p/p$ populated second digits at opposite first residues. The forbidden zero forces $|[2b_p]_{p^2}|/s_p\to\infty$. The arithmetic lifts and normalized integer may be used together in the general joint inverse. The common shift has variance $4/3$ times the marginal variance in the limit, thus $2/3$ for the convention $g(u)=\pi^{-1/2}\exp(-u^2)$.

## Checks and boundaries

* [SharpSlicing.lean](SharpSlicing.lean) checks the finite truncated convolution bound (4) including the generating-difference argument, both branches of the transform, and specialization to $p^2$. Local Lean 4.36.0 reported only propext, Classical.choice and Quot.sound for `P1109.SharpSlicing.prime_square_trunc`. The analytic proofs and final number-theoretic estimates have not been formally verified.
* [Sharp slicing regression](code/check_sharp_slicing.py) exhausts 261,121 ordered pairs of nonempty subsets modulo 9. There were 2,400 random four-set tests, 2,400 whole-coset checks, 3,060 interval size tests, 30 tilted Gaussians and five exponent expansion checks. Ten of the random examples exceeded the uncorrected real comparison. The subgroup error matters.
* [Endpoint regression](code/check_gaussian_endpoints.py) checked 7,908 progression-step comparisons, 16,237 integer progression tests, 10,534 weighted quadruples and 133 second digits. The exact covariance check caught an initial variance normalization mistake in the prime-lift write-up. It was corrected and the tests passed.
* The separate AI auditor reported no substantive gap in the original [sharp slicing](sharp-slicing.md), independently ran the Lean file and initial regression, and also identified a related concentration argument at the full group scale. This is separate from checking all later arguments. No human review, complete formalization or claim of priority.

## Next arithmetic tasks

1. Understand simultaneous displaced Gaussian lifts. All phases belong to one integer coordinate and all four endpoints share one shift law. The block covariance allows correlations. The model at one prime cannot force the zero second digit. A useful next test would compare different primes using the actual carry in $[a_p x-b_p]_{p^2}$ and control how many of the lifted coordinates can be almost linearly dependent.
2. Seek a statement in a growing number of coordinates with an explicit error. The limiting Gaussian argument presently takes fixed dimension and tight projections. An unproved high-dimensional independence assumption would destroy the point of the reduction.
3. The disjoint-lift path criterion remains in [the previous handoff](HANDOFF-lift-walks-codex.md). Its sparse regime has $E(A)\asymp M^2$, incompatible with the energy hypothesis here. The inverse theorem supplies a coarse opposite-residue result in the dense near-extremal regime only. For the sparse direction, a natural separate input is a weighted criterion for common real coordinates on a family of selected paths with a different coupling. No such input is assumed.

