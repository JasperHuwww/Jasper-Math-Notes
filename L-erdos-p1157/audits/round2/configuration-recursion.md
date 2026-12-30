# Configuration recursion and deficiency: audit of the 64-cell diagram (Agent B, round 2)

Date 2026-12-29. Author: Agent B of the round-2 literature/audit team. Every statement is tagged.
Classification labels are VERIFIED, VERIFIED SUBJECT TO A NAMED LEMMA, GAP, INCORRECT, UNRESOLVED and
REQUIRES EXTERNAL VERIFICATION. Scripts are in `literature/round2/agentB/` (Python 3.9 stdlib only) and
their outputs are saved there as `out_*.txt`. Anything marked [DATA] is a finite computation on one
fixed diagram and is not a proof of anything beyond that diagram.
The latest attack-log section checked before finalizing is **§12.372** (Spread of one output in a diagonal).
Codex sections 12.369–12.372 (circuit lifts, tree obstruction, crossed partitions, diagonal spread)
appeared during this audit. They are taken into account in §§4.5, 6 and 7. Circuit lifts was reviewed only at
the level of its logic; its finite certificate was not re-run.

Notation. δ(U) = |U| − e(U) is the CGLS "difference" (Codex calls it "surplus"). A (v,e)-configuration
means e distinct cells on at most v vertices. ν = N_E/n^5 is the ordinary Latin octahedron density (ordered,
with repetitions). cl(·) is Latin closure: two known vertices of a cell determine the third.

---

## 1. Verdict summary

| # | Item | Verdict |
|---|---|---|
| V1 | The diagram (70 vertices, 64 cells, parts 20/30/20, 64 leaves = 41 distinct triangles that cover all 64 cells) is correctly built from the description in triangle-splitting.md §2 | **VERIFIED** [DATA+PROOF]. Rebuilt from the text (`diagram.py`) in two creation orders. It is isomorphic, with the seeds fixed, to the literal table in `code/audit_codex_triangle_splitting.py`. |
| V2 | Ω(n^6) homomorphisms (6-seed assignments with all 64 cells present) from any list of δn³ genuine triangles | **VERIFIED SUBJECT TO** the partite hypergraph removal lemma (Tao, Cor. 1.14, p. 6), used three times with fixed parameters (§3.1). |
| V3 | Collision accounting: all 815 same-part pairs cost o(n^6) when ν = o(1) | **VERIFIED**. A separate verifier certifies all 815 pairs: 747 at ≤ n^5, 62 by the Latin-triangle rule at ≤ ν^{1/8}n^6 and 6 by the rectangle rule at ≤ √ν n^6. No Codex rule application is unjustified. |
| V4 | The four Codex rules (one occurrence, one active input, Latin triangle, rectangle) | All four **VERIFIED**. The Latin-triangle rule is **VERIFIED SUBJECT TO** face-triangles (1), p^8 ≤ ν, which I re-derived independently (§3.3). |
| V5 | Codex's classification 738/3/31/43 | Correct but not tight. Six pairs it charged to ν have **closure certificates at n^5**: (27,31), (27,58), (39,66), (39,67), (43,46), (46,67) in Codex numbering. The bound improves to n^6(c(δ) − 747/n − 26ν^{1/8} − 42√ν). |
| V6 | Is the hypothesis ν = o(1) necessary for vertex injectivity? | **Yes, rigorously, for 62 of the 68 ν-pairs.** They coincide identically in the tripartite table of F_2^m (cells x+y+z = 0, ν = 1). 19 also coincide in every abelian group and 13 in every group. |
| V7 | §5 claim: no 4 cells on ≤ 7 vertices; minimum 4-cell span 8 (2201 times); 66 loose triangles | **VERIFIED** [DATA]. Exhaustive check: every 3-set closure has ≤ 3 cells. |
| V8 | Relation to (67,64) and BES(7,4) | The diagram is a (70,64), δ = 6. It is not a (67,64) and does not give (7,4). The Codex file states this correctly. |
| N1 | Novelty against CGLS/JMMS | The mechanism is the **parametrized version of the CGLS multiplication lemma** (Lemma 3.1) and of the Sárközy–Selkow doubling. It is not a new paradigm. The concrete chain (6,3)→(13,9)→(30,25)→(70,64) beats Sárközy–Selkow at each level. The diagram **is CGLS-nice**: A = {10,12,17,21,22,29,42} in Codex numbering, checked exactly. It is **not JMMS-eligible**. |
| N2 | Unconditional corollary (new here) | Without any ν hypothesis, every dense 3-graph has (e+4,e) for e ≤ 9, (e+5,e) for e ≤ 25 and (e+6,e) for e ≤ 62. This is shown by certifying cell merges instead of vertex collisions (§5.3). **Superseded numerically** by Codex circuit lifts §12.369 (9 / 30 / 106), which reached the same "distinct cells" idea independently. My result is independent corroboration of the weaker numbers. Novelty against the literature: **REQUIRES EXTERNAL VERIFICATION**. |
| O1 | Can recursion reduce deficiency? | **No** within any argument that uses only density, ν = o(1) and a dense triangle list. Rigorous random-host obstruction (§6.1): Ω(n^k) injective copies force δ(F) ≥ k. This complements the Codex tree obstruction (§12.370), which covers formal lifts only. |
| O2 | Controlled collisions as deficiency reduction | Each single ν-pair identification gives a linear (69,64) (δ = 5) with **no** (7,4) inside. 18 of the 2278 double identifications of ν-pairs contain a (7,4). Under ν = o(1) all of these events are o(n^6). Nothing forces them at exponent 5 (§6.2). |

**Bottom line for p1157.** Triangle splitting is correct as stated. It is a supersaturation result for a
deficiency-6 configuration, and its ν-hypothesis is genuinely needed. It cannot be upgraded by recursion to
deficiency 3. A route to BES(7,4) must use (7,4)-scarcity, N = O(n²) or N = o(n³), in a way that ν = o(1)
does not encode. A random host has ν → 0 but N ≍ n³.

---

## 2. What exactly is claimed: (70,64) vs (67,64) vs (7,4)

* **Claimed (triangle-splitting.md §1, §4):** suppose ν = o(1), or ν ≤ ν₀(δ). Then a list of ≥ δn³ ordered
  genuine triangles (a,s,t),(r,b,t),(r,s,c) with a ≠ r yields ≥ n^6(c(δ) − 741/n − 31ν^{1/8} − 43√ν)
  **injective** labelled copies of one fixed 64-cell, 70-vertex diagram. All 41 distinct leaf triangles
  lie in the list. Deficiency v − e = 6, so this is a (e+6,e)-configuration with e = 64.
* **Not claimed:** a (67,64) (deficiency 3) or any (e+3,e) with e ≥ 4. The diagram has minimum 4-cell span
  8, so it contains no (7,4) (V7).
* **Deficiency profile of the diagram** [DATA, exact, `deficiency.py`]. E_k is the largest number of cells
  in a sub-configuration of deficiency ≤ k. It equals max over k-sets S of e(cl(S)) (proof in §5.1).

  | k | E_k | maximizers | sub-configurations obtained (prefixes) |
  |---|---|---|---|
  | 2 | 1 | single cells | — |
  | 3 | 3 | the 66 loose triangles (6,3) | no (7,4) |
  | 4 | 9 | 18 copies of a (13,9) | (e+4,e) for e ≤ 9 |
  | 5 | 25 | 6 copies of a (30,25) | (e+5,e) for e ≤ 25 |
  | 6 | 64 | the whole diagram | (e+6,e) for e ≤ 64 |

  The level sub-diagrams of the recursion are exactly (6,3) → (13,9) → (30,25) → (70,64). These are the
  subtrees of one level-1 and one level-2 tuple.

---

## 3. Audit of the diagram and of the 815 collisions

### 3.1 Homomorphism count (five-crosses §6, (7); triangle-splitting §2)

The steps are as follows. Level 1 splits s = d with free variables (a,t,r,c) and no parameters. Level 2
splits p = r with free variables (b,t,d,c) and parameter s. Level 3 splits t = z with free variables (a,s,p,b)
and parameters (r,d). On each diagonal any three free variables determine the fourth. I checked all four
faces at each level by hand. For example, at level 1: (a,t,r)→s=[a,t], c=[r,s]; (a,t,c)→r=[s,c];
(a,r,c)→s=[r,c], t=[a,s]; (t,r,c)→s=[r,c], a=[s,t]. Hence the diagonal simplices are face-disjoint. Deleting
o(n³) triples per face cannot kill the c·n³ diagonals, so removal (Tao, Cor. 1.14, p. 6; Gowers;
Nagle–Rödl–Schacht–Skokan) gives Ω(n^4) solutions for every good parameter value. Good parameters form a
positive proportion by averaging, since each parameter value carries at most n³ diagonals. The face
condition is "triple ∈ projection of the preceding family". By Latin uniqueness it returns a unique witness,
and that witness is in the preceding family. The replacement table in §2 is exactly this inversion, which I
checked symbol by symbol. The union of the 64 leaf triangles' cells is the whole cell set (`diagram.py`), so
every formal cell is a host cell for every final tuple. A dense list exists unconditionally: the
Ruzsa–Szemerédi argument applied to the tripartite graph of the cells, minus the O(n²) cell triangles,
gives it. **VERIFIED SUBJECT TO the removal lemma.**

### 3.2 Independent verifier (`verify_collisions.py`, output `out_verify.txt`)

The verifier builds the diagram with its own code, from the text alone, without importing Codex code. For
each of the 815 same-part pairs it identifies the two vertices and searches for:

* **C5:** ≤ 5 vertices whose closure is everything. The count is then ≤ n^5. This rule subsumes both
  "one occurrence" and "one active input". Both are closure arguments: given the other five seeds, compute
  everything not depending on the sixth, then walk the unique injective path back.
* **TRI:** a 6-generating set split into 3 frozen and 3 active vertices. Disjoint-mask propagation, keeping
  all derivations, must yield a cell whose masks are {12},{13},{23}. The count is then
  ≤ n³ · p(E) n³ ≤ ν^{1/8} n^6.
* **RECT:** an occupied rectangle (u,v,λ1),(u,y,λ2),(x,v,λ3),(x,y,λ4) and a set J with |J| ≤ 2 such
  that cl({u,x,v,y} ∪ J) is everything, and λ ∪ J ⊆ cl(S) with |S| ≤ 5. The count is then ≤ Σ_λ b(λ)m(λ)
  ≤ (max b · Σ b · Σ m²)^{1/2} ≤ (n²·n^5·N_E)^{1/2} = √ν n^6.

Every certificate found is re-verified with a naive closure. Result: **C5 747, TRI 62, RECT 6, unresolved
0.** Every pair is certified, and every Codex rule application that I re-derived is justified. I found **no
unjustified pair**.

Comparison with Codex (by isomorphism, using `crosscheck.py`). My ν-pairs (68) are a subset of Codex's
ν-pairs (74). The six extra Codex ν-pairs have n^5 certificates (Codex numbering):

| pair | Codex rule | 5 generators (Codex numbering) |
|---|---|---|
| (27,31) | TRI | 3, 8, 27, 29, 52 |
| (27,58) | TRI | 0, 8, 36, 45, 68 |
| (39,66) | RECT | 7, 10, 12, 35, 64 |
| (39,67) | TRI | 0, 2, 12, 57, 68 |
| (43,46) | TRI | 0, 6, 7, 8, 51 |
| (46,67) | TRI | 6, 8, 9, 55, 68 |

**Consistency test** (`group_collisions.py`, `crosscheck.py`). Some pairs coincide identically in a group
host with ν = 1. No such pair can have a ν-free o(n^6) certificate, and indeed none received an n^5
certificate in either classification:

* In F_2^m (x+y+z = 0), 62 pairs coincide. All 62 are among my 68 ν-pairs: 26 TRI and 36 RECT in the Codex
  classes.
* In every abelian group (Z-linear forms), 19 pairs coincide, all RECT in the Codex classes. Z_m for
  m = 3…12 gives the same 19.
* In every group (free-group words, cells xyz = 1), 13 pairs coincide.
* The 6 ν-pairs that do not coincide in F_2^m are (26,31), (26,58), (31,58), (42,46), (46,66), (49,61), all
  RECT. Whether ν is needed for them is **UNRESOLVED**. It is irrelevant to validity.

### 3.3 The four rules

| Rule | Codex count | What it assumes | Status |
|---|---|---|---|
| One occurrence | 738 | A seed occurs once in the formal expansion of x and not in y. Given the other five seeds, y is fixed and x is injective in that seed. The count is ≤ n^5. | **VERIFIED** (closure argument; all such pairs are C5 in my run) |
| One active input | 3 | Mask propagation: a fully known cell has a bit at one vertex only. Given the other five inputs the other two vertices are fixed, so Latin uniqueness fixes the third, and injectivity fixes the input. Mixing derivations is legitimate because each derivation agrees with the true value on genuine assignments. | **VERIFIED** |
| Latin triangle | 31 | Masks 3, 5, 6 give three partial Latin maps on pairs of active inputs, each injective in each variable by induction through Latin cells. After permuting inputs they fit the A, B, C roles of face-triangles §1. Lemma: p(E)^8 ≤ ν. I re-derived it: the box-norm inequality gives #K^{(3)}_{2,2,2}(I,J,K) ≥ T^8/(|I||J||K|)^6 ≥ p^8 n^6. Each such octahedron maps to an ordinary E-octahedron, and given that octahedron, fixing i recovers j, j′, k, k′ and i′ by injectivity, so there are ≤ n preimages. Hence p^8 n^6 ≤ n·N_E. | **VERIFIED SUBJECT TO** the box-norm (Gowers–Cauchy–Schwarz) inequality, which is standard |
| Rectangle | 43 | Σ_λ m(λ)² = N_E: two rectangles with equal entries form a cube, i.e. an ordinary octahedron. Then Σ b ≤ n^5 because (λ, J) lie in the closure of 5 vertices, and max b ≤ n² because \|J\| ≤ 2. Cauchy–Schwarz finishes. Distinct output vertices and private row/column vertices are not needed for the upper bound. | **VERIFIED** |

The finite constant 741/n (or 747/n) is correct: each closure certificate gives ≤ n^5 exactly. Nothing
else uses finite removal constants.

---

## 4. Literature extractions (8-point format)

### 4.1 Conlon–Gishboliner–Levanzov–Shapira, arXiv:1912.08834 (v2, 2022; JCTB 2023) [LIT, read from the PDF]

1. **Source.** Thm 1 (p. 2): f(n, e + ⌈26 log e/ log log e⌉, e) = o(n²); the constant can be 6+o(1).
   Def 2.2 (difference δ(U) = |U| − e(U)) and Def 2.3 (nice), p. 5. Lemma 2.4 (p. 5) and Lemma 2.6
   (p. 6). Lemma 3.1 (multiplication, ≈ p. 10) and Lemma 3.2 (the Solymosi–Solymosi (14,10) is nice,
   ≈ p. 10). Theorem 3 (removal, p. 3). Page numbers are approximate, from a text extraction of the arXiv
   PDF.
2. **Hypotheses.** F is nice with k = δ(F) ≥ 3. This means an independent A with |A| = k+1 such that every
   U satisfies (1) δ(U) ≥ |U∩A| − 1_{A⊆U}, and (2) δ(U) ≥ |U∩A| + 1 whenever |U∩A| ≤ k−1 and U ⊄ A.
   The host H has ≥ εn^k copies of F.
3. **Mechanism.** There is a dichotomy. If many embeddings agree on a set U with |U∩A| ≤ k−1, then r copies
   glued on U keep the difference ≤ k (a sunflower; Item 1 gives an arithmetic progression of sizes e′).
   Otherwise put a k-uniform (k+1)-clique on φ(A). These cliques are edge-disjoint, so removal gives
   Ω(n^{k+1}) cliques. Typical cliques are copies of F′: k+1 edge-disjoint copies of F glued along A, with
   δ = k+1 and e(F′) = (k+1)e(F), and F′ is again nice.
4. **Local correspondence.** Triangle splitting is the k = 3, **parametrized** analogue. Each level has 4
   free terminals (k+1 = 4), the other variables are fixed parameters, and tetrahedron removal is applied.
   The copies **share** the parameter cells, so the factor is about 2.6–3 per level instead of k+1. Circuit
   lifts (§12.369) is the unparametrized CGLS form: k+1 terminals, any k of which generate, with
   k-uniform removal.
5. **Available.** Ω(n^6) injective copies of the 64-cell diagram under ν = o(1) (V2–V3). The diagram
   **is nice**: A = {10,12,17,21,22,29,42} in Codex numbering. This was checked exactly for all U by
   submodular minimisation via max-flow (`niceness.py`, `out_niceness.txt`).
6. **Missing.** Nothing for applying Lemma 3.1, beyond the ν-hypothesis that injectivity already needs.
7. **Candidate lemma.** Under ν = o(1) and a dense triangle list, CGLS Lemma 3.1 with F = the 64-cell
   diagram gives one of two outcomes. Either (e′+6, e′)-configurations exist for e′ = q + i(64 − q) for
   all i ≤ r and some q ≤ 63, or Ω(n^7) copies of a nice (455,448) exist. This only improves approximate
   BES. It is dominated by the circuit-lift numbers, which reach 433 or 378 cells at δ = 7, and by CGLS's
   own F_7 with 2100 cells.
8. **Where.** triangle-splitting.md §5 and circuit-lifts.md §2, as a cross-reference for the
   colouring/separation step.

### 4.2 Janzer–Methuku–Milojević–Sudakov, arXiv:2311.12765 (Discrete Analysis 2025:5) [LIT, read from the HTML]

1. **Source.** Thm 1.3: f(n, e + ⌊log₂ e⌋ + 38, e) = O(n^{2−ε}). Def 2.1 (good set): every U ⊋ A has
   Δ(U) ≥ |A|+1. Def 2.2 (eligible): two disjoint good sets of size k−1; ≤ e/4 − k vertices of
   degree > 1; at most one degree-1 vertex per edge; δ(U) ≥ 2 for every U with |U| ≥ 2. Lemma 2.3: gluing
   two copies along A doubles e and adds 1 to δ. Lemma 2.4 base: K⁺_{s,t}. Lemma 2.6: either an
   (r,F)-sunflower or Ω(n^{k+m−1−mε}) copies of F′. Lemma 2.7 cleans a sunflower.
2. **Hypotheses.** Power-saving density n^{2−ε}. There is no removal lemma; supersaturation is by counting.
3. **Mechanism.** It is the Sárközy–Selkow doubling with a sunflower alternative. Losses compound as 2^j ε.
4. **Local correspondence.** It is the doubling analogue of one triangle-split level, which uses 4 copies
   and shares parameters.
5. **Available.** Nothing needed.
6. **Missing.** The 64-cell diagram is **not eligible**. It has 35 vertices of degree > 1 against the
   bound e/4 − k = 10. Every cell already has ≤ 1 degree-1 vertex, so deleting vertices cannot fix this
   without destroying most cells.
7. **Consequence.** The JMMS route is irrelevant to BES(7,4). Its relevance is only that it avoids
   regularity, which would give power-saving versions of the local counts. That interests p1157 only if a
   quantitative statement is ever needed.
8. **Where.** None for p1157 now.

### 4.3 Tao, A variant of the hypergraph removal lemma, arXiv:math/0503572 [LIT, read from the PDF]

1. **Source.** Corollary 1.14, p. 6: partite hypergraph removal. Theorem 1.13 is the σ-algebra version.
2. **Hypotheses.** Finite sets (V_j)_{j∈J}, a d-uniform H_d on J, and sets E_e ⊆ ∏_{j∈e} V_j. Suppose the
   number of copies is ≤ δ ∏|V_j|. Then one can delete o_{δ→0}(∏_{j∈e}|V_j|) from each E_e and kill
   every copy.
3. **Mechanism.** Hypergraph regularity together with counting.
4. **Local correspondence.** J is the 4 free variables of a level, d = 3, H = K_4^{(3)}, and E_e is
   projection membership plus cell predicates, defined separately for each parameter value. In circuit
   lifts it is used for d = k ≤ 6.
5–6. All hypotheses hold; nothing is missing. Constants are tower-type, so c(δ) is ineffective.
7. No new lemma.
8. Used in five-crosses §1, §6 and circuit-lifts §2.

### 4.4 Later work, 2023–2026 (checked statements only)

| Paper | What is proved | Relevance |
|---|---|---|
| Santos–Tyomkyn, arXiv:2508.09841, Thm 1.2 [LIT] | linear density > 4/5 + ε ⇒ (k+3,k) for every fixed k ≥ 4 | high-density only; uses bow-tie graphs, not recursion |
| Gishboliner–Solymosi, arXiv:2606.25931 (abstract) [LIT] | for r = 3: density ≥ 2(k−2)/(3(k−1)) + o(1) ⇒ k edges on ≤ k+3 vertices | high density (4/9 at k = 4); already known to the project (memory: 4/9 prior art) |
| Kong–Shangguan–Wang, arXiv:2611.05261 (abstract) [LIT] | f₃(n,9,6) ≥ n² exp(−O((log n)^{2/3})); also e = 9, 10, 11 | lower bounds; shows (e+3,e) avoidance near-quadratically, so no (e+3,e) is "cheap" |
| Shapira–Tyomkyn, arXiv:2301.07758 | reduces BES up to an additive constant to a graph conjecture | not read in detail |
| Glock et al. (k+2,k) for k = 5, 6, 7 (arXiv:2403.04474); even k (arXiv:2603.19345); Delcourt–Postle | limits for (k+2,k) | δ = 2 densities; not o(n²) |
| Kwan–Sah–Sawhney–Simkin, arXiv:2201.04554 [LIT, abstract only] | Steiner triple systems of arbitrarily high girth exist | used in §6.3; exact girth definition REQUIRES EXTERNAL VERIFICATION |

I found no 2023–2026 paper improving Sárközy–Selkow for explicit small e (searches recorded in
`agentB/`). The only small-e improvement I know of is Solymosi–Solymosi, f(n,14,10) = o(n²), which CGLS
cites as the only one before 2019. **Novelty of N2 and of circuit-lift numbers: REQUIRES EXTERNAL
VERIFICATION.**

### 4.5 Novelty comparison

* **Mechanism.** The paradigm is not new: removal-lemma multiplication (SS 2004, CGLS Lemma 3.1).
  Triangle splitting is a fixed-parameter variant. Circuit lifts is the CGLS variant with a different
  treatment of the sunflower case. It colours distinguished cells, separates copies by closure and cycle
  tests, and counts only distinct cells.
* **Numbers.** These are configurations of fixed deficiency with more cells than Sárközy–Selkow at that
  deficiency:

  | δ | SS: e ≤ 2^{δ−1} − 1 | 64-cell diagram, conditional on ν = o(1) | Agent B, unconditional (§5.3) | circuit lifts §12.369, unconditional |
  |---|---|---|---|---|
  | 4 | 7 | 9 | 9 | 9 |
  | 5 | 15 | 25 | 25 | 30 |
  | 6 | 31 | 64 | 62 | 106 (129 under ν = o(1)) |
  | 7 | 63 | — | — | 378 (433 under ν = o(1)) |

  CGLS's F_k (5k!/12 cells) is larger but only available through the dichotomy. Whether the dichotomy
  yields exactly these e at these δ was not settled.

---

## 5. Sub-configuration and deficiency search

### 5.1 Two elementary facts [PROOF]

(a) **Closures.** If W has δ(W) = d, then W ⊆ cl(S) for the d "local seeds" S of W. These are the vertices
that are seeds, or whose creating cell is not induced in W. Indeed e(W) equals the number of non-seed
vertices of W whose creating cell is induced, because creating cells are distinct. Conversely, each
closure step from S adds one vertex through one new cell, so δ(cl(S)) ≤ |S|. Hence max{e(W): δ(W) ≤ k} =
max_{|S|=k} e(cl(S)), and every prefix of a closure run gives a (j+k, j)-configuration for each j.

(b) **Images.** Take any homomorphic image of a diagram generated by k seeds with one new vertex per cell.
Process the cells in creation order. Each formal cell either duplicates an earlier image cell, adding no
vertex, or adds one image cell and at most one vertex. So **every image with e′ distinct cells contains a
(j+k, j)-configuration for every j ≤ e′**. Vertex collisions never hurt; only cell merges do.

### 5.2 Controlled collisions [DATA: `seven_four.py`, `fourset_certificates.py`, `out_seven_four.txt`]

* **Single identifications, all 815 pairs.** Each Latin quotient (with forced merges) was computed.
  - All 68 ν-pairs give a **linear (69,64), δ = 5, minimum 4-cell span 8, no (7,4)**. Hence the
    (7,4)-count N cannot replace ν in their certificates. The test was: is there a (7,4) W in the quotient
    with cl(W ∪ J) = everything? The answer is none.
  - Many n^5-pairs collapse further, e.g. 39 pairs to (30,25) and 36 to (34,29). 501 of the 815
    single identifications create a (7,4), all of them n^5-pairs.
* **Double identifications of ν-pairs (2278).** 15 give a (68,64) containing a (7,4), and 3 give a
  (53,48) containing a (7,4). Example: identifying (22,31) and (25,29) (my numbering) creates the (7,4)
  {(2,22,25), (2,33,19), (4,22,19), (4,26,25)}. All such events are o(n^6) under ν = o(1).
* **Group images** (all seeds generic). The images in a free group, in Z and in F_2 have 60/62, 56/62 and
  43/62 vertices/cells. The only cell merges in every group are (40,5,41)~(63,5,65) and
  (4,42,41)~(4,66,65) in Codex numbering.

### 5.3 Unconditional corollary via cell merges [PROOF + DATA: `cell_merges.py`, `sub_merges.py`, `unconditional_check.py`]

Take any pair of distinct cells c ≠ c′ of the level-k diagram D_k (k = 4, 5, 6 generators). Identify all
three coordinates and take the Latin quotient. Its closure rank is ≤ k−1, re-verified by naive closure,
**except** for the two group merges above in D_6. Such homomorphisms number ≤ n^{k−1} in **any** host. The
proof is that the homomorphism factors through the quotient, because the host is Latin, and the quotient
is determined by k−1 values. By V2, which needs no ν, and fact 5.1(b), any partial Latin square with
εn² cells has c n^k − O(n^{k−1}) homomorphisms of D_k whose images have ≥ 9, 25 and 62 distinct cells
respectively. The standard reduction handles general 3-graphs: a pair of codegree ≥ e gives (e+2,e);
otherwise take a linear subgraph of ≥ εn²/(3e) edges, then a 2/9 tripartite subgraph. Hence

> **Corollary (unconditional).** f(n, e+4, e), f(n, e+5, e) and f(n, e+6, e) are o(n²) for e ≤ 9, e ≤ 25 and e ≤ 62 respectively.

It depends on the removal lemma and on the finite certificates. Circuit lifts reaches 9 / 30 / 106 by a
different lift, so this result is **corroborating, not leading**. The two exceptional merges are forced in
every group, so with this diagram e = 63, 64 at δ = 6 need ν = o(1) or a separate argument for ν ≥ c.

---

## 6. Can recursion reduce deficiency? Obstructions and candidate lemmas

### 6.1 Random-host obstruction (rigorous) [PROOF]

> **Proposition O.** Let F be a fixed tripartite linear configuration with δ(F) = v − e < k. Then there exist partial Latin squares E_n with |E_n| ≥ c n², ν(E_n) = O(1/n), Ω(n³) genuine triangles, and O(n^{δ(F)}) = o(n^k) injective labelled copies of F.

*Proof.* Include each triple of X×Y×Z independently with probability p = c/n, with c ≤ 1/48, then delete
every triple sharing a pair with another triple. The expected number deleted is ≤ 6c²n². Expected copies of
F are ≤ n^v p^e = c^e n^{δ(F)}. For E[N_E], every Latin quotient of the octahedron has v − e ≤ 4, by
exhaustive enumeration of all 3375 part-respecting partitions (`octa_quotients.py`), so E[N_E] = O(n^4).
Markov's inequality with factor 8 on these three quantities, together with concentration of the triple
count, gives a host with all properties at once. Triangles come from the Ruzsa–Szemerédi count. ∎

**Consequence.** Any argument using only density, ν = o(1) and a dense list, such as triangle splitting,
circuit lifts or any removal recursion, produces counts Ω(n^k) only for configurations with δ ≥ k. A
(67,64) at count ω(n³), or any deficiency reduction that keeps the counting exponent, is impossible. The
random host has N ≍ n³: it has many (7,4)s. So **the hypothesis that must enter is N-scarcity itself**.
This is the host-level counterpart of the Codex tree obstruction (§12.370), which handles only formal
closure identifications. Its §5 exception, "a forced coincidence on a large family", is precisely what
Proposition O shows cannot happen at full exponent for injective copies.

### 6.2 What remains possible

* **Exponent drop by one.** Proposition O does not exclude Ω(n^5) copies of a (69,64) collision image
  (δ = 5). A random host has about n^5 of them. No mechanism to force collisions at rate 1/n is known.
  **UNRESOLVED; I do not recommend investing in it.**
* **Gluing along the 41 distinguished triangles.** Without extra identifications,
  δ(F ∪_R K) = δ(F) + δ(K) − δ(R). With R a triangle (δ = 3), a reduction needs a rooted K ⊋ R with
  δ(K) ≤ 2, i.e. an (e+2,e)-configuration. High-girth Steiner systems (KSSS) contain none, and they give
  dense tripartite subhosts. **Rigorous obstruction (modulo the KSSS girth definition): the triangle
  interface cannot lower deficiency in general.** The interface is still useful for imposing properties of
  the list, such as absent outer pairs or marks, on all leaves at once.
* **Repeating the recursion.** Each split adds exactly +1 to δ and to the exponent. This is Codex
  tree-obstruction §1.1 and agrees with Proposition O. Repetition is possible without loss of exponent
  (circuit lifts) but never lowers δ.

### 6.3 Candidate lemmas offered

* **L-B1 (proved here).** The unconditional (e+k,e) corollary of §5.3.
* **L-B2 (proved here).** Proposition O.
* **L-B3 (CGLS transfer).** The 64-cell diagram is nice, so CGLS Lemma 3.1 applies to it under ν = o(1)
  (§4.1.7). This is of approximate-BES interest only.

---

## 7. Recommendations for the p1157 Codex session (ranked)

1. **Treat triangle-splitting as audited.** Record the improved constants 747 / 26 / 42 and the six n^5
   certificates. State explicitly that ν = o(1) is **necessary**: 62 pairs coincide identically in F_2^m.
   This takes minutes and has no duplication risk.
2. **Stop deficiency-reduction attempts that only use ν, density and lists** (Proposition O). Every
   BES(7,4) route must use N-scarcity in a step that fails in random hosts. Collision images of single
   ν-pairs contain no (7,4), so even forced collisions would not suffice without a second identification.
   This removes a bottleneck by elimination.
3. **Before any outside use of the circuit-lift or §5.3 numbers,** do two things. First, run an
   independent re-implementation of the circuit-lift certificate; Agent B did not re-run
   check_codex_circuit_lifts.py. Second, do a literature check of small-e explicit bounds after
   Sárközy–Selkow. These results are approximate-BES side results, not progress on (7,4).
4. (Optional) The cell-merge viewpoint of §5.1(b) gives a uniform way to state circuit lifts: images with
   distinct cells suffice. Codex already uses it.
5. Do not pursue JMMS eligibility (it fails structurally) or gluing along triangles (§6.2).

Files: `literature/round2/agentB/{diagram,verify_collisions,group_collisions,crosscheck,deficiency,niceness,fourset_certificates,seven_four,cell_merges,sub_merges,sublevels,unconditional_check,octa_quotients}.py`
with outputs `out_*.txt`. Runtime: verify_collisions about 10 min, deficiency (k ≤ 5) about 2.5 min, the
rest under 1 min each.
