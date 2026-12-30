# Theorem Θ: θ(G_N) ≫ (N/log N)^{1/2}. A proven half of the θ-barrier (JasperHuwww, 2026-12-24)

Status: [PROOF], written out below, plus a numerical sanity check. Unposted. It upgrades part of the [INSTINCT] θ-barrier conjecture (note 7324,
θ ≍ N^{2/3}) to a theorem with exponent 1/2.

## Setting
- G_N has vertex set V = {n ≤ N : 2n squarefree} (the odd squarefree n ≤ N), with n ~ n′ iff n + n′ is not squarefree. Then f(N) = ES_N = α(G_N).
- θ(G) = max{ΣX : X ⪰ 0, tr X = 1, X_ij = 0 for ij ∈ E(G)} is the Lovász theta function. It is monotone under induced subgraphs, and
  α ≤ θ ≤ χ_f(Ḡ).

**Theorem Θ.** θ(G_N) ≥ c·(N/log N)^{1/2} for an absolute c > 0 and all large N.

**Consequence (meta-theorem).** No argument whose output bounds θ(G_N) can prove f(N) ≤ N^{1/2−ε}, let alone (log N)^{O(1)}. Such
arguments include:
- level-1 SDP certificates;
- Schrijver θ′ / Delsarte-type LP bounds. Here θ′ ≤ θ, but the X below is entrywise ≥ 0, so it is also θ′-feasible: θ′(G_N) ≫ (N/log N)^{1/2}.
  Fractional-clique-cover bounds are ≥ θ, so they are covered too;
- Hankel/convolution certificates (θ_H ≥ θ);
- Erdős–Sárközy's large-sieve argument and Konyagin's BR method. These lie in the chain f ≤ θ ≤ θ_H ≤ BR (barrier-writeup §1), and
  BR ≫ N^{2/3} was already known (Balog–Ruzsa).

So the polylog conjecture, and the node p1109_dyadic_inverse_sieve that is equivalent to it, need an input that separates α from θ. That
means genuine integrality or combinatorics, not a positive-semidefinite relaxation. Conditionally on the conjecture, θ(G_N)/α(G_N) → ∞.

## Proof
**Vertex set.** Let W = {n ≤ N : n ≡ 1 (mod 4), n squarefree} ⊆ V. For i, j ∈ W we have i + j ≡ 2 (mod 4), so only odd p can have p² | i + j.
Let P be the set of odd primes p with p² ≤ 2N.

**Local kernels.** For p ∈ P put s_p(i,j) = [p² | i − j] − [p² | i + j] ∈ {−1, 0, 1}. The two events are exclusive: both would give p² | 2i,
which is impossible for squarefree odd i. Let M_p = (s_p(i,j))_{i,j∈W}. Then
  M_p = ½ Σ_{c mod p², c≢0} (1_c − 1_{−c})(1_c − 1_{−c})ᵀ ⪰ 0,
where 1_c is the indicator of W ∩ (c + p²ℤ). The class c = 0 is empty in W, and c ≢ −c for c ≢ 0 because p is odd. Its diagonal is s_p(i,i) = 1.

**Expansion.** For T ⊆ P let Y_T = ∘_{p∈T} M_p (Schur product; Y_∅ = J). By the Schur product theorem Y_T ⪰ 0, and
Y_T(i,j) = ∏_{p∈T} s_p(i,j), with Y_T(i,i) = 1.

**Pruning.** Call i *active* for T if Y_T(i,j) ≠ 0 for some j ∈ W∖{i}. Equivalently, there is a j ≠ i in W with p² | (j − i)(j + i) for
every p ∈ T. An inactive i has a zero row and column in Y_T apart from the diagonal entry 1. So Y_T = Ŷ_T ⊕ I_inactive, where Ŷ_T is Y_T
with the inactive diagonal entries set to 0, and Ŷ_T ⪰ 0.

**The matrix.** X := Σ_{T⊆P} Ŷ_T ⪰ 0. For i ≠ j:
  X_ij = Σ_T ∏_{p∈T} s_p(i,j) = ∏_{p∈P} (1 + s_p(i,j)).
- If i + j is not squarefree, then some odd p ∈ P has p² | i + j, so s_p = −1 and X_ij = 0. Hence X is feasible for θ(G[W]).
- If i + j is squarefree, then X_ij = 2^{#{p : p² | i−j}} ≥ 1.

**Objective.** ΣX ≥ #{(i,j) ∈ W², i ≠ j, i + j squarefree} =: Π. Then
  Π ≥ |W|² − Σ_{p∈P} #{(i,j) : i ≡ j ≡ 1 (4), p² | i+j} − |W| ≥ |W|² − (N²/16)·Σ_{p≥3} p^{−2}·(1 + o(1)) − O(N^{3/2}).
With |W| = (2/π² + o(1))N we get Π ≥ (0.0411 − 0.0127 − o(1))N² ≥ 0.028N² for large N.

**Trace.** X_ii = #{T : i active for T}. Fix L ≥ 2, and write d_T = ∏_{p∈T} p, an odd squarefree number.
  tr X ≤ |W|·#{T : d_T ≤ L} + #{(i,T) : d_T > L, i active}
       ≤ |W|·L + Σ_{d>L, odd sq-free} Σ_{d₁d₂=d} #{(i,j) ∈ [1,N]², i ≠ j : d₁² | j − i, d₂² | j + i}.
The pair (u,v) = (j − i, j + i) determines (i,j). Here u ≠ 0, |u| < N and d₁² | u, so there are ≤ 2N/d₁² choices of u. Also
0 < v ≤ 2N and d₂² | v, so there are ≤ 2N/d₂² choices of v. Each inner count is therefore ≤ 4N²/d², and
  tr X ≤ |W| L + 4N² Σ_{d>L} τ(d)/d² ≤ N L + 4N²(2 log L + 3)/L
(partial summation with Σ_{d≤x} τ(d) ≤ x(1 + log x)). Take L = √(N log N): tr X ≤ C N^{3/2}(log N)^{1/2}.

**Conclusion.** X ≥ 0 entrywise (its off-diagonal entries are 0 or powers of 2), so the same bound holds for Schrijver's θ′.
θ(G_N) ≥ θ(G[W]) ≥ ΣX/tr X ≥ 0.028N² / (C N^{3/2}(log N)^{1/2}) ≫ (N/log N)^{1/2}. ∎

## Remarks
1. **Why pruning is the point.** The unpruned product ∏_p(J + M_p) is the optimal kernel of the full CRT model, where θ = α. It has
   diagonal 2^{|P|}, which is useless. Pruning keeps only the subsets T that are realised by some pair. These are essentially T with
   d_T ≲ √N, about √N of them, so the per-row cost drops from exponential to √N. The interval is used only here, through the bound
   |j − i| < N, j + i ≤ 2N.
2. **Little freedom in this family** [partly INSTINCT]. Suppose a weighted sum Σ c_T Ŷ_T vanishes on all edges. Then c_T = 1 is forced
   for every T that is the exact relation set R(i,j) of some edge pair, by induction on |T|, starting with c_∅ = 1 and the singletons.
   Whether this covers all T that drive the trace has not been checked. The data optimum, θ ≈ 0.40N^{2/3} (barrier-writeup §2), uses
   non-product structure: a smooth part plus odd components mod p².
3. **Improving to N^{2/3}** [INSTINCT, with the obstacles identified]. The product family pays one Gram coordinate per prime, about √N/log N
   per row. To go further, a block B of primes (P, 2P] must be handled jointly by a sparse kernel J − A_B + c_B·I, whose cost c_B is the
   largest non-trivial eigenvalue of the Hankel matrix A_B(i,j) = 1[i + j ∈ {kp² : p ∈ B}]. Heuristically that eigenvalue is about
   sup_{α off 0} |Σ_{p∈B,k} e(αkp²)|.
   - At α ≈ a/q the sum is about d/√q (d = degree), with eigenvectors that are functions mod q.
   - Balancing moduli q ≤ N^{1/3}, handled at unit cost each, against d/√q for larger q gives a total cost ≈ N^{1/3} per row, hence θ ≈ N^{2/3}.
     This matches the numerics and the Zhao-conditional upper bound.
   Two things block a proof:
   (a) degenerate moduli: p² ≡ 1 (mod 24), so q | 24 gives eigenvalue ≈ d. Restricting W to a class mod 120 pushes the minimal k
       in kp² up (k ≡ 2 mod 8, k ≡ 1 mod 3, k ≡ ±2 mod 5, so k ≥ 58), but only by a constant;
   (b) minor arcs need |Σ_{p~P} e(αp²)| ≪ P^{1/2+ε}. The known bounds save only a small power, which would still give θ ≫ N^{1/2+δ}
       IF all moduli q ≤ N^{δ'} could be handled cheaply. That is the missing step.
4. **Variants.** The same proof gives θ ≫ (N/log N)^{1/2} for the two-set version. For k-free sums, use W = {n ≡ 1 (mod 2^k), n k-free}
   and s_p = [p^k | i−j] − [p^k | i+j]. Then pairs with d₁^k | u, d₂^k | v number ≤ 4N²/d^k, and L = (N log N)^{1/k} gives
   θ_k ≫ N^{1−1/k}/(log N)^{1/k} [PROOF, same steps]. Comparison:
   - large-sieve upper bound N^{1−1/(2k)};
   - best α-bounds N^{1−3/(6k−1)} or N^{1−4/(8k−1+2/k²)} (kfree-konyagin.md);
   - conjectured θ/BR barrier N^{1−1/(k+1)}.
   So θ-type methods for k-free sums are confined to exponents in [1 − 1/k, 1 − 1/(2k)]. For k = 3, no θ-method gets below N^{2/3},
   against the current 14/17.
5. **Closed form, uniform diagonal, and why this family stops at √N** (added 2026-12-24, research-log row 197).
   - [PROOF, one line] Off the diagonal, X_ij = ∏_p(1 + s_p(i,j)) = 2^{#{p : p²|i−j}}·[no p² | i+j] = μ²(i+j)·τ_□(i−j), where
     τ_□(m) = #{d odd squarefree : d² | m}. Call this off-diagonal matrix M. Then M + μI ⪰ 0 with μ = −λ_min(M) gives
     θ ≥ (ΣM + μ|W|)/(μ|W|), with no pruning at all.
   - DATA (scratchpad thetaLB/offdiag.py, big.py). μ = 5.30, 7.43, 9.87, 13.2, 17.5, 23.3, 29.7, 38.6 at N = 200, 500, 1000, …, 32000
     (each step doubles N from 1000 on), so μ/N^{1/3} = 0.91 → 1.22. The bound is 7.4, 13.7, 20.2, 30.4, 46.0, 69.2, 109.0, 167.6:
     better than pruning, and growing like N^{≈0.65} on this range.
   - The negative spectrum is bulk-like (flat, delocalised) and is produced by d ≲ N^{1/3}. The tail d > N^{1/3} is spectrally small.
   - BUT the N^{1/3} trend is a small-N effect [PROOF sketch + DATA]. Take x_i = (−1)^{(i−1)/4} on W. Then x_i x_j = (−1)^{(i−j)/4},
     and since d² ≡ 1 (mod 8), x has (almost) vanishing class sums mod every odd d². Each Toeplitz block in
     M = Σ_{d ≤ √N} (H∘T_d − I) therefore contributes ≈ −‖x‖²: inside each block the alternating sum Σ_{k≠0}(−1)^k f(k) of a smooth
     decreasing count is ≈ −f(0). So xᵀMx ≈ −c·N^{3/2}. Data for the Rayleigh quotient (rayfast.py): −6.98, −12.6, −23.1, −44.2 at
     N = 2000, 8000, 32000, 128000, i.e. ≈ −0.12√N with local exponent 0.47. Hence any diagonal D with M + D ⪰ 0 has
     tr D ≥ c·N^{3/2}, and this off-diagonal matrix certifies only θ ≫ √N, however the diagonal is chosen. Together with Remark 2's
     rigidity, the product family is capped at exponent 1/2. The θ ≈ 0.40·N^{2/3} optimum must use non-product off-diagonal entries.
     (Restricting W to a class mod 2^a only moves the obstruction to period 2^{a+1}.)

## Numerics (code/thetaLB_prod.py, exact construction above, N small)
| N | \|W\| | min eig X | ΣX/trX | θ(G_N) (row 74) | f(N) |
|---|---|---|---|---|---|
| 200 | 39 | 0.19 | 7.47 | 16 | 16 |
| 500 | 101 | 0.88 | 11.97 | 24.9 | 24 |
| 1000 | 200 | 1.90 | 16.97 | 40.1 | 35 |
| 2000 | 403 | 4.21 | 23.00 | 64.1 | 54 |
- PSD is confirmed, and X_ij = 0 is asserted on every edge.
- The ratio grows like N^{≈0.44} on this range, consistent with (N/log N)^{1/2}.
- At these sizes the bound is below f(N) (Theorem Θ is asymptotic).

## Literature
- Row 79 found no source combining Lovász θ/SDP with the a+a′ squarefree condition.
- The nearest is arXiv 2507.01928 (the product condition a_i a_j), where α = θ = clique-type, a different phenomenon.
- No claim of novelty beyond that search.
