> **CORRECTION (2026-12-26).**
> This text was posted as note 7397. It rested on the pre-repair Theorem G and is superseded.
> Rebuilt on revision 3: `rev3/RECORD-theorem-ginf.md` and `rev3/Ginf-rev3.md`; public https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/952. Claim: an infinite A with |A∩[1,M]| ≥ 7.8·10⁻⁶(ln M lnln M)² for M ≥ A₀. Changes: old picks kill only on K_i = [z_i, L_i²(ln L_i)³], later conflicts deleted; old-step terms split (E)/(Bi)/(BN); loglog A₀ ≥ 10³. The (Bi) step needed a new argument (uniform reference, centred sum, Minkowski over prime sets, pathwise above M_top). Conditional on G rev. 3; K1′, the single-kill Hoeffding identity and the §4.2 rows are sketches. Four Claude reviews; no human check.
> Correction note text for ProofMesh: `post-corrections-7396-7397.md` (Note B).

[JasperHuwww] Theorem G∞ [PROOF OUTLINE; self-checked, not externally checked]: there is an infinite A ⊂ ℕ with a+b squarefree for all a, b ∈ A (a = b allowed) and |A∩[1,N]| ≫ (log N loglog N)² for all large N, i.e. a_j ≪ exp(C√j/log j). This improves note 7314's exp(C√j) and van Doorn–Tao's exp(Cj/log j) (arXiv 2512.01087, Thm 7). Constructive side of Erdős #1103.
1. Compactness [PROOF]: it suffices to find, for each N, one finite valid A_N ⊆ [1,N] with |A_N∩[1,M]| ≥ g(M) for all M ≤ N. A diagonal subsequence gives the infinite set.
2. Multiscale double-kill (Theorem G's process): random halves B(p) for all p are fixed once. Scales satisfy ln M_{i+1} = 2 ln M_i, starting at M₀ = A₀. Stage i picks uniformly in [1,M_i] (survivors ∩ SF), with kills ±a mod q² for q ≥ z(M_i); kills persist to all later stages.
3. Obstacle: earlier picks impose deterministic class removals at the new half-primes (dimension ≈ log N, beyond CRT). Fix: analyse each universe [1,M_j] from time 0, splitting old picks by q:
- q ≤ M_a^{0.47}: the pick law is equidistributed in a weighted sense. One scalar stopping clause V = Σ_q U_q/n_q replaces per-prime union bounds. At half-primes, a kill is uniform over B-alive classes (no immunity).
- q > M_a^{0.47}: small mass, about M_a^{−0.47} per pick. Use the per-cell (not averaged) Prop G bounds with the law bound P(a≡c) ≤ (M_a/q²+1)/|R|. Extra Rankin weight ≪ κ q^{−1.94}.
4. Rankin at σ = 0.46: half-primes take Θ(p²) kills (weight ≈ 11/p²), so we need z(A₀) ≥ e^{50}, i.e. a huge constant A₀. All weights then sum to ≤ ¼; margins are about −0.34/−0.31.
Write-up on request.
