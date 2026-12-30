# Theorem L: Konyagin's bound with a log-power factor (line-checked 2026-12-24; UNPOSTED)

**Theorem L.** ES_N, BR_N ≪ N^{11/15}(log N)^{A} for an absolute constant A.
Konyagin (Izv. Math. 68 (2004)) has N^{11/15}·exp(O(log N/√loglog N)). That is still the record as quoted by van Doorn–Tao,
arXiv 2512.01087.

**Key proposition.** Fix θ ∈ (0, 1]. For Y = X^θ, the number of 4-clusters (4 fractions a/p², p ≤ X prime, 0 < a < p², in a window
of length Y/X⁴) satisfies C4(Y) ≪_θ Y⁴(log Y)^{A}.
Deduction (row 93 bookkeeping, Konyagin's (2.4)–(2.7)):
  π(X)Z² ≤ πNZ + 4X⁴Z/Y + C4(Y)Z².
Take Y with C4(Y) ≤ π(X)/2, i.e. Y ≍ (X/(log X)^{A+1})^{1/4}. Then Z ≪ N/X + X^{11/4}(log X)^{(A+1)/4}, and X = N^{4/15} gives the theorem.

## Proof of the proposition
**Step 0 (clusters → lines).**
- Let a cluster be (a_i/p_i²), i ≤ 4. Put u = (p_i²) and Δ = a ∧ u. Then |Δ_ij| = p_i²p_j²|a_j/p_j² − a_i/p_i²| ≤ Y.
- Δ_ij ≠ 0, since a_i/p_i² = a_j/p_j² with 0 < a < p² forces p_i = p_j. Fractions with the same p differ by ≥ 1/p² > Y/X⁴, so the primes are distinct.
- L := span(a, u) has primitive Plücker vector m = Δ/g, H(L) = max|m_ij| ≤ Y/g, and all m_ij ≠ 0.
- Given (L, u, g), a lies in a coset a0 + Zu of L ∩ Z⁴ (u is primitive), and 0 < a_1 < p_1² leaves ≤ 1 choice per sign.
- Hence C4(Y) ≤ 2 Σ_{H(L)≤Y} (Y/H(L))·n(L), with n(L) = #{distinct primes p_i ≤ X : (p_i²) ∈ L}.
**Step 1 (points → an elliptic curve, explicit heights).**
- Let w1, w2 be a reduced basis of L ∩ Z⁴ (|w1||w2| ≍ H(L), |w_i| ≤ Y). Then u = Aw1 + Bw2 with A, B ∈ Z, |A|, |B| ≪ X².
- (p_i) gives the point (A : B, z = ∏p_i) on C′: z² = ∏_i ℓ_i(A, B), ℓ_i = Aw1_i + Bw2_i. This is a binary quartic with integer coefficients ≪ Y⁴
  and the rational root (A0 : B0) = (w2_1 : −w1_1).
- A unimodular change of variables (s, t) moving that root to t = 0, followed by x = a3s/t, y = a3z/t², gives a Weierstrass model
  W_L: y² = x³ + a2x² + a1a3x + a0a3², with coefficients Y^{O(1)}.
- The point R has h(x(R)) ≤ 2 log X + O(log Y). The map cluster ↦ R is injective, since R determines (A : B), hence u, hence (p_i).
- W_L has full 2-torsion (the roots ℓ_i are rational). It is Q-isomorphic to E′: y² = x(x − a′)(x − b′), with (a′, b′) = (a, b)/s².
  Here a = m12m34, b = m13m24, a − b = −m14m23, and s² is the largest square dividing gcd(a, b) (2-adic adjustment aside). The change
  of model has height Y^{O(1)}.
- Silverman's height-difference bound [LIT, Math. Comp. 55 (1990)]: |ĥ − ½h(x)| ≤ (1/8)h(j) + (1/12)h(Δ) + O(1) = O(log Y). Hence
  ĥ(R) ≤ R0² := log X + C log Y.
**Step 2 (lattice covering).**
- E′(Q)/tors with √ĥ is a rank-r lattice with minimum ρ. Packing balls of radius ρ/2 inside radius R0 + ρ/2:
  n(L) ≤ |E′(Q)_tors|·(1 + 2R0/ρ)^r ≤ 16(1 + 2R0/ρ)^r.
- Complete 2-descent: r ≤ 2ω(2a′b′(a′ − b′)) ≤ 2 + 2Σ_{ij} ω(m_ij).
- Petsche [LIT, VERIFIED in the arXiv text math/0508160, Thm 2]: ĥ(P) ≥ log|Δ_min|/(10^{15}σ⁶ log²(104613σ²)) for non-torsion P ∈ E(Q),
  where σ = log|Δ_min|/log 𝒩.
**Step 3 (bad reduction is visible) [PROOF].**
- Every odd p | a′b′(a′ − b′) divides 𝒩.
  - If p ∤ gcd(a′, b′): the reduction has a double root, and c4 = 16(a′² − a′b′ + b′²) is a p-unit, so the model is minimal with
    multiplicative reduction.
  - If p | gcd(a′, b′) (then v_p(gcd) = 1 by maximality of s): E′ is the twist by a ramified quadratic character of
    y² = x(x − a′/p)(x − b′/p), which has good or multiplicative reduction at p. So E′ is additive at p.
- Hence ω(𝒩) ≥ r/2 − 2, and log𝒩 ≥ (r/3)log(r/3) − O(1) by the prime number theorem (Naccarato's Lemma 4.5).
**Step 4 (uniform per-line bound).** For every line, n(L) ≤ X^{O(logloglog X/loglog X)}.
- σ ≤ log|Δ_min|/log𝒩 and log|Δ_min| ≤ C log Y give
  (R0/ρ)² ≤ C log X·σ⁵ log²σ/log𝒩 ≤ C(log X)⁶(loglog X)²/(r log r)⁶ for r ≥ r0.
- Maximising r·log(1 + 2R0/ρ) over r ≤ C log X/loglog X gives o(log X); the maximum is at r ≍ log X/loglog X.
- For r < r0: n(L) ≤ 16(log X)^{O(1)}.
**Step 5 (good lines).** Call L, with H(L) = h ≥ √Y, good if rad(∏m_ij) ≥ h^{1/2} and gcd(a, b) ≤ h^{1/4}.
- By Step 3, rad_odd(Δ_min) ≥ h^{1/2}/(2h^{1/4}). So σ ≤ log(16h^{12})/log(h^{1/4}/2) ≤ 49, and log|Δ_min| ≥ ¼ log h − 1 ≥ ⅛ log Y − 1.
- So R0/ρ ≤ C(θ) and n(L) ≤ 16K²∏_{ij}K^{2ω(m_ij)}, with K = 1 + 2C(θ).
**Step 6 (averaging over the Plücker quadric).**
- AM–GM: ∏_{ij} f(m_ij) ≤ (1/6)Σ_{ij} f(m_ij)⁶. The S4-action permutes the six coordinates, so it suffices to bound
  Σ_{H(L)≤h} K^{12ω(m12)}.
- With m12 = c and m34 determined by the Plücker relation, the count is ≤ #{(m13, m14, m23, m24) ∈ [−h, h]⁴ : c | m13m24 − m14m23}
  ≤ (3h/c)⁴·#{M ∈ M2(Z/c) : det M ≡ 0} ≤ 81h⁴·∏_{p|c} p/(p − 1)/c.
- Lemma: #{det ≡ 0 mod p^k} ≤ p^{3k}·p/(p − 1). Sort by the valuation j of the first row: ≈ p^{2k−2j} rows, each with p^{k+j}
  completions; sum ≤ p^{3k}Σ_j p^{−j}. Checked numerically: ratio ≤ 1.47 for p = 2, k ≤ 4.
- So Σ_{H(L)~h} n(L) over good lines ≪ h⁴ Σ_{c≤h} (2K^{12})^{ω(c)}/c ≪ h⁴(log h)^{2K^{12}}.
**Step 7 (bad lines and small heights).**
- (i) rad(∏m) < h^{1/2}: five free coordinates each have radical < h^{1/2}. With #{n ≤ h : rad n < R} ≤ R·h^ε, this gives ≪ h^{5/2+ε} lines.
- (ii) gcd(a, b) > h^{1/4}:
  - If some d | gcd lies in [h^{1/4}, h]: #{(m12, m34) : d | m12m34} ≤ τ(d)(h²/d + h), likewise for (m13, m24), and m14m23 = b − a
    leaves h^ε choices. Total ≪ h^{4−1/4+ε}.
  - Otherwise a prime p > h^{3/4} divides one coordinate from each Plücker pair. Solving the Plücker relation for a coordinate whose
    pair-partner is divisible leaves three divisible free coordinates: ≪ Σ_{p>h^{3/4}} h⁵/p³ ≪ h^{7/2}.
- (iii) H(L) < √Y: Σ (Y/h)·h⁴ ≪ Y^{7/2}.
- Each line in (i)–(iii) costs ≤ X^{o(1)} = Y^{o(1)} by Step 4, so the total is ≪ Y^{4−1/4+o(1)}.
**Step 8.** Σ_L (Y/H(L))·n(L) ≪ Σ_{dyadic h≤Y} (Y/h)·h⁴(log h)^{2K^{12}} + Y^{15/4+o(1)} ≪ Y⁴(log Y)^{A}. ∎

## Status
- Line-checked here: Steps 0–8.
- Petsche's theorem: read in the source.
- [LIT, standard, not re-read]: Silverman's height-difference constants (only O(h(j) + h(Δ)) is used), the complete-2-descent rank bound,
  and the ramified-twist ⇒ additive fact.
- Konyagin's inequality: our own re-derivation (row 93).
- Konyagin §2–3 re-read (2026-12-24) [LIT, VERIFIED in his text]. The ONLY subpower loss is Lemma 2, i.e. |Q_Y(X)| ≤ Y⁴exp(C log X/√loglog X),
  which comes from Bombieri–Zannier's Lemma 1 and the divisor bound for Σ τ(S1)τ(S2)τ(S1 + S2).
  - The large-sieve step (2.6) is loss-free.
  - Lemma 3 (prime subset P with |P| ≥ π(X)/2) only needs |Q_Y(X)| ≤ π(X)/8.
  - Lemma 4 loses log N (from |P|) and log X (harmonic sum).
  - Our Steps 0–8 bound exactly his Q_Y(X): ordered octuples, Δ_ij ∈ (0, Y], with g = gcd(Δ) and L as in Step 0.
  So Lemma 3 holds with Y = X^{1/4}(log X)^{−B}, B > (A + 1)/4, and Lemma 4 gives G − F ≪ N^{11/15}(log N)^{B+2}.
  The rest of his Theorem 1 proof is unchanged, so ES_N, BR_N ≪ N^{11/15}(log N)^{O(A)}.
- Applies verbatim to the two-set T1 (N^{22/15} → N^{22/15}(log N)^{A}).
