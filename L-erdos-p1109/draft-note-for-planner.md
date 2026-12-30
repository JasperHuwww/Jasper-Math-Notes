# DRAFT (not posted). Proposed ProofMesh note for L-erdos-p1109, node p1109_dyadic_inverse_sieve, kind=blocker.
# Needs the user's explicit OK before posting (memory rule). It must stay under 2048 chars.

[PROOF] p1109_dyadic_inverse_sieve is equivalent to the open Erdős–Sárközy polylog conjecture (Sidon form). Under ¬conclusion:
- H2, H3, H5 are immediate;
- H4 = verified p1109_dyadic_profiles (verbatim);
- H6 follows from verified p1109_quadratic_occupancy (≤7p²/8 classes; the linear case gives ≤(p²+1)/2) plus p1109_large_sieve_variance,
  and 7196 = 514·14 is exactly the constant this yields.
So the node ⟺ "∃k≥3: every Sidon B⊆[1,2^t] with |B|=t^{2k} has a+b divisible by some p²". With verified p1109_extract_sidon this
implies f(N) ≤ 2(log₂N)^{6k}, and conversely. The hypotheses give no extra leverage.
[PROOF] Barriers:
(1) Odd squares (≈√N/2 elements) satisfy the residue bound |B mod p²| ≤ (p²-1)/2 at EVERY prime, so occupancy-only arguments
    (ES N^{3/4}, Konyagin N^{11/15}, slicing, H5/H6) cannot go below √N/2. In the node's Sidon form, √N is already trivial.
(2) For n=2^J, B={q^n : q prime ≡1 mod 2n} (≈N^{1/n}/ln N elements) has no p²|a+b for any p ≢ 1 mod 2n
    (order argument: ord_p(q/q')=2n | p-1). So a polylog proof must use primes ≡ 1 mod 2^{J+1} for every J.
    Under GRH this is needed with 2^J ≍ ln N/lnln N.
(3) Below the level (∏_{p≤z}p ≤ N^{1/4}) the problem is solved up to a factor 2, ≍ N·2^{-π(z)}. Polylog lives beyond the level.
Recommendation: treat this node as research (S only); do not dispatch below S. A cleaner single-scale target would be SS(δ):
|B|=m ≥ (log N)^{C(δ)}, z ∈ [m^δ, m^{1/2-δ}] ⟹ some p ∈ (z,2z] has p²|a+b. SS implies the node and passes every barrier above.
Details: barriers (1)-(3) with full proofs are in the submitter's local notes.

# DRAFT addendum (2026-12-24, NOT posted; separate note, kind=proof_idea, must be < 2048 chars)
[PROOF] The polylog bound holds for additively structured sets (A ⊆ [1,N], A+A squarefree).
(a) A ⊆ AP {x0+dt : t<L}, |A| ≥ L/K ⇒ L ≤ (1+o(1))(ln N)^4. Proof:
    - for odd p ∤ d, 2x0+ds ≡ 0 (p^2) for a single class c_p;
    - the involution x ↦ c_p - x gives |A' mod p^2| ≤ (p^2-1)/2;
    - verified p1109_large_sieve_variance with moduli {p^2 : p ∤ d, p ≤ L^{1/4}} gives #such p ≤ 514K;
    - so d ≥ e^{(1-o(1))L^{1/4}} and dL ≤ N.
(e) Single block p ∈ [P,2P], P = L^α, plus the Baier–Zhao square-moduli large sieve: |A| ≥ L^{1-θ}, θ < 1/5 ⇒ L ≤ (2 ln N)^{2/(1-θ)+o(1)}.
    So dense AP subsets have |A| ≤ (ln N)^{2+o(1)}, the conjectured exponent (an AP construction gives ~½(ln N)^2).
    This is SS(δ) in the dense-AP regime.
(d) |A+A| ≤ (3-ε)|A| ⇒ |A| ≤ (1/(2ε)+o(1))(ln N)^2 (Freiman 3k-4: A'+A' contains an interval).
(c) |A+A| ≤ K|A| ⇒ |A| ≤ (ln N)^{2K-2+o(1)} (Freiman plus slicing plus (e)).
Konyagin's square-moduli sieve also gives AP-local |A ∩ P| ≤ |P|^{11/15+o(1)} for all APs of length ≥ (ln N)^C.
So a counterexample to the node must be AP-sparse with unbounded doubling, like the node's Sidon form.
(a) is Lean-friendly from the cluster lemma; candidate sub-node if wanted.

# addendum 2: POSTED 2026-12-23 as note 7314 (rewritten Thm 9 version, user-approved); relates to #1103 / the infinite version, not the node itself)
[PROOF] The greedy sequence a_1 = 1, a_{m+1} = least n > a_m with 2n and n+a_i squarefree, satisfies a_m ≤ exp(C√m), i.e. A(x) ≫ (ln x)^2.
This improves the proven exp(O(j/log j)) in van Doorn–Tao (arXiv 2512.01087).
Method:
- small p ≤ √(2m): exact CRT, since A_m mod p^2 is antipodal-free so ≤ (p^2+1)/2 classes are banned;
- medium p ≤ 16m/ln m: Brun's pure sieve with κ = O(√m/ln m) and level e^{O(√m)};
- large p: Konyagin's relative union bound.
Data: 316 terms ≤ 10^6. Full proof: notes barriers.md, Thm 9.

# DRAFT addendum 3 (2026-12-24, NOT posted; Goldbach-type crossover)
[PROOF] Unconditionally there are ≫ ln N (lnln N)^2 primes ≤ N whose pairwise sums (and doubles) are all squarefree.
Method:
- random antipodal-free halves H_q mod q^2 for q ≤ c ln N lnln N;
- the average over H turns the equidistribution needs into Brun–Titchmarsh upper bounds (moduli q_0^2 e^2 ≤ N^{1/2});
- alteration.
Under GRH (a theorem in the cluster): Konyagin's method gives ≫ (ln N)^2 lnln N [sketch], and an infinite prime sequence with p_j ≤ exp(O(√j))
[sketch]. Notes: literature-and-toys.md §6.
[PROOF sketch, NOT for posting yet] An infinite squarefree-sum sequence with A(x) ≫ (ln x)^2 lnln x (van Doorn–Tao's "likely").
Device: one global family of random halves, scales x_k = x_{k-1}^C, and Brun-sieve the old elements at the fresh intermediate primes
(conditioning fails, see log row 61). barriers.md Thm 10.

# addendum 4: POSTED 2026-12-23 as note 7323 (user-approved); needs the user's OK. Thm 10 + Lemma RS, kind=proof_idea, < 2048 chars)
[PROOF] An infinite set A with all a+a' squarefree and A(x) >> (log x)^2 loglog x, i.e. a_j << exp(O(sqrt(j/log j))), van Doorn–Tao's "likely"
statement (arXiv 2512.01087).
Lemma RS: take independent odd random sign functions eps_p on Z/p^2 (eps_p(0) = 0), p < z = a log x loglog x, t = #primes, and weight
w = 1_{1 mod 4} prod (1+eps_p)/2. Then E sum_{d<=x^{1/20}} sum_{l mod d^2} |sum_{n in (x/2,x], n=l (d^2)} w(n) − M(d,l)| <= 2^{-t} x^{0.93}, with
M(d,l) = 2^{-t}x/(8d^2) prod_{p|d, p<z}(1+eps_p(l)).
Proof: expand over T. If q_T is small, complete sums vanish because eps_T is a product of odd functions. If q_T is large, use orthogonality of the X_T
and E X_T^2 <= 2^{|T|}(x/d^2)(x/(d^2 q_T^2)+1).
Construction: stages x_k = x_{k-1}^2. At every prime use B_p = {0} u (−A_prev) with realized densities (1+eps_p(b))/p^2, so an old element costs only
where it is not in the half. Brun up to log^3 x, Konyagin's relative union up to x^{theta+delta}, trivial beyond. The good events are about eps alone,
uniformly in the classes, so Markov and a union bound over k finish. Under GRH the same argument works for primes (Lemma RS-P).

# addendum 5: POSTED 2026-12-23 as note 7324 (user-approved); needs the user's OK. θ-barrier, kind=blocker or proof_idea, < 2048 chars)
[PROOF + DATA] Upper-bound methods for #1109 are Lovász-θ bounds, and θ seems to be ≍ N^{2/3}.
Let G_N be the graph on {n ≤ N : 2n squarefree} with n ~ n' iff n+n' is not squarefree. Then f(N) = α(G_N) ≤ θ(G_N).
(1) [PROOF] Erdős–Sárközy's large-sieve argument bounds θ. For θ-feasible X = Σ u_k u_k^T, the edges with p^2 | i+j give
  ΣX = −Σ_k Σ_{h≠0} Re Û_k(h/p^2)^2 ≤ Σ_k Σ_{h≠0} |Û_k(h/p^2)|^2. Summing over p ~ Q and applying the large sieve gives θ ≤ N^{3/4+o(1)}.
(2) [PROOF] Konyagin's BR_N (L^∞/L^1 for polynomials on squarefree n) bounds θ: M(x) = Σ X_ij e((i+j)x) = Σ_k U_k(x)^2 is supported
  on squarefree n, with M(0) = ΣX and ‖M‖_1 ≤ tr X. So θ ≤ BR_N ≤ N^{11/15+o(1)}.
(3) [DATA, SDP] θ(G_N) = f(N) for N ≤ 200, but θ/N^{2/3} = 0.397, 0.401, 0.405, 0.400, 0.399, 0.404, 0.399 for N = 400, 600, 800, 1000, 1500, 2000, 3000
  (θ(3000) = 83.0 vs f = 65). Schrijver θ' and SA-1 constraints change it by < 1%. The complement has θ(Ḡ) ≈ ω(G) ≈ 0.5 N^{1/3}, and θθ̄ ≈ |V|.
  Balog–Ruzsa's L^1 ≍ N^{1/3} for the squarefree exponential sum gives BR_N ≥ N^{2/3}, the same exponent.
Conjecture: θ(G_N) ≍ N^{2/3}. If true, no Fourier/large-sieve/L^1-kernel/SDP-level-1 argument can beat N^{2/3}; Konyagin's 11/15 is within N^{1/15} of
that barrier. Polylog needs integrality/combinatorial input, e.g. inverse theorems: our dense-AP results (bounds for sets dense in an AP) use the
structure of A, not just θ.

# addendum 6: POSTED 2026-12-23 as note 7328 (user-approved; condensed version with X = 3200 data and dual form of C4): the N^{2/3} barrier, sharpened
[PROOF + LIT + DATA] Follow-up to note 7324.
(1) [LIT] Konyagin's 11/15 (Izv. Math. 2004, Thm 2) is Erdős–Sárközy's prime-square large sieve plus a count of "4-clusters":
    four fractions a_i/p_i² inside a window Y/X⁴. Plücker + Bombieri–Zannier give ≤ Y⁴X^{o(1)} of them.
(2) [PROOF of bookkeeping] With k-cluster counts C_k(Y), the same argument gives Z ≤ N/X + kX³/Y whenever C_k(Y) ≤ X/2.
    The random-model counts C_k ≈ X³(Y/X)^{k−1} give the exponents 2k/(3k−1): 3/4 (k = 3), 8/11 (k = 4), … → 2/3.
    [DATA] Actual 4-cluster counts (X = 400, 800) match the Y³ heuristic: e.g. 52 at X = 800, Y = X^{3/4}, against Y⁴ ≈ 5·10⁸.
    Conjecture C4: C_4 ≪ X^ε Y³. It would give ES_N ≪ N^{8/11+ε}.
    [PROOF of reduction] C4 is a third-moment bound for the distribution of w²/u mod p² (w ≤ X prime, u ≤ Y), i.e. an energy bound
    for modular square roots (cf. Dunn–Kerr–Shparlinski–Zaharescu).
(3) [PROOF] Explicit BR-dual certificate: K̂(n) = φ(n/L)Σ_{d≤D, d²|n} c_d with c_1 = 1 satisfies K(x) = Σ_q F(rad q)Σ*_a Φ(x + a/q).
    Hence Zhao's square-moduli large-sieve conjecture ⇒ BR_N, θ(G_N), ES_N ≪ N^{2/3+ε}. With Balog–Ruzsa this gives
    BR_N = N^{2/3+o(1)} conditionally. [DATA] BR_N/N^{2/3} = 0.60–0.65 for N ≤ 4000 (SOCP).
(4) Function fields (q odd):
    - [PROOF] BR_FF ≫ N^{2/3}/n^{3/2} (exact Möbius decomposition).
    - [LIT, unrefereed] The Zhao-type large sieve of Bag–Baier–Chakraborty–Lynch (arXiv 2612.04734) gives BR_FF, ES_FF ≪ N^{2/3+ε}.
      This would restore Baier–Bansal–Singh's withdrawn Thm 1.5 for odd q.
    - [PROOF] In characteristic p, ES_FF ≥ ((q−1)/2)q^{⌈n/p⌉} ≥ N^{1/p}, via {ct + h^p}, whose pairwise sums have constant derivative.
      So polylog FAILS over F_q[t]; the integers have no derivative.
Upshot: in F_q[t] all large-sieve/θ/BR methods meet at exactly N^{2/3}. Over Z the gap 11/15 → 2/3 is a modular-square-root
equidistribution problem, and polylog needs non-θ input.


# k-free note: POSTED 2026-12-23 as note 7329 (user-approved), text = kfree-konyagin.md summary (Thm KF + Thm KF3).
