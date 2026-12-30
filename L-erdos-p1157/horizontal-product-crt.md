# Several pivots at several commutator primes

[PROOF mod LIT and the local coprime inverse argument, provisional.] This combines [horizontal product](horizontal-product.md), [horizontal incidences](horizontal-incidences.md) and [squarefree charts](ramsey/squarefree-charts.md). The extra restriction lemma only has to be proved over one field at a time.

## 1. Statement

Fix a squarefree $D>1$ coprime to six. Put
$$
          \Lambda=\max_{p\mid D}\lambda_p^\infty.
$$
Over finite groups of class at most two with $\exp G'\mid D$, the sharp thresholds for subcubic counts at $j$ specified pivots are
$$
                        \Delta_j=\Gamma_j=\Lambda^j,\qquad
                                 1\le j\le3 .                      \tag{1}
$$
In particular this is a statement about one set of marks tested simultaneously. The same upper bound works for the finite type rules of [horizontal incidences §1](horizontal-incidences.md), and (4) there holds on the actual partial charts with one diffuse axis. On the primary cover use relative tests defined by bounded colours on each of the three whole central axes, together with boundedly many degree-at-most-four tests on the primary summands. Products of three axis weights are allowed in the original group table.

The constant is for the class with derived exponent **dividing** $D$. Lower examples come from a single maximizing prime, by [horizontal pivots §2](horizontal-pivots.md). For an explicit sufficient density, with $p_0$ the least prime divisor take
$$
             \left(\frac1{2p_0-1}-\frac1{80p_0^3}\right)^j
$$
by the strict estimate of [horizontal margin](horizontal-margin.md). No limit uniform in $D$ is asserted. If $3\mid D$ the six-direction argument in §4 is not supplied. In that case the one-pivot theorem of squarefree charts still gives $\Delta_j\le\Lambda$ and the three-primary example gives $\Delta_j\ge\lambda_3^\infty$.

## 2. Analytic inputs

Write $W=\prod_{p\mid D} W_p$, all factors elementary abelian at the indicated primes. A degree-four phase here means a product of the primary polynomial phases. The needed $U^5$ inverse theorem follows directly from [Candela, González-Sánchez and Szegedy, Corollary 3.17](https://arxiv.org/pdf/2311.13899#page=14), with $k=4$. Their correlating phase is the exponential of a sum of polynomials on the primary factors, each of degree at most four. Each phase on $W_p$ is a constant times an ordinary field phase by the symmetric difference argument of horizontal product §2. This applies on all product subspaces, omitting trivial factors if necessary.

For the three-direction norm use the local [coprime box §§1–6](ramsey/coprime-box.md) reduction to the field inverse theorem [Ziegler v2, Theorem 1.1](https://arxiv.org/pdf/2612.23315v2#page=2). In particular all unaries returned by this step can be arbitrary on their full product axes. The local reduction and the preprint are additional dependencies. The regularizations for $M_t,N_t$ and for the extra colour atoms use the joint measure on $W$ or $W^2$.

## 3. Restrict one primary subspace at a time

At the start of a pass in the integer chart argument, primitive means that the formal step reduces to a nonzero vector modulo **each** prime dividing $D$. We have an active set of positive fraction, maximum $o(1)$ for nonnegative true counts on the primitive squares and a finite list per active cell of observables on bounded powers of $W$. Their values may depend jointly and arbitrarily on the primary coordinates. We also have primary quartics and the direction containments of squarefree charts §4. Use the same width throughout the following bounded sequence of subpasses.

For one prime $p$, regard each observable on $W^a$ as an observable on $W_p^a$ by integrating all other factors on their **current** subspaces. Do the same for each true count function on $W^3$ for a primitive formal square. For formal squares primitive at $p$ alone but not at every prime, use zero for this auxiliary count. Apply [quartic sampling](quartic-sampling.md) on $W_p$, with only this prime's quartic list. The restriction by copying blocks is over the integers and sends any step primitive at every prime to a step primitive at every prime, with the same nonzero coordinates copied. In the proof of that lemma only the cocycle at $p$ is used to write the equations in the auxiliary copying matrix. The other primary subspaces stay unchanged.

We obtain a subbox of slowly growing dimension and a new subspace at $p$, with every cell active, the uniform maximum still $o(1)$ and every joint mean altered by $o(1)$. Later restrictions keep the origin and columns inside the preceding affine chart. Hence the new $K_p$ is contained in the preceding $K_p$ by biadditivity. The previous invariance of quartics along $K_p^2$ persists. Apply this argument once per prime. At each step the old dimension can be required sufficiently large by diagonal choice, since the total number of subpasses is fixed and the width has not changed. The conclusion is simultaneous invariance and preservation on a single product subspace, without using any joint high-moment sampler over nonfields. No intermediate conditional expectation in the energy increment is recomputed until the entire pass finishes.

## 4. Graph and comparisons

Use the eligible finite graphs of [squarefree charts §§2–3](ramsey/squarefree-charts.md). The infimum of their independence ratios is $\Lambda$ by the transitive kernel inequality in [soft products §§1–2](ramsey/soft-products.md) and thinning at fixed degree in expectation. Indeed the inequality with the overlap term $2t\sqrt e$ uses $w=X+(1-z)(1-F)$ in the two competing optimizations. This assigns the complement in the reverse order, charging $\min(AF,BF)$ also off the support. The product graph requires an edge in every field. For the chart stencil choose common integer representatives by CRT. Local affine independence in every field permits the same freezing for all components. For the augmented matrix of neighbour rows take the gcd of its maximal minors. It is coprime to $D$, and summing the integer adjugate right inverses with Bézout coefficients gives a right inverse up to that multiplier. The partner products can therefore be frozen as **joint functions**. The random stencil matrix is injective modulo every prime with probability tending to one by the fixed finite union bound.

Use §3 during graph counting in [horizontal product §3](horizontal-product.md). All five differences there and in its vertex bound use only units $\pm1,\pm2$ on the target. For its single-cell comparison (5),(8)–(12), use the same integer kernel directions in every component. The determinants with an extra form are among $\pm1,\pm2,\pm3$, all units. Thus every other form is killed and every surviving target increment is uniform on the **whole** product. Every joint polynomial phase has trivial fifth differences. The ideal count uses the one common set of accepted points and the abelian counting lemma on that whole product. No product of separate lower bounds for the primary sets would suffice. These are all the changes to the estimates. The finite rule proof takes no further differences.

Finally remove the abelian factors outside $D$ by the step comparison in horizontal product §7. The cover and multiplicity arguments there and in horizontal incidences apply to the other factors together. This gives (1) and the stated chart version.

## 5. Checks

The [checker](code/check_codex_horizontal_product.py) tested 150 unit determinants and 4,800 copies with integer rescaling. In 120 coupled observables on $\mathbb F_5^2\times\mathbb F_7^2$, sequential mean changes agreed exactly. In every case retaining the original first space at the second step gave a different answer. These are arithmetic checks of §3 and the directions, independent of the analytic claims.
