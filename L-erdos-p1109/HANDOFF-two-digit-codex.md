# Erdős #1109 — common vertices, two full shifts and sumsets, rows 314–330

> **Later status.** Follow-up in [rows 331–339](HANDOFF-rank-gap-codex.md). The common vertex near-size hypothesis in the nested applications is now excluded. The countermodels and separate local statements retain their own hypotheses.

Local continuation of [rows 308–313](HANDOFF-dimension-codex.md). These are research drafts. There has been partial independent AI review and local verification of selected steps. No human review, complete formal verification or priority claim. No new ProofMesh write by this session for these rows.

## 1. Current upper estimate

Let $A\subseteq[1,N]$, $M=|A|\ge1$, with all pair sums squarefree including doubles. The argument only needs at most $p^2/2$ occupied classes for every odd prime $p$. Set
$$
 L=\log(2N),\quad\ell=\log L,\quad n=L/\ell,\quad m=8/11,\quad
 c_*=\log(3\sqrt3/4),\quad a=c_*/2,\quad K=\tfrac12\log(\pi e)-\log4 ,
$$
$$
 C_2=\frac{2c_*}{121}\left(2(1+\log2)-K-\frac{c_*}{11}\right)
   =0.01589826683280548\ldots,\qquad
 P(u)=\min_{d\ge1}\left(\log d+\frac{2u}{c_*}\operatorname{erfc}(d)\right).
$$
The [current estimate, (6)](common-vertex-rate.md) is, for every fixed $\epsilon>0$,
$$
 \boxed{\quad\frac{\log M}{\log N}\le
 m-\frac{4c_*}{121\ell}
 -\frac{C_2+(2c_*/121)P(\ell)}{\ell^2}
 +O_\epsilon(\ell^{-5/2+\epsilon}).\quad}
$$
In particular $P(\ell)=\tfrac12\log\log\ell+o(1)$. The estimate improves lower-order terms. It has no fixed exponent gap below $8/11$. The original polylogarithmic conjecture remains open here.

Read [the three-prime bound](upper-eight-eleven.md) and [the energy alternative](three-prime-energy.md) first. In the relevant range the latter gives $11\log M\le 8\log N+\log\rho+O(\ell)$, where $\rho=\mathcal E_{\mathbb Z}(1_A)/M^3$. For nonempty $T$ maximize the log of the four-variable energy at nonnegative unit $\ell^r$ norm, $r=4/(3-\beta)$, calling the result $F_T(\beta)$. For an optimizer $f$ the vertex law $\mu=f^r$ is each marginal of the law $\Pi$ proportional to the product of the four $f$ values on $X_1+X_2=X_3+X_4$. Its entropy is a subgradient of $F_T$. See [the common-law inverse](sharp-slicing-inverse.md).

* Row 314, [adaptive slicing](adaptive-prime-slicing.md), increases the former integrated coefficient from $0.00990342426\ldots$ to $0.01381252140\ldots$. The two-branch potential is independent of the stronger proof.
* Row 315, [common vertices](common-vertex-slicing.md), gives $C_2$. The upper optimizer produces a set $S$ of vertices each failing few prime tests. At all subsequent relevant parameters, for **every** optimizer on a subset of $S$, first-digit constancy implies second-digit constancy outside a small exceptional set. Multiplying the forced prime squares bounds the available progression. Integrate the derivative on its reindexed length. This pays for both digits on the same vertices.
* Row 316, [the Gaussian tail, §4](sharp-slicing-gaussian-tail.md), gives $c_*/\beta_{\rm loc}(p)=2u+K-P(u)+O(u^{-1/2}(1+\log\log u)^{3/2})$ for $u=\log p$. Add the missing Gaussian tail and apply Christ's [stability theorem, Theorem 1.1](https://arxiv.org/pdf/1406.1210#page=2) a second time. Local examples match this precision.
* Row 317, [the rate proof](common-vertex-rate.md), passes this expansion to the original integers. The cyclic exponential-moment iteration supplies the needed tail exponent without a rate for the arithmetic inverse theorem. For the quantitative prime estimate see Trudgian [Theorem 1](https://arxiv.org/pdf/1401.2689#page=3). The last sections of both rate notes contain the stronger remainders.

## 2. What approaching the coefficient would force

Use [nested-prime-laws.md, (1)](nested-prime-laws.md) for the precise hypothesis. It asks for approach to row 315 within $o(\ell^{-2})$, consistent with row 317. The earlier hypothesis of equality at row 313 is ruled out. For these inverse statements use
$$
 \beta(b)=\frac{c_*}{2\ell-\tfrac12\log\log\ell+K}+\frac b{\ell^2},
 \qquad b(t)=-a\log t,\quad 0<t<1/2,\qquad
 \Psi(b)=m\int_0^b(1-2e^{-z/a})_+\,dz.
$$
A set $T\subseteq S$ attains the limit at $b$ if $\ell^2 F_T(\beta(b))/L\to\Psi(b)$. Attainment passes down to smaller $b$ and, at the same parameter, to any event of optimizing vertex probability at least $\exp(-o(L/\ell^2))$ by a one-slot restriction. Reoptimize after restricting. The new optimizer need not maximize on the original set.

* Row 318 gives nested positive supports $B_t$ for any fixed chain, with log size and entropy $m(1-2t)L+o(L)$ and log difference gcd $2tL+o(L)$. Below $tL$ almost all tested squares divide this gcd. On the active interval $(tL,L/2]$, outside $o(n)$ primes, a single affine ordering through all active layers gives the vertex Gaussian $g(z)=\pi^{-1/2}e^{-z^2}$ at width $p^2/(4\sqrt{\log\ell})$.
* Rows 319–321, [typical prime shifts](typical-prime-shifts.md), [conditional TV](prime-conditional-tv.md), [full shift](full-shift-tv.md) and [endpoint kernels](endpoint-kernels.md), give actual residue total variation for typical fixed prime tuples. Given a full integer difference $h$ weighted by $R_h^2$, $R_h=\sum_x f(x)f(x+h)$, the start with weights $f(x)f(x+h)/R_h$ has the translated Gaussian law in mean TV with scaled covariance $I/3$. The sharp untrimmed scaled collision is $(\sqrt3/(2\sqrt\pi))^d$ in dimension $d$. Conditioning instead on one or two integer endpoints also gives the corresponding residue kernels. The two successive information increments are $d\log(9/8)/2$ and $d\log(3/2)/2$, totaling $dc_*$. These results do not give growing-dimensional product TV.
* Row 326, [support arcs](prime-support-arcs.md), changes the scale of the conclusion from $s$ to the whole prime square. The actual residue support of $A$ fills a half-length progression up to $o(p^2)$ symmetric difference. For genuine squarefree sums, after a unit multiplier and sign it agrees with $1,\ldots,(p^2-1)/2$ up to that error. Any one event attaining the same limit forces the same arc. Thus all its translates and reflections lying in $A$ obey (6) at the same primes.

## 3. Two shifts, positive and negative results

Parametrize $\Pi$ by $(x,x+h+k,x+h,x+k)$. Both shifts together are different data from the two endpoints of one edge.

**Positive under the size hypothesis.** Row 327, [conditional TV, §§6–7](prime-conditional-tv.md), permits all four vertex labels of entropy $o(L/\ell)$ if their additive error under $\Pi$ has entropy $o(L/\ell^2)$. With labels given by reduction modulo any preselected product of $o(n)$ good prime squares, the same statement holds even for log modulus $o(L)$ in this family. Use the small optimized energy of the typical label set on the product group. Consequently observing both shifts modulo this product leaves the starting residue independent in mean TV over the target primes. The exceptional set can depend on the chosen product.

**The full pair under the same hypothesis.** Row 328, [prefix entropy](prefix-entropy.md), reveals the actual residues in increasing prime order. The prefix through $vL$ has entropy $2m(v-t)L+o(L)$. A fraction $m$ of the steps in every fixed subinterval have conditional law close to the unconditional one. The others are individually predictable from earlier coordinates. Nevertheless a *fixed* prefix plus any $o(n)$ preselected extra primes leaves almost every later coordinate independent of all four earlier histories.

Row 329, [two complete integer shifts, (1) and (9)](two-full-shifts.md), gives the starting residue conditional on both complete shifts. Outside $o(n)$ primes the expected KL divergence from the grid Gaussian at the four-slot centre with variance $1/6$ tends to zero. The same holds for typical fixed tuples. A fixed earlier prefix, $o(n)$ extra primes and a preselected variable of conditional mutual information $o(n)$ may be supplied. The key identity in §3 matches the information budget on the diffuse steps. Reordering within a short interval makes any positive fraction of biased primes detectable there. The result gives $I(h;k)=o(n)$. Total variation independence of the full shifts and the mean divergence contributed by the exceptional primes remain unproved.

Row 330, [the linear-size list, §7](two-full-shifts.md), uses the ordered steps supplying new information. All the remaining tested residues can be recovered from these and an error description of entropy $o(n)$. By §8 one can add $o(n)$ further information-bearing primes and use a new error description of entropy $o(n)$ to decode the actual integer exactly by CRT. On that list the vertex and quartet total correlations are $o(n)$ and the conditional KL from the product of the predicted grids given both shifts and the error description is $o(n)$. This is an averaged statement per coordinate. It does not imply joint TV convergence.

**What cannot be inferred merely from the projected laws.**

1. Row 322, [weighted integer example](two-shift-obstruction.md), has the one-prime and full one-shift Gaussian laws and asymptotically independent full shifts, but conditioning on both reveals mean first-digit TV bias $1/(8\pi)$. Equation (3) there isolates the extra reciprocal-weighted eight-factor cube moment that would suffice.
2. Row 323, [an exact optimizing law](two-shift-exact-optimizer.md), still gives bias at least $(2/\pi)^4/2-o(1)$. Use the full $P(u)$ in the denominator of $\beta$ for the interval surplus. The earlier substitution of just $\tfrac12\log\log u$ in the collaboration message was insufficient. The affine transport to genuine squarefree sums changes the ambient scale.
3. Row 324, [the band construction](two-shift-prime-band.md), uses a single hidden quadratic and many sign conditions, exposing this bias simultaneously at every prime in a logarithmic band. Each fixed tuple has product approximation. On the natural scale $\log|A|/\log N\to1$, excluding the original all-prime hypothesis by the three-prime bound. Full-shift pair independence is asserted only in row 322. None of the three examples refutes a conclusion under all the original near-saturation hypotheses.

## 4. Arithmetic constraints beyond prime projections

Row 325, [sumset defects](sumset-defects.md), uses the actual support radius even at auxiliary primes above $L/2$. Active non-singleton optimizer factors at $t$ in a sum inside $A$ satisfy $t\sum_{j\le k}\sqrt j\le k+o(1)$ without the near-size hypothesis. In $S$ the right side is $k/2+o(1)$. Optimizing on a section in $\mathbb Z^2$ then gives a strict energy gap for a balanced decomposition into $C+D\subseteq S$. Each prescribed four-term difference of the selected $C$ coordinates has probability at most $\exp(-\Omega_t(L/\ell^2))$ under the hypotheses of (4), with dependence on the balance margin when used. There is no bound required on the multiplicity in the whole sumset. This excludes nontrivial Cartesian Freiman decompositions of a saturating positive support. Common translates inside that support of any saturating event have only point optimizers at every fixed $b$, and contain no nonconstant arithmetic progression of length comparable to $L^2$. No general factorization of the original set has been obtained.

## 5. Checks and next tasks

* Lean 4.36.0 passed [TwoDigitSlicing.lean](TwoDigitSlicing.lean), [EndpointKernels.lean](EndpointKernels.lean) and [SumsetDefects.lean](SumsetDefects.lean), respectively seven, six and five finite lemmas. [TwoFullShifts.lean](TwoFullShifts.lean) adds five more. The printed dependencies use only the permitted axioms. The analytic proofs are outside these files.
* The five local Python regressions cover [coefficients and tails](code/check_two_digit_slicing.py), [finite kernels](code/check_endpoint_kernels.py), [the cube and the hidden phase](code/check_two_shift_obstruction.py), [section differences, arc counts, simultaneous masks and CRT](code/check_sumset_defects.py), and [weighted integer information identities and reveal orders](code/check_two_full_shifts.py). The tests do not certify any global optimum or asymptotic result.
* The separate Codex collaboration thread contributed the missing-tail optimization and second stability step, shift collision and entropy ideas, the countermodels, the mixed-prime capacity and graph arguments, the arithmetic block variation and the structured-label refinements. It has reported partial checks of the earlier estimates, the band construction, the sumset and support arguments, §6 of the label note and the two-full-shift argument through §5. It contributed the weighted prefix comparison, information identity and extensions to side information and the linear-size list. Both sessions obtained the variable-exponent entropy comparison and short-interval reordering. Its messages are research input, not a proof certificate. No full independent check of the combined chain is claimed.
* Next test whether the transition from independent to predictable prime steps is compatible with actual integer relations on near-extremal supports. The weighted cube moment and the size of the exceptional-prime contribution remain separate targets. Use the simultaneous translate and reflection constraints to study the possible support of a common-start law. Check any proposed two-shift bound against the three models before using it. For the sparse direction see [the common-anchor and marked-walk handoff](HANDOFF-lift-walks-codex.md). Upgrading per-coordinate control to a rigidity statement on a growing vector and forcing a sparse prime-square hit remain open.
