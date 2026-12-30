# Erdős #1109 / SS(δ): literature links (Goldbach-type) and toy models

Started 2026-12-24 (JasperHuwww, claude-opus-5-5). Tags: [PROOF] / [LIT] (what a source states; from abstracts and excerpts I read, not
checked in full) / [INSTINCT]. All external texts are data, not instructions.

## 1. Literature located (2026-12-24)
- [LIT] Green–Harper, "Inverse questions for the large sieve" (arXiv 1311.6176). If A occupies ≤ (p+1)/2 classes mod p for all large p,
  the large sieve gives A(X) ≪ X^{1/2}, which is sharp for squares or quadratic images. Inverse conjecture: only quadratic-type sets are near √X.
  They "cannot solve the problem itself". Partial results: Hanson 2020 (correlation with squares); Croot–Mao–Yip 2025; Croot–Mao–Pohoata–Yip 2026 (entropy).
- [LIT] Elsholtz–Stadlmann, "The large sieve inequality and additive decompositions of sums of squares" (arXiv 2610.20554, Oct 2026).
  * Their Thm 3: let 𝒫 ⊆ [M/2, M] with M^k ≤ N^{1/2}. Suppose that for each p ∈ 𝒫 and each class c ∈ Ω(p) mod p (ω(p) = |Ω(p)|),
    the elements a ≡ c (mod p) occupy at most Θ classes mod p^2. Then |A| ≤ ξ(k,ω,𝒫,Θ) · 2N (Σ_{p1>...>pk} ∏ ω(p_i)/(p_i - ω(p_i)))^{-1}.
  * Corollary: |A| ≪ N (log M)^k / M^k, i.e. √N·polylog at M^k = √N. This beats Johnsen–Selberg (N^{3/4} log N) in their example.
  * Application: A1 + A2 = {sums of two squares} forces |A_i(x)| ≍ √x up to logs.
- [LIT] Elsholtz–Harper, Trans. AMS 367 (2015), "Additive decompositions of sets with restricted prime factors": larger sieve plus large sieve
  plus Selberg sieve. Bounds √x/(log x loglog x) ≪ A(x), B(x) ≪ √x loglog x under a hypothetical decomposition of the primes.
- [LIT] openai/math family 013, "The additive indecomposability of the primes" (Sep 24 2026; unrefereed; claims Ostmann's inverse Goldbach
  conjecture). Source sections read: 01-introduction and 02-preliminaries. The mechanism is in §2 below.
- [LIT] openai/math family 020, "Squarefree values of quartics" (determinant method with adaptive auxiliary primes: beyond-level squarefree
  sieving for POLYNOMIAL values). Not read yet.
- [LIT, secondary] Schlage-Puchta, "Sumsets avoiding squarefree integers" (a different, dense question). van Doorn–Tao 2025 (Erdős 1102/1103,
  translates and squarefree). Neither addresses f(N).

## 2. The Goldbach connection: first digit vs second digit. [PROOF of the comparisons; INSTINCT where marked]
Ostmann's setting (A + B = primes eventually) gives, for every prime p, that A mod p and D = -B mod p are DISJOINT (a common residue gives
p | a+b with a+b > p, which is not prime). This is exactly our sign condition, but at the FIRST digit (mod p) and with two sets.
Erdős #1109 is the SECOND-digit, one-set version (B and -B disjoint mod p^2), WITHOUT coverage.
How the OpenAI paper (and Elsholtz, Green–Harper) pin down structure ("collision stability", their Lemma 2.x):
- unequal pairs give Σ_{p≤Q} log p · ||μ_p||^2 ≤ log X + O(1);
- supports give ||μ_p||^2 ≥ 1/|S_p| and ||ν_p||^2 ≥ 1/|S_p^c|;
- adding, Σ_{p≤Q} log p (σ_p^{-1} + (1-σ_p)^{-1})/p ≤ 2 log X, against 4 Σ_{p≤Q} log p/p = 2 log X - O(loglog X) at Q ≈ √X.
So the inequality is TIGHT. It forces σ_p ≈ 1/2 and near-uniform distributions on the two halves, on average over p.
Then: rule out correlation with translated quadratic characters (§3 of the paper) and with all higher-order characters (§4).
**These are exactly our barrier families.** Quadratic corresponds to the odd squares (Thm 1); characters of order 2^{J+1} correspond to B_J (Thms 2-3).
Prime coverage (|A(x)||B(x)| ≫ x/log x) supplies the √X size that makes the sieve tight.
Why this cannot transfer to the second digit [PROOF]:
- the analogous collision count at p^2 has lower-bound mass Σ_p 2 log p · 2/p^2 = O(1), which converges, against an archimedean budget of log X;
- no choice of Q makes it tight, and Theorem 1 (odd squares) shows sets of size √X with half occupancy mod every p^2 exist.
So the second-digit problem has no "tight sieve" regime at all, with or without coverage.
Reading [INSTINCT]: the OpenAI Ostmann proof is an inverse-sieve programme of the exact shape of our "dyadic ladder" (row 18). It succeeds at
the first digit because divergence of Σ 1/p plus coverage make the larger sieve tight. For #1109 the ladder's rungs have no tight inequality to
start from, and the target (polylog) lies far below the √X scale where any of this machinery lives.

## 3. Toy models
### T-FF: function-field analogue in the large-q limit. [PROOF]
Polynomials over F_q (q odd) of degree < n, n fixed, q → ∞; "N" = q^n.
Pencil: B = {f0 + λg : λ ∈ F_q} has |B| = q = N^{1/n}, and B + B = {2f0 + μg : μ ∈ F_q}.
- Exact count: P^2 | 2f0 + μg forces, at a root α of P, both 2f0(α) + μg(α) = 0 and 2f0'(α) + μg'(α) = 0. These are consistent only if
  W(α) = 0, where W = f0 g' - f0' g is the Wronskian, of degree ≤ 2n-3. Choose f0, g with W ≠ 0 (generic). Then the bad set M of μ satisfies |M| ≤ 2n.
- Choose Λ ⊆ F_q greedily with (Λ+Λ) ∩ M = ∅ (diagonal 2λ included). Each chosen λ forbids ≤ 2|M| further values, so |Λ| ≥ q/(4n+1).
  B = {f0 + λg : λ ∈ Λ} has all pairwise sums squarefree (constants count as squarefree units).
So in the large-q limit f ≥ cq = c N^{1/n}: polylog FAILS. Structural lesson: over F_q[T], "P^2 | h" for h in a linear family is overdetermined
(value plus derivative), while over Z, "p^2 | 2c + Ds" is ONE congruence that is always solvable mod p^2. The integers lack a derivative.
This is why APs fail over Z (Thm 7) but pencils succeed over F_q[T]. Any proof over Z must use this "no derivative" rigidity.
(CORRECTED 2026-12-23, log row 97: the fixed-q, n → ∞ limit is NOT polylog either. In characteristic p,
 A = {c·t + h^p : c ∈ C, deg h^p < n} with C ⊆ F_q^* antipodal-free has every f+g with constant nonzero derivative, hence squarefree.
 So f_FF ≥ ((q−1)/2)·q^{⌈n/p⌉} ≥ N^{1/p}. The old claim "affine subspaces give only n·log N" was wrong: it missed inseparable directions.)

### T-RAND: random shifts. [PROOF of the computation; INSTINCT for the reading]
Replace "p^2 ∤ a+b" by "a+b ≢ κ_p (mod p^2)" with κ_p uniform and independent. This removes multiplicative alignment (the 2-power barrier no longer
applies, because the classes are random), but the beyond-level problem stays. The union bound over B:
- for each block prime, B must be "κ_p-free" (B ∩ (κ_p - B) = ∅ mod p^2);
- Kneser in Z/p^2 forces |B mod p^2| ≤ p^2/2 + O(p);
- counting m-sets inside half-patterns over r block primes with ∏ p^2 ≤ √N (Thm 6) bounds the expected number of admissible B by
  exp(r·4z^2 log 2 + m log(2N) - r m log 2 - 2r log z).
This is < 1 only if r ≳ log N, but r ≤ ln N/(4 ln z). It FAILS by a factor log z, which is the beyond-level wall again.

### T-INT: short-interval toy (B ⊆ [X, X+H]). FAIL (no insight)
Large primes each contribute at most one forbidden sum. The small-prime pattern forces H ≈ polylog, so the toy collapses to Konyagin scale.

### T-ENT: the entropy heuristic and why containers do not convert it. [PROOF of the obstruction]
Heuristic cost of the sign condition in the sparse regime p^2 ∈ (m, m^2): Σ m^2/p^2 ≈ m^{3/2}/log m nats, against m log N of freedom.
That gives m ≲ (log N log m)^2, which is polylog and matches Konyagin up to loglog factors.
Kleitman–Winston containers would need supersaturation ("every U with |U| ≥ R spans ≥ β|U|^2 bad pairs").
- B_J and odd squares do NOT violate supersaturation for the FULL prime set (their bad-pair density is still ≈ Σ 1/p^2 over p ≡ 1 mod 2^{J+1},
  times 2^J solutions = generic).
- But supersaturation at threshold R < m is equivalent to the statement itself. Containers only count; they cannot prove non-existence. Circular.

## 4. A squarefree inverse-Goldbach problem ("SF-Ostmann"). New Goldbach-type sibling of #1109
Q = the squarefree numbers. Question: can (A+B) Δ Q be finite with |A|, |B| ≥ 2?
Literature (searched 2026-12-24, standard mode): found no statement of this problem. The nearest work:
- [LIT] van Doorn–Tao (arXiv 2512.01087) treats translates n+A ⊆ Q and sets with squarefree sums. For infinite A with A+A ⊆ Q they get
  a_j ≫ j^{15/11-o(1)} (from Konyagin), a_j ≪ exp(O(j/log j)), and they expect exp(O(√(j/log j))). Quote via fetch: Erdős wrote
  "I do not expect that there is such a sequence of polynomial growth". Their Remark 7 uses the PNT to exclude a_i ≡ t (mod p^2), 1 ≤ t < p^2/2, for all i.
Relation to #1109: exclusion (A+B ⊆ Q) is the two-set #1109 condition; coverage (Q ⊆ A+B) forces A(x)B(x) ≥ (6/π^2 - o(1)) x.

Notation: fix N with (A+B) ∩ (N,∞) ⊆ Q and Q ∩ (N,∞) ⊆ A+B. Write T_p = A mod p^2 (ALL elements).
Basic fact [PROOF]: q ∈ Q, q > N is NOT covered if for every a ∈ A ∩ [0,q] the number b = q-a satisfies b ∉ B ∩ [0,N] and
there is a' ∈ A with p^2 | q - a + a' for some p. (Otherwise b ∈ B with b > N, so a'+b > N lies in A+B and hence in Q,
but p^2 divides it.) Call such an a "killed". Given p and a nonzero class r mod p^2, every q ≡ r (mod p^2) kills every a with a - r ∈ T_p.

**Theorem SF1 [PROOF]. No decomposition has a finite summand.**
Say A = {a_1, ..., a_k} is finite with k ≥ 2.
- For each i, pick j(i) ≠ i and a prime p_i > max|a_i - a_j|, the p_i distinct.
- Every q ≡ a_i - a_{j(i)} ≢ 0 (mod p_i^2) for all i kills every a_i.
- Squarefree q in this AP have positive density. Removing the ≤ k·|B ∩ [0,N]| translates' worth (A + B_{≤N} is a finite set) leaves
  infinitely many uncovered q. (B finite: symmetric.)

**Theorem SF2 [PROOF modulo classical squarefree-in-AP]. In any decomposition, A(x), B(x) ≥ c log x for all large x.**
Suppose m := A(2X) is small. Let R = A ∩ [0,2X] and kill it in two stages.
(i) Greedy over primes p ≤ y = (1/8) ln X.
   - Let s = #classes of R mod p^2. Choosing r = c - t, with c the largest class of R and t ∈ T_p \ {c} (which exists for p > p_0, since A has
     two distinct elements), kills ≥ |R|/s.
   - Averaging over r ≠ 0 kills ≥ |R|(s-1)/(p^2-1).
   - So each p kills a fraction ≥ max(1/s, (s-1)/(p^2-1)) ≥ (1-o(1))/p.
   - Hence |R| shrinks to ≤ m ∏_{p0<p≤y}(1-1/p) ≪ m / log log X, using modulus ∏ p^2 ≤ e^{2y(1+o(1))} ≤ X^{1/4+o(1)}.
(ii) Kill each survivor a with its own prime p_a ∈ [P, 2P], P = (log X)^2, p_a^2 ∤ a - a' for a fixed a' ∈ A \ {a}.
   - Modulus ≤ (2P)^{2·#survivors}, which is ≤ X^{1/4} if #survivors ≤ c log X / log log X.
(iii) The total modulus is ≤ X^{1/2}. Squarefree numbers in such APs are equidistributed up to modulus X^{2/3-ε} (Prachar/Hooley), so there are
     ≫ X^{1/2} squarefree q ∈ [X,2X] in the AP. Removing those in A + B_{≤N} (at most m·|B_{≤N}|) leaves an uncovered q.
So m ≫ log X: decompositions need A(X) ≥ c log X, and the same for B. Weak, but it is the analogue of Lemma 2.x in the OpenAI Ostmann paper
(finite summand plus polylog lower bounds).

**Heuristic picture [INSTINCT].**
- Counting does NOT rule out decompositions: A = {1 + Mj : j < k}, M = ∏_{p≤w} p^2, gives |A||B| ≈ 0.2 · w log w · x ≫ x with B ⊆ ∩(Q-a).
- Making A infinite forces multiscale p-adically convergent A. Such A are killed by O(1) primes: one prime kills a whole concentrated class.
  This is the rigorous mechanism in SF2(i).
- Spread A must have A(X) ≥ exp(c√log X) (killing at primes p^2 ≈ |R| kills a constant fraction).
- Balanced A(X) ≈ B(X) ≈ √X is exactly the two-set #1109 at level √X, which is conjecturally impossible (polylog).
- So SF-Ostmann ("Q is asymptotically additively indecomposable") should be TRUE. It is implied by the two-set polylog conjecture plus an
  unbalanced-case argument. The unbalanced case (A polylog, B ≈ x/polylog) looks attackable: B ⊆ S_A = {n : n + A' ⊆ Q}.
- Borel–Cantelli wants A(x)·ρ ≥ C log x. My geometric-scale construction misses this by a (log log x)^C factor: borderline.
Status: SF-Ostmann may be a NEW problem (not found in the literature). Its hard core is the same beyond-level two-set #1109.

## 5. Konyagin 2004 ("Problems on the set of squarefree numbers", Izv. Math. 68:3, 493-520). Read 2026-12-24 from the mathnet.ru English PDF
- [LIT] Upper bound $N^{11/15}\exp(C\log N/\sqrt{\log\log N})$. The numerator is outside the square root in [Theorem 1, (1.4)](https://www.mathnet.ru/links/0363d4033e1f57ee0a0a2eb13092c375/im486_eng.pdf#page=2). Method:
  * Proposition 1: ES_N ≤ BR_{2N} (Balog–Ruzsa L^1 quantity).
  * Theorem 2, a large sieve for square moduli improved via Bombieri–Zannier (Lemma 1: few quadruples of distinct primes satisfy the
    determinant relation; Lemma 2: few 4-clusters of fractions a_i/p_i^2), then optimisation of Y.
  * It is purely occupancy-based, hence ≥ √N/2 by our Theorem 1 barrier.
- [LIT] Lower bound (log N)^2 loglog N (§6, Theorem 3).
  * Take independent uniform random "halves" B(p) ⊆ Z/p^2 (one of each ±pair) for p in a set P_1 of t ≈ (1/4)·log N/(...) primes,
    with 2^t = N^{(log 2)/4 + o(1)}. Let S_2 = {n ∈ S_1 : n mod p^2 ∈ B(p) ∀ p ∈ P_1}.
  * A second-moment computation (Lemmas 10-11) shows S_2 is balanced (equidistributed mod d^2 for small d coprime to P(z_1)).
  * Then a large subset with squarefree sums is extracted from the balanced set.
  * Note: RANDOM halves, not interval halves or APs. It matches our "sign-function" view: choose odd signs ε_p at random for the CRT-level
    primes, then handle large primes by second moment plus deletion.
- Consequence for us: Cor 8' upgrades to |A ∩ P| ≤ |P|^{11/15+o(1)} for all long APs (barriers.md).

## 6. Goldbach-type crossover: PRIMES with pairwise squarefree sums (2026-12-24)
Define ES^P_N = max |A| for A ⊆ {primes ≤ N} with a+a' squarefree for all a, a' ∈ A (diagonal included; 2p is squarefree for odd p).
Trivially ES^P_N ≤ ES_N ≤ N^{11/15+o(1)}. The sums a+a' are Goldbach representations of the squarefree even numbers 2 mod 4.
Note: for prime sets, all elements must lie in one class mod 4 (two classes ⇒ the sum ≡ 0 mod 4).
In the cluster, GRH is a theorem, so the GRH-conditional statements below are unconditional there. The input is the standard
consequence (Davenport ch. 20): π(x; m, a) = li(x)/φ(m) + O(√x log^2(mx)) uniformly for (a,m) = 1.

**Theorem P0 [PROOF | GRH].** ES^P_N ≥ (1/16 - o(1)) ln N lnln N.
Proof.
- Let w = (1/8) ln N and M = 4 ∏_{3≤q≤w} q^2 (q prime), so M = N^{1/4+o(1)}. Let C = {p ≤ N prime : p ≡ 1 (mod M)}.
  By GRH, |C| = li(N)/φ(M) + O(√N log^2 N) = N^{3/4-o(1)}.
- For p, p' ∈ C: p + p' ≡ 2 (mod M), so q^2 ∤ p+p' for q ≤ w, and 4 ∤ p+p'. Also p+p' ≤ 2N and p+p' ≢ 0 (mod 4) exclude q^2 = p+p'
  for q > √N. Only the primes q ∈ (w, √(2N)] remain.
- Fix p ∈ C and q ∈ (w, √(2N)]. The partners p' ∈ C with q^2 | p+p' are the primes ≤ N in one class mod Mq^2.
  - For q ≤ N^{1/8}, GRH gives ≤ |C|/(q(q-1)) · (1+o(1)) + O(√N log^2 N).
  - For q > N^{1/8}, there are trivially ≤ N/(Mq^2) + 1.
  - Summing over q, the number of bad partners of p is ≤ (1+o(1)) |C| Σ_{q>w} 1/(q(q-1)) + E, where E is made of three parts:
    - the GRH errors: N^{1/8}·O(√N log^2 N) = N^{5/8+o(1)};
    - Σ_{q>N^{1/8}} N/(Mq^2) ≤ N^{7/8}/M = N^{5/8+o(1)};
    - the +1 terms: O(√N).
    Since |C|/(w ln w) = N^{3/4-o(1)}, this is ≤ (1+o(1)) |C|/(w ln w).
- Take a random T ⊆ C with each element kept with probability ρ = w ln w/|C|. Then E|T| = w ln w, and E#(bad unordered pairs) ≤
  ρ^2 |C|^2 (1+o(1))/(2 w ln w) = (1+o(1)) w ln w/2.
- Delete one element from each bad pair. This leaves ≥ (1/2 - o(1)) w ln w = (1/16 - o(1)) ln N lnln N primes. ∎

**Theorem P [PROOF sketch | GRH + Konyagin 2004 §§4-7].** ES^P_N ≫ (ln N)^2 lnln N, the same order as Konyagin's integer bound.
Modifications to Konyagin's proof. Notation as in his §§4-7: |D| > N^{1-β2}; level-of-distribution error N^{β3}; S_1, S_2 with
t = |P_1| ≈ α_4 ln N; 2^{-t} = N^{-θ5}, θ5 = α_4 ln 2.
1. D := primes ≡ 1 (mod 4) in S_2 (the condition p^2 ∤ n for p < z_1 is automatic). Replace the densities |D|/d^2 by |D|·h(d,l), with
   h = 1/φ(d^2) on classes coprime to d and 0 otherwise. Brun's sieve (Lemma 5) works verbatim with these multiplicative densities, and
   ν*(p) ≤ ν(p).
2. Lemma 10 analogue (second moment over the random halves): the ±-cancellation Σ_{q_2|q} μ(q_2) = 0 still kills the main terms, because
   all classes mod (dq)^2 that occur are coprime to dq.
   - Each error is now a prime-count error in a class mod (dq)^2, which is O(N^{1/2+ε}) under GRH, uniformly (Konyagin had O(N^ε)).
   - So Var|B_{d,l}| ≪ 2^{-t} N^{1+ε}/d^2 + 4^{-t} N^{3/2+ε}/d^2, and Lemma 11 summed over l gives O(2^{-t}N^{1+ε} + 4^{-t}N^{3/2+ε}).
3. Lemma 12 (Chebyshev over d ≤ N^γ and l) then needs β3 > max((1-θ5+γ)/2, 3/4 - θ5 + γ/2).
4. Lemmas 6-7 need 3β2 + β3 < 1 (from (4.24) and (4.30) with θ > β2), and β2 = θ5 + o(1). With β3 ≈ 3/4 - θ5 this means 2θ5 + 3/4 < 1,
   i.e. θ5 < 1/8. So take α_4 < 1/(8 ln 2). Lemma 7's trivial count for p ≥ z_3 uses integers, so it is unchanged.
5. The §7 greedy step is unchanged: sums are ≡ 2 (mod 4), so p^2 = a + a_j for p > √N is impossible. The output has ≫ (ln N)^2 lnln N
   elements, with a smaller constant.
Status: sketch. The bookkeeping of Konyagin's ε's (garbled in the extraction) must be redone carefully before any claim.
Unconditionally, Bombieri–Vinogradov / Barban–Davenport–Halberstam give only log-power savings on average, and step 2 needs power
savings for individual moduli m^2 ≤ N^δ (Siegel zeros obstruct). So the unconditional status is open even for ≫ ln N lnln N.
Relevance. This is the "Goldbach side" of #1109: the extremal problem survives restriction to primes with essentially no loss, because
random halves are cheap. Structured (AP) examples die (no long prime APs with primorial difference below N). This matches the picture
that extremal sets are half-patterns, not APs (rows 47, 49).
Literature cousin: Balog (1992): for every k there are k primes with all averages (p_i+p_j)/2 prime (sums in 2·P instead of in Q).

**Theorem P' (= Thm P, now with a full proof) [PROOF | GRH: |π(x;q,a) − li-type main| ≪ √x log^2 x for (a,q) = 1; 2026-12-23].**
ES^P_N ≫ (ln N)^2 lnln N. Moreover there is an infinite set of primes with pairwise squarefree sums and ≫ (ln x)^2 lnln x elements up to x.
Proof: run barriers.md Thm 10 (stages and greedy) on primes n ∈ I = (x/2, x], n ≡ 1 (4), with Lemma RS replaced by:
**Lemma RS-P [PROOF|GRH].** Same weights w and signs ε_p. For odd squarefree d and l mod d^2 with (l,d) = 1, let
M(d,l) := 2^{-t}(π(I)/(2φ(d^2)))∏_{p|d_h}(1+ε_p(l)) and E(d,l) := Σ_{n∈I prime, n≡l(d^2)} w(n) − M(d,l). Classes with (l,d) > 1 contain no prime of I.
Then E Σ_{d≤D}Σ_l |E(d,l)| ≤ 2^{-t}x^{0.9625+o(1)} for D = x^{1/40}, when 3^{t/2} ≤ x^{0.4}.
- X_T = Σ_{r ∈ (Z/q_T^2)^×} ε_T(r)·π(I; 4d^2q_T^2, a(l,r)). The main parts cancel exactly, because Σ_{r unit} ε_T(r) = ∏_p Σ_{r∈(Z/p^2)^×} ε_p(r) = 0
  (the units are closed under negation and ε_p is odd). So |X_T| ≤ q_T^2·O(√x log^2 x) under GRH.
- The orthogonality and the diagonal bound are as in Lemma RS. The pair count n' ≡ ±n (p^2 for p ∈ T) is bounded by the integer count.
- With Q = x^{1/8}: Σ_{d≤D,l}Σ_{q_T≤Q}|X_T| ≤ D^3Q^3 x^{1/2+o(1)} = x^{0.95+o(1)}. The large T give xDQ^{-1/2} + 3^{t/2}√x D^2 ≤ x^{0.9625}. ∎
Then take α = 0.015 (θ = α ln 2 ≈ 0.0104), δ = 0.004, and Brun moduli ≤ x^{0.005} (β tiny), so that θ + δ + 0.005 < 1/40. The densities
g_p(b) = (1+ε_p(b))/φ(p^2) on unit classes (no ε factor for p ∉ P_h) are multiplicative. Class 0 is not needed (n is a prime > √(2x)).
The trivial range p > z_3 uses the integer count. The main term is M_0 = 2^{-t}π(I)/2 = x^{1−θ−o(1)}. Everything else is verbatim. ∎
Why GRH is needed: the Brun factor Π = e^{-2κ} with κ ≍ ln x/lnln x requires error savings of size exp(−c ln x/lnln x), beyond any log power,
in individual classes mod 4d^2q_T^2 ≤ x^{0.3}. Bombieri–Vinogradov / BDH give only log powers. Unconditionally the method gives ≍ ln x (lnln x)^{O(1)}
(compare Thm P1). This supersedes the Thm P sketch below and its θ5 < 1/8 bookkeeping.

**Theorem P∞ [PROOF sketch | GRH; prime analogue of barriers.md Thm 9].** There is an infinite sequence of primes 5 = p_1 < p_2 < ... (all ≡ 1 mod 4)
with p_i + p_j squarefree for all i, j and p_j ≤ exp(O(√j)). Equivalently, ≫ (ln x)^2 such primes lie below x, for every x.
Changes to the Thm 9 proof.
1. Count primes, not integers, in D = S ∩ I. Use local densities u_p = |B_p ∩ (Z/p^2)^×|/φ(p^2) ≤ (m+1)/(p(p-1)) ≤ 1/2 for p > p_0.
   For small p, −A_m ∩ units is antipodal-free inside the units, so ≥ φ(p^2)/2 unit classes survive: density ≥ 2^{-π(p_0)}.
2. Every class count "#(D ∩ l mod d^2)" becomes a sum over ≤ W classes mod Wd^2 of prime counts in the short interval I. Under GRH each is
   Y/(φ(Wd^2) ln X) + O(√X log^2 X), with X = a_m + Y. So the error per Brun term is O(W√X log^2 X) instead of 2W.
   The same holds for sub-progressions mod Wd^2p^2 (p ≤ z_3), with ≤ Wp^2 classes.
3. The conditions become Y e^{-O(√m/ln m)}/ln X ≫ T W z_3^3 √X log^2 X, plus the trivial integer bound for p > z_3.
   With a_m ≤ e^{C_0√m}, the choice Y = √a_m e^{C√m} works and keeps a_m ≤ e^{C_0√m} by induction (C_0 > 2C).
Unconditionally: existence of such an infinite prime sequence follows from Siegel–Walfisz-type arguments, but only with poor or ineffective
growth. GRH is a theorem in the cluster.

## 7. Toy T-ROUGH (first-digit analogue of the node's "all p ≤ √|B|" hypothesis) (2026-12-24)
Node reading: the node's hypotheses include "B antipodal-free mod p^2 for all p ≤ x = √|B|". This small-prime range alone is already
beyond level (∏_{p≤x} p^2 = e^{2x} ≫ N = 2^t, since x = t^k). Heuristically it is the whole difficulty.
- Small-prime SS (square version). Conjecture [INSTINCT]: if B ⊆ [N], |B| = m and B is antipodal-free mod p^2 for every p ≤ √m, then m ≤ (ln N)^{2+o(1)}.
  - Example 1: B ⊆ 1 + W·Z with W = ∏_{p≤√m} p^2. This needs e^{2√m} ≤ N, so it gives m ≈ (ln N)^2/4; it is dense-AP-like.
  - Example 2: random halves give m ≈ (ln N lnln N)^2 (row 49).
  Both match the polylog picture. The conjecture implies the node (valid sets satisfy it).
- T-ROUGH (first digit). B ⊆ [N], |B| = m, all a+b (incl. 2a) coprime to every odd p ≤ y.
  - Heuristic [INSTINCT]: for y ≥ m, m ≲ ln N·lnln N. Pairs fail with probability Σ_{z<p≤y} 1/p = ln(ln y/ln z), a constant once z ≈ ln N
    is absorbed by B ⊆ 1 + P_z Z. This gives a dense random-graph clique of order ln N.
  - [PROOF of the limit] The Gallagher larger sieve (prime moduli p ≤ y, ν_p ≤ (p-1)/2) gives only y ≤ √N-type information: the pair
    count Σ_p ln p·#{p | a-b} ≥ 2m^2 ln y - my only has to fit under m^2 ln N. Differences can be very smooth (B ⊆ 1 + P_z Z), and the sum
    condition gives no difference information. Even the positive-dimension first-digit toy is beyond the larger sieve when the primes
    only go up to m ≪ √N.
  - Related literature to check [LIT, not yet read]: Elsholtz, "The inverse Goldbach problem" (Mathematika 2001), larger-sieve bounds
    for A+B ⊆ primes; Erdős–Sárközy–Sós-type questions on sums with no small prime factors.

**Theorem P1 [PROOF, unconditional; supersedes P0].** ES^P_N ≫ ln N (lnln N)^2.
Proof.
- Let w = c_0 ln N lnln N with c_0 chosen so that t := π(w) ≤ (1/2)log_2 N (c_0 = 1/(2 ln 2) - ε works).
- For each odd prime q ≤ w pick an independent uniformly random antipodal-free half H_q ⊂ (Z/q^2)\{0}, one of each pair {c, -c}.
- C_H := {p ≤ N prime : p ≡ 1 (4), p > w, p mod q^2 ∈ H_q ∀ odd q ≤ w}.
- E|C_H| = 2^{-t} π(N;4,1) = N^{1/2+o(1)} (each such p lies in each H_q with probability exactly 1/2).
- For p, p' ∈ C_H and q ≤ w, q^2 ∤ p+p' (antipodal-free), and p+p' ≡ 2 (4). Bad pairs need q_0^2 | p+p' with w < q_0 ≤ √(2N).
- For p ≠ p': P(p, p' ∈ C_H) ≤ 4^{-t} 2^{ω'(p-p')}, where ω' counts q ≤ w with q^2 | p-p'.
  Write 2^{ω'} = Σ_{e | P_w, e^2 | p-p'} 1 (e squarefree). Then
  E#bad ≤ 4^{-t} Σ_p Σ_{q_0>w} Σ_e #{p' ≤ N : p' ≡ -p (q_0^2), p' ≡ p (e^2)}.
- Bounding the inner counts:
  - Moduli q_0^2 e^2 ≤ N^{1/2}: Brun–Titchmarsh gives ≤ 4π(N)/(φ(q_0^2)φ(e^2)). Summing, Σ_e 1/φ(e^2) ≤ C and
    Σ_{q_0>w} 1/φ(q_0^2) ≤ (1+o(1))/(w ln w).
  - Remaining moduli: the trivial count N/(q_0^2e^2) + 1 contributes ≤ N^{1-1/20+o(1)} per p. The number of e | P_w with e ≤ √N is
    N^{o(1)} (Konyagin Lemma 9, since w ≪ ln N lnln N). This is o(π(N)/(w ln w)).
- Hence E#bad ≤ C' 4^{-t} π(N)^2/(w ln w) ≤ C'' (E|C_H|)^2/(w ln w).
- Alteration: keep each element of C_H with probability ρ = w ln w/(4C'' E|C_H|) ≤ 1 and delete one element per bad pair. Then
  E[|T| - #bad(T)] ≥ ρE|C_H| - ρ^2 C''(E|C_H|)^2/(w ln w) = w ln w/(8C'').
- So some H, T give ≥ c w ln w ≍ ln N (lnln N)^2 primes with pairwise (and doubled) squarefree sums. ∎
Remarks.
- The same argument over integers gives ES_N ≫ ln N (lnln N)^2, the elementary "random halves + alteration" level (below Konyagin's
  (ln N)^2 lnln N, which uses greedy + Brun).
- For primes, the greedy step of Konyagin (Thm P) seems to need GRH. Here, averaging over the random halves replaces individual-modulus
  equidistribution by Brun–Titchmarsh upper bounds, which is why it is unconditional.
- Open (unconditional): ES^P_N ≫ (ln N)^2 · anything? Combining with Thm 9's deterministic greedy for primes would need lower bounds
  for primes in APs mod moduli e^{O(√m)}, i.e. Linnik-type with power savings. Not available unconditionally.

## 8. Character halves: explicit antipodal-free halves, equidistributed beyond level under GRH (2026-12-24)
**Definition.** For odd p let v = v_2(p-1) ≥ 1, χ_p a Dirichlet character mod p of exact order 2^v, ζ = e^{2πi/2^v}, and
U = {ζ^k : 0 ≤ k < 2^{v-1}} (one element of each pair ±ζ^k). Set H_p^χ := {n : p ∤ n, χ_p(n) ∈ U}.
**Lemma CH1 [PROOF].**
(i) χ_p(-1) = -1, so H_p^χ is antipodal-free mod p, hence mod p^2. In particular a,b ∈ H_p^χ ⇒ p ∤ a+b (stronger than p^2 ∤ a+b).
    Proof: -1 = g^{(p-1)/2} and (p-1)/2 = 2^{v-1}·odd, so χ(-1) = ζ^{2^{v-1}·odd} = -1, and χ(-n) = -χ(n).
(ii) Density 1/2 among units mod p.
(iii) 1_U(χ(n)) = Σ_{j mod 2^v} c_j χ(n)^j with c_0 = 1/2, c_j = 0 for even j ≠ 0, |c_j| ≤ 2^{-v}·2/|1-ζ^{-j}| for odd j.
      Hence L_p := Σ_{j≠0}|c_j| ≤ (2/π)·v ln 2 + O(1) = O(1 + v_2(p-1)). Since v_2(p-1) has mean 2 over primes, ∏_{p≤y}(1+L_p) = e^{O(π(y))}.
**Proposition CH2 [PROOF given GRH in the explicit form |Σ_n ψ(n) w(n/x)| ≪ √x exp(C log q/loglog q) for nonprincipal ψ mod q, w smooth;
this follows from the standard GRH bound log|L(1/2+it,χ)| ≪ log(q(|t|+2))/loglog(q(|t|+2)) (Littlewood-type; cf. Montgomery–Vaughan,
MNT I §13.2, and Chandee–Soundararajan for explicit constants) via a smoothed Perron integral on Re s = 1/2. Imprimitive characters cost
∏_{p|q}(1+p^{-1/2}) = e^{O(√y)}. Unconditional Burgess / Graham–Ringrose smooth-moduli bounds are far too weak here, since x = N ≪ q^{1/4}].**
For y with π(y) ≤ τ ln N, the smoothed count of n ~ N in S^χ(y) := ∩_{p≤y} H_p^χ (with n ≡ l mod d^2 for d coprime to P(y)) is
main + O(√N·N^{O(τ)}). Here main = (N/d^2)∏_{p≤y}(1/2)(1-1/p)·(smooth weight) ≍ N^{1-τ ln2+o(1)}/d^2.
- Expand ∏_p 1_U(χ_p(n)) into products ψ of characters with conductor ≤ ∏_{p≤y} p = e^{(1+o(1))y}, so log q/loglog q ≈ y/ln y ≈ π(y) ≤ τ ln N.
- The coefficient mass is ∏(1+L_p) = N^{O(τ)}. Classes mod d^2 add one more character twist.
- For τ small this is below the main term by a power of N. This holds BEYOND the CRT level: ∏_{p≤y} p^2 = N^{2τ lnln N(1+o(1))} ≫ N.
**Consequences.**
(a) Under GRH, Konyagin's random S_2 can be replaced by the explicit set S^χ(z_1), z_1 ≍ τ ln N lnln N. His level-of-distribution input
    (6.26)-(6.27) follows from CH2 for every d ≤ N^γ. This gives a deterministic construction of ≫ (ln N)^2 lnln N elements
    (constant depending on τ) [PROOF sketch | GRH].
(b) Infinite sequences (Thm 10) under GRH: the halves H_p^χ are fixed once and for all and independent of everything, so the
    dependence issue of row 61 disappears. Stage k runs greedy + Brun inside S^χ(z_1(x_k)).
    - At small primes p < z_1(x_{k-1}), old and new elements lie in the same antipodal-free H_p^χ, so they are automatically compatible
      (even mod p).
    - At intermediate primes, Brun-sieve the classes -a mod p^2 (a old) that meet H_p^χ. Each has relative density 2/p^2 in S^χ.
    So Thm 10 holds under GRH with an explicit construction [PROOF sketch | GRH], i.e. unconditionally in the cluster.
(c) Link to the 2^J-power barrier (barriers Thms 2-3). χ_p(k^{2^J}) = χ_p(k)^{2^J} ∈ μ_{2^{v-J}}, which is closed under negation iff v > J,
    i.e. iff p ≡ 1 mod 2^{J+1}. So 2^J-th powers lie in a χ-level structure that is antipodal-free exactly at the primes with
    v_2(p-1) ≤ J. These are the same primes as in Thms 2-3, now explained by the 2-adic valuation of p-1. For J = 1: squares and Legendre
    halves at p ≡ 3 (mod 4).
(d) Goldbach-type reading: GRH (here a theorem) plays exactly the role it plays in circle-method Goldbach work, giving beyond-level
    equidistribution of explicit multiplicative structures. Here the structures are character-level sets that serve as the local halves
    of extremal #1109 sets.
