# Transfer tests for Erdős 1085, 1109 and 1157

2026-12-27 · [Sources](README.md) · [Volumes I–IV](cohomology.md) · [Earlier assessments](insights.md)

These are local mathematical notes. [LIT] reports manuscript claims. [PROOF] marks derivations in this notebook, without independent review or Lean verification. The local project logs describe the questions being tested. Their status reports have not been checked against the server.

| Problem | Closest input | Result of the test |
|---|---|---|
| 1085 | I keeps track of ranks under simultaneous restrictions. | A finite rank argument forces many pairs in a specific range of shared prime powers in the abstract model. |
| 1109 | II tests rational spanning, III–IV measure heights and rank. | Two lines of identical height have isomorphic elliptic quotients and different square-lifting behavior. A marked descent condition is indispensable. |
| 1157 | I separates global intersection length from boundary contributions. | An ordinary divisor calculation gives a proof draft for the generic degree used in §12.97(b) of the twisted-field work. |

## 1. 1085 — how often must several primes separate the same pair?

The [current digit model](../L-erdos-p1085/problem-labelled-AK.md) is a subproblem of the grid approach. The [December 27 summary](../L-erdos-p1085/overnight-2026-12-25-summary.md) records the centred five-prime case as settled over a restricted exponent range. The obstacle here is the number of isolated members when many primes and depths occur. The older finite-field example in [insights §5c](insights.md) by itself says little about this more structured model.

At each prime $p\le Q$, a word alternates class digits in $[p^2]$ and label digits in $[p]$. A prime handles a pair if the first difference is a label, say at depth $j$. For each pair $x\ne y$ let

$$
D_{xy}=\prod_{p\ \mathrm{handling}\ (x,y)}p^{j_p(x,y)}.
$$

This differs from the member-wise maximum-depth product in [D57(k)](../L-erdos-p1085/balanced-k22-node.md). Assume every distinct pair is handled. For every $d=\prod p^{k_p}$ supported on these primes, a prescribed tuple of class prefixes to depths $k_p$ occurs at most $C_0(1+A/d^2)$ times. This capacity counts members regardless of their labels.

### A bound on pairs of intermediate size [PROOF]

For $n$ members, $2\le R<T$ and $Q\ge2$, write $e(R,T)$ for the number of unordered pairs with $R<D_{xy}\le T$. Then

$$
2e(R,T)\ \ge\ \frac{n^2}{\sum_{d\le R}d^3}
      -n-C_0 n\left(QT+\frac{2A}{T}\right).
$$

**Step 1. Small products give a rank bound.** Let $H_{p,j}$ be the zero-one matrix indicating handling at exactly that prime and depth, with zero diagonal. Its rows depend only on the prefix through that label, so it has at most $p^{3j}$ different rows. Define

$$
K_R=\sum_{\substack{d\le R\\p\mid d\Rightarrow p\le Q}}
(-1)^{\omega(d)}\ \mathop{\bigodot}_{p^j\parallel d} H_{p,j}.
$$

Here $\bigodot$ means entrywise product, $\omega$ counts distinct prime factors and the empty term is the all-ones matrix. A summand has at most $d^3$ different rows by simultaneous prefix classification. For any distinct pair with $D_{xy}\le R$ every subset of its handling primes occurs exactly once in this sum with its full handling depths. All other terms vanish. Inclusion-exclusion gives $K_R(x,y)=0$, while $K_R(x,x)=1$.

Consequently any subset with all pair products at most $R$ has size at most $M_R=\sum_{d\le R}d^3$, by restricting to an identity submatrix. In the graph with edges $D_{xy}>R$, putting the vertices in random order and retaining each vertex preceding its neighbors gives an independent set of expected size $\sum_x(1+\deg x)^{-1}\ge n^2/(n+2e_{>R})$. Hence $2e_{>R}\ge n^2/M_R-n$.

**Step 2. Large products are scarce.** If $D_{xy}>T$, multiply its prime factors one at a time, including repetitions, stopping at the first product $d>T$. Then $T<d\le QT$. The two members agree on the class prefixes at $d$ even when the last prime power was only partially used. With $x$ fixed there are at most
$C_0\sum_{T<d\le QT}(1+A/d^2)\le C_0(QT+2A/T)$
choices of $y$. Subtraction gives the claim.

**Consequence.** Take fixed $C_0$, $Q=(\log A)^{300}$ and $n=A^{2/3+o(1)}$. For each fixed $0<\delta<1/24$, put $R=A^{1/24-\delta}$ and $T=\sqrt{A/Q}$. The first term per vertex is at least $A^{1/2+4\delta+o(1)}$, while the large-product loss per vertex is $A^{1/2+o(1)}$. Thus the average number of partners in this intermediate range is at least $A^{1/2+4\delta-o(1)}$. This applies to any subfamily of the same size, including a putative isolated subfamily. In the **depth-one** case each such pair needs more than $\log R/\log Q$ handling primes. At greater depth one deep label disagreement can supply the product.

For the **centred depth-one** subcase with just one repeated class per prime, $H_{p,1}$ has rank at most $p$ because its nonzero block has at most $p$ row types. Products have rank at most $d$ by taking the joint nonzero block. The same proof uses $\sum_{d\le R}d$ and permits $R=A^{1/12-\delta}$ for $0<\delta<1/12$.

[INSTINCT] A candidate extremal family must support this many intermediate pairs. To obtain an exponent gain one needs an upper bound on them using compatibility among label cells. The rank calculation is elementary. The [rank criterion in I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L23339-L23370) concerns arrays of maps satisfying hypotheses for every subobject. It supplies no such upper bound for these words. The graph of positive-energy seams in I has no identified realization here. This leaves both the full grid step and the original real incidence problem open.

## 2. 1109 — what can BSD detect about four close fractions?

The [four-cluster reduction](../L-erdos-p1109/thmL-writeup.md) counts lines $L\subset\mathbb P^3$ with primitive Plücker height at most $Y$. Write $L=(\ell_1:\dots:\ell_4)$ in two parameters. A prime square tuple supplies a point on the quartic $E'_L:z^2=\prod_i\ell_i$, with a rational branch point as origin. This projection forgets the individual square conditions. A saving over the line count requires control of the frequency of **small points admitting the required lift** across the family.

### Same height and elliptic curve, different local lifts [PROOF]

Take the following ordered linear forms:

$$
L=(s,\ s+72t,\ t,\ t+216s),\qquad
L'=(2s,\ s+72t,\ 2t,\ t+216s).
$$

- At $(s,t)=(49,25)$ the first tuple is $(7^2,43^2,5^2,103^2)$.
- The six minors in order $12,13,14,23,24,34$ are $(72,1,1,1,-15551,-216)$ and $(144,4,2,2,-15551,-432)$. Both lists are primitive with height $15551$. Multiplying two forms by 2 multiplies the quartic by 4, so $(s:t:z)\mapsto(s:t:2z)$ identifies the two elliptic curves over $\mathbb Q$ with corresponding branch origins.
- The square pullback of $L'$ has no $\mathbb Q_3$-point. Scale any putative projective square roots to integral coordinates $x_i$ with at least one unit. Absorb the common proportionality factor into $s,t$, which are integral since $2s=x_1^2$ and $2t=x_3^2$. Modulo 3 the tuple of squares is $(2s,s,2t,t)$. A nonzero residue and twice that residue cannot both be squares. All four $x_i$ would be divisible by 3.

This example separates the point-counting data in the line bound. It asserts no actual cluster of four close fractions. Even full knowledge of the unmarked elliptic curve and its BSD invariants gives the same answer for these two curves. In this example a local test on the original cover already distinguishes the lines.

### What the papers still offer

[LIT] [II, spanning certificate](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L30403-L30480) gives a per-curve test. For a chosen subgroup $P$ generated by known points, let $b_m$ be the normalized length of the level-$m$ Selmer quotient by their Kummer images, in units of $\log p$. The criterion $b_{m+1}=b_m$ certifies that $P$ spans rationally. The [failure of a plateau so far](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L30564-L30581) is inconclusive. [IV, estimation from Euler factors](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L24344-L24390) claims eventual exact rank for each fixed variety but gives no certified starting cutoff uniform over the lines.

[INSTINCT] Retain the individual square classes or the marked covering in any family calculation. Even after local sieving, the missing estimate concerns small lifts averaged over moving lines. A regulator alone measures covolume. In rank two the Euclidean lattices with bases $(1,0),(0,T)$ and $(\sqrt T,0),(0,\sqrt T)$ both have covolume $T$ but shortest lengths $1$ and $\sqrt T$ for $T>1$. This illustrates the information missing from a determinant, without claiming either lattice occurs in the family.

The [conditional $2/3$ bound](../L-erdos-p1109/vojta-conditional.md) uses a separate large-sieve input. The [integer theta lower bound](../L-erdos-p1109/thetaLB-writeup.md) in the local notes is of order $\sqrt{N/\log N}$. The stronger $2/3$ lower exponent remains conditional for integer theta. The [LS result](../L-erdos-p1109/lsplus-rounds.md) concerns a specified hierarchy on the edge relaxation. These distinctions matter when assessing the original polylogarithmic goal.

## 3. 1157 — a degree calculation for one family of hosts

The [later twisted-field notes](../L-erdos-p1157/twisted-H.md) and [§12.100](../L-erdos-p1157/attack-log.md) supersede the earlier handover on the A-side. They leave the generic six-letter degree calculation at sketch level. The relevant family is $xy-\kappa x^p y^{p^2}$ in odd characteristic. The main question concerns general linear 3-graphs.

[PROOF, local draft] The [closing-ratio calculation](twisted-degree.md) imposes $\prod_i(y_{i+1}/y_i)=1$ before raising to an inseparable power. Its divisor has simple interior zeros for a generic word. Counting the poles and subtracting the boundary zeros gives
$\bar d(3)=2p^6-p^5-p^4+6p^3-4p^2-4p+5$.
This yields the congruence and size bounds used in §12.97. It avoids assuming an intersection multiplicity of $p$ in the original coordinates.

[INSTINCT] Volume I suggests the bookkeeping. Ordinary curves and valuations suffice for the proof. Moving along a fixed finite-field extension tower still requires the geometric monodromy and exceptional-fiber arguments. The [general inverse step](../L-erdos-p1157/structure-randomness.md) remains outside this calculation. No conclusion for arbitrary hosts follows.
