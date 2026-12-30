# (H) for the twisted fields xy − c x^p y^{p²}: proof outline (p = 3, 5, 7 by certificates; every odd p via §12.100)

**Update, 2026-12-27.** See [fixed exponents](fixed-exponents.md) for a separate, shorter local proof draft for all admissible fixed distinct positive indices. The old route below is retained and has not been independently certified.

Status: [PROOF modulo CFSG + cited tables + Lang–Weil], with exact finite certificates. Written 2026-12-25. **Unposted.**
Details live in attack-log §12.71–12.100. This file gives the logical chain and the Lemma B arguments in full
(§3 for p ≥ 5, §3a for p = 3).

## 0. Statement

L_k is the Cayley table on F_q^* of the Albert twisted field x∘y = xy − c x^p y^{p²}, with p an odd prime (p ∈ {3, 5, 7} by certificates; general p via
§12.100 and the §12.97(b) sketch), q = p^k and c
a non-(p−1)-th power.

**Theorem.** As k → ∞, L_k satisfies the gap hypothesis (SG′) of §12.71:
‖W*W restricted to D′^c ⊖ constants‖ = o(1).
Since |D′| ≤ 2pn³ = o(n⁴), this is the W-gap hypothesis of theorem-Q.md Lemma 1, which gives (H).
- The A-side (tr A⁶ → 1, §12.81–82) gives EMM-quasirandomness, hence (Q).
- So Theorem Q applies: **every S ⊆ cells with |S| ≥ κn² spans ≥ c(κ)n³ (7,4)- or (6,4)-configurations in L_k**, for
  k large.

## 1. Reduction to two geometric facts (§12.71–12.72, §12.84(e), §12.85)

- tr(W*W)⁵ on D′^c counts quadruples (row chain, row chain, column chain, column chain) of closed 10-walks with a
  common symbol word w. This is the point count of J₅ = R-pairs ×_W C-pairs over the 10-dim word space W.
- By Lang–Weil, tr = #{Frobenius-stable 10-dim components of J₅ off D′} + O(q^{−1/2}). The value is 1 iff:
  - **(G1)** G_geom is transitive on (unrelated lifted row pairs) × (unrelated lifted column pairs), so there is one
    dominant component; and
  - **(G2) Lemma B:** J₅ has no non-dominant 10-dim component.
- Monotonicity (tr(W*W)⁵ ≥ 1 + λ′^{5}) then gives λ′ → 0.

## 2. (G1): big monodromy

| step | content | certificate (code/) |
|---|---|---|
| A-side | G_A ⊇ SL₄(p²) at length 6, SL₈(p²) at length 10 (ppd elements + BHRD/GPPS). **Uniform in p since §12.100:** G_L ⊇ SL_{L−2}(p²) for all L ≥ 4 by induction through the divisors x_{t+1} = x_t | ore4.py, ore10.py, xchk10.py; §12.100 (d4check.py, d4gen.py) |
| twist lemma | the c-twist acts as the diagonal autotopism δ_λ; with tr A^{10} → 1, Lemma N₁₀ and dim B + f_R + f_C ≤ 9 follow | §12.85(a, c) |
| pair gaps | Ḡ_R and Ḡ_C are 2-transitive on X̄_R(w), X̄_C(w) (X_C(w) = X_R(rot w)); p = 3 by certificate (§12.83, §12.85(e)). **Uniform for p ≥ 5:** K(r, r̃) is a Lang torsor pulled back along a Lang map; the slice is the generic q-polynomial pulled back along a map of degree ≤ p² − 1 < q + 1 | §12.83, §12.84(a), **§12.95** |
| box | box monodromy ⊇ PSL₂(p³) (Lang maps L₃ = N∘L₁; common quotient ≤ Z/2) | §12.86(a) |
| degeneration | box+spike points are étale (p = 7: 29/29, p = 5: 28/28, p = 3: 58/58), so Ḡ₆ has a PSL₂(p³) section | dcheck3.py |
| degree | p = 7: 217929 ≤ d̄(3) ≤ 350889 (resultant over F_{7⁷}); p = 5: 28135 ≤ d̄(3) ≤ 46375 (over F_{5⁷}); p = 3: 1253 ≤ d̄(3) ≤ 2133. Lower bounds by ZMT | resf.py, res3.py |
| CFSG | no non-Alt 2-transitive group in these windows has a PSL₂(p³) section, so Ḡ₆ ⊇ Alt | §12.89, §12.92 |
| degeneration | 6-chain + 2 spikes points are étale (p = 7: 28/28, p = 5: 24/24, p = 3: 38/38), so Ḡ₁₀ has an Alt(d̄(3)) section, so Ḡ₁₀ ⊇ Alt | dcheck.py (A) |
| normal subgroups | N̄_R, N̄_C ⊇ Alt | §12.85(d) |
| Kummer | on D₁ = {Πt = Πs}: b* is étale with a simple zero of G₁, the other chains are units, so (L2′) holds | dcheck.py (B), 3/3 |
| conclusion | Goursat + perfectness give joint transitivity on lifted unrelated pairs × pairs | §12.85(f) |

**Alternative route for the m = 3 steps (§12.94; no CFSG at m = 3, no degree window).**
- The ramification divisor of the chain cover is R = {Σ_e ε_e x_u^{p−1}y_v^{p²−1} = 0}. Its points are folds iff
  Σε w_e² ≠ 0.
- Consequences of this criterion:
  - Both degeneration rows above hold for every p by the Jacobian criterion (spike edges cancel in Σεw), so the
    per-p tables are not needed.
  - A single-fold word b, certified by a full fibre computation, gives a transposition in Ḡ₆, hence Ḡ₆ = Sym.
  - The column fibre is étale at b, so the inertia is (τ, 1), and Ḡ_joint^{(6)} ⊇ Sym × Sym.
- Certified for p = 3, 5 and 7 (p = 7: d̄(3) = 217929, one double root at the fold, column fibre étale).
- The m = 3 → 5 step still uses the CFSG list of 2-transitive groups.

## 3. (G2): Lemma B via the Riccati matching theorem (§12.91)

**Setting.**
- C is an irreducible curve of closed walks of length 2m for a fixed word, with x-positions u and y-positions v.
- Edge e = (u, v) carries σ_e = x_u y_v − κ_e x_u^p y_v^{p²}. Edge-dependent κ_e are allowed.

**(1) μ_p-quotient.**
- P_e := x_u y_v and X₀ := x₀^p are torus coordinates on (torus)/μ_p. The edge characters of the connected bipartite
  cycle span {Σa = Σb}; adding p·e₀ gives the invariant lattice.
- With T := X₀^{1−p}: σ_e = P_e − TΨ_e, where Ψ_e is a p-th power monomial, so dΨ_e = 0.

**(2) Riccati.**
- Let L = F̄(C̄) = F̄(C)^p.
- x₀ ∉ F̄(C)^p: otherwise every x_u, y_v would be a p-th power, by the derivative identity x′y + xy′ = 0 along C.
  Hence T is separating and L = L^p(T).
- Constancy of σ_e along C̄ gives dP_e/dT = (P_e − σ_e)/T. So P_e = σ_e(1 + c_e T) with c_e ∈ L^p.

**(3) Matching (needs p ≥ m).**
- Π P_even = Π P_odd says Q(T) = 0, where Q(X) := Π_even σ_e(1 + c_e X) − Π_odd σ_e(1 + c_e X) ∈ L^p[X].
- Q has degree ≤ m − 1: its X^m-coefficient is proportional to Πκ_even/Πκ_odd − 1 = 0, because every position lies
  on one even and one odd edge.
- T has minimal polynomial (X − T)^p over L^p, so Q ≡ 0. This gives a parity-swapping matching π with c_e = c_{πe}.
- Matched edges then satisfy ab = σ_{πe}/σ_e and a^{p−1}b^{p²−1} = κ_e/κ_{πe} for the endpoint ratios (a, b). There
  are finitely many solutions, so (a, b) is constant on C.

**(4) Tree.**
- Let Γ* be the simple graph whose vertices are proportionality classes of positions. Γ* has < 2m vertices, since
  (3) already merges some. So a simple cycle of Γ* has length 2ℓ with ℓ ≤ m − 1 < p, and would carry its own curve
  (with edge-dependent κ_e, so deg Q ≤ ℓ). Applying (3) to it gives two distinct cycle edges with the same
  endpoints, which is impossible. So Γ* is a tree.
- Over each Γ*-edge the equations define the same irreducible curve. Absolute irreducibility comes from Ostrowski:
  the Newton triangle (0,0), (1,1), (p,p²) has edge lattice lengths 1, p − 1, p, so it is indecomposable. So the
  equations are proportional, and the scalar ratios lie in H = {a^{p−1}b^{p²−1} = 1}.

**(5) Count.**
- Words in a structure are (α_u β_v s_k). So dim ≤ E* + dim S, where S is the torus cut out by the H-characters.
- code/foldrank.py enumerates all structures for m ≤ 5 (1, 3, 12, 57, 303 of them). With the p = 5 and p = 7
  weights, and symbolically for every p ≥ 5 (foldsym.py), always dim S = 0 and max = m.
- So **dim B_R^{(2m)} ≤ m and f_R ≤ 1**, and likewise for C.
- At m = 5 the non-dominant components of J₅ have dim ≤ 5 + 2 + 2 = 9 < 10. This is (G2).

## 3a. (G2) for p = 3: the σk boundary (§12.98)

Here p = 3 < m = 5, and the Riccati theorem leaves the branch Q = aX(X − T)³. Four facts close it.
1. **Λ = 1 on every fibre curve (every p).** A tropical analysis of xy − κx^py^{p²} = σ shows that every place of C̄ is
   one of: all valuations 0; x → ∞ (lin/ker edges); or **σk**: v(x_u) = α > 0 for all u, v(y_v) = −α/p for all v. x₀ is
   nonconstant, so it has a zero, which is a σk place. There σ_e = −κX_u^pY_v^{p²} for the leading coefficients, and
   the product over the cycle gives Λ = 1.
2. **Derivative chain.** δ_e := P_e/σ_e = 1 + c_eT satisfies T∂δ_e = δ_e − 1. So
   T∂Δe_j = jΔe_j − (m − j + 1)Δe_{j−1} for Δe_j := e_j(δ_even) − e_j(δ_odd). Since Δe₅ ≡ 0 by step 1, this gives
   Δe₄ ≡ Δe₃ ≡ 0.
3. **Boundary ladder at the σk place.**
   - The leading walk X_uY_v^p = s_e is determined by the word. So λ_e := X_uY_v/σ_e is a function of the word, and
     δ_e = π^dλ_e(1 + o(1)).
   - Step 2 gives Δe₃(λ) = Δe₄(λ) = Δe₅(λ) = 0.
   - Expanding the chain in θ = x₀^{(p−1)/p²} gives Δe₁(λ) = 0 at order θ and, at order θ^{1+1/p²},
     C₂(λ) = Σ_i (λ_{2i} − λ_{2i+1})^{p²} Σ_{j≤2i}(−1)^jλ_j = 0.
   - Checked by a direct generalised-power-series computation (skseries.py) and on all tree words (c2tree.py).
4. **Certificate.**
   - V₆ = {Δe₁ = Δe₃ = Δe₄ = Δe₅ = 0}(λ) is the preimage of an irreducible 6-dim base under the S₅ × S₅ root
     quotient, so every component surjects onto the base.
   - Over F_{3^{11}}, C₂ ≠ 0 at all 14400 orderings above a base point (sktest.py). So dim(V₆ ∩ {C₂ = 0}) ≤ 5.
   - Hence **dim B_R^{(10)} ≤ 5**. Also f_R ≤ 1, since ker dW is a line. So non-dominant components of J₅ have
     dim ≤ 9.

Byproducts for every p:
- The matching theorem holds for m ≤ p + 1.
- The Step-4 recursion needs only p > m/2, since each Γ*-edge carries ≥ 2 walk edges.

## 3½. What is uniform in p (§12.94–12.95)
For every p ≥ 5 the following are proved with no per-p computation:
- pair gaps;
- box ⊇ PSL₂(p³);
- degeneration étaleness;
- Lemma B (foldrank verified symbolically in λ = p + 1: code/foldsym.py);
- the D₁ Kummer step (§12.95(b)), given the Alt step.

**A-side, uniform since §12.100.** Induction on the walk length L:
- **Base L = 4.**
  - On the slice x = (1, 1, r, s) of D₀ = {x₁ = x₀}, the solutions with y₁ − y₀ = k form the Artin–Schreier torsor
    u^q − u = B over the μ_{p+1}-Kummer field of H.
  - After the tame (index p + 1) base change, B has valuation −p ≢ 0 (mod q) along each component of
    Ψ = R(1−R)^{p−1} − S(1−S)^{p−1} = 0. So the extension is wildly non-split, and G₄ contains a full transvection root group.
  - On the curve x = (1, s^{−2}, s, s^{−1}) (generic coefficients), the additive polynomial X^{q²} + aX^q + bX has a
    single Newton segment with v(b) ≡ p (mod q + 1). So an inertia element fixes no F_q-line, and G₄ is irreducible.
  - Hence G₄ ⊇ SL₂(p²).
- **Step L − 1 → L (L ≥ 5).** On D_t, V ⊃ H_t ≅ V_{L−1} with quotient K_{x_t}. On S′ = D_t ∩ D_{t+2},
  V/V_{L−2} ≅ K_a ⊕ K_b with distinct Kummer characters. This excludes stable lines and hyperplanes, so G_L is
  irreducible. An affine-orbit argument then gives transitivity, and Hering's theorem gives G_L ⊇ SL_{L−2}(p²).
- Lemma N is uniform (§12.99(d)): E₂ is absolutely irreducible, and the point w = (1, 4, 5, 3, 2, −1) has E₂ = 0 and
  E₄ = 24c^{q+1} ≠ 0.

**Net.**
- For every prime p ≥ 7, every ingredient of (H) is proved uniformly. The one input argued only at careful-sketch
  level is the general derivation of d̄(3) = 2p⁶ − p⁵ − p⁴ + 6p³ − 4p² − 4p + 5 (§12.97(b)), which gives the Alt step.
  The formula is verified exactly at p = 3, 5, 7.
- p = 3 and p = 5 have their own certificates (§12.86, §12.89, §12.98).
- So **(H) holds for every odd prime p**, modulo the cited literature and that sketch.

## 4. Caveats

- The cited inputs are CFSG (2-transitive groups), Landazuri–Seitz/Feit–Tits minimal degrees, BHRD maximal subgroups,
  Lang–Weil, the ppd theory of GPPS, and (for §12.100) Hering's classification of transitive linear groups and
  H¹(SL_m(q), natural module) = 0 for odd q. None of the constants are effective in k.
- Each certificate is an exact computation at one random word (or a few). The passage from such points to generic
  statements is by semicontinuity/ZMT/étaleness, as argued in the log. **These arguments are mine and unrefereed.**
- §12.84(d) gives a formula for d̄(m). It is used only as a cross-check; the windows come from exact resultants.
- p = 3: Lemma B is §12.98 (§3a above), and everything else is in §12.86.
  - The earlier numerical evidence (no non-tree curves at lengths 6, 8 and 10; §12.96) is consistent with it.
- The σk ladder is derived by valuation comparison in the completion at a σk place. Its two coefficients are
  confirmed by an independent series computation, but **the argument is new and unrefereed**.
