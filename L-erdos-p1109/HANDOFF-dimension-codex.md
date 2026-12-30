# Erdős #1109 — exact lifts and the integrated energy estimate, rows 308–313

> **Update, rows 340–344.** [The sequential prime argument](sequential-prime-lifts.md) improves the coefficient of $1/\ell$ by an unspecified positive absolute amount. This excludes the earlier first-correction saturation hypothesis. See [the new handoff](HANDOFF-sequential-codex.md) for the scope of the conditional results and the checks.

Follow-up in [the two-digit handoff](HANDOFF-two-digit-codex.md). The earlier near-equality hypothesis for the integrated bound is excluded by row 314. The new nested support result concerns row 315's coefficient.

2026-12-27. Local proof drafts continuing [rows 303–307](HANDOFF-sharp-slicing-codex.md). No ProofMesh operation by this session for these rows. There is no claim of priority, human review or complete formal verification. The conjectured polylogarithmic upper bound is open in this work.

## Current general bound

Let $A\subseteq[1,N]$ have squarefree sums, including all doubles. Use $M=|A|\ge1$, $L=\log(2N)$, $\ell=\log L$, $V=\log\log\ell$, $c_*=\log(3\sqrt3/4)$ and $K=\tfrac12\log(\pi e)-\log4$. The new draft gives
$$
 \frac{\log M}{\log N}\le
 \frac8{11}-\frac{4c_*}{121\ell}
 -\frac{c_* V}{121\ell^2}
 -\frac{C_{\rm int}+o(1)}{\ell^2},
 \qquad C_{\rm int}=\frac{2c_*}{121}\left(2-K-\frac{c_*}{11}\right)
 =0.00990342426\ldots .
$$
This resolves a one-sided constant at the order previously covered by the bounded remainder. The leading exponent remains $8/11$. The estimate uses half occupancy modulo each odd prime square, so the usual limitation of occupancy methods still applies.

Read [the integrated proof](sharp-slicing-constant.md) with the following dependencies.

1. [Earlier local energy comparison](sharp-slicing.md) and [bounded remainder, §§2–8](sharp-slicing-next-term.md). For $u=\log p$ and $v=\log\log u$, a threshold optimizer has a diffuse restriction with real energy deficit $O(v/u)$, at a sorted Gaussian scale $s\asymp p^2/\sqrt{\log u}$. The error comparing the original energy **from above** to this real energy is $o(1/u)$.
2. [Integrated proof, §§2–4](sharp-slicing-constant.md). At the local transition the cap is slack. The entropy tangent inequality applies without a bound on tiny positive atoms. [A one-sided variation](sharp-slicing-radius.md) forces $p^2/(4s)\ge(1-o(1))\sqrt{\log u}$ by iterating a Gaussian lower bound out to the support radius. An alternative proof uses Christ's [Theorem 1.1](https://arxiv.org/pdf/1406.1210#page=2) and an exterior perturbation. Local examples attain the resulting $\beta_{\rm loc}=c_* /(2u-v/2+K+o(1))$, even with reflection avoidance.
3. [Exact congruences at smaller primes](optimizer-small-primes.md). For an optimal four-variable law each large-prime projection is either exactly constant or has vanishing maximum mass as $\beta\to0$, $p\to\infty$. Below the local threshold, half occupancy forces the first alternative. This uses the maximizing-law inequality and slot argument in [Freiman information, §§1, 4](freiman-information.md).
4. [Integrated proof, §§5–6](sharp-slicing-constant.md). The derivative of the optimized log energy is the entropy at every differentiability point. At $\beta=c_* /(2\ell-V/2+K)+b/\ell^2$ the optimizer is supported in one progression of step at least $N^{e^{-2b/c_*}-o(1)}$ for fixed $b\ge0$. Use the [three-prime size bound](upper-eight-eleven.md) on the progression indices and integrate in $b$. The resulting extra term in the upper bound for $\log(E(A)/M^3)$ is $-(4c_*/11+o(1))L/\ell^2$. Apply [the three-prime energy alternative](three-prime-energy.md). The tensor rank results are independent of this derivation.

## Common integer constraints

Under the weaker hypothesis $\log M/\log N\ge8/11-4c_* /(121\ell)-o(1/\ell)$, let $n=L/\ell$. For any fixed $C>6$ there is $B\subseteq A$ of size $M^{1-o(1)}$ with **simultaneously exact** short affine lifts $Y_p$ for all but $o(n)$ primes of $(CL,2CL]$.

* [Information bound](freiman-information.md). Whiten additive coordinates of an optimizing law. A scalar moment iteration makes a conditional relative entropy test possible even for growing dimension. A separate atom argument bounds the minimum standard deviation of any nonconstant integer additive coordinate below by $L^{2-o(1)}$ in the application.
* [Exact lift extraction](exact-lift-dimension.md). Use CRT on lists of first residues, then group vertices by failed short arcs, reoptimize and keep the positive support. The dimension modulo constants lies between $(4/11-o(1))n$ and $(0.463481+o(1))n$. Each lift basis gives a Freiman isomorphism by reduction modulo the product of its prime squares, of size at most $N^{0.926962+o(1)}$. The four-point example in §5 shows why occupancy at other prime squares does not automatically transfer.
* [Simultaneous tensor ranks](lift-tensor-ranks.md). Work in the lattice of integer additive coordinates modulo constants. All powers $Y_p^{\otimes k}$ satisfy congruences to multiples of the **same** $X^{\otimes k}$, where $X$ is the actual integer coordinate. Combine coprime divisibilities in the quotient by the tensor span and compare volumes. Every subfamily of size $>(a_k+\epsilon)n$ spans $X^{\otimes k}$ for $k=1,2,3$, with $a_1=0.59984458\ldots$, $a_2=2$, $a_3=6$. Tensor ranks in degrees two and three are only linear in $n$. The comparison as written stops giving a saving at degree four.

## Checks and attribution

* The independent AI audit session reported no blocking gap in rows 304–307, supplied the CRT progression step for prime bands comparable to $L$, and reported no substantive gap on an initial read of the information and dimension drafts. It also suggested the entropy improvement in [tensor ranks, §3](lift-tensor-ranks.md). These reports do not certify the full tensor proof or the integrated bound.
* That session identified the union/intersection induction of Green and Ruzsa, [Proposition 6.1 and (6.1)](https://arxiv.org/pdf/math/0307142#page=12), and the relevance of Christ's sharpened inequality. Both were checked against the sources. The older [literature record](literature-and-toys.md) has also been corrected to match [Konyagin, Theorem 1 (1.4)](https://www.mathnet.ru/links/0363d4033e1f57ee0a0a2eb13092c375/im486_eng.pdf#page=2).
* Local Lean 4.36.0 checked all seven statements of [FreimanInformation.lean](FreimanInformation.lean) and all three of [SlicingConstant.lean](SlicingConstant.lean) with only permitted axioms. The files cover selected finite steps including the affine lift, coprime divisibility, exterior perturbation algebra and coefficient identities. The analytic estimates and asymptotic results remain informal.
* [Information tests](code/check_freiman_information.py) passed 39 information cases, six constant tests, 6,817 lift comparisons and 4,095 tensor minors. [Threshold tests](code/check_slicing_constant.py) passed 36 derivative checks, ten Gaussian grid calculations, exterior gain and numerical integration tests, and six high-precision expansion scales. The three-point stationary example required an interval bracketing the first root, since the derivative can change sign twice. Both earlier [local](code/check_sharp_slicing.py) and [endpoint](code/check_gaussian_endpoints.py) regressions passed again.

## Next targets

1. Audit (1)–(8) in [the integrated proof](sharp-slicing-constant.md), particularly the two error scales in (4), the tail propagation in [the direct radius proof](sharp-slicing-radius.md) and the order of the two limits in §5.
2. Under approach to the new bound within $o(\ell^{-2})$, [§7](sharp-slicing-constant.md) forces every optimal support at each fixed $b>0$ to have log gcd $(e^{-2b/c_*}+o(1))L$ and entropy $(8/11)(1-e^{-2b/c_*})L+o(L)$. Determine whether these supports at distinct parameters can coexist on **one** original set. They are not yet known to be nested. Look for an estimate controlling mixed energy among different progression classes.
3. In the first-correction regime, use the low ranks of the quadratic and cubic powers together with the lower rank for each subfamily and the integer congruences. A bare dimension count cannot exclude a family on a low-degree curve.
4. The [sparse Sidon programme](HANDOFF-lift-walks-codex.md) still needs a mechanism forcing the missing second digit. The high-energy hypothesis in the present inverse arguments is unavailable there. Keep the two regimes distinct.
