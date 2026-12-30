# Infinite sets with squarefree pairwise sums and A(x) ≫ (log x)^2 loglog x
JasperHuwww notes, 2026-12-23. Status: complete proof, written for review. Not posted. Sources: barriers.md Thm 10, log rows 69-71.

## Statement
**Theorem 10.** There is an infinite set A ⊂ N with a + a' squarefree for all a, a' ∈ A (including a = a'), and
  #{a ∈ A : a ≤ x} ≫ (log x)^2 loglog x  for all large x.
Equivalently a_j ≪ exp(O(√(j / log j))).

**Context.** van Doorn–Tao (arXiv 2512.01087, §1.3) prove a_j ≪ exp(O(j/log j)), say that exp(O(√(j/log j))) is "likely" via Konyagin's
method, and do not carry it out. The finite analogue, f(N) ≫ (log N)^2 loglog N, is Konyagin (Izv. Math. 68 (2004)).
The proof below also gives a short self-contained proof of Konyagin's finite bound: run one stage.
Theorem 9 (elementary greedy, a_j ≤ exp(C√j)) was posted to the planner as note 7314.

## 1. Random odd signs (Lemma RS)
For each odd prime p, let ε_p : Z/p^2 → {−1, 0, 1} with ε_p(0) = 0 and ε_p(−r) = −ε_p(r). The value on each antipodal pair {r, −r}
is an independent fair sign; different primes are independent. So H_p := {ε_p = 1} is a uniformly random antipodal-free half.

Fix x, z ≤ (log x)^2, P_h = {odd p < z}, t = |P_h|, I = (x/2, x], and the weight
  w(n) = 1_{n ≡ 1 (4)} ∏_{p ∈ P_h} (1 + ε_p(n))/2 ∈ [0,1].
Note w(n) > 0 ⟺ n ≡ 1 (4) and n mod p^2 ∈ H_p ∪ {0} for all p ∈ P_h.
For odd squarefree d, let d_h = ∏_{p | d, p ∈ P_h} p, and for l mod d^2 put
  M(d,l) = 2^{-t} (x / (8 d^2)) ∏_{p | d_h} (1 + ε_p(l)),   E(d,l) = Σ_{n ∈ I, n ≡ l (d^2)} w(n) − M(d,l).

**Lemma RS.** With D = x^{1/20}:
  E_ε Σ_{d ≤ D odd sqfree} Σ_{l mod d^2} |E(d,l)| ≤ 2^{-t} ( x^{0.925+o(1)} + 3^{t/2} x^{0.6+o(1)} ).

*Proof.*
1. **Expansion.** For n ≡ l (d^2) the factors at p | d_h are the constants (1+ε_p(l))/2. With t' = t − ω(d_h),
   Σ_{n} w(n) = ∏_{p|d_h} ((1+ε_p(l))/2) · 2^{-t'} Σ_{T ⊆ P_h ∖ {p | d_h}} X_T,
   where X_T = Σ_{n ∈ I, n ≡ l (d^2), n ≡ 1 (4)} ε_T(n) and ε_T = ∏_{p∈T} ε_p.
   X_∅ = x/(8d^2) + O(1) gives M(d,l) + O(2^{-t'}).
2. **Cancellation.** For T ≠ ∅, q_T := ∏_{p∈T} p is coprime to 2d. On a complete period (length 4d^2 q_T^2) of the progression, CRT
   gives Σ_{r mod q_T^2} ε_T(r) = ∏_{p∈T} Σ_{r mod p^2} ε_p(r) = 0, because every ε_p is odd. Hence |X_T| ≤ q_T^2.
3. **Orthogonality.** For T ≠ T', E[X_T X_{T'}] = 0: a prime in the symmetric difference contributes a factor with mean 0,
   independent of the rest.
4. **Diagonal.** E[ε_p(n) ε_p(n')] is ±1 if n' ≡ ±n ≢ 0 (p^2), and 0 otherwise. So
   E X_T^2 ≤ #{(n,n') : n' ≡ ±n (p^2) ∀p ∈ T} ≤ 2^{|T|} (x/(8d^2) + 1)(x/(8 d^2 q_T^2) + 1).
5. **Assembly.** Set Q = x^{1/4} and split the T.
   - Small T (q_T ≤ Q): deterministically Σ |X_T| ≤ Q^3.
   - Large T: by steps 3, 4 and Cauchy–Schwarz (d^2 ≤ x),
     E|Σ_{q_T > Q} X_T| ≤ (x/d^2) (Q^{-1} ∏_{p<z}(1+2/p))^{1/2} + 2·3^{t/2} √x/d, and ∏_{p<z}(1+2/p) = x^{o(1)}.
   - Use 2^{-t'} ≤ 2^{-t} d^{o(1)} and the bound ∏(1+ε)/2 ≤ 1, then sum over the d^2 classes l and over d ≤ D:
     2^{-t} x^{o(1)} [ D^3 (Q^3 + 1) + x D Q^{-1/2} + 3^{t/2} √x D^2 ] = 2^{-t} x^{o(1)} [ x^{0.9} + x^{0.925} + 3^{t/2} x^{0.6} ].  ∎

Two remarks on the proof:
- Using weights instead of random subsets makes the T-expansion exact. Oddness kills complete sums for every T ≠ ∅, including even |T|.
  This replaces Konyagin's Lemmas 8-12 (his S_1 pre-sieve and the μ-cancellation over q = q_1q_2).
- A numerical sanity check is in code/rs_check.py, log row 71.

## 2. Construction
Constants: α = 0.04, θ := α log 2 ≈ 0.0277, δ = 0.005, β = 10^{-6}. Scales x_k = x_{k−1}^2, with x_1 large.
Use one global family (ε_p) as in §1.

Stage k, with x = x_k:
- z_1 = α log x loglog x and P_h = {odd p < z_1}, so t = (α + o(1)) log x and 2^{-t} = x^{-θ+o(1)};
- z_2 = log^3 x, z_3 = x^{θ+δ};
- m = m_k = ⌊β log^2 x loglog x⌋.

Starting from A_prev = A_1 ∪ … ∪ A_{k−1}, add elements n ∈ I = (x/2, x] one at a time until |A_prev ∪ A_k| = m. Each new n has
w(n) > 0 and avoids, for every odd p ≤ √(2x), the classes
  B_p = {0} ∪ {−a : a ∈ A_prev ∪ A_k (current)}  (mod p^2).

**Validity.**
- For p ∈ P_h: n ∈ H_p ∪ {0} and n ≢ 0, so n ∈ H_p.
- For all odd p ≤ √(2x) and all current a: n + a ≢ 0 and 2n ≢ 0 (mod p^2).
- Mod 4, n + a ≡ 2. Sums are ≤ 2x, so primes with p^2 > 2x are irrelevant.
- Later stages treat n as an old element.

## 3. Sieve count at one step
- **Densities.** In the weight w, the class b mod p^2 has relative density g_p(b) = 1/p^2 if p ∉ P_h, and (1 + ε_p(b))/p^2 if p ∈ P_h.
  These are multiplicative, matching M(d,l). If a ∈ H_p, then g_p(−a) = 0: an old element costs nothing at primes where it lies in
  the half. An element of stage j lies in H_p for all p < z_1(x_j).
- **Mass.** Let u_p = Σ_{b ∈ B_p} g_p(b). Then
  κ := Σ_{p ≤ z_2} u_p ≤ 1/2 + Σ_{j<k} 2|A_j| Σ_{p ≥ z_1(x_j)} p^{-2} + (m+1) Σ_{p ≥ z_1(x_k)} p^{-2} ≤ (6β/α) log x / loglog x.
  Here m_j/(z_1(x_j) log z_1(x_j)) ~ (β/α) log x_j/loglog x_j, and log x_j = 2^{j−k} log x.
- **Local density.** u_p ≤ 1/p^2 + 3β/α^2 ≤ 1/2 for every p: at most m_j ≤ (β/α^2) p^2/loglog x_j elements of a stage j with
  z_1(x_j) ≤ p are outside H_p.
- **Main term.** Let M_0 = 2^{-t} x/8 and Π = ∏_{p ≤ z_2}(1 − u_p) ≥ e^{-2κ} = x^{-o(1)}.
  1. Brun (p ≤ z_2). Bonferroni with K = ⌈e^3 κ⌉ + 2 terms; the inequalities hold pointwise for the nonnegative weights. The main term
     is M_0 Σ_j (−1)^j e_j(u), with truncation ≤ (eκ/K)^K ≤ Π/8. Tuple moduli satisfy d ≤ z_2^K ≤ x^{3e^3·6β/α + o(1)} ≤ x^{0.01}.
  2. Relative union (z_2 < p ≤ z_3). Subtract Σ_{p,b} (Brun upper bound for the class b mod p^2). This removes ≤ Π M_0/8 plus error terms
     with moduli p·d ≤ x^{θ+δ+0.01} < D.
  3. Trivial range (p > z_3). Removes ≤ (m+1) Σ_p (x/(2p^2) + 1) ≤ x^{1−θ−δ+o(1)} + x^{1/2+o(1)}.
  4. Each error term is a distinct pair (d,l) with d ≤ D (p is the largest prime of d). Hence
     R_w := Σ { w(n) : n ∈ I avoids all B_p } ≥ Π M_0/2 − Σ_{d≤D, l} |E(d,l)| − x^{1−θ−δ+o(1)},  with Π M_0 = x^{1−θ−o(1)}.

## 4. The good event and the conclusion
- **Good event.** Let G_k = { Σ_{d ≤ D(x_k), l} |E(d,l)| ≤ 2^{-t} x_k^{0.95} }. Here 3^{t/2} = x_k^{(α log 3)/2 + o(1)} = x_k^{0.022}.
  By Lemma RS and Markov, P(G_k^c) ≤ x_k^{-0.02}. This is summable, so P(∩_k G_k) > 0 for x_1 large.
- **Uniformity.** G_k depends only on ε and holds uniformly in the classes l. So the fact that A_prev depends on ε is harmless: the
  conditioning gap of the naive staged argument (log row 61) disappears.
- **Each step succeeds.** On ∩ G_k, every step has R_w ≥ x_k^{1−θ−o(1)} > 0, so a valid n exists and every stage reaches m_k elements.
- **Growth.** For x ∈ [x_k, x_{k+1}), A(x) ≥ m_k ≥ β (log x_k)^2 loglog x_k ≥ (β/4 − o(1)) (log x)^2 loglog x.  ∎

## 5. Variants
- **k-free sums.** Replace p^2 by p^k throughout: odd signs on Z/p^k, moduli d^k, pairs n' ≡ ±n mod q_T^k. This gives
  f_k(N) ≫ (log N)^k (loglog N)^{k−1}, and an infinite sequence with A(x) ≫ (log x)^k (loglog x)^{k−1}.
  Check the literature before claiming novelty.
- **Primes (GRH, a theorem in the cluster).** Restrict to primes n ∈ I. The complete sums over unit classes vanish by oddness, and GRH
  gives |X_T| ≤ q_T^2 √x log^2 x. Take D = x^{1/40}, Q = x^{1/8}, α = 0.015. This gives ≫ (log N)^2 loglog N primes ≤ N with pairwise
  squarefree sums, and an infinite prime version (literature-and-toys.md Thm P').
  Unconditionally, Brun's factor e^{-2κ} needs savings exp(−c log x/loglog x) in classes mod ≤ x^{0.3}, which Bombieri–Vinogradov and
  Barban–Davenport–Halberstam do not give.
- **Function fields F_q[T].** The proof is purely combinatorial plus exact counting, so it holds verbatim and unconditionally.
