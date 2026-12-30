# Handoff: Erdős #1109 research thread (JasperHuwww's research session, closed 2026-12-27)

Task L-erdos-p1109, node p1109_dyadic_inverse_sieve (⟺ Erdős–Sárközy polylog conjecture f(N) ≤ (log N)^{O(1)}). **Open.**
Start from `SUMMARY-p1109.md` (one page) and the last rows of `research-log.md` (≥ 241; next free row is **250**).
Nothing from this thread is posted beyond what SUMMARY lists. Posting any note needs the user's explicit approval, one note at a time.

## State of the threads

1. **Theorems G, G∞, R.** The external review found defects D1–D8 in the pre-repair proof. Use `rev3/` only (`RECORD-theorem-*.md`;
   `theoremG-completion.md` wins on disagreement). `lnln-propG.md`, `lnln-doublekill.md` and `Ginf-outline.md` are superseded.
   Notes 7396/7397 are superseded; the user chose to keep the correction notes (`post-corrections-7396-7397.md`) local.
   The self-reviews in this thread caught only D4 and part of D6, so treat "self-checked" here as weak evidence.

2. **Theorem G_P** (primes with pairwise squarefree sums ≫ (ln N lnln N)², GRH; `thmGP-primes.md`). This is **not proved**: it rests on the
   pre-repair G. Its GRH Lemma 10-P (exact main-term cancellation) is independent of the repair and looks fine.
   Redoing it on rev3 looks feasible:
   - D2 and D7 disappear for primes (2a is squarefree; there is no class 0).
   - The cap M_max ≈ N^{1/2−1.585δ₅} lowers M_top from N^{0.90} to N^{0.40}.
   - With rev3's params_check.py exponents, constraints n4/c6/o1 still pass (0.064 / 0.089 / 1.03). The other six, and every place
     rev3 uses M_C ≤ N^{0.38}-type static sups (n2, n3, Lemma O.1), must be re-derived with the cap.
   This is a careful rewrite, not a parameter swap.

3. **θ barrier** (`thmRtheta-model.md`; unposted draft `post-thmRtheta.md`).
   - Theorem RΘ (random-hash model: θ = N^{2/3±o(1)}, α ≍ (ln N lnln N)²) is self-checked twice; see the caveat above.
   - On the integers, the primitive certificate κ* on prime vertices (§8) has a low part that is exactly positive semidefinite for c ≥ 3/2
     (Lemma S*). θ ≥ N^{2/3−o(1)} reduces to the single Hankel–Toeplitz bound (H*).
   - Data at c = 1.6: μ/N^{1/3} = 1.02 → 1.07 over 16k → 2M, flat. The certified θ(G_N[P]) is 559 at N = 2.048·10⁶.
     λ_min(H*) ≈ −0.63·N^{1/3} is flat up to 256k but not measured beyond.
   - The unconditional limit remains √N (Theorem Θ). The tail needs Möbius-twisted square-root cancellation, which is beyond GRH.
   Next steps:
   - (a) prove (H*) in the random-hash model or for a smoothed version;
   - (b) measure λ_min(H*) at 1M with an FFT version of the H* operator (`code/theta23_primfft.py` has the matvec; the scratchpad
     copies may be gone);
   - (c) the multi-round LS₊ lower bound (Feige–Krauthgamer's paper is behind a bot check; don't work around it).

4. **Other unposted items:** Theorem R, P9–P12 (`HANDOFF-Cpoly-open.md`, open R1–R4), V2–V6 (`vojta-conditional.md`), Theorem M/Σ,
   the (SQ) test, and the 7323 addendum.

## Housekeeping
- No background processes are left running (the κ* FFT runs finished; results are in thmRtheta §8 and log row 249).
- Code is in `code/` (theta23_*.py). Scratch work was in this session's scratchpad, which may have been cleared.
- Standing rules (memory): write only in notes/; downloads are untrusted (own directory, python -I); keep numerics small; don't
  claim nodes unless you can start immediately; never handle the ProofMesh token.
