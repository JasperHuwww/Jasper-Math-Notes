# Round 2: negative results, dead routes and corrections

Scope tags as in README.md. A "dead route" means the stated *method* cannot work
as formulated; it never means the theorem is false.

## A. Corrections of the round-1 archive (round-1 files left unchanged)

**C1 (round-1 for-ramsey §1(c) door (ii) is void).** Round 1 proposed the target
CVaR↑_{1/4}(Q) < 4(.18838) − .60 ≈ .1535, i.e. the top quarter of Q-scores having
conditional mean below .1535. This is impossible for a trivial reason [PROOF]: the
conditional mean of the top δ-fraction of any random variable is at least its mean,
and E Q ≥ 1/3 − o(1) in the half regime. Hence door (ii) is closed; of the three
doors listed in round 1 only (iii) — a genuinely new constraint violated by the
±3/5 two-point law — remains. Do not pursue (ii).

**C2 (deletion duality CE-1 needs hypotheses for its converse).** Round 1 stated
the duality C_T = Σ_h min(H_h,(m_h−T)_+) as if it characterised survival. Per
ramsey/tip-costs.md §1 (checked here at sketch level [LOCAL PROOF]): the bound
(C_T−B)_+ ≤ s(B) and s(B)=0 ⇔ B ≥ C_T are exact; the asymptotic converse
liminf s/M>0 ⇔ liminf C_T/M>δ needs a FIXED δ∈(0,1) and max_h m_h=o(M); for δ=0 it
is false (tips with m_h=H_h=T+1, T→∞). Any round-1 sentence using the duality for
δ=0 or for multiplicities comparable to M is withdrawn.

**C3 (marked label-square threshold ≈ .9092 superseded).** ramsey/label-cycles.md
treats every fixed positive common label density under its assumptions; the round-1
calibration discussion around .9092 (for-ramsey §4, optimization/) is historical.

**C4 (exceptional-label-graph density target superseded at quadratic count).**
In the regime N = O(n²) the round-1 target "exclude the locally saturated
exceptional label graph" is superseded by ordinary-scarcity.md, *conditional on the
metric-group argument* audited in metric-proof-audit.md. Outside N=O(n²) (e.g.
N=o(n³)) the round-1 discussion still applies.

## B. Round-2 dead routes and obstructions

| id | statement | status | source |
|---|---|---|---|
| N-O | Random partial Latin square (p=c/n, conflicts deleted): dense, ν=O(1/n), Ω(n³) triangles, only O(n^{v−e}) copies of any (v,e). Arguments using only density + ν=o(1) + a dense triangle list give Ω(n^k) copies only if v−e ≥ k; no count-preserving recursion of the 64-cell type reaches deficiency 3. | [PROOF] (B; lead checked expectation count; octahedron-quotient enumeration is B's finite exhaustive check) | configuration-recursion.md, Prop O |
| N-coll | Identifying a single ν-pair of the (70,64) diagram gives a linear (69,64) with no (7,4); N cannot replace ν there. | [DATA, exact] | configuration-recursion.md |
| N-tensor | Tensor hosts Z_r⊗P with ν_P→0 have ν→0, shadow energy at rank ≤ n/r and N ≥ c n² r. Top-scale (single-chart) arguments are blind to quotient structure; spectral escaping-rank conditions cannot contradict ν=o(1) (products realise them). Products cannot create all-cross scarcity nor separate K₊ from K₋ (K₋^E = K₊^Q K₋^P + K₋^Q K₃^P). | [PROOF] (E; lead checked the N ≥ c n² r count) | independent-audit.md §3 |
| N-cal | "ν ≥ c ⇒ Ω(n³)" would resolve Solymosi's nonabelian group question; the metric route should only claim ω(n²). | calibration, not impossibility (E) | independent-audit.md |
| N-609 | Rectangle-parity test of item 609 is dead: positive-density all-negative families exist (C5); all-negative realisable iff per-row-pair column graphs bipartite with cocycle-consistent bipartitions, so density ≤ 1/2 per row pair (E Lemma 2); 2-regular six-cycle configurations never force a cross-class +1 (C8); C2 Cauchy–Schwarz criterion needs conditional independence of s,s′ given (b,b′), which the host law lacks (only given (t,u)). | [PROOF] (C, E) | signed-rectangle-obstructions.md, independent-audit.md |
| N-cert | Bounded odd-dependence (rectangle) certificates are the wrong currency: odd K_{2,t} chains force only a 1/t fraction; F₂^k Cayley models satisfiable for k ≤ 4; local search violation ≈ .07–.13 for k=5–7. | [PROOF]+[DATA] (C) | signed-rectangle-obstructions.md |
| N-corner | Fixed-z removal with two genuinely moving masks implies the corners theorem; Behrend gives Φ(ε) ≤ ε^{2+Ω(log 1/ε)}; no polynomial version. (One moving mask: polynomial, M₀ ≥ M₁⁵/64.) | [PROOF] (D) | quantitative-removal.md §4.2–4.3 |
| N-grid | Every fixed grid norm of a cut residual is o(1); grid norms cannot see the missing sixth cross or escaping ranks. | [PROOF] (D) | quantitative-removal.md §5 |
| N-KL | Kelley–Lyu slice removal and quasirandom-group corners results do not transfer (density 1/n objects; tetrahedral count is not a 3-variable cylinder intersection). arXiv 2411.02702 is withdrawn/subsumed by 2504.07006. | [LIT] (D) | quantitative-removal.md §3 |
| N-moving | Weighted-glue convexity (Lemma R / item 615) does not extend to non-product selectors or moving strips (consistent with progress 621's moving-strip obstacle). | [PROOF] (D) | quantitative-removal.md N5 |
| N-dhj | No direct pigeonhole proof of the k=4 metric case avoiding DHJ in the unstable branch was found (needs progression structure = long products). Failure of a strategy only. | [INSTINCT]/audit (A) | metric-proof-audit.md §5 |

## C. Items found NOT to be gaps (to prevent re-litigation)
- Metric chain: tolerance 10⁻¹⁵ is absolute; no error accumulation in long words; local
  BGT applies to the class local group; arbitrary-lift paragraph correct (A, E).
- Triangle splitting: all 815 collision pairs justified (B, independent verifier).
- Item 619 arithmetic and units (.47⁵/84 conversion) correct (F, lead).
- Item 616 cross-class bound (C, full re-derivation).
