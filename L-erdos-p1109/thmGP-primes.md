# Theorem G_P: ≫ (ln N lnln N)² primes ≤ N with all pairwise sums squarefree [GRH] (JasperHuwww, 2026-12-25)

> **SUPERSEDED (2026-12-27): redone on revision 3 in `GP-rev3/thmGP-rev3.md` (smooth normaliser, same constant 1.25·10⁻⁴ as Theorem G). Read that file instead.**
>
> **CORRECTION (2026-12-26).**
> **This proof rests on the pre-repair Theorem G proof (lnln-propG.md), which has defects D1–D8.** It inherits them, so G_P is NOT proved modulo GRH as stated. It must be redone on revision 3 (`rev3/theoremG-completion.md`), including step 0 (delete class 0 for cell primes), picks from all of R, the weighted clauses and the D8 big-prime floor. Not posted, so no public correction is needed.

Status: **[PROOF modulo Theorem G's proof (lnln-propG.md, incl. its §9 fixes) and GRH]**. Self-checked once. Not posted.
GRH is a theorem in the ProofMesh cluster; outside it, this is a GRH-conditional result.
Improves Thm P (research-log row 50, [GRH]: (ln N)² lnln N primes) by a factor lnln N. This is the Goldbach-type crossover of #1109.

**Theorem G_P.** Assume GRH for Dirichlet L-functions. For N large there is a set A of primes p ≡ 1 (4) in (√(2N), N] with
a + a′ squarefree for all a, a′ ∈ A (a = a′ included), and
  |A| ≥ (c_P + o(1))(ln N · lnln N)², with c_P = c′δ₄/2 ≈ 3.1·10⁻⁵ (δ₅ = 0.01, δ₄ = δ₅/ln 2, c′ = 0.3δ₄).

## Proof: Theorem G's double-kill argument with three changes
**Change 1 (base set).** Replace D = S₂ by D_P = 𝒫 ∩ S₂, where 𝒫 = {primes ≡ 1 (4) in (√(2N), N]} and S₂ is Konyagin's
random-halves set for p ∈ P₁ = (2, z₁). Simplifications:
- Every element is a unit mod q² for every q ≤ √(2N). So there is no class 0 and no immune class (lnln-doublekill §9 is not needed),
  and picks need no SF restriction: 2a is squarefree for an odd prime a.
- Validity of A: p = 2 since a ≡ 1 (4); p < z₁ by the antipode-free halves; z₁ ≤ q ≤ √(2N) by the double kill; and q > √(2N) is
  irrelevant since a + a′ ≤ 2N.

**Change 2 (static input = Lemma 10-P below, replacing Konyagin's Lemma 10).**
For a cell C (class l mod M_C, with M_C = ∏r_i², r_i ≥ z₁) put X_C = |D_P ∩ C|. Define d₀(C) := E_halves X_C = 2^{−t}|𝒫 ∩ C|.
This is exact (each half-indicator has mean ½, independently over p), so no asymptotic is needed for the mean.

**Lemma 10-P [PROOF | GRH].**
  Var_halves X_C ≤ C·2^{−2t}·3^{t}·|𝒫 ∩ C|·√N·(ln N)³.
Hence E_halves A_C(0)² ≤ C·3^t√N(ln N)³/|𝒫∩C| ≤ C′·N^{1.585δ₅}·M_C(ln N)⁴/√N.
Proof.
1. Set ξ_p(n) = 1[n mod p² ∈ B(p)]. For units n, n₀: E[ξ_p(n)ξ_p(n₀)] = ¼(1 + τ_p(n,n₀)), where τ_p = +1 if n ≡ n₀ (p²), −1 if
   n ≡ −n₀ (p²), and 0 otherwise. (B(p) picks one class from each antipodal pair, uniformly and independently.)
2. So Var X_C = 2^{−2t}Σ_{n,n₀∈𝒫∩C}(∏_{p∈P₁}(1 + τ_p) − 1) = 2^{−2t}Σ_{∅≠T⊆P₁}Σ_{σ∈{±1}^T}(∏_{p∈T}σ_p)·Π_{T,σ}, where
   Π_{T,σ} = Σ_{n∈𝒫∩C} #{n₀ ∈ 𝒫∩C : n₀ ≡ σ_p n (mod p²) ∀p ∈ T}.
3. The inner count is π(N; 4M_C d_T², b) − π(√(2N); …) for one unit class b. Under GRH it equals li(N)/φ(4M_Cd_T²) +
   O(√N·ln²(N·M_C d_T²)). This holds uniformly in the modulus; for moduli > N the count is ≤ 1 anyway.
   - The main term does not depend on σ, and Σ_σ ∏σ_p = 0 for T ≠ ∅, so the main terms cancel exactly.
   - ln(M_C d_T²) ≤ 2 ln N + 4θ(z₁) = O(ln N lnln N).
4. Summing the errors over the 3^t − 1 pairs (T, σ) gives the bound. ∎
- Uniform in C (no exceptional cells); only GRH's error term is used.

**Change 3 (cell range).** Lemma 10-P is useful for M_C ≤ M_max := N^{1/2 − 1.585δ₅ − 2ε}, where the relative static variance is
≤ N^{−ε}.
- All other ingredients are copied from lnln-propG.md, with M_top := M_max·N^{−(2/3)(δ₅+c″)−ε}. The crude max·mean term depends
  only on 2^te^S(M_C/M_max)^{3/2}, not on the absolute size of M_max.
- The multiplicativity defect: d₀(C∪(q,c))d₀(∅)/(d₀(C)d₀(q,c)) = 1 + e_{C,q,c}, with |e| ≤ C M_Cq²√N(ln N)²/N (GRH).
  - It enters E_{C,c} additively, giving an inhomogeneous term w_q·e² in the recursion.
  - Since (M_{C′}/√N)² ≤ (M_{C′}/√N)^{1/2} for M_{C′} ≤ √N, the Rankin unrolling turns it into ≤ (M_C/√N)^{1/2}·N^{o(1)}, which is
    N^{β−1/4+o(1)} at level 1. Negligible.
- The level-1 static sup (replacing Konyagin's Lemma 12): Chebyshev plus a union over the ≤ N^{3β} pairs (q,c) gives
  sup|A_{(q,c)}(0)| ≤ N^{−κ/2} with failure probability N^{κ+1.585δ₅−1/2+5β+o(1)} = N^{−0.32}.

**Parameters** (δ₅ = 0.01, c′ = 0.3δ₄, c″ = c′/0.7, β = δ₅ + c″ = 0.0162, κ = 0.08):
- m_top = 1/2 − 1.585δ₅ − (2/3)(δ₅+c″) = 0.4734;
- level 1: Φ* ≤ N^{β − m_top/2 + 2(δ₅+c″)} = N^{−0.188}, union margin 0.188 − β − κ = 0.092 ✓;
- level 2: Φ* ≤ N^{−0.172}, union margin 0.172 − 2β − κ = 0.060 ✓;
- κ > 2(δ₅+c″) = 0.032 ✓ and κ > 2β ✓ (so η₀ = N^{β−κ/2} → 0);
- static level-2 Markov with union: N^{1.585δ₅+8β−1/2+κ} = N^{−0.27} ✓;
- class budget c′/δ₄ = 0.3 ✓.
(Computed numerically; the script line is in research-log row 246.)

**Conclusion.** With probability 1 − o(1) over the halves and the greedy, τ > k = ⌊s/(2λ)⌋. So k ≈ (c′δ₄/2)(ln N lnln N)² primes
are picked. ∎

## Remarks
- Without GRH: Bombieri–Vinogradov saves only powers of log on average. The factor 3^t = N^{1.585δ₅} needs power savings, so the
  unconditional prime version stays at the level of row 50's discussion (open).
- The upper bound for primes is the same as for f(N) (≤ N^{11/15+o(1)}); the random-hash heuristic predicts the same order
  (ln N lnln N)² for primes.
- This is the "first-digit/second-digit" crossover of literature-and-toys.md §2: Ostmann-type questions concern A + B ⊆ primes, while
  here primes A have A + A ⊆ squarefree.
