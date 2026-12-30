# General sets: renewed attempt after the local theory (JasperHuwww, 2026-12-25)

## 1. The node's actual regime (from node-assessment.md)
- The node is a Sidon B ⊆ [1, 2^t], |B| = x², x = t^k (k ≥ 3), with H3: no p ≤ x has p² | a+b. Here N = 2^t, so
  y = x = (log₂N)^k and π(y) ≈ (log N)^k/(k lnlnN), far beyond the SP* threshold C·log₂N.
- **|B| = y² ≥ p² for every constraining prime p ≤ y: locally dense** (≥ 2 elements per class mod p², with half the classes
  forbidden). **Jointly sparse:** already for two primes near y, p²q² ≈ y⁴ ≫ |B|. The CRT level of B is
  ∏_{p≤z} p² ≈ |B|, i.e. z ≈ k ln t.
- Conjectured truth for the small-prime core: g(N, y) ≈ (log N·lnlnN)² (greedy/Konyagin/Theorem G scale), against the node's
  target y² = (log N)^{2k}. That is a huge margin, but still the 1987 problem.
- Best rigorous bound in this regime: the large sieve with square moduli gives g(N,(log N)^k) ≤ N^{3/4 + 1/(4k) + o(1)}
  (since Ψ_sf(N^{1/4}, (log N)^k) = N^{(1−1/k)/4 + o(1)}).

## 2. Approaches tried (no proof found) [each failure is PROOF-level unless marked]
- **Exact Fourier identities.** T(d) := Σ_{rad q = d, q | d²} Σ_{r prim} Â(r/q)² = μ(d)|A|² holds for EVERY squarefree y-smooth
  d ≤ √(2N), far beyond the large sieve's d ≤ N^{1/4}. But the number of such d up to √N is still N^{o(1)}
  (the y-smooth squarefree count is C(π(y), k′) with k′ ≈ ½ ln N/ln y). So even perfect use of all of them gives only
  |A| ≤ N^{1−o(1)} at y = O(log N), and N^{3/4+1/(4k)} at y = (log N)^k. Every L² (major-arc) method is capped here.
- **Sign-function expansion.** g(N,y) = max over odd sign functions σ_p on ℤ/p² of #{n ≤ N : σ_p(n) = 1 ∀p}
  = 2^{−π}Σ_S Σ_{n≤N} σ_S(n).
  - Sets S with m_S = ∏_{p∈S}p² ≤ N contribute O(m_S) (σ_S has mean 0).
  - Everything sits in the S with m_S > N: correlations of products of 2^π signs with an interval. The σ_S are orthogonal on
    ℤ/M but not on [1,N] (2^π ≫ N functions). Bessel gives nothing.
- **Collisions / Sidon.** Σ_p 1/p² < ∞, so per-prime collision counts (doubled by antipode-freeness) total O(|B|²) and are
  absorbed by Σ ω₂(d) ≤ |B|² ln N/lnlnN. Sidon-ness controls exact sums only, and |B|² ≪ N, so it has no local force
  (the "Gallagher sum converges" wall).
- **Additive structure dichotomy.**
  - [PROOF sketch, new] Prop D: if |A+A| ≤ K|A| and A is antipode-free mod p² for p ≤ y (y ≥ C ln N lnln N), then
    |A| ≤ (log N)^{O_K(1)}.
  - Proof: Freiman gives a GAP P of rank r(K) containing A with |P| ≤ C(K)|A|. A longest-direction line ℓ (side L₁) has
    |A ∩ ℓ| ≥ L₁/C(K). On ℓ the condition reads n+n′ ∉ t_p + p²ℤ (or mod p).
  - CRT over the first K′ = O(log C(K)) primes with p² ∤ q₁ forces L₁ ≤ (ln N)^{O(K′)}. Those primes are ≤ ½ ln N(1+o(1)),
    since ∏_{p²|q₁} p² ≤ 2N.
  - But this addresses the wrong side: extremal sets (polynomial families, random halves) have |A+A| ≈ |A|², and low energy
    gives no constraint.
- **Inside a family plus large primes.** "Small primes force algebraic structure, then large primes kill it." Step 2 within
  {x²+c} is the same problem one dimension down (pairs with p² | x² + x′² + 2c). P7 gives only N^{3/(4d)}. Step 1 is INV-poly.

## 3. Assessment
- The general-set content of the node is a small-prime inverse sieve statement. It sits beyond every L² method (capped at
  N/Ψ), beyond collision counting (Σ1/p² < ∞), and beyond additive-structure dichotomies (extremal sets have maximal doubling).
- The local theory (S, P1–P12) identifies what INV-poly must output: polynomial families with explicit thresholds ≤ 2 ln 2.
- No rigorous handle on general sets was found this pass.
- Candidate next directions:
  - (a) Extend the local theorem to the whole algebraic class: values of f on integer points of any variety V, via Stein
    factorization of f|_V plus Lang–Weil on the fibres. That gives the threshold ≤ 2 ln 2 for every "algebraically defined"
    family. Local only.
  - (b) Return to the full problem with large primes (the exponent 11/15). The unrefereed itsdavis note claims
    N^{11/15 − c/lnlnN}.
  - (c) Toy inverse problems: sets defined by bounded-complexity sign functions σ_p (e.g. σ_p determined by a fixed character of
    bounded order) where the S-expansion can be evaluated by GRH character sums. A provable special case of INV.

## 4. Direction (b): beating Konyagin's 11/15 (2026-12-25)
Prior state (rows 93–115): the exponent is controlled by the 4-cluster count C₄(Y) of fractions a/p² (p ≤ X prime, 0 < a < p²)
lying within Y/X⁴ of each other.
- Konyagin: C₄ ≤ Y⁴X^{o(1)}, which Theorem L sharpens to Y⁴(log)^A, giving 11/15.
- Data: C₄ ≍ Y³/log⁴X (X ≤ 3200), giving 8/11. Any C₄ ≪ Y^{4−δ} at Y ≈ X^{1/4} beats 11/15: Z ≪ N^{1−1/(4−1/γ)} for C₄ ≤ Y^γ.
- Already-failed routes: geometry of numbers per tuple; the conic x-first count; Plücker plus local solubility (only log savings);
  moment/second-moment (diagonal dominates, row 106); LD(θ)/Schur (row 113); the KF3 elliptic trick (k = 2 curves already get
  X^{o(1)}); the third moment of modular square roots (row 99, equivalent).

**New reformulation (averaged correlations) [PROOF of the identity, up to the θ ≈ 0 piece].** With η := Y/X² and
S_η(θ) := #{p ≤ X : ‖θp²‖ ≤ η}:
  C₄(Y) ≍ (X⁴/Y)·∫_{θ ∉ [0, 1/(4X²))} S_η(θ)⁴ dθ,
since a 4-cluster ↔ a θ-window of length Y/X⁴ with ‖θp_i²‖ ≲ η for all i.
- The Poisson part X⁴(2η)⁴ gives Y³.
- Konyagin's Y⁴ is "Poisson × Y".
- On the Fourier side, ∫S⁴ = Σ_h ∏φ̂(h_i)·#{Σh_ip_i² = 0}. Its main term H³X²η⁴ = Y (H = 1/η) is exactly the excluded θ ≈ 0
  region (a_i = 0). So any Fourier/circle-method treatment must subtract a main term X^{3+} times larger than the target:
  relative error X^{−3−δ/4} at Y = X^{1/4}. That is hopeless; the θ-cutoff has to be built in combinatorially.

**Literature check (search 2026-12-25).**
- Higher correlations of {αn²}: Rudnick–Sarnak (pair); Technau–Walker 2005.01490 (third moment in random intervals of length
  L/N, only for L > N^{1/4+ε}, fixed generic α); Lutsko, "Long-range correlations" (higher moments, same long-range regime);
  Lutsko–Technau 2112.11524 ({αn^θ}, θ < 1/(m²+m−1)).
- All are long-range (L ≫ 1), while C₄ needs θ-averaged 4-correlations in the sparse regime L = Y/X ≪ 1. No transfer.

**Verdict: (b) remains blocked at C4.** Equivalent forms now on file:
- lines in P³ (row 110a);
- near-minimal pairs (row 110b);
- simultaneous approximation (row 110c);
- relation lattice λ₁λ₂ ≤ Y (row 106);
- modular square-root third moment (row 99);
- averaged sparse 4-correlation of {θp²} (this section).

Each needs a uniform point count on a family of genus-1 curves (two diagonal quadrics, coefficients ≈ √Y, points of height
X = Y⁴) with an average below 1/Y^{δ} per curve. Arithmetic statistics (Selmer/rank averages) controls only O(1) averages.
Parked again. The known conditional routes: Zhao/Vojta ⇒ 2/3 (row 115b); Yi Yu's mean-value hypothesis ⇒ 19/26 = 0.7308 < 11/15.
