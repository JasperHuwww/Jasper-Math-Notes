# Audit of the metric-group chain: octahedra ⇒ ω(n²) (7,4)-configurations

Agent A, round 2, 2026-12-29. Independent audit of the Codex p1157 chain
[metric-roadmap.md](../../metric-roadmap.md) → rounded-directions → bounded-kernel →
diagonal-boards → signed-boards, with ordinary-scarcity §§1–2 and neighbour-octahedra §§2–3.
Working files: [agentA/](agentA/) (PDF text extractor and a sanity script).

Tags: [PROOF] argument checked line by line here; [LIT] primary source read (theorem + page);
[DATA] finite computation only.

---

## 1. Verdict

**Overall verdict: no gap found. The k=4 chain is, in this audit, a correct proof, modulo
the named external theorems** (Gowers–Long Thm 1.9; Breuillard–Green–Tao Thm 2.10 for local
groups with Def 2.9 and Lemma B.12; density Hales–Jewett Thm 1.4; finite Ramsey; elementary
Sylow theory). Each internal step was rebuilt by hand. All metric thresholds were recomputed.
The main claims check out.

* The tolerance $10^{-15}$ is **absolute**. Every metric comparison is between words of length
  at most 40005 in $B$, at scales $\rho=10^{-7}$, $a=10^{-3}$, $\sigma=10^{-2}$ and $1/4$. The density
  $\delta$ enters only through *counts*: covering numbers, palette sizes and the DHJ length.
  It never enters a metric threshold. So the circularity of attack-log §§12.23–25 / §12.321 is
  removed. Gowers–Long is applied once, at $b=10^{15}$.
* Errors do **not** accumulate over long words. Each prefix value is rounded back into $B^2$
  through one common left translate. The three properties are then restored to the fixed bounds
  $\rho$ by partitioning a radius-$1/4$ ball into $O_\delta(1)$ sets of diameter $\rho$. The palette
  size is independent of the word length $p$. Only the *number* of colourings grows with $p$, and
  $p$ is fixed (from $\delta$) before any Ramsey thinning.
* The local-group step really is a discrete symmetric local group in the sense of BGT Def B.1.
  $\mathcal A=[D^2]$ is a multiplicative set: BGT's Def 1.1 asks exactly that $(A\cup A^{-1})^{200}$
  be well-defined, and that is the source of the local "200". BGT Thm 2.10 is stated for
  approximate groups in local groups. The "arbitrary lifts" paragraph is correct by Lemma B.12
  together with $W^6\subset G_0$ and $HW=WH=W$.

The theorem audited is: *a separated product chart of density $\delta>0$ with error $\le10^{-15}$ in
a bi-invariant metric group has $C_Y(A)=\omega(n^2)$.* Hence $\varepsilon n^5$ ordinary octahedra
give $\omega(n^2)$ (7,4)-configurations. They can be taken monochromatic, in one colour class that
also works for all $k\ge4$ through signed boards. The rate is not effective. **This does not touch
general BES(7,4).** The open case is exactly the dense tables with $o(n^5)$ ordinary octahedra.

| # | Step (file §) | Classification |
|---|---|---|
| E1 | Gowers–Long Thm 1.9 gives a chart (ordinary-scarcity §1, neighbour-octahedra §3) | VERIFIED [LIT]: statement p.9; metric group = bi-invariant, ∞ allowed (p.3) |
| E2 | BGT Thm 2.10 in local groups (Defs 1.1, 1.2, 2.3, 2.6, 2.9; App. B) | REQUIRES EXTERNAL VERIFICATION of BGT's proof (statement VERIFIED [LIT], pp.2–3, 10–13, 78–83) |
| E3 | DHJ(4), DHJ(9), Polymath Thm 1.4 | VERIFIED [LIT] (p.2; wildcard set nonempty) |
| S1 | Row normalization, covers $B^j\subset O_{\delta,j}(n)$ balls of radius $48j\epsilon$, $j\le40001$ (rounded-directions §1, (2)) | VERIFIED [PROOF] |
| S2 | Symbols: $Z_z\in(B^2P)_{2\epsilon}$, $\lvert P\rvert=O_\delta(1)$, $\lvert A_0\rvert\gg n^2$ (§1) | VERIFIED |
| S3 | Packing: $O_\delta(1)$ parts of diameter $\rho$ in each radius-$1/4$ ball of $B^{j}$ (§1) | VERIFIED |
| S4 | Translate list: $B^{4002}\subseteq(\mathcal KB^2)_\rho$, $\lvert\mathcal K\rvert=O_\delta(1)$ (§1 (3)) | VERIFIED |
| S5 | Product Ramsey convention (§2) | VERIFIED (standard) |
| S6 | Rounded heads: properties 1–3 at every step (§3) | VERIFIED |
| S7 | DHJ board count ⇒ $C_Y=\omega(n^2)$ under (4) (§4) | VERIFIED SUBJECT TO E3 |
| S8 | Kernel iteration: either $\lvert S\rvert\to\infty$ or $\lvert S\rvert\le M$, $\lvert T\rvert\gg n$, closure (2) (bounded-kernel §1) | VERIFIED |
| S9 | Class local group on $D^{400}$; $\mathcal A=[D^2]$ is an $O_{\delta,M}(1)$-approximate group, $\lvert\mathcal A\rvert\asymp n$ (bounded-kernel §2) | VERIFIED (BGT Defs B.1, B.4, 1.1, 1.2 checked) |
| S10 | Large $H$ ⇒ growing abelian subgroup (local-discretization §5) | VERIFIED (elementary Sylow argument) |
| S11 | Bounded $H$ ⇒ arbitrary lifts $x_i$ of $u^i$ with $(x_ix_j)(x_jx_i)^{-1}\in H$ (metric-roadmap, stable step) | VERIFIED SUBJECT TO E2 (Def 2.3, Def 2.9, Lemma B.12 read) |
| S12 | Ambient commutators in $\le\lvert H\rvert\lvert S\rvert$ balls of radius $a$; Ramsey; differences of successive intervals ⇒ direction list in $D^{16}$ (metric-roadmap; diagonal-boards §1) | VERIFIED |
| S13 | Orientation and colour classes (ordinary-scarcity §1) | VERIFIED |
| S14 | Bounded relations corollary, budget $10^{15}$ (ordinary-scarcity §2) | VERIFIED SUBJECT TO the main theorem |
| S15 | Signed boards, all $k\ge4$, one colour (signed-boards §§1–4) | VERIFIED SUBJECT TO S6 |
| S16 | Rooted / forbidden-vertex versions (diagonal-boards §§2–3, signed-boards §3) | VERIFIED |
| S17 | Old route: transversals and abelian square count (bounded-kernel §§3–4, local-discretization §6) | VERIFIED (not needed for the short route) |
| S18 | small-difference-tables (all $d$) | UNRESOLVED (not audited in this round) |

No step is classified GAP or INCORRECT. The remaining items are presentation issues (§4.4).

---

## 2. Primary-source extraction (8 points each)

### 2.1 Gowers–Long, *Partial associativity and rough approximate groups*, GAFA 30 (2020), arXiv:1904.08732v3

1. **Source.** Definition 1.7 (octahedron) p.7–8; Lemma 1.8 p.8; **Theorem 1.9 p.9**;
   Theorem 1.11 p.10; §1.2 "Where the metric group comes from" pp.11–12; "metric group" defined p.3.
2. **Hypotheses and normalization.** $\lvert X\rvert=\lvert Y\rvert=\lvert Z\rvert=n$, $E\subset X\times Y$,
   $\lambda:E\to Z$ a partial Latin square with at least $\varepsilon n^5$ octahedra. An octahedron is
   an ordered pair of ordered rectangles in $E$ with equal labels at corresponding corners;
   degenerate coincidences are allowed. Conclusion, for every positive integer $b$: a set
   $A\subset E$ of density at least $\varepsilon^{b^{25b}}$ (relative to $n^2$, by the paper's usage),
   a group $G$ with a **bi-invariant** metric that may take the value $\infty$, and maps
   $\phi:X\to G$, $\psi:Y\to G$, $\omega:Z\to G$ defined on **all** vertices. Each image is
   1-separated within its own part; no cross-part separation is claimed. Finally
   $d(\phi(x)\psi(y),\omega(z))\le b^{-1}$ whenever $(x,y)\in A$ and $\lambda(x,y)=z$.
3. **Mechanism.** The group is the free group on $X\sqcup Y\sqcup Z$. The distance is $b^{-1}$
   times the minimal van Kampen area using cell relators. Equivalently it is the conjugation-invariant
   word norm counting relator conjugates, which is why the metric is bi-invariant. 1-separation means
   there is no collision diagram of area $<b$ with boundary $uv^{-1}$ for distinct generators in one
   part. The work goes into finding a dense $A$ with this "generalized quadrangle condition", using
   dependent random selection (§2, Thm 2.2) and disc replacements.
4. **Local correspondence.** Rows $X$, symbols $Z$, labels $Y$ in the local notation:
   $X_xZ_z\simeq Y_i$, rounded-directions (1). Ordered octahedra are $\mathcal N_E$
   (neighbour-octahedra §2). The orientations were checked: $X^{-1}Y\simeq Z$ and $YZ^{-1}\simeq X$
   follow by bi-invariance and preserve separation.
5. **Available.** Everything the chain uses: fixed $b=10^{15}$ gives fixed density
   $\kappa=\varepsilon^{b^{25b}}>0$, separation 1 and error $10^{-15}$.
6. **Missing.** Nothing, for the octahedron-rich case. GL gives no information when
   $\mathcal N_E=o(n^5)$.
7. **Lemma.** The chart condition is purely combinatorial: no collision of $<b$ relators.
   ordinary-scarcity §2 uses exactly this. Together with the audited theorem it gives an
   equivalent statement: at $N=O(n^2)$, every dense mark contains a same-part collision of at
   most $10^{15}$ relators.
8. **Where used.** ordinary-scarcity §1 and (1); diagonal-boards §4; metric-roadmap step 1.

### 2.2 Breuillard–Green–Tao, *The structure of approximate groups*, Publ. IHÉS 116 (2012), arXiv:1110.5008v2

1. **Source.** Def 1.1 (multiplicative set) p.2; Def 1.2 (K-approximate group) p.3; Def 2.3
   (non-commutative progression) pp.10–11; Def 2.5; **Def 2.6** ($C$-normal form) p.12;
   Def 2.8 and **Def 2.9** (local coset nilprogression) p.13; **Thm 2.10** p.13; App. B:
   Def B.1 (symmetric local group) p.78, Remark B.3 (discrete case), Def B.4 (well-defined
   finite products) p.79, Def B.6, Def B.7 and Prop B.8 (cancellative), Def B.11 (sub-local group,
   normalising neighbourhood) p.82, **Lemma B.12** (local quotient) p.83.
2. **Hypotheses.** $A$ is a finite symmetric set containing id in a symmetric local group,
   with $(A\cup A^{-1})^{200}$ well-defined (Def B.4: every subinterval product exists and all
   splits agree). There must be a symmetric $X\subset A^3$ with $\lvert X\rvert\le K$ and $AA\subseteq XA$.
   Discrete topology is allowed (Remark B.3). Conclusion: $A^4$ contains $P=\pi^{-1}(Q)$. Here $H$ is
   a finite genuine subgroup with a cancellative normalising neighbourhood $G_0$, and $W\supseteq H$
   satisfies $W^6\subset G_0$ (that is, well-defined in $G_0$) and $WH=HW=W$. The map
   $\pi:W\to W/H$ is from Lemma B.12, and $Q$ is a nilprogression in $O_K(1)$-normal form with
   rank and step $O_K(1)$ and $\lvert P\rvert\gg_K\lvert A\rvert$. The constants are ineffective
   (ultrafilters).
3. **Mechanism.** Lemma B.12: $\pi(g)=\pi(h)$ iff $gh^{-1}\in H$. The product $[g][h]$ is defined
   iff **some** representatives multiply into $W$, and then it equals $[g'h']$. Def 2.3:
   *all* products with $\le N_j$ occurrences of $u_j^{\pm1}$ are well-defined, so $u_i^n\in Q$ for
   $\lvert n\rvert\le N_i$. Def 2.6(ii) (local properness): $u_1^{n_1}\cdots u_r^{n_r}$ are distinct for
   $\lvert n_i\rvert\le N_i/C$. Def 2.6(iii) (volume): $\lvert Q\rvert\le C\prod(2\lfloor N_i\rfloor+1)$.
4. **Local correspondence.** The local group is the classes of $D^{400}$ modulo
   $x\sim y\iff x^{-1}y\in K$, with product (3) of bounded-kernel §2. Then $\mathcal A=[D^2]$,
   $A^4=[D^8]$, and $H\subset A^4$ because $\mathrm{id}\in Q$.
5. **Available.** All the Def B.1 axioms were rechecked: partial closure, local associativity
   (the two bracketings differ by an element of $KK\cap W\subseteq K$), identity and inverses. The
   200-fold products are well-defined via literal representatives in $D^{400}$. The covering is
   $AA\subseteq XA$ with $\lvert X\rvert=O(1)$, from disjoint translates $x[D]$ inside $[D^5]$.
6. **Missing.** None, for the qualitative use. Any rate in $n$ would need effective BGT bounds,
   which are unavailable.
7. **Lemma used (checked).** Let $x_i,x_j\in\pi^{-1}(Q)$ lift $u^i,u^j$ with $i+j\le N$. Then
   $x_ix_j\in W$, $x_jx_i\in W$ and $(x_ix_j)(x_jx_i)^{-1}\in H$. Proof: write $x_i=h_1g'$ and
   $x_j=h_2h'$, where $g'h'\in W$. Then $x_ix_j=h_1(g'h_2g'^{-1})g'h'\in HHW=W$, by normalisation
   (the conjugate lies in $W^3\subset G_0$) and well-definedness of $W^6$. Lemma B.12 finishes.
8. **Where used.** bounded-kernel §4; local-discretization §5; metric-roadmap, "stable step".

### 2.3 Polymath, *A new proof of the density Hales–Jewett theorem*, Ann. Math. 175 (2012), arXiv:0910.3926

1. Thm 1.4, p.2; Thm 1.6 (multidimensional DHJ).
2. For all $k$ and $\delta>0$ there is $\mathrm{DHJ}(k,\delta)$: every $A\subseteq[k]^p$ with
   $p\ge\mathrm{DHJ}(k,\delta)$ and $\lvert A\rvert\ge\delta k^p$ contains a combinatorial line. The
   wildcard set $W$ is nonempty.
3. Black box.
4. Alphabet $\{0,1\}^2$ (four letters): a line is exactly the square $(u_i,v_j)$ with common
   wildcard set $W$. Alphabet $\{-1,0,1\}^2$: the nine-point array of signed boards.
5. Each board is a subset of $[4]^p$ with at most one mark per word, and the density threshold
   $c_\delta/(2C_\delta^2)$ is fixed before $p$.
6. None.
7. —
8. rounded-directions §4; signed-boards §2; small-difference-tables §1 (Thm 1.6 or induction).

### 2.4 Long, *A note on the Brown–Erdős–Sós conjecture in groups*, arXiv:1902.07693 (CPC 2020); Nenadov–Sudakov–Tyomkyn, arXiv:1902.07614 (MPCPS 169 (2020) 323–333)

1. Abstracts read [LIT]. Theorem numbers were not extracted this round.
2. Both concern dense subsets of multiplication tables of (finite) groups. Long: such a set
   contains a large part of the addition table of $\mathbb Z/k$ or the full table of a large
   abelian group. Consequences: $t$ triples on $O(\sqrt t)$ vertices, and $t$ triples on at most
   $t+3$ vertices.
3. Long's method is multidimensional Szemerédi plus **density Hales–Jewett**. It is the exact-group
   prototype of the local §4 board argument.
4. The local chain is a metric analogue. Rounding and Ramsey replace exact products, and local BGT
   replaces the exact group structure.
5–6. The local proof needs neither finiteness nor exactness.
7. Recommendation: cite Long 1902.07693 as the $b=\infty$ prototype in the write-up.
8. metric-roadmap (credit and comparison).

### 2.5 Hrushovski–Rodríguez Fanlo, *On metric approximate subgroups*, arXiv:2209.01262

1. Abstract only [LIT].
2. A bi-invariant metric; $XX$ is covered by $k$ translates of $X\overline D_r$, plus an extra finite
   covering assumption. Structure (a Lie model) is in the spirit of Hrushovski's theorem.
3–6. The local chain does **not** need it. Bounded packing (S3) and the kernel trick (S8–S9) give an
   *exact discrete* local group, so the discrete BGT theorem suffices. Nothing in HRF contradicts
   the local steps.
7. Possible alternative: HRF could replace S8–S9 by a direct metric structure theorem. That would
   not simplify anything for $k=4$.
8. —

---

## 3. Dependency graph

```mermaid
graph TD
  GL[GL Thm 1.9, b=1e15: chart, density kappa<br/>VERIFIED LIT] --> OS1[ordinary-scarcity §1<br/>orientation, colour class<br/>VERIFIED]
  OS1 --> RD1[rounded-dir §1: covers (2), j<=40001<br/>VERIFIED]
  RD1 --> PK[packing in radius-1/4 balls<br/>VERIFIED]
  RD1 --> TR[translates (3): B^4002 in (K B^2)_rho<br/>VERIFIED]
  RD1 --> SYM[symbols in (B^2 P)_2eps, A_0<br/>VERIFIED]
  PK --> BK1[bounded-kernel §1: kernel iteration<br/>VERIFIED]
  BK1 -->|S grows| DIR[direction hypothesis (4) in B^4000<br/>VERIFIED]
  BK1 -->|S bounded| BK2[bounded-kernel §2: class local group, A=[D^2]<br/>VERIFIED]
  BK2 --> BGT[BGT Thm 2.10 local, Def 2.9, Lemma B.12<br/>EXT. VERIF.]
  BGT -->|H large| SYL[Sylow: growing abelian subgroup<br/>VERIFIED]
  BGT -->|H bounded| LIFT[arbitrary lifts, commutators in H<br/>VERIFIED s.t. BGT]
  SYL --> DB1[diag-boards §1 / roadmap: Ramsey on K-balls,<br/>interval differences in D^16 — VERIFIED]
  LIFT --> DB1
  DB1 --> DIR
  PRR[product Ramsey §2<br/>VERIFIED] --> RD3
  DIR --> RD3[rounded-dir §3: heads H_p, props 1-3<br/>VERIFIED]
  TR --> RD3
  PK --> RD3
  RD3 --> RD4[rounded-dir §4: DHJ(4) boards, exposure count<br/>VERIFIED s.t. DHJ]
  SYM --> RD4
  DHJ[Polymath Thm 1.4<br/>VERIFIED LIT] --> RD4
  RD4 --> MAIN[C_Y = omega(n^2): (7,4) for k=4]
  RD3 --> SB[signed-boards: all k>=4, one colour<br/>VERIFIED s.t. RD3]
  DHJ --> SB
  RD3 --> DB2[diag-boards §§2-3 rooted<br/>VERIFIED]
  MAIN --> OS2[ordinary-scarcity §2: 1e15-relator collisions<br/>VERIFIED s.t. MAIN]
```

---

## 4. Step-by-step audit

### 4.1 Covers, packing, translates (rounded-directions §1)

* **Walk covers.** Pairs in $U$ have at least $l/2$ good middle rows, giving $\gg_\delta n^3$
  length-four walks. The initial row and the label quadruple determine the walk. The alternating
  label product approximates $X_xX_y^{-1}$ within $4\epsilon$. Two difference values more than
  $8\epsilon$ apart have disjoint quadruple sets. So at most $n^4/(cn^3)=O(n)$ such values are
  separated. ✓ The constants were checked: $\xi=2^{-10}\delta^3<\delta^2/128$, so some large
  neighbourhood has at most $l^2/8$ poor pairs. ✓
* **Popular differences.** Cauchy gives $\gg n^3$ coincidences. The identity
  $d(ab^{-1},a'b'^{-1})=d(a'^{-1}a,b'^{-1}b)$ is exact under bi-invariance (also checked by the
  [DATA] script, test B). For fixed $(a',a)$ there are at most $n$ pairs $(b,b')$. ✓
* **(2).** Record $(x_1,y_j,\text{centres of }y_ix_{i+1}^{-1})$. Recovery runs successively by
  1-separation, and the record determines the product within $24j\epsilon$. Then
  $\#\text{records}/\#\text{reps}=O(n^{j+1})/\Omega(n^j)$. ✓
* **Packing.** Take a maximal $\rho/2$-separated $Q$ in a radius-$1/4$ ball. In $QR$, distinct
  right factors are at distance $\ge1-\tfrac12$, and a common factor preserves distance. Since
  $96\cdot40001\cdot10^{-15}\approx3.8\cdot10^{-9}<\rho/2=5\cdot10^{-8}$, each cover ball holds at
  most one point. So $\lvert Q\rvert\le O(n)/\lvert R\rvert$. ✓
* **(3).** A maximal list with cross-distances $>\rho$ between translates $kR$ is bounded by (2)
  at $j=4003$. Maximality gives $d(w,kr'r^{-1})\le\rho$. ✓

### 4.2 Rounded heads (rounded-directions §§2–3): the long-word issue

The questions asked were: what is coloured, how many colours, whether that depends on $p$, and
whether Ramsey comes before or after DHJ. Answers:

* The colours are part indices of a fixed partition of one radius-$1/4$ ball of $B^{4004}$
  (property 1) or of $B^4$ (property 2) into $O_\delta(1)$ parts of diameter $\rho$. The palette
  size is the packing constant of S3, **independent of $p$**. The number of colourings at step $j$
  grows with $p$: subsets $W\subseteq[j]$, $3^{j}$ order patterns, $p$ later pools and pair patterns
  for property 3. It is finite for fixed $p$.
* Order of quantifiers: $\delta\to(c_\delta,C_\delta)\to p=\mathrm{DHJ}(4,c_\delta/2C_\delta^2)\to$ thin
  pools (sizes still $\to\infty$ as $n\to\infty$, no rate) $\to$ sample letters $\to$ apply DHJ
  board by board. ✓ No circularity.
* Bounds were recomputed:
  - Each step's input errors are $2\sigma+5\rho<1/4$ (property 1) and $7\rho<1/4$ (property 2).
    Partitioning restores $\rho$. The recursion is "error $\le$ fixed bound $<1/4$, then reset to
    $\rho$", so nothing accumulates. ✓
  - Property 3: a homogeneous "distance $\le1/4$" pattern would put arbitrarily many outputs that
    differ in one slot, mutually more than $a/3-2\rho>\rho$ apart, into one radius-$1/4$ ball. That
    contradicts S3. ✓
* (5) uses only the **common** translate $k_j$, which comes from a $\lvert\mathcal K\rvert$-colouring
  of tuples. ✓ Property 2 for $j\notin W$ uses property 1 at $j-1$ with $t$ the slot-$j$ letter,
  which lies in a later pool. ✓

### 4.3 DHJ count (rounded-directions §4)

* Marks: one mark per (cell, word); at most one cell per (board, word) by separation. So there are
  $4^p\lvert A_0\rvert$ marks on $\le C_\delta^2n^2$ boards, and at least $c_\delta n^2/2$ boards are
  dense. ✓
* Line: the row depends only on $i$ and the symbol only on $j$. Rows are distinct by property 3,
  because $u_0\neq u_1$ at the $W$ slots. Property 2 on $W$ keeps the diagonal labels within
  $5\rho+2\epsilon<1$, so they are equal. All four cells are in $A_0\subseteq A$. Off-diagonal labels
  may coincide (6 vertices), which is still $\le7$. ✓
* Exposure: the $00$ corner and the frozen strings $u_0,v_0$ determine the board. The bit-one letter
  at one wildcard slot $w$ is uniform on $\lvert S_w\rvert-1$ values, and property 3 allows at most
  one value. So
  $c_\delta n^2/2\le\#\text{lines}\cdot C_Y/(\min\lvert S_i\rvert-1)$. ✓

### 4.4 Kernel and local group (bounded-kernel §§1–2, metric-roadmap stable step)

* **Insertion.** An offending $y$ (an inverse, a product, or a conjugate in $W\setminus K$) commutes
  with $W$ to within $3(\sigma+2a)=0.036<1/4$, and with $S$ to within $\sigma$, because $y\in W$. It is
  at distance $>a$ from $S$. Shrinking $T$ by the packing pigeonhole restores commutation $\le2000\rho\le\sigma$
  on the new $W'\subseteq W$. No error accumulates with the number of insertions. ✓
* **Class local group.** Word-length bookkeeping was checked: symmetry and transitivity need
  length $\le800$, a changed representative $\le1600$ (as an element $\le1200$), associativity
  $\le2000$. Def B.1(i)–(v) hold, and Def B.4 holds for 200 factors. ✓
* $\lvert[D^j]\rvert=O(n)$ for $j\le400$: points of one tiny cover ball differ by an element of
  $W$ within $a$ of $1\in S$. $\lvert[D]\rvert\ge\lvert T\rvert/\lvert S\rvert$: each class lies in
  $\lvert S\rvert$ balls of radius $a$. The covering constant is bounded. ✓
* **Stable step.** If $\lvert H\rvert\to\infty$, a growing abelian subgroup exists. The Sylow argument
  is correct: $C_P(U)=U$ for a maximal normal abelian $U$, so $\lvert P\rvert\le b\cdot b!$. If
  $\lvert H\rvert$ is bounded, then $\lvert Q\rvert=\lvert P\rvert/\lvert H\rvert\to\infty$, the volume
  bound forces some $N_i\to\infty$, and local properness gives distinct $u^0,\dots,u^{2m}$. Lifts are
  as in §2.2 item 7.
* Ambient commutators: $r_ir_jr_i^{-1}r_j^{-1}\in D^{32}$ represents the local product, whose class
  is in $H$. With fixed representatives $\varrho_c\in D^8$ we get $\varrho_c^{-1}\cdot\mathrm{comm}\in D^{40}\cap K$.
  So the commutators lie in $\le\lvert H\rvert\lvert S\rvert$ balls of radius $a$. Ramsey makes them
  pairwise within $2a$. Then exact bi-invariance (DATA test E) gives
  $d([r_j^{-1}r_i,r_k])=d(c_{ik},c_{jk})\le2a$. Differences from disjoint later intervals commute to
  within $4a\le\sigma$. Greedy choice gives $>a/3$ separation. ✓
* Representatives of distinct classes are $>a$ apart, because $1\in S$ throughout. ✓

**Presentation points.** None of these affects validity.

1. metric-roadmap says the stable-case list "contradicts the assumed bound". It is cleaner to say it
   *is* a direction list in the sense of rounded-directions (4). The extra property "commutes with
   $W$" belongs only to the kernel iteration and is not needed.
2. bounded-kernel §2 should state explicitly that the product domain is "some $z\in D^{400}$ with
   $(xy)^{-1}z\in K$", and that Def B.1(i) holds trivially in the discrete topology.
3. In Lemma B.12 lifts differ by $H$ on the left. The roadmap's "left on the first, right on the
   second" is fine because $H$ is normalised by $W$. State this.
4. The write-up should cite BGT Def 1.1 for the exponent 200 and Def 2.3 for the well-definedness
   of $u^n$, $\lvert n\rvert\le N$, which local properness presupposes.
5. Cite Long 1902.07693 for the exact-group DHJ approach.

### 4.5 Signed boards and rooted versions

* (1) $D(U\cup V)\simeq_\rho D(U)D(V)$ follows from property 2 with $W=V$. (2) holds with $3\rho$.
  The labels at $r_*d_0^{i-j}z_*$ use exact powers of one element $d_0$. ✓ If the two outer rows
  coincide, Latin uniqueness forces the two outer symbols to coincide, which gives an intercalate.
  Otherwise there is a 7-cell core on 9 vertices. Vertex counting for prefixes gives $\le k+3$. ✓
* Forbidden labels at diagonal-boards §2: unexposing a non-root index fixes the other axis, so
  Latin uniqueness gives at most one bad choice. ✓ Cleaning in §3: an equality between positions
  using $\ge3$ distinct indices yields a repeated label in one line after varying a singly-used
  index. ✓

---

## 5. Shortest reconstruction for k=4

**Theorem.** Let $A$ be a partial Latin table with parts of size $\le n$ and $\lvert A\rvert\ge\delta n^2$.
Suppose it has 1-separated coordinates in a bi-invariant metric group with $d(X_xZ_z,Y_i)\le\epsilon\le10^{-15}$
on $A$. Then the number of ordered rectangles with all four cells in $A$, distinct rows, distinct
symbols and equal diagonal labels is $\omega(n^2)$.

1. *(covers)* $R$, $B=R\cup R^{-1}\cup\{1\}$ as in §4.1, with $B^j$ covered by $O_{\delta}(n)$ balls
   of radius $48j\epsilon$ for $j\le40001$. Consequences: packing (S3) and translates (S4).
2. *(directions)* There are $S_n\subseteq B^{4000}$ with $\lvert S_n\rvert\to\infty$, pairwise
   distances $>a/3$ and pairwise commutation errors $\le\sigma$. Proof: run the kernel iteration.
   Either $S$ grows, or the classes of $D^{400}$ modulo the closed kernel form a discrete local group
   in which $[D^2]$ is an $O(1)$-approximate group of size $\asymp n$. In that case BGT Thm 2.10 gives
   a growing list of distinct elements of $A^4$ whose commutators lie in a bounded set $H$. Finite
   Ramsey on the $\le\lvert H\rvert\lvert S\rvert$ covering $a$-balls, followed by differences over
   disjoint intervals, gives $S_n$.
3. *(rounded heads)* For fixed $p$: disjoint pools $S_1,\dots,S_p$ and $H:\prod S_i\to B^2$ with
   (P2) $H(I)H(J)^{-1}$ varying by $\le\rho$ under common changes on any $W$, and (P3) distinct
   tuples at distance $>1/4$. (P1) is an auxiliary invariant.
4. *(DHJ)* Fix $p=\mathrm{DHJ}(4,c_\delta/2C_\delta^2)$ first, then thin, sample and count boards.

*Is DHJ needed at $k=4$?* As far as this audit can tell, yes. The obvious direct alternative uses
boards named by $(rs^{-1},tz)$ with marks at $(s,t)\in S^2$. It would need
$st^{-1}\simeq s't'^{-1}$, i.e. additive structure (a progression) inside $S$. Approximate
commutativity does not give that without long products, and long products are exactly where
errors accumulate. The binary cube $\{H(u)\}$ with rounding is the cheapest structure on which the
"square" identity (P2) holds at fixed error, and squares in $(\{0,1\}^2)^p$ are DHJ(4) lines.
In the stable case alone, the old route (bounded-kernel §§3–4, an exact abelian square count by
removal) avoids DHJ. The unstable case still needs it.

*Which cells must exist?* All four cells of each produced rectangle lie in $A_0\subseteq A$, because
each board mark is an actual cell of $A_0$. Nothing outside the dense piece is used.

---

## 6. Smallest unresolved lemma and replacement attempts

No gap was found, so there is no first invalid inference. The only residual dependence is on
BGT Thm 2.10 in the **local** setting. Its statement is explicit, and its proof is in the
refereed paper (Section 9 uses local groups essentially). This is classified REQUIRES EXTERNAL
VERIFICATION only in the sense that we did not re-audit BGT's proof.

Attempted counterexamples, all of which failed:

* **SO(3) δ-net at tolerance $10^{-15}$** (GL Example 1.1 with scaled metric). This is a chart of
  density $\asymp10^{-45}$. The constants in (2) and the packing are $\asymp10^{45}$, which is
  consistent. Elements within true distance $0.1\delta^{1/2}$ of the identity give $\asymp n^{1/2}$
  separated $\sigma$-commuting directions, and the conclusion ($\asymp n^3$ rectangles heuristically)
  holds. No contradiction.
* **Groups where no separated elements approximately commute**, such as free groups with the
  relator norm. In a chart these force the stable case. BGT then supplies nilpotent structure and
  hence commutators in a bounded set, so the example cannot remain a dense chart.
* **Long cyclic directions where rounding loses separation.** Property 3 is maintained at every
  step by the packing contradiction, independently of how the rounding translates are chosen. The
  separation of the inputs (S has separation $>a/3$, earlier tuples $>1/4$) is all that is used.

---

## 7. Extensions and novelty

* **Rate.** None is effective. In the stable case with bounded $\lvert H\rvert$, the old count
  $C_Y\gg n^2m$ (bounded-kernel §4) with $m\gg n^{1/r}$ from the volume bound would give
  $n^{2+c(\delta)}$ with ineffective $c$. That would be a power gain on that branch only. The
  unstable branch has iterated-log growth through Ramsey and DHJ. Nothing points toward
  $\Omega(n^3)$, which is Solymosi's conjectured order even for groups.
* **Novelty boundary.** The exact-group analogues are Solymosi (finite groups, $k=4$,
  arXiv:1309.0133), Long 1902.07693 and NST 1902.07614 (finite groups, all $k$). GL does not
  mention BES. Searches found no published statement "positive octahedron density ⇒ ω(n²)
  (7,4)-configurations", nor any metric BES. The kernel quotient plus rounding-Ramsey plus local
  BGT combination appears new. **Novelty requires expert confirmation** (REQUIRES EXTERNAL
  VERIFICATION). It does not bear on general BES(7,4): dense tables with $\mathcal N_E=o(n^5)$
  exist (distinguished-node §4), and random-like tables have $\Theta(n^4)$ octahedra.

---

## 8. Recommendations for the p1157 Codex session

1. **Freeze and consolidate the k=4 theorem.** Write one self-contained note in the order of §5,
   with exact citations: GL Thm 1.9 p.9; BGT Defs 1.1, 1.2, 2.3, 2.6, 2.9, Thm 2.10 pp.2–13;
   Defs B.1, B.4, B.11 and Lemma B.12 pp.78–83; Polymath Thm 1.4 p.2; Long 1902.07693 as the
   prototype. Fix the five presentation points in §4.4. Mark it as audited by Agent A (no gap).
   Low cost, high value.
2. **Move effort to the octahedron-poor branch.** This chain settles the $\mathcal N_E\ge\varepsilon n^5$
   case. Every further BES(7,4) gain must handle $\mathcal N_E=o(n^5)$ at fixed density: the
   mixed-table and distinguished-node criteria, or ordinary-scarcity §§3–7 at half density. Do not
   spend more time hardening the metric branch.
3. **Optional quantitative side result.** On the stable branch with bounded $H$ (or $H$ with a
   polynomially large abelian subgroup), check whether bounded-kernel §4 gives $C_Y\ge n^{2+c}$.
   That would be a clean power gain under octahedron richness plus stability. Also check whether the
   relator-collision reformulation (ordinary-scarcity §2) gives a GL-free combinatorial proof of the
   same statement.

---

*Latest Codex records checked before finalizing:* attack-log.md through **§12.369** ("Lifts with
many distinct cells", line ~7576 of 7580); HANDOVER.md metric checkpoint (2026-12-29). No newer
entry modifies the metric chain.

*[DATA]* [agentA/scripts/check_biinvariant_steps.py](agentA/scripts/check_biinvariant_steps.py)
ran 20,000 random SU(2) trials (Frobenius distance, bi-invariant) of the seven elementary
identities and inequalities used (tests A–G) and found 0 violations. This is a finite sanity
check, not a proof. [agentA/scripts/pdftext.py](agentA/scripts/pdftext.py) is the stdlib
extractor used to read the GL and BGT PDFs. The input PDFs stayed in the session scratchpad and
were not copied here.
