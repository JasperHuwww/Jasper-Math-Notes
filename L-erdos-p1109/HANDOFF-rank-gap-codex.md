# Erdős #1109 — integer lifts, information and tensor ranks, rows 331–339

> **Update, rows 340–344.** [The sequential prime argument](sequential-prime-lifts.md) improves the coefficient of $1/\ell$ by an unspecified positive absolute amount. This excludes the earlier first-correction saturation hypothesis. See [the new handoff](HANDOFF-sequential-codex.md) for the scope of the conditional results and the checks.

Continuation of [the common vertex and shift handoff](HANDOFF-two-digit-codex.md). Local proof drafts. The independent Codex collaboration thread contributed substantial arguments and reported checks of the individual drafts, including the final growing-band argument. The interaction involved joint development. There has been no complete independent human or formal verification, no priority assessment and no new ProofMesh write by this session for these rows.

## 1. Main result and scope

Take $A\subseteq[1,N]$, nonempty, occupying at most half the classes modulo every odd prime square. This follows for squarefree sums including doubles. Write
$$
 L=\log(2N),\qquad \ell=\log L,\qquad n=L/\ell,\qquad
 \Delta=L/\ell^2,\quad c_*=\log(3\sqrt3/4),\quad a=c_*/2.
$$
[Row 338, growing band](growing-rank-gap.md) gives, for some absolute $c>0$ and all sufficiently large $N$,
$$
 \boxed{\quad\frac{\log|A|}{\log N}\le
 \frac8{11}-\frac{4c_*}{121\ell}
 -\frac{c\sqrt{\log\ell}}{\ell^{3/2}}.\quad}
$$
Neither $c$ nor the threshold is made effective here. A separate [explicit coefficient result](explicit-rank-gap.md) gives the correction $-(c_*\log\log\ell/121+C_2+2\cdot10^{-9})/\ell^2$ after the first two terms. That proof also has an unspecified threshold. The growing-band correction eventually dominates it. There is no fixed exponent below $8/11$ here. The polylogarithmic conjecture remains open in this work.

[Row 339, §6](growing-rank-gap.md) further gives, for every fixed $\sigma>0$ and $|A|\ge N^\sigma$,
$$
 E(A)\le |A|^{3-a/\ell-c_\sigma\sqrt{\log\ell}/\ell^{3/2}}
$$
for some $c_\sigma>0$. There is no three-prime size input to this energy bound. In steps 4–5 below take a small fixed fraction of large singular values and collect $0.52n$ bad indices. The fixed prime squares would have product exceeding $N$, contradicting the existence of two vertices on the reoptimized fibre. Constants may deteriorate with $\sigma$.

This excludes the [nested near-size hypothesis (1)](nested-prime-laws.md) used for the applications in rows 318–321 and 325–331. In particular [the common residue code](critical-residue-code.md) recovers integer vertices, sums and differences at conditional entropy cost $o(\Delta)$ under a now excluded hypothesis. Retain the conditional arguments for possible use on other variational problems. The individual prime estimates, the three countermodels in rows 322–324, the non-saturation parts of row 325 and the **weaker** first-correction hypothesis (1) of [exact lifts](exact-lift-dimension.md) are separate. At the latter hypothesis the sharp information bound now pins both dimensions to $(4/11+o(1))n$ and the cyclic model size to $N^{8/11+o(1)}$. See [the consequences in all fixed degrees](lift-tensor-ranks.md) in §6.

## 2. Short route through the proof

Start at [growing-rank-gap.md](growing-rank-gap.md). The argument can be read independently of the conditional shift laws and of the 20 explicit layers.

1. [The three-prime energy alternative](three-prime-energy.md) changes a size problem into one about the log maximum $F_A(\beta)$ of the additive energy on $f=\mu^{(3-\beta)/4}$. Set $\beta=a/\ell+ab/\ell^2$, with $b=\ell^{1/2+o(1)}$ and $b=o(\sqrt{\ell\log\ell})$. At $a/\ell$ the [forced progression](optimizer-small-primes.md) gives log maximum zero. Thus $F_A(\beta)\ge0.72 ab\Delta$ forces entropy $\ge0.72L$. More importantly, this comparison keeps working for reoptimization on every allowed graph subset.
2. Take $C=\ell^{3/4}$, primes $CL<p\le2CL$ excluding divisors of one difference as needed. [Local sorting](sharp-slicing-inverse.md), [arithmetic ordering](sharp-slicing-arithmetic.md), [pruning](sharp-slicing-next-term.md), [radius propagation](sharp-slicing-radius.md) and [cyclic tails](common-vertex-rate.md) put the total quartet wrap entropy at $o(b\Delta)$. Apply Fourier positivity to transfer the log optimum to a graph of **exact** simultaneous lifts. Only the graph equation is used thereafter. Constant first digits were excluded at the original optimizer. The graph optimizer may change all marginal laws.
3. For this single integer population, [sharp information](sharp-freiman-information.md) and [its quantitative form](power-freiman-information.md) bound the dimension through the information in the actual endpoint triple. [The entropy versus covolume comparison](lift-tensor-ranks.md) gives the matching lower estimate on a separating lattice. The [quotient construction](noisy-rank-gap.md) removes $o(n)$ dimensions. The exact tensor minimum and coprime divisibility then force rank $O(kn)$ in degree $k=\lceil600b/\log C\rceil+1$.
4. Observe $o(n)$ discarded directions, the high eigenvalues, and the large singular directions of disjoint bad blocks, using correlated noises on the quartet equation. The averaged information cost of a **passing slot**, using four bits, is small enough to preserve a support with log size $>0.59L$ on reoptimization. The [integer length floor](freiman-information.md) forces almost every measured lift to become constant there. Fixing $0.098 n$ prime squares leaves log size at most $(8/11)\cdot0.804 L+o(L)$ by CRT and the three-prime bound, a contradiction.
5. The surviving lists have at least 60 percent of their singular values above the stated threshold on every small sublist. [Balancing and amplification, §5](local-rank-amplification.md) gives rank $\ge(1+o(1))\ell^{9/16}n$. The contradiction proves the log maximum bound and hence the size result.

## 3. Secondary proofs and checks

* [Row 332](sharp-freiman-information.md) uses Hermite projection and the fact that a recoverable approximately additive score component must have small variance. [Row 335](quantitative-freiman-information.md) gives a logarithmic error via a matrix preconditioner. [Row 336](power-freiman-information.md) uses a comparison of joint Gaussian channels, conditional heat identities and a short information telescope. Its §5 rate $O(\sqrt{\beta\log(1/\beta)})$ per dimension suffices in row 338. Its §6 strengthens this to $O(\beta)$ via posterior means. The latter is not needed to claim row 338.
* [Row 333](noisy-rank-gap.md) gives the simpler obstruction for exact limiting saturation. [Row 334](explicit-rank-gap.md) uses finite secants, localized matching and a Chebyshev polynomial. The single-index test there requires $0.936$ for the chosen probability lower bound. The earlier tentative $0.935$ failed. For [row 337](local-rank-amplification.md) §§2–4 give alternative tradeoffs including a direct spherical cap count. The estimates for regularized deletion in §2 do not by themselves work with the polynomial band in row 338. Use §5 there.
* Lean 4.36.0 passed [NoisyRankGap.lean](NoisyRankGap.lean) and [GrowingRankGap.lean](GrowingRankGap.lean), ten and nine finite algebra statements respectively. Only the allowed axioms were printed. [The regression](code/check_noisy_rank_gap.py) checked rational constants, both channel eigenlines, 100 spherical cap examples and 100 greedy basis identities. The analytic comparisons, asymptotics, tensor and lattice arguments are informal.
* The companion thread contributed the critical code, noisy score telescope, log volume and quotient ideas, layered numerical proof, singular sublist test, quadratic interpolation, balancing proof, Gaussian reference change and posterior improvement. The local drafts include separate proofs of cap counting, the matrix-preconditioned scale bound and all applications to the same population. The reported AI readings do not certify the dependency chain.

## 4. Next targets

The immediate bottleneck for a larger $b$ is arithmetic. In §3 of row 338 keep the term $-F_B$ in
$$
 (c_*-O(\beta))d\le\beta H-F_B.
$$
Even with linear information error, $2d\ell-H$ can have an upper bound of order $bL/\ell$ from $\beta H$ alone. The discarded rank estimate multiplies this relative error by $k\asymp b/\log C$. A better estimate on $H-F_B\ell^2/(ab)$, or a method that saves the tensor volume loss on sublattices with small determinant, would address this directly. In the exact graph approach the entropy of all wraps and the growth of $C$ must also be compared at the new scale. A first target beyond row 339 is to track the losses as the support exponent tends to zero and to bound the entropy of the wrap vector relative to the available energy in that regime. For sparse Sidon sets use [the marked-walk and common-anchor handoff](HANDOFF-lift-walks-codex.md). No transition from this large energy method to a sparse prime-square hit is established.
