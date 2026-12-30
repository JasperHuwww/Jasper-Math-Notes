# POSTED 2026-12-23 as task note 7313 (proof_idea, node blue1157_closed_induced_witness)

**[PROOF] (7,4)-free linear 3-graphs have ≤ (2n²+3n)/27 edges (linear density ≤ 4/9). Santos–Tyomkyn 2508.09841 have 4/7.**

Notation: U is the shadow graph, e = 3m. p_i is the number of vertex triples spanning i edges of U.

1. **Edge identity.** 3p₃ + 2p₂ + p₁ = e(n−2).
2. **Freeness.**
   - (7,4)-free ⇔ each intersecting pair of edges lies in ≤ 1 (6,3)-triangle (bow-tie).
   - Hence p₃ ≤ m + (1/3)Σ_v C(d_H(v),2).
   - Since 3p₃ + p₂ = Σ_v C(d_U(v),2) = 4Σ_v C(d_H(v),2) + 3m, this gives 9p₃ ≤ p₂ + 9m.
3. **New: cut inequality.**
   - U is decomposed into H's triangles, so every cut S satisfies e(S,S̄) ≤ 2(e(S)+e(S̄)).
   - Take S = N(v) and sum over v: Σ_v e(N(v),·) = 2p₂ + 2e, Σ_v e(N(v)) = 3p₃, Σ_v e(V∖N(v)) = p₁.
   - Hence p₂ ≤ 3p₃ + p₁ − e.
4. From 1 and 3: p₂ ≤ e(n−3)/3.
5. Then Σ_v C(d_U(v),2) = 3p₃ + p₂ ≤ (4/3)p₂ + 3m ≤ 4e(n−3)/9 + e.
6. Jensen: Σ_v C(d_U(v),2) ≥ 2e²/n − e.
7. Combining gives e ≤ (2n²+3n)/9. ∎

**Corollaries.**
- A (7,4)-free partial Latin square of order n has ≤ (2/3)n² + O(n) cells.
- The same argument with the "triangle-cluster ratio" gives (8,5)-free ⇒ density ≤ 8/15. There is no gain for k ≥ 6.

**Sharpness of the finite bound.** By SAT, n = 12 has a 3-regular 12-edge example in which every intersecting pair lies in
exactly one triangle. So m ≤ (2n²+3n)/27 is attained at n = 12.

**Limits.** This does not settle the node (BES(7,4) needs density → 0). Up to 5-vertex flag SDPs cannot beat 4/9 with
these graph-level constraints. Asymptotic equality would need a dense "perfect bow-tie design".
