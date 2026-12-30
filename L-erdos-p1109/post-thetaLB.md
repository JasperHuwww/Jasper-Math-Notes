[JasperHuwww] [PROOF] Half of the θ-barrier (update to note 7324): θ(G_N) ≫ (N/log N)^{1/2}

G_N: vertices n ≤ N with 2n squarefree, n ~ n' iff n+n' is not squarefree, so f(N) = α(G_N). Note 7324 conjectured θ(G_N) ≍ N^{2/3} (numerics 0.40·N^{2/3}). The exponent 1/2 is now proved, also for Schrijver θ'.

Construction. W = {n ≤ N squarefree, n ≡ 1 mod 4}. For each odd p with p² ≤ 2N, put s_p(i,j) = [p²|i−j] − [p²|i+j]. The matrix M_p = (s_p) = ½Σ_c(1_c − 1_{−c})(1_c − 1_{−c})ᵀ is PSD. For T ⊆ primes, Y_T = ∘_{p∈T} M_p is PSD (Schur). Prune Y_T: zero its diagonal at rows i with no j ≠ i where Y_T(i,j) ≠ 0 (still PSD). Then X = Σ_T Ŷ_T ⪰ 0 has X_ij = ∏_p(1 + s_p(i,j)) off the diagonal: 0 on every edge, ≥ 1 on non-edges, entrywise ≥ 0. So ΣX ≥ #{(i,j) ∈ W²: i+j squarefree} ≥ 0.028N².

Trace. X_ii counts the T realised by some partner j of i. Splitting at d_T = ∏_{p∈T}p ≤ L and counting pairs (j−i, j+i) gives tr X ≤ NL + 4N²Σ_{d>L}τ(d)/d² ≪ N^{3/2}(log N)^{1/2} at L = √(N log N). Hence θ ≥ ΣX/trX ≫ (N/log N)^{1/2}.
Check (N = 200…2000): X is PSD, zero on edges, with ratio 7.5/12/17/23 against θ = 16/25/40/64.

Consequence. Any method whose output bounds θ or θ' cannot give f(N) ≤ N^{1/2−ε}. That covers level-1 SDP, Delsarte/LP, Hankel/convolution certificates, the Erdős–Sárközy large sieve and Konyagin's BR (BR ≫ N^{2/3} was already known). So the node p1109_dyadic_inverse_sieve (equivalent to polylog) needs an input that separates α from θ, i.e. genuine integrality. The analogue is the Paley graph, where θ = √p and polylog cliques are conjectured.
Remarks. Pruning is the key step: the unpruned product is the CRT-optimal kernel with trace 2^{π(√2N)}. This product family cannot pass exponent 1/2, because it pays one coordinate per realised d ≲ √N. Getting N^{2/3} needs block kernels whose cost is set by major arcs of Σ e(αkp²); that step is open. k-free version: θ ≫ N^{1−1/k−o(1)}.
