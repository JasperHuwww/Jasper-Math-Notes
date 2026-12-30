# Separable majorants and the two operator questions

The useful extra input is one-sided depolarization. For **both** local labels it permits the same separable majorant $(I+P)/2$ in every dimension. This gives a bound for growing degree as well as fixed degree. Statements labelled [D] below are deductions for testing, independent of any audit of the local drafts.

## 1. Sources and general projections

* [Source, statement and scaling calculation] [Gurvits–Barnum, v2, 19 Dec 2002](https://arxiv.org/pdf/quant-ph/0204159#page=4), Theorem 1 p. 4, Corollary 2 p. 5. On a finite complex bipartite space of dimensions $a,b$, $I+E$ is separable for Hermitian $E$ of **unnormalized Frobenius** norm at most one. Positive rescaling is allowed. No equality of dimensions is needed.
* [Source, proof checked] [Harrow–Montanaro, v6, 4 Nov 2012](https://arxiv.org/pdf/1001.0017#page=11), Lemma 7 p. 11, Lemma 10 p. 12, [Appendix E pp. 36–37](https://arxiv.org/pdf/1001.0017#page=36). For a separable positive contraction $D$ on $\mathbb C^d\otimes\mathbb C^d$, the maximum $h(D)$ of its expectation over unit product vectors satisfies $h(D^{\otimes k})=h(D)^k$ across the two **whole** sides. Only acceptance must be separable. This is a restricted expectation, different from the full operator norm.

[D] For an orthogonal projection $P$ of rank $k$ and positive corank $q$, let $\eta=\min_{\|u\|=\|v\|=1}\|(I-P)(u\otimes v)\|$. Take
$$
c=\max\{q^{-1/2},(1+\sqrt{k})^{-1}\},\qquad D=I-c(I-P).
$$
The two choices apply Theorem 1 to $I-c(I-P)$ directly or to $D/(1-c)=I+P/\sqrt{k}$ respectively (take $D=0$ if $k=0$). Thus $P\preceq D\preceq I$ and $h(D)=1-c\eta^2$. A nonzero $P$ with product-free range is itself **never** separable, since the range of every positive rank-one summand lies in its range.

[D] The Appendix E argument gives $h(\bigotimes_i D_i)=\prod_i h(D_i)$ even for different effects and unequal dimensions, with arbitrary finite extra identity factors. Expand the first effect into positive rank-one products. Each term contracts a whole-side product state to two separate positive matrices on the remaining letters. The sum of their trace products is bounded by $h(D_1)$ by testing the two reduced density matrices. Iterate, then use tensor products of maximizers for equality. In particular $h(\bigotimes P_i)\le\prod_i(1-c_i\eta_i^2)$. This allows entanglement within either side.

## 2. A dimension-free coefficient for the histogram projections

[Source, theorem statement checked] [Pandey–Paulsen–Prakash–Rahaman, v3, 31 Jul 2020](https://arxiv.org/pdf/1805.04583#page=7), eq. (2) p. 3 and Theorem II.9(c) p. 7. The depolarizing channel $A\mapsto tA+(1-t)\operatorname{tr}(A)I_d/d$ is entanglement breaking at $t=1/(d+1)$ for $d\ge2$. The SIC existence question in that paper is irrelevant. In fact for a vector $z$ of independent uniform fourth roots of unity,
$$
A+\operatorname{tr}(A)I=\mathbb E zz^*Azz^*+\sum_j E_{jj}AE_{jj}
$$
by expanding the fourth moments. This gives a finite rank-one decomposition directly, including $d=1$.

[D] Use [histogram return §2](../../ramsey/histogram-return.md) or [histogram compression §§2,4,5](../../histogram-compression.md). For uniform independent $x,y$ and label $r=r(x,y)$ independent of each vertex individually (pivot or switch component), let $P$ project onto $\theta L^2(r)$ for any unit phase $\theta$. In orthonormal point bases, $P_{xy,x'y'}$ is $\theta(x,y)\overline{\theta(x',y')}/|r^{-1}(r(x,y))|$ for equal labels and zero otherwise. For fixed $x,y$ the sum of absolute values over $y'$ with $x'=x$ equals $1/|X|$. Thus the positive partial trace $\operatorname{Tr}_X P$ has absolute row sums at most one, so $\operatorname{Tr}_X P\preceq I$. Applying the unnormalized channel on $X$ gives the separable operator $P+I_X\otimes\operatorname{Tr}_X P$. Add $I_X\otimes(I_Y-\operatorname{Tr}_X P)$ and divide by two.

For any selected coordinates let $N=\sum_i(I-P_i)$, extending by identities. Its summands commute. The simultaneous degree bound becomes
$$
h(1_{N\le h_0})\le 2^{h_0} h(2^{-N})
=2^{h_0}\prod_i(1-\eta_i^2/2)
\le 2^{h_0}\exp(-\tfrac12\sum_i\eta_i^2).
$$
This bounds **squared** projection norms. It replaces the binomial sum even when $h_0=o(\sum_i\eta_i^2)$ and the sum diverges. More generally $t^{I-P}$ is a convex combination of $(I+P)/2$ and $I$ for $1/2\le t\le1$. The same argument gives $t^{-h_0}\exp(-(1-t)\sum_i\eta_i^2)$, exponentially small even for $h_0\le(1-\epsilon)\sum_i\eta_i^2$ with fixed $0<\epsilon<1$ by taking $t$ sufficiently close to one. Use $h_0=2r_0$ for the two factors of degree $r_0$ in compression. It supplies no bound on the cost of the other Fourier expansions, the matched partner estimate, or the joint law under return.

### Measuring the gap

[D] Write $\Delta=\min\|\theta-\alpha(x)\beta(y)\gamma(r)\|_2$ over unrestricted unit phases in probability norm. Then
$$
\eta\le\Delta\le 2(1+\sqrt 2)\eta .
$$
The first inequality tests $\alpha\beta$ against $\theta\bar\gamma$. For the second let $ab$ be a minimizing unit product with both factors of norm one, $P(ab)=\theta w(r)$ and $t=\|w\|_2=\sqrt{1-\eta^2}$. Conditional reverse triangle gives $\||a|-t\|_2,\||b|-t\|_2\le\eta$, hence $\mathbb E|a|,\mathbb E|b|\ge t$ (also at zero). Thus $\||ab|-1\|_2\le\sqrt2\eta$. Replace $a,b$ by their phases, then $w$ by its phase, choosing arbitrary phases at zero. The first replacement costs at most $\sqrt2\eta$ and the last costs at most $(1+\sqrt2)\eta$.

[D] An explicit coarse bound for nonsplitting $m$th roots, $m\ge2$, is
$$
\Delta\ \ge\ \frac{2\sin(\pi/m)}{\sqrt{|X||Y|}\,(s+1)3^{s/2}},
\qquad s\le |X|+|Y|+|\operatorname{im}r|.
$$
Here $s$ is the rank of the cell incidence matrix with one row per cell and one unit entry for each of $x,y,r$. Some integer relation on rows has nontrivial phase product, since otherwise the phases define a character on their lattice, extending to the ambient integer lattice by taking roots in a Smith basis. Select $s$ independent rows and columns giving minor of absolute determinant $d$. Project to those columns, injectively on the row span. Modulo the selected rows the projected lattice has order at most $d$. Partition the signed nonbasis terms of the relation into minimal zero-sum lists in this quotient. Each has length at most $d$ by distinct partial sums. Complete each with basis terms, whose coefficients have absolute values at most $3^{s/2}$ by Cramer and Hadamard ($d$ terms, each numerator bounded by $3^{s/2}$). The completions sum to the original relation by independence. One has nontrivial product and length at most $(s+1)3^{s/2}$. Telescope against a split phase to get the bound.

**Obstruction.** On $r=x+y$ in $\mathbb Z/b$, $b\ge3$, change only $(0,0)$ from $1$ to $e^{2\pi i/m}$. The cells $(0,0),(1,1),(2,-1)$ and $(0,1),(1,-1),(2,0)$ have equal three histograms but unequal phase products. Yet $\eta\le\Delta\le2\sin(\pi/m)/b$. Counting nonsplitting positions alone loses uniformity when either parameter grows. Test the sum of squared phase distances instead.

## 3. Matrix flips, a separate norm problem

The new [averaged flips §§1–3](../../ramsey/averaged-flips.md) provisionally supersedes the derived-degree restriction in [matrix flips §3](../../matrix-flips.md). It combines a small-degree unnormalized trace estimate and a large-degree unsigned estimate in whole-group irreducibles, claiming $6(\alpha+\beta)^{1/5}$ on the probability $L^2$ operator in (5). The [group colours](../../group-colours.md) palette input remains separate. These are local claims, outside this literature review's verification scope.

[Source, specific calculation checked] [Gowers–Hatami, v2, 31 Oct 2016](https://arxiv.org/pdf/1510.04085#page=22), proof of Lemma 5.1 p. 22, uses Schur orthogonality with uniform group measure and matrix-entry squared norm $1/r$ for a degree-$r$ irreducible unitary representation. [D] For the unsigned operator from $u$ to $y$ with blocks $\pi(u)\pi(y)$, its action on the orthonormal input basis $\sqrt r\,\overline{\pi_{ij}(u)}e_k$ is $\pi_{jk}(y)e_i/\sqrt r$, annihilating the orthogonal complement. Thus every nonzero singular value is $1/r$. Reversing the product makes the norm one. The orthogonality calculation has no marked signs in it. The paper's approximate-representation hypotheses concern multiplication on a group, which active Latin rectangles do not supply.

[D] The cut substitution obstruction in matrix flips §2 is quantitatively sharp for the single substitution. For a scalar kernel $C(s,j)$ of probability operator norm $\epsilon$ and $r$-dimensional unitaries $U_j$,
$$
\mathbb E_s\|\mathbb E_j C(s,j)U_j\|_{\rm op}^2\le r\epsilon^2
$$
by bounding the operator norm by Frobenius and applying $C$ entrywise. For the order-$r$ Walsh matrix and $U_j=\operatorname{diag}_t C(t,j)$, the left side equals one and $\epsilon=r^{-1/2}$. Thus even a dimension-free **normalized** Hilbert–Schmidt replacement cannot by itself control the inside operator norm. This example only tests the substitution and gives no counterexample to (3). Searches on vector and noncommutative Grothendieck inequalities, matrix stability, and quasirandom mixing yielded no general high-dimensional replacement for arrays with large unsigned norm. The separability argument concerns a different bipartition and cannot fill that gap.

## 4. Update 2026-12-30 | Direct repetition for arbitrary projections

Start and finish of this update at Ramsey 1084 and BES §12.705. The three original arXiv versions in §§1–2 remain current. A separate recent result removes the partial-trace condition for the **decay bound**.

[Source] [Nilsson, certXiv:2612.00141v2, 21 Dec 2026, Theorem 1 p. 2](https://certxiv.org/pdf/certxiv:2612.00141v2.pdf#page=2). For positive semidefinite scores on finite complex spaces, with the same parties but possibly unequal and varying dimensions, set $g(Y)=\sqrt{h(Y\otimes\bar Y)}$ using product-basis conjugation and regrouping by party. Then $h(Y)\le g(Y)\le\sqrt{h(Y^2)}$ and $g(Y\otimes Z)=g(Y)g(Z)$. Checked the statement and reduction on p. 8, not the complete multiplicativity proof or reported Lean artifacts. [Yang, arXiv:2612.41308v1, 24 Dec 2026, Lemma 2.1 p. 3](https://arxiv.org/pdf/2612.41308v1#page=3) gives the equal-factor bipartite case with a proof in Appendix A attributed to Nilsson. Both are recent preprint inputs.

[D] For **any** local orthogonal projections in §1 and $0<t\le1$, apply this to $Y_i=P_i+t(I-P_i)$ to obtain
$$
h(1_{N\le r})\le t^{-r}\prod_i\sqrt{1-(1-t^2)\eta_i^2}.
$$
For $r=0$ take $t\downarrow0$. This improves §2 since $\sqrt{1-\eta_i^2}\le1-\eta_i^2/2$. For positive $r$ keep the better available bound, since §2 can win at the same $t$. Identity factors cost one. Even Yang's equal-factor version suffices. On $(\bigoplus_i A_i)\otimes(\bigoplus_i B_i)$ put $R=Y_i/\sqrt{h(Y_i^2)}$ on diagonal block $i,i$ and zero elsewhere, omitting trivial zero scores. Then $h(R^2)\le1$ by summing product masses $\sum_i\|a_i\|^2\|b_i\|^2\le1$. Restrict $h(R^{\otimes k})\le1$ to the prescribed sequence of blocks.

[D] This broader statement cannot follow from a uniformly effective separable majorant on each site. For the antisymmetric projection $P_-=(I-F)/2$ with swap $F$ in dimension $d\times d$, $h(P_-)=1/2$. Every separable $D\succeq P_-$ has $\operatorname{tr}(FD)\ge0$ by testing positive products. Hence $\operatorname{tr}D\ge2\operatorname{tr}(P_-D)\ge d(d-1)$ and $h(D)\ge1-1/d$ by averaging a product basis.

**Scope.** Test this bound for projections onto several local labels jointly when their partial trace exceeds one. A positive aggregate distance from products is still needed for a saving, and decay via this estimate requires a diverging sum for uniformly small individual gaps. Retire the group degree question. [Local flips §§1–5](../../local-flips.md) and BES §§12.608–609 now provisionally transfer small unsigned to small signed probability operator norm even without incident cuts, assuming their active transport errors vanish. Nilsson's positive scores do not bound an arbitrary signed matrix with large unsigned norm or the dependent triples in [pinned columns](../../pinned-columns.md).
