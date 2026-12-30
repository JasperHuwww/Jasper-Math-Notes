# Property Q for admissible sequences: the growth threshold is exp(Θ(√j)) (Erdős #1102; van Doorn–Tao Thms 4, 6, 7)
JasperHuwww notes, 2026-12-24. Status: [PROOF] (elementary: CRT + Brun–Bonferroni with exact interval counts). Not posted.
Source read as data: van Doorn–Tao, arXiv 2512.01087v2 (Acta Arith. 2026), §§1, 5 (scratchpad ext/vdt). The erdosproblems.ai wiki for
E1102 records no later improvement.

## Definitions (vdT Def. 1.1)
- A is admissible if for every prime p some class b_p (mod p²) contains no element of A.
- A has property Q if for infinitely many n, n + a is squarefree for every a ∈ A with a < n.

## Known (vdT)
- Thm 4: admissible A with a_j ≥ exp(Cj/log j) for infinitely many j has property Q.
- Thm 6: there is an admissible A ⊂ SF without Q, with a_j ≥ exp(c√(j/log j)). Equivalently |A ∩ [x]| ≍ (log x)² loglog x.
So the threshold for |A ∩ [x]| was known to lie in [log x loglog x, (log x)² loglog x].

## Theorem Q*
There is an absolute c > 0 (c = 1/(200e³) works) such that: if A is admissible and |A ∩ [1,x]| ≤ c (log x)² for arbitrarily
large x, then A has property Q. In particular a_j ≥ exp(C√j) for infinitely many j (C = c^{−1/2}) suffices.
Against vdT's Thm 6 alone, the threshold for |A ∩ [x]| is in [c(log x)², C(log x)² loglog x]. Theorem Q† below removes the loglog,
so the growth threshold is exp(Θ(√j)).

**Regular variant.** If, for all large j, a_j − a_{j−1} ≥ a_j^{1/2+δ} and j ≤ c δ² (log a_j)², then for all large j there is
n ∈ (a_{j−1}, a_j) with n + a_i squarefree for all i < j. vdT's Thm 5 needs a_j ≥ exp(5j/log j) and a gap a_{j−1}^{10/11}.

## Proof
Let x be large with j := |A ∩ [1,x]| ≤ c (log x)², and A_x = A ∩ [1,x].
Parameters: z = (1/5) log x, W = ∏_{p≤z} p² = x^{2/5+o(1)}, z2 = (log x)³, z3 = x^{1/20}.
By admissibility and CRT pick b with A ∩ (b mod p²) = ∅ for all p ≤ z. Let 𝒩 = {n ∈ (x/2, x] : n ≡ −b (mod W)}.
For n ∈ 𝒩 and a ∈ A_x:
 - for p ≤ z: n + a ≡ a − b ≢ 0 (mod p²);
 - for p > √(2x): n + a ≤ 2x < p².
So n is good (n + a ∈ SF for all a ∈ A_x, in particular for all a < n) iff n ∉ F_p := {−a mod p² : a ∈ A_x} for every
z < p ≤ √(2x). Let ω_p = |F_p| ≤ j and u_p = ω_p/p² ≤ j/z² ≤ 25c ≤ 1/2. Also
  κ := Σ_{z<p≤z2} u_p ≤ (1+o(1)) j/(z log z) ≤ 6c log x / loglog x,   Π := ∏_{z<p≤z2} (1 − u_p) ≥ e^{−2κ} = x^{−o(1)}.
**Exact counts.** For distinct primes p_1, …, p_k ∈ (z, √(2x)] and classes c_i mod p_i², CRT gives
#{n ∈ 𝒩 : n ≡ c_i (p_i²) ∀i} = x/(2W d²) + θ with |θ| ≤ 1, where d = ∏p_i. No level-of-distribution input is needed.

**Step 1 (Brun on (z, z2]).** Events E_{p,c} = {n ≡ c (p²)} for p ∈ (z, z2], c ∈ F_p. Events at the same p are disjoint. Take
m odd with m ≥ max(e³κ, 3) (so that m+1−κ ≥ 2). Bonferroni gives
  #{n ∈ 𝒩 avoiding all E_{p,c}} ≥ Σ_{k≤m} (−1)^k Σ_{|S|=k} N_S ≥ (x/2W)(Π − e_{m+1}(u)) − T_m,
where S runs over sets of events at distinct primes and T_m ≤ (j π(z2) + 1)^m is the total count of such S.
Also e_{m+1}(u) ≤ (eκ/(m+1))^{m+1} ≤ e^{−2(m+1)} ≤ e^{−2κ}e^{−4} ≤ Π/8. The alternating tail is bounded by its first term,
since e_{k+1} ≤ e_k κ/(k+1) < e_k for k ≥ m. (Re-verified 2026-12-24.)
**Step 2 (relative union on (z2, z3]).** For each such p and c ∈ F_p, the even (m+1)-term Bonferroni upper bound gives
#{n ∈ 𝒩 : n ≡ c (p²), avoids step-1 events} ≤ (x/(2Wp²))(Π + e_{m+2}) + T_{m+1} ≤ (9/8)Π x/(2Wp²) + T_{m+1}.
Summing over p > z2 and c: ≤ (9/8)Π (x/2W) · 2j/(z2 log z2) + j π(z3) T_{m+1} = o(Π x/2W) + j π(z3) T_{m+1}.
**Step 3 (p > z3).** #{n ∈ 𝒩 : n ≡ −a (p²) for some a ∈ A_x, z3 < p ≤ √(2x)} ≤ j(x/(2W z3) + π(√(2x))) ≤ x^{0.55+o(1)} + x^{0.5+o(1)}.
**Count.** log T_{m+1} ≤ (m+2)·5 loglog x ≤ (e³κ + 4)·5 loglog x ≤ 30e³ c log x + O(loglog x), so T_{m+1} ≤ x^{0.15+o(1)}.
Hence
  #good n ≥ (7/8 − o(1)) Π x/(2W) − x^{0.2+o(1)} − x^{0.55+o(1)} ≥ x^{0.6−o(1)} > 0.
So some n ∈ (x/2, x] has n + a ∈ SF for all a ∈ A_x ⊇ A ∩ [1, n−1]. Letting x → ∞ along the given sequence gives infinitely many n. ∎

Regular variant: same proof with 𝒩 ⊆ (a_{j−1}, a_j), x = a_j, A' = A ∩ [1, a_{j−1}], z = (δ/4) log x (W = x^{δ/2+o(1)}),
z3 = x^{δ/10}. Step 3's j π(√(2x)) term needs |𝒩| ≥ x^{1/2+δ/2−o(1)}, which is the gap hypothesis. u_p ≤ 1/2 needs j ≤ z²/2.

## Remarks
- Where vdT lose: they sieve only by the union bound for p > (log x)/10, which caps j at log x loglog x. The extra factor log x
  comes from treating (z, z2] by Brun's sieve. Exact interval counts make the level-of-distribution issue disappear (compare
  Thm 10, where random halves needed Lemma RS).
- The remaining loglog x is the same Brun loss as in Konyagin's lower bound (log row 121): the sifting limit β_κ ≍ κ.
- The counterexample side is now closed too: see Theorem Q† below. The gap of row 134 was an artefact of interval blocks.

## Theorem Q† (sharpness) [PROOF]
There is an admissible A ⊆ SF without property Q such that |A ∩ [1,x]| ≪ (log x)² for all large x, i.e. a_j ≥ exp(c√j) for all
large j. This improves vdT's Thm 6 (exp(c√(j/log j))). With Theorem Q*:
  **the growth threshold for property Q among admissible sequences is a_j = exp(Θ(√j)).**
Precisely: a_j ≥ exp(C√j) infinitely often ⇒ Q; but some admissible A ⊆ SF with a_j ≥ exp(c√j) for all large j fails Q.

*Construction.* Let x_{k+1} = x_k² and y_k = (1+ε) log x_k, so that ∏_{q≤y_k} q² = e^{2θ(y_k)} > x_{k+1}. Let A = ∪_k B_k with
B_k ⊆ (x_k/2, x_k] ∩ SF such that
  (Cov) for every prime q ≤ y_k, B_k meets every nonzero class mod q².
*No Q.* Let n ∈ (x_k, x_{k+1}]. Every a ∈ B_k satisfies a < n. If n ≢ 0 mod q² for some q ≤ y_k, then by (Cov) some a ∈ B_k has
a ≡ −n (q²), so n + a ∉ SF. Otherwise ∏_{q≤y_k} q² | n, which is impossible since that product exceeds x_{k+1} ≥ n. So no n > x_1 works.
*Admissible.* A ⊆ SF avoids 0 mod p² for every p.
*Size.* If |B_k| ≪ (log x_k)², then |A ∩ [1,x]| ≤ Σ_{i≤k+1} |B_i| ≪ (log x)² for x ∈ [x_k, x_{k+1}] (geometric sum).

*Building B_k with |B_k| = O(y²), y = y_k, x = x_k.* Partition the primes ≤ y into groups G:
 - a small group G_0 = {p ≤ P_0}, with P_0 an absolute constant;
 - for dyadic (P, 2P] ⊆ (P_0, y], subgroups G with Q_G := ∏_{q∈G} q² ≤ x^{1/4}. Each dyadic range needs ≤ 1 + 8P/log x ≤ 10
   subgroups, since θ(P,2P] ≈ P and P ≤ y ≈ log x.
For each group G put L_G = C_G (max_{q∈G} q)², with C_G = 4 for the large groups and C_0 = 4π(P_0) + 4 for G_0.
 1. Shift. Choose s ∈ Z/Q_G and let I_G = {i ∈ [0, L_G) : i + s ≢ 0 (mod p²) for all p ∈ G}. Claim: s can be chosen so that for
    every q ∈ G and c ≢ 0 (q²) some i ∈ I_G has i + s ≡ c (q²).
    For (q, c) the candidates are i_l = i_0 + l q², 0 ≤ l < C_G (with i_0 ≡ c − s mod q²); candidate l dies iff p² | i_l + s
    for some p ∈ G∖{q}.
    - G_0: prime p kills at most C_0/p² + 1 candidates, so at most C_0 Σ_p p^{−2} + π(P_0) < 0.46 C_0 + C_0/4 < C_0 die.
      This is deterministic, for any s.
    - Large G ⊆ (P, 2P]: as p² > C_G, each p kills at most one l, and given s mod q² the residues s mod p² (p ≠ q) are independent
      and uniform (CRT). So P(all C_G die) ≤ (Σ_{p∈G} p^{−2})^{C_G} ≤ (2/(P log P))^4. The expected number of dead (q,c) is
      ≤ 8P³/log P · (2/(P log P))^4 < 1 for P > P_0, so a good s exists.
 2. Lift. For each i ∈ I_G pick t ∈ [x/(2Q_G), x/Q_G] with e_i := i + s + tQ_G squarefree.
    - For p ∈ G: e_i ≡ i + s ≢ 0 (p²).
    - For p ∉ G with p ≤ √x: one forbidden class of t mod p² (p ∤ Q_G). The bad t number ≤ Σ_p (T'/p² + 1) ≤ 0.46 T' + 2√x/log x < T'
      for T' = x/(2Q_G) ≥ x^{3/4}/2.
    - For p > √x: e_i ≤ x < p².
    So e_i ∈ (x/2, x] ∩ SF and e_i ≡ i + s (mod q²) for q ∈ G, which gives (Cov) for G.
 B_k = ∪_G {e_i : i ∈ I_G}, so |B_k| ≤ Σ_G L_G ≤ C_0 P_0² + Σ_{dyadic P} 10 · 4 · (2P)² ≪ y² ≪ (log x_k)². ∎

## Why both earlier gaps were artefacts
- vdT Thm 4: union bound only, instead of Brun on (z, log³x].
- vdT Thm 6 / my interval attempt: a random set, or an interval ∩ SF, pays a coupon-collector loglog, because a candidate dies with
  probability ≍ 0.45 from ALL primes. Grouping primes so that a candidate can only die from primes of its own group (rate
  1/(P log P)), with lifts handling the rest via a free CRT parameter, removes it.

## Proposition A (size of admissible sets, vdT Thm 7 upper bound) [PROOF]
A(x) := max{|A ∩ [1,x]| : A admissible} (OEIS A083544). vdT prove √x/log x ≪ A(x) − 6x/π² ≪ x^{4/5}, the upper bound via the
large sieve for square moduli.
**Claim.** A(x) − 6x/π² ≪ x^{2/3}.
*Proof.* A(x) = max over classes (b_p) of #{n ≤ x : n ≢ b_p (mod p²) ∀p}. Fix (b_p). For squarefree d let C_d be the CRT class
mod d² with n ≡ b_p (p²) for all p | d. Selberg's Λ² sieve: for λ_1 = 1 and λ_d = 0 for d > D,
  #survivors ≤ Σ_{n≤x} (Σ_{d: n∈C_d} λ_d)² = Σ_{d1,d2≤D} λ_{d1}λ_{d2} (x/[d1,d2]² + r_{d1,d2}),  |r| ≤ 1 (exact interval count).
The optimal Selberg weights (density g(p²) = 1/p²) give main term x/G(D), with G(D) = Σ_{d≤D} μ²(d) ∏_{p|d} 1/(p²−1) and |λ_d| ≤ 1.
Since G(∞) = ∏_p (1 + 1/(p²−1)) = ζ(2) and G(∞) − G(D) ≪ Σ_{d>D} d^{−2} ≪ 1/D, the survivor count is
≤ 6x/π² + O(x/D) + D². Take D = x^{1/3}. ∎
Remarks.
- The large sieve pays Q⁴ for the spacing of fractions a/q². Selberg uses only the exact level-x interval counting, so it pays D².
  Any upper-bound sieve of level D' is blind to primes p > √D', which carry density ≍ 1/(√D' log D'). So x^{2/3} is the natural limit
  of level-type arguments (x/√D' = D').
- Lower-bound heuristics: every "one overlap per prime" construction (all APs b_p + p²Z through a common point, or fractional-part
  choices ⌊x/p²⌋) gains O(1) per prime, i.e. √x/log x. Pairwise overlaps beyond that are capped by the claim. The truth is probably
  near √x·polylog [INSTINCT], so 2/3 vs 1/2 is open.

## Proposition A′ (lower bound for A(x)) [PROOF]
**Claim.** A(x) − 6x/π² ≥ (12/π² − o(1)) √(xk)/log x with k ≍ log x/loglog x, i.e. ≫ √x/√(log x · loglog x).
This improves vdT's √x/log x by √(log x/loglog x).
*Construction.* Let q_1 < q_2 < … be the primes and let k be maximal with M_k := ∏_{j≤k} q_j² ≤ x/k. Then θ(q_k) ≈ k log k ≈ ½ log x,
so k ~ log x/(2 loglog x). Put P = √(x/k) and
  A := {n ≤ x : r² ∤ n for every prime r ≤ P}.
*Admissible.*
 - p ≤ P: A misses 0 mod p².
 - P < p ≤ √x: an AP b + p²·j with 1 ≤ b ≤ p² meets [1,x] only for j ≤ ⌊x/p²⌋ ≤ k − 1, since x/p² < k. By CRT choose b mod M_k
   with b + j p² ≡ 0 (mod q_{j+1}²) for j = 0..k−1. Since M_k ≤ x/k < p², b can be taken in [1, p²]. Every element of [1,x] in this
   class is divisible by some q_{j+1}² with q_{j+1} ≤ q_k ≪ P, so it is not in A.
 - p > √x: A ⊆ [1,x] misses the class x+1 mod p².
*Size.* |A| = SF(x) + T, where T counts n ≤ x with no small square factor but q² | n for some prime q > P. Two such q would give
q²q'² > (x/k)² > x, so q is unique and T = Σ_{P<q≤√x} #{m ≤ x/q² : r² ∤ m ∀ r ≤ P} ≥ Σ_{P<q≤√x} SF(x/q²).
SF(y) = 6y/π² + O(√y), and Σ_{q>y} q^{−2} ~ 1/(y log y). Hence T ≥ (6/π²)(2√x/log x)(√k − 1)(1+o(1)) − O(√x log k/log x).
Walfisz gives SF(x) = 6x/π² + O(√x e^{−c(log x)^{3/5−ε}}). ∎
*Limits of this method.* For prime p, the k points b + jp² need covering classes mod r² (one class per r): primes r ≤ √k cover
≤ Σ(k/r² + 1) ≈ 0.45k points, and the rest need ≥ 0.55k distinct primes, so the modulus is e^{(1.1+o(1))k log k}. So k ≍ log x/loglog x
is optimal for "small-square kills + CRT", up to constants. A random-start count gives the same order (the large deviation costs
e^{−ck log k}), so the earlier independence heuristic (row 137, k ≍ log x) was wrong. Getting ≫ √x needs genuine overlaps among
medium-prime APs (a 1-D Kakeya-type incidence problem). The upper bound x^{2/3} matches the pair-incidence count N² = NL at scale
y = x^{1/3}, where N = y/log y APs each have length L = x/y².
Now √x/√(log x loglog x) ≪ A(x) − 6x/π² ≪ x^{2/3}.

## k-free analogues (remarks, same proofs) [PROOF-level, routine]
Let A_k(x) be the maximum of |A ∩ [x]| over A avoiding one class mod p^k for every p.
- Upper (Selberg Λ² as in Prop A): the main-term deficit is Σ_{p>D} x/p^k ≍ x/(D^{k−1} log D) and the error is D², so
  A_k(x) − x/ζ(k) ≪ x^{2/(k+1)}.
- Lower (as in Prop A′, CRT over the first k′ primes with ∏ q_j^k ≤ x/k′, so k′ ≍ log x/loglog x): with P = (x/k′)^{1/k},
  A_k(x) − x/ζ(k) ≫ x^{1/k} k′^{1−1/k}/log x.
- Property-Q threshold for k-free translates: a_j = exp(Θ(j^{1/k})) (Q* with u_p = j/p^k, j ≤ c(log x)^k; Q† with groups ∏ q^k ≤ x^{1/4}
  and L_G = C_G(max q)^k).

## Method comparison with van Doorn–Tao, and what it suggests (2026-12-24)
| bound | vdT mechanism | where vdT loses | our mechanism | barrier we stop at |
|---|---|---|---|---|
| Q sufficiency | W-trick for p ≤ (log x)/10, then a UNION BOUND over p > (log x)/10 | union bound needs forbidden mass κ = Σ j/p² < 1, so j ≲ log x loglog x | Brun–Bonferroni on (z, log³x] with EXACT CRT interval counts (no level loss), so only e^{−κ} > x^{−small} is needed | single-prime covering: u_p = j/z² < 1 at z ≈ log x, i.e. j ≲ (log x)² (sharp by Q†) |
| Q counterexample | RANDOM A with density C log n loglog n/n; covering all classes mod p² (p ≤ log x) is coupon collector | coupon collector: p² log p² samples per prime gives the extra loglog | STRUCTURED covering: one interval of residues of length 4P² covers every class mod q² for all q ∈ (P,2P] at once; a random shift s kills only in-group candidates; a lift t sieves the rest | none (matches Q*) |
| A(x) upper | large sieve for square moduli: error Q⁴ from the spacing of a/q² | analytic spacing loss (Q⁴, even Zhao's Q³ gives only 3/4) | Selberg Λ² with exact interval counts: error D², deficit x/D | level: primes > x^{1/3} are invisible; beyond this is pair incidences (row 139) |
| A(x) lower | random n mod ∏_{p≤√x} p²; gain = mass of primes whose AP misses [1,x] | only primes > √x are made redundant | make primes p ∈ (P, √x] redundant too: their whole AP is inside the small-square-killed set (CRT covering) | Jacobsthal-type covering length k ≍ log x/loglog x (≈ Erdős's squarefree-gap construction, E0208) |
Common pattern: each improvement replaces a random/averaged step by EXACT CRT structure. Each stops where the structure would need
a modulus > x (CRT exactness lost) or where the sieve level runs out.
Insights:
1. #1102 is settled because its true obstruction is LOCAL (covering at the single prime p ≈ log x). Cumulative sieve mass was a proof
   artifact. Heuristic principle: threshold ≈ (largest prime the local structure can handle)², here z² = (log x)².
2. The same principle applied to #1109 gives f(N) ≈ u², where u is the largest prime for which halves are affordable
   (2^{−π(u)} ≥ N^{−θ}), so u ≍ log N loglog N and f ≈ (log N loglog N)², the row-49 conjecture. Known (log N)² loglog N vs conjectured
   (log N loglog N)² is EXACTLY the Q*-vs-vdT gap ("exact counts beyond the sieve level"), but in #1109 the local structure (halves up to
   u) has ∏ p² = N^{Θ(loglog N)}, beyond CRT exactness. That is why Q*'s trick does not transfer, and it is precisely the missing lemma of
   rows 141/144.
3. Q asks for ONE new element compatible with A; #1109 asks for MANY mutually compatible elements. The pairwise constraint turns a
   sieve problem into an independent-set problem on the bad-sum graph, which is why the #1102 tools only reach loglog-level
   questions in #1109.
4. Both open directions for A(x) (beyond x^{2/3} above, beyond A′ below) reduce to ONE adversarial-CRT incidence question: how often can
   CRT solutions (of b_p and b_q, or of covering assignments j ↦ q_j) be < x simultaneously, compared with random? Hub configurations
   give N incidences per scale. Conjecture K (≲ N polylog excess per dyadic scale) would give A(x) − 6x/π² = x^{1/2+o(1)}.
   Per prime, the relevant quantity is a Jacobsthal function for square moduli along APs with CONSISTENT class choices.

## Shared-classes question: numerics and a parameter-free model (2026-12-23)
Question (row 154): with ONE class per square modulus shared by all primes, how much can the excess A(x) − 6x/π² be?
1. Best-response optimiser (code/bestresp.py: each prime in turn takes the class mod p² that minimises its new removals;
   alternating sweeps). It beats the annealer (row 145). Excess/√x, all seeds = 1:
   | x | 8000 | 32000 | 128000 | 512000 | 2.05e6 | 8.19e6 |
   |---|---|---|---|---|---|---|
   | excess | 50.6 | 106.3 | 202.3 | 416.3 | 821.3 | 1609.2 |
   | /√x | 0.566 | 0.594 | 0.566 | 0.582 | 0.574 | 0.562 |
   Flat at ≈ 0.57√x over three decades, roughly 3.5× Prop A′'s rigorous construction value at equal x.
2. Where the gain comes from (x = 128000, compared with 5 random configurations):
   - No hubs. Multiplicities are 1:42561, 2:7003, 3:405, ≥4:14, versus random 42890/6820/424/9. The only high-multiplicity
     points (13, 6) are boundary artefacts at n = 8, 9, where primes with x/p² < 2 park their single point.
   - The extra overlaps are pairs (s, q) with SMALL s ∈ [2, 31] and large q, mostly beyond sieve level (sq > √x). So each large
     prime's AP is laid partly on points that small squares already removed: A′'s mechanism, extended from full covering
     to PARTIAL covering.
   - The background variance along an AP of length k (sd of class counts) is ≈ 0.55 k^{1/4}, the Poisson-λ model with
     λ ≈ δ k Σ_{r>√k} 1/r² ≈ 1.2√k/log k, NOT binomial (sd ~ √k). Small r with r² ≤ k contribute deterministically.
3. Model (code/model.py, NO fitted parameters): a prime q with AP length k = x/q² saves s(k) = min(δk, t* − λ_k), where t*
   is the q²-trial maximum of a Poisson(λ_k) count, i.e. P(Pois(λ_k) ≥ t*) = 1/q², and δ = 6/π². Summing over primes:
   | x | 1e4 | 1e5 | 1e6 | 1e7 | 1e8 | 1e10 | 1e12 | 1e15 |
   |---|---|---|---|---|---|---|---|---|
   | model/√x | 0.595 | 0.586 | 0.566 | 0.544 | 0.529 | 0.481 | 0.448 | 0.403 |
   | model/(√x/√(L·LL)) | 2.69 | 3.11 | 3.41 | 3.64 | 3.88 | 4.09 | 4.29 | 4.46 |
   It matches the optimiser to within about 3% on 1e4–1e7. Asymptotically the dyadic sum is dominated by k ≈ log x/loglog x,
   where t* ≈ log x/log(log x/λ). So the model is ≍ √x/√(log x loglog x) (A′'s order), with a slowly converging constant.
   The observed flatness is PRE-ASYMPTOTIC: t*/λ stays O(1) at accessible x, so per-prime saving looks like c·log x.
4. Information-budget heuristic for the UPPER side [HEURISTIC]: each prime has log(p²) nats of freedom, and t extra
   coincidences beyond λ cost ≈ t log(t/λ) nats. Hubs cost ≈ log x per unit saved (for p ~ √x), so they never pay. This
   predicts Conjecture A*: A(x) − 6x/π² ≍ √x/√(log x loglog x), i.e. Prop A′ is sharp up to constants. Caveat: the
   heuristic treats the background as random. A designed background (algebraic correlations in p² mod r²) is exactly
   what it cannot rule out, and the optimiser explores only one-prime-at-a-time moves.
5. Barrier for proving the upper bound: the sub-configuration b_r = 0 (r ≤ y) asks, for each q, for the longest AP
   b + jq² of y-non-squarefree numbers. Pointwise bounds of order log x would be far beyond the squarefree-gap results
   (Filaseta–Trifonov-type x^{1/5}; Erdős #208 territory). So an upper-bound proof must use averaging over q (Σ_q of max
   discrepancies), not pointwise control.

## Rich-point identity and the x^{2/3} barrier as an incidence problem (2026-12-23)
Notation: a configuration is b_p mod p² for each prime p ≤ √x, with R_p = (b_p + p²Z) ∩ [1,x] and A = [1,x] \ ∪R_p
(WLOG maximal). For n ≤ x, P_n := ∏{p : n ∈ R_p} (squarefree, with primes ≤ √x). n is RICH if P_n > √x.

**Identity [PROOF].** For every configuration,
   |A| = 6x/π² + Σ_{n ≤ x, P_n > √x} F⁺(P_n) + O(√x),   where F⁺(P) := Σ_{m | P, m > √x} μ(m).
Proof. Σ_{m|P_n} μ(m) = 1[P_n = 1], and P_n = 1 forces n to be poor (P_n ≤ √x). So |A| = Σ_{n poor} Σ_{m|P_n} μ(m) =
Σ_{m ≤ √x} μ(m)(N(m) − Rich(m)), with N(m) = #{n ≤ x : m | P_n} and Rich(m) = #{n : m | P_n, P_n > √x}. For m ≤ √x,
N(m) counts one class mod m² in [1,x], so N(m) = x/m² + θ_m with |θ_m| < 1. Hence Σ_{m≤√x} μ(m)N(m) = x Σ_{m≤√x} μ(m)/m² + O(√x)
= 6x/π² + O(√x). Finally Σ_{m≤√x} μ(m)Rich(m) = Σ_{n rich} Σ_{m|P_n, m≤√x} μ(m) = −Σ_{n rich} F⁺(P_n), because the full divisor
sum vanishes for P_n > 1. ∎
- Numerical check (code/richid.py, x = 128000): excess − Σ F⁺ = 13.3 (best-response configuration) and −9.7 (random); √x = 358.
- Readings:
  - a point covered by exactly 2 primes p, q with pq > √x has weight +1;
  - a "hub" of t primes with all pairwise products > √x has weight t − 1;
  - A′ and the optimiser's gain are exactly 2-rich points (s small, q large): in the best-response configuration, 149 of the
    189 weight units are 2-rich points with s ≤ 31.
- Truncated variant [PROOF, same argument]: sieving only by primes ≤ D gives excess ≤ O(x/(D log D) + √x) + W_D, where W_D is
  the rich sum built from primes ≤ D. The trivial bound W_D ≲ #{pairs p, q ≤ D} = D²/log²D recovers Prop A (x^{2/3}).
  So **the x^{2/3} barrier is exactly the trivial count of beyond-√x coincidences among primes ≈ x^{1/3}.**
- Kakeya-type core problem K_{1/3}: for primes p ∈ (Y, 2Y], Y ≈ x^{1/3}, put L ≈ Y/log Y APs of differences p² and length
  k ≈ x/Y² ≈ Y in [1,x]. Their overlap M = Σ|R_p| − |∪R_p| is trivially ≤ min(L², Lk) ≈ Y²/log², and any two APs share ≤ 1 point.
  Beating x^{2/3} needs M ≤ Y^{2−δ} (plus polynomial weight control: for P with all primes > x^ε, |F⁺(P)| ≤ ω(P)^{1/(2ε)}).
- Numerics (code/kakeya.py, best-response maximising M, x = Y³ or Y^{2.8}): random configurations give M ≈ 0–1; optimised
  gives M/L = 1.80, 1.93, 1.72, 1.38, 1.77 for Y = 40, 80, 160 (x = Y³) and Y = 60, 120 (x = Y^{2.8}), against L²/2 = 50–420.
  Each prime can anchor one point on another AP for free; a second coincidence costs about (1/3)log x of freedom.
  Conjecture K_{1/3}: M ≤ L·x^{o(1)}.
- Why standard tools fail [PROOF of the failure]: the dual large sieve with spacing 1/Y⁴ gives #intersecting pairs ≤ Y³/log
  (worse than trivial Y²). Even the conjectured square-moduli large sieve (N + Q³) only gives Y²/log, the trivial bound. Large-sieve
  arguments are blind to the "distinct points" structure that rules out hubs.

### Quantitative Conjecture K_θ (coincidence budget) [HEURISTIC + numerics]
Primes p ∈ (Y, 2Y] with Y = x^θ, 1/4 < θ ≤ 1/2. Each class b_p carries log p² ≈ 2θ log x nats of freedom. Making two given
APs R_p, R_q meet costs log(p²q²/x) ≈ (4θ − 1) log x nats, since the chance is x/(p²q²). A hub of t primes costs ≈ (2t − 1/θ)θ log x
for weight t − 1, which is worse per unit, so hubs do not pay. Budget count: (#shared points) · (4θ−1) ≤ L · 2θ, i.e.
   **K_θ: M_Y ≤ (2θ/(4θ−1) + o(1)) · L_Y**   (M_Y = Σ|R_p| − |∪R_p|, L_Y = #primes in (Y, 2Y]).
Numerics (code/kakeya2.py, best response maximising M, best of 2 seeds):
| θ | 0.455 | 0.400 | 0.357 | 0.333 | 0.300 | 0.278 |
|---|---|---|---|---|---|---|
| L | 135 | 47 | 29 | 29 | 15 | 10 |
| optimised M/L | 1.01 | 1.38 | 1.59 | 2.14 | 2.53 | 3.00 |
| predicted | 1.11 | 1.33 | 1.67 | 2.00 | 2.99 | 5.00 |
The match is within ~10% for θ ≥ 1/3. For θ ≤ 0.3, L is too small (M ≤ C(L,2)/L) and greedy search is weak.
Consequences, if K_θ holds uniformly for θ ≥ 1/4 + ε:
- mid/large mutual coincidences contribute Σ_Y O(L_Y) = O(√x/log x) to the rich sum;
- the excess is then dominated by small–large 2-rich points, i.e. the Poisson partial-covering mechanism (rows 155–156),
  which gives Conjecture A*.
- In particular K_{1/3} with any bound M ≤ Y^{2−δ} (far weaker than K_θ) already beats x^{2/3} via the truncated identity,
  provided the polynomial weight control for |F⁺| is added.
Unified picture: the excess is a maximum-weight "coincidence graph" problem. Each prime pays for its coincidences out of
log p² nats, and an edge (p, q) beyond sieve level costs log(p²q²/x). Cheap edges are pairs with pq just above √x. These are
exactly the small–large pairs used by A′. That is why A′'s mechanism wins and mid–mid coincidences are negligible.

**CORRECTION to K_θ (2026-12-23, after basin-hopping, code/kakeya_bh.py).** At θ = 1/3, basin-hopping gives
M/L = 1.92, 2.24, 2.41, 2.45 for Y = 60, 100, 160, 250 (L = 13, 21, 29, 42), slowly increasing. The budget count above
omitted the entropy of choosing WHICH partners to meet: there are L ≈ Y/log Y candidate partners, each meeting with
probability ≈ 1/(5Y). The corrected heuristic: one prime's best degree d solves d·log(d/λ) ≈ log p², with λ = expected degree
≈ x/(Y³ log Y). This gives
- θ > 1/3: λ = Y^{−(3−1/θ)}/log Y → 0, so d → 2θ/(3θ−1) = O(1);
- θ = 1/3: d ≍ log Y/loglog Y (slowly growing; consistent with the data);
- θ < 1/3: λ → ∞ and ordinary random overlaps dominate. The relevant quantity is then M − E[M_random].
**Revised Conjecture K (weak form):** M_Y − E M_Y^{rand} ≤ L_Y · Y^{o(1)} for all 1/4 < θ ≤ 1/2. The constant 2θ/(4θ−1) above
is only a small-Y fit. The consequences listed above (mid–mid contribution negligible; A* governed by small–large
coincidences) are unchanged, since they only use M_Y ≤ L_Y Y^{o(1)}.

## Interval reformulation and the low-height theorem (2026-12-23)
**Reformulation [PROOF, CRT].** A(x) = max_{N ∈ Z} #{ j ∈ (N, N+x] : p² ∤ j for all primes p ≤ √x }.
(Given classes b_p, take N' ≡ b_p mod p² for all p ≤ √x. Then n ∉ b_p + p²Z for all p ⇔ p² ∤ (n − N') for all p; set j = n − N'.
Conversely each N gives classes. Primes p > √x are free since p² > x.) vdT's random-n lower bound is this with N random.
So A(x) − 6x/π² is the largest possible excess of "√x-squarefree" numbers in an interval of length x, at ANY height. The
problem is periodic with period W = ∏_{p≤√x} p² = e^{(2+o(1))√x}, so heights up to W matter.
**Low-height theorem [PROOF].** If 0 ≤ N ≤ x^{3/2} (or symmetrically −x^{3/2} − x ≤ N < −x), then
#{j ∈ (N, N+x] : p² ∤ j ∀p ≤ √x} = 6x/π² + O(√x + N/x).
Proof. Möbius over squarefree √x-smooth d: Σ_d μ(d) T_d with T_d = #{j ∈ (N,N+x] : d² | j}.
- For d ≤ √x: T_d = x/d² + O(1). This gives 6x/π² + O(√x) (including the tail Σ_{d>√x} x/d² ≪ √x).
- For d > √x: |Σ μ(d)T_d| ≤ #{(d,s) : d > √x, s ≥ 1, d²s ∈ (N, N+x]}. For fixed s, d runs over an interval of length
  ≤ min(√(x/s), x/(2√(Ns))), and d > √x forces s < 1 + N/x. Summing: ≤ 2√x·√2 + N/x + 1.
- So excess(N) ≪ √x + N/x. ∎
(With the identity of row 158: the rich points ARE the j divisible by d² with d > √x.)
**Meaning.** Any configuration beating C√x must have CRT height N ≥ x^{3/2−o(1)}; A′'s configuration has height ~e^{c√x}.
Classical squarefree-in-short-interval results (Filaseta–Trifonov-type, which need interval length H ≥ N^{c}) would push the
"harmless" range to N ≤ x^{C} for a fixed C [LIT-dependent, not checked]. The open regime is x^{C} ≤ N ≤ e^{2√x}: short
intervals (length x) at super-polynomial heights, where no squarefree-distribution method applies. Conjecture K is a statement
about integers with two large square prime factors p²q² (p, q ~ x^{1/3}) in intervals of length x at such heights.

## A route below x^{2/3}: 3-star reduction to a configuration-free moment lemma (2026-12-23)
Setting: primes in (Y, 2Y], L ≈ Y/log Y, x = Y³ (θ = 1/3), APs R_q = {β_q + i q² : 0 ≤ i < k_q} (β_q ∈ [1, q²], k_q ≤ Y),
M = Σ_n (m(n) − 1)_+.
**Step 1 (3-stars) [PROOF].** For each point n with m(n) ≥ 2, call each prime through n a "sharer" at n. Let d'_p be the
number of distinct shared points on R_p. Then Σ_p d'_p ≥ M. Each triple of distinct shared points on R_p has three distinct
partner primes q₁, q₂, q₃ (a partner meets R_p only once). So
   L·C(M/L, 3) ≤ Σ_{triples {q₁,q₂,q₃}} c(q₁,q₂,q₃),
where c = #{p : R_p meets R_{q₁}, R_{q₂}, R_{q₃} at three DISTINCT points}.
**Step 2 (configuration-free bound) [PROOF].** Let n_j = β_j + i_j q_j² (j = 1, 2, 3) be the three points, with p² | n₁ − n₂ = a p²
and p² | n₁ − n₃ = b p². Here 0 < |a|, |b| < Y and a ≠ b by distinctness. Reducing mod q₂² and q₃²:
   a p² − i₁ q₁² ≡ β₁ − β₂ (mod q₂²),   b p² − i₁ q₁² ≡ β₁ − β₃ (mod q₃²).
Define Φ(p, a, b, i) := (a p² − i q₁² mod q₂², b p² − i q₁² mod q₃²) on p ∈ (Y,2Y] \ {q's}, 0 < |a|, |b| < Y, a ≠ b, 0 ≤ i < Y.
Let mult(Δ) = |Φ⁻¹(Δ)|. Then c(q₁,q₂,q₃) ≤ mult(Δ_{β}), with Δ_β = (β₁ − β₂, β₁ − β₃). **mult depends only on the primes, not
on the configuration.**
**Step 3 (Hölder) [PROOF].** Σ_T max_Δ mult_T ≤ |T|^{1−1/r} (Σ_T Σ_Δ mult_T^r)^{1/r}.
**Lemma M (open; numerically supported).** For fixed r, Σ_{triples T} Σ_Δ mult_T(Δ)^r ≪_{r,ε} L³ Y^{4+ε}.
(Heuristic: the r-th moment counts r-tuples with equal images, i.e. 4r variables against 2(r−1) congruences mod ~Y², so
the expected count is Y⁴ up to constants. Extra solutions come only from small linear relations among squares of 5 primes,
which geometry of numbers controls (Davenport/Minkowski): a lattice in Z^{3r} of determinant ~Y^{4(r−1)}, with excess only
when ≥ 2 successive minima are small, i.e. two independent tiny relations among prime squares, which are rare.)
**Consequence [PROOF given Lemma M].** M³/(6L²) ≲ L³ Y^{4/r+ε}, so M ≲ L^{5/3} Y^{4/(3r)+ε} ≤ Y^{5/3 + 4/(3r) + ε}.
With r = 5 this is ≤ Y^{1.94}, i.e. weak K at θ = 1/3 with δ = 1/15 − ε; as r → ∞ it gives M ≲ Y^{5/3+ε}.
**To finish A(x) ≪ x^{2/3−δ'}** (via the truncated identity with D = x^{1/3+η}), three things remain:
(i) a bilinear version for two scales Y₁ ≠ Y₂ with Y₁Y₂ ≥ x^{2/3−δ}; Step 2 is identical with p, q's in different ranges;
(ii) a weight lemma: Σ_{rich n} |F⁺(P_n)| ≤ x^{o(1)}(M_mid + √x), using |F⁺(ST)| ≤ 2^{ω(S)} poly(ω(T)) and Σ_n 4^{ω(S_n)} ≪ x
     for the small-prime part (sieve-level, exact counts);
(iii) Lemma M itself.
Numerics for Lemma M (code/multcheck.py, 3 random triples per Y):
| Y | 30 | 45 | 64 |
|---|---|---|---|
| L | 7 | 10 | 13 |
| max mult | 4, 4, 4 | 5, 4, 3 | 6, 5, 6 |
| Σ mult⁵ / Y⁴ | 3.4, 1.7, 3.4 | 2.8, 3.0, 1.1 | 5.6, 2.1, 8.5 |
| Σ mult / Y⁴ | 0.52 | 0.62 | 0.62 |
The maximum stays at most 6 while the trivial bound is ~Y. The 5th moment is O(Y⁴), possibly with log growth.
**Status of Lemma M (2026-12-23).**
- Required strength: with k-stars, Hölder needs moment order r > 2(k − 1). So k = 3 needs r ≥ 5. Cherries (k = 2) are useless,
  since pairs of primes genuinely have Θ(L) common-neighbour opportunities at θ = 1/3. Larger k needs larger r.
  Equivalent pointwise target: max_Δ mult_T(Δ) ≤ Y^{1−3δ} for all but L^{3−δ''} triples T.
- r = 2 [SKETCH, LIT to verify]:
  - Diagonal: L⁴·4Y³ ≈ L³Y⁴/log Y.
  - p = p′ off-diagonal: free (a, b, i) times #{(q₁,q₂,q₃,p,α,β,u) : αp² − uq₁² = mq₂², βp² − uq₁² = m′q₃²}. Using the conic bound
    N_{a,b,c}(B) ≪ τ(abc)(1 + B|abc|^{−1/3}) for primitive zeros of ax² + by² + cz² [Heath-Brown/Browning-type; exact
    reference not yet checked] gives Σ N ≪ Y^{3+ε} and Σ N² ≤ L·Y^{3+ε}, hence ≪ Y^{7+ε}.
  - p ≠ p′: lattice counts in (a, a′) with short vectors controlled by the same conic bound, giving Σ N₁ ≪ Y^{3+ε} on average.
    Σ N₁² still needs a quaternary analogue.
  - Overall r = 2 looks provable with standard tools, but it is too weak.
- r ≥ 5 is the real gap. It is a counting problem for a system of 8 linear equations in 15 small variables, 8 auxiliary
  multipliers and 5 + 3 prime variables. The heuristic says diagonal dominance up to Y^ε. A proof would need a
  multi-dimensional geometry-of-numbers induction with control of "two independent tiny relations among prime squares".

## Literature check for the r = 2 sketch of Lemma M (2026-12-23)
[LIT, read in Browning, "The density of rational points on a certain singular cubic surface", arXiv math/0404245, §2.1]
- Lemma 1 (Heath-Brown, Lemma 3 of his cited paper): for h ∈ Z³, #{w ∈ Z³ : Σ h_i w_i = 0, |w_i| ≤ W_i} ≤ 4 + 12π W₁W₂W₃ / max|h_i|W_i.
- Lemma 2 (Browning; Heath-Brown's "density of rational points on curves and surfaces", Thm 2, is the version with g = 1 and d₃
  in place of 2^ω): for g, h ∈ Z³ (nonzero entries) with g₁g₂g₃ squarefree,
  #{w : Σ g_i h_i w_i² = 0, |w_i| ≤ W_i} ≪ (1 + sqrt(W₁W₂W₃ D³ / |h₁h₂h₃|)) · 2^{ω(h₁h₂h₃)},
  where D = gcd(h₁h₂, h₁h₃, h₂h₃)·∏gcd(g_i, h_jh_k). (Primitive solutions are presumably meant; check the original before
  relying on the exact normalisation.)
- CORRECTION to row 164: I had written "τ(abc)(1 + B|abc|^{−1/3})". The verified shape is a square root, (1 + sqrt(B³D³/|abc|))·2^ω.
  For the r = 2 count both shapes give the same total Σ_{|a|,|b|,|c|≤Y} ≪ Y^{3+ε}, so the r = 2 sketch is unaffected.

## Function-field toy model: the x^{2/3} barrier is SHARP at degree 1 (2026-12-23)
Model (q odd). In F_q[T], the "interval of length x" is V = {f : deg f < 3} ≅ F_q³ (so x = q³). We sieve by P² for the
primes with |P| ≤ √x, i.e. P = T − α, α ∈ F_q. Then R_α = {f ∈ V : (T−α)² | N + f} is an affine line with direction
v_α = (T−α)². CRT makes every line with that direction realisable. Count(N) = q³ − |∪R_α| = q³ − q² + M, where M = Σ_n (r(n) − 1)₊.
The sieve-density main term is q³(1 − q^{−2})^q = q³ − q² + q/2 + O(1).
**Theorem FF1 [PROOF].** max_N Count(N) = q³ − q² + ⌊q²/4⌋. So the excess is ⌊q²/4⌋ − q/2 + O(1) ≍ x^{2/3}.
- *Upper bound (Mantel).* Build a graph G on the q lines: at each point n with r(n) ≥ 2, join the lines through n by a path,
  using r(n) − 1 edges. Then |E(G)| = M. G is triangle-free:
  - Two lines meet at most once, so a triangle would need three lines meeting pairwise at three distinct points.
  - Three such lines lie in a common plane.
  - The directions v_α = (α², −2α, 1) lie on the smooth conic v₁² = 4v₀v₂ (char ≠ 2). A plane's direction space is a line of P²,
    which meets the conic in ≤ 2 points. Contradiction.
  Mantel's theorem then gives M ≤ ⌊q²/4⌋.
- *Construction.* Split F_q = A ⊔ B. Take N ≡ −P (mod P²) for P = T − α, α ∈ A, and N ≡ +Q (mod Q²) for α ∈ B.
  For P ∈ A, Q ∈ B, the point f = PQ/(Q − P) has degree 2, and Q − P is a nonzero CONSTANT, hence a unit. It satisfies
  f − P = P²/(Q−P) and f + Q = Q²/(Q−P), so f ∈ R_P ∩ R_Q.
  Geometrically, all lines lie on the hyperbolic quadric disc(f) = 1, with A and B the two rulings. Every 2-rich point has r = 2, so M = |A||B|.
- Numerics (code/ffq.py): for q = 5, 7, 11, 13, 17, 19 the construction gives M = 6, 12, 30, 42, 72, 90 = ⌊q²/4⌋. Best-response
  hill-climbing from random starts finds exactly the same maximum. Random configurations have M ≈ 2–9.
**Degree d [PROOF of the lower bound].** Sieve by the degree-d primes, with x = q^{3d} (q³ for d = 1).
- Within each coset {P + c : c ∈ F_q}, split the irreducibles into A/B and use N ≡ ∓P (mod P²). Each A–B pair meets at
  PQ/(Q−P), of degree 2d < 3d. So M ≥ Σ_cosets ⌊k_c²/4⌋ ≈ q^{d+1}/(4d²) ≈ L^{1+1/d} (L ≈ q^d/d).
- In terms of x: M ≈ x^{(d+1)/(3d)}. That is x^{2/3} at d = 1, √x at d = 2, and below √x for d ≥ 3.
- Checked for d = 2 (code/ffq2.py): q = 5, 7, 11 give M = 5, 14, 66, equal to the prediction Σ⌊k²/4⌋, with all multiplicities ≤ 2.
**Lessons for Z [INSTINCT, but well-founded].**
1. No argument that is "purely incidence-geometric" (lattices, CRT, pair/triangle/K_{s,t} counting with generic sizes) can
   beat x^{2/3}: in the degree-1 model the trivial pair count is sharp.
2. The extremal mechanism is that differences of primes are UNITS. Over Z the units are ±1, and the analogous configuration
   (N ≡ −Kp mod p² on A, N ≡ +Kq mod q² on B, meeting at Kpq/(q − p)) needs (q − p) | K. Those meeting points spread over heights
   ≍ K Y²/(q − p), so only one difference class fits in an interval of length Y³. This gives M = O(L), not L².
   Z behaves like "q = 2 units, d → ∞", which is consistent with weak K and with M ≈ L^{1+o(1)}.
3. Lemma M must therefore use integrality. In the degree-d model, prime squares live in a (2d+1)-dimensional F_q-space, so any
   2d + 2 of them satisfy a relation with CONSTANT (i.e. "small") coefficients. Lemma M's heuristic, "small linear relations
   among prime squares are rare", is exactly what fails at small d. Over Z the corresponding rank is unbounded.
4. In Z there is no Mantel/KST obstruction either: for any two primes p, p′, each third prime q has ~1 opportunity to meet
   both at distinct points, so K_{2,t} with t ≍ L is locally possible. Weak K over Z is a global-entropy statement.
Open toy problems: an upper bound M ≪ L^{1+1/d+o(1)} in degree d for d ≥ 2 (a Guth–Katz-type question for the d-flats P²·Poly_{<d}
in F_q^{3d}); and the fixed-q, d → ∞ regime as the faithful analogue of Z.

## Degree-2 function-field model: weak K holds; x^{2/3} is beaten (2026-12-23)
Setting. q an odd prime. V = {f : deg f < 6} ≅ F_q⁶ (x = q⁶). The primes are monic irreducible P of degree 2, so |P| = q² = x^{1/3}
(this is the θ = 1/3 scale). L = (q² − q)/2. R_P = c_P + P²·V₁ (V₁ = polys of degree ≤ 1) is a 2-flat, and two flats meet in ≤ 1 point.
**Numerics first.**
- Best response (code/ffq2br11.py) gives M/L ≈ 3.0 (q = 5), 2.4 (q = 7), 3.1–3.25 (q = 11), with max multiplicity 3.
  This is integer-like (Z basin-hopping gave 2–2.5).
- The algebraic coset construction (≈ q/8 · L) only wins for q ≳ 25.
**Theorem FF2 [PROOF; the two nondegeneracy facts are machine-checked witnesses, see below].** For every N, M(N) ≤ C q^{11/3}
with C absolute (q large). Equivalently M ≪ L^{11/6} ≈ x^{11/18}, compared with the trivial L² ≍ x^{2/3}.
Proof.
1. *3-stars.* As in the Z argument, Σ_P C(d′_P, 3) ≤ Σ_T c(T), where c(T) = #{p ∉ T meeting R_{q₁}, R_{q₂}, R_{q₃} at three
   distinct points}. If p is counted, then n₁ = c_{q₁} + i q₁², n₂ = n₁ − a p², n₃ = n₁ − b p² with a, b, i ∈ V₁ and a, b ≠ 0, so
   Δ_T := (c_{q₁} − c_{q₂} mod q₂², c_{q₁} − c_{q₃} mod q₃²) = M_p(a, b, i).
   Here M_p : F_q⁶ → F_q⁸ is LINEAR, with columns (R₂p², 0), (R₂Tp², 0), (0, R₃p²), (0, R₃Tp²), and the i-columns
   (−R₂q₁², −R₃q₁²), (−R₂Tq₁², −R₃Tq₁²). R_j denotes reduction mod q_j².
2. *Fixed span.* The i-columns span a 2-dimensional subspace I that does not depend on p. If M_p has rank 6 and Δ ∈ I, the unique
   preimage has a = b = 0, which is excluded.
3. *Good triples.* Call T good if (i) M_{p₀}(T) has rank 6 for some p₀, and (ii) ∩_{j≤6} Im M_{p_j}(T) = I for six fixed
   full-rank p_j. Write p = T² + uT + v.
   - For Δ ∉ I, (ii) gives some p_j with Δ ∉ Im M_{p_j}. Then some 7×7 minor of [Δ | M_p] is a nonzero polynomial in (u, v).
     It has degree ≤ 8, since only four columns depend on p, each with entries quadratic in (u, v).
     By Schwarz–Zippel, ≤ 8q points p have Δ ∈ Im M_p.
   - For Δ ∈ I, only rank-drop p count. These are zeros of a nonzero 6×6 minor of degree ≤ 8, so there are ≤ 8q of them.
   - Hence **c(T) ≤ 8q for every good T and every configuration.**
4. *Bad triples.* Conditions (i) and (ii) are non-vanishing of fixed minors (rank 34 for the 40×36 stacked system) whose entries
   are polynomials of degree ≤ 4 in the six coefficients of T. A single witness T₀ makes the minor polynomial nonzero, so by
   Schwarz–Zippel there are ≤ C₀ q⁵ bad T, each with c(T) ≤ L.
5. *Conclusion.* L·C(M/L, 3) ≤ C(L,3)·8q + C₀q⁵L, so (M/L − 2)³ ≤ 8qL² + 6C₀q⁵ ≍ q⁵. Hence M ≪ L·q^{5/3} ≍ q^{11/3}. ∎
Witnesses (code/ffrank.py, ffrank2.py):
- (i) holds for all 20 random triples at q = 5, 7, 11, 13, 31, 101 (≤ 5 rank-drop p out of q²).
- (ii) with six random p: 40/40 triples good at q = 101. With only three p, rare accidental failures occur (2/40), as expected.
- A mod-101 witness lifts to Q (rank over Q ≥ rank mod 101), so the minor polynomial is nonzero over Z. The theorem therefore holds
  for all but finitely many primes q, and directly for each q where a witness was found.
Numerics for the fibers (code/ffphi.py, q = 11): mult_T(Δ) is Poisson(λ ≈ 0.42) to three digits
(59.3M / 12.2M / 1.74M / 185K / 17K against the predicted 59.1M / 12.4M / 1.74M / 183K / 15K), the max is 5–7, and Σ mult⁵/q⁸ ≈ 5.2,
which is the Poisson value. So in this model Lemma M holds with Poisson constants. Adversarial Δ can only reach curve-fibers (≤ 8q).
**Degree-d extension [SKETCH; needs the d-analogue of (i)/(ii)].**
- M_p : F^{3d} → F^{4d} has a codim-d image, and p ranges over a d-dimensional space. Minors have degree ≤ 4d, so Schwarz–Zippel
  gives c(T) ≤ 4d·q^{d−1} for good T.
- Hence M ≲ q^{2d − 1/3}/d^{4/3}·O(1), i.e. M ≪ x^{2/3 − 1/(9d)}·poly(d). This beats the trivial L² only when q ≫ d².
**Lesson for Z (the faithful analogue is q ≈ 2, d ≈ log Y).**
- The FF proof loses the polynomial-degree factor through Schwarz–Zippel, which is fatal when q ≲ d².
- A Z-proof of weak K needs the integer analogue of "the p compatible with a non-degenerate Δ lie on a hypersurface": a
  Bombieri–Pila/determinant-method count that loses no degree factor.
- Concretely (**Lemma P**, Z): for all but L³Y^{−η} triples T, and every Δ ∉ (the i-only set),
  #{p ~ Y : Δ ∈ M_p([−Y,Y]²×[0,Y))} ≤ Y^{1−η′}. This suffices for weak K at θ = 1/3. FF2 is its degree-2 model, with
  Y^{1−η′} = 8√Y.

## Theorem FFd (degree-d function-field model) and the Z wall (2026-12-23)
**Theorem FFd [PROOF given the nondegeneracy witnesses; witnesses verified for d = 2, 3, 4 (q = 101) and d = 5 (q = 1009),
code/ffrank_d.py].** In F_q[T] with x = q^{3d} and the degree-d primes (|P| = x^{1/3}, L ≈ q^d/d), for every N,
   M(N) ≪ (1 + C_d)^{1/3} · q^{2d − 1/3} · d^{−4/3},   i.e.   M ≪_d x^{2/3 − 1/(9d)},
which beats the trivial L² as soon as q ≫ d² (times the C_d of the bad-T count).
Proof: as FF2, with M_p : F^{3d} → F^{2d} × F^{2d} (a, b, i ∈ Poly_{<d}; residues mod q_j² have degree < 2d).
- Only the 2d columns for a and b depend on p, with entries quadratic in p's d coefficients. So every (3d+1)-minor of [Δ | M_p]
  has degree ≤ 4d.
- Schwarz–Zippel on F_q^d then gives c(T) ≤ 8d·q^{d−1} for good T.
- Good T: generic rank 3d, and ∩_j Im M_{p_j} = I, the i-span of dimension d. Bad T: Schwarz–Zippel on T-space.
- (Why rank drops at all: the kernel is a relation a p² − i q₁² = j q₂² with deg a, i, j < d, a square 3d×3d system.
  It is generically nonsingular; it is a Lang–Weil-type codim-1 event.)
Reading: as d grows with q fixed (the Z-like regime) the saving x^{−1/(9d)} vanishes, because Schwarz–Zippel loses the degree
factor 4d against q. Over Z the "degree" is ≈ log Y, so this mechanism cannot be transported.

## Lemma P over Z: exhaustive worst case (code/lemmaP.py)
For a fixed triple T, the max over ALL Δ of #{p : ∃ a, b, i compatible} (exhaustive over the Φ-image):
| Y | L | T | max over Δ | λ (mean hits) | tail vs Poisson |
|---|---|---|---|---|---|
| 64 | 13 | (89,73,97) | 5 | 0.20 | Poisson-like |
| 64 | 13 | (109,67,71) | 6 | 0.41 | Poisson-like |
| 100 | 21 | (151,113,163) | 5 | 0.21 | Poisson-like |
| 100 | 21 | (199,103,107) | 7 | 0.58 | SUB-Poisson at k = 6, 7 (1544 vs 3.5K, 62 vs 290) |
No curve-like fibers (FF2 had ≤ 8√Y). The data fit max_Δ c_T(Δ) ≤ Y^{o(1)}, far stronger than the Y^{1−η} that weak K needs.

## Why Lemma P / Lemma M over Z sit at the same wall as #1109's C4 [analysis; no proof]
Reformulations tried (all equivalent, none gives a proof):
(1) the box-Bohr form for each p: ∃ i < Y with (α_p + iβ_p, α′_p + iβ′_p) mod p² ∈ [0,Y)². These are rotations on T² by Kloosterman fractions
    q₁²·\bar{q_j²}/p², i.e. incomplete sums of length Y ≈ √(modulus): the Pólya–Vinogradov/Weil threshold, with no pointwise saving;
(2) the GAP ∩ scaled-small-vector form c(T) ≤ |(𝒢 + Δ) ∩ {p²·w}|, with 𝒢 = ⟨(q₁²,q₁²), (q₂²,0), (0,q₃²)⟩_box;
(3) the ratio form b·F₁(i,k) = a·F₂(i,l), a 5-variable quadric with the extra condition that F₁/a is a prime square;
(4) graph-theoretic forms. A substructure H (v vertices, e edges = meeting points, each a distinct point) is "locally constrained"
    iff e > 2v − 3 (count: 2e − v small coefficients, e − v + 1 relations of size Y³ each, so Y^{2v−e−3} per vertex tuple).
    - Triangles, K_{2,t} and K_{3,3} are NOT constrained (Y^0 per tuple). So Mantel/KST-type arguments are unavailable over Z,
      unlike FF degree 1 (where triangles are impossible).
    - K_{3,4} (Y^{−1}) and K_{s,s} (Y^{2(2s)−s²−3}) are constrained. With Sidorenko supersaturation, the configuration-free count
      #K_{s,t}-admissible prime tuples ≪ L^{s+t} Y^{2(s+t)−st−3+ε} would give ρ ≤ Y^{(2(s+t)−3)/(st) − 1 + ε}, e.g. weak K with
      δ = 1/12 from K_{3,4} and δ → 1 as s → ∞. This is again a "many simultaneous small relations among prime squares are rare"
      statement, with (s−1)(t−1) relations.
Every route therefore needs rarity of ≥ 2–4 SIMULTANEOUS small-coefficient relations among squares of primes. The simplest case,
two relations among four prime squares, is #1109's open C4 (rows 99–106). So beating x^{2/3} in #1102 is at least "C4-hard",
consistent with the θ-barrier (both problems stall at exponent 2/3 for the same reason).
The function-field theorems FF1/FF2/FFd show the dichotomy cleanly:
- such rarity is FALSE in degree 1 (prime squares span only a 3-dimensional space), so 2/3 is sharp;
- it is TRUE and cheap (linear algebra + Schwarz–Zippel) once q ≫ d²;
- over Z it is the open problem.

## Theorem A⁺: a log-power improvement of Prop A (2026-12-23) [PROOF]
**Theorem A⁺.** A(x) − 6x/π² ≤ (C + o(1)) · x^{2/3} / (log x)^{4/3}, with C = 27/(2^{1/3} π^{4/3}) ≈ 4.66.
(Prop A gave O(x^{2/3}); vdT gave O(x^{4/5}).)
*Proof.*
- Setup. Fix classes b_p mod p². Put R_p = {n ≤ x : n ≡ b_p (p²)} and P_n = ∏{p ≤ D : n ∈ R_p}, with D ≤ √x to be chosen.
  Dropping the primes in (D, √x] only enlarges the set, so |A| ≤ Σ_{n≤x} 1[P_n = 1]. Put y = √x.
- **Parity majorant (Rosser type, β = 0).** List the primes of a squarefree d in decreasing order, d = p₁ > p₂ > … > p_r.
  Let 𝒟 = {d : p₁⋯p_m ≤ y for every ODD m ≤ r}. Then for every squarefree P,
    1[P = 1] ≤ Σ_{d | P, d ∈ 𝒟} μ(d).
  Proof: each d | P with d ∉ 𝒟 factors uniquely as e·p·f, where e ∈ 𝒟 is its longest prefix in 𝒟, the first violation
  happens at the odd length m = ω(e) + 1, and f collects the remaining smaller primes. Summing μ over f gives
  Σ_{d∉𝒟} μ(d) = Σ_{(e,p)} μ(ep)·1[P has no prime < p], and μ(ep) = −1 since ω(ep) is odd. Hence Σ_{d∉𝒟} μ(d) ≤ 0, and
  Σ_{d|P} μ(d) = 1[P=1] finishes. Brute-force check: 20000 random (P, y), 0 violations (code/rosser_check.py).
- **Shape of 𝒟.** Every d ≤ y lies in 𝒟. If d ∈ 𝒟 and d > y, then ω(d) = r is even and p₁⋯p_{r−1} ≤ y < d (an odd
  prefix > y is forbidden, and prefixes increase), so μ(d) = +1.
- **Summing over n.** Let N(d) = #{n ≤ x : n ∈ R_p ∀ p | d} = x/d² + θ_d with |θ_d| ≤ 1 (one class mod d²). Then
  |A| ≤ Σ_{d ≤ y, P⁺(d) ≤ D} μ(d)(x/d² + θ_d) + Σ_{d ∈ 𝒟, d > y} N(d)
      ≤ x∏_{p≤D}(1 − p^{−2}) + O(√x) + T,    with T = Σ_{even m ≥ 2} T_m and T_m = #{d ∈ 𝒟 : ω(d) = m, d > y, N(d) = 1}.
  The main term is 6x/π² + (6/π² + o(1))·x/(D log D).
- **Bounding T.**
  - T₂ ≤ #{q < p ≤ D primes : pq > y} ≤ π(D)²/2. This is the trivial pair count.
  - T₄ ≤ #{e ≤ y : ω(e) = 3}·π(y^{1/3}) ≪ y^{4/3}(loglog y)²/log² y = x^{2/3}(loglog x)²/log² x, because p₄ < p₃ ≤ e^{1/3}.
  - For even m ≥ 6, T_m ≤ #{e ≤ y : ω(e) = m − 1}·π(y^{1/(m−1)}), so Σ_{m≥6} T_m ≪ y^{6/5} log y.
- **Optimising D.** Take D = λ(x log x)^{1/3}. The bound is [18/(π²λ) + (9/2)λ²]·x^{2/3}/(log x)^{4/3}. The minimum is at
  λ = (2/π²)^{1/3} ≈ 0.587, which gives C = (3/2)(18/π²)/λ = 27/(2^{1/3}π^{4/3}). ∎
Numerics (code/rosser_terms.py, exact prime counts):
| x | D | deficit | T₂ | T₄ | total / (x^{2/3}/log^{4/3}) | x^{2/3} |
|---|---|---|---|---|---|---|
| 1e12 | 17757 | 3.19e6 | 1.99e6 | 2.7e5 | 4.55 | 1e8 |
| 1e18 | 2032698 | 1.93e10 | 1.14e10 | 8.8e8 | 4.53 | 1e12 |
(The best-response excess at 1e12 is presumably ≈ 0.57√x = 5.7e5. The gap from 5.4e6 is the K problem.)
Remarks.
1. This is a precise version of "the x^{2/3} barrier is the trivial pair count". Unconditionally,
   excess ≤ (6/π²)x/(D log D) + E₂(D) + E₄(D) + O(√x), with E₂(D) = #{q < p ≤ D : pq > √x, R_p ∩ R_q ≠ ∅}. Every improvement
   of E₂ below π(D)²/2 transfers directly.
2. The majorant is hub-SENSITIVE: a hub of t primes costs C(t−1, 2) in T₂, while its true weight is t − 1. So for the
   conditional theorem (weak K ⇒ x^{2/3−δ}) one must use the exact identity at points that contain only big primes,
   where the weight is F⁺ = (r − 1)₊. A hypothesis on E₂ (pairs) is FALSE in general (hubs), while M (points) is the right
   quantity. Weak K in the M-form plus Remark 1 at the mixed small/big points is the remaining engineering step.
3. k-free analogue (same proof, p^k): A_k(x) − x/ζ(k) ≪ x^{2/(k+1)}(log x)^{−2k/(k+1)}. Here T₂ ≤ π(D)²/2 with
   D ≍ (x log x)^{1/(k+1)}, against the deficit x/(D^{k−1} log D).
