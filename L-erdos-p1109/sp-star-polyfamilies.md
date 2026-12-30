# SP* for polynomial families: the threshold is at most 2 ln 2 · log₂N (JasperHuwww, 2026-12-24)

> **Later local draft (row 292).** [Sharp polynomial cost](polynomial-sharp-cost.md) gives the upper constant and the equality classification for all degrees, including R1–R4. The proposed second-best value remains open. See [the continuation](HANDOFF-polynomial-codex.md) for uniformity and the conditional inverse statement. The text below records the earlier status.

Context: sp-attack.md showed that SP with threshold log₂N is false (Theorem S: x²+c reaches C₁·log₂N, C₁ = 1/(2log₂(4/3)) = 1.2047).
The revised conjecture is SP*: g(N,y) ≤ polylog once π(y) ≥ (C*+ε)log₂N. Here I prove the **local-density form of SP* for every
polynomial family**, with explicit C ≤ 2 ln 2 = 1.386, sharp (= C₁) in degree ≤ 2.

Notation: c_{p²}(f, V) := μ_f(V), where μ_f is the pushforward of uniform measure on Z/p² under f, and V ⊂ Z/p² is antipode-free
(V ∩ −V = ∅, so 0 ∉ V). This is the largest density of x mod p² whose f-values can coexist. The "heuristic size" of the
f-family under local choices V_p is (#values ≤ N)·∏_{p≤y} c_{p²}(f, V_p).

## Theorem P1 (local cost) [PROOF]
Let f ∈ ℤ[x] have degree d ≥ 1, and let C: f(x)+f(y) = 0. Let r_p := #F_p-rational absolutely irreducible components of C mod p.
For p ≥ p₀(f) and every antipode-free V ⊂ Z/p²:

  1 − c_{p²}(f,V) ≥ r_p/(2d) − d/√p − 2d²/p.

Proof.
1. 1 − μ(V) ≥ μ(0) + Σ_{pairs {v,−v}, v≠0} min(μ(v), μ(−v)).
2. Call v₀ ∈ F_p critical if v₀ = f(x₀) with f′(x₀) = 0; there are ≤ d−1 critical values. For v with v mod p noncritical, each root
   mod p lifts uniquely (Hensel), so μ(v) ≤ d/p². Then min(a,b) ≥ ab/max(a,b) ≥ (p²/d)ab. Summing over pairs (including the
   v = 0 term, where μ(0) ≥ (p²/2d)μ(0)²):
   1 − μ(V) ≥ (p²/2d)·Σ_{v, ±v noncrit} μ(v)μ(−v) = (p²/2d)·N^{nc}/p⁴,
   where N^{nc} := #{(x,y) mod p² : f(x)+f(y) ≡ 0 (p²), f(x), f(y) noncritical mod p}.
3. Each (x₀,y₀) ∈ C(F_p) with f(x₀), f(y₀) noncritical has exactly p lifts mod p². (Choose x freely over x₀; then y is unique
   over y₀ since f′(y₀) ≠ 0.) Excluded points number ≤ 2(d−1)·d² ≤ 2d³. So N^{nc} ≥ p(#C(F_p) − 2d³), and
   1 − μ(V) ≥ (#C(F_p) − 2d³)/(2dp).
4. F(x,y) = f(x)+f(y) is squarefree: a repeated factor would divide both f′(x) and f′(y). Each rational absolutely irreducible
   component of degree e has ≥ p − (e−1)(e−2)√p − e affine points (Weil, as in Aubry–Perret for singular curves, minus ≤ e points
   at infinity). Components meet in ≤ d² points (Bézout), and Σ(e−1)(e−2) ≤ d². So #C(F_p) ≥ r_p·p − d²√p − 2d². Combine. ∎

Sanity check (code/thmP.py): 1 − c_p ≥ (N_p − d²)/(2dp) (mod-p version) holds for 27 polynomials (degrees 2–6, random and
special) at all primes 7 ≤ p < 1500, with 0 violations. The minimum of cost/bound is 1.007, so the inequality is essentially tight.

## Theorem P2 (no polynomial family beats ρ(d)) [PROOF]
Let ρ(d) := (1/d)/(−log₂(1 − 1/(2d))). Then ρ(1) = 1, ρ(2) = C₁ = 1.2047, ρ(3) = 1.267, ρ(4) = 1.298, ρ(10) = 1.351, and
ρ(d) ↑ 2 ln 2 = 1.3863. For f ∈ ℤ[x] of degree d and ANY local choices V_p:

  ∏_{p≤y} c_{p²}(f,V_p) ≤ 2^{−π(y)·φ_d(h)(1+o(1))},  φ_d(r) := −log₂(1 − r/(2d)),

where h ≥ 1 is the number of Gal(ℚ̄/ℚ)-orbits on the geometric components of C. So the heuristic size N^{1/d}·∏c is < 1 once
π(y) ≥ (ρ(d)+ε)log₂N.

Proof.
1. Good reduction: for p ∤ D_f, the absolutely irreducible factors of F over a splitting number field K reduce to the absolutely
   irreducible, pairwise coprime factors of F mod p (Noether/Ostrowski), and Frob_p permutes them. So r_p = #factors fixed by Frob_p.
2. Chebotarev, then Burnside: (1/π(y))Σ_{p≤y} r_p → average #fixed points = #orbits = h ≥ 1.
3. r_p ≤ #components ≤ d, so 1 − r_p/(2d) ≥ ½ and φ_d is convex on [0, d]. By Jensen,
   (1/π(y))Σ_{p≤y} φ_d(r_p) ≥ φ_d(h) − o(1) ≥ φ_d(1) − o(1).
   The Weil error terms d/√p contribute o(π(y)) for fixed d.
4. −log₂ c_{p²} ≥ φ_d(r_p − O(d²/√p)). Sum over p and compare with the family size (1/d)log₂N. ∎

Sharpness:
- d = 2, f = x²+c: C is a conic, so h = r_p = 1; fibers have full size 2, so step 2 of P1 is an equality. Cost is ¼ at every p,
  and ratio = ρ(2) = C₁ exactly (matching Theorem S, which is a rigorous lower bound for g).
- Dickson D_{2^J}: h = 1, but r_p ∈ {0, n/2} with Chebotarev density 2/n. The components are t = ζs^{±1}, using
  t^n + t^{−n} + s^n + s^{−n} = (t^n + s^n)(1 + t^{−n}s^{−n}). Jensen is strict in general, but here cost exactly ¼ on density
  2/n again gives C₁.
  (Numerically D_32 shows 1.25 at p < 4000 only because the fraction of p ≡ ±1 (mod 64) there is 0.057, not 1/16.)
- Generic f of degree d: the fibers are mostly of size ≪ d (Chebotarev in S_d), so the true ratio is ≈ 1/(0.32d), far below ρ(d).
- **So within degree ≤ 2 the sup is exactly C₁.** For d ≥ 3 the gap between ρ(d) and the observed ≤ C₁ comes from step 2 of
  P1 (tightness would need one full fiber at almost every point of C). Numerically the best d = 3 is 0.80, and the best d = 4 is
  ≈ C₁, attained only by compositions of quadratics.

## Theorem P3 (several variables) [PROOF modulo LIT]
Let f ∈ ℤ[x₁..x_k]. Write f = g∘h (Stein/Lüroth factorization) with g ∈ ℚ[t] of degree e and h non-composite.
- Fibers h = u are absolutely irreducible for all but ≤ deg h − 1 values u (Stein; holds in char p for non-composite h).
- Non-compositeness survives reduction mod p for almost all p [LIT, checked: Bodin–Dèbes–Najib arXiv 0811.4029, "spectrum and reduction mod p commute for p large"; Stein's theorem holds in all characteristics (Lorenzini) and in n variables (Najib); an explicit one-variable bound p > γ_d‖f‖^d is in Bodin–Chèze–Dèbes arXiv 1103.1825].
- Lang–Weil then gives h_*(uniform) = (1 + O(p^{−1/2}))·uniform off ≤ deg h exceptional u, each of mass ≤ deg h/p.
- Hence c_{p²}(f,V) ≤ c_{p²}(g,V) + O_f(p^{−1/2}). The f-family's values lie in g(ℤ) ∩ [−N,N], which has size O(N^{1/e}).
- So the ratio of f is ≤ ρ(e) for e ≥ 2. For e = 1 it is ≤ 1, since c ≤ ½ + o(1) when g is linear.

**Corollary.** In the local-density model, every polynomial-image family (any number of variables, any local choices) dies by
π(y) = (2 ln 2 + ε)·log₂N, and by C₁·log₂N if its outer degree is ≤ 2. Together with Theorem S:

  C₁ = 1.2047 ≤ C*_poly ≤ 2 ln 2 = 1.3863.   [Conjecture: C*_poly = C₁.]

## Theorem P4 (Cauchy–Schwarz sharpening) [PROOF]
- Set D := {(x,x′,y): f(x) = f(x′), f(x) + f(y) = 0}. It is the diagonal copy of C plus an off-diagonal part D_off.
  Let s_p := #F_p-rational absolutely irreducible components of D, and h′ := #Galois orbits on the components of D_off.
- Write i_v := #f^{-1}(v) and j_v := i_{−v}. Using ij/max(i,j) ≥ ij/(i+j) and Cauchy–Schwarz,
  Σ_pairs min(i,j) ≥ ½(Σ_v i_v j_v)²/Σ_v i_v j_v(i_v + j_v). Here Σ i_v j_v = #C(F_p) ≈ r_p p and Σ i_v² j_v = #D(F_p) ≈ s_p p.
  So 1 − c ≥ r_p²/(4s_p) − O_d(p^{−1/2}). The mod-p² version follows by Hensel as in P1.
- (r,s) ↦ r²/s is jointly convex (a perspective function) and φ(u) = −log₂(1−u) is convex increasing. By Chebotarev,
  E[r] = h and E[s] = h + h′. Hence the average of φ(cost_p) is ≥ φ(h²/(4(h+h′))) ≥ φ(1/(4(1+h′))).
- **Ratio_f ≤ min(ρ(d), (1/d)/φ(1/(4(1+h′))))**. With h′ = 1 this is ≤ 5.19/d, which is < C₁ for every d ≥ 5.
- Numerics (code/p4.py, p < 3000, 0 violations of the Cauchy–Schwarz inequality): generic polynomials of degree 3, 5, 6 have
  average r = 1.00 and h′ = 1.00; the observed ratios are 0.80, 0.51, 0.42, and the Cauchy–Schwarz bounds 1.73, 1.04, 0.87.
  D₄ = x⁴ − 4x² + 2 has h′ ≈ 2.9, consistent with its dihedral monodromy.
- [INSTINCT] h′ = 1 whenever the monodromy group is 2-transitive and the covers for +v and −v are "independent". Proving that for
  S_d is a Goursat-lemma computation on G ×_{common quotient} G.
- So **C*_poly = C₁ remains open only for d ∈ {3, 4} and for f with h′ ≥ 2** (imprimitive, decomposable or small monodromy:
  x^n, Dickson, compositions of quadratics, ...). This is a finite list of group-theoretic cases per degree.

## What this does and does not give for the node
- Gives: an explicit admissible constant for SP* within the whole algebraic class (images of polynomial maps, with adaptive local
  sides). This confirms that the C₁-phenomenon is bounded. The node needs SP*_C for some C, and C = 2 ln 2 + ε is the natural target.
- Does not give: a bound for actual sets. The family count beyond the CRT level is not determined by local densities. Subsets of
  f([1,X]) with adaptive T_p are again an SP-type problem for the x-set.
  - The class is closed under this recursion: x-sets that are themselves polynomial images give f∘g, covered by ρ(deg).
  - So SP* for general A reduces to an inverse statement:
    **(INV-poly)** an antipode-free set with |A| ≥ (log N)^C and π(y) ≥ C log₂N is essentially contained in boundedly many
    polynomial families.
  - The large sieve gives nothing here: L = Ψ(N^{1/4}, y) = N^{o(1)}, see row 83. Green–Harper/Walsh-type inverse large sieve
    results handle all p ≤ √N mod p, not p ≤ polylog mod p².
- Open (and attackable): prove C*_poly = C₁ for d ≥ 3. That needs the joint Chebotarev distribution of (splitting of f − v,
  splitting of f + v) to rule out "one full fiber at almost every point of C". Groups with |G| > 2d² (e.g. S_d, d ≥ 5) are
  immediate: full fibers then carry < p points. The remaining small groups are cyclic/dihedral (handled: x^n, D_n) and
  decomposable/imprimitive ones.

---
## Theorem P5 (exact local law) [PROOF]  (row 226)
Setup:
- Let Ω be the splitting field of (f(t) − v)(f(t) + v) over Q(v), with H_Q = Gal(Ω/Q(v)) and geometric part H₀ = Gal(Ω/K(v)).
  Here K is the constant field, so H_Q/H₀ = Gal(K/ℚ).
- For h ∈ H_Q, fix₁(h) and fix₂(h) count the roots of f − v and of f + v fixed by h.
- For good p, let σ_p be the coset of H₀ given by Frob_p ∈ Gal(K/ℚ). Put m(σ) := E_{h∈σ}[min(fix₁(h), fix₂(h))].

**max_V c_{p²}(f,V) = 1 − ½·m(σ_p) + O_f(p^{−1/2}),  and  ratio(f) = (1/d) / E_{σ∈Gal(K/ℚ)} φ(½m(σ)),  φ(u) = −log₂(1−u).**

Proof.
- The optimal V takes the larger side of each pair {v,−v}.
- Off the ≤ 2d−2 values v₀ mod p ramified for f ∓ v, fibers mod p lift bijectively to Z/p² (Hensel). So the cost is
  (1/2p)·Σ_{v₀∈F_p} min(i_{v₀}, i_{−v₀}) + O(d²/p).
- For unramified v₀, i_{v₀} = fix₁(Frob_{v₀}) and i_{−v₀} = fix₂(Frob_{v₀}), since both are fixed-root counts of the one polynomial
  (f(t) − v)(f(t) + v) at the place v = v₀.
- Function-field Chebotarev (explicit, Weil): Frob_{v₀} is equidistributed in the coset σ_p, with error O_f(p^{−1/2}).
- Good reduction of the monodromy holds for p ≫_f 1 (tame specialization). ∎

Consequences:
- P1/P2 are the bound min(a,b) ≥ ab/d applied inside P5. P4 is Cauchy–Schwarz inside P5.
- Validated against brute force (code/p5.py, p < 8000), numeric vs predicted:
  | family | group | numeric | predicted |
  |---|---|---|---|
  | x³+x+1 | S₃ | 0.8013 | 0.8031 |
  | x⁴+x+1 | S₄ | 0.6294 | 0.6327 |
  | (x²+1)²+3 | D₄, Case I | 1.0138 | 1.0199 |
  | x³+1 | C₃ cosets | 0.5223 | 0.5278 |
  | x⁴+1 | C₄ cosets | 0.8190 | 0.8228 |
- x⁴+4x²+2 = D₄(ix) has the same cost profile as D₄ (¼ at p ≡ ±1 (8), else 0; code/p5b.py, p < 20000), so its ratio is exactly C₁.
  The earlier 1.2105 was a finite-size effect.

## Theorem P6 (Case I: ratio ≤ C₁) [PROOF]
Let B be the finite branch points of f over ℚ̄, and G = Mon(f) ≤ S_d (transitive, containing a d-cycle).
- **(i) If B ∩ (−B) = ∅ then H₀ = G × G.** The fields Ω₊ ∩ Ω₋ are Galois over ℚ̄(v) and unramified outside {∞}, hence trivial.
  So every coset of H₀ is a product aG × bG, and fix₁, fix₂ are independent with E fix_i = 1 on each coset (G is transitive).
- **(ii) Cauchy–Schwarz per coset:** m(σ) ≥ (E XY)²/E[XY(X+Y)] = 1/(E X² + E Y²) ≥ 1/(2·rank G).
  Hence ratio ≤ (1/d)/φ(1/(4 rank G)), which is < C₁ whenever rank G ≤ d/2.30.
- **(iii) 2-transitive G (rank 2):** ratio ≤ 5.19/d < C₁ for d ≥ 5. The cases d = 3, 4 are exact: S₃ gives 0.803 and S₄ gives 0.633
  (A₄ has no 4-cycle; N_{S_d}(S_d) = S_d, so there are no cosets).
- **(iv) Cyclic, Case I:** f = a(x−c)^d + b with b ≠ 0. The coset of Frob_p acts as t ↦ pt + s on ℤ/d.
  So m(σ_p) = 1/g_p with g_p = gcd(p−1, d), and ratio = (1/d)/E_p φ(1/(2g_p)).
  - Writing E_p[1/g_p] = ∏_{ℓ^k‖d} E_ℓ: the local factor E_ℓ·ℓ^k is 1 for ℓ^k = 2, 3/2 for ℓ^k = 4, ≥ 1/4·2^k for 2^k ≥ 8, and
    ≥ ℓ^k(ℓ−2)/(ℓ−1) ≥ 3/2 for odd ℓ.
  - So d·E[1/g] ≥ 3/2 > 4ln(4/3) = 1.1507 for d ≥ 3, and ratio < C₁. For **d = 2, ratio = C₁ exactly**: the equality case x² + c.
- **(v) x^d itself:** cost ½ exactly when −1 is a d-th power, so ratio = 2^{v₂(d)}/d ≤ 1.
  For f odd, or H₀ the graph of an automorphism preserving the permutation character (Brauer's lemma for PGL point/hyperplane),
  fix₁ = fix₂, so m = 1 and ratio = 1/d.
- **Not yet covered:**
  - Case II (B ∩ −B ≠ ∅ with H₀ ⊊ G × G; contains Dickson and D₄(ix), both = C₁);
  - Case I with imprimitive G of rank > d/2.3 other than cyclic, i.e. compositions g∘h with small point stabilizers.
  - Numerically all are < C₁: (x²+1)³+2 0.56, (x³+1)²+2 0.55, (x²−2)³+1 0.56, D₂∘D₃ 0.40, D₃(x²) 0.28, (2x²+1)²−2 1.016.
- Burnside–Schur: a transitive group with a regular cyclic subgroup is 2-transitive, or imprimitive, or of prime degree inside
  AGL(1,ℓ). So the uncovered part of Case I is exactly the decomposable f (Ritt). [Prime-degree AGL polynomials are C_ℓ/D_ℓ by
  Müller's classification; LIT, from memory.]

## Remark P7 (global bound inside a polynomial family) [PROOF]
Suppose A ⊂ f([1,X]) has all pairwise sums squarefree (the real node condition, all p).
- The x-set X′ mod p² misses a proportion ≥ ½m(σ_p) − o(1) of classes, with E m ≥ 1/d > 0.
- Large sieve with moduli q², q ≤ X^{1/4}, gives L ≍ X^{1/4}(log X)^{κ̄−1}, where κ_p = cost/(1−cost).
- Hence **|A| ≪ X^{3/4}(log X)^{1−κ̄} = N^{3/(4d)+o(1)}**. For x²+c this is N^{3/8}, against the general N^{3/4} (Erdős–Sárközy) and
  N^{11/15} (Konyagin).
- This is the same CRT-level argument, so still nowhere near polylog: beating it inside a family is again an SP-type problem for X′.

## Theorem P8 (indecomposable f: ratio < C₁ for d ≥ 3) [PROOF modulo LIT: classification of 2-transitive groups]  (row 227)
Let f be indecomposable, so G = Mon(f) is primitive and contains a d-cycle σ. By Burnside–Schur, G is 2-transitive or d = ℓ is
prime with G ≤ AGL(1,ℓ). Write H₀ = {(a,b) : ψ(aN) = bN} ≤ G × G (Goursat) with kernel N ⊴ G.

**(a) G ≤ AGL(1,ℓ).** No LIT needed. Non-identity elements fix ≤ 1 point. A non-translation of order k has index
(ℓ−1)(1−1/k), and a translation has index ℓ−1. Riemann–Hurwitz (Σ finite indices = ℓ−1) leaves only:
- one translation: f ~ x^ℓ, ratio ≤ 1 (P6 v);
- two involutions: G = D_ℓ, f ~ Dickson D_ℓ, which is odd for ℓ odd, so m = 1 and ratio = 1/ℓ (numerically D₃ 0.332, D₅ 0.199).

**(b) G 2-transitive, N ≠ 1.**
- A nontrivial normal subgroup contains the socle T. For 2-transitive groups, T is 2-transitive except PSL₂(8) ≤ PΓL₂(8) on 28 points
  [LIT], which has no 28-cycle. The affine-type socle with a d-cycle forces d = ℓ or d = 4.
- Each coset of H₀ is a union of cosets of N × N. On those, fix₁ and fix₂ are independent with E fix = 1 (N transitive) and
  E fix² ≤ rank N = 2.
- Cauchy–Schwarz gives m ≥ 1/4 on every coset (arithmetic cosets included), so ratio ≤ 5.19/d < C₁ for d ≥ 5.
- d = 3 (S₃, N = A₃): ratio 0.57. d = 4 (S₄): exact computations give N = A₄: 0.549 (0.631 with the mismatched coset);
  N = V₄: 0.46; N = S₄: 0.633.

**(c) G 2-transitive, N = 1 (H₀ = graph of α ∈ Aut G).** Then m = E min(π(a), π(α(a))), where π is the permutation character.
- If π∘α = π (α inner; PSL_n(q) points/hyperplanes by Brauer's permutation lemma; PSL₂(11) on 11, where the 5A/5B fixed counts are
  (1,1) in both actions), then m = E fix = 1 and ratio = 1/d.
- Otherwise α must send the d-cycle (inertia at ∞ for f) to a d-cycle (inertia at ∞ for −f), and must send B to −B.
  - S₆ exotic: 6-cycles go to type (3,2,1). Excluded.
  - M₁₂: no element of order 12. Excluded.
  - HS (176): no 176-cycle. Excluded.
  - [LIT: these are the 2-transitive groups with inequivalent, automorphism-swapped actions of equal degree and different characters.]

**Cubics (exact):** Case II forces B = −B: a shared quadratic subfield needs disc₊·disc₋ to be a square, so x³ + ax (odd), ratio 1/3.
Partial overlap gives H₀ = S₃ × S₃.

**Conclusion.** For indecomposable f: ratio < C₁ if d ≥ 3, and ratio = C₁ for x² + c (c ≠ 0).
**Remaining: decomposable f = g∘h.** These include the C₁-attaining D_{2^J} and D₄(ix).
- Natural conjecture: ratio(g∘h) ≤ max(ratio g, ratio h). It is consistent with every computed case:
  | f | ratio |
  |---|---|
  | D₄ = D₂∘D₂ | C₁ |
  | x⁴+c | 0.82 |
  | (x²+1)²+1 | 1.02 |
  | (x²+1)³+2 | 0.56 |
  | (x³+1)²+2 | 0.55 |
- Ritt's theory reduces any proof to compositions involving x^n and Dickson factors plus "generic" ones.

## Decomposable f: progress (rows 229–230)
**P9 (kernel-rank theorem) [PROOF].** Let N ⊴ G be the Goursat kernel of H₀ ≤ G × G (N = G in Case I). If N is transitive, then
every coset of H₀ (arithmetic cosets too) is a union of cosets of N × N. On these, fix₁ and fix₂ are independent with mean 1 and
second moment ≤ rank N. Cauchy–Schwarz gives m_σ ≥ 1/(2 rank N), so
  **ratio(f) ≤ (1/d)/φ(1/(4·rank N))**, which is < C₁ whenever rank N ≤ d/2.30.
- Generic compositions g∘h (full wreath kernel S_k ≀ S_e, rank 3): ratio ≤ 7.97/d < C₁ for d ≥ 7.
- Exact values (code/wreath.py; wreath products are self-normalizing, so there are no extra cosets):
  | kernel | ratio |
  |---|---|
  | S₂ ≀ S₂ = D₄ | 1.020 |
  | S₂ ≀ S₃ | 0.645 |
  | S₃ ≀ S₂ | 0.691 |
- So all generic decomposable f are < C₁.

**A per-coset lemma is false; averaging over cosets is essential.**
- The tempting per-coset inequality φ(m_σ/2) ≥ 2φ(¼)·o_σ/d (which would give C₁ at once) fails for x³+1 at p ≡ 1 (3):
  m = 1/3, o = 1.
- The bound C₁ there comes only from averaging over Gal(ℚ(ζ₃)/ℚ).

**P10 (function-field sharpness: the 2 ln 2 bound is attained) [PROOF].**
- Setting: F_q[t] with q ≡ 1 (mod d), f = x^d + b, b ∈ F_q^*. Every prime P has residue field F_Q ⊇ μ_d, so every Frobenius coset
  is trivial.
- i(v) ∈ {0, d} off v = b. Both v − b and −v − b are d-th powers for Q/d² + O(√Q) values v (Weil, two distinct linear
  arguments), so cost_P = 1/(2d) + O(Q^{−1/2}).
- Family size q^{n/d} against N = q^n, so the threshold is ρ(d)·log₂N. Sending d → ∞ (with q ≡ 1 mod d) gives
  **C*_poly(F_q[t]) = 2 ln 2**: the P2 bound is sharp in function fields.
- **Moral: over ℤ, C*_poly < 2 ln 2 (conjecturally = C₁) is a cyclotomic phenomenon, since μ_d ⊄ ℚ.** This matches
  sp-attack.md §4 (FF analogue of SP fails).

**Danger check for the remaining class (inner x^k / Dickson factors; code/comp.py, p < 6000).**
- The dangerous configuration is f = g∘(x^k + b) at primes p ≡ 1 (k), where cost_f could fall to cost_g/k (the FF mechanism).
- Actual mean cost on p ≡ 1 (k) for g = u²+1: 0.157, 0.120, 0.099, 0.081, 0.071 for k = 2..6, against cost_g/k = 0.125, 0.083,
  0.0625, 0.050, 0.042. Independent block fibers make min(Σ, Σ′) lossy.
- Even restricted to those primes the ratio is ≤ 1.015; over all primes: (x^k+1)²+1 gives 1.015, 0.551, 0.628, 0.292, 0.469, and
  D₂(x^k+2) gives 0.550 (k = 3), 0.291 (k = 5).

**Status of C*_poly = C₁ over ℤ.**
- Proved for: all indecomposable f; all f whose Goursat kernel is transitive of rank ≤ d/2.3 (all generic compositions);
  x^d + b; and d ≤ 4 except Case II D₄-type, where the computed examples are = C₁ or 1.02.
- Open: kernels of large rank, structurally compositions with an inner factor of small (near-regular) block action, i.e.
  x^k/Dickson-type inner factors. Numerically all < C₁.

## Theorem P11 (inner factor x^k: the Kummer-generic case is far below C₁) [PROOF]  (row 231)
Let f(x) = g(x^k) (after a shift in x), deg g = e ≥ 2, k ≥ 2, d = ek, and κ_p := gcd(k, p−1).

**(a) Kummer-genericity criterion (KG).** Suppose g(0) ≠ 0, u = 0 is a simple root of g(u) − g(0), and g(0) is not a critical value
of g. Then the joint Kummer group of {u_i^{1/k}, u′_j^{1/k}} over the splitting field Ω of (g(u) − v)(g(u) + v) is all of (ℤ/k)^{2e}.
- Zeros of u_i lie only over v = g(0), and zeros of u′_j only over v = −g(0) ≠ g(0).
- At each place P over v = g(0), exactly one u_i vanishes, to order e_P = 1 (unramified, since g(0) is not a critical value).
- A relation ∏u_i^{a_i}∏u′_j^{b_j} ∈ ℚ̄^*·Ω^{*k} forces a_{i(P)} ≡ 0 (mod k) at every P. Galois transitivity then gives every
  a_i ≡ 0, and likewise every b_j ≡ 0. ∎

**(b) Exact law under (KG).**
- Frobenius acts on the k-th roots above a fixed root u_i by j ↦ p·j + c_i, with c_i uniform and independent (full Kummer
  group, independent of the g-part). This has κ_p fixed points with probability 1/κ_p, else 0.
- Hence cost_f(p) = ½·E_{σ_p}[M_{κ_p}(X₁, X₂)], where (X₁, X₂) are g's fixed-root counts and
  M_κ(a,b) := κ·E min(Bin(a, 1/κ), Bin(b, 1/κ)).
- κ = 1 recovers g's cost (x ↦ x^k is then a bijection).
- Validated (code/kummer.py): for e = 2 the predicted cost M_κ(2,2)/8 is 0.250, 0.156, 0.120, 0.098, 0.082, 0.071 for κ = 1..6,
  against numerics 0.1569, 0.1204, 0.0993, 0.0811, 0.0711. The ratios of (x^k+1)²+1 come out at 1.020, 0.555, 0.636, 0.292, 0.475
  for k = 2..6, against numerics 1.015, 0.551, 0.628, 0.292, 0.469.

**(c) Universal bound under (KG).**
- Cauchy–Schwarz on independent binomials gives M_κ(a,b) ≥ ab/(2κ + a + b − 2).
- So cost_f ≥ ½·o_σ/(2κ + 2e − 2), where o_σ = E_σ[X₁X₂] ≤ e and E_p o = h_g ≥ 1. Use κ ≤ k, then Jensen:
  **ratio(f) ≤ (1/(ek)) / φ(1/(4(k+e−1)))**, which is < C₁ except when e = 2, or k = 2, or
  (e,k) ∈ {(3,3), (3,4), (3,5), (3,6), (4,3), (5,3), (6,3)}.

**(d) The exceptional lines.**
- **e = 2.** Write g = (u + β)² + γ.
  - γ ≠ 0: cost = M_κ(2,2)/8 with M_κ(2,2) = ((2κ−1)² + 1)/κ³ = 4/κ − 4/κ² + 2/κ³ ≥ 2/κ for κ ≥ 2.
    So cost ≥ 1/(4κ) and bits ≥ E_p[1/κ_p]/(4 ln 2) ≥ (1.5/k)/(4 ln 2) = 0.541/k > 0.415/k (needed) for k ≥ 3,
    using E_p[1/κ_p] ≥ 1.5/k (P6 iv). k = 2 is exactly 1.020.
  - γ = 0 (f a square): X₁ = X₂ ∈ {0,2} on p ≡ 1 (4), so cost = M_κ(2,2)/4 there, and 0 on p ≡ 3 (4).
    - k = 2: ratio 0.92 (exact).
    - k odd: κ_p is independent of p mod 4 (CRT), so bits ≥ ½·E[1/(2κ)]/ln 2 ≥ 0.54/k.
    - k even ≥ 4: on p ≡ 1 (4), M_κ(2,2)/4 ≥ min(0.75/κ for κ ≥ 4; 0.222 for κ ≤ 3) ≥ 0.75/k, so bits ≥ ½·1.08/k = 0.54/k.
    - All < C₁.
- **k = 2 (f even).** min(Bin(a,½), Bin(b,½)) gives M₂(a,b) ≥ min(a,b)/2, so cost_f ≥ ½·cost_g on every coset.
  - If g is 2-transitive of degree e ≥ 5, P8 gives cost_g ≥ 1/8, hence ratio_f ≤ (1/(2e))/φ(1/16) = 5.37/e < C₁.
  - Exact for generic g: S₃: 0.645, S₄: 0.487.
- The finite pairs, with generic S_e outer factor (exact): all ≤ 0.41. Over e = 3..7, k = 2..24 the maximum is 0.645.

**(e) What remains: the Kummer-degenerate cases**, i.e. g(0) = 0, g′(0) = 0, or g(0) a critical value of g.
- These are exactly where the C₁-attaining families live:
  - D_{2m}(x) = g(x²) with g(u) = D_m(u − 2), where g(0) = D_m(−2) = ±2 is a critical value;
  - D₄(ix) is similar.
- In those cases the u_i are already (partly) k-th powers in Ω. For Dickson, u = (t + 1/t)², so the inner x^k adds no
  independent randomness and the cost can concentrate on few cosets.
- Also open: Dickson inner factors, and g itself decomposable (recursion).

## Theorem P12 (robust bound for f = g(x^k), no Kummer hypothesis) [PROOF]  (row 232)
- Above a root u_i ∈ F_p^* of g ∓ v, the equation x^k = u_i has 0 or κ_p = gcd(k, p−1) solutions. So the fibre sizes satisfy
  A, B ≤ κ_p·e, and P1's min(A,B) ≥ AB/max(A,B) improves to min(A,B) ≥ AB/(κ_p e).
- Summing as in P1: **cost_f(p) ≥ o_f(σ_p)/(2eκ_p) − O(p^{−1/2})**, where o_f(σ) = E_σ[fix₁fix₂] is the number of rational
  components of C_f: g(x^k) + g(y^k) = 0. P1 had o_f/(2ek), so the gain is k/κ_p.
- With Jensen on [0, ½] (cost ≤ ½): **ratio(f) ≤ (1/(ek)) / φ(E_p[o_p/κ_p]/(2e))**.
- **Corollary.** Let k ≥ 3 and let L be the field of definition of the components of C_f. If L ∩ ℚ(ζ_k) = ℚ, then o_p and κ_p are
  independent (Chebotarev in L·ℚ(ζ_k)), so E[o/κ] = h·E[1/κ] ≥ 1.5/k (P6 iv). With φ(x) ≥ x/ln 2:
  **ratio(f) ≤ (2 ln 2)/1.5 = 0.924 < C₁**, for any g, degenerate Kummer or not.
- Remaining after P11 + P12:
  - (R1) even f = g(x²) with degenerate Kummer (κ ≡ 2, so there is no gain; this contains D_{2^J} and D₄(ix), which attain C₁);
  - (R2) k ≥ 3 with components of C_f defined over a field meeting ℚ(ζ_k) nontrivially, so that o-mass can concentrate on
    p ≡ 1 (mod k), e.g. x^k-like components x = ζy;
  - (R3) Dickson inner factors;
  - (R4) the P11 exceptional pairs with non-generic, non-2-transitive outer g.

Numerics for Kummer-degenerate examples (code/degen.py, p < 5000):
| f | type | ratio |
|---|---|---|
| x²(x²−1)²+3 | g(0) a critical value, k = 2 | 0.856 |
| same g, k = 3 | | 0.364 |
| same g, k = 4 | | 0.519 |
| g = u(u−1)(u+2) | g(0) = 0, k = 2 | 0.628 |
| same g, k = 3 | | 0.359 |
| g = u²(u−3)+1 | g′(0) = 0, k = 2 | 0.637 |
| same g, k = 3 | | 0.365 |
| x⁶ − 2 | | 0.614 |
| D₆ = D₃(x²−2) | | 0.399 |
| D₃(x³) | | 0.111 |
| D₈ | | 1.204 (= C₁) |

**Only the Dickson 2-power family (and its twists D(ix)) reaches C₁.** Refined conjecture [INSTINCT]: ratio(f) = C₁ iff f is,
up to affine changes, x² + c (c ≠ 0), D_{2^J}, or D_{2^J}(ix). Every other f has ratio ≤ 1.02.
