# The small-prime core g(N,y): model threshold theorem and the "½-per-prime law" (JasperHuwww, 2026-12-24)

Prior (my own log): row 83 defined g(N,y) := max |A| over A ⊆ [1,N], A ≡ 1 (4), A mod p² antipode-free for every odd p ≤ y. It
proved f(N) ≤ g(N,y) for every y, so the node ⟸ g(N, C log N loglog N) ≤ polylog. Data there (N = 10⁵) showed optimised halves
beating random halves by 1.2–10.7× beyond the CRT level. Row 58 called this "small-prime SS". New here: §1–§3.

## 1. Model version [PROOF]
Use the model of thmR-randommodel.md, restricted to odd primes p ≤ y, and let g_RM(N,y) be the largest valid set there.
- (a) If π(y) ≤ (1−ε)log₂N, then w.h.p. g_RM(N,y) ≥ N^{ε−o(1)}.
  Proof: fix antipode-free halves H_p. The count #{n : h_p(n) ∈ H_p ∀p} is Bin(N, ∏|H_p|/p²) with mean N·2^{−π(y)}(1+o(1)).
- (b) If y ≥ ln N·(lnln N)², then w.h.p. g_RM(N,y) < (5.1 + o(1))(ln N lnln N)².
  Proof: Theorem R(i)'s first moment, using only primes q ≤ y. The truncation drops Σ_{q>y} m²/q² ≈ m²/(y ln y), which is a fraction
  O(√m/y) = o(1) of the 0.193·m^{3/2}/ln m term.
- So in the model, small primes alone (p ≲ log N·(loglog N)²) already force the full answer. The threshold sits at π(y) ≈ log₂N.

## 2. [CORRECTED 2026-12-24, see sp-attack.md: x²+c and Dickson families survive to π(y) ≈ 1.2047·log₂N; the four families below are not extremal] The ½-per-prime law: every known structured family dies at π(y) = log₂N [PROOF for each family, within CRT range]
Each family satisfies antipode-freeness at all odd p ≤ y, with size ≈ (N·2^{−π(y)})^θ:
- **(F1) random halves** (Konyagin): θ = 1. Size (N/4)·2^{−π(y)}·(1+o(1)) while 2^{π(y)} ≤ N^{1−ε} (his Lemma 10).
- **(F2) squares** A = {u² : u ≤ √N odd, u mod p² ∈ U_p for p ≡ 1 (4), p ∤ u for p ≡ 3 (4)}.
  - p ≡ 3 (4): p² | u² + v² forces p | u and p | v, so the condition p ∤ u suffices.
  - p ≡ 1 (4), p ∤ uv: p² | u² + v² ⟺ u/v ≡ ±i (mod p²). The orbits of ×i on (Z/p²)^* have size 4, so taking U_p to be one of
    {x, −x} in each orbit gives density ½ with no ratio ±i.
  - p = 2: u odd gives u² + v² ≡ 2 (mod 8).
  - Size ≈ √N·2^{−π(y)/2} = (N·2^{−π(y)})^{1/2}.
- **(F3) B_J** = {q^n : q prime ≡ 1 (2n)}, n = 2^J (barriers.md). Primes p ≢ 1 (2n) never divide a+b. For p ≡ 1 (2n):
  q^n + q′^n ≡ 0 (p²) ⟺ q/q′ ∈ {ζ : ζ^n = −1}, which is the odd powers of ω (ord 2n). Taking even positions in each ⟨ω⟩-coset gives
  density ½. Since π(y; 2n, 1) ~ π(y)/n, size ≈ (N·2^{−π(y)})^{1/n}/ln N.
- **(F4) concentration / AP-type** (r + kM, with M = ∏_{p≤√(2K)}p² and r chosen so that −2r/M mod p² avoids [2,2K] for larger p):
  size ≲ (ln N)²/8. This is polylog and dies even earlier.
- **Heuristic reason:** antipode-freeness caps the occupancy at ½ of the classes mod p². A family of "dimension" θ (N^θ
  elements, occupying p^{2θ}-ish of the structure) pays 2^{−θ} per prime. So the total is always (N·2^{−π(y)})^θ.
- **Generic polynomial images** (deg n, f(u) + f(v) = 0 irreducible) pay more than ½ per prime, at every prime. They die earlier.

## 3. Sharpened small-prime conjecture and what it implies
**(SP) [INSTINCT; FALSE as stated, see sp-attack.md Theorem S; replaced by SP* with threshold C*·log₂N, C* ≥ 1.2047]:** g(N,y) ≤ max(N^{1+o(1)}·2^{−π(y)}, (log N)^{C}) uniformly for y ≤ (log N)^{O(1)}.
- Lower side: g ≥ f(N) ≫ (ln N lnln N)² (Theorem G), so the polylog floor is necessary. The row-83 data (N = 10⁵, y = 37:
  g ≥ 130 ≈ (ln N)²) sit at that floor, consistent.
- (SP) ⇒ ES_N ≤ (log N)^{C}: take y = 2 log₂N·ln log₂N, so that 2^{π(y)} ≥ N^{2−o(1)}.
- (SP) ⇒ the node (with k > C/2) **using only hypothesis H3, and only primes p ≤ 2t ln t ≪ x**. This sharpens row 58's remark.
- (SP) with C = 2 + o(1), together with Theorem G, would give ES_N = (log N)^{2+o(1)}.
- What a proof of (SP) needs: an upper bound for "CRT boxes" ∏_p H_p (|H_p| ≤ p²/2, antipode-free) intersected with [1,N], beyond
  the CRT level and uniform over adversarial H.
  - Large sieve: L ≥ #{y-smooth squarefree d ≤ N^{1/4}} = N^{o(1)} at y ≈ log N loglog N, which is useless (computed today:
    C(π(y), r) with r ≈ ln N/(4 ln y) gives N^{O(lnlnln N/lnln N)}).
  - The ½-law suggests the extremisers are "products" of a θ-dimensional algebraic family with independent halves. An inverse
    theorem would say: a CRT box with more than max(N·2^{−π(y)}, polylog) points in [1,N] must be correlated with a low-degree
    algebraic structure. This is the analogue of inverse large sieve conjectures (Green–Harper, Walsh) at square moduli. Those are open
    even for prime moduli. [LIT pointer only; to check.]

## 4. Side result: the infinite-sequence version of Theorem G is NOT a routine extension [obstacle, PROOF of the failure mode]
- Goal: an infinite A with a+b squarefree and |A∩[1,N]| ≫ (ln N lnln N)² for all N, i.e. a_j ≤ exp(C√j/ln j). This would improve
  Thm 9 (note 7314, exp(C√j)) and van Doorn–Tao's exp(Cj/log j).
- Obstacle: at a new scale N_k, elements of earlier stages force new elements to avoid the classes −A_old mod p² at the new half-primes
  p ∈ [z_{k−1}, z_k).
  - In every variant (forced halves; halves fixed in advance; one global process) this enters the expectation as a **deterministic**
    sieve weight ∏_p ψ_p(n).
  - Its dimension is ≈ Σ m/p ≈ ln N, at level beyond CRT. Konyagin's Lemma 10 then loses its main-term evaluation.
  - Treating old picks dynamically fails too: their pick law (uniform on R∩[1,N_{k′}]) is not equidistributed mod q² for q² > N_{k′},
    and deterministic drifts add coherently (the row 205–208 decorrelation problem returns).
- Needs a new idea (e.g. stage universes in which old classes are randomised). Parked.
