# Independent audit: `ramsey/paper.tex`, Theorem 7.1 route (two-coloured STS, k ≥ 4)

Agent E, round 2, 2026-12-29. I read the source files directly. I consulted the authors' `audit.md` and `progress.md` only for orientation. The verdicts below are my own. Finite computations are **data, not proof**.

Files audited: `ramsey/paper.tex` §§1–4 (statements and Lemma 2.1 only), `many.tex` (Lemmas glue, tight, triangles, projectionfan; Prop. projection only as used), `two.tex`, `flags.tex`, `forest.tex`, `clusters.tex`, `growing.tex`. **Not audited:** Theorem 1.1 and Theorem 1.2 (density and three-colour), `bias.tex` (Corollary bias, which Theorem growing case 2 uses), Lemma 3.x partition/regularity machinery.

## 1. Statements

* **Thm 1.3 (`thm:unified`).** Fix 2 ≤ t < r and k ≥ 3. There exist η, δ > 0 such that for n large, every 2-coloured partial S(t,r,n) covering ≥ (1−η) of the t-sets has ≥ δ n^{t+1} monochromatic sets of k distinct blocks spanning ≤ (r−t)k+t+1 points, each with exactly t−2 common points. Proof routing (`growing.tex`, end): k=3 uses Goodman directly. For k ≥ 4, r = t+1 uses Thm 7.1 (`thm:two`). For r ≥ t+2 it uses the corollary in `growing.tex`, which goes Thm growing case 1 → Prop. projection → **Gishboliner–Solymosi Lemma 2.1** (external).
* **Thm 7.1 (`thm:two`), explicit form (eq. fixedcount).** η is the fraction of *ordered* pairs, diagonal included, that no block covers. N is the number of monochromatic unordered sets of k distinct triples on ≤ k+3 points. For k ≥ 4, n ≥ 96k^5 and η ≤ 1/(144k), we have N ≥ n^3/(192k^4). A complete STS has η = 1/n ≤ 1/(144k) automatically when n ≥ 96k^5. So the README claim for complete STS follows from (fixedcount).
* The sets are arbitrary sets of k triples. They need not be connected.

## 2. Architecture of the Thm 7.1 proof (as I reconstruct it)

1. **Goodman with completion** (`clusters.tex`, proof of thm:two). Assign every missing ordered pair, diagonal included, to blue. Then the probability that a random ordered triple is monochromatic is exactly 3D'/2 − 1/2, where D' = E[d_R² + d_B'²] ≥ 1/2. Deleting the missing pairs loses ≤ 3η. **This is the only place where the colouring, i.e. two classes covering almost every pair, is used. It is used essentially.** The rest is a one-colour statement.
2. **Ordered-triangle identity.** n³T = 6|H| + 2Σ_angles j(a), where j is the number of joins (loose triangles) at an angle. The monochromatic-angle count is A ≤ n³D'/8 − 3M/2.
3. **One-colour key lemma, Lemma `strict`.** For any linear triple system, Σ_a j(a) ≤ (2 − 1/(3k))A + 2kX + (2 + 1/(3k))Y, with X = C(k,2)N_k + (k−2)|H|/2 and Y = C(k−1,2)(2k−5)(k−2)|H|. Without k-configurations the mean join count is strictly below 2.
4. Combining 1–3: (1/(24k) − 3η)n³ ≤ M/k + 4kX_* + 5Y_* ≤ k⁴n² + 2k³N.

Calibration (my own, exact): in a 2-coloured complete STS(n), let A = number of monochromatic angles and L = number of monochromatic loose triangles. Then

  3L = 6A − n(n−1)(n−3)/4  (checked exactly in 176 random cases, `k4_goodman.py`),

and A ≥ n(n−1)(n−5)/16, so the mean of j over monochromatic angles is at least 2 − 8/(n−5). Consequences:
* **k = 4 is elementary.** A non-extendible angle has j ≤ 1, because two joins already give a (7,4)-configuration. So N_{(7,4)} ≥ n(n−1)(n−13)/288. Lemma `strict` and the forest are not needed here.
* **k = 5 is exactly the boundary.** A non-extendible angle has j ≤ 2, and the mean is ≥ 2 − o(1). Lemma `strict` is exactly the needed strict improvement.
* **For 5 ≤ k ≤ 8 the forest machinery is vacuous.** Lemma fan gives that E ≥ −1 forces m ≥ 8 blocks. So every tight component with < k ≤ 8 blocks has E ≤ −2, and no arrows are drawn. Arrows, Lemma forest and Lemma cover matter only for k ≥ 9.

This answers the sanity point about Wu–Peng. A single class at density 1/2 can be (7,4)-free, but then its triangle density T is small, and Goodman forces the complementary class to carry T ≥ 3D'/2 − 1/2 − T_other. The proof never uses density of one class alone.

## 3. Step table

| # | Step (file, label) | Verdict | Notes |
|---|---|---|---|
| 1 | Ordered triangle identity, `lem:angle` second part (paper.tex) | VERIFIED | Each block gives 6 ordered triangles. Each loose triangle gives 6, and 3L = Σj. |
| 2 | Lemma `glue` (many.tex) | VERIFIED | The restricted order inherits a nonnegative excess. |
| 3 | Lemma `tight`: exceptional angles ≤ C(k,2)N + (k−2)\|H\|/2 | VERIFIED | Frequent-block greedy. The span is preserved by glue (h ≥ 1). The last prefix sharing one block costs ≤ 1 point. |
| 4 | Lemma `triangles`: L ≤ A − m + 1 for tight K | VERIFIED | The charging at the latest block gives p ≤ i+j−1. The intersection points of opposite pairs are distinct. Finite check: no violation in > 3000 tight components. |
| 5 | Lemma `projectionfan` (r=3 case): 3L−2A = Σ_{t=3}1 − Σc_e; Σ_e(t−2) ≤ d_z−2 | VERIFIED | The projected graph is a forest (glue on both sides). Star plus transversals uses sparsity. |
| 6 | Lemma `fan` (two.tex): E ≤ m−p−6, m+2p ≤ C(p+3,2); E ≥ 0 ⇒ m ≥ 9; (also E ≥ −1 ⇒ p ≥ 3, m ≥ 8) | VERIFIED | Internal/private point count, given that every block lies in a loose triangle for m ≥ 3. |
| 7 | Lemma `birth` (flags.tex): E = Q − D − 3Z, Z ≥ 1 | VERIFIED | Count ≤ 2 by tightness. Bijection between count-2 angles and fans (the last block of a fan is a spoke). 3F = B + 2C + 4Q. Per-type tally 1 + fans − j ∈ {0, −1 (D), +1 (Q)}. Finite check: identity holds in every tight component tested (sparse and ambient, > 1500 components). |
| 8 | j_i = 1 + h − f_i + o_i, and ambient joins = H_K joins | VERIFIED | Every covering block forms a loose triangle with two triangle blocks, so it lies in H_K. |
| 9 | Score/weight table, eq. (incidence) | VERIFIED | Exhaustive over all 64 (f,o) patterns (`table_check.py`). The table matches the paper entry by entry. Per-angle score sums equal j−2 for j=1,2,3,4. |
| 10 | Eq. (sidepairs) 2X − 4Q ≤ Y + 2D | VERIFIED | Goodness ⇒ h=1 in the new triangle b,C_{i1},C_{i2}. The only possible covered leaf pair is z_{i1}z_{i2}. Otherwise the triangle is a Y-triangle, or the angle C_{i1}C_{i2} is diagonal with j=2 (D). The new triangle determines the transversal and spoke, so the map is injective. A D-angle lies in exactly 2 triangles. The z_ij are fresh by sparsity of 6 blocks on 9 points. |
| 11 | Lemma `leafcost`: E ≤ −2Z + Σ_T(g(T)−1)_+ | VERIFIED (from 7, 9, 10) | Algebra: 3E ≤ 3Σ − 6Z. Finite check: no violation. |
| 12 | Lemma `closures` (forest.tex) | VERIFIED | Induction deleting the private last block. Strictness: no block of T can be inserted first into the 5-block tight family. |
| 13 | Lemma `forest`: arrows form a forest, no multi-edges | VERIFIED | Over F₂ the space has dim 3. A tight I containing two arms but not T has rank exactly 2 (kernel = r₁+r₂+r₃ of T). Two triangles give two independent kernel vectors, a contradiction. Cycle argument: the maximal closure has two out-arrows, and the closure stays in the plane. Each step was checked by hand. Finite check: arrows acyclic in all ~1300 sparse families (up to 11 arrows, component E up to 8). |
| 14 | Cor. `deficit`: Σ_{K∈C}E(K) ≤ −2 | VERIFIED (from 11, 13) | Special case C = all components: **every finite sparse linear triple system with ≥ 1 angle has 3L − 2A ≤ −2.** Adversarial greedy maximisation never exceeded −2, and −2 is attained. |
| 15 | Lemma `cover` (clusters.tex): E ≥ −1, tight ⇒ every angle-cover has ≥ 5 blocks | VERIFIED | Full case analysis checked: 4 concurrent / 3 concurrent with transversal / 3 concurrent without / no concurrent triple, a=4,5,6. In the equality case L ≤ 14 forces m=8, p ≤ 3, and a private-point block gives L ≤ 12 < 13. Finite check: brute-force minimum cover ≥ 5 in > 900 components with E ≥ −1 (all runs combined). |
| 16 | Lemma `jump` (single insertions + three-triple step; v(P) ≤ \|P\|+3, glue-type bound) | VERIFIED | Fresh-point counting b=1,2 impossible; b=3 gives a loose triangle on fresh points. The first-stage analysis covers all cases (2, 3 or 4 retained blocks). Terse: the three-triple step should be stated to happen only when no S-block has 2 points in the current family. That condition makes the x_i fresh w.r.t. P, which the 4-block case needs. |
| 17 | Lemma `fill` | VERIFIED subject to 15 | Minimal tree. Leaf case 1 builds within the remaining union. Leaf case 2: two source leaves each have ≥ 5 exclusive blocks (Lemma cover), so the remaining union is ≤ t−6. |
| 18 | Thm `clusters` (a): \|U\| < k | VERIFIED subject to 17 | The k-family contains an angle of a regular source, contradicting regularity. |
| 19 | Thm `clusters` (b): clusters of positive slack carry ≤ Y member angles | VERIFIED | There are 2k−5 groups (t, t=m or t<m), and each infrequent root has ≤ k−2 designations. Frequent-root greedy: a share of ≥ 2 blocks preserves slack by Lemma jump. A share of only the root below size k forces t = m, so the attached family is a whole union of slack ≥ 1. The final share costs ≤ 1 point. One root partner always lies outside (k−1 distinct partners, < k blocks). |
| 20 | Lemma `strict` | VERIFIED subject to 3, 14, 18, 19 | A_*+2E_* = 3F_*−3Z_* ≤ 6u (fans ≤ 2u−3 by star sparsity). Unmarked tight cluster: the ambient arrow target lies in the closure, so it is a vertex of the same cluster and the selection hypothesis holds in F=U. So E_* ≤ −2, and A_*+3kE_* ≤ 6u−6k+4 < 0. Marked: ≤ 6k² charged to one marked angle. Positive slack: ≤ 1+6k per angle. Dividing by 3k gives the stated bound exactly. |
| 21 | Goodman with completion; mono-angle count n³D'/8 − 3M/2 | VERIFIED | Exact formula P(mono) = 3D'/2 − 1/2 for any symmetric colouring with loops. Exact finite check of the triangle count against the shadow-degree formula in 4 colour biases × STS(7..31) (`ambient.py`). |
| 22 | Final algebra and constants (eq. fixedcount) | VERIFIED | (1/(24k)−3η)n³ ≤ M/k + 4kX_* + 5Y_*. Use 4k·C(k,2) ≤ 2k³, 5b(2k−5)(k−2) ≤ 5k⁴, 1/k + 2k(k−2) ≤ k⁴ (k ≥ 4), M ≤ n²/6. With η ≤ 1/(144k) and n ≥ 96k⁵: 2k³N ≥ n³/(48k) − n³/(96k), so N ≥ n³/(192k⁴). For k=4: n ≥ 98304, N ≥ n³/49152 (the elementary bound above is far stronger). |
| 23 | Distinctness / span of counted sets | VERIFIED | N counts unordered sets of k distinct blocks. All constructions add blocks as sets (present blocks are skipped). Each monochromatic set has one colour, so N_R + N_B = N with no double count. |
| 24 | Link reduction to general t (r = t+1) | VERIFIED (qualitative) | k blocks through a common point span 2k+1 > k+3 points, so the link is recovered. No explicit constants are claimed. |
| 25 | Thm 1.3, r ≥ t+2 branch via Prop. `projection` | REQUIRES EXTERNAL VERIFICATION | Uses GS (arXiv 2606.25931) Lemma 2.1, an unrefereed preprint. I did not check it against the PDF. The surrounding algebra of Thm growing case 1 (sparsification, h ≤ r²−r+1 independent of k, large-k range) checks out. |
| 26 | Thm growing case 2 / Cor. bias | UNRESOLVED (not audited) | Depends on `bias.tex`. It is not on the Thm 7.1 route. |

**First gap/error found: none on the Theorem 7.1 route.** I found no invalid inference. Several steps are terse but repairable without new ideas: the three-triple step condition (row 16), and the phrase "closures in F use all two-point insertions" applied in the ambient H (row 3). A referee would want Lemmas `cover`, `jump`, `fill` and Thm `clusters` written out at about three times the length. These are the steps where an error could hide in a case I reconstructed differently.

## 4. Finite experiments (data only)

All scripts are in this folder. They need only the standard library and are run as `python3 -I <script>`.
* `table_check.py`: exhaustive check of the leafcost table (64 patterns). No violation, and the table is reproduced exactly.
* `check_components.py 1 3000`: random two-point growth families (sparse by construction), m ≤ 16. Checks the birth identity, leafcost, lem:fan, L ≤ A−m+1, and total E ≤ −2. No violation. Maximum total E = −2.
* `adversarial.py 7 300`: greedy maximisation of total E. Maximum −2, attained. Also checks the forest property, arm angle ∉ source, and min cover ≥ 5 for E ≥ −1. No violation.
* `adversarial2.py 3 250`: greedy maximisation of the largest component E (up to 8), m ≤ 22, plus the paper's examples. The 9-block example has components (A,L,E) = (24,16,0), (3,1,−3). The 11-triple example has (31,21,1), (3,1,−3), (1,0,−2)×2, total −6. The chains {i,i+2,i+3} have E = −3 and A = 3m−6. No violation of total E ≤ −2, forest, or cover ≥ 5 (667 E ≥ −1 components). Up to 11 arrows.
* `ambient.py 5`: Stinson hill-climb STS(n) for n ∈ {7,…,31}, colourings with p ∈ {.5,.5,.3,.1}. Per-tight-component lemmas hold in 932 components of the non-sparse ambient colour classes. The Goodman triangle count is exact.
* `k4_goodman.py`: exact identity 3L = 6A − n(n−1)(n−3)/4, 176 cases.

These tests cannot reach Lemma `strict` itself in a meaningful way, because Y ~ k⁴|H| dominates for small n. The cluster/transfer section (rows 16–20) is supported only by hand verification.

## 5. Novelty boundary

* **Shapira–Tyomkyn, arXiv 1910.13546 (abstract checked):** two colours, all r ≥ 4; c colours, r ≥ r₀(c). r = 3 is not covered (round-1 frontier note, row 13). The local Thm 7.1 is the r = 3, c = 2 case with Θ(n³) counts and explicit constants.
* **Gishboliner–Solymosi, 2606.25931 (abstract):** a one-colour density theorem, threshold 2(k−2)/(3(k−1)) for r = 3. It states no Ramsey or counting results. It is not sufficient for two colours, since a colour class has density ≥ 1/2, below 2(k−2)/(3(k−1)) for k ≥ 5. The paper uses its Lemma 2.1 only on the r ≥ t+2 branch.
* **Santos–Tyomkyn, 2508.09841 (abstract):** density > 4/5 for triples. Its abstract states no Ramsey result.
* **Füredi–Ruszinkó:** grid-free constructions only. They are irrelevant to the Ramsey claim.
* **Wu–Peng (zenodo 25067086) / half-cap:** a one-colour 1/3 shadow bound and the tripartite equality model. Thm 7.1 does not use them. It is a different, two-colour Goodman-plus-strict-mean argument.
* **Caveat on what is new:** the k = 4 two-colour STS statement follows in a few lines from Goodman (§2 calibration). It may be folklore, and a write-up should not present it as the main novelty. The substantive new content is Lemma `strict`, i.e. mean j ≤ 2 − 1/(3k) without (k+3,k)-configurations, which handles k ≥ 5. Its forest/F₂-rank part matters only for k ≥ 9. Finding no prior hits is not evidence of originality. The full ST PDF text could not be extracted here (binary PDF). Their remarks after Thm 1.3 on r = 3 should be re-read before any priority statement.

## 6. Recommendations

1. In `two.tex`, add the elementary k = 4 remark and the k ≤ 8 vacuity of arrows. This exposes where the difficulty really is (k = 5 boundary, k ≥ 9 forest).
2. Expand Lemma `jump` (state the three-triple trigger condition) and Lemma `cover` (tabulate cases).
3. Promote the clean corollary "sparse linear triple system ⇒ 3L − 2A ≤ −2" as a standalone lemma with its own proof. It is the finite heart of the argument and is easy for a referee to test.
4. Before any external use, verify GS Lemma 2.1 from the PDF (r ≥ t+2 branch of Thm 1.3) and audit `bias.tex`.
