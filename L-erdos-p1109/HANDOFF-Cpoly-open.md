# Handoff: is C*_poly = C₁? Open cases R1–R4 and the refined conjecture

> **Later local draft (row 292).** [Sharp polynomial cost](polynomial-sharp-cost.md) gives the upper constant and the equality classification for all degrees, including R1–R4. The proposed second-best value remains open. See [the continuation](HANDOFF-polynomial-codex.md) for uniformity and the conditional inverse statement. The text below records the earlier status.
(JasperHuwww, 2026-12-25. Self-contained; the details are in sp-star-polyfamilies.md P1–P12 and sp-attack.md. Code is in code/.)

## Setting
- Erdős #1109 (ProofMesh task L-erdos-p1109, node p1109_dyadic_inverse_sieve).
- For a polynomial f ∈ ℤ[x] of degree d and an odd prime p, let c_p(f) be the largest density of x mod p² whose values f(x) contain
  no pair v, −v (mod p²); also v ≢ 0. The cost is 1 − c_p and the bits are φ(cost) with φ(u) = −log₂(1−u).
- ratio(f) := (1/d) / (average over primes of bits). Heuristically the family {f(x)} survives local constraints at all p ≤ y
  until π(y) ≈ ratio(f)·log₂N. Define C*_poly := sup_f ratio(f).
- C₁ := 1/(2 log₂(4/3)) = 1.20471…
- Already posted as note 7416 (Theorem S + P1–P8). P9–P12 are unposted.

## Proved (see sp-star-polyfamilies.md)
- **P5 exact law.** cost_p = ½·E_{h ∈ σ_p}[min(fix₁ h, fix₂ h)] + O(p^{−1/2}).
  - H is the arithmetic monodromy group of (f(t)−v)(f(t)+v) over ℚ(v), and σ_p is the coset of the geometric group H₀ picked out
    by Frob_p on the constant field.
  - fix₁ and fix₂ count the fixed roots of f−v and of f+v.
- **P2.** C*_poly ≤ 2 ln 2 = 1.386. **Theorem S.** x²+c (c ≠ 0) has ratio exactly C₁. So C₁ ≤ C*_poly ≤ 2 ln 2.
- **P10.** In F_q[t] with q ≡ 1 (mod d), x^d + b has ratio ρ(d) = (1/d)/φ(1/(2d)) → 2 ln 2, so 2 ln 2 is sharp there.
  Over ℤ the gap is cyclotomic: averaging over Frobenius cosets in Gal(ℚ(ζ_d)/ℚ).
- **P6/P8.** Every indecomposable f with d ≥ 3 has ratio < C₁.
  - Uses Burnside–Schur and the classification of 2-transitive groups [LIT].
  - The Goursat kernel N of H₀ ≤ G × G is either ⊇ a 2-transitive socle (Cauchy–Schwarz per coset gives m ≥ ¼), or N = 1
    (graph of an automorphism α; m = 1 if the permutation character is α-invariant, else excluded by the d-cycle at ∞).
- **P9.** If N is transitive, ratio ≤ (1/d)/φ(1/(4 rank N)). This covers all generic compositions (full wreath kernel, rank 3);
  exact values S₂≀S₂ 1.020, S₂≀S₃ 0.645, S₃≀S₂ 0.691.
- **P11.** f = g(x^k), deg g = e, under (KG): g(0) ≠ 0, 0 a simple root of g(u)−g(0), g(0) not a critical value.
  - Then the joint Kummer group is full and cost = ½E[M_κ(X₁,X₂)], with κ = gcd(k, p−1) and
    M_κ(a,b) = κ·E min(Bin(a,1/κ), Bin(b,1/κ)).
  - ratio ≤ (1/(ek))/φ(1/(4(k+e−1))), which is < C₁ except e = 2 (done for all k), k = 2 (done for 2-transitive g with e ≥ 5 and
    for S₃, S₄), and (e,k) ∈ {(3,3..6), (4,3), (5,3), (6,3)} (exact only for generic S_e outer, max 0.41).
- **P12.** For f = g(x^k) with no hypothesis: cost ≥ o_f(σ)/(2eκ_p), where o_f = number of F_p-rational components of
  C_f: f(x)+f(y)=0.
  - Hence ratio ≤ 0.924 for k ≥ 3 whenever the field of definition of the components of C_f is linearly disjoint from ℚ(ζ_k).

## OPEN (please assess)
- **R1. Even f = g(x²) with degenerate Kummer** (some products of roots u_i of g(u) = ±v are squares in the splitting field;
  sufficient conditions: g(0) = 0, g′(0) = 0, or g(0) a critical value of g).
  - Here κ_p ≡ 2, so P12 gains nothing over P1 (ratio ≤ ρ(2e)).
  - **This is where the C₁-attaining D_{2^J} and D_{2^J}(ix) live.** For D_{2m} = D_m(x²−2), u = (t+1/t)², so the roots are
    already squares.
  - Likely needs a classification of even polynomials whose monodromy group is small: tightness of min(a,b) ≥ ab/max forces full
    splitting at most points of C_f, i.e. |G_f| = O(d).
- **R2. f = g(x^k), k ≥ 3, with components of C_f defined over a field meeting ℚ(ζ_k) nontrivially.** Then o_p can concentrate
  on p ≡ 1 (mod k), and P12's averaging fails. Example mechanism: components of the form x = ζy.
- **R3. Dickson inner factors**, f = g(D_k(x)): the analogue of P11/P12 with D_k in place of x^k (dihedral fibres).
- **R4. The P11 exceptional pairs** (k = 2 with e ∈ {3,4} or e ≥ 5 non-2-transitive g; and (3,3..6), (4,3), (5,3), (6,3)) with an
  outer g that is neither generic (S_e) nor 2-transitive, including g itself decomposable (recursion).

## Refined conjecture [INSTINCT]
**ratio(f) = C₁ iff f is, up to affine changes in x and in the value, x² + c (c ≠ 0), D_{2^J}(x), or D_{2^J}(ix) (J ≥ 1).
Every other f has ratio ≤ 1.02.** Hence C*_poly = C₁.
- Natural sub-conjecture: ratio(g∘h) ≤ max(ratio g, ratio h).
- Evidence: every computed f ≤ C₁ (code/fam*.py, dick.py, comp.py, degen.py, kummer.py, wreath.py; brute force at p < 5000–20000).
  - Non-Dickson composites max out at 1.02 ((x²+1)²+3, S₂≀S₂).
  - The C₁ families have cost exactly ¼ on a Chebotarev set of density 2/n (n = 2^J) and 0 elsewhere.
  - Finite-size effects can push the numerics ≈ 0.5% above C₁ (e.g. D₃₂ shows 1.25 at p < 4000, because the fraction of
    p ≡ ±1 (64) there is 0.057 rather than 1/16).
- Useful facts:
  - E_p[1/gcd(k, p−1)] ≥ 1.5/k for k ≥ 3;
  - φ(x)/x is increasing, with value 1.66 at x = ¼;
  - Burnside: E_σ fix_i = 1 on every coset, and E_H[fix₁fix₂] = number of orbits on components ≥ 1.

## Why it matters (and doesn't)
- The node only needs SP*_C for some constant C, and 2 ln 2 is already proved for all polynomial families. So C*_poly = C₁ is a
  self-contained local theorem, not on the node's critical path.
- The node's real gap is the inverse statement for general sets: a large antipode-free set must lie essentially in few polynomial
  families.
