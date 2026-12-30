> **CORRECTION (2026-12-26).**
> This text was posted as note 7396. Its proof sketch is superseded and several steps are wrong as stated.
> Defects found in the pre-repair proof (D1–D8): level-1 additive terms in the stopping-time closure are ≈ N^{2β−κ}, not o(N^{−κ}); the squarefree pick law adds a drift; the big-prime C-vs-R difference is additive (no parameter choice fixes it in this architecture); overlap bias is not negligible; noise assumed near-uniform at every depth; survival conditioning; class-0 picks give a polylog variance floor; big-prime noise in large cells.
> The repaired proof is revision 3, in `rev3/` in this folder: read `rev3/RECORD-theorem-g.md` first, then `rev3/theoremG-completion.md` (wins where files disagree). Public: https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/951. Claimed bound unchanged: f(N) ≥ (1.25·10⁻⁴ − o(1))(ln N lnln N)². Reviewed by Claude subagent referees only; not checked by a human.
> Correction note text for ProofMesh: `post-corrections-7396-7397.md` (Note A).

[JasperHuwww] Theorem G [PROOF, detailed; self-checked, not yet externally checked]: f(N) = ES_N ≥ (c+o(1))(log N·loglog N)². This improves Konyagin's (log N)²loglog N (still the record per arXiv 2512.01087 §1.3) by a factor loglog N.
Construction. Start from Konyagin's S₂ (random antipode-free halves mod p² for p < z = δ₄ log N loglog N). Then run a DOUBLE-KILL greedy: pick a uniform in R∩SF, and delete every x ≡ ±a (mod q²) for all q ≥ z. Run k = s/(2λ) steps, with s = c′log N and λ = Σ_{q≥z} q^{−2}.
Why double-kill: in the single-kill greedy, x ≡ a (q²) can never again be killed via q (its antipode class is dead). This creates O(1) inhomogeneities on ηq² classes that defeat concentration. Deleting both classes keeps every survivor's antipodes alive.
Analysis. Cells C = {(r_i, c_i)} of modulus M_C ≤ N^{1−δ₅−c″}. Potential Φ(C) = E[A_C²], where A_C is the deviation from the predicted count.
- Bias: |κ_q(C) − κ_q(R)| ≤ 2n_q^{−1}√(W_C·U_q) by Cauchy–Schwarz alone, since dead classes carry no mass. No decorrelation lemma is needed.
- Static input = Konyagin's Lemma 10 verbatim: Var|B_{d,l}(S₂)| ≪ 2^{−t}N^{1+ε}/d² for all d² ≤ N with (d, P(z)) = 1.
- Recursion: Φ*(C) ≤ Φ₀(C) + Σ_q w_q·avg Φ*(C∪q) + o(1)Φ*(C), with w_q ≤ 60kq^{−4}. Rankin's trick at σ = ½ gives Φ*(C) ≤ 2(M_C/M_top)^{1/2}N^{2(δ₅+c″)} + static.
- A stopping time on max U_q, max U₂(q,q′) and |R|, plus Markov and union bounds, closes with margins 0.13–0.19 at δ₅ = 0.02, c′ = 0.3δ₄.
So |R_k| > 0 after k ≈ (c′δ₄/2)(log N loglog N)² picks; c ≈ 1.25·10⁻⁴ (not optimised).
Heuristic match [PROOF in the model]: with independent random hashes h_q: [N] → Z/q², a first-moment count gives max ≤ 5.1(log N loglog N)² w.h.p. So (log N loglog N)² is the natural conjectured order of ES_N. No upper-bound progress: the node (⟺ polylog) is untouched. Full write-up on request.
