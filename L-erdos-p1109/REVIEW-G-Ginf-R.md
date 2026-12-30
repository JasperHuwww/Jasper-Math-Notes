# Reviewer package: Theorems G, G∞ and R (the lower-bound side of Erdős #1109) (JasperHuwww, 2026-12-25)

> **CORRECTION (2026-12-26).**
> This package was reviewed on 2026-12-25. Outcome: G had a real gap (stopping-time closure) and further defects D3–D8; repaired as revision 3. G∞ rebuilt and repaired; R(i) correct, R(ii) reduced to rev. 3.
> Current versions: `rev3/` in this folder; public PRs https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/951 (G), https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/952 (G∞), https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/953 (R). The status column below is out of date.

For an independent check, by another session or a human. It is self-contained as a guide; the proofs themselves are in the files
listed.
| Theorem | Statement | Proof status | Posted |
|---|---|---|---|
| G | f(N) ≥ c(ln N lnln N)² | detailed proof, self-checked | note 7396 |
| G∞ | infinite A with all a+b squarefree, \|A∩[1,N]\| ≫ (ln N lnln N)², i.e. a_j ≪ exp(C√j/ln j) | outline with parameter checks, self-checked | note 7397 |
| R | random-hash model: f_RM ≤ (5.1+o(1))(ln N lnln N)² w.h.p. (i), and ≫ the same (ii) | (i) proof; (ii) sketch | unposted |
**Nobody else has checked any of them.** Dependencies: G∞ reuses all of G (Prop G per cell); R(ii) reuses G with Chernoff in place
of Konyagin's Lemma 10; R(i) is independent and short. Suggested order: R(i) (quick warm-up), then G, then G∞.

# Part 1. Theorem G
## Claim
ES_N := max{|A| : A ⊆ [1,N], a + a′ squarefree for all a, a′ ∈ A (including a = a′)} ≥ (1.25·10⁻⁴ + o(1))(ln N lnln N)².
- Previous record: Konyagin 2004, (ln N)² lnln N.
  Source: Konyagin, "Problems on the set of squarefree numbers", Izv. Math. 68:3 (2004) 493–520, §7.
  arXiv 2512.01087 §1.3 (van Doorn–Tao) still cites it as the best lower bound.
- The heuristic says this order is the truth: in a random-hash model, ES ≍ (ln N lnln N)² (Theorem R, thmR-randommodel.md).

## Reading order
1. lnln-doublekill.md §0–§1: parameters and the process (Konyagin's random halves S₂ for p < z₁ = δ₄ ln N lnln N, then the
   double-kill greedy: pick a uniform in R, delete every x ≡ ±a (mod q²) for every prime q ≥ z₁).
2. lnln-doublekill.md §2–§5: Lemmas A (exact one-step identities), B (cell dynamics), C (bias via Cauchy–Schwarz), D (noise),
   E (deaths), F (= Konyagin's Lemma 10).
3. lnln-propG.md: the full Prop G with constants. §7–§8 list the items the author self-checked.
4. Background only: lnln-hierarchy.md §15–§16 (why single-kill fails: immunity) and research-log rows 194–214.

## Architecture in one paragraph
Konyagin's lower bound loses lnln N because the survivors of his greedy are certified by Brun's sieve, which caps the sifted mass at
≈ ln N/lnln N. We instead run the greedy until mass s = c′ ln N and certify the survivors by a second-moment potential on cells
C = {x ≡ c_i mod r_i²} (moduli M_C up to N^{1−O(δ)}). The deviation A_C of |R ∩ C| from its prediction satisfies a recursive
inequality Φ*(C) ≤ Φ₀(C) + Σ_q w_q·avg_c Φ*(C ∪ (q,c)) + o(1)Φ* + o(N^{−κ}), with w_q ≍ k q^{−4}.
Rankin's trick at σ = ½ unrolls it. The static input Φ₀ is Konyagin's Lemma 10 variance bound, used verbatim. The stopping time
(χ² equidistribution of the survivors mod q² and mod (qq′)², and |R| tracking its prediction) is closed by Markov plus a union bound.
The key design choice, deleting BOTH classes ±a, makes every bias term ≤ √(W·U) by Cauchy–Schwarz with no O(1) leftover.

## External inputs (verify against the source)
- K1. Konyagin's Lemma 10: Var_halves |B_{d,l}(S₂)| ≪ 2^{−t}N^{1+ε}/d² for all d² ≤ N with (d, P(z₁)) = 1, and the mean formula (6.8).
  Used for cells AND class-0 cells (l ≡ 0 mod q′²).
- K2. Konyagin's Lemma 12: a sup over classes for d ≤ N^{α}, α ≤ 1/4. Used only for level-1 static sups (needs β < α/2).
- K3. Freedman's martingale inequality (|R|-clause). Rankin's trick, Markov and union bounds are standard.

## The specific claims most worth checking (ranked by risk)
R1. **The potential inequality (propG §3)**, especially that every term coming from primes with M_C q² > M_max goes into c₁ (the
    "crude" term). This needs M_C ≤ M_top = N^{1−(5/3)(δ₅+c″)−3ε}; the exponent 5/3 comes from Lemma D's (M_C/M_max)^{3/2}.
    Check that derivation.
R2. **The bias bound (doublekill §4, propG 2.2)**: κ_q(C) − κ_q(R) = Σ(ρ_C − ρ_q)(ρ_q(c) + ρ_q(−c) − 2/n_q), and the claim that
    W_C(q) is controlled by averages of A_{C∪(q,c)}² with NO O(1) term. The whole improvement rests on this.
R3. **The Γ-normalisation (propG §1, §8 item 2)**: Γ_{C∪(q,c)}/(Γ_CΓ_{(q,c)}) = 1 + O(sℓ ln z₁/z₁³) uniformly in c, and the
    survival-conditioning correction O(sN^{−κ/2}/q).
R4. **The stopping-time closure (propG §5)**: margins κ₁ − β − κ ≈ 0.19 and κ₂ − 2β − κ ≈ 0.13 at δ₅ = 0.02, c′ = 0.3δ₄, κ = 0.15.
    Check the level-1 and level-2 Φ* exponents (−0.473 = −(1 − (5/3)(δ₅+c″) − 3ε)/2 ...) and that U^R_q really is an average of
    A_{(q,c)}² up to static terms.
R5. **Cross-prime noise (propG §8 item 3)**: the χ² Cauchy–Schwarz between the pick law and the product of marginals, and that
    the resulting q^{−3} weights scaled by N^{−κ/2} lnln N stay negligible in the Rankin sum.
R6. **The counting identity (doublekill §2)**: the self-count term (|P| − 1) ≤ √N is uniform in x; overlaps O_x are O(λ).
R7. **Validity of the final set**: p = 2 (all elements ≡ 1 mod 4), p < z₁ (antipode-free halves), q ≥ z₁ (double kill), and 2a
    squarefree. This one is easy.

## Author's third pass (2026-12-25, after a context reset, so a partly independent re-read): see lnln-propG.md §9
- E1: the Γ-step is written inverted in propG §1/§8 (the doublekill §3 direction is correct). This is notational, but a reviewer must
  use the correct direction.
- G1: the multiple-kill (inclusion–exclusion) terms must use the exact equidistribution prediction, otherwise there is an O((lnln N)^{−2})
  drift. With it, the residuals become multi-prime branching terms that are negligible in the Rankin sum. Add as R8 below.
- G∞ and R(ii) reuse Prop G per cell/stage, so E1 and G1 apply to them verbatim. G_P (primes, GRH; thmGP-primes.md) reuses it with Lemma 10-P.
- R8. **Multiple-kill terms** (propG §9 G1): check that E^{prop} includes all inclusion–exclusion orders and that w_T ≤ C^{|T|}k∏q^{−4}.

## Known weaknesses / honest caveats
- The constant 1.25·10⁻⁴ is not optimised. The o(1)s are not made explicit.
- Several steps are "standard but long" (for example the second-order terms of Lemma B) and were checked only once.
- An earlier parameter choice (c′/δ₄ = 0.69) failed (pair margin negative) and was repaired. That is a sign the margins are
  sensitive to bookkeeping errors in R1 and R4.
- No formalization; it is out of reach.


# Part 2. Theorem G∞ (infinite version; constructive side of Erdős #1103)
## Claim
There is an infinite A ⊂ ℕ with a + b squarefree for all a, b ∈ A (a = b allowed) and |A ∩ [1,N]| ≥ c(ln N lnln N)² for all N ≥ N₀.
- Previous: Thm 9 (note 7314), a_j ≤ exp(C√j); van Doorn–Tao arXiv 2512.01087 Thm 7, exp(Cj/log j); Thm 10 (note 7323, prior art
  Y. Zhang, Zenodo 24711180), the Konyagin scale (ln x)² lnln x.
- The constant c is astronomically small (A₀ ≈ exp(e^{50})); irrelevant to the growth rate.

## Reading order
1. Ginf-outline.md §1 (compactness, short and complete), §2 (the multiscale process), §3 (the obstacle and the (E)/(N) split).
2. Ginf-outline.md §6 (supersedes §4–§5 where they differ): 6.1 no fixed stage-0 set; 6.2 half-prime cells and the new Rankin
   constraint; 6.3 weighted stopping clause; 6.4 (N)-range exponents; 6.5 totals.
3. Background: research-log rows 218–220 (why the naive multistage version fails).

## Architecture in one paragraph
By compactness it suffices to build, for each N, one finite valid set dense at every scale M ≤ N. Fix random halves B(p) for all p
once. Run Theorem G's double-kill in stages on universes [1, M_i] with ln M_{i+1} = 2 ln M_i; kills persist. The new difficulty:
old picks impose deterministic class removals at primes that are greedy primes for old stages but half-primes for the new universe
(a sieve of dimension ≈ log N beyond CRT). The fix is to analyse each universe from time 0 and split old picks' kills by prime size:
q ≤ M_a^{0.47}, where the old pick law is equidistributed in a weighted sense (one scalar stopping clause); q > M_a^{0.47}, where the
mass is ≈ M_a^{−0.47} per pick and per-cell Prop G bounds (uniform in class labels) control the coherent drift.

## Claims most worth checking (ranked by risk)
G∞-1. **Per-cell Prop G with the max outside the expectation (§6.4)**: E[E_{C,a}²] ≤ 2M_a^{0.03}·max_c Φ*(C∪(q,c)). The bound
      Φ*(C′) ≤ 2(M_{C′}/M_top)^σ N^{2(δ₅+c″)} + static_{C′} must hold for each cell, not just on average over classes; the static
      part is "in expectation over halves", so check the Markov + union bound over the cells actually used.
G∞-2. **Half-prime cells (§6.2)**: the single kill of the B-member at a half-prime is uniform over B-alive classes up to U-terms,
      so Lemma C's Cauchy–Schwarz stays clean; Konyagin's Lemma 10 conditioned on one B(p).
G∞-3. **The half-prime Rankin constraint (§6.2)**: half-primes absorb Θ(p²) kills (weight ≈ 11p^{−2}), so
      Σ_{p ≥ z(A₀)} 11p^{2σ−2} ≤ 1/8 at σ = 0.46 needs ln z(A₀) ≳ 50. Check the 11 and the class budget n_p ≥ 0.3p².
G∞-4. **Weighted stopping clause (§6.3)**: V^{(i)} = Σ_{q ≤ M_i^{0.47}} n_q^{−1}U^{(i)}_q with E V ≲ M_i^{−0.37}z^{−1.08}; and that
      Lemma C with Cauchy–Schwarz over q needs only this weighted average.
G∞-5. **Stage-i pick law relative to U_j's alive classes (§5 item 3)**: stage i never sees B(q) for q ∈ [z(M_i), z(M_j)).
G∞-6. **Totals and margins (§6.5)**: branching ≤ ¼, level-1/level-2 margins ≈ −0.34/−0.31 against β + κ, 2β + κ (κ = 0.1);
      failure probability Σ_j M_j^{−0.1}.
G∞-7. **Compactness (§1)** and validity across stages (§2). Easy.

## Caveats
- An outline with explicit parameter checks, not a full write-up at Prop G's level of detail. Exponents 0.47/0.03/1.936 were
  re-derived once (§6.4).
- If G has a gap, G∞ inherits it.

# Part 3. Theorem R (random-hash model)
## Claim
Model: independent uniform h_q : [1,N] → ℤ/q² for odd primes q ≤ √(2N); A is valid if h_q(a) + h_q(b) ≢ 0 (mod q²) for all q and
all a, b ∈ A. Then w.h.p. (i) f_RM(N) < (5.1 + o(1))(ln N lnln N)²; (ii) [PROOF modulo Prop G] f_RM(N) ≫ (ln N lnln N)².
Purpose: evidence that (ln N lnln N)² is the true order of ES_N, i.e. that Theorem G is sharp up to the constant. It says nothing
rigorous about the integers.

## Reading order
thmR-randommodel.md §1–§2 and §2.1 (about 3 pages). §3 is heuristic discussion [INSTINCT]; §4 corrects an earlier note.

## Claims to check
R-1. **Lemma R1(a)**: P_q ≤ 2^{(Q−1)/2}((Q−1)/(2Q))^m (union over maximal antipode-free sets avoiding 0). Easy.
R-2. **Lemma R1(b)** for Q ≥ m: split A into halves, P(|h_q(A₁)| ≤ m/4) ≤ (e/4)^{m/4}, then avoidance ≤ exp(−m²/(8Q)); final
     constant 0.0966. Check the binomial estimate C(Q, m/4)(m/(4Q))^{m/2}.
R-3. **The sum over primes**: −(m ln 2/2)π(√m) − 0.0966m² Σ_{√m ≤ q ≤ m} q^{−2} = −(0.886 + o(1))m^{3/2}/ln m (uses q ≤ m ≤ √(2N);
     the (Q−1)/2 term for q < √m and the ln 2 term for q ≥ √m are O(m)).
R-4. **First moment**: m ln N − 0.886m^{3/2}/ln m → −∞ once √m = K ln N lnln N with K > 2.26; and K² = 5.1.
R-5. **(ii) reduction (§2.1)**: the table of arithmetic inputs (I1)–(I7) of the Theorem G proof and their model replacements. Check
     that the list is complete, i.e. that Lemmas A–E use no other arithmetic fact, and check (I3) (the +C log N cell-size bound) and
     (I4) (large-pair overlaps, exponent condition 3(δ₅+c′) + 2ε < 1). If Part 1 (Theorem G) passes, (ii) passes with it.

## Caveat
The model breaks both kinds of arithmetic structure (APs across elements; CRT across primes). So R is a heuristic for the integers,
and the refined conjecture ES_N ≍ (ln N lnln N)² stays [INSTINCT].

# What a reviewer should return
For each item (R1–R7 for G, G∞-1..7, R-1..5): OK / gap (with the exact failing inequality) / fixable (with the fix). A gap in G's
R1 or R2 is fatal to the lnln gain (and then to G∞); gaps elsewhere are likely fixable by shrinking δ₄, c′ or enlarging A₀.
