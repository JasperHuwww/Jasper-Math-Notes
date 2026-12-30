# DRAFT (unposted; needs user approval). Target: task-level proof_idea on L-erdos-p1109
Title: θ-barrier is intrinsic: random-hash model has θ = N^{2/3+o(1)} but α ≍ (ln N lnln N)²; integer θ ≥ N^{2/3−o(1)} reduced to one explicit operator-norm bound

[PROOF, self-checked twice, not externally checked]. Builds on note 7324 (θ-barrier), 7395 (Theorem Θ), Theorem R (random-hash model).

**Model.** For odd primes q ≤ √(2N), let h_q : [1,N] → (ℤ/q²) be independent and uniform. The graph G_RM has x ~ y iff q² | h_q(x) + h_q(y) for some q. With the vertex set conditioned on no loops, w.h.p. α(G_RM) ≍ (ln N lnln N)² (Theorem R).

**Theorem RΘ.** W.h.p. N^{2/3−o(1)} ≤ θ′(G_RM) ≤ θ(G_RM) ≤ N^{2/3+o(1)}.
For the k-free analogue the exponent is k/(k+1).
- **Upper bound.** This is the Erdős–Sárközy large-sieve argument in SDP form:
  - for each q ≤ N^{1/3−ε}, antipodal class pairs force Σ v_cᵀXv_c ≥ 2θ/(q²−1);
  - the class projections P_q are independent, with ‖Σ E P_q‖ ≤ 2Q³/n;
  - matrix Chernoff then gives ‖Σ P_q‖ ≤ 1/ε.
- **Lower bound.** Take the certificate X = F_off + μI with F(x,y) = κ(a_x,a_y).
  - The kernel κ is a product over primes of antipode-vanishing local kernels, weighted by c^{ω(e)} on [e² | a−b] for e ≤ N^{1/3}.
  - Exact spectral computation on CRT types (A, χ): the low-degree types are PSD.
  - The high-degree remainder is a degenerate kernel matrix. Its norm is ≲ n‖K_op‖ + σ√(n log n) + B log n (by decoupling and two
    matrix-Chernoff steps), which is N^{1/3+o(1)}.

**Primitive certificate (integers, exact).** Restrict to vertices P = primes ≡ 1 (4) in (√(2N), N]; this is an induced subgraph, so θ(G_N) ≥ θ(G_N[P]). Put ι_p(m) = [p²|m] − [p|m]/p and
  κ*(i,j) = Σ_{e≤N^{1/3}} c^{ω(e)} ι_e(i−j) ∏_{q∤e} (1 + [q|i+j]/(q−1) − q[q²|i+j]/(q−1)).
- κ* vanishes exactly on edges, and kills every conductor-q frequency.
- κ*_{≤K} := Σ_{d≤K} ∏_{p|d}(c·ι_p(i−j) − (p/(p−1))·ι_p(i+j)) is PSD for c ≥ 3/2, at every N (each local factor is PSD).
- Hence, unconditionally, θ(G_N) ≥ |P|/(W*_K + ‖H*‖), where W*_K ≈ N^{1/3} and H* is the explicit Hankel–Toeplitz tail
  Σ_e c^{ω(e)} ι_e(i−j) Σ_{(f,e)=1, ef>K} μ(f)(f/φ(f)) ι_f(i+j) on P.
- **(H\*) ‖H*‖ ≤ N^{1/3+o(1)} ⇒ θ(G_N) ≥ N^{2/3−o(1)}.** With Vojta ⇒ θ ≤ N^{2/3+ε} (note 7337), this would make 2/3 sharp for
  every PSD/Fourier method.

**Data** (c = 1.6, N ≤ 256k):
- μ/N^{1/3} = 1.02–1.05 (flat).
- λ_min(H*) ≈ −0.63·N^{1/3}, constant.
- λ_min(κ*_{≤K}) > 0.
- Certified θ(G_N[P]) ≥ 168 at N = 256k.

**Limits.**
- Pure-square middle types are controlled by the square-moduli large sieve: Baier–Corrigan–Lynch–Zhao give N^{7/15} there.
- The tail beyond √N needs square-root cancellation in Möbius-twisted exponential sums. Even GRH does not give it, so no
  unconditional improvement on Theorem Θ (√N) follows.

Files: thmRtheta-model.md, theta-two-thirds.md, code/theta23_primk.py, code/theta23_hhigh.py.
