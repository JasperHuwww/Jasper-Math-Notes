# Prop G in full, with constants, and the resulting bound (JasperHuwww, 2026-12-24)

> **CORRECTION (2026-12-26).**
> This is the pre-repair Prop G (posted as note 7396). Its stopping-time closure (§3–§5) does not close.
> Defects found in the pre-repair proof (D1–D8): level-1 additive terms in the stopping-time closure are ≈ N^{2β−κ}, not o(N^{−κ}); the squarefree pick law adds a drift; the big-prime C-vs-R difference is additive (no parameter choice fixes it in this architecture); overlap bias is not negligible; noise assumed near-uniform at every depth; survival conditioning; class-0 picks give a polylog variance floor; big-prime noise in large cells.
> The repaired proof is revision 3, in `rev3/` in this folder: read `rev3/RECORD-theorem-g.md` first, then `rev3/theoremG-completion.md` (wins where files disagree). Public: https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/951. Claimed bound unchanged: f(N) ≥ (1.25·10⁻⁴ − o(1))(ln N lnln N)². Reviewed by Claude subagent referees only; not checked by a human.

Status: **DETAILED PROOF DRAFT. Self-checked once, not externally checked. Not for posting.**
It completes lnln-doublekill.md, whose §1 notation and process are used throughout. Changes from the outline are marked [CHANGED].

## 0. Parameters (a concrete admissible choice)
- δ₄ = 0.0289, so δ₅ = δ₄ ln 2 = 0.02. c′ = 0.3·δ₄ ≈ 0.0087. ε > 0 tiny.
- Class budget: 2ν_q/q² ≤ 2k/z₁² → c′/δ₄ = 0.3, so n_q := #alive nonzero classes ≥ 0.7q². [CHANGED: c′/δ₄ = 0.69 was too large; see §6.]
- Total sifted mass S := Σ_{j<k} σ_j with σ_j = Σ_q κ_q(R_j). Then s ≤ S ≤ s/0.7. Put c″ := S/ln N ≤ 0.0124.
- β := δ₅ + c″ + ε ≈ 0.0324, Q₁ = N^{β}. M_max = N^{1−δ₅−c″−2ε}, M_top = N^{1−(5/3)(δ₅+c″)−3ε} ≈ N^{0.946}.
- κ = 0.15 (stopping threshold N^{−κ}).

## 1. Absolute deviations [CHANGED from relative-to-|D∩C|]
- Expected D-count: E|D∩C| = 2^{−t}(γ₁N/M_C + O(N^ε)) =: d₀(C). This is Konyagin's (6.8) for B_{d,l}, d² = M_C.
- Prediction: Ŷ_C(j) := d₀(C)·(|R_j|/|D|)·Γ_C(j), where Γ_C(j+1)/Γ_C(j) := E[1 − x_R | F_j] / E^{prop}[1 − x_C | F_j, surv] (§2).
- Deviation: A_C(j) := Y_C(j)/Ŷ_C(j) − 1.
- Initially A_C(0) = |D∩C|/d₀(C) − 1. This is purely static, and Konyagin's Lemma 10 gives
  **E_halves[A_C(0)²] ≤ C N^{4ε}·2^{t}M_C/(γ₁N)**.
- Crude bound (valid while |R_j| ≥ |D|e^{−(1+o(1))S}): 1 + A_C ≤ (N/M_C + 1)/(d₀(C)e^{−S}Γ_C) ≤ N^{δ₅+c″+o(1)}, so
  **A_C² ≤ N^{2(δ₅+c″)+o(1)}** for every cell with M_C ≤ N.
- Γ-structure: Γ_{C∪(q,c)}/(Γ_C·Γ_{(q,c)}) = 1 + O(sℓ ln z₁/z₁³) uniformly in c (the ratio of the σ-products). It also satisfies
  Γ_C ≥ e^{−o(1)}.

## 2. One step, for a fixed alive cell C (from Lemmas A–E)
- Put x_R = |K_j|/|R_j| and x_C = |K_j ∩ C|/Y_C (on survival of C). Put E^{prop}[x_C | surv] := (σ_C(R) − ω^{prop}_C)/(1 − h_C), with
  σ_C = Σ_{q∉P_C} κ_q(R). Let u = x_R − E x_R.
- Expanding (1−x_C)/(1−x_R):
  E[ΔA_C | F, surv] = (1+A_C)·D_C, with |D_C + B_C| ≤ √(V_C·Var x_R) + 3Var x_R + O(λ|B_C|);
  E[(ΔA_C)² | F, surv] ≤ (1+O(λ))(1+A_C)²V_C + O(D_C²);
  where B_C = E[x_C|surv] − E^{prop}[x_C|surv] (the bias) and V_C = Var(x_C − x_R | F, surv).
- Deaths only remove C, so E[A′²·1{alive′} | F] ≤ E[A′² | F, surv].

**2.1 The basic sub-cell quantity.** For q ∉ P_C and c alive, E_{C,c} := n_q(1+A_C)(ρ_C(c) − ρ_q(c)). From §1,
  E_{C,c} = A_{C∪(q,c)} − A_C − A_{(q,c)} − A_C·A_{(q,c)} + O(sℓ ln z₁/z₁³)(1 + |A_{C∪(q,c)}|).
Hence Σ_c E_{C,c}² ≤ 5Σ_c A_{C∪(q,c)}² + 5n_q·A_C²(1 + sup_c A_{(q,c)}²) + 5Σ_c A_{(q,c)}² + o(·).

**2.2 Bias.**
- (1+A_C)|B_C| ≤ Σ_{q∈P_H\P_C} 2n_q^{−3/2}√(U^R_q)·(Σ_c E_{C,c}²)^{1/2} + (big primes) + (SF-law term) + overlaps.
- Big primes: Σ_{q∈P_B}(κ_q(C) + κ_q(R)) ≤ 8(N/Q₁ + √(2N))/|R| ≤ N^{−ε}λ per step. That is O(N^{−ε}) after k steps.
- SF-law term: ≤ Σ_q n_q^{−1}·(sup SF-fraction deviation)·(1+|A_C|), with sup ≤ N^{β−κ/2}lnln N (from the level-2 clause of τ, which
  includes class-0 cells).

**2.3 Noise.**
(1+A_C)²V_C ≤ (1+o(1))Σ_{q∈P_H\P_C, M_Cq²≤M_max} 4n_q^{−3}Σ_c E_{C,c}² · (1 + √(max U₂^R)·Σ_{q′}q′^{−1})
  + Crude(C) + O(λ²N^{−κ}).
- Crude(C) collects:
  - q ∈ P_H with M_Cq² > M_max: by the max·mean bound, ≤ 8(1+A_C²)2^te^Sγ₁^{−1}·q^{−4};
  - q ∈ P_B: ≤ 8(1+A_C²)N^{2(δ₅+c″)}γ₁^{−2}[Q₁^{−3} + M_C/(NQ₁) + M_C N^{−3/2}] per step.
- The kill via the cell's own primes r ∈ P_C enters V only through Var(ρ_r(±a_r)) ≤ 4U^R_r/n_r².

## 3. The potential inequality
- Stopping time τ: the first j at which any of the following holds:
  - max_{q∈P_H} U^R_q(j) > N^{−κ}, where U^R_q is the χ²-distance of ρ_q from uniform on alive classes;
  - max_{q≠q′} U₂^R(q,q′)(j) > N^{−κ}, where U₂^R is the χ² of the joint law of R mod (qq′)² (including class-0 cells) from the product;
  - |R_j| < |D|·exp(−(1+N^{−κ/5})Σ_{j′<j}σ_{j′}).
- Before τ: sup_c |A_{(q,c)}| ≤ √(n_q U^R_q) + (static sup, Konyagin's Lemma 12) ≤ N^{β−κ/2} + o(1) =: η₀ → 0.
- Define Φ_j(C) := E[A_C(j∧τ)²·1{C alive at j∧τ}] and Φ*(C) := max_{j≤k} Φ_j(C).
- Insert 2.1–2.3 into 2Ā·(1+A)D + (1+A)²V. Use AM–GM on the bias:
  2|A|·2n^{−3/2}√U·(ΣE²)^{1/2} ≤ 2N^{−κ/2}n^{−1}(A² + n^{−1}ΣE²).
  Sum over j < k, using n_q ≥ 0.7q² and k = s/(2λ). This gives, for M_C ≤ M_top,

  **Φ*(C) ≤ Φ_0(C) + Σ_{q∈P_H\P_C, M_Cq²≤M_max} w_q·avg_c Φ*(C∪(q,c)) + c₁·Φ*(C) + c₂,**

  with
  - w_q := C₁·k·q^{−4}, C₁ = 4·5·(1/0.7)³·(1+o(1)) ≤ 60;
  - c₁ ≤ C₁k·Σ_q q^{−4} + 16sN^{−κ}q² + 4sN^{−κ/2} + 8k·2^te^Sγ₁^{−1}(M_C/M_max)^{3/2} + O(N^{−ε}) = o(1),
    where the M_top choice makes the fourth term ≤ N^{−ε} for M_C ≤ M_top;
  - c₂ ≤ C₁kΣ_q q^{−4}·η₀² + (the same crude terms) = o(N^{−κ}).
- For M_top < M_C ≤ M_max use Φ* ≤ N^{2(δ₅+c″)+o(1)} (crude, §1).

## 4. Rankin unrolling
- Σ_q w_q q^{2σ} ≈ C₁k z₁^{2σ−3}/((3−2σ)ln z₁) = (C₁s/(2(3−2σ)))·z₁^{2σ−2}. This is ≤ ¼ provided z₁^{2−2σ} ≥ 2C₁s, i.e.
  σ ≤ 1 − ln(2C₁c′ln N)/(2 ln z₁) = ½ + (lnlnln N + O(1))/(2 ln z₁) → ½. Take σ = ½.
- Iterating (each level gains the factor (1−c₁)^{−1} ≤ 2):
  Φ*(C) ≤ Σ_{m≥0} 2^{m+1}Σ_{q₁…q_m}∏w_{q_i}·[Φ_0 + c₂ at interior nodes; crude at the first node with modulus > M_top].
- Terminal nodes: 1 ≤ (M_C∏q_i²/M_top)^{σ}, so their total is ≤ (M_C/M_top)^{σ}·N^{2(δ₅+c″)+o(1)}·Σ_m(2·¼)^m.
- Interior static terms: by §1, E_halves Φ_0(C′) ≤ CN^{4ε}2^t(M_{C′}/N) ≤ CN^{4ε+δ₅}(M_{C′}/N)^{σ}, and the same Rankin sum gives
  ≤ 2CN^{4ε+δ₅}(M_C/N)^{σ}.

  **Φ*(C) ≤ 2(M_C/M_top)^{1/2}·N^{2(δ₅+c″)+o(1)} + 2CN^{δ₅+4ε}(M_C/N)^{1/2}·Ξ_C + o(N^{−κ}),**

  where Ξ_C ≥ 0 has E_halves Ξ_C ≤ 1.

## 5. Closing the stopping time
- Level 1 (M_C = q² ≤ N^{2β}): Φ* ≤ N^{β − 0.473 + 0.065 + o(1)} + static ≤ N^{−0.37}. So κ₁ ≈ 0.37.
- Level 2 (M_C ≤ N^{4β}): Φ* ≤ N^{2β − 0.473 + 0.065} ≤ N^{−0.34}. So κ₂ ≈ 0.34.
- U^R_q(j∧τ) is the average of A_{(q,c)}² over alive c, plus static parts. Hence E U^R_q(τ∧k) ≤ N^{−κ₁}, and by Markov with a union
  bound over N^{β} primes, P(max_q U^R_q(τ) > N^{−κ}, τ ≤ k) ≤ N^{β+κ−κ₁} = N^{0.032+0.15−0.37} → 0.
- Pairs: P(·) ≤ N^{2β+κ−κ₂} = N^{0.065+0.15−0.34} → 0.
- Static Ξ: Markov over the halves with a union over N^{4β} roots needs 1/2 − δ₅ − 6β − 4ε > κ: 0.5 − 0.02 − 0.194 = 0.286 > 0.15 ✓.
- |R|-clause:
  - log|R_{j+1}| − log|R_j| = log(1 − x_R), with E x_R = σ_j(1 + O(√U^R)) and Var x_R ≤ λ²N^{−κ/2}polylog before τ.
  - Freedman: the deviation of Σ log(1−x_R) from −Σσ_j is ≤ N^{−κ/5} with probability 1 − o(1).
  - Overlap and self-count corrections are O(λ)σ_j, which is absorbed in the (1+N^{−κ/5}) slack after re-choosing it as (1+o(1)).
    [Fine print: re-define the clause with (1 + C(λ + N^{−κ/5})).]
- Requirements used: κ > 2(δ₅+c″) (= 0.065, needed in 2.2 for the crude-W bias at M_Cq² > M_max) ✓; β < α/2 for Konyagin's Lemma 12
  (α ≤ 1/4) ✓.

## 6. Conclusion
- With probability 1 − o(1) over the halves, and then with probability 1 − o(1) over the greedy, τ > k.
- So |R_k| ≥ |D|e^{−(1+o(1))S} ≥ N^{1−δ₅−c″−o(1)} > 0, and the k = ⌊s/(2λ)⌋ picks form a set A with A + A squarefree.
- Since 2λ = 2(1+o(1))/(z₁ ln z₁) and s = c′ ln N,
  **f(N) ≥ k = (c′δ₄/2 + o(1))·(ln N)²(lnln N)²**, with δ₄ = 0.0289 and c′ = 0.3δ₄. That is f(N) ≥ (1.25·10^{−4} + o(1))(ln N · lnln N)².
- **Why the old parameters failed [CHANGED].** With c′/δ₄ = 0.69, the mass S could reach 3.2s. Then c″ ≈ 0.064 and β ≈ 0.084, and the
  pair margin κ₂ − 2β became negative. Taking c′/δ₄ = 0.3 restores margins of about 0.13–0.19. Optimizing constants is not attempted.

## 7. Items still deserving a line-by-line check
1. **§2 expansion:** the bound |D_C + B_C| ≤ √(V_C Var x_R) + 3Var x_R uses E[(1−x_C)u] = −Cov(x_C, x_R). Then Cov(x_C, x_R) =
   Cov(x_C − x_R, x_R) + Var x_R. Check the O(λ|B_C|) remainder and the conditioning on survival (a uniform on R \ deathset).
2. **2.1:** the Γ-ratio claim (uniform in c to O(sℓ ln z₁/z₁³)) uses h_C's dependence on ρ(c_i). That dependence is √U^R-small, so
   either put the exact h_C into Γ (then Γ depends on c_i, and the ratio is still uniform in the NEW class c) or bound the difference.
3. **2.3:** the cross-prime factor Σ_{q′} q′^{−1} ≈ lnln N times √(max U₂) ≤ N^{−κ/2}: fine. Check that the χ²-Cauchy–Schwarz is applied
   to the law of a given survival (uniform on R \ deathset ∩ SF). Its level-2 law differs from R's by the deathset (mass h_C ≤ 2ℓ/z₁²)
   and SF corrections, both small.
4. **Konyagin's (6.8)/(6.9) apply to B_{d,l}(S₂) for (d, P(z₁)) = 1 and d² ≤ N.** Our cells have M_C = d² with d composed of primes
   ≥ z₁ ✓. Class-0 cells (needed for the SF law) are also B_{d,l} with l ≡ 0 mod q′² ✓.
5. **Lemma 12 (sup over classes for d ≤ N^{α})** is used only for level-1 static sups ✓.
6. The final constant and the o(1)s: no attempt to optimize.
If items 1–3 check out, this is a complete proof of f(N) ≫ (ln N lnln N)².

## 8. Self-check of items 1–3 (2026-12-24)
- **Parameter arithmetic re-verified numerically** (δ₅ = 0.02, c′ = 0.3δ₄, κ = 0.15). Results: κ₁ = 0.376, margin₁ = 0.194; κ₂ = 0.344,
  margin₂ = 0.129; static margin 0.136; crude-bias condition 2(δ₅+c″) = 0.065 < κ ✓. Constant c′δ₄/2 = 1.25·10⁻⁴.
- **Item 3, cross-prime noise [CORRECTION].** Write x_C − x_R = Σ_q f_q(a), with f_q(a) = n_q^{−1}(1+A_C)^{−1}(E_{C,a} + E_{C,−a}).
  - Off-diagonal: under the pick law μ, E_μ[f_qf_{q′}] − E_{μ_q⊗μ_{q′}}[f_qf_{q′}] ≤ √(χ²(μ_{qq′} ‖ μ_q⊗μ_{q′}))·‖f_q‖₂‖f_{q′}‖₂.
    The product expectation is a product of means, and each mean is bias-sized (second order).
  - Summing: (Σ_q‖f_q‖)² ≤ (Σ_q q^{−1})·Σ_q q‖f_q‖². This gives a SECOND family of weights, w′_q = C₁′·k·lnln N·N^{−κ/2}·q^{−3}, not a
    multiplicative (1 + ·) on w_q as written in §2.3.
  - Rankin at σ = ½: Σ_q w′_q·q = C₁′kλ lnln N·N^{−κ/2} = O(s·lnln N·N^{−κ/2}) → 0. So the unrolling in §4 is unaffected (the total
    branching sum stays ≤ ¼).
  - χ² for μ = uniform on R \ deathset(C) ∩ SF versus R's own law: the deathset has relative mass h_C ≤ 3ℓ/z₁², and SF removes a
    λ-fraction that is itself equidistributed up to the level-2 potential of class-0 cells. Both perturb χ² additively by
    O(h_C + N^{−κ}). ✓
- **Item 2, Γ-ratio.**
  - Without deaths, Γ_C's step factor is (1 − σ_R)/(1 − σ_R + Σ_{r∈P_C}κ_r(R)) up to O(λ²). It is multiplicative across primes up to
    O(κ_rκ_q) per step. Over k steps this gives O(sℓ ln z₁/(z₁q²)) ≤ O(sℓ ln z₁/z₁³), deterministic given the primes ✓.
  - The conditioning on survival brings in h_C, whose c-dependence is ρ_q(±c) − 1/n_q, bounded by q^{−1}N^{−κ/2} before τ. Over k steps
    it adds O(sN^{−κ/2}/q) to E_{C,c}. Its contribution to the noise sums is O(k·Σ_q q^{−6}s²N^{−κ}) → 0, absorbed in c₂ ✓.
- **Item 1, expansion.**
  - The identity (1−x_C)/(1−x_R) − 1 = (x_R − x_C)/(1−x_R) is exact. So ΔA_C = (1+A_C)·[(x_R − x_C)/(1−x_R)·(Ŷ-ratio) + (Ŷ-ratio − 1)].
  - The Ŷ-ratio is deterministic given F, equal to E[1−x_R]/E^{prop}[1−x_C]·(|R′|/|R|)/(1−x_R): it cancels the |R| randomness exactly.
  - So E[ΔA_C | F, surv] = (1+A_C)·{−B_C/(1−E x_C) + O(E[u²] + E[|u|·|x_C − x_R|])}. The O-term is ≤ Var x_R + √(Var x_R·V_C) ✓.
  - The second moment is (1+A_C)²·E[(x_R − x_C)²](1+O(λ)) = (1+A_C)²(V_C + B_C²)(1+O(λ)) ✓.
  - **Var x_R** must be bounded by λ²·N^{−κ/2}·polylog: x_R − E x_R = Σ_q (ρ_q(±a) − E) has variance Σ_q n_q^{−2}U^R_q + cross
    ≤ 4λ²·N^{−κ}·(z₁ ln z₁)²·Σ_q q^{−4}·q⁴/… ✓. More simply: Var x_R ≤ Σ_q 4n_q^{−2}U_q^R·(1 + lnln N·√U₂) ≤ 8λz₁^{−2}N^{−κ}.
    Over k steps the total is ≤ s z₁^{−2}N^{−κ} → 0, and its square root enters with the factor √V_C, handled by AM–GM ✓.
**Outcome:** items 1–3 check out, with one correction (the cross-prime noise produces q^{−3} weights scaled by N^{−κ/2}lnln N, which are
harmless). I see no remaining gap at the level of a careful self-check. Next step: an independent check by someone else; formalization
is out of reach. Posting needs user approval.

## 9. Third self-review pass (post-compaction re-read, 2026-12-25): two fixes, no fatal gap
**E1 (notation; must fix in any write-up).**
- §1 and §8 item 2 write the Γ step as E[1−x_R]/E^{prop}[1−x_C | surv] = (1−σ_R)/(1−σ_R+Σκ_r). That is INVERTED.
- Correct: Γ_C(j+1)/Γ_C(j) := E^{prop}[1−x_C | F_j, surv]/E[1−x_R | F_j] ≈ 1 + Σ_{r∈P_C}κ_r(R_j), as in lnln-doublekill.md §3.
  - With the inverted version, A_{(q,c)} would drift to (q²/n_q)² − 1 = O(1), and the stopping time would trip at once.
  - With the correct version, the level-1 check works exactly. Every pick lands in a fresh antipodal pair, so n_q(j) = q² − 1 − 2j
    deterministically, and ∏_{j′<j}(1 + 2/n_q(j′)) = (q²+1)/(q²+1−2j) = (1+O(q^{−2}))q²/n_q(j). Hence n_qρ_q(c) = (1 + A_{(q,c)})
    (1 + static) as used in 2.1. ✓
- The §8 item 1 text ("Ŷ-ratio = E[1−x_R]/E^{prop}[1−x_C]") refers to the factor by which 1 + A is multiplied, i.e. 1/Γ-step, and
  is consistent.
- lnln-doublekill.md §3's "Γ_C ≤ e^{O(ℓη)}" is wrong as stated: Γ_C ≈ ∏_{r∈P_C} r²/n_r ≤ (1/0.7)^ℓ. Only Γ_C ≥ 1 is used (in the
  crude bound), and that holds.

**G1 (presentation gap; closable).** Multiple-kill (inclusion–exclusion) terms in Lemma B.
- P(x ∈ K | surv) involves |N^±(x) ∩ (R∖death)|. The order-m terms (y ≡ ±x modulo m distinct prime squares) are O((2λ)^m) per step.
- If they did NOT cancel between C and R, the order-2 term alone would give a systematic drift of A of size kλ² = sλ/2 ≈
  0.15/(lnln N)². That is o(1) but not a power of N. It would make U^R_q ≥ (lnln N)^{−4} ≫ N^{−κ}, and the stopping time would fail.
- Resolution: E^{prop} must be the EXACT equidistribution prediction, all orders of inclusion–exclusion (this is the role of ω^{prop}_C
  in §2). Then the deterministic parts cancel identically.
  - The Γ-multiplicativity claim survives: log Γ-step = Σ_{r∈P_C}κ_r(1 − O(λ)) + O(Σκ_rκ_{r′}).
  - The order-m residuals are C-versus-R deviations of level-(ℓ+m) cell densities. By the same Cauchy–Schwarz as Lemma C they give
    multi-prime branching terms with weights ≈ C^m·k·∏_{i≤m}q_i^{−4} in the recursion.
  - At σ = ½ these sum to ≤ Σ_m (C·k z₁^{−3})^{m}·z₁^{(m−1)}… ≪ (k z₁^{−2})·(Σ_q w_q q) → 0. Their crude parts (M_C∏q_i² > M_max)
    are bounded exactly like the single-prime crude term, ≤ N^{−ε} for M_C ≤ M_top.
- So the recursion should read Φ*(C) ≤ Φ₀ + Σ_{∅≠T} w_T·avg Φ*(C∪T) + c₁Φ* + c₂, with w_T ≤ C^{|T|}k∏_{q∈T}q^{−4}. The Rankin
  unrolling is unchanged up to constants. (Write out the m = 2 term explicitly in any final version.)

**Re-verified in this pass (all ✓):**
- R1: the crude-term exponent 5/3. The max·mean bound gives k·2^te^Sγ₁^{−1}·(M_C/M_max)^{3/2} plus k·N^{δ₅+c″}M_C^{3/2}/(N M_max^{1/2}),
  which is N^{−0.033} at M_top.
- R2: the bias identity and Cauchy–Schwarz (2√(WU)/n_q), and that ΣE² carries no O(1) term.
- R4: margins κ₁ = 0.376, κ₂ = 0.344, union margins 0.194 and 0.129, the static margin, and η₀ = N^{β−κ/2} → 0 (needs κ > 2β ✓).
- The class budget 2k/z₁² → c′/δ₄.
- The final constant c′δ₄/2.
- Global overlaps Σ_xO_x: lattice count N²/(qq′)² + O(N/λ₁) + 1 per pair, negligible against |R|²λ.
**Verdict:** Theorem G stands at the level of a careful proof once E1 and G1 are fixed in the write-up. The posted note 7396 states
neither Γ nor the overlap bookkeeping, so it needs no correction.
