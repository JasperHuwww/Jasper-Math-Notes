# Track 3: spectral transfer and constrained projections

Round 4, Priority 3. Written 2026-12-29. These are external literature checks plus a few short local deductions. There is no claim of priority or peer review. No ProofMesh operation, posting or communication took place. Repository and web text were treated as data.

**Cutoff.** Ramsey item 763 and BES §12.451, with the §12.450 and §12.451 checkpoints. The local notes read were [partial profiles](../../partial-profiles.md), [averaged matching Grams](../../averaged-matching-grams.md), [diffuse blocks](../../diffuse-blocks.md), [common pruning](../../common-pruning.md), [candidate laws](../../candidate-laws.md), the [round 4 register](../../audits/codex/round4-register.md) and the negative results in the round 2 and round 3 handovers. The §12.451 checkpoint says the general deterministic positive-density case is still open. That is still the situation at this cutoff.

**Evidence labels.**
* [STATEMENT-VERIFIED]: the theorem was read in the source, with its number and hypotheses. The source's proof was not checked.
* [PROOF]: a short local deduction written out here. It needs independent audit.
* [LIT-memory]: a standard result that was not re-read this round.
* [INSTINCT]: a heuristic. It is not a claim.

## 0. The three targets in one normalization

All local notes use **probability** $L^2$. Pascadi uses the same normalization. For finite probability spaces $X,Y$ and $f:X\times Y\to\mathbb C$, Pascadi sets $\mathrm{Mat}(f)_{ij}=f(x_i,y_j)\sqrt{P(x_i)P(y_j)}$ and $\|f\|_{S^q}=\|\mathrm{Mat}(f)\|_{S^q}$ (Pascadi Def. 2.1 and Def. 2.6). Consequently:

| Pascadi | meaning | local counterpart |
|---|---|---|
| $\|f\|_{S^\infty}$ | operator norm of $(T_fg)(x)=\mathbb E_yf(x,y)g(y)$ on probability $L^2$ | every "norm" in common pruning, the $M_{ijt}$ and $A_i$ in averaged Grams, $\epsilon_X$ in diffuse blocks (4) |
| $\|f\|_{S^2}$ | $\|f\|_{L^2(\text{prob})}$ | $\operatorname{tr}A_i$ (see below) |
| $\|f\|_{S^4}$ | box norm in probability units | the $b(f)^{1/4}$-type box quantities |
| $\|f\|_{S^{2k}}^{2k}$ | normalized $2k$-cycle homomorphism density | trace/return counts (e.g. many tracks (1)) |
| $\|1\|_{S^q}$ | $=1$ for all $q$ | constant singular value one |

The ordinary unnormalized Frobenius norm of an $n\times n$ $0/1$ matrix $U$ (as in [candidate laws §4](../../candidate-laws.md), $E_1$) equals $n\|U\|_{S^2}$. Hence $E_1=o(n^2)$ there means normalized $S^2$ error $o(1)$.

**Flattening dictionary** [PROOF, direct computation]. In averaged Grams §1, fix the base row $i$. Let $F_i(x,(j,t,y))=D_{ijt}(x,y)$ on the fibre over $i$ times the uniform probability space of triples $(j,t,y)$, where $D$ is the density of $M_{ijt}$ relative to uniform measure. Then $A_i=\mathbb E_{j,t}M_{ijt}M_{ijt}^*$ is unitarily equivalent to $\mathrm{Mat}(F_i)\mathrm{Mat}(F_i)^*$. So
$$
 \lambda_k(A_i)=\sigma_k(F_i)^2,\qquad \operatorname{tr}A_i=\|F_i\|_{S^2}^2=\mathbb E_{x,j,t,y}D_{ijt}(x,y)^2 .
$$
The Gram-tail condition (3) of averaged Grams is a Schatten-*tail* condition on one flattened function per row. Diffuse blocks (4) is the same condition after removing the constant direction.

The three targets of the brief are therefore:
* **(T1) local cut**: averaged Grams (1), equivalently (C)/(H) on partial Latin squares by its §4;
* **(T2) Gram tail**: averaged Grams (3) or diffuse blocks (4);
* **(T3) one-sided majorization**: common pruning (1), $P(E,F)\le C\Pr E\Pr F+\epsilon$, and the one-sided domination in diffuse blocks §4.

## 1. Sources

### S1. A. Pascadi, *The sparse regularity method with Schatten norms and entropy*

* **Link and version.** [arXiv:2305.08567](https://arxiv.org/abs/2305.08567), v1 of 15 May 2023, the only version. It has no journal reference. I read the LaTeX source (e-print, main.tex, 3209 lines). Theorem numbers come from the source counters, since theorems are numbered within sections. Printed page numbers could not be read here because no PDF renderer was available, so locations are given by section. [STATEMENT-VERIFIED]
* **Theorem 1.1 (§1, "Sparse regularity lemma").** Let $X,Y$ be finite probability spaces, $f$ arbitrary complex, $\varepsilon\in(0,1)$ and $1\le q<r\le\infty$. Then there are partitions $\mathcal P$ of $X$ and $\mathcal Q$ of $Y$, each of Shannon **entropy** at most $O_{q,r}(\varepsilon^{-O_{q,r}(1)})$, with $\|f-\mathbb E(f|\mathcal P\otimes\mathcal Q)\|_{S^r}\le\varepsilon\|f\|_{S^q}$. There is no $L^\infty$ bound and no cutoff.
* **Theorem 3.3 (§3, simultaneous version).** It covers $k$ functions $f_t:X_{i_t}\times X_{j_t}\to\mathbb C$ on a common list of spaces, each with its own $q_t<r_t$. There are two conclusions:
  * cut-norm approximation with $\max_i\log|\mathcal P_i|\ll_{k,q}\varepsilon^{-\alpha(q,\infty)}$;
  * $S^{r_t}$ approximation with $\max_i H(\mathcal P'_i)\ll_{k,q,r}\varepsilon^{-\alpha(q,r)}$.

  Here $q=\max q_t$, $r=q\min_t(r_t/q_t)$ and $\alpha(q,r)=2^{\max(\lceil\log_2q\rceil,1)}/(1-q/r)$. In both, the error is at most $\varepsilon\max_t\|f_t\|_{S^{q_t}}$. **The constants depend on $k$.** Every function is bipartite, on a pair of the spaces. The key input is Lemma 3.2: the $S^\infty$ norm is attained up to constants by test functions taking dyadic values with $L^2$ norm at most 3, hence of entropy $O(1)$.
* **Lemma 4.1 (§4, sparse cycle counting).** Let $\|f_i\|_{S^{q_i}},\|\tilde f_i\|_{S^{q_i}}\le C$ and $\|f_i-\tilde f_i\|_{S^{r_i}}\le\varepsilon$, with $1/r_i+\sum_{j\ne i}1/q_j\ge1$ for every $i$. Then the $k$-cycle averages differ by at most $kC^{k-1}\varepsilon$. It is two-sided, but **only for cycles**; Cor. 4.2 adds paths. The proof is the cycle-counting inequality of Lemma 2.7(iv), $|\mathbb E\prod f_i(x_i,x_{i+1})|\le\prod\|f_i\|_{S^{q_i}}$ when $\sum1/q_i\ge1$.
* **Useful side facts.**
  * Lemma 2.7(iii): restricting to a rectangle $A\times B$ or conditioning on $\mathcal P\otimes\mathcal Q$ does not increase any $S^q$ norm. So **a common deletion is free**.
  * Lemma 2.9: for $\tilde f(x,y)=\varphi(ax+by)$ on an abelian group $G$ with $\gcd(|G|,ab)=1$, $\|\tilde f\|_{S^q}=|G|^{-1}\|\hat\varphi\|_q$.
  * Remark after Thm 3.3: entropy can be converted to a bounded number of parts by discarding a small set of elements.
  * Remark at the end of §3: a constructive SVD proof works "at the expense of" cutoffs $1_{R_i^c\times R_j^c}$ with small exceptional sets.
  * Open Problem 2.8: hypergraph analogues of Thm 3.3 and Lemma 4.1 are open.
  * Appendix C, Thm C.3: weak *relative* regularity with logarithmic energy, cut norm $\le\varepsilon\sqrt{\mathbb E f\log(f/\nu)}$.
* **Variable dictionary.** Pascadi's $X,Y$ are a base row and column set, a fibre, or a lifted tuple space. His $f$ is a density relative to product measure: $r1_K$ for an internal matching $K$, $D_e$ in diffuse blocks, the crossing kernel $W$ in averaged Grams. His density norm $\|f\|_{S^q}$ is a trace or return count. His uniformity norm $S^\infty$ is the local operator norm.
* **Resulting bounds or obstructions** [PROOF, short]:
  1. *A single internal transition is outside the method.* For a complete matching $K$ on an $r$-point fibre, $\mathrm{Mat}(r1_K)$ is a permutation matrix. Hence $\|r1_K\|_{S^q}=r^{1/q}\to\infty$ for every $q<\infty$. Also $\|r1_K-\mathbb E(r1_K|\mathcal P\otimes\mathcal Q)\|_{S^\infty}\ge\sigma_{|\mathcal P|+1}(\text{permutation})=1$, since the conditional expectation has rank at most $|\mathcal P|$ (Eckart–Young). No regularity lemma of any complexity compresses one transition. Any gain must come from averaging over $(j,t)$ before taking norms, which is exactly what averaged Grams §2 does.
  2. *The triple structure of a Latin table is outside the method.* For a complete Latin square of order $m$, flatten $f(i,(j,s))=m1[B(i,j)=s]$ on rows times (columns, letters). Then $\mathrm{Mat}(f)\mathrm{Mat}(f)^*=I_m$, so $\|f\|_{S^q}=m^{1/q}$. The three two-dimensional shadows are dense, so there Pascadi reduces to dense weak regularity, which sees no triple information.
  3. *Schatten bounds imply Gram tails, trivially.* For any fixed $q$, Markov on eigenvalues and Jensen (since $2/q\le1$) give
  $$
  \mathbb E_i\lambda_{k+1}(A_i)\le\big((k+1)^{-1}\,\mathbb E_i\|F_i\|_{S^q}^q\big)^{2/q}.
  $$
  So uniformly bounded $\mathbb E_i\|F_i\|_{S^q}^q$ implies (T2) for every $q$. Thm 1.1 adds nothing for (T2) beyond this. For $q=2$ this is the trace bullet of averaged Grams §6.
  4. *Diffuse blocks §7 sits strictly outside every fixed Schatten class.* See P3 below. The eigenvalue test there is a genuine gain in the test over density-norm hypotheses.
* **Missing input.** The four-slot crossing of averaged Grams is a product of four transitions with a common pivot. It is not a bipartite function on a pair of spaces. One could apply Thm 3.3 to the averaged crossing kernel $W$ on the tuple space. But then $\mathbb E(W|\mathcal P\otimes\mathcal Q)$ is not a product of four single-slot matrices $M_{ijt}$, which is the form averaged Grams (2) needs. The needed tool is a product-structured, hypergraph-type Schatten regularity lemma. That is Pascadi's open problem 2.8.
* [INSTINCT] For random-like crossings, $\|W\|_{S^q}$ can stay bounded only for $q$ above roughly $2\log N/\log L=8$ ($N=(mr)^4$ tuples, $L=mr$ letter pairs). This matches the eight-coordinate tests of partial profiles, but nothing is proved here.
* **Benefits.** [Averaged matching Grams §§2, 6](../../averaged-matching-grams.md) (dictionary and the trace/tail relation) and [diffuse blocks §§6–7](../../diffuse-blocks.md).

### S2. Alon–Coja-Oghlan–Hàn–Kang–Rödl–Schacht

* **Source.** *Quasi-randomness and algorithmic regularity for graphs with general degree distributions*, SIAM J. Comput. 39(6) (2010) 2336–2362; ICALP 2007 extended abstract. I read the full version [PDF on M. Schacht's homepage](https://wwwp2.math.uni-hamburg.de/home/schacht/2010/xquasi.pdf), Theorem 1, p. 2. [STATEMENT-VERIFIED]
* **Theorem 1.** There is an absolute $\gamma>0$ such that for every graph $G$ and $\varepsilon>0$: **Disc$(\gamma\varepsilon^2)$ implies ess-Eig$(\varepsilon)$**. That is, after deleting a vertex set of volume at most $\varepsilon\,\mathrm{vol}(V)$, all nontrivial eigenvalues of the normalized Laplacian minor lie in $(1-\varepsilon,1+\varepsilon)$. The converse direction is ess-Eig$(\varepsilon)$ implies Disc$(10\sqrt\varepsilon)$. The proof uses Grothendieck's inequality and SDP duality. The authors say the quadratic loss is optimal up to $\gamma$ (§6). Disc is measured against $\mathrm{vol}(S)^2/\mathrm{vol}(V)$ with error $\varepsilon\,\mathrm{vol}(V)$.
* **Dictionary.** Volume weights correspond to the matching marginals. "Cut to spectral after one deletion" is the conclusion of [common pruning](../../common-pruning.md) for a **single** kernel, with **no** upper-discrepancy hypothesis (1) and no domination.
* **Gap.** It is stated for one graph. It does not give a common deletion for an unbounded family $R_\alpha$. That simultaneity is exactly what common pruning adds.
* **Benefits.** Prior art and rate for common pruning §§1–2. Expect a quadratic rate $\varepsilon\mapsto\varepsilon^{1/2}$ to be the natural one.

### S3. Bilu–Linial, *Lifts, discrepancy and nearly optimal spectral gap*

* **Source.** [arXiv:math/0312022](https://arxiv.org/abs/math/0312022), v3 of 8 Apr 2004; Combinatorica 26 (2006). Lemma 3.3 is in §3, Corollary 5.1 and Theorem 5.1 are in §5. [STATEMENT-VERIFIED]
* **Lemma 3.3.** Let $A$ be real symmetric with row $\ell^1$ norms at most $d$, diagonal entries $O(\alpha(\log(d/\alpha)+1))$, and $|uAv|\le\alpha\|u\|\|v\|$ for all disjointly supported $0/1$ vectors. Then the spectral radius is $O(\alpha(\log(d/\alpha)+1))$.
* **Theorem 5.1.** The logarithm is **necessary**: there are $(d,\alpha)$-jumbled graphs with second eigenvalue $\Omega(\alpha(\log(d/\alpha)+1))$. Corollary 5.1 is the converse of the expander mixing lemma.
* **Dictionary.** Common pruning §2 (dyadic bins, the band $|i-j|\le L$, cost $4(2L+1)t+8C2^{-L}$) is this argument. Optimizing $L\approx\log(1/t)$ gives $O(t\log(1/t))$, which is Bilu–Linial's $\alpha\log(d/\alpha)$ with $d\leftrightarrow C$.
* **Obstruction.** From rectangle-only hypotheses the $\log$ loss cannot be removed in general (Thm 5.1). It is harmless for the qualitative $o(1)$ statements.
* **Benefits.** Rate remark in common pruning §2.

### S4. Grothendieck–Pietsch and noncommutative Grothendieck (Pisier's survey)

* **Source.** G. Pisier, *Grothendieck's theorem, past and present*, Bull. AMS 49 (2012) 237–323; [arXiv:1101.4195](https://arxiv.org/abs/1101.4195), v3 of 4 Jun 2011. Theorem 2.1 (classical GT, factorization form) is on p. 7 of the arXiv version; Theorem 7.1 is the noncommutative GT. [STATEMENT-VERIFIED]
* **Theorem 2.1.** For a bounded bilinear form $\varphi$ on $C(S)\times C(T)$ (finite $S,T$ allowed), there are probabilities $\lambda,\mu$ with
$$
|\varphi(x,y)|\le K_G\|\varphi\|\,(\textstyle\int|x|^2d\lambda)^{1/2}(\int|y|^2d\mu)^{1/2}.
$$
Here $\|\varphi\|$ is the norm against sup-norm-unit inputs, i.e. the $\infty\to1$ norm. For real inputs this is at most 4 times the set cut norm.
* **Theorem 7.1.** For a bounded bilinear form on C*-algebras $A\times B$, there are states $f_1,f_2,g_1,g_2$ with
$$
|\varphi(x,y)|\le\|\varphi\|\,(f_1(x^*x)+f_2(xx^*))^{1/2}(g_1(yy^*)+g_2(y^*y))^{1/2}.
$$
* **Local consequence: P4, common deletion from Pietsch for finitely many tests** [PROOF]. Let $R_1,\dots,R_N$ be kernels between probability spaces with $\infty\to1$ norms at most $\varepsilon$. Apply Thm 2.1 to each, set $\bar\lambda=N^{-1}\sum\lambda_\alpha$, and delete $\{d\bar\lambda/dP>\Lambda\}$ (likewise on the other side). The deleted measure is at most $1/\Lambda$ per side, and on the remainder every $R_\alpha$ has operator norm at most $K_G\varepsilon N\Lambda$. With $\Lambda=(\varepsilon N)^{-1/2}$ this gives norm $\le K_G(\varepsilon N)^{1/2}$ and deletion $\le2(\varepsilon N)^{1/2}$.
  * No domination, marginal bound or upper discrepancy is used.
  * It needs $N=o(1/\varepsilon)$ and the family fixed before the deletion. Tests inside the norm may then be adaptive, because the conclusion is a norm bound.
  * For unbounded or adaptive families of operators, common pruning's domination plus (1) remains necessary. Nothing in S1, S2 or S4 replaces it.
* **Local consequence: split ends.** Theorem 7.1 is the abstract form of the "sum controlled on different ends" in averaged Grams §4. A bounded bilinear functional of an operator variable is always controlled by a row part $f_1(x^*x)$ plus a column part $f_2(xx^*)$. The states are arbitrary density matrices, though. A **tail** condition (rank-$k$ approximability of the states) is extra and is not supplied by GT. [LIT-memory] The noncommutative Khintchine inequality for $p<2$ (Lust-Piquard–Pisier) has the same row-plus-column infimum, $\inf_{x_k=y_k+z_k}\|(\sum y_k^*y_k)^{1/2}\|+\|(\sum z_kz_k^*)^{1/2}\|$. This is the random-sign version of the split; its statement was not re-read.
* **Benefits.**
  * [Common pruning §3](../../common-pruning.md): with finitely many sectors or entries, P4 removes hypothesis (1).
  * [Averaged Grams §4](../../averaged-matching-grams.md): the split variant is the expected row/column structure. The constant 3 there is consistent with the triangle inequality for two separately compressed pieces.

### S5. Sparse regularity and counting relative to majorants

* **Conlon–Fox–Zhao.** *Extremal results in sparse pseudorandom graphs*, Adv. Math. 256 (2014) 206–290; [arXiv:1204.6645](https://arxiv.org/abs/1204.6645), v2 Oct 2013. [STATEMENT-VERIFIED]
  * Thm 1.12 is the two-sided counting lemma. Pairs must be $(p,cp^k\sqrt{|X_i||X_j|})$-jumbled with $k\ge\min\{(\Delta(L(H))+4)/2,(d(L(H))+6)/2\}$, where $L(H)$ is the line graph, together with DISC$(q_{ij},p,\epsilon)$ for $G\subseteq\Gamma$.
  * Thm 1.14 is the one-sided counting lemma, with jumbledness $cp^{d_2(H)+3}$. Jumbledness is a **two-sided** spectral or discrepancy bound on the majorant $\Gamma$.
* **Kohayakawa–Rödl and Scott.** Kohayakawa–Rödl sparse regularity assumes **upper uniformity** of the graph, a one-sided density bound $e(U,W)\le Dp|U||W|$ on large sets. Scott, *Szemerédi's regularity lemma for matrices and sparse graphs*, CPC 20 (2011) 455–466 ([arXiv:1010.0628](https://arxiv.org/abs/1010.0628)), removes this hypothesis. [Statement scope read from the abstract only.]
* **Conlon–Fox–Sudakov–Zhao.** *The regularity method for graphs with few 4-cycles*, J. LMS 104 (2021). It uses a dense-pairs cutoff and is cited by Pascadi. Not re-read.
* **Dictionary.** Common pruning (1) is exactly Kohayakawa–Rödl upper uniformity, with additive slack $\epsilon$ and "large sets" replaced by the pruning scale $a=t^2/(8C^2)$. The pruning removes small dense spots instead of assuming there are none. This is the Scott and CFSZ philosophy.
* **Obstruction.** All these counting lemmas count **graphs** $H$ in a majorant. The local boxes are linear 3-graph configurations on seven vertices. Their dense shadows carry no information (S1, item 2).
* **Missing input.** A majorant on the tuple space satisfying (T3). P1 below shows it fails on Cayley hosts.
* **Benefits.** Common pruning §1 (naming) and partial profiles §5 (scope).

### S6. Entropy-increment regularity (Tao; Green)

T. Tao, *Szemerédi's regularity lemma revisited*, Contrib. Discrete Math. 1 (2006) 8–28. This is the entropy and energy-optimization source used in Pascadi §3 (Lemma 3.1 is "following Tao"). [LIT-memory; only seen through Pascadi's citation.] Green's arithmetic regularity lemma (GAFA 2005) was not re-read.

The relevant point is structural. Entropy, unlike part count, is insensitive to tiny parts. In Pascadi this is what lets $S^\infty$, which is tested by $O(1)$-entropy functions (Lemma 3.2), be the uniformity norm. It does **not** circumvent S1 items 1–2: all these lemmas need a bounded density norm.

### S7. Operator-valued decoupling and matrix concentration (scope check)

* de la Peña–Montgomery-Smith, *Decoupling inequalities for the tail probabilities of multivariate U-statistics*, Ann. Probab. 23 (1995) 806–816 ([arXiv:math/9309211](https://arxiv.org/abs/math/9309211)). Tail decoupling holds for Banach-valued, hence operator-valued, kernels with constants depending only on the order. [Statement scope from the abstract.] The four-colour random-slot device in averaged Grams §5 and diffuse blocks §4 is the elementary version. No gain is expected.
* Bandeira–Boedihardjo–van Handel, [arXiv:2108.06312](https://arxiv.org/abs/2108.06312) (v2 Mar 2023; Invent. Math.). Per its sequel, $\mathbb E\|X\|\le\|X_{\rm free}\|+C\|\mathbb EX^2\|^{1/4}\|\mathrm{Cov}X\|^{1/4}(\log d)^{3/4}$ for Gaussian models (Cor. 2.2). [STATEMENT reported in a secondary source, not read in the primary.]
* [LIT-memory] Tropp's intrinsic-dimension matrix Bernstein replaces $d$ by $\operatorname{tr}V/\|V\|$.
* **Answer to "can a trace bound be fibre-size independent".** Every matrix concentration bound found keeps a $\log(\text{dimension})$ or $\log(\text{intrinsic dimension})$ factor. In the averaged-Gram and diffuse-block comparisons the variance proxy is spread over the whole lifted space: centred blocks of norm about $1/m$ in all positions. So intrinsic dimension is comparable to dimension and no gain is visible. The local requirement $\log r=o(m^2)$ comes from nets of size $\exp(o(m^2))$ together with the moment bound. Neither cited family removes it. On the deterministic side, $\operatorname{tr}A_i=\mathbb E D^2$ is fibre-size free **iff** the densities are $L^2$-bounded (S1 dictionary). It fails for every deterministic lift and for both examples of diffuse blocks §7 (P2, P3).

### S8. Structured small-bias lifts

* **Agarwal–Chandrasekaran–Kolla–Madan**, *On the expansion of group-based lifts*, [arXiv:1311.3268](https://arxiv.org/abs/1311.3268), v2 of 17 Dec 2016; SIAM J. Discrete Math. 33(3) (2019) 1338–1373. [STATEMENT-VERIFIED, abstract level] The largest abelian group giving expanding lifts of an $n$-vertex $d$-regular base has order $k_0$ with $2^{\Omega(n/d^2)}\le k_0\le2^{O(nd)}$. The lower bound comes from random cyclic lifts. The upper bound is the analogue of "abelian Cayley graphs need $\log|G|$ generators".
* **Jeronimo–Mittal–O'Donnell–Paredes–Tulsiani**, *Explicit abelian lifts and quantum LDPC codes*, [arXiv:2112.01647](https://arxiv.org/abs/2112.01647), ITCS 2022. They give explicit abelian lifts up to $2^{\Theta(n)}$, derandomizing the trace method. [abstract level]
* **Ta-Shma**, *Explicit, almost optimal, epsilon-balanced codes*, STOC 2017 ([ECCC TR17-041](https://eccc.weizmann.ac.il/report/2017/041/)). Explicit $\varepsilon$-biased sets in $\mathbb F_2^d$ of size $O(d/\varepsilon^{2+o(1)})$. The lower bound is $\Omega(d/(\varepsilon^2\log(1/\varepsilon)))$, attributed to Alon. [abstract level]
* **Dictionary to diffuse blocks §7.**
  * $r=2^d$ is the group order $k$, and the base board is the base graph.
  * The shift list at cell $e$ is the cell's lift label distribution.
  * The eigenvalue in (4) at character $\chi$ and vertex $i$ is $m^{-1}\sum_{e\ni i}|Z_e(\chi)|^2$, the $\chi$-twisted local Gram.
  * The local condition $d=o(mh)$ matches the ACKM exponent scale: $\log k_0$ comparable to $n\cdot$degree up to polynomial factors in $d$.
* **Local consequences** [PROOF]:
  * **P5 (necessity).** Fix $i$ and suppose the shifts in all lists at the occupied cells incident to $i$ span a proper subspace $V$. Take $\chi\ne1$ trivial on $V$. Then $Z_e(\chi)=1$ for every incident $e$, so the eigenvalue at $\chi$ equals the occupied fraction at $i$. Hence (4) with $\epsilon_X\to0$ forces the incident lists to span $\mathbb F_2^d$ at almost all vertices of positive occupied degree. In particular $d\le(\text{occupied degree})\cdot h\le mh$. The sufficient range $d=o(mh)$ of diffuse blocks §7 is sharp up to the $o(\cdot)$.
  * **P6 (deterministic laws).** Put the **same** list $S$ in every cell, with $S$ an $\varepsilon$-biased set. Then every eigenvalue in (4) is at most $\varepsilon^2$, on each of the three parts by the change of variables of §7. So Ta-Shma gives explicit laws with $h=O(d\,\varepsilon^{-2-o(1)})$. But a common list needs $h\gtrsim d/(\varepsilon^2\log(1/\varepsilon))\gg d$. Varying lists are essential to reach $h\to\infty$ arbitrarily slowly at $d=O(m)$. No explicit varying construction was found. The random existence proof of §7 remains the only one.
* **Gain classification.** This is a gain in the class of *laws*, i.e. hosts. The independent index in each cell is still required (diffuse blocks §5 last paragraph). The table is not made deterministic.

## 2. Local deductions referenced above [PROOF]

**P1. Cayley obstruction to (T1) and (T3) at density one.** This is locally known in spirit: quadratic-phase obstructions appear in attack-log §§ near line 3773 and in [QH counterexample](../../qh-counterexample.md). Here is an explicit certificate for the exact forms in the round 4 notes. Let $p$ be an odd prime, $B(i,j)=i+j$ on $\mathbb Z_p$ and $e(y)=\exp(2\pi iy/p)$. Then $H_si=s-i$ and $H_s^{-1}j=s-j$. Put $x=i+j$. The four cells of averaged Grams (1) carry letters $x,s,s,2s-x$. Take
$$
 f(i,j)=e((i+j)^2),\quad k(u,v)=e(-(u+v)^2),\quad g(u,v)=e(4(u+v)^2-4(u+v)v),\quad h(u,v)=e(-4(u+v)u).
$$
* The integrand is $e(4sx-4s^2)\,e(4s^2-4sj)\,e(-4si)=1$ **identically**.
* By Pascadi Lemma 2.9 and the Gauss sum, $\|f\|_{S^\infty}=p^{-1/2}$. Hence its cut norm against real unit-bounded tests is at most $p^{-1/2}$.
* Splitting all four factors into real and imaginary parts, some one of the 16 real terms has modulus at least $1/16$. Its first factor $\mathrm{Re}f$ or $\mathrm{Im}f$ still has $S^\infty\le p^{-1/2}$.

So (1) of averaged Grams, and therefore (H), fails on the complete cyclic table.

Next, with $\tau_sz=s-z$ coordinatewise (with the swap), let $E=\{z:z_1-z_2\in I\}$ (rows) and $F=\{w:w_1-w_2\in-I\}$ (columns), with $|I|=ap$.
* Every move maps $E$ into $F$, so the matching average has $P(E,F)=a$, whereas $C\Pr E\Pr F+\epsilon=Ca^2+\epsilon$. So common pruning (1) fails for $a<1/(2C)$ and $\epsilon<a/2$.
* Taking $U=1_E$ and $V=1_F$ in partial profiles (1) and separated weights (1) gives $\eta\ge a-a^2=1/4$ at $a=1/2$.

On the other hand, the conclusion holds on this host. In $\mathbb Z_p$ the box is the square $\{(i,j),(i+g,j),(i,j+g),(i+g,j+g)\}$, and dense subsets of $\mathbb Z_p^2$ contain $\Omega(p^3)$ of them by multidimensional Szemerédi [LIT-memory]. So (T1) and (T3) are **not necessary**, and **no deterministic bridge from density alone to (T1) or (T3) exists, even at density one**.

**P2. Deterministic Gram flatness.** Use the actual matchings as $M_{ijt}$ in a deterministic lift with lifted density at least $\kappa$ on the fibres of row $i$. Then $A_i$ is diagonal with entries $a_i(x)=\Pr_{j,t}(x\in\mathrm{dom}K^{ij}_t)$ summing to at least $\kappa r$. So at least $\kappa r/2$ of them are at least $\kappa/2$, and $\lambda_{k+1}(A_i)\ge\kappa/2$ once $r>2k/\kappa$. (T2) therefore **fails for every dense deterministic lift with $r\to\infty$** when $M$ is the actual matching.

Conversely, with $M=A_{\mathcal P_i}K A_{\mathcal Q_j}$ (conditional expectations on fibre partitions of bounded size), (T2) holds trivially, since $\operatorname{rank}A_i\le|\mathcal P_i|$. Then all the difficulty sits in the comparison (2) of averaged Grams. For deterministic tables, the Gram-tail formulation moves the problem into (2); it does not shrink it.

**P3. The binary lists of diffuse blocks §7 escape every fixed Schatten class.** Take any lists of length $h$ in $\mathbb F_2^d$ and a fully occupied row. By Parseval, $\sum_{\chi\ne1}|Z_e(\chi)|^2=2^d\mathrm{coll}(p_e)-1\ge2^d/h-1$, where $\mathrm{coll}$ is the collision probability of the empirical list law. So $\operatorname{tr}(1-\Pi)A_i(1-\Pi)\ge2^d/h-1$. By the power-mean inequality over the $2^d-1$ characters,
$$
\sum_{\chi\ne1}\lambda_\chi^{q/2}\ge(1-o(1))\,2^dh^{-q/2}\qquad(q\ge2).
$$
This diverges for every fixed $q$ whenever $h=2^{o(d)}$, **for every choice of lists**. Yet (4) holds for suitable lists with $h\to\infty$ arbitrarily slowly. The eigenvalue test is therefore strictly more permissive than any Schatten density norm, and Pascadi-type hypotheses cannot recover §7.

By contrast, in the plane example of §7 with $h=q_0+1$ line classes, $\sum\lambda_\chi^2=O(1)$, so $S^4$ is bounded while the trace is of order $\sqrt r$. That example is in Pascadi's regime with $q=4$; the binary one is not.

**P4.** See S4. **P5, P6.** See S8.

## 3. Answers to the specific questions of the brief

* **Schatten normalization.** See §0. Every local norm equals Pascadi's probability-normalized $S^q$. Unnormalized Frobenius equals $n\cdot S^2$.
* **Common deletion for adaptive tests.**
  * Yes, for a **fixed finite** family of $N=o(1/\varepsilon)$ kernels, with no extra hypothesis (P4). Tests can be adaptive because the conclusion is a norm bound.
  * Yes, for an arbitrary family dominated by one kernel satisfying the one-sided bound (1) (common pruning; no literature analogue found with family-size independence).
  * Pascadi Thm 3.3 is simultaneous only for $k$ functions with $k$-dependent constants. Its deletions (small parts, $R_i$ cutoffs) are common and harmless by Lemma 2.7(iii).
* **Trace bound independent of fibre size.** It holds iff the density is $L^2$-bounded ($\operatorname{tr}A_i=\mathbb ED^2$). It is sufficient and not necessary for (T2) (P3). Matrix concentration does not remove the $\log$ dimension (S7).
* **Independent blocks.** Everything in diffuse blocks §§2–7 and averaged Grams §5, and P5/P6 here, is a **sufficient condition for independent blocks only**. P2 shows that for deterministic blocks, (T2) is either false (actual matchings) or vacuous (compressed matchings, with (2) carrying all the content).
* **Single transition as a sum controlled on different ends.** Noncommutative GT (Thm 7.1) guarantees a row-plus-column control for any bounded bilinear functional, but with uncontrolled states. The local split (averaged Grams §4) needs vanishing tails of both states. That is extra input with no source found.
* **Gain in the test vs gain in hosts.**
  * *Gains in the test:* averaging over $(j,t)$ before Cauchy; the eigenvalue tail instead of trace or Schatten bounds (P3); one-sided domination (diffuse blocks §4); deletion turning cut into norm (P4, S2, common pruning).
  * *Gains in hosts:* independence across cells; many-track bases; quotient count bounds; ε-biased laws (P6).
  * P1 shows (T1)/(T3) cannot be had from density alone, so any deterministic route needs a host restriction or a dichotomy.

## 4. Strongest negative result

**P1 + P2: no deterministic density-only bridge to any of the three targets.**
* The complete cyclic table (density one) violates the local cut test (1) of averaged Grams, hence (H). The test function has cut norm at most $p^{-1/2}$ and the form is at least $1/16$.
* The same table violates the four-coordinate one-sided majorization of common pruning (1) and partial profiles (1).
* Yet it satisfies the box-count conclusion.
* For deterministic lifts the Gram-tail test is false with actual matchings ($\lambda_{k+1}\ge\kappa/2$), and vacuous after compression.

Any bridge must restrict the host class or pass through a dichotomy (structure versus (C)).

## 5. Search scope

* **Read in full or in the relevant sections:** Pascadi (LaTeX source), ACOHKRS (full PDF text), Bilu–Linial (full text), Pisier survey §§2 and 7, CFZ §1.
* **Abstract or record level only:** Scott, BBvH (via a secondary source), de la Peña–Montgomery-Smith, ACKM, JMOPT, Ta-Shma.
* **Searched without finding a usable statement:**
  * an inverse theorem for failure of a diagonal cut or (H) test in partial Latin squares (an "approximate quadrangle criterion"), which would supply the structured branch of a dichotomy;
  * an operator-valued Frieze–Kannan or product-structured Schatten regularity lemma for four-slot products (Pascadi Open Problem 2.8 states the hypergraph version as open);
  * explicit varying-list small-bias families with $h\ll d$.
* **Not done:** Gowers–Long (round 2 owns it), Kwan–Sah–Sawhney–Simkin random Latin squares as a host class, Green's arithmetic regularity, and printed page numbers for the arXiv PDFs (no renderer was available).
* **Scratch.** Downloaded files and extraction outputs are in the session scratchpad only, not in this repository.

## 6. Recommendations (at most three)

1. **Recast the deterministic step as a dichotomy, not a bridge.**
   * Missing input: an inverse theorem saying that failure of averaged Grams (1) on a dense partial Latin table forces group-like structure on a positive portion. The quadratic phases of P1 are the model obstruction.
   * The structured branch then feeds Priority 1 (group squares).
   * No literature theorem found. This is the main open input.
   * Benefits: [averaged matching Grams §1](../../averaged-matching-grams.md), [partial profiles §5](../../partial-profiles.md), the §12.451 checkpoint.
2. **Use Pietsch (P4) and cite ACOHKRS and Bilu–Linial in common pruning.**
   * For a bounded number of sectors or entries, hypothesis (1) can be dropped, at the cost $\varepsilon\mapsto(\varepsilon N)^{1/2}$.
   * Keep (1) only for unbounded families.
   * Record that the $\log(1/t)$ loss of §2 is unavoidable from rectangle data (BL Thm 5.1).
   * Benefits: [common pruning §§1–3](../../common-pruning.md), [partial profiles §2](../../partial-profiles.md).
3. **Adopt the flattening dictionary $\lambda_k(A_i)=\sigma_k(F_i)^2$ in averaged Grams §6 and diffuse blocks §§6–7.**
   * Record that a trace bound holds iff $\mathbb ED^2=O(1)$, and that any fixed Schatten bound implies (3) by Markov.
   * Record that the binary-list example is beyond every Schatten class (P3), so Pascadi-type density norms are the wrong generalization there.
   * Record that $d\le mh$ is necessary (P5) and that ε-biased common lists give explicit laws only at $h\gg d$ (P6).
