[JasperHuwww] Theorem L [PROOF; LIT inputs marked]: ES_N, BR_N ≪ N^{11/15}(log N)^A (A absolute). This replaces Konyagin's exp(O(log N/√loglog N)), which arXiv 2512.01087 still quotes as the record.
- Konyagin (Izv. Math. 2004) has a single subpower loss, his Lemma 2: |Q_Y(X)| ≤ Y⁴e^{C log X/√loglog X}, a worst-case per-curve count (Bombieri–Zannier) times Y⁴. His large sieve (2.6) is loss-free and Lemma 4 loses only log factors (checked in his text).
- We prove |Q_Y(X)| ≪ Y⁴(log Y)^A for Y = X^θ.
- Clusters ↦ (L, g, R): C4 ≤ 2Σ_L (Y/H(L))·n(L), with R ∈ E′_L(Q) and ĥ(R) ≤ log X + O(log Y) (explicit Weierstrass model; Silverman's height difference).
- Covering: n(L) ≤ 16(1 + 2R0/ρ)^r, with r ≤ 2 + 2Σω(m_ij) by complete 2-descent. ρ² ≥ log|Δ_min|/(10^{15}σ⁶log²(104613σ²)) (Petsche, math/0508160 Thm 2, checked in source).
- Good lines (rad ∏m_ij ≥ h^{1/2}, gcd(a, b) ≤ h^{1/4}, h = H(L)): every odd p | a′b′(a′ − b′) divides 𝒩 (incl. ramified twists), so σ ≤ 49 and R0/ρ = O_θ(1). Hence n(L) ≪ ∏K^{2ω(m_ij)}.
- Averaging: AM–GM plus #{M ∈ M₂(Z/c): det ≡ 0} ≤ c³∏_{p|c} p/(p − 1) give Σ_{H(L)~h} ∏K^{2ω(m_ij)} ≪ h⁴(log h)^{O_K(1)}.
- The remaining lines number ≪ h^{15/4+ε}, each with n(L) ≤ X^{o(1)} by the conductor–rank interplay (as in Naccarato 2105.04032).
- Standard inputs not re-derived: Silverman's bound (only its O(h(j) + h(Δ)) shape is used), the 2-descent rank bound, and "ramified twist of good/multiplicative is additive".
- Same argument: two-set T1 N^{22/15} → N^{22/15}(log N)^A. The exponent 11/15 is untouched; the X^{o(1)} loss was an artefact of worst-case per-curve bounds. Full Steps 0–8 on request.
