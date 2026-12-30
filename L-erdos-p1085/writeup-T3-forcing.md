# Three tiny primes beat the volume bound (abstract digit model): Theorem T3

Status: [PROOF] in the abstract digit model (balanced-k22-node.md, D59). UNPOSTED. Written 2026-12-25 (night run).
Context: in the grid model, Theorem G (D58) reduces "beating 7/5" to pairs handled ONLY at primes < (log A)^300. This
note shows that THREE tiny primes acting jointly, at all depths, cannot reach the volume exponent 2/3. The general case
(unboundedly many tiny primes) is the open core.

## 1. Model (as in writeup-box-lemma-S.md §1)
- Each member y carries, for each prime p ∈ P, a word c_1 λ_1 c_2 λ_2 ... with c_i ∈ [p^2] (class digits) and
  λ_i ∈ [p] (label digits).
- A pair is HANDLED at p at depth j if the p-words agree on c_1..c_j and λ_1..λ_(j−1) and differ at λ_j. Every pair
  must be handled at some p.
- Capacity: prescribing class digits to depth k_p at every p leaves <= C0(1 + A/Π p^(2k_p)) members.
- F_P(A) := the maximal size.
- Facts used:
  - sub-families of valid families are valid;
  - a CELL (class AND label digits fixed to depths e_p) is a valid instance at scale A/Π p^(2e_p), with p's later
    digits acting as a fresh word.

Notation:
- α ∈ (1/2, 2/3) is the target exponent; induction hypothesis F(A') <= K A'^α for A' < A.
- γ(m) := m^(1−2α), multiplicative. At α = 0.66: γ(2) = 0.801, γ(3) = 0.703, γ(5) = 0.598, γ(7) = 0.537.
- Masses are measured in units of K A^α.

## 2. Basic block bounds
(B1) STAR: the members with a fixed depth-1 class at p number <= p F(A/p^2) <= γ(p) (split by λ_1 into p cells).
(B2) JOINT CLASS at a prime set S with label sets L_p ⊂ [p]: <= Π_S |L_p| F(A/Π_S p^2) = γ(S) Π_S (|L_p|/p).
     Equivalently, "per point of label space" the weight is γ(S).
(B3) POINTWISE CRITERION. Cover X by blocks B_i (joint classes at S_i, with label sets).
     - If at every label vector ℓ ∈ Π_p [p], Σ_(i: ℓ ∈ Cyl(B_i)) w_i(ℓ) <= θ, then |X| <= θ.
     - Here w_i is the per-point weight bound of B_i: γ(S_i), times γ(p) for each forced prime, see (B4).
     - Proof: integrate over ℓ.

## 3. Forcing lemma
LEMMA F. Let G, H ⊂ X be such that every pair (g, h) agrees in depth-1 class at exactly ONE prime p (and disagrees at
all others). For a p-label λ, let G^λ, H^λ be the members with λ_1^p = λ.
- If G^λ and H^λ are both nonempty, then G^λ ∪ H^λ lies in a single depth-2 p-class.
- Proof: (g, h) can only be handled at p, and λ_1 agrees, so the handling depth is >= 2, hence c_2^p(g) = c_2^p(h).
  Fixing g gives every h the same c_2; fixing h gives every g the same c_2.
(B4) Consequence: a block of G inside such a p-cell is inside a depth-2 p-class. Its weight is multiplied by
     γ(p) (split by λ_2 into p cells at scale A/p^4).

## 4. Classification of intersecting 3-partite families
LEMMA C. Let W ⊂ [m1]×[m2]×[m3] be pairwise intersecting (any two words agree in some coordinate). Then W lies in one
of:
- a STAR {w_i = a};
- a TRIANGLE {words agreeing with a centre (a,b,c) in >= 2 coordinates};
- a K4: {(a,x1,y1), (a,x2,y2), (a',x1,y2), (a',x2,y1)}.
Proof. Group by the first coordinate. The (2,3)-projections S_a of different groups are pairwise cross-intersecting.
- (i) Some S_i contains two words (x1,y1), (x2,y2) with x1 ≠ x2, y1 ≠ y2. Then every other S_j ⊂ {(x1,y2), (x2,y1)}.
  - If there are >= 2 other groups, they must all equal one word w (two different words of that set do not
    intersect). Then S_i ⊂ lines through w: a triangle.
  - With one other group: if S_j has both words, S_i ⊂ {(x1,y1), (x2,y2)} (K4); otherwise a triangle.
- (ii) Otherwise each S_i lies on a line. A line with two distinct points forces all other S_j onto that line: a star
  in coordinate 2 or 3.
- (iii) Otherwise all S_i are single points, pairwise intersecting, hence collinear: a star. ∎

## 5. Theorem T3
THEOREM T3. If every pair is handled at one of three fixed distinct primes p, q, r (at any depth), then
F(A) <= K A^(0.66) for a suitable K. (Indeed for every α >= α3, where α3 ≈ 0.656 is set by the triple {2,3,5}.)
Proof.
- Induct on A. Cells are again 3-prime instances. Small A is absorbed into K, since all blocks used have scale
  >= A/30^4.
- Let W be the set of depth-1 class vectors; it is intersecting. Apply Lemma C.
- STAR at p: |X| <= γ(p) <= 0.801.
- K4. All six group pairs agree in exactly one coordinate, and the coordinates are distinct for the three partners of a
  group. Blocks: G_w^ℓ = the members of group w with full label vector ℓ.
  - Each has weight γ(pqr) <= 30^(−0.32) = 0.337.
  - By Lemma F it is multiplied by a further γ <= 0.801 for each partner present at ℓ.
  - With k groups present: <= k·0.337·0.801^(k−1) <= 0.693.
- TRIANGLE with centre (a,b,c): G0 = centre, G1 = (a,b,¬c), G2 = (a,¬b,c), G3 = (¬a,b,c). The pairs G1–G2, G1–G3,
  G2–G3 agree only at p, q, r respectively.
  - (forced pointwise) Blocks G1^(ℓp,ℓq), G2^(ℓp,ℓr), G3^(ℓq,ℓr). Present partners force (Lemma F). At any ℓ the
    weight sum is <= max over the cases:
    - one block: γ(pair) <= 0.564;
    - two blocks: γ(s)^2 (γ(u) + γ(v)) <= 0.642·1.301 = 0.835;
    - three blocks: Σ γ(pair)^2 <= 0.72.
    So |G1 ∪ G2 ∪ G3| <= 0.835.
  - (double count) The stars (a,·,·), (·,b,·), (·,·,c) cover every member at least twice and G0 three times. So
    2|X| + |G0| <= γ(p) + γ(q) + γ(r) <= 2.102.
  - With x = |G0|: |X| <= min(0.835 + x, 1.051 − x/2) <= 0.979.
- All cases are < 1. ∎
Remark. Without forcing, the star/joint-class LP for the {2,3,5} triangle has value 1.051 > 1. So forcing is
essential, and the theorem genuinely uses the label structure.

## 5b. Extension: three tiny primes plus medium primes (D59(u)) [PROOF-sketch]
If every pair is handled at one of three fixed tiny primes or at a prime >= (log A)^300, then F <= K A^(0.66).
- Members with medium coverage >= θ = 1/log^2 A: the box lemma, as in Theorem G (taking ε = 1/log A, as in T1, to
  avoid a factor-2 loss).
- The rest: T3 made robust.
  - Heavy depth-1 class vectors (mass > 2θ) are pairwise intersecting.
  - There are at most (pqr)^2 vectors, so the light ones carry O(θ) mass.
  - Forcing holds exactly once both groups exceed 2θn (majority argument).

## 5c. Transfer to the grid model (D59(z')) [PROOF-sketch modulo D50(c)'s count lemma]
In the grid location model (D45–D46), suppose every pair is handled at one of three fixed tiny primes or at a prime
>= P >= A^(1/3+δ). Then |X| <= K A^(0.66) + O(A/P) <= A^(2/3−δ').

Proof idea: the two places where T3 uses "not tiny-handled ⇒ impossible" become "not tiny-handled ⇒ large-handled
⇒ lopsided".
- Classification: two independent cells U, V have all cross pairs large-handled. For y ∈ U every z ∈ V has
  g_yz >= M·P (M = the node modulus), so min(|U|, |V|) <= C(A_N/P + (N/T) log) by the count lemma. Hence the big
  cells are pairwise dependent, and Lemma C applies.
- Forcing: two groups sharing a q-label but in different depth-2 q-classes differ at the other two primes, so they
  are large-handled. Again min <= C A_N/P, so all but O(q^2 A_N/P) of their union lies in one depth-2 class.
- The defects sum geometrically over the recursion tree to O(A/P).

Adding the Low range [(log A)^300, 2A^(3/10)) via the box lemma (node-relative coverage split, as in §5b) leaves only
the window [2A^(3/10), A^(1/3+δ)). There the count lemma is too weak and the sieve needs good anchors. Anchorless
triangle chains block that route: without forcing the triangle costs 1.051 per level, which gives A^(0.696).

## 6. Context and what is open
- k = 1, 2: lossless (tree; two equivalence relations, D46(b)). k = 3: T3.
- General k (unboundedly many primes < polylog A) is OPEN.
  - Majority-type families are cheap via fractional star covers when the primes are not among the smallest five.
  - Design-like (single-agreement) families are cheap via forcing.
  - Mixed families need a structure theorem. A borderline example: the "≥ 3 of 5 agree with a centre" family over
    {2,3,5,7,11}, with star-cover cost 1.034, which needs forcing.
- No construction found beats exponent 1/2 with tiny primes.
  - Kraft lemma (D57(j)): label-disjoint designs cannot beat 1/2.
  - Pair-of-stars forcing is lossless.
  - The truth is expected to be √A·A^(o(1)) (S′).
