# Several pivots at a fixed bound on the derived exponent

[PROOF mod LIT and the local power-box proof, provisional hand proof.] The squarefree assumption in [horizontal product CRT](horizontal-product-crt.md) can be removed. The ordinary and box inverse theorems play different roles. We use [phase descent](phase-descent.md) for ordinary $U^5$, [ring sampling](ring-sampling.md) on the chart, and [power box](ramsey/power-box.md) for the three directions. The last is a separate local argument using a preprint, so the four-slot conclusion is conditional on that chain.

## 1. Graph constants and claim

Fix an integer $D>1$ with $\gcd(D,6)=1$. For each $p^l\Vert D$ write $R=\mathbb Z/p^l$. On $R^m\oplus\bigwedge_R^2 R^m$ take the simple graph with
$$
       (r,z)\sim(s,w)\quad\Longleftrightarrow\quad
                  r-s\notin pR^m,\quad w-z=r\wedge s .            \tag{1}
$$
Call the limiting maximum independent fraction $\lambda_{p,l}$, and put $\Lambda_D=\max_{p^l\Vert D}\lambda_{p,l}$. The limit exists since left translates of smaller coordinate groups give the monotone restriction, with multiplication $(r,z)(s,w)=(r+s,z+w+r\wedge s)$. At $l=1$ the constant is $\lambda_p^\infty$. Reduction to a smaller precision pulls back independent sets, so $\lambda_{p,l}$ is nondecreasing in $l$. We do not assume equality between different precisions.

For class-at-most-two finite groups with $\exp G'\mid D$, allowing the ambient exponent to grow without restriction,
$$
                     \Delta_j=\Gamma_j=\Lambda_D^j
                       \qquad(1\le j\le3).                         \tag{2}
$$
The definitions are the two supremal limiting densities of [horizontal product §1](horizontal-product.md) for this class. For (2) we claim the full relative cap in §2 there, with quartic readings on each primary component, and the extension to finite types in [horizontal incidences §1](horizontal-incidences.md). Thus that note's partial Latin conclusion (4) holds at $\Lambda_D^j$ with one diffuse axis. These are threshold results. No one of the $\lambda_{p,l}$ is shown positive.

## 2. The finite graph input

For fixed $p,l$, $\lambda_{p,l}$ is also the vanishing threshold of the horizontal walk with uniform step $(h,0)$ **including** $h\in pR^m$. For the lower bound the extra steps have probability $p^{-m}$. For the upper, bounded dimensions contribute zero by the identity step. At a fixed positive excess choose a smaller dimension $k$ with independence fraction below the proposed density by a fixed amount. Pull back by a random $R$-matrix $L:R^k\to R^m$, its exterior square and an independent uniform left translate. A positive fraction of pullbacks contain an occupied edge by the mean, for indicators. Each fixed edge maps to uniform start and independent uniform step, since its difference has a unit coefficient. A finite union bound suffices. For weights, if the counts vanish, threshold slowly down to zero, losing $o(1)$ in density and retaining vanishing counts. This argument identifies the constant with the fixed-precision version of the walk threshold in [horizontal rings §§1–2](ramsey/horizontal-rings.md). In particular
$$
                \lambda_{p,l}\le\chi_p
                   <\frac1{2p-1}-\frac1{80p^3}                     \tag{3}
$$
under the additional spectral estimates of that note. The identification does not require the strict estimate. Nor does it exchange the two limits over $m$ and $l$.

The transitive kernel inequality [soft products §§1–2](ramsey/soft-products.md) applies to the horizontal walks on these finite groups. Hence the vanishing threshold of their fixed product is $\Lambda_D$. Deleting nonprimitive steps at growing dimension costs $o(1)$. Thin the product as in [squarefree charts §2](ramsey/squarefree-charts.md). This gives finite graphs $J$ with independence ratios arbitrarily close to $\Lambda_D$ from above, labelled at every prime by (1), satisfying
$$
              (r_{j,p}-r_{i,p}\bmod p)_{j\sim i}
                     \text{ independent at each vertex }i.         \tag{4}
$$
Indeed when sampling a bounded number of incident edges, their differences reduce to independent random draws of nonzero vectors in each field. Linear dependence therefore has probability tending to zero. The number of sampled incident edges is tight at a fixed sampling rate per vertex. Isolating the exceptional vertices costs $o(1)$ in the ratio. The full union bound against independent sets uses only the fixed excess above the walk threshold.

The example for (2) uses the single maximizing primary graph (1). Mark the table at one pivot by a maximum independent set at $(i-j,2(u+v))$. The difference of the two crossed readings satisfies the wedge identity of [horizontal squares §1](horizontal-squares.md) over $R$. Unless the projected step lies in $pR^m$ this is an edge because two is invertible. Thus the crossed probability is at most $p^{-m}$. Intersect independent left translates as in [horizontal pivots §2](horizontal-pivots.md) to get the power $j$. For clarity the translates need only preserve the individual pivot's test. The common mark lies inside that translate for each pivot.

## 3. Uniform restrictions on all primary groups

Use the cover with projected abelian group $V$ supported on the primes dividing $D$, central $Z$ killed by $D$ and alternating biadditive $B$. Each primary component of $B$ factors through reduction modulo $p^l$ of the corresponding projected inputs. The formal boxes of [integer charts §3](ramsey/integer-charts.md) still work, requiring a primitive step modulo each $p$, as reduction nonzero there gives a coefficient invertible on the entire projected $p$-group. The unit coefficient may depend on $p$. The initial maximum over primitive squares and all fixed type tests tends to zero by fixing the box first. If some group components are trivial, their sampled images are automatically uniform.

Apply [horizontal product CRT §3](horizontal-product-crt.md) exactly with [ring sampling §§1–3](ring-sampling.md) instead of the field lemma. For clarity, at one primary restriction the eight auxiliary matrices take values modulo $p^l$ even though primitivity tests only modulo $p$. This is allowed because the old copying map into a cocycle takes those residues as arguments. The homomorphism on the formal projected box remains an integer mapping. Apply the sampling lemma to observables averaged over the other **current** subgroups, and to the primitive-square functions on three central variables, setting them to zero at steps not primitive in all components. Shrinking by copying preserves the earlier correction spaces by inclusion. All required norm and energy observables are on fixed powers of these groups, with the original label offset at each cell. The subgroups produced by sampling need not be free modules.

## 4. Patterns, comparisons and safeguards

Use integer representatives for $r_{i,p}$ simultaneously modulo $p^l$ for all prime powers. Use a fixed integer stencil containing those representatives and their negatives. The edge correction $e_i$ in [integer charts (6)](ramsey/integer-charts.md) is now the image of the **ring** bivector $b_{i,p}$ under the alternating map induced by the projected directions at that prime. It is well defined since each central component is killed by $p^l$. Thus $e_j-e_i=B(d_i,d_j)$ still holds on edges. Modulo $p$ alone this equality would not follow. For the primitive condition and for freezing the partner functions, (4) suffices. The gcd of the integer augmented minors is a unit at every $p\mid D$, as is the matched-label interpolation multiplier, just as in horizontal product CRT §4. The widths are specified backwards after fixing the finite graph and energy increment.

The inverse results needed on the full product of current central groups are as follows.

* Ordinary $U^5$ inversion with phases of degree at most four follows from [phase descent §§1–4](phase-descent.md), using [Candela, González-Sánchez and Szegedy, Theorem 1.12](https://arxiv.org/pdf/2311.13899#page=5) and [Milićević, Theorem 3](https://arxiv.org/pdf/1902.09830#page=2). Its hypothesis on prime divisors is satisfied.
* Plus and minus inversion for the simultaneous approximation of the individual marks uses [power box §§1–7](ramsey/power-box.md), including the external [three-direction inverse theorem over a field](https://arxiv.org/pdf/2612.23315v2#page=2). The phases there are allowed quadratic readings in the present class. The field theorem by itself does not give the needed product statement.

All nonconstant readings for ordinary inversion have bounded ranges since $D$ is fixed. Exact value tests have absolute Fourier weight one. The comparisons in [horizontal product §§3–6](horizontal-product.md) involve only $\pm1,\pm2,\pm3$ as nonzero determinant or direction multipliers on the distinguished form. These act invertibly on all current central spaces. In particular (10) of that note is a single approximation on a whole extra unary of the product group. The thresholds and terminal inequalities are unchanged. This proves the relative upper bound with these dependencies. The finite rule takes a union over each common active list as in [horizontal incidences §2](horizontal-incidences.md), without further inversion.

Remove the abelian part away from $D$ and pull back to the cover at the other primes, using the product-step comparison at the former and the half-commutator law at the latter. As before all three chart changes preserve the test family, the list rules and (2) use the same mark, and the multiplicity proof uses the actual types above the one remaining coordinate. This also extends [horizontal factorization](horizontal-factorization.md) including its fixed-threshold intrinsic readings, since $\pm3$ are units. This concludes the reduction. It does not cover unbounded $D$, even for powers of one prime.

## 5. Checks on a separate dependency

I read the local power-box argument with particular attention to the two uses of top digits. These are hand checks of the reductions, not an independent proof of the literature inputs.

* In its (5), multiplying the row coefficient by $L=p^{l-1}$ leaves $-\widetilde T s(b')$ from the column carry on the $i=0$ face since the affine terms cancel. The column coefficient has the opposite sign by skew symmetry. The $k=0$ face sees neither carry after alternating both remaining bits. This gives $F+H=2T$ modulo $p$ in its §3.
* For its (6), the difference-index subset with the same increment at step $t$ is a subset of the original set of rich differences, so the rectangle count on that subset still applies. Extrusion gives a cube with affine restrictions, including the translated face. The quadratic inverse on $V\oplus U$ then needs just one mixed homomorphism, since the rank of the fixed pure $U$ part is bounded by the size of one twisted bias.
* Dividing by the full bilinear phase in its §6 cancels $\bar a_A^T K y_B$ and introduces $-x_A^T K\bar b_B$. The remaining $A$-dependent twist has coefficient divisible by $p$ in the alternating cube sum, since the reductions of its coefficients are additive. Thus after conditioning on the complement, each twist factor in the alternating product together contributes a character of the five *lower* variables. The second application of the slice argument uses $p\alpha$ and $p\beta$ modulo $n$, not $L\alpha$ and $L\beta$. The image bound on the isotropic part controls $K$ because two is a unit, and taking the radical separately controls $\psi$ on its remaining coordinates. No gap was found in these checks.

## 6. Precision check and one-pivot reference

The [checker](code/check_codex_phase_descent.py) verified 5,000 full-precision edge identities and 5,000 crossed determinant identities over moduli 25, 125, 49, 343 and 121. Reducing the second bivector correction to just its low digit passed the field test but failed 4,472 full-precision identities. These are local calculations only.

[Ring charts](ramsey/ring-charts.md) gives the separate one-pivot argument for all fixed odd $D$, including $3\mid D$, under the local box input. Its $\chi_{p,l}$ equals $\lambda_{p,l}$ from §§1–2 here. The ordinary inverse needed for that one-pivot result has order three. The new steps of phase descent and quartic sampling here concern the product estimate.
