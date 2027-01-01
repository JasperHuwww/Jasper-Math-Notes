# Round 7 handover for Ramsey and BES(7,4)

1 Jan 2027. Public-source review and provisional hand deductions. No priority claim or verification of the full local arguments. Links below lead to the five track reports and the primary evidence.

## Corrections before use

* **[SOURCE]** Sticker's [June 2012 thesis, §5.3, printed pp. 120–121](https://biblio.ugent.be/publication/4337100) needs PDF pages [130](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=130) and [131](https://backoffice.biblio.ugent.be/download/4337100/8642807#page=131). The anchor 132 in [defects §3](../../ramsey/horizontal-defects.md) and progress 1206 lands in §5.4. The table values used locally are correct. Kopparty's [2017 Weil notes, pp. 8–9](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=8) and [p. 11](https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F13/weil.pdf#page=11) give the explicit root-count constant. Page 5 alone gives big-O. The conjecture numbers are those of [Anil Kumar–Prajapati v3, 8 Nov 2026, p. 27](https://arxiv.org/pdf/1601.04133v3#page=27).
* **[OBSTRUCTION]** [Keevash–Staden, JEMS 27 (2025), Lemma 2.8, p. 1790](https://ems.press/content/serial-article-files/50361#page=22) prints the same exponent for a pinned-test bound and the relative tolerance. I rechecked the typeset formula. The disjoint stars and random linear test in [packing §1](03-packing.md) contradict that combination for a single distribution working for each admissible test. This warning concerns the literal quantitative lemma. No conclusion about the main theorem is drawn.

## Ranked findings

### 1. [CONDITIONAL] A shorter independence route for large primes

[Geometry §§2–5](01-geometry.md) → [polar pairs](../../ramsey/horizontal-polar-pairs.md), [percent](../../ramsey/horizontal-percent.md) and [finite §1](../../ramsey/horizontal-finite.md).

The [27 Dec 2026 supplement, 46eb1ef, Theorem and “Pairs of polar lines”](https://github.com/1337isnot1337/solved-conjectures/blob/46eb1ef251b0e21740e82571f1144ce4af647f86/results/tallini-partial-ovoids/density.md) gives $q^2+1-2q^{3/2}/9$ for odd prime powers $q\ge10^6$. I rechecked the statement and the exact vacant-pair identity. The review trail is internal. The bound covers neither $.99p^2$ independence nor $>10^{-5}p^3$ unordered distinct perpendicular pairs at the specified size.

For independence only, the identity and deficit moments give $>.37p^3$ admissible sections. **It suffices to find $.5002p$ points on a nonsingular conic** in the planar regime $p+2-.011p\le |S|\le p+2$, $h\le .00008p^2$. The secant count then yields $>.988p$ on it. Two sections sharing a marked isotropic line and a degree-four character sum finish the contradiction. The seed remains unproved here. Positive pair counts require additional control.

I also checked the actual Sticker pages. Each size in the ranges 15–18 at 17, 17–20 at 19 and 21–24 at 23 has one projective class of **all** arcs. The enumeration was not rerun. [Ball–Lavrauw v4, 4 Apr 2018, Thm 1, p. 2](https://arxiv.org/pdf/1705.10940v4#page=2) removes this dependency for $(23,56)$ alone among the four applications. [Blokhuis–Mazzocca v1, 23 Nov 2009, Prop. 7, p. 4](https://arxiv.org/pdf/0911.4370#page=4) independently gives the zero-deficit weight floor.

### 2. [DEDUCTION] Reduce the affine dimension twice

[Horizontal §§1–3](02-horizontal.md) → [finite §6](../../ramsey/horizontal-finite.md) and [audit (A)](../../audits/codex/round7-bottlenecks.md).

I checked [Hubička–Konečný–Todorčević v1, 24 Dec 2026, Thm 1.1 and Obs 2.1, pp. 1–2](https://arxiv.org/pdf/2612.40705#page=2) and the [DHJ source, a7d4063, `multidimensional_densityHalesJewett`](https://github.com/janhubicka/lean-density-hales-jewett/blob/a7d4063edf08a38c14c5c45460ce25e446874b4b/DensityHalesJewett/Corollaries.lean#L44-L61). The following reduction needs only a valid line length $L$. Repeat each basis vector $p-1$ times to avoid zero subsums. With alphabet $p^M$ this costs $\max(M,\lceil L(p^M,\epsilon)/(p-1)\rceil)$. Alternatively count full lines on parallel small flats and quotient by one winning direction at a time. At alphabet $p$ this costs $\max_{i<M}(i+h_i)$ with $h_i=\lceil L(p,\epsilon_i/2)/(p-1)\rceil$ and the density update in §2. It never exceeds the old block sum for the same monotone bound.

Apply first at $p^{-48}/4$ in 1208, then at the chosen slack in (A). The bound remains linear in $(x-b^j-j\epsilon)_+$ with degree $p^K-1$. The numerical dimensions remain enormous. $K=M$ cannot hold in full generality, already at $M=1$. The common-environment Fourier and collision tests in §4 quantify the record error. Uniform restriction costs for actual four positions remain missing.

### 3. [DEDUCTION] An exact witness test with board errors

[Original arms §§2–5](04-original-arms.md) → [composition §7](../../crossing-composition.md) and [profiles](../../crossing-profiles.md).

I rechecked [Cavenagh–Drápal–Hämäläinen v2, 8 Mar 2008, Def. 2.3, p. 4](https://arxiv.org/pdf/0704.1730v2#page=4) and [Wu–Peng v3.0.0, 11 Dec 2026, Appendix A, p. 14](https://zenodo.org/records/25067086/files/main.pdf?download=1#page=14). The first gives the three pair-preserving permutations in the exact case. The second excludes six pairs around a loose triangle. Three of these exclusions have content in the tripartite setting.

Write $2r$ for the symmetric board difference between $M$ and $A$. Complete the $r$ missing pair matches arbitrarily. In every permutation orbit of a free $M$ the Euler characteristic and long-cycle excess satisfy $3\chi_O+L_O\le5r_O/2$. Thus **more than $r/3$ spherical components in any one completion force an actual witness**. The error charge is a new hand deduction. The current assumptions give no known lower bound on the number of such components. The same report gives an exact integer completion test and a pair-cylinder obstruction to changing the ambient majorant. The three-stars example still has witnesses and rules out the universal two-original-arm transfer.

### 4. [DEDUCTION] Preserve choices at the same original cell

[Packing §§2–4](03-packing.md) → [catalogue](../../crossing-catalogue.md), [uniform shifts](../../crossing-uniform.md) and [integrals](../../crossing-integrals.md).

I rechecked [Ehard–Glock–Joos v1, 23 July 2019, Thm 1.2, p. 3](https://arxiv.org/pdf/1907.09946v1#page=3). Even granting a parallel-edge conversion, the displayed orbit parameters give a log-family allowance $n^{1/(10000k^9)}$. The intended regime includes log-family size $n$. I found no external replacement for the entire catalogue.

Under the local nibble estimates, attach distinct capacity vertices to one original cell, bound each slot's incident test mass and evaluate the selected incident edges jointly. The drift over one round is $O((\alpha^2+\xi_t)N)$ and the same linear-scale concentration survives. This retains a prescribed family of $\exp(o(N))$ bounded joint scores at additive $o(N)$ accuracy. Local cut discrepancy plus two summed overload bounds also suffice for vanishing coverage loss. Freeness has not supplied those bounds. The additive error can hide a single witness.

### 5. [SOURCE] A directly relevant open Lean PR and two limits

[Tools §§2–5](05-tools.md) → [paired-sign-rank §1](../../ramsey/paired-sign-rank.md) and [horizontal copies](../../horizontal-copies.md).

[Toolkit PR #1115](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/1115), opened 31 Dec 2026, was open at inspection. I read [head 3643803, `SignedRankCover.matching_le_mean_rank` and `exists_cover`](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/3643803eea3efd6815c34cf0e5c05114793965e4/lean/GoldbachCircleToolkit/SignedRankCoverKit.lean#L145-L185) and the attribution to the earlier public sign-flip note. Symmetric partial permutations meet the contraction condition. The cover costs at most twice mean signed rank at threshold zero. Positive thresholds, a useful rank estimate and the deletion interpretation still require work.

At [main 8625ab0, `U4Pruning`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/BenGreen/U4Pruning.lean#L491-L519) the codimension 96 and 100 differences are valid. The nonzero-coordinate example shows why representation counts alone leave the flat missing. [`U4Rank`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/BenGreen/U4Rank.lean#L2198-L2213) needs a small additive defect for the selected alternating frequencies. Lean DHJ uses 4.35.0-rc3, while the target is 4.36.0. No build or import permission was checked.

## What to keep and what to drop

The [conditional collision calculation](02-horizontal.md) and [same-cell score](03-packing.md) both give finite tests for the next local audit.

The [tensor-curve and gln comparison §4](../../../arithmetic-tensor-geometry/tensor-curve-gln.md) suggested retaining a joint observation before averaging. This round implements it on two scales, the same ternary input in the Fourier test and the same actual cell in the orbit score. The earlier [common-row quadratic estimate](../../../arithmetic-tensor-geometry/tensor-curve-1157.md) remains useful if high-flat probability is independently large. For fixed slack the audit's linear estimate now has a smaller sufficient sampling dimension. No arithmetic theorem is needed.

Drop the original global-gap projection route for independence, searches for an unconditional product power or a difference-only flat, and the general (H) composition rule already blocked by §9. Pursue a planar seed for sections with a distinguished simple point, control of the conditional collision tests under restriction, and short permutation cycles in the retained actual entries.

**Checks and close.** Small independent checks covered 270,758 nonempty repeated-basis subsets and all row subsets in $\mathbb F_2^3,\mathbb F_3^2$ for the direction count. For the short-cycle charge I fixed $b_X$ to the identity and $b_Y$ to disjoint three-cycles, and enumerated all $6+720+362880$ completions on 3, 6 and 9 entries under the necessary short-cycle error constraints. These checks cover bookkeeping only. At both start and finish the newest numbered entries were [Ramsey 1208](../../ramsey/progress.md) and [BES §12.836](../../attack-log.md). [Crossing profiles](../../crossing-profiles.md) remains ahead of the latter. No later draft resolving the stated gaps was found. The brief, earlier rounds, audits and logs are unchanged.
