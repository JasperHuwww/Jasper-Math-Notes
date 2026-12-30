# Erdős #1109 / node p1109_dyadic_inverse_sieve: digest of PROVEN results (JasperHuwww, updated 2026-12-23, rows to 147)
Full proofs are in barriers.md (Theorems), node-assessment.md (equivalence) and literature-and-toys.md (SF-Ostmann). The exploration
history is in research-log.md (rows 1-70). Nothing here has been posted to ProofMesh. Tags: [PROOF] = full proof in the notes;
[PROOF|X] = proof given the cited classical theorem X.

## A. Status of the node
- [PROOF] The node ⟺ the Erdős–Sárközy polylog conjecture (Sidon form). Hypotheses H2-H6 are automatic under ¬conclusion via the verified
  cluster lemmas (the constant 7196 = 514·14).
- [PROOF] Necessity of special primes (Thms 2-3). Necessary ≠ sufficient (Thm 4, counterexample family with F ≫ N^{5/6}).

## B. Barriers (what any proof must overcome)
- Thm 1 [PROOF]: occupancy-only methods stop at √N/2 (odd squares).
- Thms 2-3 [PROOF; Thm 3 |GRH or BLT]: 2-power families q^{2^J} force the use of primes ≡ 1 mod 2^{J+1} for all J ≲ ln N/lnln N.
- Thm 6 [PROOF|large sieve]: below the level (∏_{p≤z} p ≤ N^{1/4}) the problem is solved up to a factor 2, at size ≍ N·2^{-π(z)}.
  Polylog lives beyond the level.
- Dimension-zero sieve (log row 39): Σ1/p^2 < ∞ caps the in-level sieve mass at N^{O(1/lnln N)}. Unlike the first-digit (prime) analogue,
  the sieve dimension is 0.

## C. Positive results: structured sets obey the conjecture (Theorem 8)
Let A ⊆ [1,N] with A+A squarefree.
- (a) [PROOF|large sieve; Lean-friendly via the verified p1109_large_sieve_variance] If A ⊆ AP of length L and |A| ≥ L/K, then L ≤ (1+o(1))(ln N)^4.
- (d) [PROOF|Freiman 3k-4] If |A+A| ≤ (3-ε)|A|, then |A| ≤ (1/(2ε)+o(1))(ln N)^2. Sharp for APs: a full AP needs L ≤ ½(ln N)^2.
- (e) [PROOF|Baier–Zhao square-moduli large sieve, statement checked against the source] If A ⊆ AP of length L and |A| ≥ L^{1-θ} with
  θ < 1/5, then L ≤ (2 ln N)^{2/(1-θ)+o(1)}. Dense AP subsets have the conjectured exponent 2. It uses one dyadic block of primes,
  so SS(δ) holds in this regime.
- (e') [PROOF] Same as (e) with ln N replaced by ln d: near-dense AP pieces force a primorial-like difference.
- (c') [PROOF|Freiman] If |A+A| ≤ K|A|, then |A| ≤ (ln N)^{2K-2+o(1)}.
- Cor 8' [PROOF|Konyagin's square sieve]: |A ∩ P| ≤ |P|^{11/15+o(1)} for every AP P of length ≥ (ln N)^C (uniform in the difference).
- So a counterexample must be AP-sparse with unbounded doubling. Small exact extremal sets (N ≤ 400, matching OEIS A392164) are CRT
  half-patterns with doubling growing like 2^{rank}.

## C'. Infinite sequences (Erdős #1103-type growth)
- Thm 9 [PROOF, elementary]: the greedy sequence with squarefree pairwise sums has a_j ≤ exp(O(√j)), i.e. A(x) ≫ (ln x)^2 for all large x.
  This improves van Doorn–Tao's proven exp(O(j/log j)); they expect exp(O(√(j/log j))). Ingredients: exact CRT for p ≤ √(2m),
  Brun's pure sieve for medium p, Konyagin's relative union bound for large p. (A(x) ≫ (ln x)^2 was already claimed, unverified,
  by "Xiyu Hu" per the GitHub Svyable/erdos-1103 README.)
- Thm 10 [PROOF, self-contained, 2026-12-23]: an infinite sequence with A(x) ≫ (ln x)^2 lnln x, i.e. a_j ≪ exp(O(√(j/log j))). This is
  van Doorn–Tao's "likely" statement.
  Key new lemma RS: the random odd sign weights ∏(1+ε_p)/2 over p < α ln x lnln x have level of distribution x^{1/20} in classes mod d^2
  (oddness kills complete sums; orthogonality across T; diagonal pair count).
  Stages x_k = x_{k-1}^2, B_p = {0} ∪ −A_prev at all primes with realized densities; the good events depend only on ε, and a union bound
  over k finishes. Also a short proof of Konyagin's (ln N)^2 lnln N.
- PRIOR ART (row 147): Thm 10's statement was claimed earlier by Y. Zhang, Zenodo 24711180 (2026-12-01, unrefereed), so Thm 10 is an
  independent route, not a first. Note 7323 needs an attribution addendum (approval pending).
- Thm 9 posted to the planner as note 7314 (2026-12-23, user-approved). Thm 10 not posted.

## D. Reformulations
- SS(δ) single-scale conjecture: implies the node and passes all barriers. It is proven for near-dense AP subsets (C(e)).
- Sign-function form: f(N) = max over odd sign functions ε_p on (Z/p^2)\{0} of #{n ≤ N : ε_p(n) = +1 ∀p}.

## D'. Refined conjecture [INSTINCT, log row 49]
f(N) ≍ (ln N·lnln N)^2. A first-moment count and a random-greedy heuristic agree. Konyagin's (ln N)^2 lnln N loses exactly
one lnln N, to Brun's truncation K ≲ ln N/lnln N. Small data fits this normalisation best (0.16-0.24).
The greedy INFINITE sequence (code/greedy_inf.py) has 316 terms ≤ 10^6 (f(10^6) ≥ 316). Its normalised count is 0.14 → 0.24, the same law.
The heuristic a_j ≈ exp(C√j/log j) for infinite sequences (row 51) retracts row 48.

## D''. SDP view (log row 74)
- f(N) = α(G_N), where G_N is the non-squarefree-sum graph. Lovász θ(G_N) equals f(N) exactly for N ≤ 200 and stays within ~19% up to
  N = 2000 (θ(2000) = 64.1 vs f = 54).
- [PROOF] In the full CRT model θ = α (co-normal product of perfect matchings); the interval [1,N] is the only source of the gap.
- [PROOF] θ ≥ the fractional sign-function value F(N).
- The Hankel-only certificate θ_H is weaker, and its gap grows (1.34 f at N = 800).
- UPDATE (rows 75-77). Both known upper-bound methods are θ-bounds:
  - [PROOF] Erdős–Sárközy's large sieve gives θ ≤ N^{3/4+o(1)};
  - [PROOF] Konyagin's BR_N kernel gives θ ≤ N^{11/15+o(1)}.
  Numerically θ(G_N) ≈ 0.40·N^{2/3}, flat to ±1% for N = 400…3000. Also θ(Ḡ) ≈ ω(G) ≈ 0.5·N^{1/3} and θ(G)θ(Ḡ) ≈ |V|.
  θ-barrier conjecture: θ ≍ N^{2/3}. Then no θ-bounding (Fourier/SDP level-1) argument can beat N^{2/3}, and polylog needs integrality
  or combinatorial structure.

- UPDATE (rows 83-93, 2026-12-23). Posted as note 7324 (θ-barrier) and note 7323 (Thm 10).
  - Konyagin 2004 itself defines BR_N and proves ES_N ≤ BR_{2N} (his Prop. 1). His 11/15 is a large sieve for prime-square moduli in
    set form, with Bombieri–Zannier counting of 4-clusters of fractions a/p²: at most Y⁴ in windows Y/X⁴ (row 92).
  - [PROOF of bookkeeping] With k-cluster counts C_k(Y) the same method gives Z ≤ N/X + kX³/Y subject to C_k(Y) ≤ X/2. The heuristic
    C_k ≈ X³(Y/X)^{k−1} gives the exponents 2k/(3k−1): 3/4 (k = 3), 8/11 (k = 4), 5/7, … → 2/3. So the large-sieve family tops out
    exactly at the θ/BR barrier N^{2/3} (row 93).
  - Conjecture C4 [INSTINCT, strong numerics]: 4-clusters ≪ X^ε Y³ for Y ≤ X^{1/2}. At X = 400 there are 0 clusters for Y ≤ 20 and
    12 at Y = 89, against Y⁴ ≈ 6·10⁷. This would give ES_N, BR_N ≪ N^{8/11+ε}. Unproved; three failed routes are in row 93.
  - [PROOF] Explicit BR-dual certificate K̂(n) = φ(n/L)Σ_{d≤D, d²|n} c_d, with K(x) = Σ_q F(rad q)Σ*_a Φ(x + a/q) (row 91).
    Zhao's square-moduli conjecture ⇒ BR_N, θ, f ≪ N^{2/3+ε}. Unconditional Baier–Zhao gives only 3/4.
  - DATA: BR_N/N^{2/3} = 0.60–0.64 (N ≤ 2000, SOCP), with ~99.5% nonnegative optimal coefficients. The function-field θ is also
    ≈ 0.76|V|^{2/3} (F_3[T]). Branched θ is tight after fixing halves at 2–4 small primes (rows 81-82), but only because branches are tiny and sparse; they are not perfect (an induced C7 occurs; row 100). Small-prime core data in row 83.

  - Rows 95-97 (function fields and k-free):
    - [PROOF] The k-free barrier is N^{k/(k+1)} (BR via the L¹ of the k-free exponential sum).
    - [PROOF] In F_q[t]: BR_FF ≫ N^{2/3}/n^{3/2}; with the Zhao-type large sieve of Bag–Baier–Chakraborty–Lynch (arXiv 2612.04734,
      unrefereed) also BR_FF, ES_FF ≪ N^{2/3+ε}. This would restore Baier–Bansal–Singh's withdrawn Thm 1.5 for odd q. So in F_q[t]
      the large sieve reaches the barrier.
    - [PROOF] In characteristic p, f_FF ≥ ((q−1)/2)q^{⌈n/p⌉} ≥ N^{1/p}: take {ct + h^p}, whose pairwise sums have constant derivative.
      So the polylog conjecture is FALSE over F_q[t]. The derivative has no analogue over Z.

  - Rows 99-101:
    - C4 is a third-moment (energy) bound for w²/u mod p², i.e. for modular square roots; known improvements are conditional.
    - Z has "no derivative" made precise: in Teichmüller coordinates antipodes are (x,y) ↔ (−x,−y). F_q[t] has a single global
      derivation that kills a subspace; Z has only unrelated local p-derivations δ_p.
    - The branch-θ tightness of rows 81-82 is a sparsity artifact (row 100).
  - Draft addendum 6 (unposted; needs approval): the sharpened barrier (Konyagin = cluster counting; Zhao ⇒ 2/3; function fields).

## E. A new Goldbach-type sibling: SF-Ostmann (is the set of squarefree numbers asymptotically A+B?)
- SF1 [PROOF]: no decomposition with a finite summand.
- SF2 [PROOF|squarefree in APs]: both summands satisfy A(x), B(x) ≥ c ln x.
- Local structure [PROOF]: T_p + U_p = (Z/p^2)\{0} at every p.
- Heuristic [INSTINCT, row 55]: likely no decomposition. The large sieve provably cannot decide it (it only gives A(x)B(x) ≤ x^{3/2}).
- Not found in the literature (searched 2026-12-24).
- UPDATE (row 128) [PROOF|T1]: if (A+B) Δ SF is finite, delete the elements ≤ max(E) from A and B to get A'+B' ⊆ SF. Then T1 gives
  A(x)B(x) ≪ x^{22/15+o(1)}, improving the large sieve's x^{3/2}; covering forces A(x)B(x) ≥ (6/π² − o(1))x. The k-free Ostmann
  analogue gives x^{2e_k}. Still no contradiction.

## E'. Primes with pairwise squarefree sums (Goldbach-type crossover; literature-and-toys §6)
- Thm P1 [PROOF, unconditional]: ≫ ln N (lnln N)^2 primes ≤ N with all pairwise sums squarefree (random halves + Brun–Titchmarsh +
  alteration). (Supersedes Thm P0 [PROOF|GRH], ≥ (1/16-o(1)) ln N lnln N.)
- Thm P' [PROOF|GRH, a theorem in the cluster] (2026-12-23): ≫ (ln N)^2 lnln N primes ≤ N with pairwise squarefree sums, plus an
  infinite prime version with ≫ (ln x)^2 lnln x. Via Lemma RS-P (complete sums over unit classes vanish by oddness, GRH per class).
  Unconditionally blocked: Brun needs savings exp(−c ln x/lnln x), beyond BV/BDH.
- Thm P∞ [PROOF sketch|GRH]: an infinite sequence of primes with squarefree pairwise sums and p_j ≤ exp(O(√j)).

## E''. Character halves (GRH bridge; literature-and-toys §8)
- Lemma CH1 [PROOF]: for odd p, the character χ_p of order 2^{v_2(p-1)} is odd. So {χ_p ∈ half of μ_{2^v}} is an explicit antipodal-free half
  (antipodal-free even mod p), with coefficient mass O(1 + v_2(p-1)).
- Prop CH2 [PROOF | explicit GRH character-sum bound]: intersections of these halves over p ≤ y (π(y) ≤ τ ln N) are equidistributed
  in classes mod d^2 BEYOND the CRT level.
- Consequences [sketches | GRH]: a deterministic Konyagin construction; Thm 10 with fixed explicit halves (no dependence issue).
- It also explains the 2^J-power barrier (Thms 2-3) by v_2(p-1).

## G. k-free sums: Konyagin + Heath-Brown (kfree-konyagin.md, log rows 102-106)
- Thm KF [PROOF sketch, checked]: if every sum a+a' (a, a' ∈ A ⊆ [1,N]) is k-free, then |A| ≪ N^{1−4/(8k−1+2/k²)+ε}.
  - For k = 3 this is N^{0.8278}, against the large sieve's N^{5/6}. It beats 1−1/(2k) for every k ≥ 3.
  - The 3-cluster variant is better for k ≥ 8.
  - Novelty is likely (van Doorn–Tao and the #1103 forum give only the large sieve); Sárközy 1992 (row 133) gives only the large-sieve level N^{1−1/(2k)} for M = {p^k}.
- Thm KF3 [PROOF sketch, LIT ingredients] (row 107): cubefree sums give |A| ≪ N^{14/17+o(1)} = N^{0.8235}. More generally
  N^{1−3/(6k−1)+o(1)} for 3 | k or 4 | k.
  - The 3-cluster curves Ax³+By³+Cz³ = 0 have genus 1 with j = 0 and CM.
  - Ingredients: Lang's height bound (Voutier–Yabuta) and the (1−ω)-descent rank bound 4ω(3D')+O(1) over Q(ω). Mordell–Weil
    packing then gives a 3-cluster count ≤ Y^{3+o(1)}.
- C4 data to X = 3200 (row 102): actual/random-model ≈ 2.5, stable. For k = 3 the random model also holds (row 105).
  The random model would give N^{4k/(4k+3)}.
- C4 dual form (row 106): it counts prime 4-tuples whose squares satisfy two independent relations with |v||v'| ≲ Y.
  Second-moment methods are blocked: the diagonal V³X² dominates the off-diagonal V⁶.

## H. Literature update (row 115, 2026-12-23)
- Claimed Vojta (OpenAI, openai/math, 2026-12-12; unrefereed) ⇒ Zhao's conjecture for all power moduli (MewBeyond/radical-large-sieve
  Cor 2; unrefereed) ⇒ ES_N, BR_N, θ(G_N) ≪ N^{2/3+ε}, and ES^{(k)} ≪ N^{k/(k+1)+ε}. If both stand, the record moves 11/15 → 2/3,
  exactly the θ-barrier.
- Baier–Corrigan–Lynch–Zhao 2611.38704: square moduli Q^ε(Q³ + N + Q^{3/2}N^{5/8}). This does not improve ES_N.
  [PROOF] No pointwise local-density bound can beat 3/4 for ES_N; set-form treatment of clustered fractions is needed.
- Yi Yu (Zenodo 25064267 / 25094160 / 25101048, Dec 2026): Zhao ⇒ 2/3 (overlaps note 7328 item 3); four-prime-square pattern
  counts (= our 4-clusters); a conditional 19/26. No k-free / elliptic-curve / Vojta content.

- Yu v7 (Zenodo 25101048), read in row 123: the residual-mean hypothesis with saving Y^θ gives N^{(11−3θ)/(15−4θ)}, so 19/26 at θ = 1/2.
  Our C4 is exactly θ = 1 (8/11). Yu shows that relaxing two denominators to arbitrary integers realises ≫ Y⁴/log Y patterns, so any
  θ > 0 must use the prime-square structure of all four moduli.

## I. Negative / limit results, rows 119-122
- [PROOF] H6 (the node's inverse-sieve hypothesis) cannot be falsified by quadratic f: degenerate f are excluded, and nondegenerate f
  give bounded-degree graphs, so the large sieve already gives |S| ≲ 2L/|P|. The node is not vacuous.
- The halves + sieve paradigm (Konyagin / Thm 10) is capped at (log N)² loglog N; its level need is only x^{0.01}, so GRH cannot lift it.
  A level-free κ ≍ log x sieve would give at most one more loglog.
- [PROOF of obstruction] Thm B for 3∤k, 4∤k: uniform Mordell reduces it to rank bounds, but the (1−ζ)-descent sees class groups of
  Q(ζ_k, (B/A)^{1/k}). This is open.

## J. Two-set version (twoset.md, rows 124-125)
- [PROOF|Konyagin cluster count] T1: if a + b is squarefree for all a ∈ A, b ∈ B, then |A||B| ≪ N^{22/15+o(1)}
  (Erdős–Sárközy: N^{3/2+ε}). The k-free analogue is N^{2e_k}, e.g. N^{28/17} for cubefree. Novelty unverified.
- [PROOF] T2: a robust form. Above that threshold, pairs with p² | a+b for p ∼ X occur at random-order frequency at every scale X
  in a window.
- [PROOF] T3: |A||B| ≫ N log N loglog N is attainable. The dense-B regime is a prime-square inverse-sieve problem.
- Novelty (rows 129, 133): the prior two-set record is G. N. Sárközy 1992: |A||B| ≤ 4N²/k² for k coprime moduli ≤ √N, near-optimal
  in that generality, i.e. N^{3/2} log² for prime squares. T1 improves it via the square structure (Konyagin's clusters). Novelty likely.
- [PROOF] Theorem Σ (row 131): the same N^{22/15} holds for any injective forbidden relations a ≢ σ_p(b) (mod p²). This includes
  ab+1 (Gyarmati) and supersedes Theorem M's max term. σ-agnostic barrier: squares with σ_p: Sq → non-Sq give |A||B| = N.
- [PROOF sketch] Theorem M (row 130), for ab+1 squarefree: |A||B| ≪ N^{22/15} + N^{11/15}·max(|A|,|B|). The single-set version
  gives N^{11/15} (large sieve: 3/4). Gyarmati 2002 was not seen.
- C4 structure (rows 126-127): the small-X excess comes from low-height families (split quadrics, prime squares in AP), which are
  O(Y² polylog). Lemma R (Y³T² + Y²T⁴) is Yu's restriction with general T.

## K. Erdős #1102 / property Q (propertyQ.md, row 134)
- [PROOF] Theorem Q*: admissible A with a_j ≥ exp(C√j) for infinitely many j has property Q. This improves van Doorn–Tao's Thm 4
  (exp(Cj/log j)) to within √log j in the exponent of their counterexample exp(c√(j/log j)). The regular variant needs a gap of
  only a_j^{1/2+δ}.
- [PROOF] Theorem Q† (row 135): an admissible A ⊆ SF without Q and with a_j ≥ exp(c√j), improving vdT's Thm 6 (exp(c√(j/log j))).
  So the threshold is exp(Θ(√j)), RESOLVED up to constants. The technique is grouped CRT covering blocks.
- [PROOF] Prop A (row 136): A(x) − 6x/π² ≪ x^{2/3} by Selberg's Λ² sieve (vdT: x^{4/5}). Prop A′ (row 138): lower bound ≫ √x/√(log x loglog x)
  (vdT: √x/log x), using A = {no small square factor}, admissible by CRT covering.
- [PROOF] Theorem A⁺ (row 173): A(x) − 6x/π² ≤ (4.66 + o(1)) x^{2/3}/(log x)^{4/3}, via a Rosser-type parity majorant (odd prefixes ≤ √x) plus the trivial pair count. k-free: x^{2/(k+1)}(log x)^{−2k/(k+1)}.
- [PROOF] Rich-point identity (row 158): |A| = 6x/π² + Σ_{P_n>√x} F⁺(P_n) + O(√x), F⁺(P) = Σ_{m|P, m>√x} μ(m). The excess is a weighted count of beyond-√x coincidences, and the x^{2/3} barrier is the trivial coincidence count among primes ≈ x^{1/3}. [HEURISTIC + numerics] (rows 155–160): best-response excess ≈ 0.57√x, flat on [8e3, 8e6], reproduced within ~3% by a parameter-free Poisson partial-covering model that decays like √x/√(log x loglog x) (Conjecture A*). Coincidence budget K_θ: M_Y ≲ (2θ/(4θ−1)) L_Y, matching the optimiser within ~10% for θ ∈ [1/3, 0.455].
- [PROOF] Interval reformulation + low-height theorem (row 162): A(x) = max_N #{j ∈ (N,N+x] : p² ∤ j ∀p ≤ √x}; for N ≤ x^{3/2} the excess is ≪ √x + N/x. [PROOF of reduction] 3-star route to weak K below x^{2/3} via Lemma M (rows 163–165; Lemma M open, needs r ≥ 5).
- [PROOF] Function-field degree-1 model: max excess = ⌊q²/4⌋ − q/2 + O(1) ≍ x^{2/3} (Mantel + two rulings of a quadric). So x^{2/3} is sharp without integrality; any improvement over Z must use that differences of primes are not units (rows 166–167).
- [PROOF + machine witnesses] Theorem FF2 (row 169): in the degree-2 function-field model, the θ = 1/3 overlap obeys M ≪ L^{11/6} ≈ x^{11/18}, beating x^{2/3} (3-stars + linear algebra + Schwarz–Zippel). The Z analogue reduces to Lemma P (a degree-loss-free hypersurface count).
- [PROOF given witnesses, d ≤ 5] Theorem FFd (row 171): degree-d FF model, M ≪_d x^{2/3−1/(9d)} for q ≫ d². [analysis, row 172] Over Z, every route to Lemma M/P needs rarity of simultaneous small relations among prime squares, the object behind #1109's C4: #1102 below x^{2/3} and #1109 below N^{2/3} hit the same wall.
- k-free analogue (remark): the property-Q threshold becomes exp(Θ(j^{1/k})), by the same proofs with p^k.
  Not posted; #1102 is not a ProofMesh task (checked: list_work L-erdos-p1102 is empty).

## L. Theorem Θ: proved half of the θ-barrier (thetaLB-writeup.md, row 193, 2026-12-24)
- [PROOF] θ(G_N), θ′(G_N) ≫ (N/log N)^{1/2}. Pruned product kernel X = Σ_T prune(∘_{p∈T}(S_p − H_p)). It is exactly 0 on edges, entrywise ≥ 0,
  and tr X ≪ N^{3/2}√log N.
- No θ/θ′-bounding method (SDP, LP, Hankel, large sieve, Konyagin BR) can prove f(N) ≤ N^{1/2−ε}. The conjectured exponent 2/3 (note 7324) stays
  open: it needs block kernels with major-arc control of Σ e(αkp²). k-free: θ ≫ N^{1−1/k−o(1)}.
- Also row 194: Konyagin's lower bound + lnln reduces to a random-sieve uniformity lemma (not proved).
- Posting: draft post-thetaLB.md, unposted.

- Rows 196–199 (2026-12-24, later):
  - [PROOF] Off the diagonal the Θ kernel is M = μ²(i+j)·τ_□(i−j). A uniform diagonal beats pruning numerically (bound 168 at N = 32000).
  - REFUTED: the apparent λ_min(M) ≈ −1.2N^{1/3} (N ≤ 32000) is a small-N effect. The 2-adic vector (−1)^{(i−1)/4} gives Rayleigh
    ≈ −0.12√N (N ≤ 128000), so this kernel certifies only O(√N) with any diagonal.
  - Principle [heuristic + DATA]: every kernel μ²(i+j)·K(i−j) with Toeplitz PD K is capped near √N (periodic obstruction vectors).
    The N^{2/3} θ-optimum must be non-Toeplitz×Hankel.
  - Cor SD [PROOF | AP-dense + Freiman–Chang]: \|A+A\| ≤ K\|A\| and A+A ⊆ SF ⇒ \|A\| ≤ (ln N)^{4(K−1)+o(1)}. Large admissible sets have
    additive energy o(\|A\|³).
  - lnln lower bound: reduced further (dilute regime; the only obstacle is a hierarchy truncation that loses N^c). Still open.

- [CORRECTION 2026-12-26: the double-kill proof had defects D1–D8; the repaired proof is `rev3/` (Theorem G revision 3).] Row 209 (2026-12-24): lnln lower bound, SKETCH. The double-kill greedy (kill ±a mod q²) removes immunity, so every bias is
  √(global variance)-small and crude bounds suffice. Static S₂ inhomogeneity is polynomially small (second moment over the halves).
  Would give f(N) ≫ (ln N lnln N)² (Konyagin ×lnln N). See lnln-hierarchy.md §16. Technical checks (a)–(e) are pending.

## F. Main literature used (all read as data)
Konyagin 2004 (method summarised); Baier–Zhao 2008 (verified statement); Green–Harper; Croot–Mao–Pohoata–Yip 2026 (quadratic inverse sieve);
Croot–Mao–Pohoata–Sheffer–Yip 2026 (combinatorial large sieve); Elsholtz–Stadlmann 2026; Elsholtz–Harper 2015;
van Doorn–Tao (Acta Arith. 2026); openai/math 013 (Ostmann, unrefereed).
