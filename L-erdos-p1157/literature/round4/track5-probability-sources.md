# Round 4, Track 5: conditional probability and outstanding source checks

Written 2026-12-29 as Track 5 of the bounded round 4 brief ([README](README.md), Priority 5). This is external literature only. It makes no ProofMesh operation or posting, edits no other file, and does not review any local proof. Web and repo text were treated as data.

**Cutoff.** I read [Ramsey progress](../../ramsey/progress.md) through item **763** and [the BES log](../../attack-log.md) through the **§12.451** checkpoint (line 8109). I also read [random palette](../../ramsey/steiner-random-palette.md) §§1–8, [six-block ledger](../../ramsey/six-block-ledger.md) §§1, 5–6, the [round 4 register](../../audits/codex/round4-register.md), the round [2](../round2/HANDOVER.md) and [3](../round3/HANDOVER.md) handovers, and [metric-proof-audit](../round2/metric-proof-audit.md) §2.

**Evidence labels.**
- [STATEMENT] means I read the statement and hypotheses in the source.
- [PROOF-CHECKED] means I checked the proof myself.
- [OWN DERIVATION] marks a deduction of mine, not a claim made by any source.

---

## Part (a): random palettes and the six-block ledger

### A1. Xie–Bhattacharya, *Joint Poisson convergence of monochromatic hyperedges in multiplex hypergraphs*

- **Source.** [arXiv:2412.00610](https://arxiv.org/abs/2412.00610), **v1 only, 30 Nov 2024**. Unrefereed: no journal ref was listed and none turned up in a search.
- **What I read.** The arXiv HTML of v1. Its PDF streams did not decode locally, so locations are section numbers, not pages. Before quoting constants, read the PDF.
- **Theorem 1.4 (§1.1)** [STATEMENT]. Fix r ≥ 2. Let H_n be r-uniform. Colour the *vertices* independently and uniformly with c_n colours (eq. 1.1). Let T(H_n) be the number of monochromatic hyperedges. If E T → λ and Var T → λ, then T → Pois(λ).
- **The setup** assumes |E(H_n)| → ∞. With a finite limit λ, this forces c_n → ∞.
- **Theorem 2.2 (§2)** gives sufficient conditions [STATEMENT]:
  - (i) |E(H_n)|/c_n^{r−1} → λ;
  - (ii) |𝒦(t,H_n)| = o(c_n^{2r−t−1}) for every 2 ≤ t ≤ r−1, where 𝒦(t,·) is the set of ordered pairs of hyperedges sharing **exactly t vertices**.
- **Pairs sharing one vertex are absent from (ii).** Under uniform colouring, two hyperedges that share one vertex have independent monochromatic events.
- **Proof method.** Method of moments. Hyperedges whose t-subsets lie in more than ε c^{r−t} hyperedges are truncated away, and this is shown negligible in L¹ (Lemma 2.3).
- **Theorem 1.6** gives a bivariate Poisson limit with a common component for two layers. **Appendix B** shows that for three layers, second moments do not determine the joint limit.
- **Appendix A** is a clustered counterexample. Take the 3-graph {1,a,b} with c = n. Then E T → 1/2, but T → C(Z,2) with Z ~ Pois(1), which is not Poisson. This is one hub vertex carrying many hyperedges.
- **Not covered.** I found no discussion of non-uniform colour laws, retention or deleted vertices, or compound Poisson limits.

**Dictionary.**

| Xie–Bhattacharya | Local notation (case w = 1) |
|---|---|
| vertices of H_n | blocks of the host partial S(t,r,n) |
| uniformity r | k, the number of blocks in a target |
| hyperedges | the target family: §2 family, all §4 four-sets, 𝒜 or all five-sets in §7, covered six-sets in §8 |
| c_n | c |
| T(H_n) | X |
| E T | λ = Mβ, with β = c^{1−k} |
| 𝒦(t) | pairs of targets sharing exactly t blocks |

**Translating condition (ii)** [OWN DERIVATION]. With family size λc^{k−1} and completion bound D_t, condition (ii) becomes D_t c^{−(k−t)} = o(1) for 2 ≤ t ≤ k−1. These are the j ≥ 2 terms of random palette (10). The j = 1 term of (10) is not needed at w = 1, but I found no case where it binds.

**What it gives.** An independent preprint proof of the Poisson statements at **w = 1** for:
- random palette §3 (family (2), bounded μ);
- §4 at k = 4;
- §7 in the case c/n → ∞;
- §8, covered six-sets with c ≫ n^{3/5}.

**What is missing.**
1. **Retention w < 1.** The colour law is uniform with no deleted state.
2. **Bounded c.** This rules out the six-block exceptional scale, where c = O(1) and w ≍ n^{−1/2}.
3. **Merged (declumped) counts.** The counts of random palette (7) and six-block (3) count "a core plus at least one attachment hit". That is not a monochromatic-hyperedge count.

Condition (ii) also fails exactly where merging is needed [OWN DERIVATION]:
- At k = 5 with c = o(n) and Q/c³ ≍ 1: |𝒦(4)| ≳ Σ d_F² ≍ Q n², while c⁵ = o(Q n²).
- At six blocks, the core pairs make |𝒦(4)| ≍ Σ b_F².

**Conditioning on retention** [OWN DERIVATION, not in the source]. One could condition on the retained block set R and apply Theorem 2.2 to the targets inside R. This works only if |E(H[R])|/c^{k−1} concentrates. When c = O(1), the quenched mean is itself a random O(1) quantity and (i) fails. So conditioning does not reach the exceptional scale, and the local argument of six-block §5.2–5.4 is still needed there.

**Prior graph-case work** cited by XB as [11]: Bhattacharya–Diaconis–Mukherjee (graph colouring universality). I did not re-read it.

**Benefits:** [random palette §§3, 4, 7, 8](../../ramsey/steiner-random-palette.md), as an alternative citation at w = 1, and the §7 caveat ("counting every attachment separately can give a different law"), which Appendix A illustrates.

### A2. Krivelevich–Mészáros–Michaeli–Shikhelman, *Greedy maximal independent sets via local limits*

- **Source.** [LIPIcs AofA 2020.20](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.AofA.2020.20), vol. 159, pp. 20:1–20:19, published 10 Jun 2020. Full version [arXiv:1907.07216](https://arxiv.org/abs/1907.07216), v6 of 27 Sep 2023. I read the LIPIcs PDF.
- **Theorem 1.1 (pp. 20:4–5)** [STATEMENT]. Suppose G_n converges locally to (U,ρ), and the past of ρ (vertices reachable by label-decreasing paths, labels iid uniform on [0,1]) is almost surely finite. Then the expected greedy-MIS density converges to P[ρ ∈ I(U[P_ρ])].
- **Proof (p. 20:9).** Fix a depth r_ε so that a decreasing path of length ≥ r_ε has probability < ε. Then couple balls as n → ∞. This is the same order of limits as random palette §5: depth after size.
- **Theorem 1.2** gives concentration under subfactorial path growth.
- **Claim 4.4 (p. 20:10)** gives covariance decay for **two uniformly random** roots.
- **Theorem 1.3** gives the ODE for simple multitype branching-process limits. It needs locally tree-like limits.
- **§7** says the ODE tool "fails completely if short cycles appear".

**Dictionary.** KMMS graph G_n is the conflict graph of candidate edges in random palette §5. Labels are clocks scaled by L. In §5 the local view at a vertex is a **tree of cliques**, since candidates through one t-set pairwise conflict. So Theorem 1.3 does not apply directly. Theorem 1.1 does not need trees.

**What is missing.**
- Roots here are uniformly random. §5 needs **prescribed** roots, uniform over the prescribed matching F, with prescribed clocks and a joint limit.
- The conflict graph has degree about aD → ∞. KMMS work with locally finite limits after sparsification only implicitly, which is not their setting.

**Benefits:** [random palette §5](../../ramsey/steiner-random-palette.md) and register row 749–752 ("disjoint prescribed roots and clocks, truncation uniformity"). This paper confirms the method but does not supply the lemma.

### A3. Spencer, *Asymptotic packing via a branching process*

- **Source.** Random Structures & Algorithms 7(2) (1995), 167–172. Read from the [author's PDF](https://cs.nyu.edu/cs/faculty/spencer/papers/asympacking.pdf), with LZW streams decoded locally. The page order was partly scrambled, so I cite eqs. and sections.
- **Model** [STATEMENT]. H is (Q+1)-uniform and "(D₀,ε)-good": D(1−ε) ≤ deg ≤ D(1+ε) and codeg < εD. Edges get uniform birthdates. Time c means an expected c births per vertex, and the greedy process accepts in birth order.
- **Branching process (§2).** "Eve" has a Poisson(unit-density) number of broods in [0,c), each brood of Q children. A vertex dies iff some brood survives entirely.
- **ODE.** f′ = −f^{Q+1}, so f(c) = (1+Qc)^{−1/Q} (eqs. 8–9).
- **§4, the "History" exploration.** It aborts on a collision. Here lim\* means uniformly over all (D₀,ε)-good H **and all roots x**.
- **Theorem.** lim\* f_{x,H}(T,c) = f(T,c) for each finite brood-tree T. Finiteness of the process (expected e^{Qc} descendants) handles the depth.

**Dictionary.** Q = a−1, where a = C(r,t); c = L; f(c) = x(L) of random palette §5; births are candidate edges.

**What it gives.** Exactly the single-root, uniform-in-root statement and the formula x(z) of §5.

**What is missing.** The **joint** statement for j prescribed edges with prescribed clocks, setting those edges aside, with a product limit ∏ x(z_i)^a uniform over F. §5 supplies this by running History from all aj roots and bounding cross-root collisions with codegree O(D/n). That extension is the local content to be audited. I found no source stating it.

**Benefits:** [random palette §5](../../ramsey/steiner-random-palette.md). Cite Spencer as the template.

### A4. Other greedy-matching sources (scope check)

- **Bennett–Bohman** ([arXiv:1210.3581](https://arxiv.org/abs/1210.3581), CPC 28 (2019) 816–825; already cited locally) concern the final leave only.
- **Keevash, *The terminal leave in random greedy hypergraph matching*** ([arXiv:2610.20414](https://arxiv.org/abs/2610.20414), v1 14 Oct 2026). Read via HTML summary, first ~100k characters only, so treat as unverified detail.
  - Theorem 3.1 (§3.1) gives L² concentration of the uncovered count for the **full** process. It assumes near-regularity, an L^q stability bound on the "resource walk", and a short-cycle condition.
  - Its survival function is Q_D(t) = (1+(r−1)Dt)^{−1/(r−1)}.
  - Two-root second moments appear only inside the proof (§3.6).
  - There is no stated joint inclusion or spread bound for prescribed edges.
  - The main application is the triangle-removal process, which is the random greedy triangle packing of K_n.
  - Relevance: it would be needed only if §5's slowly growing cutoff were replaced by the full process. §5 does not need that.
- **Conflict-free matchings** (Glock–Joos–Kim–Kühn–Lichev, [arXiv:2205.05564](https://arxiv.org/abs/2205.05564) v1; Delcourt–Postle, [arXiv:2204.08981](https://arxiv.org/abs/2204.08981) v4 of 24 Aug 2026). These are an alternative route to nearly complete designs with controlled configuration counts, as in random palette §1.2. **Not checked**: I did not verify that their test-function conclusions give O(n^{t+1}) counts for span kR+t+1. The local §5 Markov argument is self-contained.

### A5. Compound Poisson and clustered hits

**Standard frameworks** (citation metadata only; I did not re-read these):
- Arratia–Goldstein–Gordon, Ann. Probab. 17 (1989) 9–25, "Two moments suffice", Chen–Stein with b₁, b₂, b₃.
- Arratia–Goldstein–Gordon, Statist. Sci. 5 (1990) 403–434, declumping.
- Barbour–Chryssaphinou, Ann. Appl. Probab. 11 (2001) 964–1002, compound Poisson user's guide.

The local "count each successful core once" device is declumping. Counting every attachment would give a compound Poisson law.

**Rough estimate at the six-block exceptional scale** [OWN DERIVATION]. Take |𝒬| ≍ n², p_F ≍ cu⁴ ≍ n^{−2}. A core's indicator depends on ≍ n attachment blocks, each in O(n) cores, so |B_F| ≍ n². Then the dependency-graph Chen–Stein term is b₁ ≍ n²·n²·n^{−4} = O(1), **not o(1)**. A naive AGG bound therefore does not replace six-block §§5.3–5.4. One would need the b₃ (conditional) form or the local tuple conditioning. I did not attempt it.

### A6. Spread for exact designs (compare Jain–Pham)

**Jain–Pham**, [arXiv:2212.06109](https://arxiv.org/abs/2212.06109), v2 of 19 Dec 2022 (v1 12 Dec 2022). Read from the PDF text.
- The introduction (p. 2) says they "show how to construct O(1/n)-spread distributions" on STS, Latin squares and ordered 1-factorizations.
- The **formal statements**, however, are:
  - Theorem 2 (p. 2): thresholds C log n/n for STS, Latin squares and list edge-colourings;
  - Theorem 3 (p. 2): spread distributions on decompositions of a D₀-regular, 0-nice bipartite graph into regular subgraphs, with spread of order D_r/n.
- The STS and Latin conclusions go through KKKMO's reductions, Theorems 1.6–1.7 of [arXiv:2206.14472](https://arxiv.org/abs/2206.14472) v2 (26 Mar 2023).
- Definition (p. 1): μ is p-spread if μ{W ⊇ S} ≤ p^{|S|} (the extraction garbled a constant).
- So no displayed theorem gives "Pr(F ⊆ STS) ≤ (C/n)^{|F|}". This agrees with how [steiner-spread](../../ramsey/steiner-spread.md) frames its own transfer, which cites JP p. 2, KKKMO Thm 1.6 and Keevash Thm 1.1. The local transfer remains the needed input. **No conflict.**

Related results:
- **Sah–Sawhney–Simkin**, [arXiv:2204.03964](https://arxiv.org/abs/2204.03964) v2 (3 May 2022): an n^{o(1)−1}-spread construction and threshold exponent for STS and Latin squares (from the abstract and JP p. 2).
- **Keevash**, [arXiv:2212.04397](https://arxiv.org/abs/2212.04397) v1 (8 Dec 2022): threshold of order log n/n for the edge-colouring problem, also covering STS and Latin squares (abstract). It is used locally only for the final 1-factorization.
- **Pham–Sah–Sawhney–Simkin**, [arXiv:2210.03064](https://arxiv.org/abs/2210.03064) v4 (15 May 2023): spread measures for Dirac-type matchings, K_r-factors and spanning trees. It has **no** design result.
- **Delcourt–Kelly–Postle**, [arXiv:2402.17858](https://arxiv.org/abs/2402.17858) v1 (27 Feb 2024), read via HTML [STATEMENT]:
  - Theorem 1.5 (§1): for each q > 2 there is β > 0 such that, for large K_q-divisible n, there is an **n^{−(q−6)/2−β}-spread** law on K_q-decompositions of K_n.
  - Definition 1.4: P[S ⊆ ℋ] ≤ σ^{|S|} for all K_q-packings S.
  - Theorem 1.3 gives the threshold p ≥ n^{−(q−6)/2}.
  - Conjecture 1.2 (KKKMO): the threshold is n^{−(q−2)} log n.
  - The authors say the exponent ½ seems to be a limit of their method.
- **Postle**, [arXiv:2510.19978](https://arxiv.org/abs/2510.19978) v1 (22 Oct 2025, ICM 2026) is a survey of refined absorption. I found no new general-(t,r) spread theorem there (abstract only).

---

## Part (b): outstanding source checks

I grepped progress, the attack log and the round 2/3 handovers. Round 3 did none of these checks.

| Item | Status before | Now |
|---|---|---|
| **Gowers–Long Thm 1.9** | Round 2 [STATEMENT], v3, p. 9 ([metric-proof-audit §2.1](../round2/metric-proof-audit.md)); Codex rechecked (progress 204) | **Already checked. Not redone.** v3 (25 Feb 2021) is still the latest. |
| **BGT Thm 2.10, local** | Round 2 [STATEMENT], pp. 2–3, 10–13, 78–83; proof not checked | Still [STATEMENT] only; dependency map below. |
| **Tao Cor 1.14** | Codex cites p. 6; literature team owed a check | [STATEMENT] verified below. |
| **Shapira–Tyomkyn, r = 3** | abstract only | [STATEMENT] verified below. |
| **Gishboliner–Solymosi Lemma 2.1** | not checked | [STATEMENT] and [PROOF-CHECKED] below. |
| **KSSS girth convention** | flagged in [configuration-recursion](../round2/configuration-recursion.md) lines 220, 325 | Resolved below. |
| **Wang–Yu** | content checked in round 2; pages missing | Pages below. |

**BGT, [arXiv:1110.5008](https://arxiv.org/abs/1110.5008) v2 (25 Oct 2011).** Theorem 2.10 (p. 13) says: if A is a K-approximate group, then A⁴ contains a coset nilprogression P of rank and step O_K(1) in O_K(1)-normal form with |P| ≫_K |A|.

The proof of the first part is on p. 59, at the end of §9. It argues by contradiction, takes an ultraproduct with Łoś's theorem (Theorem A.6), and applies **Theorem 4.2**. Theorem 4.2 rests on §§5–9:
- §5, Sanders–Croot–Sisask;
- §6, Hrushovski's Lie model theorem (Theorem 3.10);
- §§7–8, Gleason lemmas, including Proposition 8.5;
- §9, Theorem 9.3 and Lemma 9.4.

Theorem 3.10 uses Goldbring's solution of the local Hilbert fifth problem, [23] = Ann. of Math. 172 (2010) 1269–1314 (p. 15). It also refers to van den Dries' local-to-global result [55] for locally compact local groups. The local-group appendix items used are Definitions B.1, B.4 and B.11 and Lemma B.12, already statement-checked in round 2. Remaining external proof inputs: BGT §§4–9 and Goldbring 2010. Constants are ineffective (p. 7).

**Tao, [arXiv:math/0503572](https://arxiv.org/abs/math/0503572) v2 (16 Nov 2005), Corollary 1.14, p. 6** [STATEMENT].
- Setup: (V_j)_{j∈J} are finite non-empty sets of arbitrary, possibly different sizes; 0 ≤ d ≤ |J|; H_d is a collection of d-subsets of J; E_e ⊆ ∏_{j∈e} V_j.
- Hypothesis: there are at most δ ∏_j |V_j| copies of H_d.
- Conclusion: there are E′_e with no copies at all and |E_e∖E′_e| = o_{δ→0;|J|}(∏_{j∈e}|V_j|). The error depends only on δ and |J|, so it is uniform in the part sizes. No rate is given.
- The source says the deduction from Theorem 1.13 is "omitted" (analogous to Theorem 1.1 from Theorem 1.12). Theorem 1.13 is proved in the paper; I did not check it.
- Local uses match: tetrahedron, J = 4, d = 3, as in moving glue §1, record projections, corner maps and local discretization; and five-partite, as in grid five / item 270.
- The journal version (JCTA 2006) was not checked.

**Shapira–Tyomkyn, [arXiv:1910.13546](https://arxiv.org/abs/1910.13546) v3 (21 Apr 2021), p. 2** [STATEMENT].
- Problem 1.1 is Conlon–Nenadov's.
- Theorem 1.2: c colours, r ≥ r₀(c), all k ≥ 3.
- Theorem 1.3: c = 2, **r ≥ 4**, k ≥ 3.
- After Theorem 1.3 the authors say large-r-free proofs need a different approach, and that they cannot resolve (c,r,k) = (3,3,4).
- So **r = 3 is not covered**, even for c = 2. These are existence results with no counts. Goodman's theorem appears in their c = 2 argument (p. 7).
- This confirms local paper Theorem 7.1 (r = 3, c = 2, Θ(n³)) and [half-cap](../../half-cap.md)'s (3,3,4) citation are outside their theorems. I did not check their proof.

**Gishboliner–Solymosi, [arXiv:2606.25931](https://arxiv.org/abs/2606.25931) v1 (24 Jun 2026; still the only version), Lemma 2.1** (statement p. 2, proof p. 3).
- Statement [STATEMENT]: let s ≥ 2, l ≥ 2, and let G be s-uniform with e(G) ≥ l and e(G) > α·v(G), where α = (l−1)/((s−1)(l−1)+1). Here v(G) counts isolated vertices too. Then some U has e_G(U) ≥ l and |U| ≤ (s−1)l+1.
- Proof check [PROOF-CHECKED, mine]:
  1. A connected q-edge subgraph spans ≤ (s−1)q+1 vertices, so assume every component has < l edges.
  2. Sort components by non-increasing density. Let j be the first index where the prefix edge sum reaches ≥ l. Let q and p be the edges and vertices of the first j−1 components.
  3. Take those components plus a connected (l−q)-edge piece of C_j. Their union has ≤ p+(s−1)(l−q)+1 vertices, which suffices unless p ≥ (s−1)q+1. That forces j ≥ 2.
  4. In the remaining case, q/p ≤ q/((s−1)q+1) ≤ α, using q ≤ l−1.
  5. Every component from j−1 on has density ≤ q/p.
  6. Summing gives e(G) ≤ α v(G), a contradiction.
- Used in GS for Theorem 1.1 with s = r−1, l = k−1. The local application ([many.tex](../../ramsey/many.tex) Proposition 6.6, single-edge deletions, r²−r+1 roots) was **not** audited.

**Kwan–Sah–Sawhney–Simkin, [arXiv:2201.04554](https://arxiv.org/abs/2201.04554) v4 (6 May 2024)** [STATEMENT].
- p. 1: a (j,ℓ)-configuration is ℓ triples spanning **at most** j vertices.
- Definition 1.2 (p. 2): girth = the smallest g ≥ 4 with a (g, g−2)-configuration, ∞ if none. "r-sparse" means girth > r+2.
- Theorem 1.1 (p. 1): for every g, all large N ≡ 1,3 (mod 6) have an STS of girth > g.
- Consequence for [configuration-recursion §6.2](../round2/configuration-recursion.md) [OWN DERIVATION]. Girth > e+2 excludes every set of e′ triples on ≤ e′+2 points for 2 ≤ e′ ≤ e. That is exactly the "δ(K) ≤ 2" pattern, under the same "at most" convention. So the gluing obstruction holds for every rooted K of bounded size, choosing g ≥ |K|+2.
- The "dense tripartite subhosts" step was not checked. I did not check the proof (53 pp.).

**Wang–Yu, [arXiv:2609.10975](https://arxiv.org/abs/2609.10975) v1 (10 Sep 2026)**, PDF pages: Theorem 2.1 (odd-dependence criterion) p. 4, Theorem 2.3 (cohomological criterion) p. 5, Theorem 2.4 (unbounded minimal obstructions) p. 6. Round 2's content check stands.

---

## Strongest negative result

**No source supplies the full-design joint inclusion bound beyond triples.**
- Random palette §1.2's upper example needs Pr(F ⊆ 𝒟) ≤ (C/n^{s−2})^{|F|} on full S(2,s,n).
- The best published spread on K_q-decompositions of K_n is n^{−(q−6)/2−β} (Delcourt–Kelly–Postle, Theorem 1.5). That is polynomially weaker than the needed n^{−(q−2)} for every q, and trivial for q ≤ 6.
- Even for triples, Jain–Pham state O(1/n)-spread only in prose. Their displayed theorems are thresholds and bipartite decompositions.

So the full-design case stays confined to STS via the local [spread transfer](../../ramsey/steiner-spread.md). For other parameters the result stays at nearly complete partial designs (random palette §5).

A secondary negative result: Xie–Bhattacharya cannot reach retention, bounded c, or merged counts (A1), and a naive Chen–Stein bound is O(1) at the six-block exceptional scale (A5).

## Search scope

- arXiv API and abs/HTML pages for every cited ID.
- Web searches on: spread or thresholds for designs and Steiner systems (2022–2026); random greedy matching local limits and prescribed edges; compound Poisson and declumping; XB journal status.
- Citations followed: from XB to its graph predecessors (named only), and from JP to SSS, KKKMO and Keevash.
- I found no source giving joint prescribed-root/prescribed-clock limits for random greedy hypergraph matching.

## Inaccessible or partial sources

- XB and DKP PDFs: no page numbers, HTML only.
- Keevash 2610.20414: first ~100k characters, summary-level.
- Spencer 1995: LZW-decoded, page order scrambled, but statements read.
- AGG 1989/1990, Barbour–Chryssaphinou, Rödl–Thoma 1996, Bhattacharya–Diaconis–Mukherjee: metadata only.
- BGT §§4–9 and Goldbring 2010: located, not read.

## Recommendations (at most 3)

1. **Random palette §5: cite Spencer 1995** (§§2–4, eqs. 8–9, the lim\* theorem, uniform over good hosts and roots) as the single-root template. Then state the multi-root, prescribed-clock, set-aside extension as an explicit lemma with its cross-root collision bound, for the audit asked in progress 755 [NEXT] and register 749–752. Neither KMMS nor Keevash 2610.20414 supplies it.
2. **Random palette §§3, 4, 7 (c/n → ∞) and §8: add Xie–Bhattacharya Theorem 2.2** as an independent, unrefereed confirmation at w = 1, using the A1 dictionary. Keep the local proofs for:
   - w < 1;
   - c = O(n) with merging (§7);
   - six-block §5, where XB's 𝒦(4) condition fails and its Appendix A shows the clustering effect.
3. **Update source citations.** These items are now closed at the stated level: Tao Corollary 1.14 (p. 6, uniform in part sizes, deduction omitted in source), Shapira–Tyomkyn (p. 2, r ≥ 4 only), GS Lemma 2.1 (proof checked), KSSS Definition 1.2 (p. 2, "at most" convention), and Wang–Yu pp. 4–6. The only external proof chain still unchecked in the metric argument is **BGT §§4–9 together with Goldbring 2010**.
