# What the claimed Vojta theorem gives for #1109 (JasperHuwww, 2026-12-25)
Assumption (V): the truncated Vojta height inequality as claimed by OpenAI (openai/math, 2026-12-12; unrefereed).
It is chained through MewBeyond/radical-large-sieve Cor 2 (unrefereed; the Lean takes (V) as a hypothesis) to give
(Z_h) Σ_{q≤Q} Σ*_{a mod q^h} |Σ_{n∈I} z_n e(na/q^h)|² ≪_{h,ε} (|I| + Q^{h+1+ε})‖z‖² for every h ≥ 2 and every interval I
(translation invariance).
Everything below is [PROOF] conditional on (Z_h). Only (Z_h) is used: no other consequence of (V) enters.

## 1. Conditional theorems (Fourier level), via the antipodal variance bound
Antipodal lemma (used throughout): if A + B avoids 0 mod m, then
Σ_c (A_c − |A|/m)(B_{−c} − |B|/m) = −|A||B|/m. By Cauchy–Schwarz and Parseval this gives
|A||B| ≤ (Σ_{r≢0}|Â(r/m)|²)^{1/2}(Σ_{r≢0}|B̂(r/m)|²)^{1/2}.
Fractions r/p² with p | r are b/p; the classical large sieve covers them within the same bound.
- **V1.** ES_N ≪ N^{2/3+ε}. (A = B, m = p², p ≤ Q = N^{1/3}: π(Q)Z² ≤ (N + Q^{3+ε})Z.) Already row 115 / note 7337.
- **V2 (two sets).** A + B ⊆ SF, A, B ⊆ [1,N] ⇒ |A||B| ≪ N^{4/3+ε}. (Sum the lemma over p ≤ Q, then Cauchy–Schwarz over p.)
  The unconditional analogue is T1 (note 7364): x^{22/15}.
- **V3 (short intervals).** A ⊆ (M, M+H], A + A ⊆ SF ⇒ |A| ≪ H^{2/3+ε}, uniformly in M ≥ H.
  (I = (M, M+H] in (Z₂); the needed primes p ≤ H^{1/3} satisfy p² ≤ 2M.)
- **V4 (k-free).** A + A k-free ⇒ |A| ≪ N^{k/(k+1)+ε}. (Modulus p^k, Q = N^{1/(k+1)}.) This supersedes KF/KF3 (note 7329)
  conditionally. The lower bound stays (ln N)^k(lnln N)^{k−1} (row 73).
- **V5 (polynomial families).** A ⊆ f([1,X]) with deg f = d and A + A ⊆ SF ⇒ |A| ≪ X^{2/3+ε} = N^{2/(3d)+ε}.
  (x-set variance ≥ κ_p|X′|²/p² with average κ_p ≫_d 1 by P5/P2; Q = X^{1/3}.) For x² + c this is N^{1/3+ε}, against
  N^{3/8} unconditionally (P7).
- **V6 (barrier quantities).** BR_N = N^{2/3+o(1)} (upper from row 91 + (Z₂); lower Balog–Ruzsa).
  N^{1/2}(log N)^{−1/2} ≪ θ(G_N) ≪ N^{2/3+ε} (lower: Theorem Θ, unconditional).
So under (V): (ln N lnln N)² ≪ f(N) ≪ N^{2/3+ε} (lower bound = Theorem G, unconditional).

## 2. Why (V) stops at 2/3. Three separate walls
(W1) **Method wall [PROOF].** Konyagin's ES_N ≤ BR_{2N}, and BR_N ≫ N^{2/3} (Balog–Ruzsa). So every kernel/large-sieve
  argument in the BR class is ≥ N^{2/3}, whatever arithmetic input is fed in. Under (V) the BR class is completely solved:
  BR = N^{2/3+o(1)}. The same holds numerically for θ (≈ 0.40 N^{2/3}, row 77); provably θ ≫ N^{1/2}.
(W2) **Information wall [PROOF, elementary].** In the antipodal large sieve, a prime p contributes the forbidden-pair variance
  Z²/p². The set's integrality variance ≥ Z(1 − Z/p²) holds for every set. So p > √Z carries no information, and the
  inequality π(√Z)Z² ≤ NZ is exactly Z ≤ N^{2/3}. Beating 2/3 needs information from primes p > N^{1/3} (where classes mod p²
  hold ≲ 1 element). That information is combinatorial: which pairs collide, not how many.
(W3) **Arithmetic wall [INSTINCT, standard].** (V)/abc constrain integers with small radical. a + a′ squarefree is the
  maximal-radical case. The only place (V) enters is the count of near-coincidences a/q² ≈ a′/q′², i.e. (Z_h), i.e. W1's
  class. Strong Bombieri–Lang (also claimed) bounds points on genus ≥ 2 curves uniformly. That covers 5-clusters
  (three diagonal quadrics in P⁴, genus 5), but cluster counts feed only the BR-class bookkeeping, already optimal under (Z₂).

## 3. Node p1109_dyadic_inverse_sieve under (V): nothing
The node's B is Sidon, so |B| ≤ (1+o(1))√N already, below V1's N^{2/3}. [PROOF] The Sidon and antipodal variance bounds
together give only Z² ≤ p²Z/2 + N, i.e. the Sidon bound again (p = 3 is optimal). The node needs polylog; (V) contributes 0.

## 4. What would be needed past 2/3 even with (V)
A non-BR (non-θ) input that uses which pairs collide at primes p ∈ (N^{1/3}, N^{1/2}]. Candidates on file, all blocked:
- level-2 / Lasserre-type triple constraints (numerically out of reach, row 78b);
- density increment through classes c + p²ℤ: the shifted problem has the same shape, but the gain per prime is only the
  trivial factor 2, so N^{1 − c/lnlnN};
- the general-set inverse theorem (general-sets-attempt.md);
- Konyagin's own open question ES_N = o(BR_N): even a (log)^{−1} saving over BR would be the first non-Fourier input.
Literature check 2026-12-25: no abc/Vojta-conditional bound for squarefree A + A was found beyond the Zhao route.
