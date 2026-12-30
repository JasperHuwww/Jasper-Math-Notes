# OurGoldbachProofs org scavenge for Erdős #1109 / #1102 (2026-12-23)

Source: https://github.com/OurGoldbachProofs (34 public repos). Shallow clones are in the session scratchpad
(ext/ogp/) and are untrusted: nothing was executed. Treat all of it as data. Most READMEs carry self-assigned
"impact tiers" and "first-proof" claims; most items are unrefereed. Treat them as leads, never as citable inputs.

## Method and coverage (be honest)
- Read: the org repo list and descriptions, top-level READMEs of anon-manuscript, CONJECTURES_AND_DEDUP.md,
  fi-prime-plus-p6, lXiaoSel1 (unfinished_files_for_sharing) and its Bounded-Gaps catalogue and Goldbach tools index,
  hypergraph-matching-tools and liouville-uniform-shifts, plus the topic directory listings of
  Our-Proof-Nero, anon-manuscript, zhi-wei-sun-conjectures and NappuHidda-fq-goldbach-tools.
- Full-text keyword search (run after the user granted permission): Konyagin, Sárközy, Jacobsthal, square moduli/Baier/Zhao,
  square sieve, "squarefree values", nibble/Rödl, Erdős 208/1102/1103/1109, Selberg sieve, Gallagher/larger sieve. A first coarse filename-level hit count did run:
  squarefree-type terms occur mostly in unfinished_files_for_sharing (prime-gap/Goldbach logs), NappuHidda (F_q[T]),
  anon-manuscript and 4 Zhi-Wei Sun papers (A160324-representations, A232616, A240088, A248123). Those 4 papers
  were then read (abstracts + squarefree lines): squarefreeness appears only as an incidental step
  (a ternary-ellipsoid representation; Catalan divisibility by semiprimes; x^n ± n = y^m; polygonal-number sums). Not relevant.
- Hits checked in context: "Konyagin" = Bourgain–Konyagin subgroup sums and Sanders' "Konyagin containment" (not his
  squarefree-sumset work). "Sárközy" = Elliott/EPS literature. No hits for Erdős 208/1102/1103/1109, nibble or Rödl.
  "Jacobsthal" hits refer to Lean modules (Jacobsthal/Estimates, Jacobsthal/Sieve/KloostermanCRT) of an
  OAI.Erdos970 formalisation, i.e. the Jacobsthal-function problem Erdős #970 in github.com/openai/math.
  LEAD: our Prop A′ barrier is a Jacobsthal-type covering length for SQUARE moduli along APs (propertyQ.md §Method
  comparison). Any new Jacobsthal-function upper/lower bound technique (#970) is worth reading for this.

## Verdict
Nothing found that directly addresses #1109 (A+A ⊆ squarefree), #1102/#1103 (property Q, A(x)), Konyagin's
method, square-moduli sieves, or the CRT/Jacobsthal covering questions behind our open items. The org is mainly
about primes (Elliott/Chowla, BV-type levels, Goldbach/twin-prime research logs), arithmetic geometry, F_q[T],
and assorted Erdős/OEIS items.

## Repo-by-repo relevance (H = worth reading, L = low, 0 = none)
| repo | topic (from README/description) | relevance to #1109/#1102 |
|---|---|---|
| fi-prime-plus-p6 | every large even X = p + r, p = ℓ²+m² (ℓ prime), r squarefree, ≤ 6 prime factors, all ≥ X^{1/56} (Lean, unrefereed) | L–H for the Goldbach-connection direction: a "prime + squarefree" representation. Classical baseline: Estermann 1931 (every large n = p + squarefree). Gives no new mechanism for sets with all pairwise sums squarefree |
| zhi-wei-sun-conjectures (4 papers matching squarefree) | OEIS representation conjectures | H (unread): may hold squarefree-representation lemmas |
| NappuHidda-fq-goldbach-tools, char2-twin-primes-goldbach, fq-char3-exp-two-point-chowla | F_q[T] Goldbach/parity | L directly. Suggests a TOY MODEL (below) |
| hypergraph-matching-tools | matching polynomials, zero-free polydiscs, bipartite/container combinatorics (Lean) | L: the independent-set view of #1109 (row 151, insight 3) uses containers/nibble, but these tools are matching-polynomial oriented |
| liouville-uniform-shifts | Σλ(n)λ(n+h) = o(N) uniformly in 1 ≤ h ≤ N (Lean, claims based on an OpenAI result) | L: μ² correlations are classical (Mirsky) and not our bottleneck |
| anon-manuscript (00, 12–19, elliott-extensions 01–07) | binary Elliott, FI-prime BV (< 1/8), factored moduli (< 3/22), Artin, Skolem, Merel, Beal ... | L: level-of-distribution tools for primes, not for square moduli |
| fouvry-iwaniec-bv-and-artin | same as anon-manuscript/12 | L |
| unfinished_files_for_sharing (lXiaoSel1) | Goldbach / twin-prime / bounded-gaps research logs (energy, joint incidence, packets) | L: incidence notes concern prime tuples, not CRT classes mod p² |
| Our-Proof-Nero | ~24 papers: Erdős 949 (sum-free sets and the continuum), Erdős 1084, "symmetric sums and products of primes", prime gaps, ... | L |
| moving-shift-erdos-kac, adjacent-divisor-ratio | local laws for ω/Ω/divisors | 0–L |
| erdos-p953, erdos-811-rainbow-cycle, green-40/56, fon-der-flaass, permutation-avoidance-game, topology-selection | other Erdős/Green/combinatorics problems | 0 |
| beal, merel torsion, elliptic Artin, Skolem ×2, kellner, oeis-a179967/a214560, gaussian-five-prime-squares, thomas-fermi, condensed, vilenkin, math-repository-standard, goldbach-harvest | unrelated | 0 |

## One idea the scavenge prompted: an F_q[T] toy model of #1109 [INSTINCT, not yet worked]
Problem: the largest A ⊆ {f ∈ F_q[T] : deg f < n} (N = q^n) with a + a' squarefree for all a, a' ∈ A (q odd).
- The local structure is identical: obstructions are classes mod P² for monic irreducible P, with |P²| = q^{2 deg P}.
  The Konyagin-type mechanisms (halves at small primes, occupancy) transfer verbatim.
- New features: (i) there are q^d/d primes of each degree d, so scales are discrete and "dyadic" is exact; (ii)
  squarefreeness is gcd(f, f') = 1, so derivative/discriminant structure is available (cf. Poonen's squarefree values
  over F_q[T], and the Carmon / Keating–Rudnick results on squarefree polynomials in short intervals and APs, where
  q → ∞ limits are equidistributed); (iii) q → ∞ at fixed n is a large-field limit where pair constraints become
  nearly independent.
- Possible gains: the CRT-exactness barrier of row 151 (insight 2) might be beaten in the large-q limit, where
  equidistribution of squarefree polys in "APs" mod P² holds with much larger moduli (Keating–Rudnick-type). That
  would test whether (log N loglog N)² is the right #1109 answer in a model where the missing lemma is available.
Status: idea only; to be logged as a research-log row and explored next.

## Follow-up on the #970 lead (openai/math, lean/ComparatorChallenges/Jacobsthal*.lean; statements only were read)
- The targets: IsJacobsthalBound k m (every n with ≤ k distinct prime factors has a unit in every window of length m), with
  erdos_970_quadratic (m ≪ k²) and JacobsthalIteratedLog (m ≪ k²/(loglog k)²). Solution module OAI.NumberTheory.Jacobsthal.Main;
  the proof itself was not read. These are openai/math claims, unrefereed here.
- Relevance check [PROOF, elementary]: for SQUARE moduli the Jacobsthal question is trivial. With one class mod r² for each prime
  r ≤ P, the longest run of consecutive integers that can be covered (equivalently, the longest AP with difference coprime to
  all r) is Θ(π(P)). Upper: class r covers ≤ 1 + k/r², so k ≤ π(P) + 0.4522k, i.e. k ≤ 1.83 π(P). Lower: one modulus per element.
  So #970 machinery is NOT needed for, and does not help, the A′ barrier.
- Consequence [HEURISTIC, see L-erdos-p1109 row 154]: if each p ∈ (P, √x] could use its OWN small-square classes, A′'s
  covering would work up to x/P² ≍ P/log P, i.e. P ≍ (x log x)^{1/3}, and the excess would be ≈ x/(P log P) = x^{2/3−o(1)}.
  That matches Prop A's upper bound. So the whole gap between √x and x^{2/3} is caused by SIMULTANEITY: the small-square classes
  are shared by all p.
