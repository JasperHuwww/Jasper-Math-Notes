# Testing (SQ) on the square-type sets: the pseudosquare connection (JasperHuwww, 2026-12-24)

Direction chosen: item 3 of the plan (thmG-node-feedback.md §5): test (SQ) against the odd squares and the valid squares family F2,
using GRH (a proved theorem in this cluster). (SQ) is restated here for a set A that is antipode-free mod q² for q ≤ y:
  |S_y(A) ∩ [1,N]| ≤ N^{1+o(1)}·∏_{q≤y}(1 − |A_q|/q²) + (log N)^{O(1)},  with S_y(A) := {n : n mod q² ∉ −A_q ∀ odd q ≤ y}.
Test sets:
- (T0) A = odd squares. This is NOT antipode-free at q ≡ 1 (4), so it lies outside (SQ)'s hypothesis; it is a calibration only.
- (T1) A = F2 = {u² : u ≤ √N odd, u mod q² ∈ U_q (×i-orbit halves) for q ≡ 1 (4), q ∤ u for q ≡ 3 (4)}. This set is antipode-free
  for all q ≤ y (sp-threshold.md §2).
  - Then A_q = unit squares for q ≡ 3 (4), and A_q = U_q² (half of the unit squares, antipode-free) for q ≡ 1 (4).
  - Predicted density of S_y(A): ½ per prime q ≡ 3 (4) and ¾ per prime q ≡ 1 (4).

## 1. Low range: (SQ) holds for T0/T1 when π(y) ≤ c₀·log₂N (GRH) [PROOF sketch; uses GRH ⇒ Lindelöf ⇒ Σ_{n≤x}χ(n) ≪ x^{1/2}(qx)^ε]
- Split n = t·n′ with t | P(y) squarefree (the primes dividing n exactly once) and (n′, P(y)) = 1. Each local condition is then a
  condition on characters of 2-power order mod q (or q²) evaluated at n′, with t fixed.
  - Quadratic conditions (T0, and q ≡ 3 (4) in T1): indicator (1 ± χ_q)/2, Fourier L¹ norm exactly 1.
  - For q ≡ 1 (4) in T1: the indicator of U_q² in characters of order 2^{v_q+1} has L¹ norm ≤ C₂ (absolute constant).
- Expanding the product: the trivial character gives the main term N∏δ_q·(1+o(1)). Every other term is ≪ (N/t)^{1/2+ε}e^{O(εy)}.
  Summing over t contributes ∏_q(1 + q^{−1/2}) = e^{O(√y)}.
- Hence |S_y(A)∩[1,N]| = N∏δ_q(1 + o(1)) whenever N^{1/2+ε}·∏_q(L¹_q) ≤ N^{1−ε}∏δ_q:
  - T0: c₀ = ½;
  - T1: c₀ = ½/(1 + ½log₂(4/3) + ½log₂C₂) ∈ (0, ½).
  The main term equals (SQ)'s prediction up to local factors ✓.

## 2. High range: (SQ) holds vacuously when y ≥ C(log N)² (GRH) [PROOF sketch; [LIT] least prime with χ(p) = 1 is ≪ (log q)² under GRH]
- S_y(T0) ⊆ {n : (−n/q) = −1 for all q ≤ y, q ∤ n}, and S_y(T1) contains points of the same kind.
- Take any n ∈ S with ν := the squarefree kernel of −n. The real character χ = (ν/·)·(fixed character mod 4) has value −1 at every
  prime q ≤ y with q ∤ n. Under GRH the least prime with χ(q) = +1 is ≪ (log n)², so y ≪ (log n)².
- Hence S_y ∩ [1,N] = ∅ once y ≥ C(log N)².

## 3. Middle range c₀·log₂N < π(y), y < C(log N)²: (SQ) for T1 ⇒ a pseudosquare-type conjecture [PROOF of the implication]
- **Orbit structure.** The sign-pattern box P_y := {n : (n/q) = +1 for q ≡ 3 (4), (n/q) = −1 for q ≡ 1 (4), q ∤ n, all q ≤ y} lies
  inside S_y(T1): if −n is a non-square, it is not in U_q² ⊆ squares.
- P_y is closed under n ↦ n·m² for (m, P(y)) = 1. So with n₀ := min P_y: |S_y(T1)∩[1,N]| ≥ |P_y∩[1,N]| ≥ c√(N/n₀)/ln y.
- Apply (SQ) at N := Λ^{1−ε}, where Λ := 2^{π₃(y)}(4/3)^{π₁(y)} ≈ 2^{0.71π(y)}. The prediction is then ≤ polylog, so
  √(N/n₀) ≤ polylog, i.e. **n₀ ≥ 2^{(0.71−o(1))π(y)}.**
- Compare the least pseudosquare N_x (least nonsquare n ≡ 1 (8) with (n/q) = +1 for all odd q ≤ x):
  - GRH lower bound (Weinberger): N_x ≥ exp(c√x). The same proof gives n₀ ≥ exp(c√y) for P_y (§2).
  - GRH upper bound (Schinzel): N_x ≤ 4^{(1+o(1))π(x)}.
  - Conjectured truth (Lukes–Patterson–Williams heuristic): ≈ 2^{π(x)}.
  - The bound (SQ) forces, n₀ ≥ 2^{0.71π(y)}, is of exactly this conjectural strength. It is far beyond the GRH bound exp(c√y),
    and it is **open**.
- **Conclusion:** (SQ) is at least as hard as a pseudosquare-type lower bound. Together with its failure to imply polylog
  (thmR-randommodel.md §4), (SQ) should be dropped as a target.

## 4. Why the small-prime conjecture (SP) escapes this reduction [PROOF of the obstruction to the reduction; INSTINCT that SP is easier]
- The reduction needs a box that is antipode-free at ALL primes ≤ y and closed under n ↦ n·m^L with L bounded.
  - An antipode-free class set H_q that is a union of cosets of the L-th powers needs −1 ∉ (Z/q²)^{*L}. For q ≡ 1 (mod 2^v) with
    2^v ∤ L this fails. So L ≥ 2^{max v_q} ≈ y, and the orbits {n₀m^L} have size (N/n₀)^{1/L}: useless.
  - Restricting SP to q ≡ 3 (4) makes it FALSE: the squares coprime to P(y) are antipode-free there and number ≈ √N/ln y.
- So SP must use primes of every splitting type in Q(i), Q(ζ₈), Q(ζ₁₆), … This matches the ½-law (sp-threshold.md §2; NOTE: that law is not universal, since x²+c and Dickson families reach 1.2047·log₂N, see sp-attack.md): the θ-family
  x^n pays ½ exactly at the primes splitting completely in Q(ζ_{2n}), a set of density 1/n = θ (Chebotarev). Any proof of SP must see
  the infinitely many cyclotomic layers at once.
- [INSTINCT] Heuristic statement of SP's difficulty: a CRT box that beats N·2^{−π(y)} must come from an algebraic family whose "free
  primes" form a Chebotarev set of density 1 − θ. Antipode-freeness at the remaining primes costs ½ each, giving (N·2^{−π})^θ ≤ the
  bound. A proof would need an inverse theorem "large box ⇒ algebraic family with Chebotarev free set". That is a square-moduli,
  all-layers analogue of the Green–Harper inverse large sieve question.

## 5. Net effect on the plan
- Item 1/2 ((SQ) ⇒ polylog): dead. (SQ) does not imply polylog, AND it is pseudosquare-hard.
- Item 3: done for T0/T1. The GRH ranges are explicit; the middle range is pseudosquare-type.
- Surviving target: SP (sp-threshold.md), with the new structural requirement of §4.
