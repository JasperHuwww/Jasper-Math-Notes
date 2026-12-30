# Theorem RΘ: in the random-hash model, θ = N^{2/3+o(1)} while α ≍ (ln N lnln N)² (JasperHuwww, 2026-12-25)

Status:
- Second self-check pass 2026-12-25: Lemma K line-checked (decoupling, truncation, both matrix-Chernoff steps, intrinsic dimension); upper-bound step 4 corrected (v_c is not ⟂ 1; the bound survives with constant 2).
- **[PROOF]** at the level of a careful write-up: every inequality is stated, and standard probability lemmas are cited.
- Self-checked once; not externally checked.
- Not posted.
- Companion to thmR-randommodel.md (α in the model) and theta-two-thirds.md (the integer certificate and data).

## 0. Model and statement
- For each odd prime q ≤ Y, let h_q : [1,N] → ℤ/q² be independent and uniform. Take V = {x : h_q(x) ≠ 0 for all q}, the loopless
  vertices.
- G_RM has x ~ y (x ≠ y) iff h_q(x) + h_q(y) ≡ 0 (mod q²) for some q.
- Conditionally on V, the vectors a_x := (h_q(x))_q, for x ∈ V, are i.i.d. uniform on Ω′ = ∏_q Ω′_q, where Ω′_q = (ℤ/q²) ∖ {0} and
  m_q := q² − 1. (The conditioning event factorises over x.) Also n := |V| = (1 + o(1))N·∏_q(1 − q^{−2}) w.h.p.

**Theorem RΘ.** Let N^{1/3} ≤ Y ≤ √(2N). With probability 1 − o(1):
  N^{2/3 − C/loglog N} ≤ θ(G_RM) ≤ N^{2/3 + o(1)}.
With Y = √(2N), Theorem R also gives α(G_RM) ≍ (ln N lnln N)² w.h.p. (part (ii) modulo Prop G). So the model has a polylog
independence number and a Lovász theta of N^{2/3+o(1)}.

**Meaning.**
- The θ-barrier (any positive-semidefinite or Fourier certificate ≥ N^{2/3}) is not an artefact of arithmetic structure: it is
  already present when every prime acts by an independent random hash, in a world where the polylog conjecture is TRUE.
- For the integers, §4 reduces the lower bound to a single operator-norm statement, with the low-degree part unconditional.

## 1. Upper bound θ(G_RM) ≤ N^{2/3+ε} [PROOF]
Let X ⪰ 0 with tr X = 1, X_{xy} = 0 on edges, and 1ᵀX1 = θ. Fix an odd prime q ≤ Q := N^{1/3−ε}. Write C_c = {x ∈ V : h_q(x) = c}
for c ∈ Ω′_q. Since q is odd and c ≠ 0, the classes split into k_q = m_q/2 antipodal pairs {c, −c}.
- **Step 1.** Every pair in C_c × C_{−c} is an edge, so 1_cᵀX1_{−c} = 0.
  With u_c = 1_c + 1_{−c} and v_c = 1_c − 1_{−c}, this gives u_cᵀXu_c = v_cᵀXv_c.
- **Step 2.** We have 1 = Σ_{pairs} u_c on V. Since X ⪰ 0 (Cauchy–Schwarz), θ ≤ k_q Σ_{pairs} u_cᵀXu_c.
  Hence Σ_{pairs} v_cᵀXv_c ≥ 2θ/m_q.
- **Step 3.** Weight by m_q/2 and sum over q ≤ Q: (π(Q) − 1)·θ ≤ ⟨X, M⟩ ≤ λ_max(M), where M = Σ_q (m_q/2) Σ_{pairs} v_c v_cᵀ.
- **Step 4 (concentration).**
  - E|C_c| = n/m_q ≥ N^{1/3+2ε−o(1)}. By Chernoff and a union bound over ≤ Q³ classes, all |C_c| ≤ 2n/m_q w.h.p.
  - Then ‖v_c‖² ≤ 4n/m_q, so (m_q/2)v_cv_cᵀ ⪯ 2n·(projection onto v_c), and M ⪯ 2n·Σ_q P_q, where P_q is the orthogonal
    projection onto span{v_c}.
  - The P_q are independent given V. E P_q is permutation invariant (h_q|_V is exchangeable), so E P_q = αI + βJ.
    - α ≤ E rk P_q/(n − 1) ≤ q²/(2n − 2).
    - The eigenvalue on 1 is E‖P_q1‖²/n = (1/n)E Σ_pairs (|C_c| − |C_{−c}|)²/(|C_c| + |C_{−c}|) ≤ q²/n + o(q²/n). The v_c are
      NOT orthogonal to 1 (corrected 2026-12-25); each pair contributes a variance/mean ratio ≈ 1.
    - Hence E P_q ⪯ (2q²/n)·I.
  - Hence μ_max := ‖Σ_q E P_q‖ ≤ 2Q³/n ≤ N^{−3ε+o(1)}.
  - Matrix Chernoff (Tropp, *An Introduction to Matrix Concentration Inequalities*, Thm 5.1.1, with R = 1):
    P(λ_max(Σ P_q) ≥ t) ≤ n(eμ_max/t)^t. For t = 1/ε this is o(1).
- **Conclusion.** w.h.p. θ ≤ 2n/(ε(π(Q) − 1)) ≪ ε^{−1}N^{2/3+ε} log N. ∎
- This is the Erdős–Sárközy large-sieve argument in SDP form (research-log row 75). In the model, the near-orthogonality of the
  class spaces is a matrix Chernoff bound; in the integers it is the square-moduli large sieve (Zhao's conjecture at N ≍ Q³).

## 2. The kernel and its exact spectrum [PROOF]
**Weights.** Fix c = 1 + η with 0 < η ≤ 1 fixed (η = 1/2, say), K = N^{1/3}, and w_e = c^{ω(e)} for odd squarefree e ≤ K made of
primes ≤ Y. Put W_tot = Σ_{e≤K} w_e ≤ K(log K)^c.

**Kernel on Ω′.**
  κ(a,b) = ∏_q (1 − [a_q + b_q ≡ 0]) · Σ_{e≤K} w_e ∏_{p|e} [a_p = b_p].
- κ ≥ 0, κ vanishes on edges, κ(a,a) = W_tot, and κ(a,b) ≥ 1 on non-edges (the e = 1 term).
- For p | e the events a_p = b_p and a_p + b_p ≡ 0 exclude each other, so κ = Σ_e w_e ⊗_{p|e} I_p ⊗_{q∤e}(J_q − R_q).
  Here I, J, R are the identity, all-ones and reflection kernels on Ω′_q.

**Types.** Let L²(Ω′_q, uniform probability) = C ⊕ E ⊕ O (constants; even mean-zero, of dimension m_q/2 − 1; odd, of dimension
m_q/2). A type τ = (A, χ) is a finite set A of primes (the support) with χ_p = +1 (E) or −1 (O) for p ∈ A. Write d_A = ∏_{p∈A} p.
The integral operator (Kφ)(a) = E_b κ(a,b)φ(b) acts on the type-τ space (dimension dim τ = ∏_{p∈A} dim_{χ_p} ≤ φ₂(d_A)/2^{|A|},
with φ₂(d) = ∏_{p|d}(p² − 1)) by the scalar
  **Λ_τ = Σ_{e≤K} (w_e/φ₂(e)) ∏_{p∈A∖e}(−χ_p/m_p) ∏_{q∉A∪supp e}(1 − 1/m_q).**
(The local operators are I → m^{−1}·Id, J → projection onto C, and R → m^{−1}·reflection, so J − R gives 1 − m^{−1} on C,
−m^{−1} on E and +m^{−1} on O.)

**Factorised form.** Write e = e₁e₂ with e₁ | d_A and (e₂, d_A) = 1. Put g(e₂) = ∏_{p|e₂} c/(p² − 2), Γ_A = Σ_{(e₂,d_A)=1} g(e₂)
≤ Γ := ∏_p(1 + c/(p² − 2)), tail_A(x) = Σ_{e₂>x, (e₂,d_A)=1} g(e₂), and Π_A = ∏_{q∉A}(1 − 1/m_q) ∈ [Π_∅, 1]. Then
  Λ_τ·φ₂(d_A)/Π_A = Σ_{e₁|d_A, e₁≤K} c^{ω(e₁)} ∏_{p|d_A/e₁}(−χ_p) · (Γ_A − tail_A(K/e₁)).
Rankin's trick with s = ½ gives tail_A(x) ≤ C₁x^{−1/2}, with C₁ = ∏_p(1 + c√p/(p² − 2)).

**Lemma S (the low-degree types are nonnegative).** Let L = K·N^{−2δ} with δ = log(2(1+c)/η)/loglog N. For N large, Λ_τ ≥ 0 for
every τ with d_A ≤ L.
- Proof. All e₁ | d_A are ≤ L ≤ K. So Λ_τφ₂/Π_A = Γ_A ∏_{p∈A}(c − χ_p) − Σ_{e₁|d_A} c^{ω(e₁)}∏(−χ_p)·tail_A(K/e₁).
- The first term is ≥ η^{ω(d_A)}.
- The second is ≤ C₁K^{−1/2}∏_{p|d_A}(1 + c√p) ≤ C₁(d_A/K)^{1/2}(1+c)^{ω(d_A)} ≤ C₁N^{−δ}(1+c)^{ω(d_A)}.
- We need (2(1+c)/η)^{ω(d_A)}·C₁N^{−δ} ≤ 2^{ω(d_A)}. Since ω(d_A) ≤ (1 + o(1)) log N/(3 loglog N), the left side is
  ≤ C₁N^{−δ + (1+o(1))δ/3} → 0. ∎
- The point: c > 1 gives every type the margin ∏(c − χ_p) ≥ η^{|A|}, which survives the cutoff as long as d_A ≤ K·N^{−o(1)}.
  The sharp-cutoff failure observed at N ≈ 10⁶ with c = 2 (theta-two-thirds.md §4b) is a type with d_A > L (§3 bounds it by
  n·N^{−2/3+o(1)}, and it is the reason c^{ω_max} enters the o(1)).

**Lemma B (the high-degree types are small).** For d_A > L:
  |Λ_τ| ≤ ΓC₂(1+c)^{ω(d_A)}/d_A² ≤ C_ε L^{−2+ε}.
And for every s < 1:
  σ² := Σ_{τ: d_A>L} dim τ·Λ_τ² ≤ C_s L^{−s}.
- Proof. The first bound holds because |Γ_A − tail| ≤ Γ_A ≤ Γ, the sum over e₁ | d_A of c^{ω(e₁)} is (1+c)^{ω}, and
  φ₂(d) ≥ d²∏(1 − p^{−2}). Then (1+c)^{ω(d)} ≪_ε d^{ε}.
- For σ²: there are 2^{ω(d)} sign patterns per support and dim τ ≤ φ₂(d)/2^{ω(d)}, so
  σ² ≤ C Σ_{d>L} (1+c)^{2ω(d)}/φ₂(d) ≤ C L^{−s}∏_p(1 + C′(1+c)²p^{s−2}) (Rankin). ∎

**Lemma D (low-degree diagonal).**
  κ^{≤L}(a,a) := Σ_{d_A≤L} dim τ·Λ_τ ≤ ΓC₂ Σ_{d≤L}(1+c)^{ω(d)} ≤ C L(log L)^{c}.
Also sup_{a,b}|κ^{≤L}(a,b)| obeys the same bound, since |Π_τ(a,b)| ≤ Π_τ(a,a) = dim τ for the type projection kernel Π_τ.
Hence B := sup|κ^{>L}| ≤ W_tot + CL(log L)^c ≪ N^{1/3}(log N)^{c}.

## 3. Lower bound θ(G_RM) ≥ N^{2/3−o(1)} [PROOF]
**Certificate.** X = F_off + μI, with F_off(x,y) = κ(a_x, a_y) for x ≠ y and 0 on the diagonal.
- It vanishes on edges.
- ΣX ≥ #{ordered non-edges} ≥ c₀n² w.h.p. (second moment).
- θ ≥ ΣX/tr X ≥ c₀n/μ whenever μ ≥ −λ_min(F_off).

**Splitting.** Write κ = κ^{≤L} + κ^{>L} (spectral projections onto the types with d_A ≤ L, resp. > L). Since κ(a,a) = W_tot is
constant, κ^{≤L}(a,a) and κ^{>L}(a,a) are constants too (homogeneity). Hence, exactly:
  **F_off = [κ^{≤L}(a_x, a_y)]_{x,y} − κ^{≤L}(a,a)·I + [κ^{>L}(a_x, a_y)]_{x≠y}.**
- The first matrix is the restriction of a positive semidefinite kernel (Lemma S) to the sample, so it is PSD **for every sample**.
- The second is ≤ CL(log L)^c (Lemma D).
- The third needs a random-matrix bound.

**Lemma K (degenerate kernel matrices).** Let a_1, …, a_n be i.i.d. uniform on a finite set Ω′. Let k be a symmetric kernel with
E_b k(a,b) = 0 for all a (degenerate). Put ‖K_op‖ = the operator norm of the integral operator, σ² = sup_a E_b k(a,b)², and
B = sup|k|, and assume σ²/‖K_op‖² ≤ n^{O(1)}. Then w.h.p.
  ‖(k(a_i,a_j))_{i≠j}‖ ≤ C(n‖K_op‖ + σ√(n log n) + B log n).
Proof.
1. **Decoupling.** de la Peña–Montgomery-Smith (Ann. Probab. 1995, Thm 1, for Banach-valued kernels; here the operator norm on
   n × n matrices) reduces the bound to ‖(k(a_i,b_j))_{i≠j}‖, with an independent copy b. This differs from the full matrix
   K′ = (k(a_i,b_j))_{i,j} by a diagonal of norm ≤ B.
2. **Rows given b.** Given b, the rows r_i = (k(a_i,b_j))_j are i.i.d., ‖K′‖² = λ_max(Σ_i r_i r_iᵀ), and E[r r_ᵀ | b] = G_b with
   G_b(j,j′) = k⁽²⁾(b_j,b_{j′}), where k⁽²⁾ is the kernel of K_op².
   - For each i, Bernstein over b gives ‖r_i‖² ≤ 2nσ² + CB² log n with probability 1 − n^{−3}. Truncate on that event.
   - Matrix Chernoff with R = 2nσ² + CB² log n and intrinsic dimension ≤ n gives λ_max(Σ r r_ᵀ) ≤ C(n‖G_b‖ + R log n).
3. **Bounding ‖G_b‖.** G_b = Σ_j ψ(b_j)ψ(b_j)ᵀ in feature space, where ψ(b) = (Λ_f f(b))_f is a type-adapted orthonormal basis
   scaled by the eigenvalues. Here E = n·diag(Λ_f²), ‖ψ(b)‖² = k⁽²⁾(b,b) ≤ σ², and the intrinsic dimension is σ²/‖K_op‖².
   Matrix Chernoff in intrinsic-dimension form (Tropp, Ch. 7) gives ‖G_b‖ ≤ C(n‖K_op‖² + σ² log n).
4. Combining: ‖K′‖² ≤ C(n²‖K_op‖² + nσ² log n + B² log² n). ∎

**Apply Lemma K to k = κ^{>L}.**
- It is degenerate: the constant type has d_A = 1 ≤ L.
- ‖K_op‖ = max_{d_A>L}|Λ_τ| ≤ N^{−2/3+O(δ)+ε} (Lemma B).
- σ² ≤ L^{−1+ε} (Lemma B), so σ√(n log n) ≤ N^{1/3+O(δ)+ε}.
- B ≪ N^{1/3}(log N)^c (Lemma D).
- So ‖[κ^{>L}]_{x≠y}‖ ≤ N^{1/3+O(δ)+ε} w.h.p.

**Conclusion.** λ_min(F_off) ≥ −N^{1/3+O(δ)+ε} with δ ≍ 1/loglog N, for every fixed ε > 0. Hence
θ(G_RM) ≥ c₀n/N^{1/3+O(δ)+ε} = N^{2/3−o(1)}. ∎ (Letting ε → 0 slowly gives the C/loglog N form.)

## 4. Consequence for the integers: an unconditional reduction [PROOF]
In the integers, W = {i ≤ N : i ≡ 1 (4), squarefree}. The map i ↦ ī = (i mod q²)_{q≤√(2N)} lands in Ω′, and F_off(i,j) = μ²(i+j)·t(i−j)
= κ(ī, j̄) exactly (q = 2 is irrelevant on W). The splitting of §3 is an identity of kernels, and Lemma S makes κ^{≤L} a PSD kernel.
So for every N:
  **θ(G_N) ≥ c₀ n / ( C L(log L)^c + ‖[κ^{>L}(ī, j̄)]_{i≠j∈W}‖ ).**
- The low-degree part (CRT types with d_A ≤ N^{1/3−o(1)}) costs nothing, **unconditionally**: no large sieve and no Zhao are needed,
  because a PSD kernel stays PSD on any sample.
- Everything is in one hypothesis:
  **(H_high)** ‖[κ^{>L}(ī, j̄)]_{i≠j∈W}‖ ≤ N^{1/3+o(1)}.
  - (H_high) ⇒ θ(G_N) ≥ N^{2/3−o(1)}.
  - In the model it holds by Lemma K: the high-degree kernel is degenerate, and the random sample makes its matrix behave like a
    sparse random matrix.
  - In the integers it is a Möbius/squarefree randomness statement. It contains both the "minor-arc" part of the Hankel factor and
    the types with d_A ∈ (N^{1/3}, N^{1/2}), whose class spaces overflow the dimension n, so no large sieve can be used there.
  - This replaces the vaguer "(Zhao) + (H_sf)" of theta-two-thirds.md §5. Zhao is not needed for the lower bound. It is the
    UPPER bound θ ≤ N^{2/3+ε} that uses Zhao (§1's near-orthogonality).
- The data of theta-two-thirds.md §4b (c = 1.1: μ = −λ_min(F_off) ≈ N^{0.36–0.40} up to N = 10⁶) are consistent with (H_high).
- Unconditionally, ‖[κ^{>L}]‖ ≲ √N·polylog would only recover Theorem Θ.

## 5. Checks still worth doing
1. Lemma K's use of decoupling for i ≠ j sums with a symmetric kernel: the matrix-valued kernel is h_{ij}(u,v) = k(u,v)E_{ij}.
   The decoupling theorem allows non-identical h_{ij}. ✓ (re-check the constants' independence from the dimension: the theorem
   is dimension-free).
2. Lemma S: the bound ω(d) ≤ (1+o(1))log d/loglog d is used with d ≤ L; the margin η^{ω} versus N^{−δ}(1+c)^{ω} is uniform. ✓
   The choice δ = log(2(1+c)/η)/loglog N makes L = N^{1/3−o(1)}.
3. Upper bound: Y ≥ Q is needed. For Y < N^{1/3} the model has fewer constraints and θ is larger (θ ≥ N/Y-type bounds), so the
   statement needs Y ≥ N^{1/3}.
4. n concentration and the non-edge count: standard (bounded differences in the h_q(x)).
5. **Effectivity caveat.** The o(1) in the lower bound is of size log(2(1+c)/η)/loglog N: it is genuinely asymptotic. For c = 1.1
   and N ≈ 10⁶, Lemma S's L is below 1, and indeed the CRT model has slightly negative small types there (e.g. {3,5} even–even:
   −42 at N = 1.024·10⁶, theta-two-thirds.md §4b). The theorem is an exponent statement, and says nothing at accessible N.

## 6. Integer test of (H_high), and the map to known inputs (2026-12-25)
**Computation** (code/theta23_hhigh.py, fftF matvec):
- S_low = Σ_{d_A ≤ L, Λ_τ > 0} Λ_τ Π_τ(ī, j̄) is applied matrix-free through tensor class sums and the exact E/O projection kernels.
  The CRT types with Λ_τ ≤ 0 and d_A ≤ L are left in H. Their number at L = K is 5, 9, 16, 40 for N = 16k, 64k, 256k, 1M, because
  at accessible N the asymptotic Lemma S does not yet apply.
- H = F_off − S_low + c_L·I (zero diagonal), with c = 1.1 and L = K = N^{1/3}.

| N | n | λ_min(F_off) | c_L | λ_min(H) | λ_max(H) | λ_min(H)/(N^{1/3} ln N) | ⟨1,H1⟩/n |
|---|---|---|---|---|---|---|---|
| 16k | 3242 | −30.2 | 11.1 | −20.6 | 25.4 | 0.084 | −3.2 |
| 64k | 12963 | −52.7 | 17.5 | −39.0 | 46.0 | 0.088 | −7.0 |
| 256k | 51871 | −82.8 | 26.6 | −67.1 | 93.3 | 0.085 | −12.3 |
| 1M | 207507 | −146.9 | 42.3 | −119.4 | 233.3 | 0.085 | −18.8 |

- **λ_min(H) ≈ 0.085·N^{1/3} ln N**, with a remarkably stable constant. This is consistent with the one-sided
  **(H_high⁻): λ_min(H) ≥ −N^{1/3+o(1)}**, which is all the certificate needs.
- λ_max(H) grows faster at the last step. The CRT model accounts for it: at 1M the type {3,5,7} with χ = OOO has d_A = 105, just
  above L = 100.8. Its Λ·n ≈ n((1+c)³ − c³)/φ₂(105) ≈ 179, which is Lemma B's n(1+c)^{ω}/d² at finite ω. It is positive and harmless.
- The constant direction grows ≈ N^{1/3} (factor 1.6 per 4×). It is the high part's diagonal subtraction (the B term of Lemma K),
  not a boundary-of-[1,N] effect.
- The [1,N]-boundary mean effect (the density of squarefree s depends on s via Σ_{q²>s}q^{−2}) gives a Hankel g(i+j) whose smooth
  part ≈ 2/(√s log s) is completely monotone. So it is a PSD Hankel kernel (Bernstein) and has the favourable sign. The jump
  fluctuation is ≲ N^{1/4+o(1)} under RH-quality prime counts. [analysis]
- Varying L at 256k: λ_min(H) = −70.0, −67.1, −84.0 for L/K = 0.5, 1, 2, and λ_max(H) = 327, 93, 58. At accessible N, L ≈ K is
  the sweet spot.

**Map to known inputs [analysis, not proof].** Decompose the high types by the conductor pattern of their frequencies: a/(d₁d₂²)
with d₁ the primes at conductor level p and d₂ those at level p².
- **Pure-square middle types** (d₁ = 1, L < d₂ ≤ N^{1/2−δ}): by |Λ| ≤ (1+c)^ω d^{−2} and the square-moduli large sieve Δ(U), the
  dyadic shell d₂ ~ U costs ≲ Δ(U)/U².
  - Under Zhao's conjecture (U³ + N): U + N/U² ≤ N^{1/3}·N^{o(1)} on [L, N^{1/3+o(1)}], but U grows beyond that. The count term
    is real: it is the diagonal. Its sign cancellation over χ (Σ_χ ∏(−χ_p)dim = 1) can only be used by recombining into the
    R-structure, i.e. leaving the type basis.
  - Unconditionally, [BCLZ] (Baier–Corrigan–Lynch–Zhao, arXiv 2611.38704 — already logged in row 115; also quoted in Baier arXiv 2609.21195: Δ ≪ (QN)^ε(Q³ + N + Q^{8/5}N^{3/5}))
    gives N^{3/5}U^{−2/5} ≈ N^{7/15} at U = N^{1/3}. That beats √N; Baier–Zhao gives exactly √N there.
- **Mixed types** (d₁ > 1): the fractions b/d₁ + c/d₂². Twisting reduces fixed small d₁ to the square-moduli sieve, and fixed d₂ to
  the Farey sieve, but the joint range has no known bound beating √N.
- **Hankel form.** Equivalently (heuristically): (H_high) ≈ the Brüdern–Perelli-type minor-arc bound
  sup_α|S_sf(α) − M_Q(α)| ≪ N^{1+ε}/Q, extended from Q ≤ N^{3/7} (Brüdern–Perelli) / ≈ N^{1/2} (Robles–Zaharescu–Zeindler
  2609.03961) to Q = N^{2/3}. Here M_Q is the major-arc model with square denominators ≤ Q. Known ranges give θ ≥ N^{1/2}-type
  bounds only, i.e. Theorem Θ. So **no unconditional gain** over Theorem Θ is visible from current exponential-sum technology.
  This is consistent with research-log row 239.
- **Upper side.** The large-sieve SDP bound gives θ ≤ min_Q Δ(Q)/Q. With BCLZ, Baier–Zhao or even Hooley R*, the optimum is at
  Q = N^{1/4}, where all of them agree with Zhao, and gives N^{3/4}. Theorem L (via θ ≤ θ_H ≤ BR) already gives N^{11/15+o(1)}
  (note 7324).

## 7. Corollaries [PROOF, same argument]
**(a) Schrijver's θ′ as well.**
- The lower-bound certificate X = F_off + μI is entrywise nonnegative, since κ ≥ 0.
- So θ′(G_RM) ≥ N^{2/3−o(1)} for Schrijver's θ′ = θ with X ≥ 0 added (and θ′ ≤ θ).
- In the integers, every certificate of theta-two-thirds.md is θ′-feasible, so the certified values (1439 at N ≈ 10⁶) are θ′
  lower bounds.
- Adding nonnegativity, the cheapest strengthening of θ, does not move the barrier.

**(b) The k-free version.** Let G^{(k)} be the graph in which x ~ y iff q^k | h_q(x) + h_q(y) for some prime q, with
h_q uniform mod q^k. Equivalently: in the integers, the sums i + j that are not k-free. Then w.h.p.
  N^{k/(k+1)−o(1)} ≤ θ(G^{(k)}_RM) ≤ N^{k/(k+1)+o(1)}.
- Upper bound: §1 with Q = N^{1/(k+1)−ε}. The class sizes are n/q^k ≥ N^{(k+1)ε}, and Σ_q E P_q ⪯ Q^{k+1}/n.
- Lower bound: §§2–3 with K = N^{1/(k+1)}, w_e = c^{ω(e)}, and φ_k(d) = ∏(p^k − 1) in place of φ₂.
  - Lemma S works verbatim: the margin is η^ω versus the tail ≪ (d/K)^{1/2}(1+c)^ω, by Rankin with s = ½ since g(e) ≪ c^ω e^{−k}.
  - High types have |Λ| ≪ L^{−k+ε} and σ² ≪ L^{−(k−1)+ε}, so n‖K_op‖ ≈ N/L^k = N^{1/(k+1)+o(1)}.
  - The diagonal term is B ≈ K, and σ√(n log n) ≈ N^{1/2−(k−1)/(2(k+1))} = N^{1/(k+1)}.
- This matches the k-free Balog–Ruzsa exponent: the L¹ norm of the k-free exponential sum is ≍ N^{1/(k+1)} (Brüdern–Granville–
  Perelli–Vaughan–Wooley 1998), so BR^{(k)} ≈ N^{k/(k+1)}.
- In the model, α^{(k)}_RM is polylog by the first-moment argument of Theorem R(i).

## 8. The primitive certificate κ* on prime vertices: exact positivity, explicit (H*) [PROOF of the algebra; data below]
**Motivation.** In §6 the unconditional bottleneck was the mixed-conductor frequencies b/d₁ + c/d₂² (conductor p at some primes).
They come from the local factors I_p and J_q − R_q, which act on conductor-p functions. Both can be replaced by antipode-vanishing
local kernels that kill conductor p exactly.

**Vertex set.** P = {primes p ≡ 1 (4), √(2N) < p ≤ N}, so |P| ~ N/(2 ln N).
- θ(G_N) ≥ θ(G_N[P]), since θ is monotone under induced subgraphs (extend X by zeros).
- Every i ∈ P is a unit mod q² for all q ≤ Y = ⌊√(2N)⌋. So ī ∈ U := ∏_{q odd, q≤Y} U_q, with U_q = (ℤ/q²)^×.

**Local algebra on U_q (uniform probability, |U_q| = q(q−1)).**
- L²(U_q) = C ⊕ C₁ ⊕ P_q^E ⊕ P_q^O, where C₁ = mean-zero functions of a mod q (dim q − 2), and P_q = the fibre-mean-zero
  ("primitive") functions, split by parity. Each parity part has dim (q−1)(q−2)/2.
- ι_p(a,b) := ι_p(a−b), with ι_p(m) := [p² | m] − [p | m]/p. Spectrum: C: 0, C₁: 0, P^E and P^O: 1/(p(p−1)).
  It vanishes on antipodes, since ι_p(2a) = 0 for units.
- k_q(a,b) := 1 − (q/(q−1))·ι_q(a+b) = 1 + [q | a+b]/(q−1) − q[q² | a+b]/(q−1). Spectrum: C: 1, C₁: 0, P^E: −1/(q−1)²,
  P^O: +1/(q−1)².
  - k_q(a,b) = 0 iff q² | a+b. Otherwise k_q ∈ {1, q/(q−1)}, so k_q ≥ 0.
  - ∏_q k_q(s) = μ²_{≤Y}(s)·∏_{q|s, q≤Y} q/(q−1): the edge factor becomes μ²(s)·s/φ(s) (odd part, primes ≤ Y).
- On P_q, Π_O − Π_E has kernel −q(q−1)·ι_q(a+b), and Π_P has kernel q(q−1)·ι_q(a−b).

**Kernel.** κ*(a,b) = Σ_{e≤K, e odd sqfree} c^{ω(e)} ι_e(a−b) ∏_{q≤Y, q∤e} k_q(a,b), with ι_e = ∏_{p|e} ι_p.
Expanding the product:
  **κ* = Σ_{e≤K} c^{ω(e)} ι_e(a−b) Σ_{(f,e)=1} μ(f)(f/φ(f)) ι_f(a+b).**
- It vanishes on edges: if q² | a+b, then either q ∤ e and k_q = 0, or q | e and ι_q(a−b) = ι_q(2a) = 0.
- The diagonal is constant: κ*(a,a) = Σ_{e≤K} c^{ω(e)}∏_{p|e}(1 − 1/p).

**Types.** τ = (A, χ) spans ⊗_{p∈A}P_p^{χ_p} ⊗ C. Every space containing a C₁ factor has eigenvalue 0. Then
  Λ_τ = φ(d_A)^{−2}·Σ_{e | d_A, e ≤ K} ∏_{p|e} c(1 − 1/p)·∏_{q | d_A/e}(−χ_q).
There are no tail factors and no Π_∅ products.

**Lemma S\* (exact).** Split κ* = κ*_{≤K} + κ*_{>K} according to whether d = ef ≤ K. This is the spectral split by d_A, with
  κ*_{≤K}(a,b) = Σ_{d≤K} ∏_{p|d} L_p(a,b),  L_p := c·ι_p(a−b) − (p/(p−1))·ι_p(a+b).
- L_p has spectrum (c − p/(p−1))/(p(p−1)) on P^E, (c + p/(p−1))/(p(p−1)) on P^O, and 0 on C ⊕ C₁.
- So **for c ≥ 3/2 every L_p (p ≥ 3) is PSD, hence κ*_{≤K} is a PSD kernel, for every N and K.** ∎
- Equivalently, Λ_τ = φ(d_A)^{−2}∏_{p∈A}(c(1−1/p) − χ_p) > 0 for d_A ≤ K.
- Compare §2: no Rankin, no δ, no asymptotic L < K.

**Integer reduction (unconditional, exact).** With W*_K := κ*_{≤K}(a,a) = Σ_{d≤K}∏_{p|d} c(1−1/p) ≤ K(log K)^{O(1)}:
  **θ(G_N) ≥ θ(G_N[P]) ≥ |P|/(W*_K + ‖H*‖) − 1,**
  H* := [ Σ_{e≤K} c^{ω(e)} ι_e(i−j) Σ_{(f,e)=1, ef>K, P⁺(f)≤Y} μ(f)(f/φ(f)) ι_f(i+j) ]_{i≠j∈P}.
- The bound uses 1ᵀF*_off1 ≥ |P|² − |P|(W*_K + ‖H*‖). This holds because the constant type of κ*_{≤K} has eigenvalue exactly 1 and
  everything else in κ*_{≤K} is PSD.
- **(H\*): ‖H*‖ ≤ N^{1/3+o(1)} ⇒ θ(G_N) ≥ N^{2/3−o(1)}.**
- (H*) is a fully explicit Hankel–Toeplitz statement about ι_f(i+j) for f > K/e, i.e. the "primitive squarefree" tail
  ∏_{q|f}([q²|s] − [q|s]/q), on prime pairs.

**Model version (cleaner RΘ lower bound).** With h_q uniform on U_q, Lemma K applies verbatim:
- ‖K_op‖ ≤ max_{d>K}(1+c)^{ω(d)}/φ(d)² ≤ K^{−2+o(1)};
- σ² ≤ Σ_{d>K}(1+c)^{2ω(d)}/φ(d)² ≤ K^{−1+o(1)};
- B ≤ 2W*_K.
- So θ ≥ N^{2/3−o(1)} w.h.p., where the o(1) comes only from (1+c)^{ω(d)} ≤ N^{O(1/loglog N)}.

**What the primitive design buys and what it doesn't.**
- Middle types (K < d_A ≤ D) now involve only pure square moduli. The sampled Σ_χ Π_{A,χ} = (φ(d)/d)·Σ_{β mod d², (β,d)=1}
  e(β(i−j)/d²), exactly. So the shell d ~ U costs ≤ (1+c)^{ω}U^{−2}Δ_sq(U).
  - [BCLZ, 2611.38704] gives ≤ N^{o(1)}(U + N/U² + N^{3/5}U^{−2/5}), i.e. ≤ N^{7/15+o(1)} for K < U ≤ N^{7/15}.
- The remaining tail d_A > D is the Hankel–Toeplitz sum. The triangle inequality over e loses the multiplicity Σ_e c^{ω(e)} ≈ K: the
  sup of the tail symbol is ≥ N/F² at α = a/f², f ≈ F = D/e. So the unconditional route still needs an e-orthogonality that only
  the type basis provides. No unconditional gain over √N yet [analysis].

**Data for κ\*** (code/theta23_primk.py; dense, prime vertices; eigsh):

| N | \|P\| | c | μ = −λ_min(F*_off) | μ/N^{1/3} | certified θ(G_N[P]) ≥ | W*_K | λ_min(H*) | λ_min(H*)/N^{1/3} | λ_max(H*) |
|---|---|---|---|---|---|---|---|---|---|
| 32k | 1681 | 2 | 40.8 | 1.285 | 41.8 | | | | |
| 64k | 3161 | 2 | 51.8 | 1.294 | 61.7 | | | | |
| 128k | 5914 | 2 | 66.6 | 1.321 | 89.5 | | | | |
| 256k | 11176 | 2 | 85.8 | 1.351 | 130.9 | | | | |
| 128k | 5914 | 3 | 111.3 | 2.209 | 53.7 | | | | |
| 16k | 902 | 1.6 | 25.8 | 1.023 | 35.6 | 15.0 | −15.9 | −0.632 | 19.2 |
| 64k | 3161 | 1.6 | 41.1 | 1.027 | 77.5 | 24.6 | −24.4 | −0.611 | 30.5 |
| 128k | 5914 | 1.6 | 52.7 | 1.046 | 112.8 | | | | |
| 256k | 11176 | 1.6 | 66.6 | 1.049 | 168.5 | 39.1 | −40.9 | −0.644 | 69.0 |
| 512k | 21097 | 1.6 | 85.3 | 1.067 | 247.9 | | | | |  (FFT matvec, code/theta23_primfft.py; validated against dense at 32k and 64k) |
| 1M | 39976 | 1.6 | 111.9 | 1.110 | 357.9 | | | | | (FFT, 7879 s; added 2026-12-27) |
| 2M | 75934 | 1.6 | 135.9 | 1.070 | 559.2 | | | | | (FFT, 34947 s; added 2026-12-27) |

- **Update 2026-12-27 (1M, 2M runs finished):** μ/N^{1/3} = 1.02, 1.03, 1.05, 1.05, 1.07, 1.11, 1.07 over 16k → 2M (128×).
  No upward trend; the 1M bump is within the type-staircase noise (new K crosses a squarefree e). Certified
  θ(G_N[P]) ≥ 559 at N = 2.048·10⁶; local exponent of the certified bound 512k→2M is log(559.2/247.9)/log 4 = 0.587.

- λ_min(S_low) > 0 at every N (0.24, 0.51, 1.28), as Lemma S* says.
- **μ/N^{1/3} is essentially flat**: 1.02 → 1.05 for c = 1.6 over 16×. This is unlike the non-primitive certificate of
  theta-two-thirds.md, which showed a staircase and exponents of 0.36–0.56.
- **λ_min(H\*)/N^{1/3} ≈ −0.63, constant**: (H*⁻) holds numerically with no visible log factor.
- The certified θ(G_N[P]) grows like |P|/μ ≈ N^{2/3}/(2 ln N); the local exponent is 0.55–0.56, rising toward 2/3 as 1/ln N decays.
- c just above 3/2 is best (c = 1.6 beats 2, which beats 3), consistent with the margin ∏(c(1−1/p) − χ_p) being needed only ≥ 0.

**Why the tail of (H\*) needs Möbius randomness [analysis].**
- Bounding the e-multiplicity: write ι_e(i−j) = e^{−2}Σ_{β prim mod e²} e(β(i−j)/e²). Then H* = Σ_{e,β}(c^{ω}/e²) D_β T_e D_β^*.
  - Each Hankel form only sees X at the fractions a/f² ± β/e², which have denominator (ef)².
  - Cauchy–Schwarz then gives exactly the type-wise bound Σ_{d>K}(1+c)^{ω(d)}d^{−2}·(square-moduli large sieve at level d).
  - This is fine up to d ≤ N^{1/2−δ}: with BCLZ it costs ≤ max(d, N^{7/15}).
- For larger d the "count term" (the diagonal Σ dim·|Λ| ≈ d) appears. Removing it needs the sign cancellation of μ(f) in
  T_e^{>F}(s) = Σ_{f>F}μ(f)(f/φ(f))ι_f(s).
  - For F > √(2N) the large divisor f | s has a small cofactor, so T^{>F}(s) ≈ μ(s)·(short divisor sum), with mean square ≈ 1/F,
    which matches the model's σ².
  - A Hankel-sup method then needs sup_α|Σ_s T^{>F}(s)e(sα)| ≪ N^{1/2+ε}F^{−1/2}. That is square-root cancellation for a
    Möbius-twisted exponential sum, uniform in α: beyond GRH, which gives only N^{3/4+ε} (Baker–Harman).
- So the unconditional programme is capped at √N by the large-d tail, whatever happens in the middle range. In the model,
  Lemma K's σ√(n log n) term is precisely this tail, and randomness supplies the cancellation.
