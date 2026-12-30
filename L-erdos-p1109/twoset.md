# Two-set and robust versions of Konyagin's bound (A + B squarefree)
JasperHuwww notes, 2026-12-23. Status: [PROOF] with Konyagin's cluster count (and Thms A/B of kfree-writeup.md) as inputs.
Not posted. Novelty: Konyagin's abstract (mathnet im486) treats only A + A. Erdős–Sárközy 1987 give |A||B| < N^{3/2+ε}. I did not
find the bound below in a search (row 124), but have not seen Konyagin's full text. Treat novelty as unverified.

## Statement
Let k ≥ 2 and e_k be any exponent such that the j-cluster count in kfree-writeup §2 yields ES^{(k)}_N ≪ N^{e_k+o(1)} via (2.2).
Known values:
 - e_2 = 11/15 (Konyagin);
 - e_k = 1 − 4/(8k−1+2/k²) (Thm A);
 - e_k = 1 − 3/(6k−1) for 3|k or 4|k (Thm B).

**Theorem T1 (two sets).** If A, B ⊆ [1,N] and a + b is k-free for all a ∈ A, b ∈ B, then |A||B| ≪ N^{2e_k+o(1)}.
For squarefree, |A||B| ≪ N^{22/15+o(1)}, against Erdős–Sárközy's N^{3/2+ε}. For cubefree, |A||B| ≪ N^{28/17+o(1)}.
Together with the trivial bound, |A||B| ≤ min(N·min(|A|,|B|), N^{2e_k+o(1)}).

**Theorem T2 (robust / supersaturation).** Let A, B ⊆ [1,N] and W = √(|A||B|), and let E_p = #{(a,b) ∈ A×B : p^k | a+b}.
Suppose X is large with N/X ≤ c W and X^{(…)} ≤ c W (for k = 2: X^{11/4+ε} ≤ cW). Then

  Σ_{X/2 < p ≤ X} E_p ≫ |A||B| / (X^{k−1} log X),

which is the random-set order: a random pair is divisible by p² for some p ∈ (X/2, X] with probability ≍ 1/(X log X).
Such X exist iff W ≥ N^{e_k+ε}. For k = 2: whenever |A||B| ≥ N^{22/15+ε}, every scale X ∈ [N^{1+ε}/W, W^{4/11−ε}] has
random-order many pairs (a, b) with p² | a+b for some p ∈ (X/2, X].
Since each n has ≤ min(|A|,|B|) representations, A + B also contains ≫ max(|A|,|B|)/(X^{k−1} log X) distinct elements
divisible by such a p².

## Proof
Write S_A(x) = Σ_{a∈A} e(ax), and similarly S_B, with Z_A = |A| and Z_B = |B|.

**Identity.** For a prime p and q = p^k:
  Σ_{h mod q} S_A(h/q) S_B(h/q) = Σ_{a,b} Σ_h e(h(a+b)/q) = q E_p.
The h = 0 term is Z_A Z_B, so
  Z_A Z_B − q E_p = −Σ_{h≢0} S_A(h/q) S_B(h/q) ≤ Σ_{h≢0} |S_A(h/q)| |S_B(h/q)|.   (★)
(For T1, E_p = 0. This replaces the antipodal step (2.1); one checks that (2.1) is the case A = B of (★).)

**Sieve.** Sum (★) over primes p in a set P ⊆ (X/2, X] (or [3, X] for T1). The right side is Σ_{x∈F_P} |S_A(x)S_B(x)|, where
F_P = {h/p^k : p ∈ P, 0 < h < p^k}. Split F_P into K' (ends of j-runs of length ≤ δ = Y/X^{2k}) and the rest, as in §2.
 - Rest: split into j−1 δ-separated classes. Apply Cauchy–Schwarz and then the large sieve to each of A and B:
   Σ |S_A S_B| ≤ (Σ|S_A|²)^{1/2} (Σ|S_B|²)^{1/2} ≤ (j−1)(N + δ^{−1}) W.
 - K': |S_A S_B| ≤ W², and |K'| is bounded by the cluster count. That count depends only on F_P, not on A or B, and passing to a
   subset P can only shrink it: a j-run within δ in F_P is a j-tuple of F within δ.
Hence
  |P| W² − Σ_{p∈P} p^k E_p ≤ C_j (N + X^{2k}/Y) W + |K'| W².   (★★)

**T1.** Here E_p = 0, so (★★) is (2.2) with Z replaced by W. The optimisation is identical, so W ≪ N^{e_k+o(1)}.
For k = 2 (Konyagin): |K'| ≤ Y⁴X^{o(1)}. Take Y = X^{1/4−ε}, so that |K'| ≤ π(X)/4, and X = N^{4/15}. Then
W ≪ N/X + X^{11/4+ε} = N^{11/15+ε'}.

**T2.** Take P = primes in (X/2, X], so |P| ≍ X/log X. Choose Y so that |K'| ≤ |P|/4; for k = 2, Y = X^{1/4−ε}. By hypothesis
C_j(N + X^{2k}/Y) W ≤ |P| W²/4. Then (★★) gives Σ_{p∈P} p^k E_p ≥ |P| W²/2, and p^k ≤ X^k gives
Σ_p E_p ≥ |P| W²/(2X^k) ≍ |A||B|/(X^{k−1} log X). ∎

## Remarks
- T2 says the obstruction is all-or-nothing at medium primes. Above N^{22/15}, A × B cannot be even slightly better than random
  at avoiding p² | a+b for p ∼ X, at every scale in the window. Small primes can always be avoided: with A ≡ 1 and B ≡ 1 mod 4 and
  all elements in fixed halves mod p², the cost is a constant factor per prime.
- **Lower bound for the two-set problem: Proposition T3.** [PROOF] There are A, B ⊆ [1,N] with A + B squarefree and
  |A||B| ≫ N log N loglog N.
  *Construction.* Let z = (1/2 − ε) log N and D = ∏_{p≤z} p² = N^{1−2ε+o(1)}. Put A = {1 + iD : 0 ≤ i < m} with m = ⌊(3/π²) z log z⌋,
  so A ⊆ [1,N]. Let B = {b ≤ N : b ≢ −1 (p²) for p ≤ z, and b ≢ −a (p²) for all a ∈ A and all z < p ≤ √(2N)}.
   - Validity: for p ≤ z, a + b ≡ 1 + b ≢ 0 (p²). For p > z, this is by definition. Sums are ≤ 2N.
   - Size: the p ≤ z conditions are a CRT system mod D < N with 2^{π(z)} = N^{o(1)} inclusion–exclusion terms, so they leave
     N∏_{p≤z}(1−1/p²) + O(N^{o(1)}) elements. The p > z conditions remove ≤ Σ_{p>z} m(N/p² + 1) ≤ (1+o(1)) mN/(z log z) + m√N.
   - Hence |B| ≥ (6/π² − 3/π² − o(1))N, and |A||B| ≥ (9/π⁴ − o(1)) N z log z ≍ N log N loglog N. ∎
  So the two-set problem is "N^{1+o(1)} versus N^{22/15}". Its natural polylog conjecture is |A||B| ≤ N (log N)^{O(1)} [INSTINCT].
  It does not follow from, nor imply, the single-set conjecture in any obvious way. The extremal shape is very unbalanced: one
  tiny, highly structured set against a dense set. A local-density heuristic says the product N·m·exp(−m/(z log z)) is maximised
  there. Balanced pairs |A| ≈ |B| are bounded by f-type quantities (≤ N^{11/15}).
- The Goldbach-type specialisation B ⊆ primes changes nothing in T1. T2 with B = primes ≤ N and |A| ≥ N^{29/30+ε}… is weaker than
  what Bombieri–Vinogradov gives directly. Not useful.

## Dense-B regime = an inverse sieve problem (row 125; observation, no theorem)
If |B| ≥ βN, the large sieve on B gives Σ_{p ≤ N^{1/4}} ω_p/p² ≤ 2/β, where ω_p = |A mod p²|. Conversely, small Σ_p ω_p/p² over
all p ≤ √(2N) makes a dense B possible (T3's argument). So "max |A| given a dense B" ≈ "max |A| ⊆ [N] occupying few classes mod p²
on average": this is exactly the prime-square inverse large sieve, the theme of node p1109_dyadic_inverse_sieve.
 - Heuristic optimum: T3 (structured mod p² for p ≲ log N, giving m ≍ log N loglog N).
 - Gallagher's larger sieve with pointwise ω_p ≲ p/log p would give m ≤ e^{O(√log N)}.
 - But the large sieve only gives the sum constraint. Cauchy–Schwarz then gives Σ_{p≤P} log p/ω_p ≥ 2β log P, which is < log N
   for P ≤ N^{1/4}. So no bound beyond T1 follows.
 - Inverse-sieve conjecture ⇒ (dense B ⇒ |A| ≤ (log N)^{O(1)}) [INSTINCT].

## Multiplicative sibling: ab + 1 squarefree (Gyarmati 2002's problem; row 130) [PROOF sketch]
**Theorem M.** Let A, B ⊆ [1,N] with ab + 1 squarefree for all a ∈ A, b ∈ B. Then
  |A||B| ≪ N^{22/15+o(1)} + N^{11/15+o(1)} max(|A|,|B|).
In particular min(|A|,|B|) ≪ N^{11/15+o(1)}. The single-set version (aa'+1 squarefree for all a, a' ∈ A) gives |A| ≪ N^{11/15+o(1)},
against the large sieve's N^{3/4}. Gyarmati's actual bounds were not seen (paywalled), so novelty is unknown.
*Proof.* Fix p ∼ X and q = p². Let A'_p = {a ∈ A : p ∤ a}, n_p(A) = |A| − |A'_p|, and S_A(χ) = Σ_a χ(a) (χ mod q).
 1. Identity: #{(a,b) : ab ≡ −1 (q)} = φ(q)^{−1} Σ_χ χ(−1) S_A(χ)S_B(χ) = 0. So |A'_p||B'_p| ≤ Σ_{χ≠χ0} |S_A(χ)S_B(χ)|.
 2. Parseval comparison. With A_r = #{a ≡ r (q)}:
    Σ_{χ≠χ0}|S_A(χ)|² = φ Σ_{r unit} A_r² − |A'|²   and   U_p(A) := Σ_{h≢0} |S_A(h/q)|² = q Σ_r A_r² − |A|².
    Their difference is p² Σ_{non-unit} A_r² + p Σ_{unit} A_r² − n_p(|A| + |A'|) ≥ p n_p² + |A'|²/p − 2n_p|A'| − n_p² ≥ −n_p²,
    using Cauchy–Schwarz on each class set and AM–GM. So Σ_{χ≠χ0}|S_A(χ)|² ≤ U_p(A) + n_p(A)².
 3. Cauchy–Schwarz in χ, then across p:
    Σ_p |A'_p||B'_p| ≤ (Σ_p U_p(A) + Σ n_p(A)²)^{1/2} (same for B)^{1/2}.
    Here Σ_{p∼X} n_p(A) ≤ |A| log N / log(X/2) = O(|A|), so Σ n_p² = O(|A|²) and the left side is ≥ (π − O(1))|A||B|.
    Konyagin's cluster split (on the fraction side, for each set separately) gives Σ_p U_p(A) ≤ α|A| + κ|A|², with α = N + X⁴/Y
    and κ = |K'| ≤ Y⁴X^{o(1)}.
 4. So π²ab ≲ (α + κ'a)(α + κ'b) with κ' = κ + O(1) ≤ π/2. Hence ab ≪ (α/π)² + (α/π) max(a,b). With Konyagin's parameters,
    α/π = N^{11/15+o(1)}. ∎
Remark: the loss (the max term) comes from applying Cauchy–Schwarz before the cluster split; the Gauss-sum change of basis mixes
clusters. In the additive case (T1) the split is done jointly, so no max term appears.

## Theorem Σ: arbitrary injective relations (row 131) [PROOF | Konyagin's cluster count]. It supersedes the max term in Theorem M.
Let σ_p be, for each prime p, an injective partial map Z/p² → Z/p². Let A, B ⊆ [1,N] with a ≢ σ_p(b) (mod p²) for all p, all
a ∈ A and all b ∈ B with b mod p² ∈ dom σ_p. Suppose also n_p(B) := #{b ∉ dom σ_p} satisfies Σ_{p∼X} n_p(B) = O(|B|), and the same
for A with σ_p^{−1}. Then
  |A||B| ≪ N^{22/15+o(1)}   (with Thm A/B inputs, k-th power moduli give N^{2e_k}).
Instances:
 - σ = −id gives T1 (a+b squarefree).
 - σ(b) = −b^{−1} on units gives ab+1 squarefree (Gyarmati's problem). Here n_p ≤ #{b : p | b}, and Σ_{p∼X} = O(|B|).
 - σ(b) = c − b gives a+b ≠ c-type shifts; σ(b) = b gives A − B avoiding p² for A ∩ B = ∅; polynomial maps of bounded fibre
   lose only a constant.
*Proof.* For q = p², the count of forbidden pairs is 0 = q^{−1} Σ_h S_A(h/q) · conj(S_{σB}(h/q)), where S_{σB}(x) = Σ_{b ∈ B'_p} e(σ_p(b) x).
So |A||B'_p| ≤ Σ_{h≢0} |S_A(h/q)| |S_{σB}(h/q)|. Sum over p ∼ X; the left side is ≥ (π(X) − O(1))|A||B|. Split the fractions into
Konyagin's K' and the rest:
 - K': ≤ |K'| |A||B|.
 - Rest: by Cauchy–Schwarz, ≤ (Σ_{x∉K'} |S_A|²)^{1/2} (Σ_{x∈F} |S_{σB}|²)^{1/2}.
   - The A factor gets the large sieve over 3 separated classes: ≤ 3α|A|, with α = N + X⁴/Y.
   - The σB factor gets Parseval only. Injectivity gives Σ_r (σB)_r² ≤ Σ_s B_s², so the sum is ≤ Σ_p U_p(B) + 2|B|Σ n_p(B) ≤ α|B| + κ'|B|²,
     where κ' = |K'| + O(1).
Hence, with κ' ≤ π/4, ab ≲ (α/π)² + (α/π) b. The hypothesis is symmetric under (A, B, σ) ↔ (B, A, σ^{−1}), which gives
ab ≲ (α/π)² + (α/π) a. If ab ≫ (α/π)², the two inequalities force a, b ≲ α/π, a contradiction. So ab ≪ (α/π)² = N^{22/15+o(1)}. ∎
**Barrier (two-set analogue of node-assessment Angle 1).** For σ_p mapping squares mod p² injectively into non-squares (possible
since #squares mod p² ≤ p²/2), A = B = {s² ≤ N} gives |A||B| = N. So any σ-agnostic argument (all Fourier/large-sieve/cluster
arguments above) cannot prove |A||B| ≤ N^{1−ε}. For σ = −id, T3 already gives N log N loglog N, so this barrier is not binding there.
The single-set σ-agnostic barrier is √N (squares); Konyagin's N^{11/15} is the best σ-agnostic upper bound known.
