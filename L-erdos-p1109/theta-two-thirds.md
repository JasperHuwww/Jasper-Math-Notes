# Toward θ(G_N) ≥ N^{2/3−o(1)}: an explicit non-product certificate (JasperHuwww, 2026-12-25)

Status:
- **§2 local lemma:** [PROOF].
- **§3 truncation analysis:** [PROOF in the CRT model], [SKETCH] for the error terms. Corrected after the N ≈ 10⁶ runs (sharp-cutoff penalty c^{ω(d_A)}; c ≈ 1.1 is better than 2).
- **§4:** [DATA].
- **§5 (what a proof needs):** [INSTINCT], with the hypotheses stated exactly.
- **§6 obstructions:** [PROOF in the model] + [DATA].

Not posted. Setting as in thetaLB-writeup.md:
- W = {i ≤ N : i ≡ 1 (mod 4), i squarefree}, n = |W|;
- G = G_N[W], with i ~ j iff i + j is not squarefree.

## 0. Why the earlier evidence for "θ ≍ N^{2/3}" was weak
- θ/N^{2/3} ≈ 0.40 is flat on N ≤ 3000 (row 77). But √N·(log N)^{1.2} fits the same data equally well.
- The product family (Theorem Θ) also *looked* like N^{0.65} up to N = 32000. It provably tops out at √N, with the crossover near
  N ≈ 10⁶ (thetaLB-writeup Remark 5).
- So before this note the exponent of θ was only known to lie in [1/2, 11/15]. The direction was open both ways. Note that
  θ ≤ N^{1/2+o(1)} would have given f ≤ N^{1/2+o(1)}.

## 1. The certificate family
- For any Toeplitz weight t, the matrix F_t(i,j) = μ²(i+j)·t(i−j) (i ≠ j) vanishes on every edge.
- So X = F_t + μ_t I with μ_t := −λ_min(F_t) is θ-feasible, and **θ(G) ≥ (ΣF_t + μ_t n)/(μ_t n)**.
- Take t(m) = Σ_{e ≤ K, e odd squarefree, e² | m} w_e. Then:
  - w_e ≡ 1 with K = √(2N) is Theorem Θ's off-diagonal matrix μ²(i+j)τ_□(i−j);
  - **the new choice is w_e = c^{ω(e)} (c = 1.1 best in the data; c = 2 in the first version) with cutoff K ≍ N^{1/3}.**
  It is non-product: t is not a product of local factors.

## 2. Local (CRT) eigenvalues [PROOF]
- Model: the vertex set is Ω = ∏_{p∈𝒫} Ω_p with Ω_p = ℤ/p² ∖ {0}, and the kernel is
  κ(a,b) = Σ_{(d,e)=1, d,e | ∏𝒫} μ(d)w_e·[d² | a+b]·[e² | a−b].
- Pairs (d,e) with a common prime contribute 0: p² | a+b and p² | a−b would force p² | 2a.
- [d²|a+b][e²|a−b] acts as a tensor product of local operators:
  - I_p (identity) for p | e;
  - R_p (reflection a ↦ −a) for p | d;
  - J_p (all-ones) for p ∤ de.
- On a tensor of local types τ_p ∈ {C (constant), E (even, mean 0), O (odd)}, with multiplicative w_e = c^{ω(e)}:
  λ(τ) = ∏_{τ_p = C}(p² − 2 + c) · ∏_{τ_p = E}(c − 1) · ∏_{τ_p = O}(c + 1).
- The diagonal is κ(a,a) = Σ_e w_e = ∏(1 + c).
- So **λ(τ) ≥ 0 for every τ iff c ≥ 1**:
  - c = 1 is the Θ/CRT-optimal kernel ∏(J + M_p), where the even types sit exactly at 0;
  - c > 1 gives every even type a strictly positive margin (c − 1)/(p² − 1) relative to |Ω_p|.

## 3. Effect of the cutoff e ≤ K [PROOF in the model; error terms SKETCH]
- Normalised by |Ω|, the eigenvalue of type τ with support A (the non-constant primes, signs χ_p = +1 for E and −1 for O) is
  Λ_K(A,χ) = Σ_{e ≤ K} w̃_e ∏_{p∈A, p∤e} a_p, with w̃_e = w_e/∏_{p|e}(p² − 1) and a_p = −χ_p/(p² − 1).
- Without the cutoff, Λ_∞ = ∏_{p∈A}(c − χ_p)/(p² − 1) · ∏_{p∉A}(1 + c/(p² − 1)) ≥ (c − 1)^{|A|}/φ₂(d_A).
- **Single even prime p (the critical case).**
  Λ_K({p}, E) = (p² − 1)^{−1}[c·Σ_{e′ ≤ K/p, p∤e′} w̃_{e′} − Σ_{e ≤ K, p∤e} w̃_e] ≈ (p² − 1)^{−1}[(c − 1)C(c) − c·tail(K/p)],
  where tail(x) ≍ (log x)^{c−1}/x.
  - For p ≤ (c−1)K/polylog this is positive.
  - For larger p it may be negative, but then |Λ| ≤ c·tail(K/p)/(p² − 1) ≲ (log K)^{c−1}/(pK) ≲ polylog·K^{−2},
    since p ≳ K/polylog.
  - With c − 1 ≍ 1, this gives **λ ≳ −n·polylog/K² = −N^{1/3}polylog** at K = N^{1/3}.
- **General A: CORRECTED 2026-12-25 (the first version understated this by the factor c^{ω(d_A)}).**
  - Exact formula, including the factor I had dropped for primes outside A:
    Λ_K(A,χ) = Σ_{e≤K} w̃_e ∏_{p∈A∖e} a_p ∏_{p∉A∪supp e}(1 − 1/(p²−1)).
  - **Clean form via g = μ ∗ w** (the Möbius transform of the weights on the divisor lattice). For the all-even type,
    Λ_K(A) ≈ g(d_A)/φ₂(d_A), up to the e₂-averaging over primes outside A.
  - So **local positivity ⟺ g(d) ≥ −C·φ₂(d)·N^{−2/3} for every d**: g ≥ 0 essentially for d ≲ N^{1/3}, with mild negativity
    allowed above.
  - **Sharp cutoff** (w_e = c^{ω(e)} for e ≤ K, else 0): g(d) = (c−1)^{ω(d)} for d ≤ K. For d > K whose proper divisors are all ≤ K,
    g(d) = (c−1)^{ω(d)} − c^{ω(d)} ≈ −c^{ω(d)}.
    - The all-even type at such a d therefore has λ ≈ −n·c^{ω(d)}/d². For fixed d this grows linearly in n until K passes d.
    - Asymptotically this is N^{1/3}·c^{ω_max} = N^{1/3+o(1)}, but with c = 2 the factor is 8 at d = 105 = 3·5·7.
  - **Trade-off in c = 1 + η:**
    - small-prime even-type margin ∝ η;
    - cutoff penalty ∝ (1+η)^{ω};
    - p ∈ (ηK, K] even types cost n/(ηK²).
    - Total μ ≈ N^{1/3}·(1/η + (1+η)^{ω_max} + Σw/N^{1/3}). **c close to 1 is better than c = 2.** Data: c = 1.1 is best of
      {1, 1.1, 1.25, 1.5, 2} at N ≈ 10⁶ (§4).
- **Conclusion in the model:** λ_min ≥ −N^{1/3+o(1)}, while the diagonal is Σ_{e≤K} c^{ω(e)} ≍ K(log K)^{c−1}.
  - Hence ratio ≈ N^{2/3−o(1)}.
  - The o(1) is c^{ω_max(K)}/η-type. It is invisible asymptotically but large at accessible N.

## 4. Data (code/theta23_weighted.py, theta23_pat.py, theta23_even9.py, theta23_vec.py)
Here μ = −λ_min(F_off) and ratio = the certified lower bound for θ(G[W]).

| N | n | plain cutoff (c=1, K=N^{1/3}): μ / ratio | weighted (c=2, K=N^{1/3}): μ / ratio | Θ (all e, c=1): μ / ratio |
|---|---|---|---|---|
| 2000 | 403 | 13.5 / 29.7 | 20.7 / 22.9 | 13.2 / 30.4 |
| 4000 | 809 | 17.8 / 45.0 | 28.6 / 33.6 | 17.5 / 46.0 |
| 8000 | 1620 | 23.3 / 68.9 | 37.9 / 50.9 | 23.3 / 69.2 |
| 16000 | 3242 | 28.9 / 111.3 | 50.2 / 77.5 | 29.7 / 109.0 |
| 32000 | 6481 | 40.9 / 157.3 | 66.8 / 116.6 | — |

- **Local growth exponents of μ.**
  - Weighted family: 0.47, 0.40, 0.40, 0.41. Compare 1/3 + 1/ln N ≈ 0.43 for N^{1/3} log N.
  - Plain cutoff: it jumps to 0.50 at the last step, driven by the even-mod-9 direction (§6).
- **The even-mod-9 test vector**, x = 1 on classes ±1 (mod 9), centred:
  - plain cutoff: Rayleigh quotient −7.5, −19.1, −30.0 at N = 4000, 16000, 64000 (≈ −0.1·n/K: grows like N^{2/3});
  - weighted: +83.6, +375.6, +769.7 (the predicted positive margin, ≈ n(c−1)/8).
- **Bottom eigenvector of the weighted family** (N = 16000):
  - bulk-like (six eigenvalues within 3%);
  - no mass on class functions mod q² for q ≤ 23;
  - 65% of its energy is in 2-adic functions of (v − 1)/4 mod 8.
  - That is the 2-adic analogue of the alternating-vector obstruction. It costs ≈ (1 + O(1))·Σ_e w_e, i.e. μ ≈ 2·diag in the data:
    harmless.
- The plain cutoff still beats the weighted family at these N because its diagonal is smaller. The asymptotics favour the weighted one.

### 4b. Large N (matrix-free FFT code: code/theta23_fft.py, exact match with the dense code at N = 16000)
The matvec uses, for each e, one batched FFT over the classes mod 4e² (a Hankel convolution per class): O(K·N log N) per product.

| N | n | c = 1: μ / ratio | c = 1.1: μ / ratio | c = 2: μ / ratio |
|---|---|---|---|---|
| 16000 | 3242 | 28.9 / 111.3 | 30.2 / 108.6 | 50.2 / 77.5 |
| 64000 | 12963 | 50.7 / 254.4 | 52.7 / 249.7 | 88.7 / 176.8 |
| 128000 | 25937 | 66.7 / 386.9 | 70.1 / 375.5 | 116.5 / 269.6 |
| 256000 | 51871 | 88.4 / 584.3 | 82.8 / 636.6 | 152.6 / 413.3 |
| 512000 | 103748 | 130.4 / 792.7 | 114.6 / 921.6 | 214.6 / 589.3 |
| 1024000 | 207507 | 204.3 / 1013.0 | 146.9 / 1438.8 | 316.5 / 800.9 |

(At N = 1024000, c = 1.25 gives 164.6 / 1325.0 and c = 1.5 gives 202.3 / 1134.7.)

- **c = 1 (plain cutoff) turns over as predicted.**
  - μ's local exponent is 0.56, then 0.65.
  - The even-mod-9 Rayleigh quotient reaches −194 at N ≈ 10⁶, against μ = 204. The predicted −0.1·n/K ≈ −205.
- **c = 2 shows a staircase.**
  - μ's exponent is 0.49, then 0.56, over the last two doublings.
  - The bottom eigenvector at N ≈ 10⁶ has Fourier peaks exactly at a/11025 = a/105² (β·11025 = 907.0, 5218.0, 2768.0, 4043.0).
    That is the CRT type supported on {3, 5, 7}, with d_A = 105 > K = 100.8 (§3 correction).
  - CRT model: −149. Pure type vectors in the interval: −183 to −204. Eigenvalue: −316 (mixing).
  - The type turns positive once K > 105, at N > 1.16·10⁶. This is the sharp-cutoff artifact, not an asymptotic obstruction.
- **c = 1.1 is the corrected family.**
  - μ exponent: 0.405 on 16k–128k, then 0.355 on 128k–1M, decreasing toward 1/3.
  - Certified ratio exponent: 0.596, then 0.646, increasing. N^{2/3}/log N predicts an increasing local exponent (0.57 → 0.60).
    √N·log^a predicts a decreasing one.
  - Over the whole range, ratio ∝ N^{0.62}. Fits alone cannot separate N^{2/3}/log from √N·log^{1.4}; the trend of the local
    exponent is the discriminating evidence.
  - Bottom eigenvector at N ≈ 10⁶: no class structure mod q² for q ≤ 107. Its Fourier mass sits at k-frequency 1/16 (the 2-adic
    obstruction family, cost ≈ Σw ≈ 50) mixed with class functions mod 127² (capture 0.49; 127 is the first prime past K).
    - CRT types account for only −42 (model) of −147.
    - The rest is "minor-arc noise": μ − Σw grows from ≈ 17 to ≈ 99 over 16k–1M (exponent 0.42, consistent with N^{1/3}·log).
      This is exactly the part hypothesis (H_sf) of §5 must control.
- **Row-199 kill vectors on the weighted family** (N = 128000, c = 2, Σw = 49):
  - cos(2πi/27), cos(2πi/125), cos(2πi/343), and cos(2πi/q′) for primes q′ ∈ [√N, 4√N]: all between −31 and −50, or positive;
  - even and cos vectors mod p² for p just above K: −13 to −50.
  - All are ≈ −Σw or better, against μ = 116.5.

## 5. What a rigorous proof needs [INSTINCT, hypotheses stated exactly]
Write x^T F x = Σ_{e≤K} w_e Σ_{r mod e²} ∫ X_r(θ)² S(−θ) dθ, with S(θ) = Σ_{n≤2N} μ²(n)e(nθ) and X_r the transform of x on the class
r mod e².
- **(A) Major part** (d e ≤ N^{1/3}, where S has peaks at b/d²): it reduces to §2–§3 once class-function subspaces for different
  moduli are nearly orthogonal. That is a large sieve for square moduli q² with q ≤ N^{1/3}.
  - **Zhao's conjecture (which follows from the claimed Vojta) gives exactly this**, with constant O(1) at Q = N^{1/3}.
  - The classical bound loses N^{1/3}.
- **(B) Minor part** (d > N^{1/3}/e: peaks of height < N^{1/3}): one needs Möbius randomness in squarefree Hankel operators, e.g.
  (H_sf) ‖Σ_{e≤K} w_e E_e ∘ H_{>}‖ ≪ N^{1/3+ε}, where H_> is the Hankel matrix of s_>(n) = Σ_{d²|n, d>N^{1/3}/e} μ(d).
  - The random model gives N^{1/3}√log (sparse random Hankel norm).
  - A pointwise version would be sup_{θ minor} |S(θ)| ≪ N^{1/3+ε} (with AP-restricted variants). That is consistent with
    Balog–Ruzsa's ‖S‖₁ ≍ N^{1/3}.
  - **The best known pointwise bound is (N/q + q)(log N)⁵** ([Robles–Zaharescu–Zeindler, arXiv 2609.03961](https://arxiv.org/abs/2609.03961)).
    That is √N on minor arcs, and gives nothing beyond Theorem Θ.
- **Rigorous building blocks (added after the large-N runs):**
  - **[PROOF] Block structure.** F = Σ_e w_e ⊕_{c mod 4e²} H_{e,c}, where H_{e,c} = (μ²(i+j))_{i,j ∈ W∩c}. By interlacing, its norm
    is at most that of the Hankel matrix on the full AP. Hence ‖F_minor‖ ≤ Σ_e w_e max_c ‖H^{minor}_{e,c}‖.
  - **[PROOF] Hankel ≤ symbol.** For H(k,k′) = s(k+k′) on [0,L)², |yᵀHx| = |∫S(α)X(α)Y(α)dα| ≤ sup|S|·‖x‖‖y‖. So the per-class
    hypothesis is a sup bound for squarefree exponential sums over the AP n ≡ 2c (mod 4e²).
  - **Random-model size per class:** ≈ √(N/(D e²)) = N^{1/3}/e at D = N^{1/3}. Then Σ_e w_e N^{1/3}/e ≍ N^{1/3}(log K)^{c}, so the
    triangle inequality over e is affordable.
  - **[PROOF] Pitfall: do not split μ² by d at N^{1/3}.**
    - Σ_{n≤2N} μ²_{>D}(n) ≈ −2N·Σ_{d>D} μ(d)/d².
    - That is of genuine size N·D^{−3/2} ≈ √N (and only o(N/D) unconditionally).
    - The same happens at every small-denominator frequency. The pieces H_≤ and H_> both carry ±√N on low-modulus directions,
      and these cancel only in the sum.
    - So the major/minor split must be by frequency (smooth vertex weights allowed, since D_φ F D_φ is still θ-feasible), with
      the minor hypothesis stated for the full μ² minus its explicit major-arc approximation.
- **Superseded by thmRtheta-model.md §4 (2026-12-25):** the low-degree CRT part is PSD on every sample (no Zhao needed), so the lower bound needs only the single hypothesis (H_high) on the high-degree part. The model version is a theorem (Theorem RΘ).
- **Conditional statement (sketch).** Zhao (or Vojta) + (H_sf) ⇒ θ(G_N) ≥ N^{2/3−ε}. Combined with Vojta ⇒ θ ≤ N^{2/3+ε},
  **θ(G_N) = N^{2/3+o(1)}**. So 2/3 would be exactly the limit of all θ-bounding methods: SDP level 1, Delsarte/Schrijver, large
  sieve, BR. Vojta's f ≪ N^{2/3+ε} would then be optimal for that whole class.

## 6. Obstructions for simpler families [PROOF in the model + DATA]
- **(i) Decreasing Toeplitz weights are capped at √N.**
  - In §3's formula, the even type at a small prime p has Λ ∝ Σ_e (w_{pe} − w_e)/φ₂(e).
  - Any w with w_{pe} ≤ w_e that cuts off at scale K₁ gives λ ≈ −N(p−1)/(p²K₁).
  - The diagonal is ≥ #{e ≤ K₁} ≍ K₁.
  - So μ ≳ max(N/K₁, K₁) ≥ √N. This covers both the plain cutoff and Θ (K₁ = √N), and is confirmed by the even-9 data.
  - **Weights growing along e ↦ pe (c^{ω(e)}, c > 1) are forced.**
  - **Supersedes research-log row 199** ("every μ²(i+j)·Toeplitz kernel is capped at ≈ √N").
    - Row 199's obstruction principle costs Σ_e w_e (its kill vectors have vanishing class sums). That is ≈ √N only for kernels
      with Σw ≍ √N (Θ, all-d).
    - With the weights truncated at N^{1/3}, the kill vectors cost only ≈ Σw (§4b).
    - The real cap for truncated kernels is the even-type mismatch (i), which c > 1 removes.
- **(i′) The extremal problem behind the family [model].**
  - Local positivity needs g = μ ∗ w ≥ −C·φ₂(d)N^{−2/3} (§3). The obstruction principle needs Σ_{e≲√N} w_e·(class-sum factor)
    ≲ N^{1/3}.
  - Multiplicative weights cannot meet both. Positivity up to N^{1/3} forces c_p ≥ 1 for p ≤ N^{1/3}, and then Σ_{e≤√N} w_e
    ≥ #{N^{1/3}-smooth e ≤ √N} ≍ √N.
  - So w must be non-multiplicative, with g negative but small on (N^{1/3}, √N]. The truncated c^{ω(e)} family does exactly this.
- **(ii) 2-adic directions** cost ≈ Σ_e w_e for every Toeplitz family (thetaLB Remark 5 mechanism, now at level 2⁵). That is fine
  when Σ w_e ≍ N^{1/3}polylog.
- **(iii) Block lemma.**
  - A J-based exact correction (X = J + C with C ⪰ 0) that cancels a complete antipodal block c, −c mod q² of size m × m needs
    trace ≥ 2m on that block. (Test vector (1_c, 1_{−c}), plus 1ᵀA1 ≤ m·tr A.)
  - So additive/Gershgorin schemes pay ≥ 1 per vertex per prime q ≤ √N, i.e. ≥ π(√N), and cap at √N log N.
  - The weighted family avoids this because its zeros come for free from μ²(i+j). The cost is pushed into the spectrum,
    where (B) is needed.
- **(iv) Single critical block [PROOF].** Let G^{(Q)} have edges only from primes in (Q, 2Q], with Q = N^{1/3}. Then
  X = J + Σ_{q∈(Q,2Q]} M_q, corrected by Gershgorin on multiply-linked pairs (≤ 16N²(Σ_q q^{−2})² of them, |entry| ≤ 3), gives
  θ(G^{(Q)}) ≫ N^{2/3}log N. (ΣX ≥ |W|²; tr ≤ |W|(1 + π(2Q)) + O(N²/(Q log Q)²).)
  - So one dyadic block of primes at N^{1/3} already has θ ≍ N^{2/3} up to logs; the upper bound is the large sieve under Zhao.
  - The question for G_N was whether the other blocks multiply the cost (giving √N) or not (giving N^{2/3}). §1–§4 say "not",
    via a non-product certificate.

## 7. Net assessment
- The θ-barrier conjecture (note 7324, [INSTINCT]) is now backed by an explicit non-product certificate.
  - Its local theory is exact (§2), and its cutoff theory is corrected (§3).
  - With c = 1.1 it certifies θ(G_N) ≥ 1438.8 at N = 1.024·10⁶ (≈ 0.14·N^{2/3}; Θ's bound there is ≈ √N-scale).
  - μ's growth exponent falls toward 1/3 and the ratio's exponent rises toward 2/3 over N = 1.6·10⁴ … 10⁶ (§4b).
- Caution: the first version of this note (c = 2, data to N = 32000) looked cleaner than it was. Extending to 10⁶ exposed the
  sharp-cutoff staircase (§3 correction). Asymptotic claims remain [model + DATA], not proof.
- A proof needs Zhao-type near-orthogonality plus squarefree-Hankel Möbius randomness (H_sf).
- Unconditionally nothing beyond Θ (√N): the known minor-arc bounds stop at √N.
- Side consequence: the θ ≤ N^{1/2+o(1)} scenario (which would have given f ≤ N^{1/2+o(1)} by an SDP certificate) now looks
  unlikely.
