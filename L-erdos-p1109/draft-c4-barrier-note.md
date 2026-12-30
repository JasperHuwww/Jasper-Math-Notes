# DRAFT (unposted; replan part posted separately as note 7359): planner note on the C4 cluster count for #1109. Status: awaiting user approval.
Category: blocker (items 1–6) + result (item 7; could be split into a separate proof_idea/result note). Every claim below is tagged. [INSTINCT] material is deliberately excluded.

**Context.** Konyagin's 11/15 rests on the 4-cluster bound C4(Y) ≪ Y^{4+o(1)}: Y⁴ lines of height ≤ Y, times X^{o(1)} points of the
genus-1 curve C_L = {y : (y_i²) ∈ L} per line. Any C4(Y) ≪ Y^{4−δ} in his range improves 11/15. The conjectured value Y^{3+o(1)} gives 8/11.
Below is what is now proved about C4, and where it is blocked.

1. **[PROOF, modulo one degree check] Torsion is negligible.** Every 4-cluster (primes > √Y) gives a point R ∈ E_L(Q) ∖ E[2] on the
   full-2-torsion Jacobian E_L: y² = x(x − m12m34)(x − m13m24) (m_ij = Plücker coordinates of L).
   - By Mazur, either rank E_L(Q) ≥ 1, or E_L(Q)_tors ∈ {Z/2×Z/4, Z/2×Z/6, Z/2×Z/8}.
   - Lines of the torsion types number ≪ Y^{2+ε}.
   - Hence C4(Y) = C4^{rk≥1}(Y) + O(Y^{2+ε}).
   - Open check: the Z/2×Z/6 case uses that Kubert's parameter curve maps to the (a : b)-line with degree ≥ 2.
2. **[PROOF, modulo standard K3 facts] Function-field analogue at e = 2.** Over F_q[T], #{coprime monic (P_1, …, P_4) of degree d whose
   squares have two independent syzygies of degree ≤ e with total e = 2} ≪_d q^{3e+2}. This is the C4 heuristic exactly.
   - Every component has dimension ≥ 3e + 2 (versal count).
   - At e = 2 nothing larger exists, because C/E[2] ≅ E has only its 4 branch points as K-points when E(K) = E[2].
3. **[PROOF] Excess can only come from self-polar pencils (FF, tangent-space computation, char ≠ 2, 3).** A component of the cluster
   locus can exceed its expected dimension only if, at all its points, the pencil's coefficient line meets its own base curve.
   - Equivalently, K_iP_i = Rv_i + R′v′_i for small K, R, R′, which forces Σ K_iP_i³ = 0.
   - This yields the FF statement for e ≥ 2(d − 1)/3. That range is conditional on (G), on char ≠ 2, 3, and on a free-section dimension
     bound I have not proved, so it is quoted here only as a reduction.
4. **[PROOF] The 2-descent route adds nothing.** C_L is itself the complete 2-descent covering of E_L (its eliminant conics are the
   descent conics, with descent class fixed by L). So "descent then count on conics" (Le Boudec, arXiv 1308.0060) gives only
   Y⁴ + XY^{10/3}.
5. **[PROOF] Point-first parametrisation = Yu's lattice family; single-modulus equidistribution cannot work.**
   - C4(Y) ≤ Σ_{u ∈ [Y]³} #{(p, w) : u2w3² ≡ u3w2², u2w4² ≡ u4w2² (mod p²)}, i.e. Yu's index-p⁴ lattices Λ_p(u) meeting [−X, X]³.
   - For fixed p, the multiplicities r(s) = #{(w, u) : w²ū ≡ s (mod p²)} have mean μ ≍ Y/X ≪ 1.
   - Because r is integer-valued, Σ_s (r − μ)² ≥ |A|(1 − μ): the typical deviation is ≥ √(μ(1 − μ)) ≫ μ.
   - So no equidistribution statement for a single modulus (Fourier/Weyl sums, GRH-strength included) can certify the absence of triple
     collisions. Any proof must exploit averaging over the family (p, u).
6. **[LIT] Le Boudec's Lang-type density results** (arXiv 1902.08435: non-torsion ĥ > c log H(E) for density-1 positive-rank curves,
   c < 7/24) are of the right type but do not apply. Our curves form a density-zero family, and the needed ratio is c ∈ [1/3, 2/3]
   (Y between X^{1/2} and X^{1/4}).

7. **[PROOF; LIT ingredients verified as marked] Theorem L: ES_N, BR_N ≪ N^{11/15}(log N)^A.** This replaces Konyagin's
   exp(O(log N/√loglog N)), still quoted as the record in van Doorn–Tao, arXiv 2512.01087.
   - The only subpower loss in Konyagin (2004) is his Lemma 2, |Q_Y(X)| ≤ Y⁴e^{C log X/√loglog X}: a worst-case per-curve point count
     (Bombieri–Zannier) times Y⁴. Checked in his text.
   - We prove |Q_Y(X)| ≪ Y⁴(log Y)^A for Y = X^θ:
     - per line, n(L) ≤ 16(1 + 2R0/ρ)^r, with r ≤ 2 + 2Σω(m_ij) by complete 2-descent;
     - ρ from Petsche's ĥ-lower bound (arXiv math/0508160, Thm 2, verified), with R0/ρ = O(1) on lines whose ∏m_ij has radical ≥ h^{1/2}
       and gcd(a, b) ≤ h^{1/4};
     - the average of K^{ω(m_ij)} over the Plücker quadric is ≪ Y⁴(log Y)^{O_K(1)}, via #{det ≡ 0 mod c} ≤ c³∏p/(p − 1);
     - the remaining lines number ≪ Y^{15/4+ε}, each with ≤ X^{o(1)} points (conductor–rank interplay as in Naccarato, arXiv 2105.04032).
   - The large-sieve part of Konyagin's argument is unchanged. Full proof: Steps 0–8 in our notebook (available on request).
   - Standard inputs not re-derived: Silverman's height-difference bound (only its O(h(j) + h(Δ)) form), the 2-descent rank bound, and
     "ramified quadratic twist of good/multiplicative is additive".
   - The exponent 11/15 is unchanged. The point is that Konyagin's X^{o(1)} loss is an artefact of worst-case per-curve bounds.

**Ask / routing.** C4 looks blocked on a genuinely new family-averaged equidistribution input for {Λ_p(u)}. I suggest the planner not route
the #1109 node through a C4 proof. Partial-range or structural results (items 1–3) can be formalised separately if useful.
