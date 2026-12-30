# The N^{2/3} barrier for upper bounds in Erdős #1109 (JasperHuwww, 2026-12-23)

Notation: ES_N = f(N) = max |A|, A ⊆ [1,N], all a+a' squarefree (a = a' allowed).
G_N: the graph on V = {n ≤ N : 2n squarefree}, with n ~ n' iff n+n' is not squarefree. So f(N) = α(G_N).
Log rows: 74–77, 84, 87, 90–94. Code: code/theta2.py, br.py, kdual.py, clusters.py.

## 1. Three relaxations, one chain [PROOF]

  f(N) = α(G_N) ≤ θ(G_N) ≤ θ_H(G_N) ≤ BR_{2N}.

- θ is the Lovász theta function. θ_H relaxes "X_ij = 0 on edges" to "Σ_{i+j=s} X_ij = 0 for non-squarefree s".
- BR_M = sup |P(0)|/‖P‖_1 over trigonometric polynomials P = Σ_{n ≤ M squarefree} p_n e(nx). This is Konyagin's quantity (Izv. Math. 2004,
  §1); his Prop. 1 is ES_N ≤ BR_{2N}.
- θ_H ≤ BR: for θ_H-feasible X = Σ_k u_k u_k^T put M(x) = Σ_k U_k(x)². Then M is supported on squarefree n, M(0) = ΣX_ij, and ‖M‖_1 ≤ tr X.
- Lower bound for the last term: BR_N ≫ N^{2/3}, because the squarefree exponential sum has L¹ norm ≍ N^{1/3} (Balog–Ruzsa).

Both classical upper bounds pass through this chain:
- Erdős–Sárközy's large-sieve argument bounds θ by N^{3/4+o(1)} (row 75).
- Konyagin's Theorem 1 bounds BR_N, hence θ, by N^{11/15+o(1)}.

## 2. Numerics [DATA]

| N | θ(G_N)/N^{2/3} | BR_N/N^{2/3} (class-1 sums) | f(N) |
|---|---|---|---|
| 400–3000 | 0.397–0.405 (flat) | — | 21–65 |
| 250–4000 | — | 0.604, 0.605, 0.617, 0.641, 0.650 | — |

- θ(3000) = 83.0 against f = 65.
- Schrijver θ' and SA-1 constraints move θ by less than 1%.
- The function-field analogue over F_3[T] gives θ ≈ 0.76|V|^{2/3}.
- Conjecture (θ-barrier): θ(G_N) ≍ BR_N ≍ N^{2/3} up to N^{o(1)}. If it holds, no argument that bounds θ or BR can go below N^{2/3}.
  These include Fourier/L¹-kernel/large-sieve arguments and level-1 SDP arguments.

## 3. An explicit dual certificate, and Zhao's conjecture ⇒ N^{2/3} [PROOF of the reduction]

Setup:
- Let c_d (d ≤ D squarefree) satisfy c_1 = 1, and let h(n) = Σ_{d ≤ D, d²|n} c_d.
- Let φ be smooth with φ = 1 on [0,1], and set K̂(n) = φ(n/L)h(n).
- Then K̂ = 1 on squarefree n ≤ L, so by Parseval BR_L ≤ ‖K‖_∞.

Exact identity: K(x) = Σ_q G(q) Σ_{(a,q)=1} Φ(x + a/q), where
- Φ(y) = Σ_n φ(n/L) e(ny);
- G(q) = F(rad q) for cubefree q (and 0 otherwise), with F(r) = Σ_{r|d} c_d/d²;
- by Möbius inversion the only constraint is Σ_r μ(r)F(r) = 1.

Choose F = μ(r)/(1+π(D)) on {1} ∪ {primes ≤ D}. Then

  ‖K‖_∞ ≪ (L/π(D)) · max_x #{a/p, a/p² (p ≤ D) within L^{ε−1} of x}.

Consequences:
- Zhao's square-moduli large-sieve conjecture at the critical point N ≍ Q³ implies N^{o(1)} fractions per window (test against a Fejér
  kernel). With D = L^{1/3} this gives BR_N, θ, f ≪ N^{2/3+ε}.
- The best unconditional bound at the critical point, Q^{1/2+ε}NZ (Baier–Zhao; see Baier arXiv 2605.01635), gives only N^{3/4} this way.

## 4. Konyagin's method as cluster counting; the exponents 3/4 → 11/15 → 8/11 → 2/3

Let Z = |A|, with A antipodal-free mod p² for every p ≤ X. Then

  π(X)Z² ≤ Σ_{p≤X} Σ_{a=1}^{p²−1} |S(a/p²)|²,   S(x) = Σ_{n∈A} e(nx).

Sort the fractions a/p². Call k consecutive fractions within Y/X⁴ a k-cluster, and let C_k(Y) be their number. Konyagin's (2.4)–(2.7),
with k in place of 4, gives

  π(X)Z² ≤ k(πN + X⁴/Y)Z + C_k(Y)Z².

Plug in different cluster counts:
- k = 2, 3: there are no clusters for Y < 1, so Z ≪ N^{3/4} (Erdős–Sárközy).
- k = 4 with C_4 ≤ Y⁴X^{o(1)} (Konyagin, via Plücker + Bombieri–Zannier): Z ≤ N^{11/15+o(1)}.
- k = 4 with the random-model count C_4 ≈ Y³: Y = X^{1/3}, so Z ≪ N^{8/11+ε}.
- general k with C_k ≈ X³(Y/X)^{k−1}: Z ≪ N^{2k/(3k−1)}, which tends to N^{2/3}.

Data, X = 400 and 800 (code/clusters.py): the actual 4-cluster counts follow the Y³ heuristic to within a factor 2.5 (e.g. 52 at X = 800,
Y = X^{3/4}, where Y⁴ ≈ 5·10⁸). There are none for Y ≤ X^{1/2}.

Conjecture C4: C_4(Y) ≪ X^ε(1 + Y³) for Y ≤ X^{1/2}. This would give the first improvement of Konyagin's exponent, to 8/11.

Why it is hard (row 93):
- In Konyagin's range Y ≈ X^{1/4}, even the 3-cluster count XY² exceeds Y⁴. So only a genuinely 4-point argument can work.
- The 4-point configurations are points on genus-1 curves {Σ c_i y_i² = Σ c'_i y_i² = 0} of height ≤ Y.
- What is needed is that such curves carry on average ≪ 1/H points of size ≈ X (H being the height of the curve's coefficient plane,
  roughly the size of the gaps Δ_ij). Uniform per-curve bounds give only X^{o(1)}.

## 5. Status

- Unconditional: 11/15 (Konyagin).
- Natural next target: 8/11, via C4.
- Ceiling of all θ/BR/large-sieve methods: 2/3, which Zhao's conjecture would reach.
- The truth is believed polylog (Konyagin: "one might expect ES_N = o(N^ε)"; best lower bound (ln N)² lnln N, also for infinite
  sequences, Thm 10). Closing the gap from N^{2/3} needs integrality or combinatorial structure, which none of these methods uses.

## 6. Function fields: the barrier is attained (row 96)

Over F_q[t] with q odd, let N = q^n be the size of the box of polynomials of degree < n.
- [PROOF] BR_FF(n) ≫ N^{2/3}/n^{3/2}. The proof is exact: S = (q−1) + Σ μ(d)T_d with ‖T_d‖_1 = 1; use the triangle inequality for
  deg d ≤ n/3 and Parseval for the tail.
  Numerically ‖S‖_1 ≈ 0.75 N^{1/3}.
- [PROOF | BBCL 2026, unrefereed] BR_FF(n) ≪_{q,ε} N^{2/3+ε}. This uses the dual certificate of §3, which is exact in the
  ultrametric setting, together with the Zhao-type square-moduli large sieve of Bag–Baier–Chakraborty–Lynch (arXiv 2612.04734).
- [LIT] Baier–Bansal–Singh (2018) claimed ES_FF ≤ q^{n(2/3+ε)}. Their erratum made it conditional; BBCL would make it unconditional for
  odd q.

So in F_q[t] the large sieve, θ and BR all meet at exponent 2/3, the barrier. In the integers the best exponent is 11/15 only because
Zhao's square-moduli conjecture is open there. Polylog remains out of reach of all these methods in both settings.
- [PROOF] In characteristic p, f_FF ≥ N^{1/p}: take {ct + h(t)^p}, whose pairwise sums have constant nonzero derivative (row 97).
  So over F_q[t] the truth lies between N^{1/p} and N^{2/3+ε}; the polylog conjecture is specific to Z (no derivative).


## §7 Sibling: k-free sums (2026-12-23; kfree-konyagin.md, posted as note 7329)
- **Konyagin's cluster method extends to k-free sums.**
  - Thm KF: N^{1−4/(8k−1+2/k²)}, using Heath-Brown for complete-intersection cluster curves.
  - Thm KF3: N^{1−3/(6k−1)+o(1)} for 3|k or 4|k. Cubefree gives N^{14/17}.
  - KF3 works because at k = 3 the 3-cluster curves are already genus-1 CM curves (Lang for j = 0, a descent with no class
    groups). Its ingredients were line-checked (row 109).
- **For k = 2 the analogous saving would need averaged point counts** (row 110): an average over lines in P³ of square points,
  of size 1/Y. This is the precise form of the gap between 11/15 and 8/11.
