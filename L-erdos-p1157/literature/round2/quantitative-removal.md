# Quantitative removal, grid norms and sparse mixing (Round 2, Agent D)

Scope: the removal invocations in the local hand proofs, mainly
`ramsey/moving-glue.md` §1. Questions: can the special Latin structure give
better than hypergraph-removal bounds? What do grid norms see? How does this
connect to the cross-label target $1-d_{bs}^2$ of `ramsey/progress.md` item 608?

Tags: [PROOF] = argument written out here and checked by me; [LIT] = external
source; [DATA] = finite computation; [INSTINCT] = heuristic; [OPEN].
The local files are provisional hand arguments by the Codex sessions. Nothing
below has been posted anywhere.

Latest local entries checked: `attack-log.md` through §12.369 (circuit lifts),
`ramsey/progress.md` through item 609.

Script: `literature/round2/agentD/check_fixed_z.py`, stdlib only. Run
`python3 -I check_fixed_z.py [seed]`. Seeds 115729 and 2 both pass. It is finite
evidence for identities (1)–(6) of §4 below, not a proof.

---

## 1. Summary

1. **Which removal statement is used** [PROOF]. Moving glue §1 applies the
   **tetrahedron $K_4^{(3)}$ removal lemma** separately at each fixed tested
   symbol $z$. The lemma is used in its 4-partite, 3-uniform form, with parts
   $P,R,Q\cong P,W\cong R$ of size $n$ (Tao, Cor. 1.14). The faces are not
   arbitrary 3-graphs. Each face has the *graph-composed* form
   $A(q,\varphi_z(p,r))$, where $\varphi_z=T_z\circ L$ is a partial Latin map.
   The diagonal tetrahedra ($s=t$) are face-disjoint.
   - Quantitative form: $M_0\ge \tfrac{c}{4}\,\delta_{\rm tet}(c^2/4)-\tfrac1{2n}-\tfrac{C_Z}{2n^3}$ with $c=M_1$.
   - Here $\delta_{\rm tet}$ is the $K_4^{(3)}$ removal function. Known bounds for it are Ackermann-type (wowzer for 3-graphs).
   - The same structure underlies five crosses §1 at $h=2$, and the tetrahedral splits of five crosses §§6–7.
2. **Corner barrier (negative)** [PROOF]. The fixed-$z$ statement that moving glue needs is:
   $$\textstyle\sum_s d_z(s)\ge\varepsilon n^2\ \Longrightarrow\ \#\text{tetrahedra at }z\ge\Phi(\varepsilon)n^4 .$$
   - This statement **implies the corners theorem** in $\mathbb Z_N^2$.
   - A Behrend-type 3-AP instance gives the upper bound $\Phi(\varepsilon)\le\varepsilon^{2+c\log(1/\varepsilon)}+O(1/n)$.
   - So no polynomial (or merely "graph-removal-free") quantitative version of
     the fixed-$z$ step exists. Any quantitative proof contains a proof of the
     corners theorem.
   - The same applies to the $h=2$ case of five crosses (1). Asking for just the
     four $XZ/YZ$ crosses on two independent cells already implies corners, and
     the constant obeys $c(\delta,2)\le\delta^{2+c\log(1/\delta)}+o(1)$.
3. **Exact trichotomy for the masks** [PROOF].
   - (a) Both masks independent of the position: $\mathrm{Tet}_z=(\text{diag})^2$, which is trivial.
   - (b) **Only one mask moves** with its position coordinate: $\mathrm{Tet}_z\ge D_z^4/n^4$ by two Cauchy–Schwarz steps. This makes moving glue polynomial: $M_0\ge M_1^5/64-\frac1{2n}-\frac{C_Z}{2n^3}$.
   - (c) Both masks move: corner-hard, as in item 2.

   A mask factor of the form (position only) × (test only) can be absorbed into
   a position restriction. So **product selectors** (for example $B\times L$)
   fall into case (b).
4. **Interface with the 608 target** [PROOF, subject to weighted glue §§1–2, which I audited].
   - Weighted glue §§1–2, applied with the roles of rows and labels exchanged,
     already gives an **explicit** cross-label bound on any product rectangle:
     $$n^{-2}\!\!\sum_{b\in B,\,s\in L}\!\!(1-|d_{bs}|)\ \ge\ \frac{(|L|/2n)^6\,|B|}{18\,n}-o(1).$$
   - For two halves this is $\mathbb E_{B\times L}(1-d_{bs}^2)\ge\mathbb E_{B\times L}(1-|d_{bs}|)\ge 1/36864-o(1)$.
   - This holds in the half regime with $N=o(n^3)$, and no moving glue is needed.
   - The square estimate in prism errors (1) is stronger on squares. This lemma covers rectangles.
   - Non-product selections are exactly where the corner barrier sits.
5. **Grid norms** [PROOF / LIT].
   - For the bounded residual $R=F-P$ of any cut model, every fixed grid norm vanishes: $\|R\|_{U(k,\ell)}^{k\ell}\le\|R\|_{U(2,2)}^4\le\lambda_1(R)^2\|R\|_2^2=o(1)$.
   - So no grid norm of a single shadow plane can see the missing sixth cross, or the escaping-rank alternative of two-end-bands §5.
   - The obstruction lives in the correlation $\mathbb E\, m_D(\mathbf x)|c_Q(\mathbf x)|$, weighted by the $D$-rectangle measure.
   - The Kelley–Lyu sifting and slice-removal theorems (3-variable cylinder
     intersections at density $2^{-d}$) do not transfer, because the Latin
     objects have density $1/n$.

---

## 2. The exact removal invocations

### 2.1 Moving glue §1 (main target)

Data at a fixed $z$:
- a partial Latin table $L:P\times R\to Y$;
- the injection $T_z:Y\rightharpoonup X$ given by the tested host;
- the map $\varphi_z=T_z\circ L$;
- arbitrary masks $A(p,x)$ and $B(r,x)$.

Tetrahedra are tuples $(p,r,q,w)\in P\times R\times P\times R$ with
$$x=\varphi_z(p,r),\ y=\varphi_z(q,w),\quad A(q,x)B(w,x)A(p,y)B(r,y)=1 .$$

| face | variables | predicate | type |
|---|---|---|---|
| $prq$ | $p,r,q$ | $A(q,\varphi_z(p,r))$ | composed: Latin map, then bipartite relation |
| $prw$ | $p,r,w$ | $B(w,\varphi_z(p,r))$ | same |
| $qwp$ | $q,w,p$ | $A(p,\varphi_z(q,w))$ | same |
| $qwr$ | $q,w,r$ | $B(r,\varphi_z(q,w))$ | same |

These are all four 3-subsets of four parts, so the configuration is
$K_4^{(3)}$. "Qualitative" means that removal is invoked only through
"$o(n^3)$ deletions per face cannot kill $\Omega(n^3)$ face-disjoint copies".

Audit of §1:

| step | content | status |
|---|---|---|
| S1 | face list and predicates | VERIFIED |
| S2 | the diagonal $x=y$ ($\Leftrightarrow s=t$) gives $\sum_s d_z(s)^2$ tetrahedra, and each face triple extends to at most one diagonal tetrahedron (Latin uniqueness in $L$) | VERIFIED. [DATA] check 2 |
| S3 | $M_1\ge c\Rightarrow$ at least $cn/2$ values of $z$ have $\sum_sd_z(s)\ge cn^2/2$ (each term $\le n^2$) | VERIFIED |
| S4 | removal gives $\mathrm{Tet}_z\ge\delta_{\rm tet}(c^2/4)n^4$ | VERIFIED SUBJECT TO $K_4^{(3)}$ removal |
| S5 | upper bound (3): $\sum_z\mathrm{Tet}_z\le n^4+n^2C_Z+2n^5M_0$ (the cases $s=t$; both crosses present; one cross absent, which is an $M_0$ record, after which $(q,w)$ is free and $z$ is recovered from $(y,t)$) | VERIFIED |
| §4 | general product spaces, padding and cloning | UNRESOLVED (not audited in depth). Needs Tao's lemma on arbitrary finite probability spaces: REQUIRES EXTERNAL VERIFICATION |

Two caveats on S4:
- I could not machine-read the PDF of Tao math/0503572 (compressed streams).
  The statement and page number of Cor. 1.14 are therefore **REQUIRES EXTERNAL VERIFICATION** by me.
- The Codex records a source check at `ramsey/opposite-cuts.md` line 130.
- The standard partite $K_4^{(3)}$ removal lemma (Rödl–Skokan, Gowers, Nagle–Rödl–Schacht) suffices for the uniform-measure case.

**Quantitative form (Q1)** [PROOF from S1–S5]. Let $\delta_{\rm tet}(\eta)$ be
the largest $\delta$ such that every 4-partite 3-graph with parts of size $n$
and $\ge\eta n^3$ face-disjoint tetrahedra has $\ge\delta n^4$ tetrahedra. Then
$$
\boxed{\;M_0\ \ge\ \frac{M_1}{4}\,\delta_{\rm tet}\!\Big(\frac{M_1^2}{4}\Big)-\frac{1}{2n}-\frac{C_Z}{2n^3}.\;}
$$
On the size of $\delta_{\rm tet}$ [LIT]:
- Regularity-based proofs give $1/\delta_{\rm tet}$ of Ackermann type, at the third level (wowzer) for 3-graphs. See the Hypergraph removal lemma survey material and Moshkovitz–Shapira, "A tight bound for hypergraph regularity" (arXiv 1804.05511/1804.05513).
- Gishboliner's characterization says $F$-removal is polynomial iff $F$ is $k$-partite. $K_4^{(3)}$ is not 3-partite. This is from a search summary, so **REQUIRES EXTERNAL VERIFICATION**.

### 2.2 Other invocations with the same structure

- **Five crosses §1** at $h=2$. With variables $x_1,y_1,x_2,y_2$, the faces
  $(x_i,y_i,x_j)$ and $(x_i,y_i,y_j)$ are again all four triples. The
  predicates are $G(x_j,L(x_i,y_i))$ and $H(y_j,L(x_i,y_i))$, which is the
  moving-glue form with $A=G$ and $B=H$, plus optional pair tests $F$.
  - For larger $h$ the system is 3-uniform on $2h$ parts, and the same "whole cell + one vertex" faces appear.
  - Diagonal load: $n^{h-2}$ per face.
- **Five crosses §6** (three tetrahedral splits) and **§7** (equality splitting
  with private fourth variable): $K_4^{(3)}$-type removal after fixing parameters.
- **Five crosses §3** (zeros): one-sided moving glue applied fibrewise.
- **Opposite cuts §§3,6**:
  - Masks $1\{(r,s,P_sr)\in E\setminus S\}$ (sees $r,s$) and $1\{(b,s)\in P\}$ (sees $b,s$).
  - Positions $(r,b)\mapsto t$, test $s$.
  - Both masks move, unless $P$ is a product set (see §4.3).
- **Triangle splitting §§4–5** ($c(\delta)$ in the bound $n^6(c(\delta)-741/n-\dots)$)
  and **circuit lifts** (§12.369): "partite removal on $k+1$ terminals, any $k$ generate".
  These are higher-uniformity analogues. They are not analysed here, but the
  same barrier logic applies once a diagonal family is face-disjoint.

---

## 3. Literature extractions (8-point format)

### L1. Tao, *A variant of the hypergraph removal lemma*, arXiv math/0503572
1. Source: Cor. 1.14, p. 6, as cited locally. I could not machine-read the PDF: REQUIRES EXTERNAL VERIFICATION.
2. Hypotheses and normalization: partite $k$-uniform removal on finite probability spaces. $\delta$ depends only on $\varepsilon$ and the pattern. It is qualitative, and the abstract gives no bounds.
3. Mechanism: hypergraph regularity plus counting.
4. Local correspondence: §2.1, with four parts and $k=3$.
5. Assumptions available locally: Latin uniqueness gives face-disjointness of the diagonal.
6. Missing: any explicit $\delta(\varepsilon)$.
7. Candidate: (Q1). Counterexample to polynomial dependence: §4.2.
8. Local use: moving-glue (2)–(3); five-crosses (1),(7),(8); opposite-cuts (5); triangle-splitting §§4–5.

### L2. Kelley–Lyu, *More efficient sifting for grid norms…*, arXiv 2505.01587
1. Source: Thm 1.2 (slice-function removal for cylinder intersections), §1. Def. 3.1 (spreadness), Lemma 3.2 (spread $\Rightarrow$ $U(2,k)$ close to $L^1$), Thm 4.1 (fractional cover via LP duality), §4.1 (density increment). Read from the arXiv HTML.
2. Hypotheses and normalization: $F=f(x,y)g(y,z)h(x,z)$ on $X\times Y\times Z$, density $\le2^{-d}$. It is covered by slices with average $2^{-\Omega(\sqrt d)}\log|\Omega|$ and $R\le2^{O(d)}\log|\Omega|$ slices. Grid norm: $\|M\|_{U(\ell,k)}^{\ell k}=\mathbb E\prod_{i\le\ell,j\le k}M(x_i,y_j)$.
3. Mechanism: pass to a subcube maximizing a potential, so that the marginals become spread. Spread matrices have grid norm close to their mean, and products of spread, smooth matrices are near rank one.
4. Local correspondence:
   - The triangles $(p,r,y)$ of $\Gamma=(\operatorname{supp}L, A, B)$ form a cylinder intersection.
   - $K(x,y)$ (§4.1) counts these triangles by the label $x$ of $pr$.
   - The six-cross test (4) of six-at-density is a $U(2,4)$-type quantity weighted by $m_D$.
5. Assumptions available locally: a bounded atom constant.
6. Missing, and fatal for direct use:
   - The Latin triangle set has density $1/n$ ($d=\log n$), so the slice bound is vacuous.
   - The tetrahedral count is not a 3-variable cylinder intersection.
   - $m_D$ is not spread in the escaping-rank scenario, because it concentrates on $r$-fold rectangles.
7. Candidate: none positive. See N3 and N4.
8. Local use: none recommended.

### L3. Jaber–Lovett–Ostuni, *Corners in quasirandom groups via sparse mixing*, arXiv 2411.02702
This paper is withdrawn and **subsumed by** Jaber–Liu–Lovett–Ostuni–Sawhney, *Quasipolynomial bounds for the corners theorem*, arXiv 2504.07006.
1. Main result: for a finite abelian group $G$, a corner-free $A\subseteq G\times G$ satisfies $|A|\le|G|^2\exp(-(\log|G|)^{\Omega(1)})$.
2. Hypotheses: abelian group structure.
3. Mechanism: KLM-style sifting and spreadness.
4. Local correspondence: by §4.2, the fixed-$z$ step for abelian group tables is a statement about *pairs* of corners, $\sum_{x,h}c(x,h)c(x+h,-h)$.
5. Assumptions available locally: none. The local tables are arbitrary partial Latin squares, not group tables.
6. Missing: group structure. The pair-count statement is also not the corner count.
7. Candidate:
   - The corner barrier of §4.2: the lower-bound side cannot beat corners.
   - [OPEN] Does the JLLOS method give quasi-polynomial bounds for corner *pairs* in abelian groups? This is low priority, because the hosts are not groups.
8. Local use: test bed only.

### L4. Bucić–Long–Shapira–Sudakov, *Tournament quasirandomness from local counting*, arXiv 1910.09936
1. Source, from the abstract (theorem numbers REQUIRE EXTERNAL VERIFICATION):
   - For $h\ge7$, global counts of $H$ force quasirandomness only if $H$ is transitive.
   - Locally forcing tournaments must be strongly quasirandom.
   - A constant proportion of tournaments are not locally forcing.
   - Infinite non-transitive locally forcing families exist.
2. Hypotheses: complete tournaments.
3. Mechanism: local counts.
4. Local correspondence: the matching tournaments and reference tournaments in tournament cuts (items 603–604). The local quantities are 3-cycle probabilities.
5–6. The local tournaments are partial (one per matching) and errors are averaged over matchings. There is no single complete tournament.
7. [INSTINCT] Low transfer value. Directed 3-cycles alone do not force tournament quasirandomness, while 4-vertex transitive counts do (Coregliano–Razborov, not verified here).
8. Local use: possibly `ramsey/tournament-cuts.md` (6). Not recommended as a priority.

### L5. Cooper–Kráľ–Lamaison–Mohr, *Quasirandom Latin squares*, arXiv 2011.07572 (RSA 61 (2022) 298–308)
1. Main result: a Latin square is quasirandom iff every $2\times3$ pattern has density $1/720+o(1)$. $2\times2$ and $1\times N$ patterns do not suffice.
2. Hypotheses: full Latin squares; the latinon limits of Garbe et al., arXiv 2010.07854.
3. Mechanism: limit objects (latinons).
4. Local correspondence: the rectangle multiplicities $m_D$ and $k_n$ in six-at-density (2) are $2\times2$ statistics.
5. Assumptions available locally: not quasirandomness.
6. Missing: fullness and quasirandomness.
7. [INSTINCT] A warning. A $2\times2$-moment control such as $k_n$ cannot by itself capture structure: escaping bands come with $r$-fold rectangles, which is a subsquare-like structure. A $2\times3$ statistic is the minimal pattern-level test.
8. Local use: none immediate.

### L6. Behrend-type constructions [LIT, standard]
- There is a 3-AP-free $M_0\subset[0,m/3)$ of density $\exp(-O(\sqrt{\log m}))$.
- Used in §4.2 for the explicit upper bound on $\Phi$.

---

## 4. Quantitative lemmas

### 4.1 Reformulation [PROOF]

At fixed $z$, write $S_x=\{(p,r):\varphi_z(p,r)=x\}$ for the partial matchings and
$$K(x,y)=\#\{(p,r)\in S_x:A(p,y)B(r,y)\}.$$
Then
$$\mathrm{Tet}_z=\sum_{x,y}K(x,y)K(y,x),\qquad D_z:=\sum_xK(x,x)=\sum_sd_z(s). \tag{1}$$
[DATA] check 1. The fixed-$z$ lemma needed is: $D_z\ge\varepsilon n^2\Rightarrow\mathrm{Tet}_z\ge\Phi(\varepsilon)n^4$.
Removal gives $\Phi(\varepsilon)\ge\delta_{\rm tet}(\varepsilon^2)$.

A canonical reduction (monotone): shrink $A(p,\cdot)$ and $B(r,\cdot)$ to the rows and columns of the self-activated cells. Then $K(x,y)$ is the number of $x$-cells in the box $\mathrm{Rows}(y)\times\mathrm{Cols}(y)$.

### 4.2 Corner barrier [PROOF]

**Lemma (corners).** Let $G\subseteq\mathbb Z_N^2$, and take:
- $L(p,r)=p+r$ on $G$ (partial Latin);
- $T_z=\mathrm{id}$;
- $A(p,x)=[(p,x-p)\in G]$ and $B(r,x)=[(x-r,r)\in G]$.

Then $D_z=|G|$ and $K(x,x+h)=c(x,h)$, where
$c(x,h)=\#\{(p,r)\in G: p+r=x,\ (p,r+h),(p+h,r)\in G\}$ counts corners. Hence
$$\mathrm{Tet}_z=\sum_{x,h}c(x,h)\,c(x+h,-h). \tag{2}$$

Proof: $(p,r)\in S_x$, $A(p,x+h)\iff(p,r+h)\in G$ and $B(r,x+h)\iff(p+h,r)\in G$. [DATA] check 3.

The $h=0$ terms total $\sum_x|G_x|^2\le N^3$. So $\Phi(\varepsilon)N^4>N^3$ forces a nontrivial corner. **The fixed-$z$ lemma implies the corners theorem.**

The same $E=\{(p,r,p+r):(p,r)\in G\}$ shows that the four $XZ/YZ$ crosses in five-crosses (1) with $h=2$ count exactly (2). So that statement also implies corners.

**Lemma (explicit upper bound).** Take $G=\{(p,r):p-r\in M\}$. Then
$$\mathrm{Tet}_z=N\sum_h r_3(h)^2,\qquad r_3(h)=\#\{m:m-h,m,m+h\in M\},\qquad D_z=N|M| \tag{3}$$
([DATA] check 4). Now let $N$ be a multiple of $m$ and $M=\{u:u\bmod m\in M_0\}$, with $M_0\subset[0,m/3)$ 3-AP-free.
- Then $r_3(h)=0$ unless $m\mid h$: residues in $[0,m/3)$ with $u+w\equiv2v$ give $u+w=2v$ exactly.
- Hence $\mathrm{Tet}_z\le N|M|^2(1+N/m)$.
- With $\varepsilon=|M|/N=|M_0|/m\ge e^{-c'\sqrt{\log m}}$ (Behrend), choose $m=\exp((\log(1/\varepsilon)/c')^2)$. This gives
$$\boxed{\Phi(\varepsilon)\le\varepsilon^{2}\exp\!\big(-\log^2(1/\varepsilon)/c'^2\big)+\varepsilon^2/N=\varepsilon^{2+\Omega(\log(1/\varepsilon))}+o(1).}$$

Scope of this barrier:
- It applies to the fixed-$z$ step, and hence to every proof of moving glue (2) that goes through $\mathrm{Tet}_z$.
- It does **not** produce a host violating a polynomial version of (2) itself. That would need a tested host with $C_Z=o(n^3)$, and the existence of such a host is the open question itself. A polynomial form of (2) would have to use the tested host beyond the fixed-$z$ count.
- At *fixed* $\varepsilon$ such as $1/16$ the barrier is just a constant. Its message is about the *method*, not about the numerical value.

### 4.3 One moving mask is polynomial [PROOF]

**Lemma (one mask).** Suppose $B(r,x)=B_0(x)$ does not depend on $r$, and $A$ is arbitrary. Then
$$\mathrm{Tet}_z\ge D_z^4/n^4.$$

Proof:
1. For $x\in B_0$ let $I_x=\{p:(p,\rho_x(p))\in S_x,\ A(p,x)\}$. Then $D_z=\sum_{x\in B_0}|I_x|$.
2. For $x,y\in B_0$ we have $K(x,y)\ge|I_x\cap I_y|$: take $p\in I_x\cap I_y$; then $(p,\rho_x(p))\in S_x$ and $A(p,y)=1$. Symmetrically $K(y,x)\ge|I_x\cap I_y|$.
3. Therefore $\mathrm{Tet}_z\ge\sum_{x,y}|I_x\cap I_y|^2\ge n^{-2}(\sum_p\deg(p)^2)^2\ge n^{-2}(D_z^2/n)^2$.

[DATA] check 5. The symmetric statement holds when $A$ is independent of $p$. When both masks are independent of the position, $\mathrm{Tet}_z=D_z^2$ (check 6).

**Corollary (Q2, polynomial moving glue).** If either mask is independent of its position coordinate, then
$$\boxed{M_0\ \ge\ M_1^5/64-\tfrac1{2n}-\tfrac{C_Z}{2n^3}.}$$
Proof: S3 and S5 with $\mathrm{Tet}_z\ge(c/2)^4n^4$ on at least $cn/2$ symbols give $(c/2)^5n^5\le n^4+n^2C_Z+2n^5M_0$.

**Absorption.** A mask factor $\alpha(p)\beta(x)$ is replaced by restricting positions to $\alpha=1$, as moving glue §1 allows, and keeping the test-only factor $\beta$. Hence:
- **Opposite cuts §3/§6 with a product selector $P=B\times L$:**
  - The masks become $1\{(r,s,P_sr)\in E\setminus S\}$ (moving) and $1_L(s)$ (fixed).
  - This is case (b), and the transfer (5) there becomes polynomial with an explicit constant.
  - This is the case of the near-extremal omission mask $D_\tau\approx1\{b\in B,s\in L\}$ in common-cut-rates (1).
- **Five crosses §3:** this applies only when at most one of the two crosses between the test cell and the output cell's two inputs is prescribed. In general both $F(x_i,y_j)$ and $F(x_j,y_i)$ give two moving masks.

### 4.4 Explicit cross-label rectangle bound (interface with 608) [PROOF, subject to weighted glue §§1–2]

Notation: $d_{bs}=(2/n)\sum_{x\in A_b}f(x,s)h(s,P_bx)$, as in reverse-masks and moving-glue §2.

**Lemma R.** Work in the half regime with $N=o(n^3)$. For any label sets $B$ and $L$ with $|L|\ge\lambda n$,
$$n^{-2}\sum_{b\in B,s\in L}(1-|d_{bs}|)\ \ge\ \frac{(\lambda/2)^6\,|B|}{18\,n}-o(1).$$
For $|B|=|L|=n/2$ this reads $\mathbb E_{B\times L}(1-d_{bs}^2)\ge\mathbb E_{B\times L}(1-|d_{bs}|)\ge1/36864-o(1)$.

Proof. Apply weighted glue §1 with rows and labels exchanged. All hypotheses are stated abstractly there.

| weighted glue §1 | here |
|---|---|
| "labels" (outputs) | rows $x$ |
| "row arguments" (strip $D$) | labels $s\in L$, so $d=\lambda$ |
| tests $z$, with $T_z x$ | the label of the host cell $(x,\cdot,z)$, active iff it lies in $L$ |
| positions $(p,r)$ with entry | host cells $(x,b,z')$ with $b\in B$, positions $(b,z')$, entry $x$, $C=1$ |
| signs | $f^{\top}(s,x):=f(x,s)$ |
| $\sigma$ | $1$ |
| $u_p$ | $u_b(s)=\operatorname{sign}d_{bs}$ |
| $v_r$ | $v_{z'}(s)=h(s,z')$ |

Hypotheses:
- $f^\top(T_zx,x)=F(x,\cdot)=1$ on cells.
- $\Pr_z[T_zx=s]\le1/n$ by Latin uniqueness.
- Activation $\ge\lambda/2-o(1)$ off $o(n)$ rows, by the cut of $F$.
- $\Delta$ is *literally the same* angular-flip quantity as in weighted glue §2: cells $(x,y,z),(x',y',z)$ at a common symbol, crosses $(x',y),(x,y')$. So $\Delta=o(1)$ in the half regime.

Double counting: the mismatches over positions equal $\sum_{b\in B,s\in L}\#\{x\in A_b:f(x,s)h(s,P_bx)\ne\operatorname{sign}d_{bs}\}=\sum(|A_b|-\tfrac n2|d_{bs}|)/2$.
With $q=|B|/(2n)+o(1)$ and $|A_b|=n/2+o_{L^1}(n)$, the linear bound of weighted glue §2 gives the claim. ∎

Audit of weighted glue §1, done by me:
- convexity of $\operatorname{tr}(M^\top M)^3$ (Schatten-6 norm, to the sixth power);
- monotonicity on nonnegative entries;
- the 15 flips have odd product;
- the 36 approximations have even product, by cycle incidences;
- flip cost $15C^2\Delta$;
- approximation cost $36\delta\,\mathcal C(B)$, by fixing the vertices and labels before exposing $z$.

All of these are VERIFIED.

Caveats:
- (i) Lemma R needs a **product** selection. For an arbitrary selector $Q\subset B\times L$, this route does not apply. By §4.2 every removal-type route is corner-hard there, and moving glue §2 remains qualitative.
- (ii) If the application weights pairs by the occurrence law, which is $\propto(1\pm d_{bs})$, a conversion is needed. Using $d_{sb}\approx-d_{bs}$, one of the two orientations retains $\mathbb E(1-d^2)$. With $w=(1+d)/2$, $\mathbb E[w^2(1-w)]\gtrsim(\mathbb E\min(w,1-w))^2$ still gives an explicit constant.
- The Codex should check which normalization item 608 actually needs.

---

## 5. Grid norms and the sixth cross

1. **Which norm controls the six-cross count.**
   - Parametrize the cells $e_1,e_2$ by $(x_1,y_1),(x_2,y_2)$.
   - The two $F$-crosses $F(x_1,y_2)F(x_2,y_1)$ together with the two cell indicators form a 4-cycle in $F$, a $U(2,2)$ pattern.
   - The four $G/H$ crosses read the output $t_i=L(x_i,y_i)$, so they are ternary.
   - Hence no counting lemma in a grid norm of $F$ alone is available. The ternary factors are not functions of pairs of grid coordinates.
   - Six-at-density uses instead the trilinear test (3). After two Cauchy steps it reduces to $\zeta^4\le n^{-4}\sum_{\mathbf x}m_D(\mathbf x)|c_Q(\mathbf x)|$, where $c_Q(\mathbf x)=\mathbb E_s\prod_{\alpha\le4}Q(x_\alpha,s)$.
   - So the controlling quantity is a $U(2,4)$-type 4-fold column correlation, *weighted by the $D$-rectangle measure $m_D$*.
2. **Grid norms vanish on residuals** [PROOF].
   - For $|M|\le1$ and $k,\ell\ge2$ even: $\mathbb E_y c(y)^k\le\mathbb E_y c(y)^2$, which gives $\|M\|_{U(k,\ell)}^{k\ell}\le\|M\|_{U(2,2)}^4=\sum_j\lambda_j(M)^4$.
   - For $R=F-P$: $\sum\lambda^4\le\lambda_1(R)^2\|R\|_2^2=o(1)$.
   - So a plane-grid-norm counting lemma, if true, would prove the six-cross statement outright. Such a lemma is therefore at least as strong as the open target, and is unavailable for the reason in item 1.
3. **Escaping ranks (two-end-bands §5) are invisible to grid norms.**
   - A band with $\sqrt r\lambda_r\gg1$ at sublinear $r$ has $\|Q\|_{U(2,2)}^4\lesssim1/r\to0$.
   - Six-at-density (6) says that $|c_Q|\ge c$ on the entry tuples of $cn^4$ rectangles of multiplicity $\ge cr$. That set has relative measure $\asymp1/r$, consistent with $\mathbb E|c_Q|^2\le1/(r+1)$.
   - So the obstruction is a correlation supported on a **sparse, structured** set of 4-tuples, those of $r$-fold repeated rectangles, which suggests subsquare-like pieces of order $r$.
   - Relative/transference counting (Conlon–Fox–Zhao) needs the weight $m_D$ to be pseudorandom. Here it is structured by design (N4).
   - **Conclusion:** grid norms cannot exclude (8). Any exclusion must be an inverse theorem for $D$-rectangles of multiplicity $\ge cr$: rank-$r$ structure in $F$ coupled to $r$-fold rectangle repetition in $D$. [OPEN]
4. **Candidate direction** [INSTINCT].
   - Replace $k_n$ (a $2\times2$ moment) by a $2\times3$-pattern moment, following Cooper–Kráľ–Lamaison–Mohr.
   - Or prove directly: $cn^4$ rectangles with multiplicity $\ge cr$ in a partial Latin square force $\Omega(n^2r)$ cells lying in subsquares (or group-like blocks) of order $\asymp r$.
   - Combined with $N(D)=O(n^2)$, the latter would bound $r$. This is a Latin-square structural question, not a removal question.

---

## 6. Negative results

- **N1** [PROOF]. The fixed-$z$ tetrahedral step of moving glue §1 (and five-crosses (1) at $h=2$) implies the corners theorem in $\mathbb Z_N^2$. Moreover $\Phi(\varepsilon)\le\varepsilon^{2+\Omega(\log 1/\varepsilon)}$ (§4.2). Polynomial, or graph-removal-free, quantitative versions of this step are impossible.
- **N2** [PROOF, heuristic consequence]. The 6-point group pattern of (2) has no linear $K_4$-graph encoding. The six point-planes $V_k$ are $\langle p,r\rangle$, $\langle p,r+h\rangle$, $\langle p+h,r\rangle$, $\langle p',p+r+h\rangle$, $\langle p',p+r\rangle$ and $\langle p'-h,p+r\rangle$. The plane $\langle p,r\rangle$ meets three others in three distinct lines $p$, $r$, $p+r$, which is impossible for coordinate planes of a $K_4$. So the standard "graph removal" (tower) proof template does not apply directly. Whether some tower-type proof exists is [OPEN].
- **N3** [PROOF of non-applicability]. Kelley–Lyu Thm 1.2 and the KLM/JLLOS sifting concern 3-variable cylinder intersections at density $2^{-d}$, $d=O(1)$, or abelian groups. The Latin objects have density $1/n$, and the tetrahedral count is not a 3-variable cylinder intersection. No direct transfer.
- **N4** [PROOF]. All fixed grid norms of $F-P$ vanish (§5.2). Grid norms cannot detect the sixth-cross failure or escaping ranks. Transference needs a pseudorandom majorant, which $m_D$ is not in the bad scenario.
- **N5** [PROOF]. Lemma R (weighted glue) does not extend to non-product selectors by a regularity approximation. The mismatch functional $\sum_Q(1-|d|)$ is not cut-continuous in $Q$, since $1-|d|$ is arbitrary. Moving strips also break the convexity step $\mathbb E_z\mathcal C(B_z)\ge\mathcal C(\mathbb E_zB_z)$, because activation then depends on all three $p$-vertices.

---

## 7. Recommendations

**For the Ramsey session (highest value first):**
1. **Lemma R for item 608.** Test whether the needed "$1-d_{bs}^2$ on the two halves" is the uniform or occurrence-weighted mean over the product $B\times L$.
   - If so, weighted glue §§1–2, transposed as in §4.4, gives $\ge1/36864-o(1)$ explicitly.
   - Generally the bound is $(\lambda/2)^6|B|/(18n)$.
   - Insert it in `ramsey/common-cut-rates.md` §6 / (8), and in the opposite-cuts §4 explicit alternative.
   - Check the transposed $\Delta$ and activation in your conventions. My check says $\Delta$ is the identical flip quantity.
2. **Q2 (polynomial moving glue).** Wherever the selector is a product set, the moving-glue implication becomes $M_0\ge M_1^5/64-o(1)$. This includes the $B\times L$ omission mask, and opposite-cuts §3/§6 with $P=B\times L$. Use it to make common-cut-rates §5–6 and opposite-cuts §4 explicit without removal.
3. **Stop seeking polynomial removal** for genuinely two-sided moving masks. N1 makes this provably impossible through $\mathrm{Tet}_z$. If an explicit constant is needed there, either reduce to product selectors, or find a sign-cancellation (6-cycle-type) argument that uses the half-regime host. That is Agent C's signed-rectangle territory.

**For the p1157 session:**
1. Five-crosses (1) at $h=2$ is corner-hard (N1). Any "explicit $c(\delta,h)$" claim must be at most quasi-polynomial and, via removal, wowzer-type. Record this before relying on numerical constants from five crosses, triangle splitting or circuit lifts.
2. The escaping-rank alternative of two-end-bands §5 cannot be closed by grid norms (N4). The missing step is a Latin structural inverse statement: "many $r$-fold repeated rectangles imply subsquare-like structure of order $r$" (§5.4). Try a $2\times3$-pattern moment in place of $k_n$.
3. Audit item for both sessions: moving-glue §4 (general product spaces) relies on Tao's version for arbitrary probability spaces, plus cloning and rational approximation. This was not verified here.

Files:
- `literature/round2/quantitative-removal.md` (this file)
- `literature/round2/agentD/check_fixed_z.py`
