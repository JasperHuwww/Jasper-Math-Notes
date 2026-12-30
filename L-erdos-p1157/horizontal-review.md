# Review guide to the horizontal reduction

Local checkpoint for §§12.755–761. The claims are provisional hand arguments. No independent certification, external submission or priority claim. All quantifiers keep the odd prime fixed.

## Read in this order

1. [Horizontal squares §§1–3](horizontal-squares.md) gives the assertion and the elementary reverse construction. Its graph is on $(r,z)$ with $z$ an exterior bivector. There is no condition on the mark other than boundedness in the upper direction. The realization needs *linear independence at each vertex*, not independence of the whole graph. §2 makes the ratio sharp under precisely this local restriction.
2. [Central sampling §§2–5](central-sampling.md) is the common correction lemma. For the main reduction the essential uses are the removal count, the sample bound (5) and the quadratic invariance (7). The latter holds over a subspace containing all correction vectors. The number of sampled directions is chosen **after** the codimension bound. This is possible because cutting out the polar forms once for each generator does not require one cut per sample.
3. [Private central tests §§2–5,7](central-private.md) gives the iteration template. Only the finite indicator case is needed. [Horizontal squares §4](horizontal-squares.md) replaces the four positions by a graph. Before each new chart is chosen, a common partition is attached to each projected axis value. The private quadratic lists are attached to individual cells. A failed replacement supplies an increment without expanding the common partitions. The partner is frozen only after the chart is fixed. Conditional independence here is under the unrestricted projected law on the **new** chart. There is no claim of independence after conditioning on success of a replacement.
4. [Central cap §3](central-cap.md) and [horizontal squares §§5–6](horizontal-squares.md) give the final density argument. The graph count lower bound on a chart depends only on the density threshold and the graph. The coarse/fine $L^2$ error can therefore be fixed before finding the coarse factor. Only the fine box error pays for expansion of all the slots. Two unmatched endpoints use the single-vertex inequality separately. A bound for a simultaneous pair of unmatched residuals is not used.
5. [Horizontal pencils](horizontal-pencils.md) improves the numerical threshold independently of these analytic steps. The only use of extremality beyond the spectral inequality is small mass on every individual supporting plane. At three the exact identity in §6 removes that use.
6. [Horizontal lifts](horizontal-lifts.md) gives the chart criterion and the distinction between any one pivot and all three. For aligned partial Latin tables the matching labels must be actual equal symbols. The finite colour in §1 enforces this, and §4 truncates the other multiplicities using one diffuse incidence law.

## What to check first

* In a nested chart the natural label domain at $(i,j)$ is $Z'-B(i,j)$, one and the same coset for the whole chart. Sampling its observables at the offset $-B(i,j)$ is valid. In a narrower chart, changing between offsets of retained cells translates by an element of the new subspace. This need not hold for discarded cells.
* In the graph comparison the auxiliary variables $e_i$ in (6) may involve bivectors unrelated to the incident edges at $i$. They lie in the same correction subspace because all images of the basis of $V_m$ lie in the selected projected difference space. The variables $t_i$ remain independent at all vertices.
* Conditioning on the full product of model hits is used in the independence-number inequality only. The estimates before multiplication by the product use ordinary one-slot and one-edge marginals. An edge law with a positive lower bound conditional on the product is never invoked.
* The $\sigma$-threshold proof first fixes a finite graph, so the loss $1/\sigma^2$ and the powers of the model size are finite. No estimate uniform in a sequence of increasingly large graphs is needed.

## External inputs and checks

The proof uses [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) for the finite homomorphism counting step, [Tao–Ziegler, Theorem 1.11](https://arxiv.org/pdf/1101.1469#page=5) for ordinary $U^3$, and [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2) for the plus box after reflecting one coordinate. The last is a preprint input. Its proof chain has not been independently checked here.

Local checkers cover [sampling](code/check_codex_central_sampling.py), [edge and vertex laws](code/check_codex_horizontal.py), [spectral contractions](code/check_codex_horizontal_pencils.py) and [label refinements](code/check_codex_horizontal_lifts.py). They do not prove the uniform limiting claims.

The main unresolved two-point question in this reduction is whether every fixed positive fraction of $V_m\oplus\bigwedge^2V_m$ contains $(r,z),(s,w)$ with $s\ne r$ and $w-z=r\wedge s$ for all large $m$. A negative answer would give subcubic counts on marked group tables, which by itself would not give a four-set-free example.
