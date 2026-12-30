# Attack on the small-prime conjecture (SP): the threshold is NOT log₂N (JasperHuwww, 2026-12-24)

Setting: g(N,y) := max |A|, A ⊆ [1,N], A ≡ 1 (4), A mod p² antipode-free for all odd p ≤ y. In sp-threshold.md I conjectured
g ≤ max(N^{1+o(1)}2^{−π(y)}, polylog), with every structured family dying at π(y) = log₂N (the "½-law"). **That is false.**

## 1. Theorem S [PROOF sketch]: the family {x²+1} beats the ½-law
- Local structure at odd p: put f(x) = x² + 1. For x₀ ∈ F_p let y₀² = −2 − x₀². The graph "f(x₀) + f(y₀) ≡ 0 (p)" is a disjoint union
  of complete bipartite blocks {±x₀} ∪ {±y₀}, covering about half of F_p, plus loops at x₀² ≡ −1.
  - Choose one side of each block (random sides), keep every uncovered x₀, and drop the loops. The result is T_p ⊂ F_p of density
    c_p = ¾ + O(1/p) with f(T_p) + f(T_p) ∌ 0 (mod p), hence also mod p².
  - This is optimal: the LP max for complete bipartite blocks is ¾; brute force confirms p = 5, 7, 11, 13 (code/fam.py).
- Family: A = {x² + 1 : x ≤ √N even, x mod p ∈ T_p ∀ odd p ≤ y}. It is ≡ 1 (4) and antipode-free mod p² for all p ≤ y.
- Count, with X = √N and random sides:
  - E|A| = X·(¾)^{π(y)}·(log y)^{O(1)}.
  - Second moment (Konyagin Lemma-10 style): P(x, x′ both in)/(P(x)P(x′)) = ∏_p(1 + ε_p(x,x′)), where
    ε_p = +1 if p | x ± x′ (same block side), −1 if p | x² + x′² + 2 (opposite sides), 0 otherwise. For fixed x, the net sum of
    ε_p over x′ mod p is 0.
  - So the terms with d = ∏p ≤ X^{1−ε} cancel exactly by CRT. Pairs whose y-smooth part of (x² − x′²)(x² + x′² + 2) exceeds X^{1−ε}
    number ≤ X^{3/2+o(1)} (Rankin with σ = ½, using y ≤ polylog). Each contributes ≤ N^{o(1)}(¾)^{2π}.
  - Hence Var ≤ E² X^{−1/2+o(1)} + E.
- **Theorem S.** If π(y) ≤ (C₁ − ε)·log₂N with **C₁ := 1/(2 log₂(4/3)) = 1.2047…**, then g(N,y) ≥ N^{c(ε)}.
  For π(y) ∈ [(1+ε)log₂N, (C₁−ε)log₂N] this exceeds N^{1+o(1)}2^{−π(y)} + polylog. **So SP with threshold log₂N is false.**
  (The ½-law in sp-threshold.md §2 was a statement about F1–F4 only. Those four families do die at log₂N, but they are not extremal.)

## 2. Survey of algebraic families: ratio θ/(average bits per prime) (code/dick.py, code/fam4.py; p < 6000)
The ratio is (log₂ of family size)/(Σ_p log₂(1/c_p)) per log₂N. A family survives until π(y) ≈ ratio·log₂N.
- Ratio 1: random halves; squares x² (1 bit at p ≡ 1 (4)); x^{2^J} and B_J (1 bit at p ≡ 1 (2^{J+1})).
- **Ratio C₁ = 1.2047:**
  - x² + c, c ≠ 0 (numerically 1.2016–1.2018 for c ∈ [−4,4]): ¾ at every p.
  - Dickson D_{2^J} (D₄: 1.208; D₈: 1.201): FREE at every p except p ≡ ±1 (mod 2^{J+1}) (density 2/n), and ¾ there.
  - Why Dickson is free: values t^n + t^{−n} keep the "type" of v² − 4 (split vs torus), so v and −v have the same type. Within a
    type the image subgroup avoids −1 once 2^{v₂(p∓1)} | n.
- Worse: cubics (best 0.80), x⁴+1 (0.81), x³+1 (0.52), products (x²+1)(y²+1) (0.52), x^6+1 (0.60); generic degree d ≈ 1/(0.32d).
- One-variable polynomials with f(x)+f(y) reducible are (Fried/Ritt) essentially x^n and Dickson. Generic f pay ≥ 0.3 bits at every
  prime. [INSTINCT] **sup over polynomial families = C₁.**

## 3. Refined conjecture
**(SP*)** [INSTINCT]: for every ε > 0, g(N,y) ≤ (log N)^{O(1)} once π(y) ≥ (C* + ε)log₂N, where C* := sup over algebraic families.
Conjecturally C* = C₁ = 1/(2log₂(4/3)).
- The node needs SP_C for SOME constant C (H3 gives p ≤ t^k with k ≥ 3, far above any C·log₂N), so the reduction survives.
- SP* would be false for every C only if some family had unbounded ratio. That needs per-prime cost bits → 0 relative to θ.
  - Polynomial families cannot: their non-free primes form a Chebotarev set of density ≥ ~θ·(constant).
  - Multi-variable families have image nearly uniform mod p, so ratio ≤ ~1.
- New quantitative target: the second extremal pattern is "¾ at all primes" (x²+c) or "free except a 2/n-density set" (Dickson).
  Both are degree-2 phenomena: conics x² + y² = −2c, or the norm-torus structure.

## 4. Function-field remark [PROOF sketch]: SP's F_q[t] analogue fails even more strongly
- Take q ≡ 3 (4), small primes = monic irreducibles of degree ≤ D with D odd. The squares family {g² : deg g < n/2, small-coprime,
  ×i-halves at even-degree P} is free at all odd-degree P, since −1 is a non-square in F_{q^{odd}}.
- Even-degree primes are only a ≈ 1/q fraction of π(D). So the family survives until π(D) ≈ (q/2)·n log₂q.
- Lesson: SP depends on Chebotarev uniformity of splitting types at every scale. In ℤ, half the primes ≤ y are ≡ 1 (4) for every y;
  in F_q[t] the top-degree parity breaks this. A proof of SP* must use this arithmetic of ℤ, not just CRT/sieve combinatorics.

## 5. Coding-theory reformulation [INSTINCT / LIT pointer]
- SP is the list-recovery problem for Chinese-remainder codes (codewords n ≤ N, coordinates n mod p², p ≤ y) with antipode-free
  lists of size about p²/2, far beyond the Johnson radius (Guruswami–Sahai–Sudan CRT decoding needs lists ≪ q).
- In the Reed–Solomon world the analogue fails (squares give q^{k/2} codewords with values in an antipode-free set when q ≡ 3 (4)).
- The integers escape only via varying splitting types: the x^n and Dickson families are the CRT analogues of subfield/power-residue
  subcodes.
