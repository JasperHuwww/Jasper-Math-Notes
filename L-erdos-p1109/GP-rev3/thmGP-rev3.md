# Theorem G_P on revision 3: ≫ (ln N lnln N)² primes with pairwise squarefree sums [GRH] (JasperHuwww, 2026-12-27)

Status: **[PROOF modulo the rev3 Theorem G proof (`../rev3/theoremG-completion.md` + `theoremG-merged.md` + `O1-closure.md`) and
GRH]**. Written 2026-12-27 by the desktop continuation of CLI session dbab1413. Self-checked once, then **one independent subagent referee pass (2026-12-27): no FATAL, no GAP;
Lemma P, Corollary P, every M_top/M_max/ρ use and the params re-derived; n6 confirmed obsolete; only fix was to the unneeded backup
set (§5)**. Still Claude-only review; rev3 itself is human-unrefereed. Not posted; nothing here is to be posted without the user's approval.
Supersedes `../thmGP-primes.md`, which rested on the pre-repair proof (defects D1–D8).
GRH is a theorem inside the ProofMesh cluster; outside it this is a GRH-conditional result.

## Statement

Let 𝒫 := {p prime : p ≡ 1 (mod 4), √(2N) < p ≤ N}.

**Theorem G_P.** Assume GRH for Dirichlet L-functions. For N large there is A ⊆ 𝒫 with a + a′ squarefree for all a, a′ ∈ A
(a = a′ included) and
  |A| ≥ (c′δ₄/2 − o(1))(ln N · lnln N)² = (1.25·10⁻⁴ − o(1))(ln N · lnln N)²,
with the rev3 parameters δ₄ = 0.0289, c′ = 0.3δ₄. **Same constant as Theorem G** (the pre-repair draft had 3.1·10⁻⁵ because it
used δ₅ = 0.01).

This improves Thm P (research-log row 50; GRH; (ln N)² lnln N primes) by a factor lnln N.

## 1. The construction (rev3 with three changes)

- **(P1) Base set.** D_P := 𝒫 ∩ S₂, where S₂ is Konyagin's random-halves set (merged §2) for P₁ = {2 < p < z₁}. Since every n ∈ 𝒫
  is a prime > √(2N) > z₁, we have 𝒫 ⊆ S₁, and n is a unit mod p² for every p ≤ √(2N).
- **(P2) Step 0 is vacuous.** No n ∈ 𝒫 is ≡ 0 (mod q²) for q ≤ √(2N), so R₀ = D_P. Alive classes mod q² (q ∈ P_H) at time 0 are
  the **units**: n_q(0) = φ(q²) = q² − q. They are closed under c ↦ −c and never self-antipodal (q odd). Each pick a (a unit)
  kills exactly the two alive classes ±a. So n_q(j) = q² − q − 2j is deterministic (rev3 §2.1 holds verbatim), and
  n_q(j) ≥ q² − q − 2k ≥ 0.69q² (class budget 2k/z₁² → 0.3, and q/q² ≤ 1/z₁ → 0).
- **(P3) Smooth normaliser.** Cells use unit classes only (a cell with a non-unit class is empty; rev3 §2.0 convention). Put
  d̂(C) := 2^{−t}|𝒫|/φ(M_C), and define Ŷ_C(0) := d̂(C), Ŷ_C(j+1) := Ŷ_C(j)(1 − m_C(j)), A_C := Y_C/Ŷ_C − 1 as in rev3.
  - d̂ is exactly multiplicative: d̂(C ∪ (Q,b)) = d̂(C)/φ(M_Q) = d̂(C)/n_Q(0). **So every ξ in rev3 is identically 0**, and
    ν_{C,Q}(0) = 1 exactly (rev3 Lemma 3.1′, first bullet), with no step-0 factor.
  - The price: A_C(0) now carries the deterministic prime-count deviation e_C (Lemma P below). It is controlled at every
    modulus M_C ≤ N, crudely beyond √N.
- The greedy, the double kill on P_H = [z₁, Q₁], the big-prime kill on P_B = (Q₁, √(2N)], and the output are as in rev3. **Every
  pick is in the output**: 2a is squarefree for an odd prime a, so rev3's "every pick squarefree" paragraph (O1-closure §1) and
  defect D2 do not arise.

**Validity** (merged Lemma 2.1, formalised in `../rev3/TheoremG_Support.lean` as `greedy_output_admissible`): p = 2 since
a ≡ 1 (4); p ∈ P₁ by the antipode-free halves; z₁ ≤ p ≤ √(2N) by the double kill; p > √(2N) since a + a′ ≤ 2N; 2a squarefree.

## 2. The static input (replaces K1 and Lemma O.1)

**(GRH-K)** Under GRH, for every modulus m ≥ 1 and every unit class b mod m:
  π(N; m, b) − π(√(2N); m, b) = (li N − li √(2N))/φ(m) + O(√N · ln²(mN)).
For m ≤ N this is the standard consequence of GRH (explicit formula + partial summation). For m > N both sides are
O(ln(mN)) trivially (the count is ≤ 1, and N/φ(m) ≪ lnln m). Also |𝒫| = ½(li N − li √(2N)) + O(√N ln²N).

**Lemma P (initial deviations) [PROOF | GRH].** For every cell C with M_C ≤ N:
  E_halves A_C(0)² = e_C² + Var X_C/d̂(C)², where X_C := |D_P ∩ C|, e_C := E X_C/d̂(C) − 1 = |𝒫 ∩ C|φ(M_C)/|𝒫| − 1,
and
- (i) e_C² ≤ C·M_C²(ln N)⁶/N;
- (ii) Var X_C/d̂(C)² ≤ C·3^t·M_C·N^{−1/2}(ln N)^{4+o(1)} = N^{δ₄ ln 3 + o(1)}·M_C/√N.

*Proof.*
- The identity is mean² + variance; E X_C = 2^{−t}|𝒫 ∩ C| exactly (each half-indicator has mean ½, independently over p ∈ P₁,
  and n is a unit mod p²).
- (i) |𝒫 ∩ C| counts primes in one unit class mod 4M_C (with the condition ≡ 1 mod 4); φ(4M_C) = 2φ(M_C) as M_C is odd. By
  (GRH-K), |𝒫 ∩ C| = |𝒫|/φ(M_C) + O(√N ln²N), so |e_C| ≪ φ(M_C)√N ln²N/|𝒫| ≪ M_C ln³N/√N. This is the claim when M_C ≤ √N.
  When √N < M_C ≤ N use the trivial |𝒫 ∩ C| ≤ N/M_C + 1 ≤ 2N/M_C: then |e_C| ≤ 1 + 2Nφ(M_C)/(M_C|𝒫|) ≤ 5 ln N, and
  e_C² ≤ 25 ln²N ≤ M_C² ln⁶N/N since M_C²/N ≥ 1. **This case is used**: M_top = N^{0.5276} > √N, so cells with
  √N < M_C ≤ M_top rely on the crude bound (fine by p2).
- (ii) For units n, n₀ and p ∈ P₁ put τ_p(n,n₀) = +1 if n₀ ≡ n, −1 if n₀ ≡ −n (mod p²), 0 otherwise. Then
  E[ξ_p(n)ξ_p(n₀)] = ¼(1 + τ_p) and
    Var X_C = 2^{−2t} Σ_{∅≠T⊆P₁} Σ_{σ∈{±1}^T} (∏_{p∈T} σ_p) Σ_{n∈𝒫∩C} #{n₀ ∈ 𝒫∩C : n₀ ≡ σ_p n (mod p²) ∀p ∈ T}.
  The inner count is primes in (√(2N), N] in one unit class mod 4M_C d_T². By (GRH-K) it is (li N − li √(2N))/φ(4M_Cd_T²) +
  O(√N ln²(N M_C d_T²)). The main term depends on neither σ nor n, and Σ_σ ∏σ_p = 0 for T ≠ ∅, so the main terms cancel
  exactly. ln d_T² ≤ 2θ(z₁) = O(ln N lnln N). Summing the errors over the 3^t − 1 pairs (T, σ):
    Var X_C ≤ C·2^{−2t}·3^t·|𝒫 ∩ C|·√N (ln N lnln N)².
  Divide by d̂(C)² = 2^{−2t}|𝒫|²/φ(M_C)² and use |𝒫 ∩ C| ≤ 2N/M_C, |𝒫| ≫ N/ln N. ∎

Remarks.
- Only the trivial upper bound |𝒫 ∩ C| ≤ 2N/M_C is used in (ii), so (ii) holds for all M_C ≤ N; no lower bound on primes in
  progressions beyond √N is needed. This is why the smooth normaliser (P3) is better than the exact one used in the pre-repair
  draft, which forced M_max ≤ N^{1/2−c″} and hence M_top ≈ N^{0.40}.
- 3^t = N^{δ₄ ln 3 + o(1)} = N^{0.0318} (t = π(z₁) = (1 + o(1))δ₄ ln N).

**Corollary P (replaces Lemma O.1's conclusion).** With α := N^{2a+o(1)} and M_top := N^{m_top}, m_top := min(½ + 2a − δ₄ln 3,
½ + a) − 5ε = 0.5276, for every C with M_C ≤ M_top:
  E A_C(0⁺)² = E A_C(0)² ≤ α(M_C/M_top)^{1/2}.
*Proof.* (ii): N^{δ₄ln3}M_C/√N ≤ N^{δ₄ln3−1/2}(M_CM_top)^{1/2} ≤ N^{2a−ε}(M_C/M_top)^{1/2}, using m_top < ½ + 2a − δ₄ln 3 (p1).
(i): M_C²/N ≤ (M_C/M_top)^{1/2}M_top²/N ≤ N^{2a−ε}(M_C/M_top)^{1/2}, using m_top < ½ + a (p2). ∎

## 3. Static events (replaces the K1 parts of (S_st) and O1-closure §4(a))

- **|D_P|.** Lemma P with C = ∅: e_∅ = 0 and Var|D_P|/(E|D_P|)² ≤ N^{δ₄ln3−1/2+o(1)} → 0. So |D_P| ∈ [½, 3/2]E|D_P| w.h.p.,
  E|D_P| = 2^{−t}|𝒫| = N^{1−δ₅−o(1)}, hence |R_j| ≥ N^{1−a−o(1)} before τ (rev3 Lemma 4.1(a); the 1/ln N is inside o(1)).
- **Static sups |D_P ∩ (V,b)| ≤ 2d̂(V) for all M_V ≤ N^{m₃}, m₃ := 0.18** (rev3 uses 0.38).
  - Deterministic part: |e_{(V,b)}| ≤ CM_V ln³N/√N ≤ ¼ for m₃ < ½ (n3P′).
  - Random part: Chebyshev with Lemma P(ii) and a union over ≤ M_V classes:
    P(fail) ≤ Σ_{M_V≤N^{m₃}} M_V · 16N^{δ₄ln3+o(1)}M_V/√N ≤ N^{δ₄ln3 − 1/2 + 2.5m₃ + o(1)} → 0 (n3P).
  - These give F_V ≤ 8N^{c″} for Y < M_V ≤ N^{m₃}, exactly as rev3 uses them (Lemma 3.1′ and O1-closure §4(a)).
- **Per-class factor above N^{m₃}:** pathwise F_V ≤ 2N^{a+o(1)} (crude count N/M_V + 1 of integers over |R|), unchanged. Its
  Rankin row becomes kL·N^{a−m₃/2}·polylog → 0 (n2P: m₃/2 > a).
- (S_st) is defined with these events; on its failure τ = 0 and the stopped potential is Φ₀, bounded by Corollary P.

## 4. Line-by-line transfer of the rest of rev3

Every other ingredient of rev3 uses only: CRT; the unit structure of alive classes; crude counts #{n ≤ N in a class mod M} ≤
N/M + 1 (valid for subsets of the integers); |R| ≥ N^{1−a−o(1)}; Mertens sums (K2). Checked item by item:

| rev3 item | prime version |
|---|---|
| §2.0 normaliser, empty cells | d̂ of (P3); A_∅(0) = |D_P|/E|D_P| − 1, |A_∅(0)| ≤ ½ on (S_st) |
| §2.1 n_q deterministic | n_q(j) = q² − q − 2j (P2) |
| §2.2 sign point | unchanged (pure algebra) |
| §2.3 D8 big-prime floor E = N^{a−β} | unchanged (crude counts) |
| §3 Lemma B, Lemma S, beyond, Z²-weighted second moment | unchanged; per-class mass ≤ (N/M + 1)/|R|; M_max = N^{0.596} so the +1 piece is N^{a+m_max/2+β−1} = N^{−0.57} (b1P) and the y = a term Z·M_max·N^{2a−2} is tiny |
| §4 Lemma 3.1′ | ν(0) = 1 exactly with ξ = 0; per-class factors as in §3 here; crude rows use n1 and n2P |
| §5 Lemma O.1 | replaced by Corollary P (no step 0); constraint o1 disappears |
| §6 bias, death set (or Lemma 5.1′, §12), noise; O1-closure Lemmas O.2–O.4 | unchanged: O.2 needs Σ_{b alive}φ_q(b,a) = 0, true because alive units are closed under negation and distinct from their negatives; ξ-terms vanish |
| §7 recursion table, Lemma 6.1′ | unchanged with the new M_top, M_max; terminal cells M > M_top: Φ* ≤ B₀ = N^{2a+o(1)} by Lemma 4.1(b) (Ŷ_C ≥ N^{1−a−o(1)}/M_C, Y_C ≤ N/M_C + 1) |
| §8 Lemma 7.2 fixed point | unchanged (abstract, formalised) |
| §9 closure | (S0′): n4, n5; (S1): c6, s1; (S2) or its removal (§12); (S3): Φ*(∅) ≤ 6(αM_top^{−1/2} + E) → 0; static events: §3 here |
| (S0′) at time 0 | |A_{(U,b)}(0)| ≤ |e| + halves part; |e| ≤ Y ln³N/√N ≪ ε_N, and the halves part is in Φ₀ |

## 5. Parameters (`params_gp.py`, stdlib only)

δ₄ = 0.0289, δ₅ = δ₄ ln 2 = 0.02003, δ₄ ln 3 = 0.03175, c′ = 0.3δ₄, c″ = c′/0.69 = 0.01257, a = 0.0326; m_top = 0.5276,
m_max = 0.5958, ρ = m_top/2 − 2a = 0.1986; m₃ = 0.18; β = 0.1, y = 0.035, κ = 0.045 (rev3's).

| id | quantity > 0 | value |
|---|---|---|
| n1 | y − 2c″ | +0.0099 |
| n2P | m₃/2 − a | +0.0574 |
| n3P | ½ − δ₄ln 3 − 2.5m₃ | +0.0183 |
| n3P′ | ½ − m₃ | +0.320 |
| n4 | m_top/2 − 2a − 2y | +0.1286 |
| n5 | β − a − 1.5y | +0.0149 |
| s1 | β − a − κ | +0.0224 |
| c6 | ρ − κ | +0.1536 |
| p1 | ½ + 2a − δ₄ln 3 − m_top | +0.0058 (ε = 10⁻³ already subtracted 5 times) |
| p2 | ½ + a − m_top | +0.0050 (same) |
| b1P | 1 − a − m_max/2 − β | +0.570 |
| y = a | 1 − a − 2ε − m_max | +0.370 |

- **n6** (O1-closure §5, piece "η𝓛"): ρ − 2β − 1.5y = −0.054 at these parameters. rev3 dropped it: the completion's potential
  theorem (§8) has only the additive kinds α(M_C/M_top)^{1/2} and E, and `params_check.py` does not list n6. **Backup** in case
  the retired 𝓛-routing were revived: (c′, y, β, κ) = (0.3δ₄, 0.0278, 0.076, 0.02) passes every constraint above, n6 (+0.0049)
  and the then-revived c7: κ > c″ (+0.0074); smallest margin n5 = +0.0017 (referee-checked; the first backup with κ = 0.01 failed
  c7). A revived c8-type level-2 static sup up to Q₁⁴ = N^{0.31} would NOT follow from Lemma P (reach N^{0.187}) and would need its
  own argument; it is not needed in rev3.
- Final count k = ⌊s/(2λ)⌋ = (c′δ₄/2 + o(1))(ln N lnln N)², all picks kept.

## 6. Risks and what a referee should check

1. Everything rests on rev3 being correct (no human check; see `../rev3/RECORD-theorem-g.md`).
2. The smooth normaliser moves the prime-count irregularity from ξ into A_C(0). Check that no rev3 step needs A_C(0) small for
   cells with N^{m₃} < M_C ≤ M_top beyond what the potential bound Φ₀ ≤ α(M_C/M_top)^{1/2} gives. (I found none: all such uses
   go through Φ* or through the pathwise F_V ≤ 2N^a.)
3. (GRH-K) for moduli m > N is used only through its trivial form.
4. Single primes q ∈ (N^{0.09}, N^{0.1}] are above the static range N^{m₃}, so they get only the pathwise per-class factor
   F_q ≤ 2N^a. rev3 §4/§9 use F_q only through the O1-closure rows (covered by n2P); merged Lemma 4.1(c) (level-1 sups up to
   Q₁) is superseded there. A referee should confirm that no remaining step needs F_q ≤ N^{c″} for q ≤ Q₁.
   *Self-check (grep of rev3):* the only other single-prime use is completion §4 l.143, "for q² > Y, Ũ_q ≤ F_q and
   Σ_j F_q/n_q ≤ kN^{c″}/Y". For N^{m₃} < q² ≤ Q₁² use F_q ≤ 2N^{a}: Σ_j F_q/n_q ≤ 3kN^{a}/q² ≤ N^{a−m₃+o(1)} → 0. The pair
   terms of l.138–142 with M_{qq′} > N^{m₃} sum over k steps to kN^{a−m₃/2+o(1)} → 0 (n2P). Covered.

## 7. Remarks

- Unconditionally, Bombieri–Vinogradov saves only log powers on average, but Lemma P(ii) needs a power saving against 3^t; the
  unconditional prime version stays open (as in row 50).
- The k-free analogue and the G∞-type infinite prime sequence are not attempted here.
- **Constant (side check, NOT claimed, unaudited).** δ₄ = 0.0289 was chosen in the pre-repair notes only to make δ₅ = 0.02
  ("optimizing constants is not attempted"). Maximising θδ₄²/2 (θ = c′/δ₄ = class-budget fraction, c″ = θδ₄/(0.99 − θ)) over the
  exponent constraints alone (scratch script constopt.py, margins ≥ 0.002) gives ≈ 1.25·10⁻³ for Theorem G (δ₄ = 0.112, θ = 0.2,
  β = 0.196, y = 0.059, κ = 0.002, m₃ = 0.216) and ≈ 7.4·10⁻⁴ for G_P (δ₄ = 0.070, θ = 0.3, β = 0.175, y = 0.063, m₃ = 0.162).
  Quick audit (grep of every N^{…δ₅…}, N^{…β…} exponent in completion and O1-closure, 2026-12-27): the only extra condition
  is 2y + δ₅ < ½ (O1-closure §5, second piece; G: 0.195, G_P analogue 2y + δ₄ln3 = 0.157), satisfied. Merged Lemma 4.1(c)–(d)
  (c4, c7) are retired by O1-closure/D8. Small κ is fine (only N^{−κ/2}·N^{o(1)} → 0 is used). So the larger constants look
  admissible, but this is a one-pass grep, not a review. The order (ln N lnln N)² is what matters; remark only.
