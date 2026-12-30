# Signed rectangles and the cross-label parity obstruction (Agent C, round 2)

Written 2026-12-29 by Agent C. Scope: the Ramsey partial-Latin-square project, items 600–609 of
`ramsey/progress.md`, and the five Codex files written at 10:51 that day after item 609:
`active-six-cycles.md`, `two-class-loss.md`, `two-class-rank.md`, `sampled-predictions.md` and
`profile-rounding.md`. Scripts are in `literature/round2/agentC/` (Python 3.9 standard library;
run with `python3 -I -B <script>`). Tags: [PROOF] means the full argument is given here; [LIT]
means checked in the primary source; [DATA]; [INSTINCT]; [OPEN]. Audit classes are those of
`round2/README.md`. All Codex results are provisional hand proofs.

**Latest Codex record checked:** `ramsey/progress.md` item 621 (1147 lines, 10:56). Items 610–621
were added during this investigation. They record the five files above (610–617), the new
`minority-cuts.md` (618–620) and a handoff (621). `active-six-cycles.md` was read in full. The
other files were read in their headers, statements and progress summaries only.

---

## 1. Summary

1. **The immediate target (c) has a Codex proof, and my independent audit finds no gap.**
   `ramsey/active-six-cycles.md` (1)–(2) claims, in the half regime with $N=o(n^3)$, for any label
   classes $B,L$ of densities $\beta,\lambda$ bounded below (they may overlap):
   $$\mathbb E_{B,L}(1-d_{bs}^2)\ \ge\ 1-\mathbb E_{B,L}|d_{bs}|\ \ge\ \beta\lambda\max(\beta,\lambda)/144-o(1),$$
   improved in its §4 to $/42$. There is no centre hypothesis. I re-derived every step (§5.1
   below). Status: **VERIFIED SUBJECT TO NAMED LEMMAS**: uniform cuts of $F,G,H$, the angle flip at
   a common symbol, and the clipped-skew replacement. At equal halves this gives $1/1152$, or
   $1/336$ with §4. The proof supersedes `sampled-predictions.md`, `profile-rounding.md` and
   `two-class-rank.md` for this purpose, as the Codex itself records.
2. **Why it works, and why the earlier six-cycle could not.** [PROOF] I prove a no-go statement
   (Proposition C8). In any configuration where each row and symbol occurs in exactly two cells (the
   six-cycles of `square-bias.md` and `prism-errors.md`), the angle flips and the global sign
   product never force a cross-class comparison to be $+1$. Same-class comparisons can absorb the
   parity, with fair marginals, in every configuration except the 3+1 rectangle. [DATA] The
   six-cycle and prism data are exactly consistent with $d\equiv0$ on same-class pairs and
   $|d|\equiv1$ on cross-class pairs ($\mathbb EJ=13/8\ge1$; all 64 class patterns pass). The
   active six-cycle escapes this obstruction through a vertex of multiplicity six: one symbol $z$
   supplies all six arguments. It also uses the factorized prediction form
   $\sigma_e u_b(x)v_t(x)$, whose 36-fold product is identically $+1$.
3. **Wang–Yu (arXiv 2609.10975) exists** and the title and authors match. Theorems 2.1, 2.3 and
   2.4 are correct. I checked each proof independently. They are the standard $\mathbb F_2$
   duality for prescribed cycle parities, plus a torus-grid family of arbitrarily large minimal
   odd obstructions. They give the right language for the item-609 rectangle system, but no
   quantitative tool.
4. **Rectangle-system lemmas** [PROOF]:
   - C1: for the complete family, the violated fraction is at least $\tfrac12-\tfrac1{2(\max(m_1,m_2)-1)}$.
     This is sharp for Hadamard rows, and exact minima were computed for all sizes up to $5\times5$.
   - C2: a Cauchy–Schwarz criterion for weighted families with one-sided conditional independence.
   - C3: a cone (coboundary-expansion) lemma with explicit constants.
   - C4: a soft transfer showing that small cross loss makes the host rectangle system nearly
     satisfiable.
   - C5: a counterexample. A rectangle family of positive density in $B^2\times L^2$ can be
     exactly satisfiable, so item 609's worry is justified.
   - C6: a dichotomy from the square bounds on $S=B\cup L$.
   - C7: an additive-energy reformulation of perfect cross prediction.
5. **Bounded versus growing certificates.** The minimal odd dependences can be arbitrarily large:
   cyclic $K_{2,t}$ chains (§6) and Wang–Yu Theorem 2.4. In Cayley-type models the host
   rectangles are axis-parallel squares. There the obstruction exists only through
   multidimensional Szemerédi, with tower-type constants. [DATA] Local search finds violated
   fractions of only about 0.07–0.13 in $\mathbb F_2^5$–$\mathbb F_2^7$. Rectangle (4-cycle)
   certificates are therefore the wrong currency. The active six-cycle replaces them.

---

## 2. Verification status of Wang–Yu

- **Existence.** [LIT] arXiv:2609.10975v1, math.CO, submitted 10 Sep 2026, 18 pp., CC BY 4.0.
  Title: *Balanced even cycles in signed graphs: Turán bounds, double covers, and parity
  obstructions*. Authors: Lujia Wang and Xiaowei Yu. Checked on the abstract page and the v1
  HTML rendering. The PDF text could not be extracted, so **page numbers are not verified**;
  references below are to section and theorem numbers in HTML v1. Section 2 contains Theorems 2.1,
  2.3, 2.4, 2.7 and 2.8, Propositions 2.2 and 2.6, and Corollary 2.5.
- **Theorem 2.1 (parity criterion).** A graph admits a signing with every $2k$-cycle unbalanced
  iff the $2k$-cycles have no odd dependence. A dependence is a subfamily in which every edge has
  even multiplicity. **Checked [PROOF]:** (⇒) multiply cycle signs over a dependence. (⇐)
  $\mathbf 1\in\operatorname{im}M$ iff $\mathbf 1\perp\ker M^\top$ over $\mathbb F_2$. VERIFIED.
- **Theorem 2.3 (cohomological form).** Such a signing exists iff $\omega_{2k}\in\operatorname{im}\delta^1$,
  iff $[\omega_{2k}]=0$ in $H^2(X_{2k};\mathbb F_2)$, iff every cellular 2-cycle has an even number
  of cells. Solutions form an affine space over $H^1$, and the paper remarks that the argument works
  for prescribed parities on any chosen family. **Checked [PROOF]:** $X_{2k}$ has no 3-cells, and
  $\operatorname{im}\delta^1=(\ker\partial_2)^\perp$ in finite dimension. VERIFIED.
- **Theorem 2.4 (large minimal obstructions).** Take the torus grid $C_m\square C_n$ with $m,n$ odd
  and greater than $2k$, and subdivide the vertical edges into paths of length $k-1$. The only
  $2k$-cycles are the $mn$ faces, the face family is the unique nonzero dependence and it is odd,
  and every proper subgraph is signable. **Checked [PROOF]:** lifting to $\mathbb Z^2$ forces zero
  displacement since $h,v\le2k<m,n$. Then $h,v$ are even and at least 2, so $h=v=2$. The dual of
  the torus is connected, which gives uniqueness, and deleting an edge kills two faces, which gives
  minimality. VERIFIED.
- **Caveat.** The fetch tool reported that its proof write-ups were "reconstructions". I therefore
  rely only on the theorem statements as [LIT] and on my own proofs above.
- **Relevance.** Theorems 2.1 and 2.3, with prescribed parities on a chosen family, are exactly the
  satisfiability theory of item 609's system $\prod R=-1$ on host rectangles: variables are the
  edges $(b,s)$ of $K_{B,L}$ and constraints are chosen 4-cycles. The paper gives **no
  quantitative or robust version**, and no weighted or supersaturation statement. Corollary 2.5
  (no finite forbidden family) is the qualitative shadow of §6 below.

---

## 3. Literature extractions (8-point format)

### 3.1 Wang–Yu, Theorems 2.1 and 2.3 (with Harary switching)
1. arXiv:2609.10975v1, §2, Theorems 2.1 and 2.3 (HTML v1, pages unverified). Harary's balance
   theorem (Michigan Math. J. 2 (1953)) is standard; [not re-fetched].
2. A finite graph and a chosen family $\mathcal C$ of cycles with prescribed parities, over
   $\mathbb F_2$. No weights.
3. Linear-algebra duality: a target $\omega$ is a coboundary iff it vanishes on all cellular
   2-cycles, that is, on all dependences.
4. Local objects: edges $(b,s)\in B\times L$ carry $x_{bs}$ with $R=(-1)^x$; constraints are the
   item-609 host rectangles. Also, for each fixed $s\in L$, the B-cell graph (rows × symbols, edge
   $(i,t)$ labelled $b$) with edge sign $R(b,s)$. Perfect cross prediction says exactly that each
   such signed graph is **balanced**, with switching function $(f(\cdot,s),h(s,\cdot))$ (C7).
5. Available: everything, since the theorem is exact.
6. Missing: robustness. The hosts give approximate constraints on weighted families.
7. Candidate: C3 below (cone lemma) and the certificate bound C3′.
8. `ramsey/progress.md` item 609; `common-cut-rates.md` §4.

### 3.2 Wang–Yu, Theorem 2.4 (large minimal odd obstructions)
1. arXiv:2609.10975v1, §2, Theorem 2.4 and Corollary 2.5.
2. Unweighted graphs, $2k$-cycles, any $k\ge2$.
3. Quadrangulated surfaces with an odd number of faces and a connected dual.
4. In $K_{B,L}$ the simplest analogue is the cyclic chain
   $\{(b,b';s_i,s_{i+1}):i\in\mathbb Z_t\}$ with $t$ odd. It is the unique nonzero dependence, of
   size $t$. Any closed bipartite quadrangulation with an odd number of faces also works, for
   example $K_{2,3}$ on the sphere.
5. Exact.
6. Not applicable.
7. Counterexample C5′: bounded certificates cannot certify every unsatisfiable family. A single
   chain forces only a fraction $1/t$ of violations ([DATA] `check_rectangle_parity.py` Part 4).
8. Item 609 ("may not have positive density").

### 3.3 Gale–Berlekamp / Brown–Spencer line shifts; box norm of a sign matrix
1. Brown–Spencer, Colloq. Math. 23 (1971), on minimizing ±1 matrices under line shifts. This is
   standard; [not re-fetched]. The statement I use is my own Lemma C1, proved here.
2. A ±1 matrix $R$ on $[m_1]\times[m_2]$ with the uniform law on rectangles.
3. $\mathbb E_{\rm all}RRRR=\|R^\top R\|_F^2/(m_1^2m_2^2)\ge\max(1/m_1,1/m_2)$, by the trace and
   rank bound.
4. Complete rectangle families on two label classes.
5. All.
6. Host rectangle laws are not uniform (§4.4).
7. Lemma C1.
8. Item 609 (the $3\times3$, $3\times4$, $4\times4$ tests).

### 3.4 Cone method and coboundary expansion (Gromov; Linial–Meshulam; Kaufman–Kazhdan–Lubotzky; Dinur et al.)
1. Linial–Meshulam, Combinatorica 26 (2006); Gromov, GAFA 20 (2010); Kaufman–Kazhdan–Lubotzky
   (2014); Dinur–Meshulam, agreement and cosystolic testing. All standard; [not re-fetched]. I use
   only the elementary cone argument, proved here as C3.
2. A complex with a "cone" (base vertex) and a filling of each cell by bounded certificates.
3. Define $x$ by a base point. Then $\omega-\delta x$ on a cell equals the $\omega$-sum over a
   bounded certificate.
4. The complete rectangle complex of $K_{B,L}$ with base $(b_0,s_0)$. The certificate is the
   five-rectangle set
   $\{(b_0b,s_0s),(b_0b',s_0s),(b_0b,s_0s'),(b_0b',s_0s'),(bb',ss')\}$, which is an odd dependence.
5. Uniform or dominated measures.
6. The host rectangle law gives no control on certificate marginals (§4.4, §6).
7. Lemma C3 and the certificate bound C3′.
8. Item 609 and the moving-glue replacements in `common-cut-rates.md` §4.

### 3.5 Multidimensional Szemerédi (squares in $G\times G$)
1. Furstenberg–Katznelson (1978). Finite-group versions follow from hypergraph removal (Gowers,
   Ann. Math. 2007; Nagle–Rödl–Schacht–Skokan; Tao). Standard; [not re-fetched].
2. A dense subset of $G^2$ for a finite abelian group $G$. It contains $\Omega_\delta(|G|^3)$
   axis-parallel squares $\{(x,y),(x+h,y),(x,y+h),(x+h,y+h)\}$ with $h\ne0$.
3. Hypergraph removal.
4. In Cayley-type hosts ($t=x+b$) every rows × symbols rectangle with labels $b,b'$ and $s,s'$
   satisfies $b-b'=s-s'$, so the item-609 family is the set of squares in $B\times L$.
5. Only in Cayley models, which have $N=\Theta(n^3)$ and are **not** half-regime hosts.
6. Any group structure in the actual host.
7. [PROOF given LIT] In Cayley models every $R$ violates a fraction of at least $c(1/8)>0$ of the
   squares, because one colour class of $R$ on $B\times L$ has density at least $1/8$ in $G^2$.
   The constant is tower-type. [DATA] Exact $\mathbb F_2$ elimination finds the system
   **satisfiable** for $\mathbb F_2^k$ with $k\le4$ (hyperplane split) and unsatisfiable for $k=5$.
   For $\mathbb Z_n$ it is unsatisfiable for $6\le n\le24$. Local search gives upper bounds of
   0.067, 0.097 and 0.13 for $k=5,6,7$ (`check_group_squares.py`, `anneal_group_squares.py`).
8. Shows that a rectangle-only route must lose removal-type constants.

### 3.6 BES in groups (relevant to C7)
1. Nenadov–Sudakov–Tyomkyn, arXiv:1902.07614, Math. Proc. Camb. Phil. Soc. (2019). [LIT] The
   abstract says it resolves the conjecture "for all finite groups and values of $k$". Also Long,
   arXiv:1902.07693, and Wong, arXiv:1902.07819; Solymosi first proposed the group version.
2. Triple systems $\{(a,b,ab)\}$ built from a group.
3. Group-specific.
4. Lemma C7 shows that perfect cross prediction forces positive additive energy of the profile
   vectors in $\mathbb F_2^L$, hence partial group structure via BSG and PFR.
5. None directly.
6. A bridge from "profiles have group structure" to "the host contains a dense group triple
   system". [OPEN]
7. See §5.4.
8. Superseded for target (c) by `active-six-cycles.md`. This remains a possible route to
   **structure** results.

### 3.7 Polynomial Freiman–Ruzsa in characteristic 2
1. Gowers–Green–Manners–Tao, *On a conjecture of Marton*, arXiv:2311.05762. [LIT] Title, authors
   and abstract checked: it proves PFR (Marton's conjecture) in characteristic 2. Constants were
   not checked on the abstract page.
2. $A\subset\mathbb F_2^n$ with $|A+A|\le K|A|$.
3. Entropic.
4. The profile sets $\{f(i,\cdot)|_L\}$ and $\{h(\cdot,t)|_L\}$ in $\mathbb F_2^L$ (C7).
5. Exact energy under perfect prediction.
6. A Hamming-tolerant (99%/1%) version for approximate prediction.
7. §5.4.
8. Background only; not needed now that target (c) has a direct proof.

---

## 4. The parity framework and proven lemmas

Notation as in `prism-errors.md` and `two-class-loss.md` §1:
$d_{bs}=\frac2n\sum_{x\in A_b}f(x,s)h(s,P_bx)$. Write $\tilde d_{bs}=\mathbb E_{x\in A_b}f(x,s)h(s,P_bx)$
and $u_e(s)=f(x,s)h(s,t)$ on a cell $e=(x,b,t)$. Rectangles are $(b,b';s,s')$ with $b\ne b'$ in
$B$ and $s\ne s'$ in $L$. "Violated" means that the $R$-product is $+1$ when the target is $-1$.

### Lemma C1 (complete family) [PROOF]
For every ±1 matrix $R$ on $[m_1]\times[m_2]$ with $m_1,m_2\ge2$, the fraction of nondegenerate
rectangles with $R$-product $+1$ is at least
$$\tfrac12-\tfrac1{2(\max(m_1,m_2)-1)}.$$
Equality holds iff, for $m_1\le m_2$, $RR^\top=m_2I$ (Hadamard rows).

*Proof.* Let $S=\sum_{b,b',s,s'}R_{bs}R_{b's}R_{bs'}R_{b's'}=\|R^\top R\|_F^2$. The diagonal of
$R^\top R$ gives $S\ge m_2m_1^2$. Rank at most $m_1$ and trace $m_1m_2$ give
$S\ge(m_1m_2)^2/m_1$. Removing the terms with $b=b'$ or $s=s'$ by inclusion–exclusion gives
$$\sum_{\rm nondeg}=S-m_1m_2^2-m_1^2m_2+m_1m_2\ge-m_1m_2(\min-1).$$
Divide by $m_1(m_1-1)m_2(m_2-1)$ to get $\mathbb E_{\rm nondeg}\ge-1/(\max-1)$, and note that the
violated fraction is $(1+\mathbb E)/2$. Equality needs $S=m_1m_2^2$, that is, all eigenvalues of
$RR^\top$ equal. ∎

[DATA] Exact minima: $2\times2$: 0; $2\times3$: 1/3; $2\times4$: 1/3; $3\times4$: 1/3; $4\times4$:
1/3; every size with $\max=5$: 2/5. The bound is attained at $\max=2,4$
(`check_rectangle_parity.py` Part 1). With all target signs $-1$, the violated fraction tends to
$1/2$, not to 0. Item 609's per-rectangle relaxation lost exactly this label dependence.

### Lemma C2 (one-sided conditional independence) [PROOF]
Let $\mu$ be a law on $(b,b',s,s')$ under which $s,s'$ are conditionally i.i.d. given $(b,b')$
(law $\kappa_{bb'}$). Then
$$\mathbb E_\mu RRRR=\mathbb E_{(b,b')}\big(\mathbb E_{s\sim\kappa_{bb'}}R_{bs}R_{b's}\big)^2\ge0.$$
So $\mu(\text{product}=+1)\ge1/2$. Among nondegenerate rectangles the bound is
$(\tfrac12-\pi)/(1-\pi)$, where $\pi=\Pr(s=s')$. If $\mu\ge c\mu_0$ with $\mu_0$ of this form,
the violated mass is at least $c(\tfrac12-\pi_0)$. The roles of the two classes may be exchanged. ∎

**Host check.** The host rectangle law (two rows $x,x'$ through a common symbol pair $(t,u)$, with
B-labels in row $x$ and L-labels in row $x'$) decomposes as
$\mu=\mathbb E_{(t,u)}\nu^B_{tu}\otimes\nu^L_{tu}$. This is conditional independence of
$(b,b')$ and $(s,s')$ given the **symbol pair**, not of $s,s'$ given $(b,b')$. The kernel
$R_{bs}R_{b's}R_{bs'}R_{b's'}$ on pairs is not positive semidefinite, so C2 does not apply.
[PROOF of the decomposition: given $(t,u)$, the rows $x$ and $x'$ range independently over
rows containing both symbols.]

### Lemma C3 (cone lemma; coboundary expansion of the complete rectangle complex) [PROOF]
For any target $\omega$ (a parity per rectangle), let ${\rm inc}(\omega)$ be the probability that a
uniform five-rectangle cone certificate
$D(b_0,s_0;b,b',s,s')=\{(b_0b,s_0s),(b_0b',s_0s),(b_0b,s_0s'),(b_0b',s_0s'),(bb',ss')\}$ has odd
$\omega$-sum. Then
$${\rm inc}(\omega)/5\ \le\ \min_x\Pr_R[\delta x(R)\ne\omega(R)]\ \le\ {\rm inc}(\omega)+1/m_1+1/m_2.$$

*Proof.* Each $D$ is a dependence. For the edges incident to $b_0$ or $s_0$, each appears twice
among the first four rectangles, and those four sum to the fifth. So for any $x$ an odd
$\omega$-sum on $D$ forces a violation in $D$. Each of the five rectangles of $D$ is uniformly
distributed, which gives the lower bound by a union bound. For the upper bound, set
$x(b,s)=\omega(b_0b,s_0s)$ off the base row and column and $x=0$ on them. Rectangles avoiding the
base disagree exactly when $D$ is odd. Those touching the base have probability at most
$1/m_1+1/m_2$. Averaging over $(b_0,s_0)$ completes the proof. ∎

[DATA] On 40 random targets the inequalities hold (Part 2).

**Certificate bound C3′ [PROOF].** Suppose a law $\lambda$ on odd dependences of size at most $k$
satisfies $\Pr_{D\sim\lambda,\,r\in D\text{ uniform}}(r\in\cdot)\le C\mu$. Then every $R$ violates
$\mu$-mass at least $1/(kC)$, because each odd dependence contains a violation. LP duality
(fractional packing) explains the converse direction up to an integrality gap.

### Lemma C4 (soft transfer: small cross loss implies a nearly satisfied host rectangle system) [PROOF, subject to the angle flip]
Let $\mu$ be uniform on the $M$ host rectangles $(x,x';t,u)$ described after C2, and assume
$M\ge m_0n^4$. Put $R=\operatorname{sign}d$ on $B\times L$ and
$\varepsilon_\times=\mathbb E_{B,L}(1-|\tilde d_{bs}|)\le\mathbb E_{B,L}(1-\tilde d_{bs}^2)$. Then
$$\mu(R\text{-product}\ne-1)\ \le\ \varepsilon_\times/(2m_0)+o(1).$$

*Proof.* If the four row-$x$ predictions
$u_{(x,b,t)}(s),u_{(x,b,t)}(s'),u_{(x,b',u)}(s),u_{(x,b',u)}(s')$ agree with $R$, then the
$R$-product equals $h(s,t)h(s',t)h(s,u)h(s',u)=h(s,u)h(s',t)$, which is $-1$ by the angle flip in
row $x'$. A given erroneous pair $(e,s)$ determines $x'=T_st$ and leaves at most $n$ choices of
$u$; similarly for the other three slots. The number of errors at $(b,s)$ is
$|A_b|(1-|\tilde d_{bs}|)/2\le n(1-|\tilde d_{bs}|)/2$. Summing gives at most
$4\cdot n\cdot n|B||L|\varepsilon_\times/2\le n^4\varepsilon_\times/2$. Flip failures contribute
$o(n^3)\cdot n$. ∎

**Consequence.** Any lower bound $\min_R\mu(\text{viol})\ge c$ yields $\varepsilon_\times\ge2m_0c-o(1)$.
So the rectangle route of item 609 is a valid sufficient strategy, but only if the host rectangle
law is far from satisfiable. C5 shows that density alone does not give that.

### Counterexample C5 (positive density does not force violations) [PROOF + DATA]
Split $B=B_1\sqcup B_2$ and $L=L_1\sqcup L_2$, and let
$F^*=\{(b,b';s,s'):b\in B_1,b'\in B_2,s\in L_1,s'\in L_2\}$, which has density about $1/16$ in
$B^2\times L^2$. Take $R(b,s)=\psi(s)$ for $b\in B_1$ and $R(b,s)=\psi(s)(-1)^{[s\in L_2]}$ for
$b\in B_2$. Then every rectangle of $F^*$ has product
$w(s)w(s')=(+1)(-1)=-1$, where $w=R_bR_{b'}=(-1)^{[\cdot\in L_2]}$. The same $R$ violates more
than half of the complete family. [DATA] Part 3 checks sizes $(2,2)$, $(3,3)$ and $(5,4)$.

In general a family is satisfiable iff, for the graphs $\Gamma_{bb'}=\{(s,s')\}$, there are vectors
$R_b$ such that every edge of $\Gamma_{bb'}$ is cut by $R_bR_{b'}$. Consequently any non-bipartite
$\Gamma_{bb'}$ is an obstruction (odd cycles give the $K_{2,t}$ chains of §6).

### Lemma C6 (dichotomy from the square bounds) [PROOF, subject to square-bias (1), prism-errors (1) and skew (3)]
Apply the square-bias and prism bounds to the dense set $S=B\sqcup L$ with $\beta=|B|/|S|$, using
the skew relation $d_{sb}=-d_{bs}+o_{L^1}(1)$. Then
$$\beta^2X_B+(1-\beta)^2X_L+2\beta(1-\beta)X_\times\le7/9+o(1),\qquad X_\cdot=\mathbb E\,d^2\text{ on the block},$$
and the same with $|d|$ and $6/7$. At equal halves:
$$1-X_\times\ \ge\ (X_B+X_L)/2-5/9,\qquad 1-Y_\times\ \ge\ (Y_B+Y_L)/2-5/7.$$
**Sharpness in kind:** $X_B=X_L=0$ with $X_\times=1$ gives total $1/2\le7/9$. So the square bounds
alone can never produce a cross-class bound (made precise in C8).

### Lemma C7 (perfect cross prediction as a balance and energy condition) [PROOF]
Write $\varphi_x=f(x,\cdot)|_L$ and $\psi_t=h(\cdot,t)|_L$ in $\{\pm1\}^L$.
- (a) $|d_{bs}|=1$ for all $b\in B,s\in L$ iff for each $b\in B$ the vector $\varphi_x\psi_{P_bx}$
  is constant ($=R_b$) over $x\in A_b$. Equivalently, for every $s\in L$ the signed B-cell graph
  (edge $(x,t)$ labelled $b$, sign $R(b,s)$) is balanced, with switching function
  $(f(\cdot,s),h(s,\cdot))$, in the sense of Harary and of Wang–Yu §2. In particular every
  rows × symbols rectangle of four B-cells has $R_{b_1}R_{b_2}R_{b_3}R_{b_4}=\mathbf1$. Constant
  $R_b$ is impossible because the B-cell graph is connected and $f(\cdot,s)$ is balanced.
- (b) Quantitatively, $\mathbb E_b\mathbb E_{x,x'\in A_b}\big(1-\langle u_x,u_{x'}\rangle/|L|\big)=\mathbb E_{B,L}(1-\tilde d^2)$,
  and $u_xu_{x'}=(\varphi_x\varphi_{x'})(\psi_t\psi_{t'})$. Hence small cross loss gives about
  $n^3/8$ quadruples with $\mathrm{dist}_H(\varphi_x\varphi_{x'},\psi_t\psi_{t'})$ small: positive
  mixed additive energy of the two profile families in $\mathbb F_2^L$. ∎

Cut quasirandomness does not exclude this, since Hadamard-type (linear) profiles are cut
quasirandom.

### Proposition C8 (no-go for 2-regular parity configurations) [PROOF + DATA]
Consider any configuration of cells in which every row and symbol occurs in exactly two cells. Its
adjacency graph is a disjoint union of even cycles of length at least 4. Its constraints are:
adjacent comparisons $\xi=-1$ (angle flips), and the product of all comparisons equals 1 (each
vertex occurs twice). Colour the labels by two classes and impose $\xi=-1$ on every cross-class
independent pair (perfect skew cross prediction).
- (i) The system is always satisfiable by the same-class independent comparisons.
- (ii) The number $k$ of same-class independent pairs is never exactly 1, except for the 3+1
  rectangle.
- (iii) If $k\ge2$, the uniform law on same-class assignments of the right parity makes any $k-1$
  of these bits independent and fair.

*Proof.* If $k=0$, each class is a clique in a union of cycles of length at least 4, so it has at
most 2 cells. That leaves only the 2+2 rectangle, where the two independent pairs are both cross
and their product $(+1)$ matches the required parity. If $k=1$, count the non-adjacent pairs
within a class of size $a$ (at least $\binom a2-a$, and $0$ for a clique). This forces 4 cells,
with class sizes 3+1 on a rectangle. If $k\ge2$, the uniform odd or even law on $\mathbb F_2^k$
has every $k-1$ coordinates uniform. ∎

[DATA] `check_sixcycle_relaxation.py` runs all 64 class patterns of the `square-bias.md` §3 /
`prism-errors.md` §1 six-cycle. Every pattern has at least 2 free bits. Marginals, face laws
(independent-triple laws) and wedge probabilities match exactly, and the prism inequality (3)
holds pointwise. With i.i.d. classes, $\mathbb EJ=13/8\ge1$, $\mathbb EQ=3/4\ge3/14$ and
$P(\xi=+1)=1/4\ge1/9$. Hence neither square bias nor prism errors can yield any cross-class bound;
this is the precise meaning of item 608's sentence.

The 3+1 rectangle (cells $(x,b_1,t),(x,b_2,u),(x',b_3,u),(x',s,t)$) is the one place where a
*same-class* comparison is forced: perfect cross prediction gives $\xi(c_0,c_2)=-1$. Rectangle
diagonals are not cut-controlled, so this does not by itself give a contradiction.

---

## 5. The cross-class $1-d_{bs}^2$ target

### 5.1 Audit of `ramsey/active-six-cycles.md` (Codex, 10:51, after item 609)

**Claim (1)–(2).** For cells $e=(i,b,t)$ with $b\in B$, predict $f(i,x)$ for $x\in L$ by
$\sigma_eu_b(x)v_t(x)$, with all three families arbitrary. Let $E_0$ be the number of errors
divided by $n^3$, and $a=\lambda/4$. Then $E_0\ge\beta^3a^2/36-o(1)$, and so
$1-\mathbb E|d|\ge\beta\lambda\max(\beta,\lambda)/144$.

| step | content | status |
|---|---|---|
| §2 bullet 1 | $\lvert I_z\rvert=2an+o(n)$ (rows with an L-label at symbol $z$) | VERIFIED SUBJECT TO the $H$ cut on $L$ |
| §2 bullet 2 | degrees in $M_z$ at most $(a+o(1))n$ on both sides after discarding $o(n^2)$ edges; $\lvert M'_z\rvert/n^2=\beta a+o(1)$ | VERIFIED SUBJECT TO uniform $F$ and $G$ cuts against $I_z$ |
| §2 bullet 3 | $U_{ix}/n=a+o(1)$ in absolute mean | VERIFIED SUBJECT TO $F$ and $H$ cuts. The weighted use is valid: $\sum_{\rm errors}U_{ix}\le anE_0n^3+n\sum_{i,x}\lvert U_{ix}-an\rvert$, with at most $n$ cells per row |
| (3) | $\sum_z\hom(C_6,M'_z)/n^7\ge\beta^3a^6-o(1)$ | VERIFIED: $\operatorname{tr}((AA^\top)^3)\ge p^6\lvert B\rvert^3n^3$, then Jensen over $z$. [DATA] P3 in `check_active_parity.py` |
| §3 flips | 15 comparisons $f(i_j,x_k)f(i_k,x_j)=-1$ off $o(n^7)$ cycles; repeats included | VERIFIED SUBJECT TO the angle flip at a common symbol. This needs $N=o(n^3)$ (the $++$ case is a 7-vertex, 4-cell configuration) and $\mathbb Ef=0$ by cuts (excludes $--$). The extension count $\le n^4$ per triple is correct in both the adjacent and disjoint cases |
| §3 parity | the 36 predictions multiply to $+1$, the true signs to $-1$ | VERIFIED (each walk vertex occurs twice; diagonal $f=1$). [DATA] P1 and P2 |
| diagonal charge | at most $a^4E_0+o(1)$ per slot ($z$ unique given the error) | VERIFIED |
| off-diagonal charge | at most $a^4E_0+o(1)$ per ordered slot pair: supplier forced, choosing a direction with supplier step $\le3$ | VERIFIED |
| (1)⇒(2) | $\sigma=1$, $u=\operatorname{sign}d$, $v=h$, so $E_0=\beta a(1-\mathbb E\lvert d\rvert)$; exchange classes by skew | VERIFIED SUBJECT TO the clipped-skew replacement (`tournament-cuts.md` §2 / `square-bias.md` (3)) |
| §4, constant 42 | closing $H$ cut (factor 1/2), supplier availability by the $F$ or $G$ cut on products with injective $j$; $6/2+30/4=21/2$ | VERIFIED SUBJECT TO the same cuts. Coefficients rechecked by hand |
| §5 score | $w\ge.249/(84\cdot17\cdot99)>1/570000$; arithmetic correct ($1.7613\times10^{-6}>1.7544\times10^{-6}$) | REQUIRES audit of `two-class-loss.md` §5 (not done here); UNRESOLVED |

No GAP or INCORRECT step was found. The argument needs no independence between errors and
activations, and it allows host-dependent $u,v,\sigma$ and overlapping classes. This answers task
(d) in the affirmative for this estimate.

**What makes it work** (versus C8): every cycle vertex is shared by two cycle edges, so the $u$ and
$v$ factors cancel in pairs. All six suppliers lie in the **one** column $z$, so all
$\binom62=15$ pairs are angle-flip pairs. This is a multiplicity-six vertex, outside the
2-regular class of C8. The 4-cycle analogue would give a product of 16 predictions against
$(-1)^{\binom42}=+1$, which is no contradiction. That is why rectangles fail and six-cycles
succeed.

### 5.2 What I proved independently
C4, C6, C7 and C8 above; none of them supersedes active-six-cycles. C4 shows that the item-609
rectangle route was logically sound but needed far-from-satisfiability. C5 shows that this does
not follow from density. C8 shows that no square-bias-type configuration can work.

### 5.3 What fails
- The per-rectangle binary relaxation of item 609: confirmed lossy (C1 versus "all ones").
- The rectangle route with positive density alone: refuted by C5.
- Square or prism estimates on $B\cup L$: give only C6, which is vacuous when same-class biases are
  small. C8 shows this is intrinsic.

### 5.4 Remaining [OPEN] directions (lower priority now)
- Constants: $1/42$ comes from a single forced error per 36-prediction cycle. Larger
  configurations (one symbol supplying $2k$ arguments on a $2k$-cycle in $M_z$, with $k$ odd, so
  $\binom{2k}2$ is odd) give the same parity contradiction with $4k^2$ predictions. They might
  improve constants through a better ratio of homomorphism density to charges. Not computed.
- Structure: C7 plus BSG and PFR (characteristic 2) might convert near-perfect cross prediction
  into F₂-linear structure. It is no longer needed for target (c).

---

## 6. Bounded versus growing certificates

- **Satisfiability** of any rectangle family means no odd dependence (Wang–Yu Theorem 2.1).
  **Bounded certificates** ($K_{2,3}$ triples; five-rectangle cones; $3\times3$ grids of nine)
  give quantitative bounds only under the domination hypothesis C3′.
- **Growing certificates are unavoidable in general.** The cyclic $K_{2,t}$ chain ($t$ odd) is the
  unique nonzero dependence of its family, so it forces exactly 1 violation in $t$ ([DATA] Part 4,
  $t=3,5,7,9$). Wang–Yu Theorem 2.4 gives large minimal obstructions in the cycle-complex setting.
  Error accumulation is linear: a fraction $1/t$.
- **In the host**, every bounded certificate built from rows × symbols rectangles needs several
  4-cycle closures (events of size $1/n$). Their marginals are not controlled by cuts. Odd cycles
  of a single column-pair permutation $\sigma^B_{tu}$ (rows $x_1,\dots,x_k$ with
  $(x_i,b_i,t),(x_i,b_{i+1},u)$) are odd dependences of size $k$. Heuristically they cover only
  $O(1/n)$ of the rectangle mass in random-like hosts [INSTINCT]. Cayley models need removal
  constants (§3.5).
- **The active six-cycle avoids certificates altogether.** It lower-bounds by homomorphism density
  (Sidorenko for $C_6$) and charges errors through degree bounds. Each "certificate" is a
  12-cell, 36-prediction configuration whose count is cut-controlled. This is the transferable
  lesson: use an even-cycle homomorphism count in an auxiliary bipartite graph indexed by a single
  shared vertex.

---

## 7. Recommendations for the Ramsey Codex session

1. **Item 616 (`active-six-cycles.md` §§2–4) is independently confirmed at hand-proof level**
   (table in §5.1): VERIFIED SUBJECT TO the uniform cuts, the angle flip at a common symbol, and
   the clipped skew. The score chain now runs 616 → 611 (`two-class-loss.md` §5) → 619
   (`minority-cuts.md` §4, $g_0\ge1/16000000$). Neither 611 nor 619 has been audited here. They
   are the next audit targets before the score increment is treated as established: the
   opposite-pair charge $\delta\le17\cdot99w$, the density $.47$ of the nonmixed majorities, and
   the constant $.47^5/84$ quoted from 616.
2. **Drop the item-609 rectangle test.** By C5, positive rectangle density cannot force violations.
   By C4, the route would need far-from-satisfiability, which costs removal-type constants (§3.5).
   By C8, no 2-regular six-cycle can help. Any further cross-class or typed estimate should copy
   the single-symbol multi-supplier structure: one vertex supplies all arguments, cancellation
   comes from factorized predictors, and the bound comes from an even-cycle homomorphism count.
   Candidates are the strict excess for the last two products in item 602, and the "both
   unmasked discrepancies" lower bounds in items 589 and 600.
3. **Constants (cheap):** test $2k$-cycles in $M_z$ with $k=5$ (45 flip pairs, odd) against $k=3$,
   using the §4 charging. Also check whether the overlap $B=L$ case reproves `square-bias.md` (1)
   with a comparable constant, as a consistency check on the method.

*Files:* `literature/round2/agentC/check_sixcycle_relaxation.py`, `check_rectangle_parity.py`,
`check_group_squares.py`, `anneal_group_squares.py`, `check_active_parity.py`. All outputs quoted
above are reproducible; total runtime is under 15 seconds.
