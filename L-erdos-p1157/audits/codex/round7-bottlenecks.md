# Round 7 • horizontal copies and crossing profiles

2027-01-01 CET. Local, unrefereed review through [Ramsey 1208](../../ramsey/progress.md) and [BES §12.836](../../attack-log.md), including the separate 34-line draft of [crossing profiles](../../crossing-profiles.md). No claim of publication, formal verification or priority.

## 1. Ramsey • a finite transfer with linear excess

**New hand derivation, conditional only on a one-copy independence bound and affine density Ramsey.** This addresses the sampling question in the pause record. It treats the prime-field case of [horizontal copies §1](../../horizontal-copies.md). It costs a larger sampling dimension. The coupling in the [four-mark application](../../horizontal-mixed.md) still requires a separate argument.

Write $V=\mathbb F_p^m$, $Z=\bigwedge^2V$. In $H_m$ the neighbours of $(r,z)$ are $(s,z+r\wedge s)$ for $s\ne r$. Suppose the independence fraction of $H_M$ is at most $0<b<1$. Given $\epsilon>0$, take $K\ge M$ so every subset of $\mathbb F_p^K$ of density at least $\epsilon$ contains an affine $M$-space. This follows by multidimensional density Hales–Jewett with disjoint nonempty variable blocks. Take $m\ge K$.

For $j\ge1$ mark $V\times Z^j$ by $0\le f\le1$ of mean $x$. Start uniformly, choose $h$ uniformly in $[j]$, choose $s\ne r$ uniformly, set $z'_h=z_h+r\wedge s$ and resample all other centres independently. Let $\nu_j$ be the expected product of marks on this step. Then
$$
 \boxed{\displaystyle
 \nu_j\ \ge\ \frac{2 b^{2j-2}}{j^3(p^K-1)}
                  (x-b^j-j\epsilon)_+.}                         \tag{A}
$$
For the walk allowing $s=r$, multiply the right side by $1-p^{-m}$.

**Row inequality.** First project the original mark in the ambient space. Put
$$
 U_h(r,z)=\mathbb E(f\mid r,z_h=z),\quad q=b^{j-1}/j,\quad
 D_h=\min(1,U_h/q),\quad d_h(r)=\mathbb E_z D_h(r,z).
$$
At a fixed row write $a_h=\Pr_z(U_h\ge q)$. In the box where all coordinates are high the mark contributes at most $\prod a_h$ by independence of the centres. Charge its complement to the union of the low coordinates. The contribution for coordinate $h$ is $q(d_h-a_h)$. Hence
$$
 \mathbb E(f\mid r)\le \prod_h a_h+q\sum_h(d_h-a_h)
 \le\max\{\prod_h d_h,q\sum_h d_h\}
 \le b^j+\sum_h(d_h-b)_+ .
$$
For the middle inequality maximize the multi-affine expression over $0\le a_h\le d_h$. A zero corner coordinate kills the product. The last inequality follows by clipping the factors at $b$ and using $qjb=b^j$. As a scalar check, exact enumeration of binary row masks on alphabets and powers $(2,1),(3,2),(2,3),(2,4)$ at $b=1/2,2/3,3/4$ passed 190,493 cases with row mass above $b^j$. This checks only the row inequality.

**Independent fibres.** In any independent subset of $H_K$ the fraction of rows whose central density exceeds $b$ is at most $\epsilon$. Otherwise choose an affine $M$-space of such rows. Over rows $t+Lu$, partition the full central fibres by the coset of $z-t\wedge Lu$ modulo $\bigwedge^2\operatorname{im} L$. Each part is a copy of $H_M$ and the mean of their densities exceeds $b$, a contradiction.

**Sampling and deletion.** For each $h$ separately take a uniform linear injection $L:\mathbb F_p^K\to V$ and independent uniform $t\in V,c\in Z$. Use the embedding
$$
 (u,w)\longmapsto(t+Lu,c+t\wedge Lu+(\bigwedge^2 L)w).
$$
The wedge expansion preserves the edge rule. The image of a fixed directed edge is uniform since its nonzero difference maps uniformly and $t,c$ randomize the starting vertex. Select vertices independently with probabilities given by the pullback of $D_h$. Delete one endpoint per surviving selected edge until independent. The mean positive part of the selected row densities above $b$ is at most $\epsilon$ plus the deleted fraction, bounded in turn by $\epsilon$ plus the selected edge count divided by $|H_K|$.

Conditional on $t,L$, the expected selected density at row $u$ is $d_h(t+Lu)$ by averaging over $c$ and the selection. Jensen and the degree $p^K-1$ now give
$$
 \mathbb E_r(d_h-b)_+\le \epsilon+
    \frac{p^K-1}{2q^2}\mathbb E_{H_m\ {\rm edge}}U_h U'_h .
$$
The mean of these last edge products over $h$ is exactly $\nu_j$, because the other centres are independent at the two ends of the ambient walk. Summing proves (A). No resampling of projected marks on a common restricted product is required.

**Application if item 1208 holds.** For primes $p\ge10^7$ use [horizontal finite §6](../../ramsey/horizontal-finite.md) with $x_0=1/(2p)-.0049/p^2$, its dimension $M$, $Q=p^{M(M+1)/2}$ and $b=(\lceil Qx_0\rceil-1)/Q$. Take $\epsilon=(x_0^j-b^j)/j$. This yields a linear bound in $(x-x_0^j)_+$, with denominator $p^K-1$. A smaller positive $\epsilon$ gives positivity even at equality. For $j=1$ use the stronger original (9). The same-degree question with $K=M$ for general $j$ remains open here.

### Checks on item 1208

The following notation is local to [horizontal finite](../../ramsey/horizontal-finite.md). These are targeted checks of the hand proof.

* **§2.** Two different intersecting frequency planes contribute to exactly one common pencil. A nonzero output from identical planes has that same plane and contributes to all $p+1$ pencils. Subtracting $p$ copies is correct. The zero output has already been removed. In the coordinates of [match §3](../../ramsey/horizontal-match.md), the equal-index contribution has entries $j_{ab}k_{ab}-\mathbb E(j_{ab}k_{ab})$. Transposition multiplies both terms by the product sign. At fixed $a$, different indices read independent pairs of arguments two at a time, hence the centered entries are orthogonal. Since $|k_{ab}|\le1$, their squared norm is at most $M_\ell(X)$. For unequal indices Cauchy costs $p^2$, averaging the product of the two row energies costs at most an additional $p$, and summing over pencils costs $p+1$ in squared norm for output multiplicity. This gives the stated error contribution $(p+1)p^{3/2}\sqrt\mu$.
* **§4 (6).** Put $q=[GF^2]$, $s=[G^3]$. Up to $O(r^{16}/x)$, for $H=F^2,G^2$ one has $[DH]=-(1-r)[GH]-r[gH]$, and $[DFG]=(1-r)q+r[gFG]$. Indeed $T$ has multipliers $-1,-r$ on the two positive product sectors and $1,r$ on the negative sectors. Thus $[DFK]=-r[gFP]$. Since $[F^3]$ and $[FG^2]$ are errors, $[JPK]=r([gPK]-q+s)$ and $[(TJ)P^2]=r^2(-q+s-[gP^2])$, using $TJ=K-T^2g$. The exact identity follows from $[JK]=0$, $W=D+b$ and $J^2=P^2-D(P+J)$. After substitution, move $r^2[gP^2]$ to the left and add $r^2[gGP]$ to both sides. On the right $r(1-r)(q-s)+r^2[gGP]=r[DGK]$ to the same precision. This recovers the term $-rbV$ and the signs of both residuals. The error budget of $100r^{16}/x$ per intermediate formula is ample by (2), since each discarded product is paired with a field of ordinary $L^2$ norm at most one.
* **§§5–6.** The last sign follows from $1.02\cdot .0049-.005=-.000002$ and $12/p\le .0000012$. The restriction works given (1). A frequency whose plane contains the chosen line vanishes on the exterior square of its kernel. The retained orthogonal energy gives variance, then high conditional cells, then a coset with enough high rows. The last iteration contradicts the partition into horizontal $p$-cliques.

The main unreviewed geometric input is the independence consequence of [polar pairs](../../ramsey/horizontal-polar-pairs.md) used for the two-dimensional charts. Audit [percent](../../ramsey/horizontal-percent.md), [parity](../../ramsey/horizontal-parity.md), [envelope](../../ramsey/horizontal-envelope.md) and [ovoids §4](../../ramsey/horizontal-ovoids.md) before relying on the threshold. The [small prime calculations](../../ramsey/horizontal-defects.md) for 17, 19, 23 need separate geometric and enumeration checks.

## 2. BES • what survives replacement

**Target.** [Composition §§7,9](../../crossing-composition.md) reduces the positive-density existence problem to disjoint boards $A,B$ with common matching domains and ranges, $B_s^{-1}A_s$ a union of three-cycles, and $M_s=A_s B_s^{-1}A_s$ forming a dense partial Latin table disjoint in board from $B$. Every partial Latin subtable of $A\cup B$ satisfies (H) at all pivots along every subsequence. One may require the boards of $M,A$ to differ on at most $\xi |M|$ entries for any one fixed $\xi>0$. The goal is a single genuine four-set in $M$. Section 9 blocks simply transferring (H) through the composition. Its examples have many witnesses.

**Checks and remaining dependencies.** In [catalogue rounding](../../crossing-catalogue.md) the pair-load error $o(1)$ suffices for bounded-set survival and the conditional load variance after rescaling. Trimming costs $o(N)$ in aggregate at scale $N=n^2$. The fixed-tolerance exponential concentration supports $\exp(o(N))$ prescribed tests with absolute error $o(N)$. In [crossing uniform §§2–5](../../crossing-uniform.md) the two-pin second moment must omit the shared arc before gluing. The argument gives mean control. Uniformity of the board and one other shadow suffices for coverage, while the stated comparison (4) uses all three. Still audit the simultaneous capacity constraints in [odd-group packing](../../crossing-groups.md) and the uniform short descriptions in [integrals §2](../../crossing-integrals.md). No reduction of general free inputs to three uniform shadows is established here.

**Completion of the profile argument conditional on those inputs.** In [profiles (1)](../../crossing-profiles.md) keep the original colouring fixed. Require at least one matched arm to be a nonidentity shift. After replacing shifted matched arms by bounded kernels, a crossed projection error $R(x,v)$ is paired, for fixed $s,u$, with the separate weights
$$
 \mathbb E_y\nu_a(x,y,s)p_d(u,y),\qquad \nu_b(u,v,s).
$$
Both are bounded when the second arm is bounded and the first has bounded endpoint marginals. Thus cut control works. Approximate both crossed projections by bounded step functions before varying a matched kernel. Each term contracts the other arm to a bounded function of $s$, so product tests in $x,y,s$ suffice. This verifies the continuity step in §3.

To pass between each $K_g$ and $\delta$ in **both directions**, start with a colour split of the source. Refine common partitions of the three axes until each colour is within $\eta$ of its box averages against indicator products. A witnessing box raises summed squared projection energies by at least $\eta^2$. The number of boxes is bounded for fixed $\eta$, palette and kernel bound. On each box split the target in the source colour proportions, arbitrarily for zero source mass. From $K_g$ to $\delta$, the resulting constant per box differs in integrated mass from the source colour average by at most the absolute total mass discrepancy of that box. From $\delta$ to $K_g$, test each box's fixed proportion times $K_g-\delta$ against the restricted indicator product. Both errors are $o(1)$ for fixed partitions of bounded complexity by (4), uniformly in their choice. Send $\eta$ to zero after this comparison.

For the reverse sparse step, swap the source and target in [integrals §3](../../crossing-integrals.md). Separation only uses the same catalogue and bounded total masses. Round fractional sparse colours independently per cell once, sharing the result over repeated occurrences. Each normalized linear test has per-cell change $O(n^{-2})$ on at most $n^2$ cells per table. Hoeffding and the catalogue size give simultaneous $o(1)$ error. Telescope using the same completion tests. This gives the reverse inclusion for the joint profile, including repeated slots.

**The excluded case is essential.** Use one colour of [three stars §§1–2](../../three-stars.md), with $n=m2^{3m-1}$, $\delta=1/2$ and $N_4=n^3/(32m)-n^2/8$. All shadows are cut-uniform by [half cap §1](../../half-cap.md) applied at every pivot, using complements and total density for the lower bound. At the packing pivot take one positive shift $g$. Its board lies in the original board. For the one-colour test $(1,1,g,g)$ the actual normalized count is at most the original occupied-square count $1/(8m)$, including repetitions. The constant model predicts
$$
 \delta^2\mathbb E_s(d_s/n)^2=1/16 .
$$
Thus the two-original-arm extension fails even with three uniform shadows. This example has witnesses and does not settle the zero-count case.

## 3. Literature and main repository

* [Hubička–Konečný–Todorčević, Observation 2.1](https://arxiv.org/pdf/2612.40705#page=2) and the [Lean development](https://github.com/janhubicka/lean-density-hales-jewett) supply the multidimensional input. Check `DensityHalesJewett.multidimensional_densityHalesJewett` and the toolchain change from 4.35.0-rc3 to 4.36.0 before reuse. This is an existence input.
* [Reingold–Trevisan–Tulsiani–Vadhan](https://arxiv.org/pdf/0806.0381) give the dense-model separation precedent. The joint palette and singular-arm estimates still need the local proof. [Ehard–Glock–Joos, Theorem 1.2](https://arxiv.org/pdf/1907.09946#page=3) gives a different matching guarantee with relative tests under codegree and degree parameters. It does not directly cover the fractional catalogue above.
* [Ziegler on three-direction boxes](https://arxiv.org/pdf/2612.23315v2#page=2) is relevant to the structured branch. The [high-characteristic inverse theorem manuscript](https://hexagonmath.org/pdf/2612.01742v1) concerns ordinary uniformity norms. Neither directly supplies all-high affine rows here.

Read-only source review of [goldbach-proofs at 8625ab0](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/8625ab0adc8e7527e1752326fb4892358cf8544e). The recursive root listing was truncated. I checked selected subtrees, including `Conjectures/Erdos`, where I found no direct P1157 file. I did not compile the repository or verify import permissions.

* [BenGreen.U4Pruning](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/BenGreen/U4Pruning.lean#L491) at density $p^{-48}/4$ gives a coset of codimension at most 96 with many representations of every direction by 100 weighted differences of high rows. Indeed $a=48+\log_p4$ and $r=\lceil2a\rceil+3$. The coset need not consist entirely of high rows. It is worth testing if an increment can use differences alone.
* [BenGreen.U4Rank](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/BenGreen/U4Rank.lean#L2198) controls mean matrix-rank distance to an additive map by the mean rank of its additivity defect. It can help once such a defect is bounded for alternating-form data. Antisymmetrization costs at most a factor two in rank. It gives no direct bound for real signed crossing matrices.
* [HadamardOrderDivisibleFour](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/MolsTen/HadamardOrderDivisibleFour.lean#L3) matches the three-sign-row obstruction in [star factorization §4](../../star-factorization.md). [SteinerQuasigroupLatin](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/MolsTen/SteinerQuasigroupLatin.lean#L3) offers cancellation lemmas for [MatchedDistance](../../ramsey/MatchedDistance.lean). [LatinTradeSwitchingCertificate](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/MolsTen/LatinTradeSwitchingCertificate.lean#L5) concerns full squares. [LinkRainbowSquare](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8625ab0adc8e7527e1752326fb4892358cf8544e/lean/Conjectures/SteinerFourFiveTwentyOne/LinkRainbowSquare.lean#L3) is specialized to order 21. Neither replaces sparse packing.
