# Erdős #1109. Research programme after the cross-list thresholds

2026-12-27. Local plan, not a proof of an upper bound or a remote work order. Read [the reduction](aggregate-spectrum.md) first, [the previous handoff](HANDOFF-aggregates-codex.md) for what the list-local models actually captured, then [the four-cluster input](thmL-writeup.md) and [the historical Sidon reduction](node-assessment.md). No assumption about current ProofMesh node availability is required.

## Decision and success criteria

The main question is how a **single integer set** can obey the signed exclusions at many primes. Carry the original integers, the signs of the Fourier coefficients and the actual prime labels together. The aggregate thresholds give a sharp local model test. Once a covering family forces cleanliness, increasing the number of shared expectations alone still gives no upper bound for a clean population.

The first objective is a fixed power saving relative to the notebook's $11/15$ benchmark, or a falsifiable characterization of what prevents it. The long objective remains the polylogarithmic bound for actual sets. Neither is assumed. The first aim would already need a new estimate. The long aim additionally needs an argument surviving at densities where the interval Fourier estimate is too weak.

### Stage I. Check and sharpen the reduction

1. Re-derive (1)–(10) of [aggregate-spectrum.md](aggregate-spectrum.md), keeping the diagonal sums, ordered pairs, normalization, finite endpoints, floor errors and the distinction between uniform and prime-dependent exceptional sets. Leave (C4) explicit. Audit any external input against primary sources before claiming an unconditional result. Verify the old height argument separately before using §4.
2. Run the finite regressions, then implement a routine for exact near-sum counts of selected rational frequencies by sorting pair sums modulo 1 with the wrap-around included. Cross-check against a direct quartic enumeration on tiny sets. Distinguish the weighted triangular sum, the unsigned count and the diagonal part. For small $X$ genuine four-clusters at the critical resolution are rare. Artificially widened bins are diagnostics only.
3. Improve the exponents by a joint dyadic decomposition in bin occupancy, selected imaginary magnitude and the number of numerators per prime. Record the domains of the three variables and discard only strata with a provable deficit. A better constant is useful only if it reduces the strength required of the next lemma.

**Pass condition.** A stable conditional reduction with explicit exponents and at least one independently checkable intermediate estimate, or a counterexample identifying exactly which implication fails. If the historical input is in doubt, keep all Fourier deductions conditional on (C4).

### Stage II. Attack near-additive structure of the crowded frequencies

Set $u=10^{-4}$ as a bookkeeping example, $X=\lfloor N^{1/(15/4-u)}\rfloor$. A hypothetical large set requires an almost full transversal $R$ of distinct prime-square denominators, with $E_N(R)\ge X^{2.99921-o(1)}$. A uniform upper estimate $\ll X^{2.9992}$ on the specified transversals would suffice. These decimals are thresholds from the reduction, not observed exponents.

* First split pairs by the popularity of their sum or difference at resolution $1/(2N)$. Throw out repeated indices and pairs in a bounded number of neighbouring bins with a written error using the upper occupancy cutoff. Keep an individual sign class and the lower bound for every large subcollection. Test an inverse argument on the integer bin set at resolution $1/N$ with bounded rounding errors. Track every power loss before using a structural theorem.
* [Section 3](aggregate-spectrum.md) excludes concentration near a common translated rational grid after rescaling. The next concrete lemma is a bound for one fraction per prime lying within $O(1/N)$ of a progression $\beta+j\gamma$ of length $X^{1+\eta}$ for a **general real** step. Begin with steps admitting a rational approximation of known denominator and error. In the remaining regime count simultaneous constraints $\|p^2(\beta+j\gamma)\|\ll X^2/N$ retaining the numerator coprimality. Require an explicit counterexample or a range of step sizes with a power saving before extending the rank.
* In parallel logically, exploit the companion fractions. A popular sum joins two crowded bins, each containing actual marked prime-square lifts. Compare two representations via the small minors at both ends. Test for rank deficiency, a repeated prime, a common small divisor, or a forced short rational grid. The [tensor-geometry example](../arithmetic-tensor-geometry/applications.md) warns that an unmarked elliptic quotient cannot decide simultaneous lifting. Do not equate bounds on one curve with family rarity.

**Redirect condition.** High additive energy does not on its own give a cover by a few rational grids. General approximate progressions can have irrational steps and growing rank. If reaching the required power would use an unsupported inverse theorem, or arbitrary transversals exhibit too much energy, keep the actual $F$ and go to Stage III. A proof for a restricted progression family is a partial result. Do not repeat the six equivalent unweighted cluster counts in [the earlier attempts](general-sets-attempt.md).

### Stage III. Use the same shifts across primes

For each integer $h$ keep the actual $A_h=A\cap(A-h)$ and all three forbidden offsets $0,h,2h$. The common numerator pool at the second scale is independent of $h$. The signed weighted sums (8)–(10) record more than the collection of fibre sizes.

1. For a fixed prime form the matrix indexed by shifts $h$ and retained numerators $a$, with entries $-\operatorname{Re}(e(h\alpha)S_h(\alpha)^2)$, $\alpha=a/p^2$. Test its sums with $1,\cos(2\pi h\alpha)$ and nonnegative combinations. Compute the two column contractions exactly. A first goal is to force an **intersection** between the frequencies contributing large negative real part in (9) and the ones carrying the shifted tests (10), or exhibit a lawful reason the two pools may be disjoint.
2. Compare the same shift sets at distinct primes. Seek a bound for the intersection mass when the marked residues of the shifts would have to agree or disagree at many primes. A sum of independent per-prime bounds loses this information. Track weighted mass $\sum_h|A_h|^2$ and uniform shift counts separately.
3. Where large intersections survive, use a second difference $(h,k)$ and retain the four actual vertices $x,x+h,x+k,x+h+k$. All nine offsets $ih+jk$ for $0\le i,j\le2$ are then excluded in sums of two starting points. Account explicitly for repeated vertices and repeated offsets. Compare with the fixed tuple obstruction in [LPA](aggregate-labelled.md). The new input must involve the integer parallelogram or a common difference across samples, not just its local relation type.

**Redirect condition.** Repeatedly rescaling using only (5) multiplies the loss parameter by roughly 76 per step. If an argument simply iterates this, stop it. A useful outcome would be a density increment with a controlled modulus and a hereditary signed restriction, a fixed exponent gain in a specified subclass, or a demonstrated obstruction to such an increment. A general fixed saving would require checking the full parameter range and the reduction to $f(N)$.

### Stage IV. The sparse regime and eventual polylog target

This is a distinct regime. For a Sidon set, every nonzero $A_h$ has size at most one. Neither the large-fibre argument nor the interval estimate at polynomial prime scale can be carried across unchanged.

Use $L=\log N$, $l=\log L$, $y=L^k$, and the target $|B|\asymp y^2$ from the historical Sidon reduction. For a subset $T\subset B$ and a band $P$ put
$$
 D_P(T)=\{x\in[1,N]:p^2\nmid x+a\ \text{for all }a\in T,\ p\in P\}.
$$
Every true counterexample requires $B\subseteq D_P(T)$ for **every** $T$ at **every** band. Track separately the signed exclusion and the equality multiplicities $|T\bmod p^2|$. For $P=(y/2,y]$, the scale at which $|T|\sum_{p\in P}p^{-2}$ reaches order $L$ is $|T|\asymp L y\log y$, well below $y^2$. This is a scale to test, not a uniform sieve assertion. Opposite signs between $T$ and the remaining integers are essential.

* Start with disjoint samples $T_1,T_2$ inside the same $B$. Count common survivors and the excess due to equality of forbidden labels at two or more primes. Test conditional second moments when the samples are drawn **from $B$**, retaining the actual shared endpoints. The unknown distribution of $B$ cannot be replaced by independent uniform labels.
* Test a proposed concentration implication on subsets in a short initial interval and on scaled progressions, since an entire band can be avoided simply by keeping all sums below its smallest prime square. Use adjacent bands and retain the interval or progression scale on passage to smaller primes. For a concentration branch require an explicit loss in cardinality versus the reduction in ambient length. For a dispersed branch require a quantitative bound on common survivors, or a counterexample at precisely that scale.
* Compare the result against the positive constructions H, C+, S1 and the prime-power and occupancy barriers in [node assessment](node-assessment.md). A proposed contradiction that applies unchanged to the matching local populations needs a missing hypothesis. A failure only for the true integer population is the informative case.

**End criterion.** An upper bound for the original problem must quantify over every integer set, include the diagonal, close any induction and recover the original $N$ and cardinality. A result for the node must match its actual signature and hypotheses. An obstruction, conditional theorem or estimate for a subclass is recorded with its exact scope. Keep a log of failed estimates and the smallest unproved lemma before switching routes.

## Continuity

The latest local entry at the start of this programme is row 272. Each substantive step should leave an English proof or counterexample, an update of the local log, and the next concrete estimate to test. Prefer short exact regressions over long searches in a regime where the critical bins are empty. No further ProofMesh write or claim is part of this plan.

