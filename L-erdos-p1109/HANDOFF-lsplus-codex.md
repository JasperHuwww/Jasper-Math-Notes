# Erdős 1109 research handoff: LS₊, arithmetic transfer, integrality

2026-12-27. Local work only. This supplements [Claude's handover](HANDOVER-p1109-2026-12-27.md). It makes no claim about current ProofMesh state. All results below are mathematical drafts with internal checks. No independent review, formal verification or publication.

## Reading order and conclusions

1. [Finite lifting lemma, first integer proof, and random model](lsplus-fibres.md). Keep $J$ even at singleton restrictions. Decompose a selected column over all extensions of a cumulative squarefree modulus, treating large omitted equalities individually. The exact chain multiplicity is $r^{\omega(k/q)}$. On the integers this first gives exponent $1/3$ at $\log N$ rounds. The independent hash model gives the full $1/2$ exponent with high probability through that depth, up to $o(1)$.
2. [Arithmetic transfer](lsplus-transfer.md). Theorem II improves the integer exponent to $2/5$ at $\log N$ rounds and $(2/5)(2-s)$ through $(\log N)^{s+o(1)}$ for fixed $1\le s<2$. The new ingredient is the variance estimate for $b^2v$ in classes modulo $d^2$, applied once for each $d=qa$. Section 4.1 isolates the unresolved large-deviation estimate (5) for exponent $1/2$. Only the second moment in (6) is supplied here.
3. [Orientation extension](lsplus-orientations.md). Add all Boolean tests of at most $t$ small-prime orientation bits, enforce the exact integer hull jointly with every set of at most $h$ vertex coordinates, then lift all coordinates. For the integers $t\sim c\log N/\log\log N$, $h=\lfloor N^\delta\rfloor$, $\delta+c(k-1)<1/10$ still allow exponent $2/5-o(1)$ through $\log N$ rounds. This is a relaxation larger than the global integer hull. The local laws can disagree outside the listed projections.
4. [Width threshold and arithmetic obstruction](orientation-width.md). For $y=(\log N)^k$ and $h=N^{o(1)}$, the random **base** polytope crosses from a power to polylog at width constant $2/(k-1)$; the upper bound includes equality for $k\ge3$. At this width and even for degree $o(\log N)$, the analogous integer certificate based on agreement counts fails. Theorem B works for a bounded number of groups chosen separately by each vertex, including its predetermined conflict primes. Even positive sums over arbitrary such groupings fail. The exact dual in §7 concerns $h=1$ only.

The barrier is a statement about relaxations of the squarefree-sum problem. No improvement to the true upper bound on $f(N)$ follows. The weak theorem in item 1 is retained as a fallback independent of the variance calculation.

## Self-audit and failure modes

| Check | Reason it matters | Resolution |
|---|---|---|
| The signed conditions must be separate. | A product can vanish for different reasons. | For $i=5,j=85,p=5$, both vertices lie in $W$ and $25\mid80\cdot90$ while $25\nmid80$ and $25\nmid90$. The new counts require a signed congruence at every prime. |
| Pruning and lifting | Truncating the Schur expansion destroys edge zeros. | Only isolated diagonal entries are pruned. The truncation is in the convex decomposition of a column, with a separate tail budget. The all-ones matrix at the empty support is never pruned. |
| Complementary branch | A unit probability at a selected vertex cannot be reused when the vertex is excluded. | The unextended recursion reserves 1 in the denominator. The orientation extension reserves $J_0$ and uses the residual law in §5. |
| Integer deletion | Different deletions for different child fibres would break exact column decompositions. | The union is removed at the root before any conditioning. At $X=N^{3/5}$ the cost in §3 of Theorem II is $N^{-2\varepsilon+o(1)}$ relative to $N$. |
| Random concentration | Conditioning on all pairs passing the cutoff destroys the independence argument. | Truncate individual pair contributions first, then intersect the high-probability events. |
| Fourier estimate | Both zero frequency and nonunit frequencies are exceptional. | Subtract the constant before Parseval, split nonunit pairs by the common gcd, and include the trivial group at modulus one. |
| Orientation extension | A singleton with unit mass cannot usually retain fair bit means. | Use a seed component with marginal $1/J_0$, charge the full $J_0$ cost, and take $H=\sqrt N$ to avoid an integer tail. This restricts the quoted parameter range. |
| Shifted-square obstruction | Squarefreeness of a fixed-shift polynomial sequence or independent per-vertex choices of orientations would not suffice. | Start with squarefree $i$ and regroup $(i,z)$ by $C=i-z^2$. The common noise experiment and two interpolations handle arbitrary vertex-dependent partitions. |

## Reproducible checks

The standard-library [regression script](code/check_lsplus_fibres.py) checks exact finite instances, except the Parseval identity uses a complex floating point comparison. It is not a solver and makes no asymptotic inference. The latest run covered 140,952 pair identities, 276 witness triples, three cutoffs through eight recursion levels, 96 variance/gcd cases, 51 PSD cases, 8,402 assignment events, four moment and score cases, 182 seed and exclusion cases, 422 shifted residue identities and four two-stage interpolations.

## Next mathematical questions

* In transfer §4.1, control the **union** in (5) for $N^{1/4}<d<\sqrt N N^{-\varepsilon/2}$ and $L_d N^{\varepsilon/2}< B<d$. The high-moment hypothesis (6) is considerably stronger than needed.
* For the original question, look for a dual polynomial in width §7 using mixed coefficients attached to distinct primes, or cuts enforcing joint vertex selections. Positive mixtures of predetermined few-group counts were tested and excluded by §9. The base threshold is a model calibration, not evidence that the integer dual succeeds at that threshold.
* An independent review should check the two uses of normalized columns against the exact formulation of the extended base polytope. Nothing here gives consistent full Lasserre moments or an impossibility theorem for all methods using integrality.

