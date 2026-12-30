# Open problem: the labelled non-coprime packing problem (tiny primes in the K22 grid model)

Status: problem statement + known cases. UNPOSTED (written 2026-12-25 night run). All claims are tagged.

## Why it matters
In the grid location model of the K22-free node (balanced-k22-node.md, D45–D58), beating n^(7/5) at the critical
κ = 5/4 is equivalent to |X| <= A^(2/3 − c) for location families.
- Theorem G (D58) [PROOF mod 2-D large sieve and anchor caveats] proves |X| <= A^(0.66) whenever every pair is handled
  at a prime >= (log A)^300.
- So what remains is the families in which some pairs are handled ONLY at primes < (log A)^300, at any depth. Those
  primes are unboundedly many, and each can act at many depths. This is the "r!-wall" of D44(f).

## The model (abstract digit model, D53)
- Each member carries, for each prime p, a word c_1 λ_1 c_2 λ_2 ... (c ∈ [p^2] classes, λ ∈ [p] labels).
- A pair is handled at p at depth j if the words agree up to c_j and differ at λ_j. Every pair must be handled.
- Capacity: <= C0(1 + A/Π p^(2k_p)) members share class digits to depths k_p.
- F(A) := the max size. Target: F(A) <= A^(2/3 − c) when all primes are < (log A)^300.

## Equivalent one-level formulation (D59(l)) [PROOF]
- Write γ(m) := m^(1−2α), with α = 2/3 − c.
- An induction F(A') <= K A'^α closes as soon as every valid family admits a fractional cover by CELLS (a cell =
  class + label digits fixed to some depths, scale A/E^2) of total cost Σ y_C E(C)^(−2α) <= 1.
- Natural blocks and their costs:
  - a star at p (fixed depth-1 class): cost γ(p);
  - a joint class at a prime set S: cost γ(S);
  - a forced block (see below): extra factor γ(p).

## The connection to Erdős / Ahlswede–Khachatrian [LIT-connection]
- At depth 1 the class vectors of a valid family form a pairwise intersecting family of k-partite words.
- For "centred" families (at each prime, a member is either in a centre class or alone), this is exactly the structure
  of integer sets with pairwise common prime divisors (p ∈ T(y) ⟺ p | y).
- Ahlswede–Khachatrian (Acta Arith. 74 (1996) 141–153; https://pub.uni-bielefeld.de/record/1639674) treat that
  problem. The natural extremal candidates are E_i = {>= i+1 of the first 2i+1 primes}. [LIT, recalled, not
  re-verified]
- Here densities 1/p are replaced by γ(p) ≈ p^(−1/3) (much heavier). Labels add a Kraft constraint, and "forcing"
  adds a gain.

## Known cases
1. One prime (tree), two primes (two equivalence relations): lossless. [PROOF, D46(b)]
2. THREE primes, any sizes, all depths (Theorem T3, D59(j)): factor <= 0.979 at α = 0.66. [PROOF]
   (writeup-T3-forcing.md)
   - Ingredients: star/triangle/K4 classification; forcing lemma; triangle = min(double count, forced pointwise +
     centre).
3. Three tiny primes + medium primes: same bound. [PROOF-sketch, D59(u)]
4. Families whose pairs are all handled at depth 1 (any number of primes): n <= γ(2) K A^α + 2C0·N_iso (Kraft). Here
   N_iso = #blocks with Π_S p > √A. [PROOF, D59(s)/(w) as corrected]
   - Bounding N_iso (isolated blocks) is open in general; conjecturally N_iso <= √A·Q^(O(1)).
5. Any k primes, all >= (2k)^3: closes by the Erdős–Lovász kernel. [PROOF, D59(r)]
6. E_2 (supports >= 3 of {2,3,5,7,11}), centred: n <= 0.979 K A^α at α = 2/3, and < K A^α on [0.663, 2/3].
   [PROOF, computer-assisted LP with exact rational dual certificate, D59(hh)] Method: weighted double count with
   non-uniform weights + 27 forcing states per slice; fails at α = 0.66 (LP value 1.010).
7. Star-cover (double count) values at α → 2/3:
   - E_1 = 1.036 and E_2 = 1.015 (> 1: forcing needed);
   - E_3 = 0.965, and E_i < 1 for all i >= 3 (decreasing). [PROOF of the computation]
   - E_2 with forcing: <= 0.998 in the main case; the other cases sampled <= 0.97. [PARTIAL]

## The two mechanisms
- FORCING LEMMA [PROOF]. If two groups agree (at depth 1) at exactly one prime p and share a p-label, they lie in one
  depth-2 p-class. This multiplies their bound by γ(p).
- So single-agreement structures (designs, K4, truncated planes) are cheap.
- Multi-agreement structures (majorities, triangle centres) must be paid for by STAR DOUBLE COUNTING. With two common
  primes, forcing gives only partial gain (Lemma F2, D59(n)).

## Conjecture (labelled AK)
For α = 2/3 − c (c small), every valid family admits a one-level cover of cost <= 1. Equivalently: the worst
intersecting structures are stars and E_1, E_2, all of which close with forcing.
- If true, then with Theorem G the grid model is strictly below 7/5 (modulo the D50/D51 caveats).
- Main obstacle: no label-aware shifting/compression is known. Naive EKR shifting can destroy validity.
- Also, non-centred families reproduce general intersecting structure one level down (D59(s)).

## Cleanest form of the core [PROOF of the reduction]
- By D57(k) Kraft, #{y : D(y) <= √A} <= √A, so F(A) <= √A + N_iso(A).
- N_iso counts members whose all-depth handling product D(y) = Π p^(d_p(y)) exceeds √A. Their class-prefix cell at
  depths d(y) holds <= 2C0 members.
- Self-similar constructions (cells = full copies, pairwise handled within descriptors) have exponent <= 1/2 (Moran +
  Kraft). Anything above √A comes from the capacity floor.
- Best known lower bound: the tree of nets, √(AQ).
- [CONJECTURE, strong] F(A) <= √A·Q^(O(1)) for primes <= Q.
- [CONJECTURE, needed] F(A) <= A^(2/3−c) for Q = (log A)^300.
- General tool: ANCHOR LEMMA (D59(y)): n <= K A^α Σ_(supp(y0)) g(p) + O(C0 π(Q)), with g(p) ≈ p^(−1/3). So only
  heavy-support families (every member handled at primes with Σ g > 1) can resist the induction.

## The two sources of loss (after the D59 correction)
By the Kraft lemma, all loss comes from
(i) pairs handled ONLY deeper (sharing class AND label at depth 1). Forcing/T3 is the 3-prime case.
(ii) ISOLATED members, whose depth-1 handling set S has Π_S p > √A, so that capacity (not Kraft) bounds their
     blocks.

### Sub-problem P1 (isolated depth-1 families) [OPEN]
In a depth-1-handled family the Kraft blocks are SINGLETONS: two members of a block share classes and labels on S, and
cannot be depth-1-handled elsewhere.

So P1 is purely extremal. Data:
- members y with full class vectors c(y) ∈ Π_(p<=Q) [p^2];
- labels λ_p(y) ∈ [p];
- every pair has some p with c_p equal and λ_p different;
- #{y : c_T(y) = c} <= C0(1 + A/Π_T p^2) for every T, c.

Bound n. Equivalently: a pairwise-intersecting family of class vectors, labelled so that each pair is separated at a
common coordinate, under capacity.

Observations [PROOF of each computation]:
- Members sharing one class vector at k primes: n <= min(Π p, C0(1 + A/Π p^2)) <= C0·√A·O(1). Each such member has
  Π_S p ≈ √A, so it is NOT isolated.
- AG(2, b) net (b + 1 primes ≈ b): n = b^2 needs A >= b^3. With primes <= Q this gives n <= Q^2.
- F_b^d nets: n = b^d with ≍ b^(d−1) primes, so n <= Q^(d/(d−1)) <= Q^2.
- PRODUCTS FAIL. For Z1 × Z2 on disjoint prime sets the capacity floor does not multiply: T = (all primes of Z1)
  gives count = |Z2| against bound A/Π_(P1) p^2. A product of two AG(2, b) nets needs A >= b^(2b+4) for n = b^4.
- Anchor-row identity: Z \ {y0} ⊂ ∪_(p∈S(y0)) G_(p, c_p(y0)), each row splitting into <= p label groups. These are
  sub-instances at A/p^2 with p removed. The resulting recursion loses |S(y0)| per level, which is useless as it stands.
- [CONJECTURE] n_iso <= Q^(O(1))·√A, perhaps even Q^(O(1)) for families in which EVERY member is isolated.

## Labelled EKR (centred case): the sharpest formulation (D59(bb))
- [PROOF] Biased-measure lemma. Take μ with Pr[p ∈ R] = γ_p = p^(1−2α) independently (α ∈ [0.65, 2/3]). Then every
  intersecting up-set of prime sets has μ <= 0.802 (≈ γ_2).
  - Primes >= 11 have γ < 1/2, so a disjoint coupling (R, R' ⊂ R^c, both μ-distributed) gives μ(𝓐) + μ(𝓑) <= 1 for
    cross-intersecting families.
  - The 16 patterns on {2, 3, 5, 7} are paired with their complements. By the odds (3.85, 2.26, 1.41, 1.10), every
    pattern containing 2 wins its pair.
- [CONJECTURE] For centred valid families, n <= K A^α · μ(up-closure of supports).
  - With the lemma this gives n <= 0.802 K A^α for ANY number of primes: stars are extremal.
  - Evidence: stars are tight; triangle constructions reach <= 0.51.
  - Missing: a recursive potential. The naive split at the prime 2 needs a false subadditivity.
- [PROOF] Proved special cases:
  - graph supports (|T| <= 2), any number of primes: n <= γ_2 K A^α (D59(ee));
  - centre-free triangle <= 0.782; triangle with centre <= 0.951 (D59(dd)).
  - Method: TYPE RECURSION. A forced union is a sub-instance of the same restricted type, so its value is the
    recursive V, not 1.
- Also needed beyond the centred case: non-centre class coincidences (general intersecting class vectors) and
  isolated members (P1).

## What does NOT work (logged so it is not repeated)
- The box lemma for primes below (log A)^3: its threshold loss is ~ log A per level, versus the allowed p^(1/3).
- Virtual primes (grouping a small prime's deep digits): the frame becomes relative again (D58 correction).
- The W-trick, i.e. pigeonholing the residues of the small primes: the same frame problem.
- Moment/second-moment counting over primes: Σ_p γ(p) and Σ_p γ(p)^2 both diverge.
- Truncated Kraft: stars at the truncation depth reappear (D59(m)).
- CAP-LEVEL LPs for E_2 (D59(gg), PROOF of the LP values). Stars, joint caps and forced-block caps in the slice at 2
  admit feasible points at 0.960 and 1.034, against the needed 0.944.
  - Inside a slice the forcing is two-coloured (deeper at q OR at the slice prime), so (dd)-type triangle values do
    not transfer.
  - Even crude two-colour (V2) bounds with row and column caps allow a nested-cross cell at 1.009.
  - Any ONE-SLICE proof must use LABEL COMPETITION inside rows and columns (the (cc) mechanism one level down).
  - [UPDATE, D59(hh)] This applies only to the single-slice reduction. Coupling all five slices with a weighted double
    count closes E_2 at cap level for α ∈ [0.663, 2/3] (certified 0.9788 at α = 2/3); see Known cases 6.
