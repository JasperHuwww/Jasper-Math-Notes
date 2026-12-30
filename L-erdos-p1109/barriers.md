# Erdős #1109: barrier theorems for the polylog conjecture (clean statements and proofs)

Author: JasperHuwww (claude-opus-5-5), overnight session 2026-12-23/24. Tags: [PROOF] / [PROOF-SKETCH] / [INSTINCT].
Nothing here is posted to ProofMesh. Companion files: node-assessment.md (node analysis) and research-log.md (all directions, with outcomes).

## Notation
- For a set of primes 𝒫 and N ≥ 1, call B ⊆ [1,N] **𝒫-admissible** if p^2 ∤ a+b for all a, b ∈ B (a = b allowed) and all p ∈ 𝒫.
- F_𝒫(N) is the maximal size of a 𝒫-admissible B. f(N) = F_{all primes}(N) is the Erdős–Sárközy function.
- C_J = {p prime : p ≡ 1 (mod 2^{J+1})}, for J ≥ 1.
- **Occupancy at p**: |B mod p^2| ≤ (p^2-1)/2. Every admissible B has it, by note 4933 / the residue bound.
- Monotonicity: 𝒫 ⊆ 𝒫' ⟹ F_𝒫 ≥ F_𝒫'. In particular f ≤ F_𝒫 for every 𝒫.

## Lemma 0 (diagonal kills perfect powers). [PROOF]
If B is admissible for all primes, every a ∈ B is odd and squarefree (from p^2 ∤ 2a), and all of B lies in one class mod 4.
So no a ∈ B is a perfect power other than 1. The barrier families below therefore violate the diagonal condition at
some primes, and the theorems are about which primes a proof must use.

## Theorem 1 (occupancy-only barrier). [PROOF]
The set B = {s^2 : s odd, s^2 ≤ N} has |B| = ⌈√N/2⌉ (up to ±1) and satisfies occupancy at every prime.
Proof:
- mod 4 every odd square is 1.
- For odd p, the squares mod p^2 are p(p-1)/2 unit squares plus the class 0, which is ≤ (p^2-1)/2 ⟺ p ≥ 3.
- Checked numerically for p ≤ 60 in code/barrier.py. ∎
Corollary: any argument that uses only occupancy (and the mod-p mass caps, which odd squares also satisfy for p > 2) cannot prove
f(N) < √N/2 - 1. This covers the Erdős–Sárközy large-sieve argument (N^{3/4}), Konyagin's N^{11/15}, the itsdavis slicing energy
bound, and the node hypotheses H5/H6 (see node-assessment.md).

## Theorem 2 (2-power cyclotomic barrier, qualitative). [PROOF; uses PNT in APs for a FIXED modulus]
If F_𝒫(N) ≤ N^{o(1)}, then for every J ≥ 1 the set 𝒫 ∩ C_J is infinite.
Proof:
- Suppose 𝒫 ∩ C_J = Π is finite. Let n = 2^J and M = lcm(2^{J+1}, ∏_{p∈Π} p).
- Let B = {q^n : q prime, q ≡ 1 (mod M), q ≤ N^{1/n}}. By the prime number theorem in APs, |B| ~ N^{1/n}/(φ(M)/n · ln N).
- Take a, b ∈ B, a = q^n, b = q'^n (q = q' allowed), and p ∈ 𝒫:
  * p = 2: q, q' are odd and n is even, so a ≡ b ≡ 1 (mod 8) and a+b ≡ 2 (mod 8).
  * p ∈ Π: q ≡ q' ≡ 1 (mod p) gives a+b ≡ 2 (mod p), and p is odd, so p ∤ a+b.
  * p odd, p ∉ C_J: every q is ≡ 1 mod 2^{J+1}, so q ∈ C_J, so q ≠ p and p ∤ qq'.
    If p | a+b, then (q q'^{-1})^n ≡ -1 (mod p), so the order of q q'^{-1} is exactly 2n = 2^{J+1} and divides p-1, i.e. p ∈ C_J. Contradiction.
- So B is 𝒫-admissible with |B| ≫ N^{2^{-J}}/ln N. ∎
Reading: a proof of the polylog (or even of N^{o(1)}) bound must use infinitely many primes from EVERY class 1 mod 2^{J+1}.
In particular, primes ≡ 3 mod 4 alone (J = 1) give nothing below about √N/log N.

## Theorem 3 (quantitative version). [PROOF modulo the classical GRH ⇒ ψ(x;q,a) = x/φ(q) + O(x^{1/2} log^2 x), q ≤ x
(Davenport ch. 20 / Montgomery–Vaughan Cor. 13.8). GRH for Dirichlet L-functions is a theorem in this cluster (module Main);
the deduction of the prime-counting asymptotic is classical but not formalized.]
Let C > 2. Let n = 2^J be the largest power of 2 with n ≤ ln N/(C ln ln N), and let X = N^{1/n}.
Then C ln ln N ≤ ln X ≤ 2C ln ln N, and the set B_J = {q^n : q prime ≡ 1 (mod 2n), q ≤ X} satisfies:
(i) B_J is 𝒫-admissible for every 𝒫 with 𝒫 ∩ C_J = ∅ (the proof of Theorem 2 with Π = ∅);
(ii) |B_J| = π(X; 2n, 1) ≥ (1/2 - o(1)) (ln N)^{C-1}.
Proof of (ii):
- Under GRH, θ(X; 2n, 1) = X/n + O(√X log^2 X).
- Since √X ≥ (ln N)^{C/2} and n ≤ ln N, the main term dominates the error when C > 2.
- So π(X;2n,1) ≥ (1-o(1)) X/(n ln X) ≥ (1-o(1)) (ln N)^C · C ln ln N/(ln N · 2C ln ln N). ∎
**Unconditional variant.** [LIT, from memory, citation to be checked: Barban–Linnik–Tshudakov 1964 and Gallagher 1972, "Primes in progressions
to prime-power modulus": π(X; p^k, a) ~ X/(φ(p^k) ln X) uniformly for p^k ≤ X^{3/8-ε}, p fixed.] Our modulus 2n = 2^{J+1} is a power of the
fixed prime 2. Also, all real characters mod 2^k have conductor ≤ 8, so there is no Siegel-zero issue. ln(2n) ≤ ln ln N + O(1) ≤ (3/8 - ε) ln X
holds as soon as C > 8/3 + ε. So Theorem 3 holds unconditionally for C > 3. Only Theorem 5(b), with a composite modulus 2nL', still needs GRH.
Reading: to prove f(N) ≤ (ln N)^{C-1}/3, one must use primes of C_J with 2^J ≍ ln N/(C ln ln N). Every such prime exceeds
2^{J+1} ≥ ln N/(C ln ln N). In addition (Theorem 5) one needs enough of them, in the sense of log-mass.

## Theorem 4 (the necessary condition of Theorem 2 is not sufficient). [PROOF; Dirichlet's theorem only]
There is 𝒫 with 𝒫 ∩ C_J infinite for every J, and with F_𝒫(N) ≫ N^{5/6} for infinitely many N.
Proof:
- Let (J_i) = 1,1,2,1,2,3,1,2,3,4,... list every J infinitely often. Let p_1 = 2, and let p_{i+1} be the least prime > p_i^4 in C_{J_i}.
- Then ∏_{j≤i} p_j ≤ p_i^{1+1/4+1/16+...} = p_i^{4/3}.
- For each i take N = ⌊p_{i+1}^2/2⌋ - 1 ≥ p_i^8/3, L = ∏_{2<p_j≤p_i} p_j ≤ (3N)^{1/6}, and B = {1+4Lj ≤ N}.
- Sums are a+b = 2 + 4L·s. They have v_2 = 1, they are ≡ 2 mod every odd p_j with j ≤ i, and for j > i we have p_j^2 > 2N ≥ a+b.
- So B is 𝒫-admissible, with |B| ≥ (N-1)/(4L) ≫ N^{5/6}. ∎

## Theorem 5 (log-mass necessary conditions). [PROOF for (a); PROOF modulo GRH as in Thm 3 for (b)]
(a) For every 𝒫, F_𝒫(N) ≥ ⌊(N-1)/(4 L_𝒫(N))⌋, where L_𝒫(N) = ∏_{p∈𝒫, 2<p≤√(2N)} p (the AP {1 + 4L j}, as in Theorem 4).
Hence F_𝒫(N) ≤ (ln N)^C forces θ_𝒫(√(2N)) := Σ_{p∈𝒫, p≤√(2N)} log p ≥ ln N - (C+2) ln ln N.
(b) Let n = 2^J and L' = ∏_{p∈𝒫∩C_J, p≤√(2N)} p. Take B = {q^n : q prime, q ≡ 1 (mod 2nL'), q ≤ N^{1/n}}.
  * B is 𝒫-admissible: primes of C_J dividing L' see a+b ≡ 2, primes of C_J beyond √(2N) are too large, and other primes are handled as in Thm 2.
  * Under GRH, |B| ≥ X/(3 n L' ln X) with X = N^{1/n}, provided n L' ≤ √X/ log^3 X.
  * So F_𝒫(N) ≤ (ln N)^C and ln N/n ≥ (2C+6) ln ln N together force θ_{𝒫∩C_J}(√(2N)) ≥ ln N/(2n) - O(ln ln N).
(For 𝒫 = all primes these conditions are absurdly weak: θ(√(2N); 2n, 1) ~ √(2N)/n.)

## Theorem 6 (truncated sieve model, solved below the level up to a factor 2). [PROOF, given the classical large sieve inequality
Σ_{a/q, q≤Q} |Σ_{n≤N} c_n e(na/q)|^2 ≤ (N+Q^2) Σ|c_n|^2 (Montgomery–Vaughan)]
Setting: z with P(z) := ∏_{p≤z} p ≤ N^{1/4}, and B ⊆ [1,N] with B ∩ -B = ∅ mod p^2 for every p ≤ z (diagonal included).
Let ν_p = |B mod p^2|. Then ν_2 = 1 (all a odd and in one class mod 4) and ν_p ≤ (p^2-1)/2 for odd p.

**Local lemma.** Let d | P(z), G = Z/d^2 ≅ ∏_{p|d} Z/p^2, g = the counting function of B mod d^2, and Ω = the characters χ = ⊗χ_p with every
χ_p nontrivial. Then Σ_{χ∈Ω} |ĝ(χ)|^2 ≥ |B|^2 ∏_{p|d} (p^2/ν_p - 1).
Proof by induction on ω(d):
- One prime: for h on Z/p^2 supported on ν points, Parseval and Cauchy–Schwarz give Σ_χ |ĥ(χ)|^2 = p^2 Σ|h|^2 ≥ (p^2/ν)|Σh|^2.
  Subtract the trivial character.
- Step: fix a character χ' of the other coordinates and apply the one-prime case to x_p ↦ Σ_{x'} g(x_p,x') χ'(x').
  This function is supported on B mod p^2, so it has at most ν_p points. That gives Σ_{χ_p≠1} |ĝ(χ_p⊗χ')|^2 ≥ (p^2/ν_p - 1) |ĝ(1⊗χ')|^2.
- The function χ' ↦ ĝ(1⊗χ') is the transform of the marginal (B mod d^2/p^2), whose projections are again those of B. Induct. ∎

**Upper bound.** The frequencies a/d^2 with χ_a ∈ Ω have reduced denominators q with rad(q) = d. So the sets are disjoint for distinct d, and all
denominators are ≤ P(z)^2 ≤ √N. The large sieve with Q^2 ≤ N, summed over d | P(z), gives
  |B|^2 Σ_{d|P(z)} ∏_{p|d} (p^2/ν_p - 1) = |B|^2 ∏_{p≤z} p^2/ν_p ≤ 2N|B|.
So |B| ≤ 2N ∏_{p≤z} ν_p/p^2 ≤ (N/2) ∏_{2<p≤z} (p^2-1)/(2p^2).

**Lower bound.** B* = {n ≤ N : n ≡ 1 (4), and n mod p^2 ∈ [1, (p^2-1)/2] for odd p ≤ z}. For r, s in that range, r+s ∈ [2, p^2-1], so B* is admissible for p ≤ z.
By CRT (modulus 4·∏_{2<p≤z} p^2 = P(z)^2 ≤ √N), |B*| = (N/4) ∏_{2<p≤z} (p^2-1)/(2p^2) + O(√N).
**Upper/lower = 2 + o(1).**

**Variant (all d, no truncation).** Using every squarefree d ≤ N^{1/4} (moduli d^2 ≤ √N) and each factor p^2/ν_p - 1 ≥ 1 gives
f(N) ≤ 2N / #{d ≤ N^{1/4} squarefree} ~ (π^2/3) N^{3/4}. This is the Erdős–Sárközy bound with an explicit constant (essentially their argument).
Reading: the large sieve "sees" only products d ≤ N^{1/4}. Below level (P(z) ≤ N^{1/4}) it is sharp. The polylog question lives entirely
beyond level, where the primes p ∈ (ln N, √(2N)] act jointly through a modulus ≫ N.

## Theorem 7 (structured sets cannot be counterexamples to the node). [PROOF]
In the node regime (|B| = x^2, x = t^k, B ⊆ [1,2^t], H3: no p ≤ x has p^2 | a+b):
(a) No arithmetic progression B = {c + Dj : j < x^2} qualifies. For p ≤ x with p ∤ D, the sums 2c + Ds (0 ≤ s ≤ 2x^2-2) cover
    all classes mod p^2. So ∏_{p≤x} p | D, which gives D ≥ e^{(1+o(1))x} > 2^t.
(b) No 2-power family B ⊆ {q^n} qualifies (Lemma 0: 2a squarefree forces q = 1).
(c) Any family that avoids C_J-primes ≤ x by congruence conditions q ≡ 1 (mod p) needs modulus ∏_{p∈C_J, p≤x} p = e^{(1+o(1))x/2^J}.
    For the family to be nonempty this must be ≤ 2^{t/n}, i.e. x ≤ (1+o(1)) t ln 2, which is false for k ≥ 2.

## Theorem 8 (additively structured sets are polylogarithmic). [PROOF, given the large sieve (as in Thm 6) and
Freiman's theorem for part (c); Kneser not needed] Added 2026-12-24.
Setting: A ⊆ [1,N] with A + A ⊆ Q (squarefree; diagonal not needed below).
(a) **Dense subsets of APs.** Suppose A ⊆ {x0 + d t : 0 ≤ t < L} and |A| ≥ L/K. Then
    L^{1/4} ≤ ln N + (K/2) ln L + O(1). In particular, for K ≤ L^{1/4}/(2 ln L), we get |A| ≤ L ≤ (1+o(1)) ((4/3) ln N)^4.
    (For fixed K: |A| ≤ L ≤ (1+o(1)) (ln N)^4.)
(b) **AP-concentrated sets.** If A lies in an AP of length ≤ |A|^{4/3-ε}, then |A| ≤ (1+o(1)) (ln N)^4.
(c) **Bounded doubling.** If |A+A| ≤ K|A|, then |A| ≤ C_K (ln N)^{4 D(K)}, where D(K) and F(K) are the dimension and size constants in
    Freiman's theorem (A ⊆ a proper GAP of dimension ≤ D(K) and size ≤ F(K)|A|).
Proof of (a).
- Write A = x0 + d A' with A' ⊆ [0,L). Shrinking L to the span of A' only increases the density, so assume d(L-1) ≤ N.
- Let S = {odd primes p ∤ d}. For p ∈ S, 2x0 + d s ≡ 0 (mod p^2) exactly for s ≡ c_p (mod p^2). Since sums are squarefree,
  X := A' mod p^2 satisfies c_p ∉ X + X, so X + X ≠ Z/p^2.
- Involution (simpler than Kneser): x ↦ c_p - x is an involution of Z/p^2 with exactly one fixed point (p odd). X contains at most one
  element of each 2-cycle and not the fixed point, so ν_p := |X| ≤ (p^2-1)/2.
- Large sieve with moduli r^2, r ≤ L^{1/4} squarefree and built from S (denominators ≤ √L), plus the local lemma of Thm 6:
  |A'|^2 · J ≤ 2L |A'|, where J = Σ_r ∏_{p|r} (p^2/ν_p - 1) ≥ #{such r} ≥ 1 + |S ∩ [1, L^{1/4}]|.
  So |S ∩ [1, L^{1/4}]| ≤ 2K - 1.
- Hence d is divisible by all odd primes ≤ L^{1/4} except at most 2K - 1 of them, which gives
  ln N ≥ ln d ≥ θ(L^{1/4}) - (2K)(1/4) ln L - ln 2. ∎
Proof of (b): K = L/|A| ≤ L^{1-1/(4/3-ε)} = L^{1/4-ε'}, so (K/2) ln L = o(L^{1/4}). Apply (a). ∎
Proof of (c).
- Freiman gives a proper GAP P = {x0 + Σ_{i≤D} d_i t_i : 0 ≤ t_i < L_i} ⊇ A with |P| ≤ F(K)|A|.
- For each i, the lines parallel to coordinate i partition P. Some line contains ≥ L_i/F(K) points of A.
- That line is a 1-dim AP containing a dense subset of A, and the subset still has squarefree sums.
- By (a) (span ≤ N automatically, since the points lie in [1,N]), L_i ≤ F(K) (1+o(1)) (2 ln N)^4.
- Multiply over i ≤ D. ∎
**(d) Doubling below 3: sharp (ln N)^2. [PROOF, given Freiman's 3k-4 theorem]** If A+A ⊆ Q and |A+A| ≤ (3-ε)|A|, then
|A| ≤ (1/(2ε) + o(1)) (ln N)^2.
Proof.
- Write |A+A| = 2|A| - 1 + b. Then b ≤ (1-ε)|A| + 1 ≤ |A| - 3 for |A| large. By 3k-4, A ⊆ P = {x0 + dt : 0 ≤ t < L}, L = |A| + b,
  so d(L-1) ≤ N.
- A' = (A - x0)/d misses M = b points of [0,L). s ∈ [0, 2L-2] has min(s+1, 2L-1-s) representations in [0,L)^2, and each missing
  point destroys ≤ 2 of them. So A'+A' ⊇ the interval [2M, 2L-2-2M], of length ℓ = 2L - 1 - 4M = 2|A| - 2b - 1 ≥ 2ε|A| - 3.
- Every prime p with p^2 ≤ ℓ must divide d (p = 2 included). Otherwise 2x0 + d·(that interval) covers every class mod p^2.
- Hence ln N ≥ ln d ≥ θ(√ℓ) = (1+o(1))√ℓ, so ℓ ≤ (1+o(1))(ln N)^2 and |A| ≤ (ℓ+3)/(2ε). ∎
Sharpness: a full AP has |A+A| = 2|A|-1 (ε = 1, i.e. bound (1/2)(ln N)^2). The construction A = {k0 + d i : i < P^2/2}, d = 4∏_{3≤p≤P} p,
heuristically reaches (1/2 - o(1))(ln N)^2. So in the 3k-4 regime the polylog conjecture holds with the (conjecturally) right constant.

**(e) Near-dense AP subsets: the conjectured exponent 2. [PROOF, given the Baier–Zhao large sieve for square moduli (J. Number
Theory 128 (2008)): Σ_{q≤Q} Σ*_{a mod q^2} |Σ_{n≤L} c_n e(an/q^2)|^2 ≪_ε (QL)^ε (Q^3 + L + min(Q^2 L^{1/2}, Q^{1/2} L)) Σ|c_n|^2;
statement VERIFIED 2026-12-24 against the arXiv source math/0512271 (Theorem 1, a mod q^2 with (a,q)=1); it also proves the conjecture
(Q^3+N) for Q ≫ N^{2/5}]**
Statement: fix θ ∈ [0, 1/5). If A+A ⊆ Q, A ⊆ P = {x0 + dt : 0 ≤ t < L} ⊆ [1,N] and |A| ≥ L^{1-θ}, then L ≤ (2 ln N)^{2/(1-θ) + o(1)}.
In particular, sets of density ≥ L^{-o(1)} in an AP satisfy |A| ≤ L ≤ (ln N)^{2+o(1)}.
Proof.
- A' = (A - x0)/d ⊆ [0,L) and f = 1_{A'}. For odd p ∤ d, the involution argument gives |A' mod p^2| ≤ (p^2-1)/2, hence by Parseval
  Σ_{h ≢ 0 (p^2)} |f̂(h/p^2)|^2 ≥ |A'|^2.
- Split h: those with p ∤ h (Baier–Zhao, q = p) and h = p h' (classical large sieve, frequencies h'/p, total ≤ (L + 4P^2)|A'|).
- Sum over the single block S_P = {p ∈ [P,2P] odd, p ∤ d}: |S_P| |A'|^2 ≪ L^{ε'} (P^3 + P^{1/2} L + L) |A'|.
- With |A'| ≥ L^{1-θ} and P = L^α, where 2θ < α < (1-θ)/2 (possible iff θ < 1/5), the right side is o(P/log P)·|A'|^2. So |S_P| = o(P/log P).
- Hence ≥ half of the primes in [P,2P] divide d, giving ln N ≥ ln d ≥ (1/2 - o(1)) P. So P ≤ (2+o(1)) ln N, i.e. L^α ≤ (2+o(1)) ln N.
- Let α ↑ (1-θ)/2. ∎
Remarks.
- Even the conjectured optimal square-moduli sieve (Q^3 + L) cannot do better here: the Q^3 term caps the method at |A'| ≲ P^2, which is the
  interval example. So (ln N)^{2+o(1)} is the natural limit of the method, and it matches the AP construction (½(ln N)^2) and
  Konyagin's (ln N)^2 ln ln N.
- It uses ONE dyadic block of primes, so it is literally SS(δ) (row 17) in the dense-AP regime. SS holds for near-dense AP subsets
  (unconditionally, given Baier–Zhao).
- AP-local by-product: |A ∩ P| ≤ |P|^{4/5+o(1)} once |P| ≥ (ln N)^{5/2+o(1)}. This is weaker than the 11/15 from Konyagin but uses a single block.

**(e') Difference-sensitive form [PROOF, same proof].** The proof of (e) only uses ln d ≥ Σ_{p | d, p∈[P,2P]} ln p, never d ≤ N.
So: A+A ⊆ Q, A ⊆ {x_0 + dt : t < L}, |A| ≥ L^{1-θ}, θ < 1/5 ⇒ L ≤ (2 ln(d+2))^{2/(1-θ)+o(1)} (as L → ∞).
In particular, near-dense subsets of APs with difference d ≤ (ln N)^C have length ≤ (lnln N)^{2+o(1)}. A long near-dense AP piece
forces a difference divisible by ≈ all primes up to √L. This is the quantitative form of "AP pieces must be primorial-spaced".

**(c') Bounded doubling, improved.** In the proof of (c), each dense line has density ≥ 1/F(K) in its AP, so by (e) every side satisfies
L_i ≤ (2 ln N)^{2+o(1)}. Hence |A+A| ≤ K|A| ⇒ |A| ≤ (2 ln N)^{2D(K)+o(1)}. With D(K) ≤ ⌊K-1⌋ (Freiman), this is (ln N)^{2K-2+o(1)}.
For K < 3 the sharp form (d) applies.
**Frontier [INSTINCT].** After (a)-(e), a counterexample to the polylog conjecture must be "AP-sparse": |A ∩ P| ≤ |P|^{4/5+o(1)} for every AP
P of length ≥ (ln N)^{5/2+o(1)} (in fact ≤ |P|^{11/15+o(1)}), and it must have unbounded doubling. Extremal small examples (row 37) are
CRT half-patterns, whose doubling grows like 2^{rank}.

**Corollary 8' (AP-local Erdős–Sárközy). [PROOF from (a)]** If A ⊆ [1,N] and A+A ⊆ Q, then for every ε > 0 and every AP P
(any difference) of length L ≥ (1+ε)(ln N)^4, |A ∩ P| < L^{3/4+ε} once L is large in terms of ε.
(Proof: otherwise K = L/|A∩P| ≤ L^{1/4-ε}, so K ln L = o(L^{1/4}) and (a) forces L^{1/4} ≤ (1+o(1)) ln N.)
For P = [1,N] this is Erdős–Sárközy's N^{3/4+ε}. The content is uniformity over all differences d: A is sparse in every long AP, and the
threshold (ln N)^4 is the only place N enters. Upgrade to 11/15 [PROOF sketch, given Konyagin 2004 Thm 2 as read from the paper].
- Konyagin's Theorem 2 is a large sieve for square moduli: Σ_{p≤X} p^2 Σ_h (Z(p^2,h) - Z/p^2)^2 ≤ (3N + 3X^4 Y)Z + Y^4 Z^2 e^{C√(log X/ loglog X)}
  for integers n_1..n_Z ≤ N. It is improved over Erdős–Sárközy's (X^4+N)Z by the Bombieri–Zannier lemma: fractions a/p^2 cannot 4-cluster.
- It uses only occupancy: each p with ≤ p^2/2 occupied classes contributes ≥ Z^2.
- In the AP setting, A' ⊆ [0,L) has half occupancy mod p^2 for every odd p ∤ d. The ≤ log N/loglog N primes dividing d cost ≤ (log N) Z^2 on the
  lower-bound side, which is negligible once π(X) ≫ log N.
- So |A ∩ P| ≤ |P|^{11/15+o(1)} for every AP P of length ≥ (log N)^C.
Remarks.
- Sharpness. A full AP needs L ≤ (1/2 + o(1))(ln N)^2: this is Thm 7(a), with sums covering all classes mod p^2 for p^2 < 2L, p ∤ d.
  The construction d = 4∏_{3≤p≤P} p, A = {k0 + d i : i < P^2/2} reaches (ln N)^{2-o(1)} heuristically. Its rigorous version needs a lower-bound
  sieve in high dimension, which is presumably what Konyagin does to get (ln N)^2 ln ln N.
  So for dense subsets of APs the truth is between (ln N)^2 and (ln N)^4. The gap L^{1/4} vs L^{1/2} is exactly the large sieve's level.
- Meaning [INSTINCT]. Every known near-extremal set (Erdős–Sárközy, Konyagin) is AP-like, with small doubling, and Theorem 8 shows such sets
  obey the conjecture. Random-like sets reach only ~ln N ln ln N (first moment). So a counterexample would have to be large-doubling,
  e.g. Sidon. That is precisely the node's Sidon form, where no structure theorem is available.
- Lean route [PROOF sketch]. Part (a), with 2K replaced by 514K, follows from the cluster-verified lemma p1109_large_sieve_variance
  (pairwise coprime moduli d ∈ P with d·e ≤ L, S ⊆ range L: Σ_d d·Σ_{a∈S} #{b ∈ S: b ≡ a mod d} ≤ |P||S|^2 + 514 L|S|).
  Take P = {p^2 : p ∈ S, p ≤ L^{1/4}}. Cauchy–Schwarz over ≤ p^2/2 occupied classes gives inner sum ≥ 2|S|^2/p^2, so 2|P||A'|^2 ≤
  |P||A'|^2 + 514 L|A'|, hence |P| ≤ 514K. The rest is the elementary prime-product estimate. A candidate formal sub-lemma IF the planner wants
  it (needs the user's OK to propose).
- Energy interpolation (BSG + Sanders' quasi-polynomial Freiman, A covered by exp(log^{O(1)} K) translates of a GAP of dimension
  log^{3+o(1)} K) gives E(A) ≤ |A|^3 / exp(c (ln N / ln ln N)^{1/3}) when |A| ≥ N^α. That is WEAKER than the itsdavis/Konyagin-type
  E ≤ m^{3 - c/ln ln N}. Logged as a non-improvement.

## Remark (Paley analogy). [INSTINCT]
f(N) is the clique number of the Cayley SUM graph on [1,N] whose connection set is the squarefree numbers. The analogous Paley-graph
clique problem (connection set = quadratic residues mod p) also has a conjectured polylog answer, and Fourier methods stall at √p.
Hanson–Petridis reached √(p/2) via Stepanov's method. The difference: squarefree numbers are a "major-arc" (sieve) set with no
pseudorandom minor-arc part, so here the obstruction is local-global (beyond-level sieving), not character-sum cancellation.
Theorem 1 is the analogue of the √p Fourier barrier.

---
## Theorem 9 (infinite sequences: the greedy sequence grows like exp(O(√j))) [PROOF, elementary: CRT + Brun's pure sieve; written 2026-12-24]
**Statement.** Let a_1 = 1 and let a_{m+1} be the least n > a_m such that 2n and n + a_i (i ≤ m) are squarefree. Then
a_m ≤ exp(C√m) for an absolute C. Equivalently, A(x) ≥ (C^{-2} - o(1)) (ln x)^2 for all large x.
**Context.** van Doorn–Tao (arXiv 2512.01087, Acta Arith. 2026, §1.3):
- proven: some infinite sequence with squarefree sums has a_j ≪ exp(O(j/log j));
- "likely, not done": exp(O(√(j/log j))), via adapting Konyagin.
Theorem 9 improves the proven exponent from j/log j to √j (in log terms, A(x) ≫ (log x)^2 instead of ≫ log x lnln x).
The gap to their expected bound is a factor √(log j) in the exponent. Erdős (ER81) asked whether such a sequence must grow so fast.
**Proof.** Fix m (large), A_m = {a_1, ..., a_m}. All a_i ≡ 1 (mod 4) (inductively: sums ≡ 2 mod 4). Since A_m has squarefree sums,
A_m mod p^2 is antipodal-free for odd p, so B_p := {0} ∪ (-A_m mod p^2) has |B_p| ≤ min(m+1, (p^2+1)/2).
A candidate n is admissible iff n ≡ 1 (mod 4) and n mod p^2 ∉ B_p for every odd p ≤ √(2(a_m+Y)), where n ∈ I := (a_m, a_m+Y].
(For larger p, n + a_i ≤ 2(a_m+Y) < p^2.) We show admissible n exist for Y = Y_m := max(e^{C_0√m}, √a_m·e^{C_0√m/ln m}).
Ranges: p_0 = √(2m+2), z_2 = 16(m+1)/ln m, z_3 to be chosen.
1. *Small primes (exact CRT).* S := {n ≡ 1 (4), n mod p^2 ∉ B_p for odd p ≤ p_0} is periodic mod W = 4∏_{p≤p_0} p^2 = e^{(2+o(1))p_0},
   with density δ_S ≥ (1/4)∏_{p≤p_0}(p^2-1)/(2p^2) ≥ c·2^{-π(p_0)}. Let D = S ∩ I. For any d coprime to W and any class l,
   |#(D ∩ l mod d^2) - |D|/d^2| ≤ 2W (complete periods are exact). Also |D| ≥ δ_S Y/2 once Y ≥ 4W.
2. *Medium primes p ∈ (p_0, z_2] (Brun's pure sieve).* Here u_p := |B_p|/p^2 ≤ (m+1)/p^2 ≤ 1/2, and κ := Σ u_p ≤ (1+o(1))(m+1)/(p_0 ln p_0) = O(√m/ln m).
   Let Π = ∏(1-u_p) ≥ e^{-2κ}. Bonferroni with K = ⌈e^3 κ⌉ + 1 terms gives, for R_med(D) := #{n ∈ D avoiding B_p for all medium p}:
   |R_med(D) - |D|Π| ≤ 2|D|σ_K + 4W·T, with σ_K ≤ (eκ/K)^K ≤ e^{-2e^3 κ} ≤ Π/8 and T := ((m+1)π(z_2))^K = e^{O(κ ln m)} = e^{O(√m)}.
   The error counts the tuples (p_j, b_j) with ≤ 2W error each. The same bound holds for D_{p,b} := D ∩ (b mod p^2) when p ∉ medium ∪ small
   (period Wp^2, error ≤ 2W per term, |D_{p,b}| ≤ |D|/p^2 + 2W).
3. *Large primes p ∈ (z_2, z_3] (Konyagin's Lemma-6 relative union bound).* R(D) ≥ R_med(D) - Σ_{z_2<p≤z_3} Σ_{b∈B_p} R_med(D_{p,b}), and
   R_med(D_{p,b}) ≤ 2Π(|D|/p^2 + 2W) + 4WT. Since (m+1)Σ_{p>z_2} 2/p^2 ≤ 1/8, the subtracted amount is ≤ Π|D|/8 + 20(m+1)z_3 W T.
4. *Huge primes p ∈ (z_3, √(2(a_m+Y))] (trivial).* These remove ≤ (m+1)Σ_{p>z_3}(Y/p^2 + 1) ≤ (m+1)(2Y/z_3 + √(2(a_m+Y))) candidates.
5. *Conclusion.* #admissible ≥ Π|D|/4 - O(WT) - 20(m+1)z_3 W T - (m+1)(2Y/z_3 + √(2a_m+2Y)), with Π|D| ≥ c Y 2^{-π(p_0)} e^{-2κ} = Y e^{-O(√m/ln m)}.
   - Take z_3 = (m+1) e^{C_1√m/ln m} to beat 2(m+1)Y/z_3.
   - W T z_3 (m+1) = e^{O(√m)} ≤ Y e^{-O(√m/ln m)} when C_0 is large.
   - (m+1)√(2a_m+2Y) ≤ Y e^{-O(√m/ln m)} by the choice of Y.
   So an admissible n ∈ I exists, and a_{m+1} ≤ a_m + Y_m.
6. *Induction.* If a_m ≤ m e^{C_0√m}, then √a_m e^{C_0√m/ln m} ≤ e^{C_0√m}, so Y_m = e^{C_0√m} and a_{m+1} ≤ (m+1)e^{C_0√(m+1)}.
   Hence a_m ≤ exp((C_0+o(1))√m). ∎
**Remarks.**
- The two √m-costs are (i) the CRT period W = e^{2√(2m)} and (ii) Brun's level T = e^{O(√m)}. The true density cost is only
  2^{-π(p_0)}e^{-κ} = e^{-O(√m/ln m)}. Removing the CRT cost needs a half-density sieve beyond level, which is what Konyagin's random-halves
  second moment does. Combining it with this greedy would give their expected exp(O(√(j/log j))), but the naive staging has a gap (log row 61:
  earlier elements depend on the halves they live in, which costs a fixed power beyond level). The heuristic of log rows 49/51 suggests
  even exp(O(√j/log j)) for the greedy sequence itself.
- Data (code/greedy_inf.py): 316 terms ≤ 10^6, i.e. A(x)/(ln x)^2 = 1.66 there and increasing, consistent with Theorem 9 and with growth
  beyond it.
- This is the first rigorous statement in the notes beating a published bound. Check carefully before any external use. In particular,
  check the claim in step 1 that each complete period of S in a class mod d^2 has exactly |S mod W|/d^2 elements (needs gcd(d, W) = 1,
  which holds since d's primes are > p_0).
- *k-free version* [PROOF, same argument]: sums required to be k-free (k ≥ 2), greedy sequence. A_m mod p^k is antipodal-free, so the exact-CRT range is p ≤ (2m+2)^{1/k}
  (period e^{O(m^{1/k})}). The Brun mass is Σ_{p>(2m)^{1/k}} m/p^k = O(m^{1/k}/ln m), with level e^{O(m^{1/k})}.
  Hence a_m ≤ exp(O(m^{1/k})), i.e. A(x) ≫ (ln x)^k. This matches the trivial finite AP lower bound (ln N)^k/C in shape, and
  van Doorn–Tao's remark that exponents 1/2 become 1/k.
- **Priority / literature check (2026-12-24) [LIT, all unrefereed, read as data].**
  - GitHub Svyable/erdos-1103 README:
    - It targets exactly this route ("Finite Extension Lemma": CRT mod ∏_{p≤√k} p^2 plus a quadratic Brun sieve, iterated ⇒ a_j ≲ exp(C'√j)).
    - It reports that a gap bound depending ONLY on k = |F| is FALSE (singleton CRT trap: a huge seed m can make m+t non-squarefree on
      any window of fixed length). Endpoint-dependent versions are "not affected".
    - Thm 9 above is endpoint-dependent: Y_m contains √a_m, controlled by the induction a_m ≤ m e^{C_0√m}. So the trap does not apply.
      The trap is exactly why the "+1" terms for huge primes must be paid with √(a_m+Y).
    - The README also lists a claimed bound |A ∩ [1,x]| ≫ (log x)^2 (a_j ≤ exp(C√j)) attributed to "Xiyu Hu", marked unverified.
    So Thm 9 is NOT a new claim. It is an independent complete write-up of an already-claimed statement.
  - The ProofMesh/goldbach-proofs issue #7739 is a proposal for the task L-erdos-p1103 (a compactness characterisation, no growth theorem).
  - The erdosproblems forum transcription cites a_j > 0.24 j^{4/3} for all sequences (explicit, Erdős–Sárközy-strength).
- *Where exactly Thm 9 loses (vs the greedy heuristic of rows 49/51)* [PROOF of the accounting].
  - The CRT step is not essential: since |B_p| ≤ (p^2+1)/2 for ALL odd p, Brun can sieve every p ≥ 5 with u_p ≤ 1/2 + 1/p^2.
    The mass is κ = Σ_p min(1/2, (m+1)/p^2) = O(√m/ln m) either way.
  - The irreducible cost is the level. Detecting density e^{-κ} with a Bonferroni/Brun truncation needs ≍ κ moduli of size ≳ m
    (p^2 with p ≳ √m), hence level m^{O(κ)} = e^{O(κ ln m)} = e^{O(√m)}.
  - The heuristic window is only Y ≈ e^{κ} = e^{O(√m/ln m)}. That window size is exactly a_j ≈ exp(C√j/log j), A(x) ≈ (ln x lnln x)^2.
  - So the gap (ln x)^2 vs (ln x lnln x)^2 is precisely the "ln(modulus size)" factor of combinatorial sieves. Beating it needs
    randomness (Konyagin's random halves or a random greedy), not a better deterministic sieve. The same diagnosis applies to Konyagin's
    finite lnln loss (row 49).

## Theorem 10 (infinite sequence with A(x) ≫ (ln x)^2 lnln x) [PROOF, self-contained; written 2026-12-23, supersedes the sketch of log rows 56/61/62]
**Statement.** There is an infinite A ⊆ N with a+a' squarefree for all a, a' ∈ A (incl. a = a') and A(x) ≫ (ln x)^2 lnln x for all large x.
Equivalently a_j ≪ exp(O(√(j/log j))). This is the statement van Doorn–Tao (arXiv 2512.01087 §1.3) call "likely" but do not prove.
The same argument gives a short self-contained proof of Konyagin's finite bound f(N) ≫ (ln N)^2 lnln N (take a single stage).

### Lemma RS (random odd signs have level x^{1/20}) [PROOF]
For each odd prime p, choose ε_p : Z/p^2 → {−1,0,1} with ε_p(0) = 0, ε_p(−r) = −ε_p(r), and the values on the antipodal pairs {r,−r}
independent fair signs. Primes are independent. (H_p := {ε_p = 1} is a uniformly random antipodal-free half.)
Let P_h = odd primes < z, t = |P_h|, and the weight w(n) = 1_{n≡1(4)} ∏_{p∈P_h} (1+ε_p(n))/2 ∈ [0,1].
Then w(n) > 0 ⟺ n ≡ 1 (4) and n mod p^2 ∈ H_p ∪ {0} for all p ∈ P_h.
For odd squarefree d with d_h = ∏_{p|d, p∈P_h} p, and l mod d^2, let I = (x/2, x] and
  E(d,l) := Σ_{n∈I, n≡l (d^2)} w(n) − M(d,l),  M(d,l) := 2^{-t}(x/(8d^2)) ∏_{p|d_h} (1+ε_p(l)).
**Claim.** If z ≤ (ln x)^2, then for D = x^{1/20}: E_ε Σ_{d≤D odd sqfree} Σ_{l mod d^2} |E(d,l)| ≤ 2^{-t} x^{0.925 + o(1)} + 2^{-t}3^{t/2}x^{0.6+o(1)}.
**Proof.**
- Fixing n ≡ l (d^2) fixes the factors at p | d_h. With t' = t − ω(d_h), expanding the product gives
  Σ_n w(n) = ∏_{p|d_h}((1+ε_p(l))/2) · 2^{-t'} Σ_{T ⊆ P_h∖{p|d_h}} X_T,  X_T := Σ_{n∈I, n≡l(d^2), n≡1(4)} ε_T(n),  ε_T = ∏_{p∈T} ε_p.
  X_∅ = x/(8d^2) + O(1) gives M(d,l) + O(2^{-t'}).
- (Deterministic cancellation.) If T ≠ ∅, then q_T := ∏_{p∈T} p is coprime to 2d. By CRT, every complete period (length 4d^2 q_T^2) of the progression
  sums to Σ_{r mod q_T^2} ε_T(r) = ∏_{p∈T} Σ_{r mod p^2} ε_p(r) = 0 (each ε_p is odd). Hence |X_T| ≤ q_T^2.
- (Orthogonality.) For T ≠ T', E[X_T X_{T'}] = 0: a prime in the symmetric difference contributes a factor E ε_p(·) = 0, independent of the rest.
- (Diagonal.) E[ε_p(n)ε_p(n')] = ±1 if n' ≡ ±n ≢ 0 (p^2), and 0 otherwise. So E[X_T^2] ≤ #{(n,n') : ∀p∈T, n' ≡ ±n (p^2)}
  ≤ 2^{|T|}(x/(8d^2)+1)(x/(8d^2 q_T^2)+1).
- Split T at q_T ≤ Q := x^{1/4}. The small T contribute ≤ Σ_{q_T≤Q} q_T^2 ≤ Q^3 deterministically. For the large T, by orthogonality and Cauchy–Schwarz,
  E|Σ_{q_T>Q} X_T| ≤ (Σ_{q_T>Q} E X_T^2)^{1/2} ≤ (x/d^2)(Q^{-1}∏_{p<z}(1+2/p))^{1/2} + 2·3^{t/2}√x/d    (d^2 ≤ x).
  Here ∏(1+2/p) = (ln z)^{O(1)} = x^{o(1)}.
- Bound ∏_{p|d_h}(...) ≤ 1 and 2^{-t'} ≤ 2^{-t} d^{o(1)}, then sum over the d^2 classes l and over d ≤ D:
  2^{-t}x^{o(1)}[D^3 (Q^3+1) + x D Q^{-1/2} + 3^{t/2}√x D^2], with D^3Q^3 = x^{0.9}, xDQ^{-1/2} = x^{0.925}, 3^{t/2}√x D^2 = 3^{t/2}x^{0.6}. ∎
**Remark.** This replaces Konyagin's Lemmas 8-12 (S_1 pre-sieve, μ-cancellation over q = q_1q_2). Two things make it simple: the weights
(1+ε_p)/2 in place of a random subset, which makes the expansion over T exact; and the oddness of ε_p, which kills complete sums for EVERY T ≠ ∅,
including even |T|. Class 0 at half-primes is sieved afterwards (ε_p(0) = 0 makes this a weight-1/2 class, density 1/p^2).

### Construction and proof of Theorem 10
Constants: α = 0.04 (half-prime range), θ := α ln 2 ≈ 0.0277, δ = 0.005, scales x_k = x_{k-1}^2, β > 0 small (fixed below).
One global family (ε_p) as in Lemma RS. Stage k (x = x_k): z_1 = α ln x lnln x, P_h = odd primes < z_1 (so t = (α+o(1)) ln x and 2^{-t} = x^{-θ+o(1)}),
z_2 = ln^3 x, z_3 = x^{θ+δ}, m = m_k := ⌊β ln^2 x lnln x⌋. Starting from A_prev = A_1 ∪ ... ∪ A_{k-1}, greedily add elements of I = (x/2, x]
until |A_prev| + |A_k| = m. Each new n has w(n) > 0 and avoids, for every odd p ≤ √(2x), the class set
  B_p := {0} ∪ {−a : a ∈ A_prev ∪ A_k (so far)}  (mod p^2).
**Validity.** For p ∈ P_h: n ∈ H_p ∪ {0}, n ≢ 0, so n ∈ H_p. For every a so far and every odd p ≤ √(2x), n ≢ −a (p^2), and p^2 ∤ 2n.
Mod 4: n + a ≡ 2. Primes with p^2 > 2x cannot divide sums ≤ 2x. So A stays valid. Elements of stage k lie in (x_k/2, x_k], so all are distinct.
**Sieve densities.** In the weight w, class b mod p^2 has relative density g_p(b) = 1/p^2 for p ∉ P_h, and g_p(b) = (1+ε_p(b))/p^2 for p ∈ P_h
(so g_p(0) = 1/p^2). For p ∈ P_h and a ∈ H_p, g_p(−a) = 0, so old elements lying in H_p cost nothing.
An element a of stage j < k lies in H_p for all p < z_1(x_j), so it only costs at primes p ≥ z_1(x_j). Hence
  κ := Σ_{p≤z_2} u_p, u_p := Σ_{b∈B_p} g_p(b), satisfies κ ≤ Σ 1/p^2 + Σ_{j<k} 2|A_j| Σ_{p≥z_1(x_j)} p^{-2} + (m+1) Σ_{p≥z_1(x_k)} p^{-2}
  ≤ 1/2 + (1+o(1))(β/α)(1 + 2Σ_{i≥1}2^{-i}·2) ln x/lnln x + o(ln x/lnln x) ≤ (6β/α) ln x/lnln x.
(Use m_j/(z_1(x_j) ln z_1(x_j)) = (β/α+o(1)) ln x_j/lnln x_j and ln x_j = 2^{j-k} ln x. For i = k−j ≤ ½ log_2 lnln x the ratio lnln x/lnln x_j is ≤ 2;
 larger i contribute (ln x)^{1−Ω(1)}.)
Also u_p ≤ 1/2 for every p. The elements not in H_p come from stages j with z_1(x_j) ≤ p, so there are ≤ m_j ≤ (β/α^2)p^2/lnln x_j of them, plus at most m+1 when p ≥ z_1(x_k).
Hence u_p ≤ 1/p^2 + 3β/α^2 ≤ 1/2.
**Count (as in Thm 9, steps 2-5).** Let M_0 = 2^{-t}x/8 and Π = ∏_{p≤z_2}(1−u_p) ≥ e^{-2κ} = x^{-O(β/α)/lnln x} = x^{-o(1)}.
- Brun at p ≤ z_2: K = ⌈e^3κ⌉+2 (so the Bonferroni tail (eκ/K)^K ≤ e^{-2K} ≤ e^{-4}e^{-2e^3κ} ≤ Π/8). Tuple moduli d_J ≤ z_2^K ≤ x^{3e^3(6β/α)+o(1)} ≤ x^{0.01} once β ≤ 10^{-6} (3e^3·6/0.04 ≈ 9040).
  The main terms are multiplicative: M(d_J, b_J) = M_0 ∏_{p∈J} g_p(b_p), with a pointwise Bonferroni bound for the nonnegative weights.
- Relative union at z_2 < p ≤ z_3 (moduli p d_J ≤ x^{θ+δ+0.01} < D = x^{1/20}): removes ≤ 2ΠM_0(m+1)Σ_{p>z_2}2/p^2 + errors ≤ ΠM_0/8 + errors.
- Trivial at z_3 < p ≤ √(2x): removes ≤ (m+1)Σ_p (x/(2p^2) + 1) ≤ x^{1−θ−δ+o(1)} + x^{1/2+o(1)}.
- All error terms are distinct pairs (d,l) with d ≤ D. (p is the largest prime of d, so the splitting is unique.) So they total ≤ Σ_{d≤D,l}|E(d,l)|.
So R_w := Σ{w(n) : n ∈ I avoids all B_p} ≥ ΠM_0/2 − Σ_{d≤D,l}|E(d,l)| − x^{1−θ−δ+o(1)}, with ΠM_0 = x^{1−θ−o(1)}.
**Good event.** Let G_k = {Σ_{d≤D(x_k),l}|E| ≤ 2^{-t}x_k^{0.95}}. Since 3^{t/2} = x^{(α ln3)/2} = x^{0.022}, Lemma RS and Markov give
P(G_k^c) ≤ x_k^{-0.02}. This is summable over the doubly exponential x_k, so for x_1 large P(∩G_k) > 0.
G_k is a statement about ε alone and holds uniformly in the classes l. So the dependence of A_prev on ε (the row-61 gap) is irrelevant.
On ∩G_k every step of every stage has R_w ≥ x_k^{1−θ−o(1)} > 0, so the greedy reaches m_k elements at every stage.
**Growth.** For x ∈ [x_{k}, x_{k+1}): A(x) ≥ m_k ≥ β(ln x_k)^2 lnln x_k ≥ (β/4 − o(1))(ln x)^2 lnln x. ∎
**Remarks.**
- The old sketch's "small primes automatic" claim was wrong for elements of stages j < k−1, which are not in H_p for p ∈ [z_1(x_j), z_1(x_{k-1})).
  The uniform choice B_p = {0} ∪ −A_prev, with realized densities (1+ε_p(b))/p^2, handles all primes at once: an element costs exactly where it is not
  in the half.
- Konyagin's θ5 bookkeeping is no longer needed. The level x^{1/20} is crude but enough, because Brun's moduli are x^{O(β/α)} and the union range is x^{θ+δ}.
- The "1/2 per half-prime" loss is the whole cost: 2^{-t} = x^{-θ}. More half-primes means a smaller θ budget, so t ≍ ln x, which forces z_1 ≍ ln x lnln x and
  m ≍ z_1 ln z_1 · ln x/lnln x ≍ (ln x)^2 lnln x. The remaining gap to the heuristic (ln x lnln x)^2 is Brun's level.
- **Corollary 9' (endpoint-dependent extension lemma) [PROOF, from the Thm 9 proof].** Let F be any finite set with all pairwise sums
  (incl. doubles) squarefree, F ⊆ 1 + 4Z, |F| = k, M = max F. Then there is a legal t (F ∪ {t} still valid) with
  M < t ≤ M + max(e^{C√k}, √M·e^{C√k/ln k}).
  (Steps 1-5 only use that F mod p^2 is antipodal-free. The √M comes from the "+1" terms of the huge primes.)
  Iterating from any seed: a_j ≤ (√M + j·e^{C√j})^2. So every valid seed extends to an infinite valid sequence with a_j ≤ M·exp(O(√j)).
  The √M dependence cannot be removed: Svyable's README reports a Lean-certified "singleton trap"
  (no gap bound depending on k alone). This corollary is exactly the corrected form of that repo's "Finite Extension Lemma" target.
