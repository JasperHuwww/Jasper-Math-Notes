# Coding-theory extractions (Agent A, 2026-12-29)

## Conventions
- Format: the 10-point format of `../README.md`.
- Local objects are those of [comparison traces](../../comparison-traces.md) (CT): the sign matrix $q$, the
  matchings $M_z$, the crossed operator $T_B$, the four-label correlation $\Gamma$, and the probe score $P$ of
  CT (4).
- Sources: theorem statements were read from the arXiv PDFs or abstracts on 2026-12-29. The BDWY and DSW PDFs were
  parsed locally with a stdlib text extractor.

## Correction to the task brief [VERIFIED LITERATURE]
- arXiv 2311.00558 is **Kothari–Manohar**, "An Exponential Lower Bound for Linear 3-Query Locally Correctable
  Codes". It is not by Alrabiah–Guruswami–Kothari–Manohar.
- The AGKM paper is arXiv 2308.15403, "A Near-Cubic Lower Bound for 3-Query LDCs from Semirandom CSP Refutation".

---

## E1. Barak–Dvir–Wigderson–Yehudayoff, design-matrix rank (BDWY)

1. **Reference.** BDWY, *Rank bounds for design matrices with applications to combinatorial geometry and locally
   correctable codes*, [arXiv 1009.4375](https://arxiv.org/abs/1009.4375).
2. **Results** [VERIFIED LITERATURE].
   - **Thm 1 = Thm 3.2.** Let $A$ be a complex $m\times n$ $(q,k,t)$-design matrix: at most $q$ nonzeros per row,
     at least $k$ per column, and any two column supports meet in at most $t$ rows. Then
     $\operatorname{rank}A\ge n-(qtn/2k)^2$.
   - **Lemma 3.8.** If $A$ is Hermitian with $a_{ii}\ge L$ and $|a_{ij}|\le\ell$ off the diagonal, then
     $\operatorname{rank}A\ge n/(1+n(\ell/L)^2)$. The proof is $(\operatorname{tr}A)^2\le r\|A\|_F^2$.
   - **Thm 3.6.** Matrix scaling (Rothblum–Schneider), under "Property-S".
   - **Thm 2 = Thm 4.3.** A $\delta$-SG configuration has dimension $<13/\delta^2$.
   - **Thm 3 = Thm 7.2.** A 2-query LCC over $\mathbb C$ correcting a $\delta$ fraction of errors has dimension
     $O(1/\delta^9)$.
   - The field must have characteristic $0$ or large characteristic. Over $\mathbb F_2$ the Hadamard code is a
     2-query LCC of dimension $\log n$, so the bound fails there.
3. **Hypotheses.** *Exact* linear relations $A V=0$, with a sparse design-pattern relation matrix.
4. **Mechanism.**
   - Scale $A$ so that every column has large $\ell_2$ norm and every entry is small (matrix scaling over a
     $q$-cover of the rows).
   - Then $M=A^*A$ is diagonally dominant.
   - Apply the effective-rank inequality $\operatorname{rank}\ge(\operatorname{tr})^2/\|\cdot\|_F^2$.
5. **Local objects.**
   - Columns $q_{\cdot}(k)\in\{\pm1\}^I$.
   - Pair products $P_{kk'}=q(k)\circ q(k')$.
   - Rectangle relations $\Gamma(k(R))\approx\pm1$, that is $P_{k_1k_2}\approx\pm P_{k_3k_4}$.
6. **Available hypotheses.**
   - Positive average rectangle bias, CT (4).
   - Effective-rank information: energy in $O(\tau_B)$ ranks, CT (3).
7. **Missing hypotheses.**
   - (i) *Exact* relations: ours are approximate and hold only on average.
   - (ii) *Linear* relations over a characteristic-0 field: ours are multiplicative, so $\mathbb F_2$-linear.
   - (iii) For the linear version on pair vectors, the relation matrix is a graph incidence matrix with $q=2$:
     - each pair vertex has degree $k\asymp n^2$;
     - the co-degree is $t\le n$.

     Thm 1 then gives $\operatorname{rank}\ge N-(N/n)^2$ with $N=n^2$, which is vacuous.
8. **Candidate transfer.**
   - (a) The only robust part is Lemma 3.8 (the effective-rank inequality). CT already uses it in CT §3: the
     residual fourth moment is at most $\lambda_{\max}$ of the covariance.
   - (b) Matrix scaling could yield a *scaled crossed trace* $\tau_B^{\rm sc}=\inf_{\text{diag }S}$ of the
     trace of a rescaled $T_B$ (row and column weights on labels) [CONJECTURE]. It is useful only where a mark
     has very irregular label loads, where $\tau_B$ may be dominated by heavy labels.
9. **Obstruction** [COUNTEREXAMPLE TO PROPOSED INFERENCE].
   - Take the full group table of $G$ and $q_i$ ranging over ±1 linear characters, all distinct.
   - Every rectangle relation holds *exactly*: $\Gamma(k(R))=1$.
   - The table is a genuine Latin square.
   - The label sign matrix has rank equal to the number of characters used, which is
     $\le|G/G^2[G,G]|\le|G^{ab}|\le k(G)=\tau_B$ (gamma-strengthening §4a).

   So **no rank lower bound derived from Latin, matching and rectangle data alone can contradict rank
   concentration at scale $O(\tau_B)$.** Such a contradiction must use the small-count hypotheses ($N=O(n^2)$ and
   $\mathbb E DK_3=o(1)$ in CT §1), which the character models are not shown to satisfy. This kills task (d) in
   its proposed form.
10. **Next step.** Only the effective-rank and scaling idea remains. Test whether $\tau_B^{\rm sc}<\tau_B$ on the
    45 rational tables used by `code/check_codex_comparison_traces.py` (read-only reuse). Expected gain: small.

## E2. Dvir–Saraf–Wigderson, improved design-matrix rank (DSW)

1. **Reference.** [arXiv 1211.0330](https://arxiv.org/abs/1211.0330).
2. **Results** [VERIFIED LITERATURE].
   - **Thm 1.3.** $\operatorname{rank}A\ge n/(1+q(q-1)mt/(nk^2))\ge n-mtq(q-1)/k^2$.
   - **Cor 1.4.** $\operatorname{rank}A\ge n-ntq(q-1)/k$.
   - **Thm 1.5.** If $k\ge\sqrt{nt}$, then $\operatorname{rank}A\ge n-6mn^2t^3/k^4$, independent of $q$.
3. **Hypotheses.** As in E1.
4. **Mechanism.** A sharper bound on the off-diagonal $\ell_2$ mass of $A'^*A'$ (Lemma 3.4), then the same
   effective-rank step.
5. **Local objects.** As in E1.
6. **Available hypotheses.** As in E1.
7. **Missing hypotheses.** As in E1.
8. **Candidate transfer.** None beyond E1.
9. **Obstruction.** Same as E1. Take the pair-vector design matrix with $N=n^2$ columns, $q=2$, $k=n^2$ and
   $t=n$, and assume the relations were *exact*. Cor 1.4, with its column count equal to $N$, gives $\operatorname{rank}\ge N-Ntq(q-1)/k=N-2N/n=N-2n$.
   So the pair vectors would span dimension $\le2n$. That is weaker than the trivial bound $\le|I|<n$.
   *Vacuous.*
10. **Next step.** None.

## E3. Kothari–Manohar, exponential lower bound for linear 3-LCCs

1. **Reference.** [arXiv 2311.00558](https://arxiv.org/abs/2311.00558).
2. **Result** [VERIFIED LITERATURE, abstract]. A linear 3-query LCC $\mathbb F^k\to\mathbb F^n$ with distance
   $\delta$ has $n\ge2^{\Omega((\delta^2k/(|\mathbb F|-1)^2)^{1/8})}$.
3. **Hypotheses.**
   - Linear code.
   - For every coordinate $u$, a matching $H_u$ of $\Omega(\delta n)$ disjoint triples, each of which recovers
     $x_u$ exactly on codewords.
4. **Mechanism.**
   - From $k$ independent message directions, build a family of XOR instances $\sum_u b_u(x_u+x_C)$.
   - Use Kikuchi matrices at level $\ell$, with the spectral norm bounded by matrix Khintchine plus row pruning.
   - Count long chains. The induction on the "derivation length" gives the $k^{1/8}$.
5. **Local objects.**
   - *Rectangle 3-query structure:* label $k_4$ at cell $(y',z')$ is "recovered" by
     $(k(y,z),k(y,z'),k(y',z))$.
   - *Matchings of size $\Omega(n)$ exist:* pick a transversal $\pi$ of rows to columns and prune collisions.
     There are $n^2$ triples per target cell.
   - *Exact solutions in group tables:* the ±1 characters. The code dimension is
     $\dim_{\mathbb F_2}G/G^2[G,G]\le\log_2n$.
6. **Available hypotheses.** A positive *average* bias, over $i$ and over rectangles, of the products of $q_i$.
7. **Missing hypotheses.**
   - Exactness, or completeness $1-\varepsilon$, *per coordinate and per codeword*. Ours is bias $\Delta$ on
     average.
   - More decisively, **the wrong parameter**: the local "number of approximate codewords" is an *effective rank*
     $R\lesssim\tau_B$. The code dimension of the span is $\log R$ for character families.
8. **Candidate transfer.** "Effective rank $R$ of the rows forces $n\ge2^{(\log R)^{c}}$."
9. **Obstruction** [LOCAL PROOF].
   - The bound only controls $\log(\text{number of codewords})$.
   - Since $R\le n$ always, a bound of the form $n\ge2^{(\log R)^c}$ is vacuous for $c\le1$, and the exponents
     available are $c=1/8$, or $1/4$ (Yankovitz).
   - Hadamard-type character families achieve $R=n^{\Theta(1)}$ in length $n$.

   So 3-LCC lower bounds **cannot constrain $\tau_B$ or the spectral localization**.
10. **Next step.** None, unless a *non-linear, bias-level* LCC bound appears. The smooth version is E4.

## E4. Kothari–Manohar, smooth 3-LCCs and designs

1. **Reference.** [arXiv 2404.06513](https://arxiv.org/abs/2404.06513).
2. **Results** [VERIFIED LITERATURE, abstract].
   - Linear *design* 3-LCC over $\{0,1\}$: $n\ge2^{(1-o(1))\sqrt k}$. Here the correcting sets for each bit form a
     perfect matching, and every pair of coordinates is queried equally often. This is tight up to $\sqrt8$ in
     the exponent.
   - Smooth, non-linear, adaptive 3-LCCs with perfect completeness: $n\ge2^{\Omega(k^{1/5})}$.
   - Completeness $1-\varepsilon$: $n\ge\tilde\Omega(k^{1/(2\varepsilon)})$.
3. **Hypotheses.** Smoothness (each coordinate is queried with probability $O(1/n)$) and completeness.
4. **Mechanism.** Kikuchi graphs for the 3-query structure, plus a design-specific counting of pair co-occurrence.
5. **Local objects.** Rectangle queries are smooth: in a Latin square each label is queried uniformly by the
   triples.
6. **Available hypotheses.** Smoothness holds.
7. **Missing hypotheses.**
   - Completeness is the bias $\Delta$, which corresponds to $\varepsilon\approx(1-\Delta)/2$ close to $1/2$. At
     $\varepsilon\to1/2$ the bound $k^{1/(2\varepsilon)}\to k$ is trivial.
   - Also, the "growing candidate list" of size $L=n/\tau_B$ (task 2a) corresponds to list correction. Kikuchi
     list versions lose $\mathrm{poly}(L)$, and $L=n^{\Omega(1)}$ makes them vacuous.
8. **Candidate transfer.** None.
9. **Obstruction.** Same parameter mismatch as in E3, plus completeness near $1/2$.
10. **Next step.** None.

## E5. AGKM, LDC lower bound via semirandom CSP refutation, and GHKM planted CSPs

1. **References.**
   - Alrabiah–Guruswami–Kothari–Manohar, [arXiv 2308.15403](https://arxiv.org/abs/2308.15403) (STOC 2023).
   - Guruswami–Hsieh–Kothari–Manohar, [arXiv 2309.16897](https://arxiv.org/abs/2309.16897) (FOCS 2023).
2. **Results** [VERIFIED LITERATURE, abstract].
   - AGKM: a $(3,\delta,\varepsilon)$-LDC satisfies $k^3\le n\cdot O(\log^{14}n/(\varepsilon^{32}\delta^{16}))$.
   - GHKM: semirandom planted $k$-CSPs can be solved once there are $\tilde O(n^{k/2})$ constraints.
3. **Hypotheses.** Arbitrary (worst-case) hypergraph, with **random right-hand sides** or a planted assignment.
4. **Mechanism.**
   - Level-$\ell$ Kikuchi matrix $K_\ell(S,T)=\sum_{R:\,S\triangle T=R}b_R$.
   - For any assignment, $x_S^\top K_\ell x_T$ is linear in the instance value, so there is **no decay in the
     bias**.
   - The spectral norm of the randomly signed $K_\ell$ is about $\sqrt{D_\ell\ell\log n}$.
5. **Local objects.**
   - The 4-XOR system "$\prod_{k\in R}x(k)=b_R$" on rectangle label 4-tuples, with $b_R=\operatorname{sign}\Gamma$.
   - Candidate assignments: the rows $q_i$, or the products $h_{ii'}=q_iq_{i'}$.
6. **Available hypotheses.** A positive fraction of the pairs $(i,i')$ have $\mathrm{val}(h_{ii'})\ge\Delta/2$,
   from CT (4) with $h=1$.
7. **Missing hypotheses.** The right-hand sides $b_R$ are not random: they are $+1$ for character models. A
   homogeneous system is always satisfiable by constants and by characters, so refutation is impossible.
8. **Candidate transfer: Kikuchi covering lemma** [LOCAL PROOF of the reduction; eigencount OPEN].
   - *Kikuchi matrix.* Let $K_\ell$ be the unsigned level-$\ell$ Kikuchi matrix of the rectangle hypergraph,
     using the 2|2 split along rows. A row pair $(k_1,k_2)$ at columns $(z,z')$ is moved to row $y'$. This is the
     uncrossed analogue of $T_B$.
   - *Rayleigh quotient.* For $x\in\{\pm1\}^Y$ put $y_x=(\prod_{k\in S}x(k))_S$. Then
     $\langle y_x,K_\ell y_x\rangle/\|y_x\|^2=\bar d_\ell\,\mathrm{val}(x)$. Also
     $\langle y_x,y_{x'}\rangle/\|y_x\|^2\approx\rho^\ell$ with $\rho=\langle x,x'\rangle/n$.
   - *Ky Fan step.* So if $x_1,\dots,x_M$ have $\mathrm{val}\ge\beta$, pairwise $|\rho|\le1-\eta$, and
     $\ell\ge C\log M/\eta$, then
     $$M\le\frac{2d_{\max}}{\beta\bar d_\ell}\ \#\{\mu\in\operatorname{spec}K_\ell:\mu\ge\beta\bar d_\ell/2\}.$$
   - *Consequence.* Covering bounds on the biased products $h_{ii'}$ follow from **eigenvalue counts** of $K_\ell$.
     If the count is $O_\beta(\tau_B)$, the good products are covered by $O(\tau_B)$ balls of radius $\eta$. That
     is strictly stronger than CT (3), which gives only a *positive* share of energy in $O(\tau_B)$ ranks. It also
     avoids the $\Delta^{8h}$ loss in CT (6) and (7).
9. **Obstruction.**
   - Character models show that the eigencount is at least the number of ±1 characters, which is
     $\le\tau_B$. So the count is not excluded, but it is not proved either.
   - The trace method for $\#\{\mu\ge\beta\bar d\}$ needs non-backtracking closed-walk ("even cover") counts of
     the rectangle hypergraph at level $\ell$. Only the level-1, length-4 crossed count, which is $\tau_B$, is
     known locally.
   - The spread-label model satisfies the conclusion trivially, since its products take $2^{O(m)}\ll\tau_B$
     values. So **this does not exclude any current synthetic model**. It only strengthens the localization.
10. **Next step** [EXPERIMENT].
    - Compute $\operatorname{spec}K_2$ (pairs of labels, dimension $\binom n2$) for small group tables
      ($S_3^2$, $\mathrm{Heis}(\mathbb F_3)$, $D_4\times\mathbb Z_2$) and random Latin squares of order $\le12$.
    - Count eigenvalues $\ge\beta\bar d$ and compare with $\tau_B$ and $k(G)$.
    - If the count is $\le C\tau_B$, attempt a trace proof at level 2 by expanding $\operatorname{tr}K_2^{2s}$ in
      crossed walks.

## E6. Hsieh–Kothari–Mohanty, hypergraph Moore bound (Kikuchi reweighting, even covers)

1. **Reference.** [arXiv 2207.10850](https://arxiv.org/abs/2207.10850) (SODA 2023).
2. **Result** [VERIFIED LITERATURE, abstract level only].
   - A trade-off between hypergraph size and the size of the smallest even cover.
   - It settles Feige's conjecture up to a single $\log n$ factor for $k>2$; GKM had lost $\log^{4k+1}n$.
   - It is lossless for graphs. The exact threshold was not read.
3. **Hypotheses.** Arbitrary $k$-uniform hypergraphs.
4. **Mechanism.**
   - A *reweighted* Kikuchi matrix: row weights proportional to degree, plus edge deletion. This removes heavy
     rows without bucketing.
   - A spectral bound on the randomly signed matrix leads to the existence of short even covers.
5. **Local objects.** The rectangle label 4-tuples form a 4-uniform hypergraph with $\ge cn^3$ distinct edges.
   That is far above $n^2\log n$, so short even covers abound.
6. **Available hypotheses.** Dense rectangle hypergraph.
7. **Missing hypotheses.** Even covers carry no information for homogeneous systems: products over even covers
   are identically $1$.
8. **Candidate transfer.** The **reweighting/edge-deletion device** gives a degree-robust spectral bound. For
   Session B ("robustness under arbitrary deletion") and marked tables with irregular label loads, it suggests
   replacing $\tau_B$ by a degree-reweighted crossed trace that is stable under deleting $o(1)$ of the mass
   [CONJECTURE].
9. **Obstruction.** None to the device itself. The gain over $\tau_B$ is unquantified.
10. **Next step.** Formulate $\tilde T_B=W^{-1/2}T_BW^{-1/2}$ with $W$ the label-load diagonal. Check whether
    CT (6) survives with $\operatorname{tr}\tilde T_B^4$ and whether it is monotone under deletion.

## E7. Yankovitz, "A stronger bound for linear 3-LCC"

1. **Reference.** ECCC TR24-036 (2024).
2. **Result** [abstract and secondary citation, NOT fully verified]. $n\ge2^{\Omega(k^{1/4})}$, and
   $2^{\Omega(k^{1/3})}$ for design LCCs.
3. **Hypotheses.** Linear 3-query LCC.
4. **Mechanism.** Not read.
5. **Local objects.** As in E3.
6. **Available hypotheses.** As in E3.
7. **Missing hypotheses.** As in E3.
8. **Candidate transfer.** None.
9. **Obstruction.** Same parameter mismatch as E3.
10. **Next step.** None.

## E8. Representation-theoretic input used in Prop. G (gamma-strengthening §4)

1. **Reference.** Standard character theory, for example Isaacs, *Character Theory of Finite Groups*, ch. 2.
2. **Facts** [VERIFIED LITERATURE, standard].
   - The number of linear characters is $|G:G'|$, and this is $\le k(G)$.
   - Plancherel: $\|f\|_2^2=\sum_\rho d_\rho\|\hat f(\rho)\|_{HS}^2$.
   - Bochner on finite groups: positive-definite functions have PSD Fourier coefficients.
   - The box-norm bound $\|\hat h(\rho)\|_{op}^2\le1/d_\rho$ is in the spirit of Gowers' "Quasirandom groups"
     (2008).
3. **Hypotheses.** $G$ is a finite group.
4. **Mechanism.** Positive-definite Fourier expansion.
5. **Local objects.** The group-table models of synthetic counterexamples (spread-label-model).
6. **Available hypotheses.** All of the above, in group-table models.
7. **Missing hypotheses.** Non-group Latin tables.
8. **Candidate transfer.** Prop. G is already proved locally.
9. **Obstruction.** Small nonlinear irreducibles, as in $S_3^d$.
10. **Next step.** Find a Latin-square analogue of "$\Phi$ is positive definite in the completion shift". The
    natural candidate is the operator $E_{y,y'}$ on completions, which is self-adjoint and positive by the
    Cauchy–Schwarz structure of CT (4).
