# Independent audit and frontier challenge (Agent E, round 2, 2026-12-29)

Scope: challenge the whole programme (p1157 = BES(7,4) in dense partial Latin squares (PLS);
Ramsey = supersaturation in coloured Steiner triple systems), frontier literature, six
obstruction investigations, and an audit of the Ramsey draft `ramsey/paper.tex`.
Tags: [PROOF] [LIT] [DATA] [INSTINCT] [OPEN]. Verdicts: VERIFIED / VERIFIED SUBJECT TO A NAMED
LEMMA / GAP / INCORRECT / UNRESOLVED / REQUIRES EXTERNAL VERIFICATION. "No counterexample found"
never counts as VERIFIED.

Supporting files (all in `agentE/`):
- `frontier-search-raw.md`: a 28-row literature table, with Gowers–Long read in full (v1–v3).
- `ramsey-paper-audit.md`: a 26-row step table for Theorem 7.1.
- Scripts: `k4_goodman.py`, `check_components.py`, `adversarial*.py`, `ambient.py`, `table_check.py`.

**Latest entries checked:** attack-log through **§12.369** (circuit lifts) and ramsey/progress.md
through **item 609**. §§12.368–369 appeared during this round. They are listed in §5 and were not audited.

---

## 1. Summary of the most important challenges

1. **The metric route can only ever give ω(n²). Do not expect it to give Ω(n³).** [PROOF + LIT]
   - Any cn² subset of a group table has ≥ c⁸n⁵ octahedra, by Cauchy–Schwarz: the fourth label of a group rectangle is determined by the other three.
   - So "ν_E ≥ c ⇒ ω(n²) four-sets" contains the dense-subset-of-a-group-table case.
   - For nonabelian groups the best known count is Solymosi's μn²e^{ν√log n} (arXiv 1309.0133, Thm 6). Ω(n³) there is an **open problem**; Solymosi suggests it may be true.
   - Any argument producing Ω(n³) from ν_E ≥ c alone would settle Solymosi's question. Treat such a claim as a red flag.
   - The local statements (rounded directions, ordinary scarcity §1) claim only ω(n²), with no rate. That is consistent.

2. **No prior statement of the octahedron ⇒ configurations implication was found.** [LIT, VERIFIED negative]
   - Gowers–Long (arXiv 1904.08732, v1–v3, read in full) never mention Brown–Erdős–Sós, (6,3)/(7,4), Steiner systems or configuration counts.
   - Their closing remarks (v3 p. 55) ask only for a BGT-type structure theory.
   - So "positive ordinary octahedron density ⇒ ω(n²) (k+3,k)-configurations for all k, monochromatic" was neither stated nor posed as open there. No other source was found either.
   - For group tables alone, ω(n²) is known for the rectangle type (Solymosi). I found no **counting** version for every k in print; Nenadov–Sudakov–Tyomkyn and Long prove existence only.
   - Finding no prior hits does not establish originality.

3. **Citation hygiene for Gowers–Long.** [LIT, VERIFIED]
   - The metric theorem is Thm 1.2 in v1, Thm 1.4 in v2 and **Thm 1.9 in v3/GAFA**. "Octahedra" are called "cuboctahedra" in v1–v2.
   - The metric group is the free group on X⊔Y⊔Z, with distance (van Kampen area)/b built from the relators of A, and value ∞ allowed (v3 pp. 11–12; Prop. 6.1 pp. 52–53). The images are 1-separated.
   - Theorem 1.9 is equivalent to v3 Thm 5.8: A contains no disc of area < b with boundary length 2.
   - Local consequence: [ordinary scarcity §2](../../ordinary-scarcity.md) ("bounded relations") is essentially the contrapositive of GL Thm 5.8 plus the local metric theorem. It should credit Thm 5.8 explicitly.
   - Tolerance 10⁻¹⁵ ⇔ b = 10¹⁵ (density ε^{b^{25b}}): qualitatively fine.
   - Local files must cite v3 numbering.

4. **The octahedron-poor branch contains structured hosts with many (7,4)s.** [PROOF, §3(1)]
   - Tensor products Q⊗P of PLS have exactly multiplicative ν, all-cross counts, K₃ and K₊.
   - Example: Q = Z_r table, P = a dense PLS with ν_P → 0. Then E = Q⊗P has
     - ν_E → 0,
     - all centred shadow energy at rank ≤ n/r (intermediate),
     - N_E ≥ c n² r (7,4)s that come from the **quotient group structure**.
   - So in the remaining case (ν = o(1), N small) the top-scale metric theory sees nothing. A full proof must include a **multi-scale (quotient/fibre) mechanism** or a quasirandom counting lemma.
   - Conversely, products cannot create all-cross scarcity, nor separate centre signs, unless a factor already does.

5. **Ramsey draft, Theorem 7.1** (two-coloured STS, k ≥ 4). [PROOF-AUDIT]
   - No invalid inference was found on the Thm 7.1 route. Constants check: N ≥ n³/(192k⁴).
   - Novelty boundary: **k = 4 is elementary** (§4; I re-derived it myself). k = 5 sits exactly on the threshold that Lemma `strict` resolves, and for 5 ≤ k ≤ 8 the forest machinery is vacuous.
   - The genuinely new content, if correct, is Lemma `strict`.
   - Shapira–Tyomkyn's remarks on r = 3 must be re-read in the PDF before any priority claim.

6. **Signed rectangles (Ramsey item 609).** [PROOF, §3(4)]
   - A family of rectangles that must all be negative is realisable iff for each row pair the forced column-pair graph is bipartite, with bipartitions satisfying a cocycle condition.
   - Hence its density per row pair is ≤ 1/2.
   - Bounded odd dependencies alone cannot give a contradiction unless the forced family has **density > 1/2 on a positive fraction of row pairs**, or is far from bipartite. That is the quantity to compute.

---

## 2. Frontier table (new or re-checked items; full table in `agentE/frontier-search-raw.md`)

| Source | Date / version | Exact result | Relevance | Overlap / novelty boundary |
|---|---|---|---|---|
| Gowers–Long, arXiv 1904.08732 (GAFA 30 (2020) 1583–1647) | v3 25 Feb 2021 | Thm 1.9 (p. 9): ≥ εn⁵ octahedra (Def. 1.7, ordered, degeneracies allowed) ⇒ for every integer b there are A ⊂ E with \|A\| ≥ ε^{b^{25b}}n², a bi-invariant metric group G and maps φ, ψ, ω, 1-separated, with d(φ(x)ψ(y), ω(z)) ≤ 1/b on A. Thm 1.11: quadrangle-closed B, α = ε^{2^{453}} (via Thm 5.6). Thm 5.8: no small discs. | Main external input of the metric route | VERIFIED statement. No mention of BES or configurations. Local "bounded relations" ≈ Thm 5.8 contrapositive. |
| Solymosi, arXiv 1309.0133 (CPC 2015) | 2013/2015 | Thm 1: (7,4) in dense group-table subsets. Thm 6: ≥ μn²e^{ν√log n} rectangle-type configurations (Pyber). Ω(n³) for nonabelian groups suggested, open. | Upper limit on what ν ≥ c can give with present knowledge | The local claim generalizes the rectangle case to all PLS with ν ≥ c and to all k (counts), qualitatively. |
| Solymosi–Wong, arXiv 1901.09871 | 2019 | Thm 2: abelian groups ≥ μ₁n³ | Abelian baseline | Consistent with ramsey/metric.tex |
| Martin-Pizarro–Palacín–Wolf, arXiv 2210.14039 v3 | 2022–24 | Cor. 5.5: ε\|G\|³ nonabelian squares in dense almost-stable subsets of G×G | Gives Ω(n³) rectangle-type (7,4) in dense *stable* subsets of group tables (via y ↦ y⁻¹, DERIVED by the frontier agent) | Unstable (half-graph-like) pieces are exactly where cubic counts are open. The integer threshold host in §3(3) is the canonical unstable example. |
| Schildkraut, arXiv 2512.15125 | Dec 2025 | Pyber-type large abelian subgroup for approximate groups (UNVERIFIED abstract) | Could quantify the "growing abelian subgroup" step (local discretization §5) inside BGT nilprogressions | Possible rate improvement only. |
| Sabatini, arXiv 2611.14464 | Nov 2026 | Class-2 subgroups beat Pyber-based bounds (UNVERIFIED) | Same | Same |
| Taranenko, arXiv 2511.17082 | Nov 2025 | Quadrangle condition / cuboctahedra in Latin hypercubes, 100% regime (UNVERIFIED) | Terminology only | None |
| Jaber–Liu–Lovett–Ostuni–Sawhney, arXiv 2504.07006 | Apr 2025 | Quasipolynomial corners bounds (UNVERIFIED) | Abelian-only quantitative removal | Relevant to Agent D (quantitative removal), not to nonabelian hosts |
| Gyárfás–Sárközy–Wagner, Discrete Math 349 (2026) | 2026 | Proper colourings with rainbow C₄ ↔ PLS without rectangle-type (7,4) (UNVERIFIED) | Equivalent reformulation | No new bound |
| Camelo–Wang–Zhao, arXiv 2612.44353 | Dec 2026 | (k+2,k) for even k (UNVERIFIED) | (k+2,k) line only | No (k+3,k) content |
| Revisions | checked 29 Dec 2026 | 2606.25931, 2508.09841 and 2612.20709 have one version each; 2611.05261 has v2 (8 Nov 2026); Wu–Peng Zenodo is at v3.0.0 (11 Dec 2026), unrefereed | Attribution | Unchanged boundaries |
| BES/STS Ramsey 2025–26 | n/a | **No new (k+3,k) Ramsey or supersaturation paper after Shapira–Tyomkyn was found.** None of GL's 17 indexed citing works concern BES. | Novelty | Search evidence only |

Metric approximate groups (Hrushovski, Rodríguez Fanlo, Carolino, Conant–Pillay–Terry):
- No 2025–26 result that changes the local route was identified.
- BGT 1110.5008 Thm 2.10 (local groups) remains the operative input. Its hypotheses are checked by Agent A, not here.

---

## 3. Obstruction investigations

### (1) Vanishing ordinary octahedron density with intermediate-rank shadow energy

**Construction.** Let Q (order r) and P (order m) be PLS and set n = rm. Define E = Q⊗P: the cell ((x₁,x₂),(y₁,y₂)) has label (z₁,z₂) iff (x₁,y₁,z₁) ∈ Q and (x₂,y₂,z₂) ∈ P. Then E is a PLS of density d_Q·d_P.

**Lemma 1** [PROOF]. Every statistic defined by a conjunction of coordinatewise occupancy and label-equality predicates is exactly multiplicative, including its normalization. Consequences:
- Ordered octahedron counts multiply: N^oct_E = N^oct_Q·N^oct_P, so ν_E = ν_Qν_P.
- The two-cell all-cross count of [two ends §5](../../two-end-bands.md) multiplies, normalized by n^{2h}.
- K₃^Y and K₊ multiply. K₋ = K₃ − K₊ does not.
- Each shadow is a Kronecker product, e.g. F_E = F_Q⊗F_P, so its singular values are the products σ_i(F_Q)σ_j(F_P).

**Example** [PROOF, given a factor P with the stated properties].
- Take Q = the full Z_r table and P a dense PLS with ν_P → 0. Such P exist: [distinguished node §4](../../distinguished-node.md) gives density ≥ 1/9 with N^oct = O(m⁴). It is quasirandom with high probability [INSTINCT, standard; not checked].
- Then ν_E = ν_P → 0.
- F_E − d_E J = J_r⊗(F_P − d_P J): **all** centred energy lies at rank ≤ m = n/r. If P's centred shadow has no bounded-rank energy, every fixed head carries o(1) energy. This is an escaping, intermediate rank whenever r → ∞ and r = o(n).
- E contains ≥ c r³·|P| = c n² r (7,4)s (rectangles with a repeated diagonal label): Z_r rectangles × a fixed P-cell give 4 distinct cells on 7 vertices. So N_E = ω(n²).
- Taking Q = a q-dense row subset of Z_r keeps ν_Q ≥ q⁸ and lets the density be tuned. The half regime itself needs a factor P of density ≥ 1/2 with ν_P → 0 (e.g. a random Latin square) [INSTINCT, unproved].

**Verdict.**
- The spectral half of the scenario (ν = o(1), significant energy at an escaping intermediate rank in all three shadows, comparable ranks so that r_M = O(r_{M'}r_{M''}) holds) is **realised**.
- The full obstruction to [two ends (8)](../../two-end-bands.md) also needs scarcity of the all-cross pattern. By Lemma 1, products **cannot create** that scarcity: the normalized count is a product, so a factor would already have to be scarce. Construction attempt failed for that reason. **[OPEN]**
- Consequences:
  - Spectral conditions alone never contradict ν = o(1).
  - In the remaining BES case, (7,4)s can come entirely from quotient structure that the top-scale chart cannot see.
  - Recommendation: a "coarse/quotient octahedron" recursion (see §6).

### (2) A partially defined operation satisfying the local metric hypotheses but defeating arbitrary-length rounding

Hypotheses as in [rounded directions (1)](../../rounded-directions.md). Candidate ambient groups tried conceptually:
- U(d) or T^d with d → ∞;
- long cyclic groups with a scaled circle metric;
- large finite subgroups with the discrete metric;
- free groups with the GL area metric.

Verdict: **construction attempt failed**, because the length-independence rests on two ambient-free facts that I re-derived.
- (a) **Bounded packing** [PROOF, VERIFIED by me]. If u, v lie in a 1/4-ball and r ≠ r′ in the 1-separated R, then by bi-invariance d(ur, vr′) ≥ d(r,r′) − d(u,v) ≥ 1/2. So a ρ/2-separated subset of B^j in a 1/4-ball, multiplied by R, gives \|subset\|·\|R\| points of B^{j+1}. These must lie in distinct balls of the O_δ(n) cover by (2). Hence \|subset\| = O_δ(1).
  - This kills every high-dimensional or large-cyclic candidate: in U(d) a 1/4-ball has exp(cd²) ρ-separated points, but B^j never uses them.
  - Large finite subgroups with the discrete metric are exact group tables, where rounding is trivial.
- (b) **Ramsey restoration** [VERIFIED SUBJECT TO A NAMED LEMMA]. In requirement 2 of §3 there, for fixed outside data, the values H_j(I)H_j(J)⁻¹ stay within ~5ρ ≪ 1/4 of one point after one more rounding, so they lie in one 1/4-ball. By (a) the palette is bounded, and product Ramsey restores diameter ρ.
  - The named lemma: the colouring must use a canonical ball centre depending only on the outside data. I believe this holds but did not see it written explicitly.

Residual risk, not addressed by me (Agent A's remit):
- In the stable case, the local-group axioms for classes modulo the kernel K, and the doubling hypothesis of BGT Thm 2.10.
- BGT Lemma B.12 (quotient domain W with HW = WH = W).
- These are REQUIRES EXTERNAL VERIFICATION against 1110.5008.

### (3) Two centre signs behaving differently while the unsigned count stays uniformly positive

Facts used: K₊ + K₋ = K₃^Y ([centre split](../../centre-split.md)); (4) of ordinary scarcity gives K₃(b,s) ≥ c on almost all pairs.
- **Products** [PROOF]: K₊^E = K₊^QK₊^P and K₋^E = K₊^QK₋^P + K₋^QK₃^P. So K₋^E → 0 forces K₋ → 0 in both factors. Products cannot separate the signs unless a factor does.
- **Threshold host** [PROOF, exact integrals]. Cells (x, y, x+y) with x+y < n: a density-1/2 subset of the integer addition table, with half-graph shadows G = [x ≤ z], H = [y ≤ z].
  - At (b,s), with u = max(b,s)/n and v = (b+s)/n, both crosses reduce to the same condition t ≤ p+b+s.
  - Hence K₋(b,s) = (1−2u)²/2 for u < 1/2, and K₊(b,s) ≥ (min(b,s)/n)·(1−u) > 0. Both signs are positive.
  - This host has N = Θ(n³), so it is only calibration.
- The identities (9)–(10) of centre split are consistent with K₊ → 0, K₋ ≥ c (they need (1−e_Y)/128 ≤ Q_*/4 + 4K₋).

Verdict: **[OPEN]**. No genuine host with a vanishing centre sign is known at any N. Two necessary features of any separating host follow:
- it cannot be a product;
- it must be "irreducible".

Separating models exist only as synthetic pseudo-distributions (cf. round-1 R2 ±3/5 law).

### (4) Negative rectangles avoiding all bounded odd dependencies (cf. Ramsey item 609)

Setting: a sign matrix R on B×S and a family 𝓕 of rectangles {b,b′}×{s,s′} required to satisfy R_{bs}R_{b′s}R_{bs′}R_{b′s′} = −1.

**Lemma 2** [PROOF].
- (i) For fixed (b,b′), set x_s = R_{bs}R_{b′s}. A rectangle is negative iff x_s ≠ x_{s′}. So the column-pair graph Γ_{bb′}(𝓕) must be a subgraph of the cut graph of x. Hence it is bipartite, with density ≤ 1/2 + o(1) of column pairs.
- (ii) Across row pairs, x^{bb′}x^{b′b″} = x^{bb″} (cocycle).
- (iii) 𝓕 is realisable iff no odd subfamily sums to 0 in the F₂ edge space. Short odd dependencies are exactly:
  - odd cycles in some Γ_{bb′} (e.g. three rectangles on {b,b′}×{s,s′,s″});
  - triangles of row pairs on one column pair.
- (iv) [PROOF sketch, regularity] Within a single row pair: if Γ_{bb′} has no odd cycle of length ≤ L(ε), it is ε-close to bipartite.
  - Proof: the reduced graph of an ε-regular partition has ≤ M(ε) vertices. If it is not bipartite it has an odd cycle of length ≤ M(ε), and the counting lemma lifts it.
  - The cross-row analogue (closeness to a coboundary for partial 2-cochains on the rectangle complex) is [INSTINCT]. It is a coboundary-expansion statement for a *partially prescribed* cochain.

Verdict: **[PROOF of the obstruction to the method]**.
- A dense weighted family avoiding all bounded odd dependencies exists trivially: take all negative rectangles of a random R, density 1/2.
- By (iv), such families are approximately realisable.
- So the parity route of item 609 can only succeed by showing that the host forces 𝓕 to have **density > 1/2 + c on a positive fraction of row pairs**, or a non-bipartite structure at linear scale. This is the concrete quantity the Ramsey session should estimate.
- It also explains item 609's finding ("setting every allowed variable to one works"): a relaxation without the common R has no cut constraint.

### (5) Spectral and angle constraints realised by a synthetic model without a genuine host

Verdict: **construction succeeds for decoupled models, which is why such constraints cannot close the argument on their own** [PROOF by reference, plus a reason].
- The necessary conditions derived under a vanishing centre sign are statements about the host's own shadows and matchings. Examples: return responses, strip products, tip patterns, [paired probe kernel](../../paired-probe-kernel.md).
- A model that specifies shadow matrices and matchings independently satisfies each family. Examples:
  - round-1 P2: table and D decouple;
  - paired probe kernel: "three class transpositions ... do not model an entire Latin host";
  - [spread-label model](../../spread-label-model.md): a genuine thinned S₃^d group table passing all label-scale tests, but with Ω(n³) four-edge witnesses.
- A genuine host satisfying all constraints with N = O(n²) would be a BES counterexample, so none can be built from known objects.
- Constraint families derived at N = o(n³) need not hold in hosts with N = Θ(n³). So known cubic hosts cannot test their joint consistency.

**[OPEN]**: find a minimal subset of the derived necessary conditions that is jointly contradictory. No candidate was identified.

### (6) A simpler route to the unconditional strict half-density gap from existing constructions

Verdict: **no**.
- Known (7,4)-free constructions are Behrend/Ruzsa–Szemerédi-type with n^{2−o(1)} cells. Nothing near density 1/2 exists, so no construction pins down the extremal structure.
- Wu–Peng's extremal tripartite object (cross density 1/2) is the extremum of the **relaxation** (shadow cap), not a limit of (7,4)-free systems. It cannot be, by BES-type heuristics.
- Mechanisms available in the literature for strictly beating a relaxation threshold:
  - (a) stability + local improvement, which is the current local half-regime work;
  - (b) flag-algebra / finite-partition SDPs on the **dense shadow** (three-edge-coloured graph with a triangle structure), not on the sparse linear 3-graph [INSTINCT; standard flag algebras do not apply to sparse linear 3-graphs directly].
- The finite Wu–Peng values F(N)/N² = .667, .75, .64, .61, .61, .656 (N = 3..8) exceed 1/2. Any finite-search route needs explicit error terms.
- Recommendation: a cheap feasibility test of (b) on 6–7-vertex shadow flags, if Agent D's optimization tools allow it.

---

## 4. Ramsey-paper audit (Theorem 7.1 route; details in `agentE/ramsey-paper-audit.md`)

**Statement (two.tex, eq. fixedcount).**
- k ≥ 4, n ≥ 96k⁵, uncovered ordered-pair fraction η ≤ 1/(144k) (a complete STS has η = 1/n).
- Then N ≥ n³/(192k⁴) monochromatic unordered sets of k distinct triples on ≤ k+3 points, not necessarily connected.

**How the colouring is used.** Only through Goodman's count after completion: the monochromatic ordered-triangle density is ≥ 3D′/2 − 1/2 − 3η, with D′ ≥ 1/2. The rest is the one-colour Lemma `strict` (mean joins per angle ≤ 2 − 1/(3k) without k-configurations). Single-class density is never used, which settles the Wu–Peng concern.

**Step verdicts.**

| Steps | Verdict |
|---|---|
| Angle identity, glue, tight, triangles, projectionfan, fan, birth (E = Q − D − 3Z), leafcost (all 64 patterns exhaustive), closures, forest (F₂ rank), deficit, cover | VERIFIED |
| Lemma `jump`: should state that the three-triple step fires only when no block of S has two points in the current family | VERIFIED, terse |
| fill, Thm `clusters`, Lemma `strict` | VERIFIED SUBJECT TO the steps above (hand verification only; finite tests cannot reach `strict`) |
| Goodman with completion; final algebra (1/(24k) − 3η)n³ ≤ k⁴n² + 2k³N | VERIFIED |
| Thm 1.3, branch r ≥ t+2 (uses Gishboliner–Solymosi Lemma 2.1, unrefereed) | REQUIRES EXTERNAL VERIFICATION |
| bias.tex (Theorem growing, case 2); Theorems 1.1, 1.2 | UNRESOLVED (not audited) |

**My own independent check of k = 4** [PROOF].
- In a 2-coloured complete STS(n), let A = monochromatic angles and L = monochromatic loose triangles, and let T = n(n−1)(n−3)/6 be the number of loose triangles.
- Each angle has 4 closures. A monochromatic triangle contains 3 monochromatic angles, a 2+1 triangle exactly one. So 4A = 2L + T, i.e. 3L = 6A − n(n−1)(n−3)/4.
- Two monochromatic closures of one monochromatic angle give 4 triples on ≤ 7 points. So without monochromatic (7,4): 3L ≤ A, i.e. A ≤ n(n−1)(n−3)/20.
- But convexity at each point gives A ≥ n(n−1)(n−5)/16. Contradiction for large n.
- Excess closures ≥ 5A − 3T/2 ≥ n(n−1)(n−13)/16 give Ω(n³) configurations; the subagent's constant is n(n−1)(n−13)/288.

**Novelty boundary.**
- k = 4 is a few lines and may be folklore; do not headline it.
- Lemma `strict` (k ≥ 5, threshold exactly 2) is the new content, if correct.
- Shapira–Tyomkyn cover two colours only for r ≥ 4 (abstract VERIFIED). Their r = 3 remarks were not read in the PDF: REQUIRES EXTERNAL VERIFICATION before priority claims.
- Gishboliner–Solymosi, Santos–Tyomkyn, Füredi–Ruszinkó, Wu–Peng and half-cap neither imply nor are used by Thm 7.1.

---

## 5. Claims resting on unverified external inputs

| Local claim | External input | Status |
|---|---|---|
| ordinary scarcity §1–2, metric roadmap step 1 | GL Thm 1.9 / Thm 5.8 (v3) | Statement VERIFIED (refereed, GAFA). Numbering must be v3. |
| metric roadmap stable step; bounded kernel | BGT Thm 2.10, Def. 2.6, 2.9, Lemma B.12 (arXiv 1110.5008) | REQUIRES EXTERNAL VERIFICATION of hypotheses in the local-class setting (Agent A) |
| rounded directions §4, signed boards, diagonal boards | Density Hales–Jewett (Polymath, arXiv 0910.3926, Thm 1.4) | Refereed; application VERIFIED SUBJECT TO correct fixed alphabet and parameter order (as stated) |
| local discretization §5 | Sylow / Pyber-type abelian subgroup | Elementary; not re-checked here |
| half-cap, the entire half regime premise | Wu–Peng Lemma 1 / Prop. 1 (Zenodo v3.0.0) | Unrefereed. Hand-checked locally in round 1 (`ramsey/wp-audit.md`). |
| Ramsey Thm 1.3 (r ≥ t+2) | Gishboliner–Solymosi Lemma 2.1 (arXiv 2606.25931) | Unrefereed; REQUIRES EXTERNAL VERIFICATION |
| five crosses, circuit lifts (§§12.363, 12.369) | Partite hypergraph removal | Standard (refereed); applications not audited |
| triangle splitting (§§12.367–368) | none external; finite certificate (815 collision pairs) | UNRESOLVED: needs independent audit of the certificate |
| ramsey/metric.tex | Croot–Sisask sampling | Audited at sketch level in round 1 |

---

## 6. Recommendations

**For the p1157 session** (ranked):
1. **Quotient/coarse octahedra recursion.** The product hosts of §3(1) show that the ν = o(1) branch includes hosts whose (7,4)s live in a quotient.
   - Define, for partitions of X, Y, Z into classes, the class-octahedron density.
   - Test whether the metric argument runs on a "class chart" (classes as labels; many cells per class pair).
   - This is the natural configuration recursion and is complementary to Agent C's 64-cell work.
2. **Calibrate expectations.** Do not attempt Ω(n³) via the metric route: it would solve Solymosi's nonabelian question. Keep ω(n²) claims qualitative.
3. **Fix citations.**
   - Use GL v3 numbering (Def. 1.7, Thm 1.9, Thm 5.8).
   - Credit Thm 5.8 for "bounded relations".
   - Note the free-group/van Kampen nature of the metric (∞ allowed). Check that every local step tolerates infinite distances; I saw none that fails.
4. **Audit the finite certificates** of §§12.367–369 (triangle splitting: 815 pairs, totals 738/3/31/43; circuit lifts) before building on them.
5. Optional literature lever: Schildkraut 2512.15125 / Sabatini 2611.14464 for a *rate* in the growing-abelian-subgroup step. Low priority.

**For the Ramsey session** (ranked):
1. **Item 609 parity route.** Estimate the density of forced negative rectangles **per row pair**. The threshold is 1/2 + c (Lemma 2). Below it, no bounded-parity contradiction exists, by Lemma 2(iv).
2. **Restructure the paper's presentation.**
   - Give k = 4 by the five-line Goodman argument of §4.
   - Present Lemma `strict` as the main new ingredient, with the k = 5 threshold explicitly 2.
   - State "3L − 2A ≤ −2 for sparse systems with an angle" (Corollary `deficit`) as a lemma.
   - Fix the wording of Lemma `jump`.
3. Before any priority claim, read Shapira–Tyomkyn's PDF remarks on r = 3 and GS Lemma 2.1. Audit bias.tex.
4. **Centre signs.** Any host separating K₊ from K₋ must be non-product (Lemma 1). Do not spend effort on block/product models for that purpose.

**Rigorous negative results contributed here** (for `negative-results.md`):
- **E1:** spectral escaping-rank conditions cannot contradict ν = o(1), shown by products.
- **E2:** products cannot create all-cross scarcity or separate the centre signs.
- **E3:** bounded odd dependencies cannot refute negative-rectangle families of per-row-pair density ≤ 1/2.
- **E4:** the metric route cannot give Ω(n³) without solving Solymosi's nonabelian problem. This is a calibration, not a proof of impossibility.
