# What Theorem G (f(N) ≫ (ln N lnln N)², lnln-doublekill.md + lnln-propG.md) means for node p1109_dyadic_inverse_sieve (2026-12-24)

> **CORRECTION (2026-12-26).**
> The statement of Theorem G is unchanged, but its proof is now revision 3 (`rev3/`; https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/pull/951). The proof cited here (lnln-doublekill + lnln-propG) has defects D1–D8.

1. [PROOF] **The direction is opposite.** The node is the upper bound (⟺ polylog conjecture, Sidon form; node-assessment.md). Theorem G
   is a lower bound, so it does not advance the node. Known range: (ln N lnln N)² ≪ f(N) ≪ N^{11/15+o(1)} (G is self-checked only).
2. [PROOF sketch] **Consistency with the frozen statement.** The picks are uniform in R_j, with |R_j| ≥ N^{0.97}, so
   P(a₄ = a₁ + a₂ − a₃) ≤ N^{−0.97}. A union bound over m³ triples shows that G's set is Sidon w.h.p. So the Sidon form has the same
   lower bound (ln N lnln N)² = (t ln t)²·O(1), and the node's sizes t^{2k} (k ≥ 3) sit safely above it: no falsification, no tension.
3. [INSTINCT] **The heuristic matches G.** For "random-like" A of size m, the candidate density for one more element is
   ∏_q(1 − |A_q|/q²) ≈ 2^{−π(√m)}·exp(−m·Σ_{q>√m}q^{−2}) = exp(−Θ(√m/ln m)). Requiring N·density ≥ 1 gives m ≲ (ln N lnln N)².
   Clustering A in one class mod q² costs a factor q^{−2} of room against ½, so it never helps for q ≥ 2.
   - ⇒ Natural refined conjecture: **f(N) ≍ (ln N lnln N)².** Theorem G attains its lower half. (Check the literature before claiming
     the conjecture is new; it may be folklore or in Konyagin's paper.)
4. **The obstruction is made precise.** Turning item 3 into an upper bound means sieving [1,N] by the classes −A_q mod q² for q ≲ √m.
   But ∏_{q≤√m} q² = e^{(2+o(1))√m} = N^{Θ(lnln N)} at m ≈ (ln N lnln N)²: beyond the CRT level. The large sieve gives
   L = Ψ(N^{1/4}, √m) = N^{o(1)}, which is useless. This is exactly the H3 obstruction of node-assessment.md, now quantified at the
   conjectured extremal size.
5. **Next step on the node (proposal).** Formulate a precise "beyond-CRT square sieve" hypothesis (SQ):
   - For every A ⊆ [1,N] whose sumset avoids p² for all p, the count #{n ≤ N : n mod q² ∉ −A_q for all q ≤ y} is
     ≤ N^{1+o(1)}·∏_{q≤y}(1 − |A_q|/q²) + (polylog), for y ≤ (log N)^{C}.
   - Prove: (SQ) ⇒ polylog (≈ item 3), i.e. reduce the node to a clean sieve statement.
   - Test (SQ) against the barrier sets: odd squares and B_J (barriers.md). These are structured, with |A_q| tiny at most q. Is (SQ)
     consistent with them? Also test against G's sets.
   - If (SQ) survives the tests, it is the right blocker to post (needs approval). If not, the failure tells which extra structure
     (e.g. Sidon) any upper-bound proof must use.


**Update (row 216):** item 5's (SQ) does not imply polylog (concentrated sets escape), and the T-variant is circular. See
thmR-randommodel.md §4. Item 3's heuristic is now Theorem R(i) in a random model, with a full first-moment proof.

## Update 2026-12-24 (rows 223–226): status of the small-prime route
- SP with threshold log₂N is false (Theorem S, x²+c). The revised SP* has threshold C*·log₂N.
- Local theory complete enough to state:
  - exact local law P5;
  - C₁ = 1/(2log₂(4/3)) ≤ C*_poly ≤ 2 ln 2 for all polynomial families (P2/P3);
  - = C₁ on Case I with 2-transitive or cyclic monodromy (P6).
  Open locally: decomposable f and Case II (numerically ≤ C₁).
- The node ⟸ SP*_C for any C ⟸ (INV-poly): a large antipode-free set at π(y) ≥ C log₂N lies essentially in boundedly many
  polynomial families. Since every family dies by 1.39·log₂N (locally), INV-poly plus the large-prime step (P7-style counting
  inside a family, together with Theorem G's scale) would give polylog.
- Barrier facts (all [PROOF], elementary):
  1. Moments and the large sieve see only k ≲ ln N/ln y primes jointly, so they give at best N^{1−c/lnlnN}.
  2. "|A mod p²| ≤ p²/2" alone cannot beat √N (squares).
  3. Antipode-freeness at p ≡ 3 (4) alone cannot beat √N (squares). Any proof must use every 2-power splitting layer.
  4. Determinant/Stepanov methods need divisibility, while the hypothesis gives only non-divisibility (v_p(a+b) ≤ 1).
- Net: the node is reduced to a small-prime inverse-sieve statement of the same flavour as the (open) inverse large sieve
  conjecture. This is the honest summary to give the planner if asked.
