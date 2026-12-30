# DRAFT (not posted): proof_idea follow-up to note 7313. Needs user approval before posting.

**[PROOF] Pair lemma for (7,4)-free linear 3-graphs. [PROOF, computer-assisted] Improved density bounds.**

**Pair lemma.** Let u, u′ be non-collinear points. Then |N(u)∩N(u′)| ≤ |N(u) Δ N(u′)|.
- For w ∈ N(u)∩N(u′), let x be w's partner on the line uw, and x′ its partner on u′w.
- If x ∼ u′ and x′ ∼ u, the angle at w is closed twice, which is a (7,4).
- The partners x are distinct, so #{w : x ∉ N(u′)} ≤ |N(u)∖N(u′)|. Symmetrically for x′. ∎

Latin form, for two columns:

  #common rows + 2·#common symbols ≤ d_c + d_{c′}, and the same with rows and symbols swapped.

Corollary: two columns share ≤ (n − μ)/2 symbols, where μ = #rows missing both.

**Why it matters.** Every earlier constraint stops at exactly 4/9:
- triangle-decomposable shadow, link density ≤ ¼, cuts, codegree;
- the reason is that the shadow of the "9-class Latin pattern" (6 Latin squares on blocks R_iC_jZ_k, i,j,k distinct)
  satisfies all of them at 4/9.

The pair lemma excludes it, because twins in one class have codeg = deg.

**Results.**
1. **Hand proof, partial Latin squares of order n** (7,4)-free, m cells:

     m ≤ (n/8)[(n+5) + √((n+5)² + 16(n−1)²)] ≈ 0.6404n²,

   and, keeping μ, m ≤ ((7−√33)/2 + o(1))n² ≈ 0.6277n². The previous bound was (2/3)n².
   - Proof sketch: per-row identity Σ_r A_r + σ = m(n+½) − ½Σd_r² − Σd_s², where A_r counts symbols of row r ×
     empty columns of r missing them.
   - Apply the pair corollary to pairs of empty columns of a row: A_r ≥ ((n−d_r−1)/2)(d_r − (n−1)/2) (plus a μ²
     term).
   - The d_r² terms cancel exactly.
2. **Computer-assisted, exact rational certificates** (tripartite / general shadow flag SDP with the pair lemma):
   - partial Latin squares: m ≤ (0.58969 + o(1))n² (5-vertex flags);
   - general linear 3-graphs: d_lin ≤ 0.442338 < 4/9 (6-vertex flags).
3. **Exact equality case.**
   - The Latin bound n(2n+1)/3 holds with equality only at n = 4.
   - No tight general design at n = 21 (SAT).

**Limits.** These are constant-factor improvements of dense BES(7,4), not o(n²).
- Shadow-level flag methods cannot reach o(n²).
- For (6,3), the shadow constraints are satisfied by the triangle-free tripartite graphon R_a∼C_b ⇔ a≠b (a,b ∈ Z₂),
  and likewise for the other two pairs of classes. All pair densities are ½.
