# Draft task notes (NOT POSTED; for the user's decision). Each body is under 2048 chars.

## Draft 1: Theorem G (grid model), kind=proof_idea, node p1085_balanced_above_five_sixth_from_reiman
[PROOF modulo: 2-D large sieve, nondegenerate well-rounded anchors, N/T terms] Grid model of the K22 node (location
families, scale A ≍ S^(3/2) at κ = 5/4; volume bound A^(2/3) ⟺ n^(7/5)).
THEOREM G. If every pair has a handler prime >= Q0 = (log A)^300, then |X| <= K A^(0.66), i.e. S^(0.99) < S, BELOW 7/5.
Key point: beating 7/5 only needs exponent α = 2/3 − c, not the sharp S'. A recursion step through a class at prime p
may then lose any factor up to p^(1−2α)·... = p^(1/3−2c), which absorbs polylog losses once p >= (log A)^13.
Proof. Put θ = 1/log^2 A, Low = [Q0, 2A^(3/10)), High = [2A^(3/10), ∞).
(1) If half the members have Low coverage >= θ: run the box lemma on the Low partitions.
  - Threshold branch: n <= (2tm/θ)·max_p p F(A/p^2) <= K A^α.
  - Deep branch: <= 3√(A Q_i)(4 log^3 A)^t <= A^(0.65 + 3/(2C) + o(1)).
(2) Otherwise take an anchor x in the High-dominated half: every member lies in a High block of x, up to θn exceptions.
  - The robust cross-block sieve (Theorem R: |Y||Z| <= C(r^3 log^2 r + β log r + √r β_cop log r)) bounds the blocks.
  - Summing gives Σ_(q<=q*)(√A/q)^(3/2) + Σ_(q>q*) min(A/q^2, (√A/q*)^(3/2)) <~ A^(0.65).
  - The largest block is <= A^(0.4).
(3) So F(A) <= max(K A^α, A^(0.655+o(1)), S^ε A^(0.65)) <= K A^(0.66).
Remaining for the node's grid model: pairs handled ONLY at primes < (log A)^300, at any depth. A "virtual prime" or
W-trick reduction does NOT work (frames become relative after recursion).

## Draft 2: T3 + forcing (abstract digit model and grid transfer), kind=proof_idea
[PROOF in the abstract digit model; grid transfer is a PROOF-sketch modulo the D50 count lemma]
Tiny-prime residual of Theorem G. Model: members carry per-prime words c_1 λ_1 c_2 λ_2 ... (class c ∈ [p^2], label
λ ∈ [p]); a pair is handled at p, depth j, if it agrees up to c_j and differs at λ_j; capacity C0(1 + A/Π p^(2k_p)).
THEOREM T3. With three fixed tiny primes (any depths), F(A) <= K A^(0.66). Worst triple {2,3,5}, factor <= 0.979.
- FORCING LEMMA. If two groups can be cross-handled only at p and share a p-label, their union lies in one depth-2
  p-class. This multiplies the bound by γ(p) = p^(1−2α).
- CLASSIFICATION. Depth-1 class vectors are pairwise intersecting, so they form a star (0.80), a triangle or a K4
  (<= 0.69).
- TRIANGLE: min(0.835 + x, 1.051 − x/2) <= 0.979, where x is the centre mass. Star double counting alone gives 1.051,
  so forcing is essential.
GRID TRANSFER (handlers: the 3 tiny primes or >= P >= A^(1/3+δ)). The count lemma replaces anchors:
- independent cells, and forcing pairs in different depth-2 classes, are large-handled;
- so min(|U|, |V|) <= C A_N/P;
- the defects sum to O(A/P), giving |X| <= A^(2/3−δ').
With the box lemma for [(log A)^300, 2A^(3/10)), only the window [2A^(3/10), A^(1/3+δ)) remains. There the sieve needs
good anchors, and anchorless triangle chains block it (without forcing a triangle costs 1.051 per level, i.e.
A^(0.696)).

## Draft 3: open problem "labelled EKR", kind=question
[PROOF of the lemma and reductions; CONJECTURE as marked] The remaining tiny-prime core is purely combinatorial.
- Kraft: Σ_y 1/D(y) <= 1, where D(y) = Π p^(d_p(y)) over max handling depths. So F(A) <= √A + N_iso, with
  N_iso = #{y : D(y) > √A}. Self-similar constructions give exponent <= 1/2; the best known lower bound is √(AQ)
  (tree of nets).
- ANCHOR LEMMA (any primes): n <= K A^α Σ_(p ∈ supp(y0)) (p − 1)/(p^(2α) − 1) + O(π(Q)).
- BIASED-MEASURE LEMMA: Pr[p ∈ R] = p^(1−2α) independently ⇒ every intersecting up-set of prime sets has measure
  <= 0.802 (≈ γ_2).
  - Proof: for primes >= 11 (γ < 1/2), a disjoint coupling gives μ(A) + μ(B) <= 1 for cross-intersecting families.
  - The 16 patterns on {2, 3, 5, 7} pair with their complements, and every pattern containing 2 wins.
- CONJECTURE (centred case): n <= K A^α·μ(supports). This says stars are extremal for any number of primes and would
  close the grid model's tiny-prime residual (centred case).
- Evidence: the Fano plane on 2..17 has star + cap value 1.139 but is single-agreement, and forcing gives <= 0.905.
  E_2 (>= 3 of 5) has μ = 0.70.
