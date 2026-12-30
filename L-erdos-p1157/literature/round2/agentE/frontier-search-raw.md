# Agent E — frontier literature search (raw), round 2

Date of search: 2026-12-29. Web only, read-only. Status labels:
- **VERIFIED** = statement read in the primary source text (for Gowers–Long: the arXiv v3 PDF text, extracted locally from arXiv 1904.08732v3; v1 and v2 PDFs also extracted for numbering).
- **UNVERIFIED** = from abstract page, search snippet, citation index or a summarising fetch only.
- **DERIVED (local)** = my own short argument linking a source to the p1157 objects; not in any source; needs checking.

Reference claim used for the "novelty boundary" column (call it **Claim P**):
"positive ordinary octahedron density in a dense partial Latin square implies omega(n^2)
(k+3,k)-configurations for every k, monochromatic under any finite colouring."

---

## 1. Gowers–Long, arXiv 1904.08732 (GAFA 30 (2020) 1583–1647, DOI 10.1007/s00039-020-00553-1)

Versions: v1 18 Apr 2019; v2 2 Apr 2020; v3 25 Feb 2021 (current; comment: substantial revision after referee). Page numbers below are printed page numbers of **v3** (PDF page = printed page; page 1 carries the arXiv stamp).

### 1(a) Motivation — VERIFIED (negative)
- Full-text keyword search of v1, v2 and v3 for "Brown", "Erd", "Solymosi", "Steiner", "Ruzsa–Szemerédi"/"(6,3)"/"(7,4)", "configuration" (in the BES sense): **no occurrences**. (The only "Ruzsa" hits are the Ruzsa triangle inequality and covering lemma in Appendix A, pp. 59–60; "configuration" occurs only for quadrangle/octahedron pictures.)
- Stated motivation (pp. 1–2): an analogue of the "99%/1% Freiman homomorphism" philosophy; the question, attributed via Breuillard to Hrushovski, whether a binary operation (injective in each variable) with c|X|^3 associative triples must come from group-like structure. §1.1 (p. 4) motivates via "when is a Latin square / quasigroup the multiplication table of a group" and the quadrangle condition (Def. 1.3, Prop. 1.4).
- Latin squares/quasigroups ARE central (§1.1, Defs. 1.5, 1.7, 1.10), but **never in connection with BES, Steiner triple systems, or counting sparse configurations.**

### 1(b) Any statement linking associative triples/octahedra to (7,4)-configurations — VERIFIED (negative)
- No theorem, conjecture, question or remark that a partial Latin square / quasigroup with many associative triples or octahedra contains (7,4)-configurations, nor that their theorem could be used toward BES.
- Concluding discussion (p. 55): asks for a Breuillard–Green–Tao-type description of rough approximate groups (no conjecture formulated; SO(3)-ball examples suggest bounded-rank Lie groups), and announces a forthcoming abelian analogue (a different structure replacing the octahedron; higher-genus tripartite surfaces). Nothing on configurations.

### 1(c) Exact statements — VERIFIED
Definitions (pp. 6–8):
- Def. 1.5: partial Latin square = (X,Y,Z,A,λ), A ⊂ X×Y, λ: A → Z injective in each variable separately. Lemma 1.6 (p. 7): equivalent to a linear tripartite 3-graph.
- **Def. 1.7 (octahedron, pp. 7–8)**: a pair of rectangles R1 = ((x1,y1),(x2,y1),(x1,y2),(x2,y2)) ∈ A^4 and R2 = ((x3,y3),(x4,y3),(x3,y4),(x4,y4)) ∈ A^4 with λ(x1,y1)=λ(x3,y3), λ(x2,y1)=λ(x4,y3), λ(x1,y2)=λ(x3,y4), λ(x2,y2)=λ(x4,y4). **Degeneracies are explicitly allowed.** Counted as ordered tuples; normalization: maximum is n^5 (attained iff a full Latin square satisfies the quadrangle condition, p. 8). Random labelling: about n^4 (p. 9).
- Lemma 1.8 (p. 8): ε n^3 associative triples ⇒ ≥ ε^4 n^5 octahedra.
- Metric group (p. 3): a group with a **bi-invariant** metric, value +∞ allowed.

**Theorem 1.2 (p. 3)** (triples version): X finite, ∘ partial, injective in each variable, E ⊂ X^2 its domain, ≥ ε|X|^3 associative triples (all subexpressions defined). Then for every positive integer b there exist δ(ε,b) ≥ ε^{b^{26b}}, A ⊂ E of density ≥ δ, a metric group G and maps φ,ψ,ω : X → G with φ(X), ψ(X), ω(X) 1-separated and d(φ(x)ψ(y), ω(z)) ≤ b^{-1} whenever (x,y) ∈ A and x∘y = z.

**Theorem 1.9 (p. 9)** (main theorem, octahedron version): |X|=|Y|=|Z|=n, E ⊂ X×Y, λ: E → Z a partial Latin square with ≥ ε n^5 octahedra. Then for every positive integer b there exist **A ⊂ E of density ≥ ε^{b^{25b}}**, a metric group G, maps φ: X→G, ψ: Y→G, ω: Z→G such that **φ(X), ψ(Y), ω(Z) are 1-separated** and **d(φ(x)ψ(y), ω(z)) ≤ b^{-1}** for every (x,y,z) with (x,y) ∈ A, λ(x,y)=z. (Thm 1.2 = Lemma 1.8 + Thm 1.9.)
- Density normalisation: relative to n^2 (proof gives "at least ε^{b^{25b}} n^2 faces", Thm 5.8 p. 51; Thm 1.11 proof p. 48).
- Which side / which maps: the product is φ(x)ψ(y) (row image on the left, column image on the right) compared with ω(z); one inequality only, only for cells of A.
- **What the metric group actually is (pp. 11–12, §6 pp. 52–53, Prop. 6.1)**: G = free group on X ⊔ Y ⊔ Z with d = b^{-1} × (van Kampen area), using **only the relations xyz^{-1} with (x,y) ∈ A, λ(x,y)=z** (infinite if no diagram exists). Then d(xy,z) ≤ b^{-1} is immediate (area-1 triangle), and "1-separated" means: **for any two distinct generators u ≠ v in X ∪ Y ∪ Z, no van Kampen diagram over A of area < b has boundary word uv^{-1}** (so separation holds across all three sets jointly, not only within each). So "tolerance 10^{-15}" ⇔ b = 10^{15} ⇔ A contains no disc of area < 10^{15} with boundary of length 2.
- **The real content is combinatorial — Theorem 5.8 (p. 51)**: an n×n×n linear tripartite simplicial complex with ≥ ε n^5 octahedra contains a subcomplex L with ≥ ε^{b^{25b}} n^2 faces containing **no copy of any disc with area < b and boundary of length 2**. Prop. 6.1 (p. 52) converts this into Thm 1.9. (Lemma 5.7, p. 49: dense L with bounded degree in the auxiliary graphs G(L,D) for all discs D with ≤ b faces and boundary length 2, bound ε^{-b^{20b}}.)
- Structural remark (DERIVED from proof text pp. 47–48, 51): the final passage is to **independent sets of rows, columns and labels** (edges of the 1-skeleton = vertices of the Latin square), i.e. the last step takes an induced sub-square on X'×Y' with labels in Z' of a previously thinned square. Earlier thinning steps (Thm 5.1/Lemma 5.7 sequence K_i) are not claimed to be induced.
- Thm 2.2 (p. 14): for 0<ε<10^{-3}, k ≥ 2, a subset B of density ≥ ε^{10} on which each 2r-cycle completion (2 ≤ r ≤ k) is ε^{-33k^3}-well-defined (bounded multiplicity, not uniqueness).

### 1(d) Theorem 1.11 (p. 10) — VERIFIED
- Def. 1.10 (p. 10): column/row/label quadrangle conditions = no configuration obtained from an octahedron by changing exactly one cell's column/row/label ("slit octahedron"); "quadrangle condition" = all three. For partial Latin squares the three are not equivalent.
- **Thm 1.11**: partial Latin square with ≥ ε n^5 octahedra ⇒ subset B ⊂ A of size ≥ α(ε) n^2 satisfying the (full, three-way) quadrangle condition. Explicit bound via Thm 5.6 (p. 47) and proof p. 48: α = ε^{2^{453}} (also stated in v2 Thm 1.6).
- Remarks (p. 10): Thm 1.11 is a special case of Thm 1.9; a partial Latin square with the quadrangle condition need **not** embed in a group table (SO(3) example; Green 1911.11866 proves the stronger non-embeddability on dense subsets). pp. 10–11 note the "pair of 6-cycles" generalisation needed for Thm 1.9.

### 1(e) Numbering changes across versions — VERIFIED
| object | v1 (2019) | v2 (2020) | v3 (2021, GAFA) |
|---|---|---|---|
| name of the pair-of-rectangles | "cuboctahedron" | "cuboctahedron" | "octahedron" |
| triples ⇒ metric approx | Thm 1.5 (different form) | Thm 1.1 | Thm 1.2 |
| octahedra ⇒ metric approx (main) | Thm 1.2 (different form: density ε^C subset ...) | Thm 1.4 | **Thm 1.9** |
| quadrangle-closed dense subset | — | Thm 1.5 / 1.6 (α = ε^{2^{453}}) | **Thm 1.11** (+ Thm 5.6) |
| no small 2-boundary discs | — | Thm 1.9 | Thm 4.4 = **Thm 5.8** |
| SO(3) non-embedding | Conjecture 1.6 | proved by Green | proved by Green |

**Warning for local files: "Gowers–Long Theorem 1.9" means the metric theorem only in v3/GAFA; in v2 "Theorem 1.9" is the no-small-discs statement (v3 Thm 5.8).**

---

## 2. Frontier table (2025–2026 and items needed for task 3)

| # | source | date / version | exact result (thm, page) | relevance (i) BES(7,4) dense PLS/STS; (ii) omega(n^2) vs Omega(n^3) counts; (iii) metric/approx-group structure | overlap / novelty boundary vs Claim P | status |
|---|---|---|---|---|---|---|
| 1 | Gowers–Long 1904.08732 | v3 25 Feb 2021 | Thms 1.2, 1.9, 1.11, 5.6, 5.8, Prop 6.1 (see §1) | (iii) core; (i),(ii) not addressed | No BES content; Claim P's use of GL is a new application, not prior art | VERIFIED |
| 2 | Solymosi, "The (7,4)-conjecture in finite groups", 1309.0133 (CPC 24 (2015)) | v1 31 Aug 2013 only | Thm 1: dense S ⊂ group table ⇒ (7,4)-config. Thm 5: dense H ⊂ G×G contains (α,β),(α,γ),(δ,γ),(δ,β) with αβ=δγ. Thm 6 (count): ≥ μ|A|n^2 such quadruples, A a large abelian subgroup; with Pyber, ≥ μ n^2 e^{ν√log n}. Remark: right order might be ξn^3 (open) | (i),(ii) directly: best general-group count for this (7,4) type is n^2·exp(c√log n) | Group special case of Claim P (k=4) is consistent with/implied by Solymosi's omega(n^2). Omega(n^3) in groups is Solymosi's open question | VERIFIED via ar5iv summary of full text (statement numbers from fetch) |
| 3 | Solymosi–Wong, 1901.09871 (DAM 2019) | v1 Jan 2019 | Thm 2 (Solymosi): abelian A, |S| ≥ cn^2 ⇒ ≥ μ1 n^3 (7,4)-configs. Thm 3: ≥ μ_t n^3 configs of specific (ν, ~4ν/3) types. Cor 4: general finite groups, existence only (via Pyber), "without the quantitative part" | (ii) abelian: Omega(n^3) known for (7,4); nonabelian: no n^3 count | Claim P's group case: abelian Omega(n^3) is known; nonabelian omega(n^2) known only for some types | UNVERIFIED (html summary) |
| 4 | Nenadov–Sudakov–Tyomkyn 1902.07614 (MPCPS) | v2 5 May 2019 | Thm 1.3: every k, dense S in any finite group table ⇒ ≤ min{k+3, 8√k} elements spanning k triples. Existence only; method: coset averaging + abelian subgroup (Erdős–Straus, ≥0.9 log|Γ|) + multidim. Szemerédi / density Hales–Jewett | (i) group case for all k; (ii) no counts | Counting version for all k in groups is NOT stated; naive counting through their proof gives only ~n^2·(bounded) unless parameters grow — see §3 | UNVERIFIED (summary) |
| 5 | Solymosi, "Roth type theorems in finite groups", 1201.3670 (EJC 2013) | v2 | Thm 2.1 (naive corners, step in a subgroup), Thm 2.2: (a,b),(a,c),(e,f) with ab=ec, ac=ef; **Conjecture 2.3**: four points (a,b),(a,c),(e,c),(e,f) with ab=ec, ac=ef | (i): Conj 2.3 is a *zig-zag* (7,4)-type (rows a,e; cols b,c,f; labels ab=ec, ac=ef: 7 vertices, 4 triples) in arbitrary dense group tables; status unknown (no resolution found) | Different (7,4)-type than 1309.0133's rectangle type | UNVERIFIED (summary) |
| 6 | Martin-Pizarro–Palacín–Wolf, "Stability, corners, and other 2-dimensional shapes", 2210.14039 (Canad. J. Math., DOI 10.4153/S0008414X25101971) | v3 12 Nov 2025 | Cor 5.5: finite G (any, nonabelian allowed), S ⊂ G×G, |S| ≥ δ|G|^2, and ≤ θ|G|^{2k} half-graphs of height k ⇒ #{(x,y,g): (x,y),(xg,y),(x,yg),(xg,yg) ∈ S} ≥ ε(k,δ)|G|^3 (non-explicit, ultraproducts). Cor 5.6 (bounded exponent): almost every g in a bounded-index subgroup | (ii) **conditional Omega(n^3)** for Solymosi's rectangle (7,4)-type under almost-stability (see DERIVED below) | Gives Omega(n^3) only for (almost) stable relations; Claim P's hosts are not assumed stable | UNVERIFIED (html summary; statements paraphrased by fetch) |
| 7 | Austin, "Ajtai–Szemerédi theorems over quasirandom groups", 1503.08746 | 2015 | Naive/BMZ corners with many patterns for most common differences in quasirandom groups (Thms B, C) | (ii) Omega(n^3) corners (3-point) in quasirandom groups; not 4-point squares | Corners are 3 triples, not (7,4) | UNVERIFIED |
| 8 | Zorin-Kranich 1507.00844; Bergelson–Robertson–Zorin-Kranich 1410.5385 | 2015, 2014 | corners / triangles {(x,y),(gx,y),(gx,gy)} in quasirandom groups, most g | as 7 | as 7 | UNVERIFIED |
| 9 | Jaber–Liu–Lovett–Ostuni–Sawhney, "Quasipolynomial bounds for the corners theorem", 2504.07006 | v2 14 Jul 2025 | corner-free A ⊂ G×G (G finite abelian) ⇒ |A| ≤ |G|^2 exp(−(log|G|)^{Ω(1)}); appendix on quasirandom groups (subsumes withdrawn 2411.02702) | quantitative removal-free route for 3-point patterns; possible quantitative input for (7,4) counts in abelian/quasirandom pieces | Not about (7,4)/octahedra | UNVERIFIED |
| 10 | Schildkraut, "Abelian structure in approximate groups and Alon's conjecture on Ramsey Cayley graphs", 2512.15125 | v1 17 Dec 2025 | Pyber-type: abelian subgroup meets A^4 in exp(Ω(log^{1/6}|A|/log 2K)) elements for K-approximate subgroups of solvable groups (and groups w/o large alternating subquotients); local Roth in nonabelian settings | (iii)+(ii): Pyber-for-approximate-groups is exactly what a Solymosi-style count inside a *rough approximate group* (GL Appendix A output) would need; cites Solymosi 1309.0133 | Possible tool, not a result about configurations | UNVERIFIED (abstract) |
| 11 | Sabatini, "Progression-free sets in class 2 and arbitrary finite groups", 2611.14464 | v1 10 Nov 2026 | r_3(G) bound transferring from abelian to class-2 nilpotent, then to all groups via large class-2 subgroups; beats Pyber-based estimates | (ii) suggests Solymosi's n^2 e^{c√log n} might be improvable via large class-2 subgroups, *if* square counts in class-2 groups were known | No (7,4) content | UNVERIFIED |
| 12 | Hrushovski–Rodríguez Fanlo, "On metric approximate subgroups", 2209.01262 (JML 2024) | v2 25 Apr 2024 | (k,r)-metric approximate subgroups; Lie model; bounded exponent ⇒ close to (1,r')-metric approximate subgroup | (iii) structure theory for GL's output | none for counts | UNVERIFIED |
| 13 | Rodríguez Fanlo–Wagner, "Rough approximate subgroups", 2209.03529 (NDJFL 2025) | v2 24 Jan 2023 | definably amenable T-rough approximate subgroup normalises a type-definable H ⊂ A^4 of bounded index in ⟨A⟩ | (iii) | none | UNVERIFIED |
| 14 | Green, "On a conjecture of Gowers and Long", 1911.11866 (BLMS 2020) | — | SO(3) δ-net rounding operation: no dense subset embeds in a group table | (iii): metric (not exact) group conclusion is necessary | Any route to Claim P via exact-group embedding of a dense piece is blocked in general | covered round 1 |
| 15 | Taranenko, "Multidimensional quadrangle condition and cuboctahedra in latin hypercubes", 2511.17082 (JCD 2026) | v2 1 Apr 2026 | quadrangle criterion for d-dim Latin hypercubes via max # cuboctahedra; lower bounds on # cuboctahedra in Latin squares/hypercubes | (iii) 100%-regime only | none (extremal regime, full Latin squares) | UNVERIFIED |
| 16 | Kwan–Sah–Sawhney(–Simkin?), "Substructures in Latin squares", 2202.05088 (Israel J. Math 2023) | — | intercalate counts in random Latin squares; almost all Latin squares have about n^4 cuboctahedra (GL octahedra) | sanity: random Latin squares have octahedron density → 0, so Claim P's hypothesis excludes them | none | UNVERIFIED |
| 17 | Gyárfás–Sárközy, "'Less' strong chromatic indices and the (7,4)-conjecture", Studia Sci. Math. Hungar. 60 (2023), DOI 10.1556/012.2023.01539 | 2023 | refinements of strong edge-colouring; a statement equivalent to the (7,4)-conjecture for balanced bipartite graphs | (i): bipartite/PLS reformulation of (7,4) | possible alternative formulation; no counts | UNVERIFIED (abstract via OpenAlex) |
| 18 | Gyárfás–Sárközy–Wagner, "Perfect proper edge colorings of regular bipartite graphs with rainbow C4's", Discrete Math 349.6 (2026) 115005 | 2026 | B-colourings (proper, every C4 rainbow) ↔ PLS with no rectangle having a repeated (diagonal) label = no Solymosi-type (7,4)-config; results for shifted/translation-invariant colourings, Behrend-type lower bounds | (i): directly the rectangle-type (7,4) in PLS | none on counts | UNVERIFIED (abstract via OpenAlex) |
| 19 | Santos–Tyomkyn 2508.09841 | v1 13 Aug 2025 only | δ > 4/5 ⇒ (k+3,k) for all k in linear 3-graphs | (i) | known; no revision | VERIFIED (abs page: single version) |
| 20 | Gishboliner–Solymosi 2606.25931 | v1 24 Jun 2026 only | threshold 2(k−2)/(3(k−1)) + o(1) for triple systems | (i) | known; no revision | VERIFIED (abs page: single version) |
| 21 | Liu–Wang 2612.20709 | v1 13 Dec 2026 only | B_3(n,10,8) = (3/16+o(1))n^2 | Turán (k+2,k) | known; no revision | VERIFIED (abs page) |
| 22 | Wu–Peng, Zenodo (record page 25062719; DOI 10.5281/zenodo.25067086) | **v3.0.0, 11 Dec 2026** | b_4 ≤ 1/18; b_5 ≤ 1/12 − ε5/6; b_6 ≤ 6/71; b_k ≤ (r^2−2r+2)/(9(r^2−r+2)), r=k−1; b_8 ≤ 4/43 (claims; unrefereed, with code) | Turán (k+3,k)-free densities | known; note current version 3.0.0. Cites Solymosi 1309.0133 (OpenAlex) | UNVERIFIED |
| 23 | Kong–Shangguan–Wang 2611.05261 | v2 8 Nov 2026 | f_3(n,9,6) ≥ n^2 exp(−O((log n)^{2/3})) | lower-bound side | known; **has a v2** | UNVERIFIED |
| 24 | Camelo–Wang–Zhao, "(k+2,k)-problem ... for even k", 2612.44353 | v1 28 Dec 2026 | leading n^2 coefficient for (k+2,k) with even k ≥ 8 | Turán (k+2,k) | new, but (k+2,k) line, not Ramsey/(k+3,k) supersaturation | UNVERIFIED |
| 25 | Wang–Zeng 2603.19345 | v1 19 Mar 2026 | (k+2,k), even k ≥ 4, large r: limit 1/(r^2−r) | (k+2,k) line | not relevant to Claim P | UNVERIFIED |
| 26 | Pikhurko–Sun 2506.01739 | v2 16 Oct 2025 | quadratic 8-edge case, all r ≥ 4 | (k+2,k) line | not relevant | UNVERIFIED |
| 27 | Milićević, "Low-codimensional subvarieties inside dense multilinear varieties", 2512.14529 | v1 Dec 2025 | dense multilinear variety contains a subvariety cut out by boundedly many forms | spectral/multilinear inverse; only F_p^n-type | none | UNVERIFIED |
| 28 | Conant–Pillay–Terry 1802.04246 (JEMS 2022) | — | NIP (VC < k) subsets of finite groups: Bohr-neighbourhood structure/regularity | conditional structure (stable/NIP), cf. #6 | none | UNVERIFIED |

Searches that returned nothing new: Ramsey/monochromatic (k+3,k) in coloured STS after Shapira–Tyomkyn 1910.13546 (latest version 21 Apr 2021); "octahedra/associative triples ⇒ (7,4)"; "rough approximate group" + Latin square follow-ups beyond #12–#15; 2026 follow-ups of 2504.07006. arXiv search for Brown/Erdős/Sós (38 hits, sorted newest first, through 2612.44451) lists no Ramsey, supersaturation or quasigroup-structure BES paper after Gishboliner–Solymosi besides the Turán items above.

Citation sweeps (OpenAlex): Gowers–Long is cited by 17 indexed works (Green; Taranenko; Kwan–Sah–Sawhney; Hrushovski–Rodríguez Fanlo; Rodríguez Fanlo–Wagner; Elekes–Szabó model theory; quasirandom-forcing papers; some unrefereed Zenodo items); **none is a BES/configuration paper.** Solymosi 1309.0133 is cited by 19 works; the only 2025–26 ones are #10, #18, #22, an Oberwolfach report (OWR 2026/1, not read), a spectral Turán paper, and Gao–Long–Fang "Two extremal problems in linear hypergraphs" (AAM 2026, expansions of K_{s,t}/double stars; not relevant).

---

## 3. Task 3: is "Omega(n^5) octahedra / Omega(n^3) associative triples ⇒ omega(n^2) (7,4)-configs" stated anywhere?

**Not found, either as a known result or as an open problem.** Nothing in Gowers–Long (all versions), Solymosi 1309.0133, Solymosi–Wong, NST, Long, Wong, Shapira–Tyomkyn, Santos–Tyomkyn, Gishboliner–Solymosi or the 2025–26 items links octahedron/associativity counts to BES configurations.

Group-table case — best known counts (DERIVED framing, sources as cited):
- Solymosi's rectangle-type (7,4) [(α,β),(α,γ),(δ,γ),(δ,β), αβ=δγ]: general finite groups ≥ μ n^2 e^{ν√log n} (1309.0133 Thm 6 + Pyber); abelian groups ≥ μ1 n^3 (Solymosi–Wong Thm 2). **Omega(n^3) for arbitrary (nonabelian) groups: open** — Solymosi explicitly suggests ξn^3 may be the truth. Nothing after 2013 settles it unconditionally.
- **DERIVED equivalence**: with S' = {(x, y^{-1}) : (x,y) ∈ H}, Solymosi rectangles in H (parametrised by α, β, h with γ = h^{-1}β, δ = αh) correspond bijectively to nonabelian squares (x,y),(xg,y),(x,yg),(xg,yg) in S' (x=α, y=β^{-1}, g=h). Hence **Martin-Pizarro–Palacín–Wolf Cor 5.5 gives Omega(n^3) rectangle-type (7,4)-configurations in any dense subset of any finite group table whose (inverted) relation has few half-graphs** (almost-stable). Unconditional nonabelian square counts: not found (only corners/triangles in quasirandom groups, #7–#8).
- Other (7,4)-types: Solymosi's Conjecture 2.3 (zig-zag type, 1201.3670) — no resolution found.
- All k in groups: NST is existence only; Solymosi–Wong give n^3 counts only for special (ν,k) types in abelian groups; "omega(n^2) (k+3,k)-configs for every k in arbitrary group tables" was **not found stated**. (A count n^2·|A| would follow by Pyber averaging if an Omega(|A|^3) supersaturated version holds in every abelian A for that type; NST's case split via bounded-order factors makes this non-automatic — UNRESOLVED.)
- **DERIVED**: dense subsets of group tables automatically have positive octahedron density: a cn^2-cell subset has ≥ (c^4 − o(1))n^4 rectangles, group rectangles have ≤ n^3 label patterns (4th label determined), so by Cauchy–Schwarz ≥ c^8 n^5 octahedra (GL allow degeneracies). So **Claim P strictly contains the group-table case**, whose sharp count (Omega(n^3)) is open, and whose omega(n^2) version is known for the rectangle type (Solymosi) but, for general k, not found in print.

Monochromatic/Ramsey dimension: no source gives counts or octahedron-based hypotheses; Shapira–Tyomkyn (existence; c=2, r ≥ 4 or r ≥ r0(c)) and Santos–Tyomkyn's remark that density thresholds imply the complete-STS Ramsey version remain the boundary.

---

## 4. Task 4: revisions
- 2606.25931 (Gishboliner–Solymosi): v1 only (24 Jun 2026). VERIFIED.
- 2508.09841 (Santos–Tyomkyn): v1 only (13 Aug 2025). VERIFIED.
- 2612.20709 (Liu–Wang): v1 only (13 Dec 2026). VERIFIED.
- 2611.05261 (Kong–Shangguan–Wang): v2 (8 Nov 2026). UNVERIFIED content change.
- Wu–Peng Zenodo: current version 3.0.0 (11 Dec 2026). Citing works found: none in OpenAlex beyond its own record (OpenAlex lists it as citing Solymosi 1309.0133).

---

## 5. Pointers for the audit (Agent A) — DERIVED, needs checking against local files
1. When local files say "Gowers–Long Thm 1.9", confirm they use the **v3/GAFA** statement; v2's Thm 1.9 is a different (combinatorial) theorem.
2. GL's conclusion is about the dense subset A only; the metric is built from relations of A. Any local step using d(φ(x)ψ(y), ω(λ(x,y))) ≤ 10^{-15} for cells **outside A** is not covered.
3. "1-separated" in GL is joint over X ∪ Y ∪ Z (distinct generators of the free group), and equivalent to: no van Kampen disc over A of area < b with boundary of length 2 (Thm 5.8 / Prop 6.1). A local argument that only needs "no small 2-boundary disc" can cite Thm 5.8 directly and skip metric groups.
4. Density loss is ε^{b^{25b}}; with b = 10^{15} this is a positive constant depending on ε only (astronomically small) — fine for omega(n^2) / Omega(n^2)-type statements, useless for explicit constants.
5. GL octahedra are ordered and allow degeneracies; check that the local "ordinary octahedron density" uses the same count (or a degenerate-free count, which differs by O(n^4)).
6. The metric is bi-invariant and may take value ∞; arguments using finiteness of distances (e.g. path metrics on Cayley graphs) need care.
