# Handoff: Erdős #1102 results (property Q, admissible sets, A(x)): ready to pass on

Prepared 2026-12-24 by JasperHuwww's main ProofMesh session for another session, which may forward these results to the
goldbach-proofs-resources toolkit or to the proofmesh.goldbach.tech maintainers.
**Nothing here has been posted anywhere.** #1102 has no ProofMesh task (list_work for L-erdos-p1102 is empty), so the results
have no natural note channel. That is why they are handed off.

## 0. Instructions for the receiving session (read first)
1. **Posting needs the user's explicit approval for each target.** That covers a GitHub issue/PR on goldbach-proofs-resources, an email
   or form to the goldbach.tech maintainers, and anything else. Ask in one final, separate paragraph that names the target. This document
   is a handoff, not an approval.
2. **Post only [PROOF] items as results.** [PROOF|wit] items need their caveat attached verbatim. Never present [HEUR] or [OPEN] items as
   results; they can appear only as clearly labelled conjectures or questions.
3. **Attribution.** Credit "JasperHuwww (ProofMesh member), with Claude". Do not include the user's real name or email unless the user says so.
   Never print, post or ask for the ProofMesh token.
4. **Prior art** (checked 2026-12-23/24, see §4): no overlap found. Re-check arXiv and erdosproblems.com/1102 for anything newer than
   2026-12-24 before posting, and say so in the post.
5. **Full proofs** are in `proofs-propertyQ.md` (a copy of the working notebook). The section names in §2 refer to it. Scripts are in
   `code/`. Run them with `python3 -I`; they need only the standard library and, for some, numpy. The originals live in
   `notes/L-erdos-p1109/` (propertyQ.md, p1102-summary.md, research-log.md rows 134–173).
6. **What the toolkit can and cannot reuse.** These are informal theorems with written proofs. None is formalised in Lean, so for the
   GRH-circle toolkit they are `literature_reference`-type material, not `direct_import`.

## 1. The problem and the known bounds
- A ⊆ ℕ is **admissible** if for every prime p some residue class mod p² contains no element of A.
- A has **property Q** if there are infinitely many n with n + a squarefree for every a ∈ A, a < n.
- A(x) := max |A ∩ [1,x]| over admissible A (OEIS A083544).
- Before this work (van Doorn–Tao, arXiv 2512.01087v2, Acta Arith. 2026):
  - property Q holds if a_j ≥ exp(Cj/log j) infinitely often (their Thm 4);
  - it can fail with a_j ≥ exp(c√(j/log j)) (Thm 6);
  - √x/log x ≪ A(x) − 6x/π² ≪ x^{4/5} (Thm 7).

## 2. Results (statement · tag · proof location)
**Q\* (sufficiency).** If A is admissible and |A ∩ [1,x]| ≤ c(log x)² for arbitrarily large x (c = 1/(200e³) works), then A has
property Q. In particular a_j ≥ exp(C√j) infinitely often suffices.
Regular variant: if a_j − a_{j−1} ≥ a_j^{1/2+δ} and j ≤ cδ²(log a_j)² for all large j, then each gap (a_{j−1}, a_j) contains a good n.
· [PROOF] · §Theorem Q\* / §Proof.
Method: CRT single class mod ∏_{p≤(log x)/5} p², then Brun–Bonferroni on (z, log³x] with EXACT interval counts (no level-of-distribution
input), a relative union bound up to x^{1/20}, and a trivial bound beyond.

**Q† (sharpness).** There is an admissible A ⊆ squarefree numbers without property Q, with |A ∩ [1,x]| ≪ (log x)² for all large x,
i.e. a_j ≥ exp(c√j). · [PROOF] · §Theorem Q†.
Method: blocks B_k ⊆ (x_k/2, x_k], with x_{k+1} = x_k², meeting every nonzero class mod q² for q ≤ (1+ε)log x_k. The primes are put into
groups with ∏q² ≤ x^{1/4}, with a shift chosen per group (deterministic for small primes, a first-moment argument for dyadic groups) and
squarefree lifts. Grouping removes the coupon-collector loglog.

**⇒ Corollary: the property-Q growth threshold among admissible sequences is a_j = exp(Θ(√j)).** (vdT had it between exp(√(j/log j))
and exp(j/log j).) · [PROOF].

**A⁺ (upper bound for A(x)).** A(x) − 6x/π² ≤ (C + o(1))·x^{2/3}/(log x)^{4/3}, C = 27/(2^{1/3}π^{4/3}) ≈ 4.66.
(vdT: x^{4/5}. The simpler Prop. A gives O(x^{2/3}) via Selberg Λ² with exact interval counts.) · [PROOF] · §Theorem A⁺, §Proposition A.
Method: a Rosser-type parity majorant 1[P = 1] ≤ Σ_{d|P, d∈𝒟} μ(d) at level √x. Exact counts N(d) = x/d² + O(1). The surplus T is
bounded by the trivial pair count π(D)²/2, with D ≍ (x log x)^{1/3}. Brute-force check of the majorant: `code/rosser_check.py`
(20000 random cases, 0 violations). Exact-term numerics: `code/rosser_terms.py` (constant 4.55 at x = 10¹², 4.53 at 10¹⁸).

**A′ (lower bound for A(x)).** A(x) − 6x/π² ≥ (12/π² − o(1))√(xk)/log x with k ≍ log x/loglog x, i.e. ≫ √x/√(log x·loglog x).
(vdT: √x/log x.) · [PROOF] · §Proposition A′.
Method: A = {n ≤ x : r² ∤ n for all r ≤ √(x/k)}. For each larger p, one CRT class mod p² is chosen so that its ≤ k points in [1,x] are
each killed by a small square. Walfisz handles the main term.
→ Combined: **√x/√(log x loglog x) ≪ A(x) − 6x/π² ≪ x^{2/3}/(log x)^{4/3}.**

**k-free analogues** (same proofs) · [PROOF, routine adaptations] · §k-free analogues, Remark 3 after A⁺:
- property-Q threshold exp(Θ(j^{1/k}));
- A_k(x) − x/ζ(k) ≪ x^{2/(k+1)}(log x)^{−2k/(k+1)};
- A_k(x) − x/ζ(k) ≫ x^{1/k}k′^{1−1/k}/log x, with k′ ≍ log x/loglog x.

**IR (interval reformulation).** A(x) = max_N #{j ∈ (N, N+x] : p² ∤ j for all p ≤ √x}. · [PROOF, CRT] · §Interval reformulation.

**LH (low-height theorem).** For 0 ≤ N ≤ x^{3/2}, that count is 6x/π² + O(√x + N/x). So any excess ≫ √x needs CRT height ≥ x^{3/2−o(1)}.
· [PROOF] · same section.

**I (rich-point identity).** A_conf = 6x/π² + Σ_{n : P_n > √x} F⁺(P_n) + O(√x), with F⁺(P) = Σ_{m|P, m>√x} μ(m). · [PROOF] ·
§Rich-point identity. Check: `code/richid.py`.

**FF1 (function-field model, degree 1, x = q³).** The maximal excess is ⌊q²/4⌋ − q/2 + O(1) ≍ x^{2/3}. So x^{2/3} is SHARP for arguments
that do not use integrality.
- Upper bound: Mantel. The sieve lines' directions lie on a conic, so the overlap graph is triangle-free.
- Construction: the two rulings of a quadric; differences of degree-1 primes are units.
· [PROOF] · §Function-field toy model. Numerics: `code/ffq.py` (q ≤ 19, construction = hill-climb optimum).

**FF2 / FFd (degree d).** For q ≫ d², the θ = 1/3 overlap obeys M ≪_d x^{2/3 − 1/(9d)}.
· **[PROOF|wit]:** the proof depends on nondegeneracy facts certified by explicit rank witnesses, verified for d = 2, 3, 4 (q = 101) and
d = 5 (q = 1009). A witness mod p lifts to ℚ, so the result holds for all but finitely many q. Scripts: `code/ffrank.py`, `code/ffrank_d.py`.
Caveat to attach verbatim: "proved for d ≤ 5 via machine-found witnesses; general d open".
· §Degree-2 …, §Theorem FFd.

## 3. Not results (do not post as claims)
- [HEUR] Conjecture A\*: A′ is sharp, i.e. A(x) − 6x/π² ≍ √x/√(log x loglog x).
  - Support: best-response search (`code/bestresp.py`) gives ≈ 0.57√x, flat on [8·10³, 8·10⁶].
  - A parameter-free Poisson partial-covering model (`code/model.py`) matches it within 3%.
- [OPEN] Beating x^{2/3} over ℤ ("weak Conjecture K" at θ = 1/3). It reduces [PROOF of reduction] to rarity of simultaneous small relations
  among prime squares, the same object as the 4-cluster (C4) problem behind Konyagin's bound for #1109. So it is at least C4-hard. Lemma P
  numerics: `code/lemmaP.py`.
- [OPEN] The low-height theorem past N = x^{3/2}; the FF degree-d model for q ≲ d².
- Tools shown NOT to beat x^{2/3}: the large sieve (even Zhao's conjectured square-moduli form), Mantel/KST-type counting, and pointwise
  exponential sums. Phrase these as "we observe", not as theorems, except FF1's sharpness, which is proved.

## 4. Prior-art record
Checked as data, with no overlap found for Q\*, Q†, A, A⁺, A′, IR, LH, I, FF1, FF2/FFd:
- van Doorn–Tao arXiv 2512.01087v2 (§§1, 5 read);
- the erdosproblems.com #1102 forum thread (17 comments, 0 proof claims; the user's PDF export, 2026-12-23), plus the #1103 thread;
- the erdosproblems.ai wiki entry E1102;
- github.com/OurGoldbachProofs (34 repos, full-text search);
- Y. Zhang's Zenodo 24711180, which concerns #1109's infinite-sequence lower bound, NOT these.
Related but distinct: the greedy-sequence bound a_m ≤ exp(C√m) for #1103/#1109 (posted as ProofMesh note 7314; earlier unverified
claim attributed to "Xiyu Hu" in the GitHub Svyable/erdos-1103 README). Do not mix it into a #1102 post.

## 5. Suggested shape for a post (if approved)
- **Title:** "Erdős #1102: property-Q threshold is exp(Θ(√j)); A(x) − 6x/π² between √x/√(log x loglog x) and x^{2/3}/(log x)^{4/3}".
- **Body:**
  - §1 definitions and the vdT baseline;
  - the five headline statements (Q\*, Q†, corollary, A⁺, A′), each with its tag and a 3–5 line proof idea from §2;
  - the IR/LH/FF1 structural results as a short list;
  - Conjecture A\* labelled as a conjecture;
  - a link to or attachment of `proofs-propertyQ.md`.
- **For the toolkit repo:** an issue or a docs PR under a literature/notes area, as `literature_reference`. State clearly that it is not
  Lean-formalised and not refereed.
- **For the goldbach.tech maintainers:** a short cover note. #1102 has no ProofMesh task; Q\*/Q† and A⁺ could seed one; the Selberg-Λ²
  Prop. A (x^{2/3}) is the most Lean-friendly piece.
