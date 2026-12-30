# Attacking the G∞ obstacle: an infinite sequence with |A∩[1,N]| ≫ (ln N lnln N)² (JasperHuwww, 2026-12-24)

> **CORRECTION (2026-12-26).**
> Superseded by `rev3/Ginf-rev3.md` (public https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/952). This outline rests on the pre-repair Theorem G; its kill-everywhere design, (E)/(N) split and margins are replaced. See the correction in `post-thmGinf.md`.

Status: **OUTLINE.** §1 [PROOF]. §2–§5 are a design plus parameter checks, not verified. Not for posting.
Target: an infinite A ⊂ ℕ with a+b squarefree for all a, b ∈ A, and a_j ≤ exp(C√j/ln j). This would improve Thm 9
(note 7314: exp(C√j)) and van Doorn–Tao Thm 7 (exp(Cj/log j)). It is the constructive side of Erdős #1103 (ProofMesh L-erdos-p1103's
open node is the other direction).

## 1. Compactness reduction [PROOF]
- Suppose for every N there is a valid A_N ⊆ [1,N] with |A_N ∩ [1,M]| ≥ g(M) for all M₀ ≤ M ≤ N. Then there is an infinite valid A
  with |A ∩ [1,M]| ≥ g(M) for all M ≥ M₀.
- Proof: for each M, A_N ∩ [1,M] takes finitely many values. A diagonal subsequence N_i makes A_{N_i} ∩ [1,M] eventually constant
  for every M. Put A = ⋃ (limits). Every pair a, b ∈ A lies in some [1,M], so it is valid, and the counting conditions pass to the
  limit. ∎
- So it suffices to build, for each N, ONE finite valid set that is dense at all scales M ≤ N simultaneously.

## 2. The multiscale process
- Scales: M_0 = A₀ (a large constant) and ln M_{i+1} = K·ln M_i (K = 2, say), up to M_J ≈ N.
- Halves: independent uniform antipode-free halves B(p) for ALL odd p ≤ z(N), chosen once at the start. Write z(M) = δ₄ ln M lnln M.
- Stage 0: a fixed valid set F ⊆ [1, A₀] (e.g. Theorem G at scale A₀). We will take a union bound over all 2^{A₀} choices, which is
  a constant factor.
- Stage i ≥ 1 (universe U_i = [1, M_i]):
  - R^{(i)} = {x ≤ M_i : x ≡ 1 (4), x mod p² ∈ B(p) ∀ p < z(M_i), and x ≢ ±a (mod q²) for every earlier pick a and every
    q ≥ z(scale of a)}.
  - Run k_i = s_i/(2λ_i) double-kill steps, picking uniformly from R^{(i)} ∩ SF, with kills at all q ≥ z(M_i).
- **Validity.** Take a pick a (stage i) and a pick b (stage i′ ≥ i):
  - p < z(M_i): both lie in B(p);
  - p ≥ z(M_i): b avoided ±a, since a's kills apply to every later universe;
  - pairs within F are valid by choice of F, and F's elements kill like picks.
- **Density.** For M ∈ [M_i, M_{i+1}]: |A∩[1,M]| ≥ k_i ≍ (ln M_i lnln M_i)² ≥ K^{−2}(ln M lnln M)²·c.
- **Mass.** The total kill mass seen in universe U_J is Σ_i s_i ≈ c′·ln N·K/(K−1). Rescale c′, so the |R| lower bound is as in G.

## 3. The new difficulty and how it is controlled
Analyse universe U_j with Prop G's potentials **from time 0**, including all picks from stages i < j. A pick a from scale M_a < M_j
kills ±a mod q² for every q ≥ z(M_a). This includes:
- (i) q ∈ [z(M_a), z(M_j)): these are half-primes at U_j, and the kill removes exactly the one of ±a that lies in B(q);
- (ii) q ≥ z(M_j): greedy primes of U_j.
Split by q:
- **(E) q ≤ M_a^{0.44}: the pick law is equidistributed.**
  - Stage-i level-1 potentials give Σ_q q^{−2}U^{(i)}_q ≤ M_a^{−κ₁′} in expectation. Lemma C's Cauchy–Schwarz needs only this
    weighted average, no sup over q.
  - At half-primes the kill hits class c ∈ B(q) with probability P(a≡c) + P(a≡−c) ≈ 2/n_q, uniform over the alive B-classes.
    There is **no immunity**: earlier universes never see B(q) for q ≥ z(M_a).
- **(N) q > M_a^{0.44}: the pick law is not equidistributed, but the mass is small.**
  - Per pick, Σ_{q > M_a^{0.44}} q^{−2} ≲ M_a^{−0.44}.
  - Coherent drift on a cell C: D_C = Σ_{(a,q)∈(N)} n_q^{−1}E_{C,±a}. Cauchy–Schwarz with weights q^{−2} gives
    E D_C² ≤ κ_coh·Σ_{(a,q)} q^{−2}·E[E_{C,a}²], where κ_coh := Σ_{a > A₀} M_a^{−0.44} → 0 as A₀ → ∞.
  - Law of a: P(a ≡ c mod q²) ≤ (M_a/q² + 1)/|R^{(i)}| ≤ 2M_a^{δ₅+c″}·max(q^{−2}, M_a^{−1}). Hence
    E[E_{C,a}²] ≤ 2M_a^{0.03}·sup_c Φ*(C ∪ (q,c)).
  - **Key point:** Prop G bounds EACH cell individually (in expectation over the halves): Φ*(C′) ≤ 2(M_{C′}/M_top)^{σ}N^{2(δ₅+c″)}
    + static_{C′}, uniformly in the class labels. So a sup over the class costs nothing.
  - Resulting extra Rankin weight at prime q: w^{(N)}_q ≤ κ_coh·q^{−2}·Σ_{a : M_a < q^{2.27}} M_a^{0.03} ≤ κ_coh·q^{−1.93+o(1)}.
- **Stage 0 (fixed F).** Absorb F's kills into the STATIC set: D_F = D ∩ {x : x ≢ ±a (q²), a ∈ F, q ≥ z(a)}. This is a dimension-0
  square sieve with 2|F| classes per prime. Konyagin's Lemma 10 extends:
  - Möbius over e² (e with prime factors ≥ z(a)), truncated at e ≤ E = N^{1/4}, with exact AP counts below;
  - the tail is ≤ Σ_{p>E′} 2|F|(N/(dp²) + 1) plus the smooth-e tail ≤ E^{−1/2}.
  The relative error is O_F(N^{−1/4+ε}d) for d ≤ N^{1/2−ε}. Cells with half-prime coordinates are handled by conditioning
  B(p) at that p.

## 4. Rankin with σ < ½
- Total branching: Σ_q (w_q + w^{(N)}_q)q^{2σ} ≤ C₁kΣq^{2σ−4} + κ_coh·Σ_p p^{2σ−1.93}.
- At σ = 0.45 the second sum is Σ_p p^{−1.03} ≈ ln(1/0.03) ≈ 3.5. So choose A₀ with κ_coh ≤ 1/30, and the total is ≤ ¼ ✓.
- Margins at σ = 0.45 (δ₅ = 0.02, c′ = 0.3δ₄/2.5 to absorb the factor K/(K−1) = 2):
  - level 1: 0.9β − 0.45·0.946 + 2(δ₅+c″) ≈ −0.33;
  - level 2: ≈ −0.30.
  Both exceed the union-bound needs β + κ and 2β + κ with κ = 0.1 ✓ (to be redone with the exact constants).
- Stopping times: one per universe U_j, j ≤ J = O(log log N). A union bound over j costs O(log log N) ✓.

## 5. What is left to check (all look technical, none conceptual)
1. Prop G must be re-proved with cells allowed to carry half-prime coordinates. There the dynamics is single-kill of the B-member,
   with uniform kill law: is the bias Lemma C still Cauchy–Schwarz-clean? Yes, provided P(kill c) is uniform up to U-terms (it is,
   by (E)).
2. Per-cell (not averaged) form of Prop G: the recursion holds for each C, but Φ_0(C) is "expected over halves". Markov per cell plus
   the union bound over the cells actually used. The specific cells C ∪ (q, a) number ≤ #picks·#q, a polylog times N^{β}. Check the
   margin.
3. The pick at stage i is uniform on R^{(i)} ∩ SF, whose level-1 law at U_j-relevant q mixes static B-structure from primes
   [z(M_i), z(M_j)) that stage i never sees. Make sure (E) is stated relative to U_j's alive classes.
4. Exponents 0.44 / 0.03 / 1.93 need re-derivation from the final constants.
If these go through: **Theorem G∞.** There is an infinite A with all a+b squarefree and |A∩[1,N]| ≫ (ln N lnln N)², i.e.
a_j ≪ exp(C√j/ln j).

## 6. Working through §5 (2026-12-24, same day)
**6.1 Simplification: no fixed F.** Stage 0 is an ordinary stage at scale A₀ with random halves. The law bound in (N) uses the
universe size M_a = M_i, not the pick's value, so stage-0 picks contribute k₀A₀^{−0.47} to κ_coh. That is negligible.
(A fixed F would have failed: ±F can cover every nonzero class mod 9. And conditioning on the halves at p < z(A₀) puts a periodic
modulus e^{2z(A₀)} ≫ M₁ beyond the CRT level.) Half-primes of U_j below z(A₀) receive no dynamic kills; they are static only.

**6.2 Half-prime cells (item 1).**
- Static: Lemma 10 for B_{dp,l} with p ∈ P₁ and l mod p² ∈ B(p). Condition on B(p) and rerun Konyagin's proof over P₁ \ {p}; the
  probabilities become 2^{−(t−1)} and the same pair law holds ✓.
- Dynamic: an old pick of stage i (z(M_i) ≤ p < z(M_j)) kills the B-member of {±a}. In U_j terms this is a single kill, with
  P(kill c) = ρ^{(i)}(c) + ρ^{(i)}(−c) for c ∈ B-alive. Stage i's alive classes are exactly the alive ±pairs of U_j, so the mean is
  1/n_p^{(j)} and the deviation is governed by U^{(i)}_p ✓.
- Class budget at p: total kills Σ_{i: z(M_i) ≤ p} k_i ≤ (4/3)·0.15p² = 0.2p² < (p²−1)/2, so n_p ≥ 0.3p².
- **New constraint (not in §4):** half-primes get Θ(p²) kills, so their recursion weight is w_p ≈ (#kills)·n_p^{−2}·5 ≈ 11p^{−2}, NOT
  small per prime. Rankin: Σ_{p≥p_min} 11p^{2σ−2} ≈ 11·p_min^{2σ−1}/((1−2σ) ln p_min). At σ = 0.46 this is ≤ 1/8 iff
  p_min^{0.08} ln p_min ≥ 1100, e.g. ln p_min ≥ 50.
  - p_min = z(A₀), so take A₀ ≈ exp(e^{50}). This is a constant ✓. (In single-universe Theorem G the analogous sum is
    ≈ 0.15C₁/(2 ln z) → 0, because every q ≥ z ~ ln N.)

**6.3 Equidistribution range and weighted stopping (item 3, plus a simplification).**
- Stage-i level-1 bound at Rankin σ = 0.46: Φ^{(i)}(q) ≤ 2q^{0.92}M_i^{−0.435+0.065} + static = 2q^{0.92}M_i^{−0.37} + static.
- The WEIGHTED quantity V^{(i)} := Σ_{q ≤ M_i^{0.47}} n_q^{−1}U^{(i)}_q has E V^{(i)} ≲ M_i^{−0.37}·z^{−1.08}. Put the single scalar
  clause V^{(i)} ≤ M_i^{−κ} into τ: Markov, with no union bound over q.
- Lemma C's Cauchy–Schwarz over q then gives bias ≤ 2M_i^{−κ/2}(Σ_q n_q^{−1}W_C(q))^{1/2}, then AM–GM ✓. Do the same for level 2:
  V₂^{(i)} for the cross-prime noise.
- So (E) = {q ≤ M_a^{0.47}}, which is the whole range where stage-i level-1 cells exist (q² ≤ M_top^{(i)}) ✓.
- (This weighted clause could also replace the per-prime union bounds in Theorem G and improve its margins.)

**6.4 (N)-range exponents (item 4).**
- (Σ_{(a,q)∈N} n_q^{−1}|E_{C,a}|)² ≤ κ_coh·Σ_{(a,q)} n_q^{−1}E_{C,a}², with κ_coh ≤ Σ_a 3.3M_a^{−0.47} ≈ k₀A₀^{−0.47}.
- E[E_{C,a}²] = E Σ_c P(a≡c | F_t)E_{C,c}². Use P(a≡c | F_t) ≤ (M_a/q² + 1)/|R^{(i)}∩SF|. If q² > M_a only c ≤ M_a contribute
  (a ≤ M_a). Either way E[E_{C,a}²] ≤ 2M_a^{0.03}·max_c Φ*(C∪(q,c)), with the max OUTSIDE the expectation ✓.
- Number of picks with M_a < q^{2.13}: (ln q)^{2+o(1)}. Hence w^{(N)}_q ≤ 7κ_coh(ln q)^{2+o(1)}q^{−1.936}.
- Rankin at σ = 0.46: Σ_p p^{−1.016}(ln p)² ≈ 0.016^{−2} ≈ 3900, so this part is ≤ 3·10⁴κ_coh, microscopic ✓.

**6.5 Totals.** For every cell C of U_j with M_C ≤ M_top:
Σ_q (w_q + w^{(N)}_q)q^{2σ} ≤ [greedy primes: 0.15C₁z^{−0.08}/(2.08 ln z) → 0] + [half-primes: ≤ 1/8 by 6.2]
+ [(N): microscopic] ≤ ¼ ✓.
- Unrolled bound: Φ*(C) ≤ 2(M_C/M_top)^{0.46}M_j^{2(δ₅+c″)} + static.
- Margins: level 1 ≈ 0.92β − 0.435 + 0.065 ≈ −0.34; level 2 ≈ −0.31, against needs β + κ, 2β + κ with κ = 0.1 ✓.
- Failure probability Σ_j M_j^{−0.1} ≤ 2A₀^{−0.1} ✓.

**6.6 Status.** All four §5 items now have an argument. The new constraint (half-prime Rankin) is met by a huge but fixed A₀.
→ **Theorem G∞ (outline, self-checked):** there is an infinite A ⊂ ℕ with a+b squarefree for all a, b ∈ A and
|A∩[1,N]| ≥ c(ln N lnln N)² for all N ≥ N₀, i.e. a_j ≤ exp(C√j/ln j) for large j. The constant c is astronomically small
(A₀ ≈ exp(e^{50})); this is irrelevant to the growth rate. Needs an external check, as G does.
