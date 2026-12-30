# Box lemma and the small-prime packing problem (abstract digit model)

Status: [PROOF] in the abstract model of D46/D53 (balanced-k22-node.md, entries D56 and D57). UNPOSTED.
This is NOT yet a grid-model theorem: see Section 5.

## 1. Model
A family X carries, for each handler prime p in a set P, a word over alternating alphabets:
    c_1, λ_1, c_2, λ_2, ...,   with c_k ∈ [p^2] (class digits) and λ_k ∈ [p] (label digits).
- Validity: for every pair y ≠ z there is a p ∈ P at which the first difference of the p-words is a LABEL digit.
- Capacity A: for every depth vector (k_p), the members with prescribed class digits c_1..c_(k_p) at every p number
  at most C0 (1 + A / Π_p p^(2 k_p)).
- F(A) := the largest |X|. Origin: K22-free doubly-spread point–plane incidences on the grid. The members are planes,
  the class digits are the p-adic refinement of the normal's projective class, and the labels are the p-adic digits
  of the offset.

## 2. Box lemma (pure combinatorics)
Setup:
- X is finite with n = |X|, and {X_(p,γ)}_γ is a partition of X for each p ∈ P.
- N_p(y) := the part containing y, and v_p(y) := |N_p(y)|/n.
- C_T := the largest joint part ∩_(p∈T) X_(p,γ_p), and M := the largest part.

(1) Σ_y Π_(p∈T) v_p(y) <= C_T.
    Σ_y Π_T |N_p(y)| = Σ_((γ_p)) |∩_T X_(p,γ_p)| Π_T |X_(p,γ_p)| <= C_T Π_(p∈T) Σ_γ |X_(p,γ)| = C_T n^|T|.
(2) If every pair shares a part somewhere, then Σ_p v_p(y) >= 1.
(3) If 0 <= w_i <= 1/λ and Σ w_i >= s, then e_t(w) >= C(⌊λ s⌋, t) λ^(−t).
    For fixed w_i + w_j, e_t is affine in w_i w_j with a nonnegative coefficient, so the minimum is at a vertex.
    If λ s >= 2t this gives e_t(w) >= (s/2)^t / t!.

LEMMA. For every t >= 1:   n <= max( 2t M ,  2^t t! Σ_(|T|=t) C_T ) <= max( 2t M , (2|P|)^t max_(|T|=t) C_T ).

## 3. Recursion in the digit model
Apply the lemma to the depth-1 class partitions:
- Validity implies (2).
- Capacity gives C_T <= C0 (1 + A/Π_T p^2).
- A depth-1 class at p splits by λ_1 into <= p cells. Each cell is a valid instance at capacity A/p^2 (p's later
  digits act as a fresh prime), so M <= max_p p F(A/p^2).
Hence:
    F(A) <= max( 2t max_p p F(A/p^2) ,  2^t t! Σ_(|T|=t) C0 (1 + A/Π_T p^2) ).      (★)

## 4. Theorems
THEOREM H (one scale). Handlers in [Q, 2Q], and t* = log A/(2 log Q).
- For A >= Q^3:  F(A) <= C (4t* + 4)^(t*+1) √(A Q).
- For A <= Q^5:  F(A) <= C (A/Q^2 + Q^2), from the two-class lemma (Section 6).
Proof sketch:
- (★) with t = round(t*) gives F(A) <= max(4(t*+1) Q F(A/Q^2), 2C0 ρ^t √(AQ)), with ρ = 2π-density <= 4/log Q.
- Unroll down to A ∈ [Q^3, Q^5].
SHARPNESS (tree of affine planes). A tree of depth k at one prime p ≍ Q, whose leaves are copies of AG(2, b) with
b ≍ Q/log Q, on b + 1 further primes:
- At q_i, the class is (h_i(leaf), line index), where h is a Reed–Solomon codeword of dimension k + 1; the label is the
  position on the line.
- This gives n ≍ √(AQ)/log^(3/2) Q.
- So for Q = A^c, F(A) ≍_c √(AQ) up to logs.
- Consequence: the earlier guess "F <= A^(o(1)) (√A + Q^2)" is FALSE for Q = A^Θ(1). The right statement is
  S': F <= A^(o(1)) (√(AQ) + Q^2).

THEOREM M (mixed scales). Handlers in [Q0, Q]:
    F(A) <= A^(η) √(AQ),   η = O(log log A / log Q0).
For Q0 = (log A)^C this gives η <= 3/(2C) + o(1).
Proof sketch:
- Induct with F(A') <= K √(A'Q). Then p F(A/p^2) <= K √(AQ) =: M uniformly in p.
- For each y, pick the dyadic scale carrying >= 1/m of its coverage (m <= log_2 Q scales). Apply (1)+(3) on that
  scale, summing over the y's that chose it.
- Either n <= 2tm M, or n <= 2m C0 (8m/log Q_i)^t (Q_i^t + A/Q_i^t) <= A^(o(1)) √(AQ), with t = round(log A/(2 log Q_i)).
- There are at most log A/(2 log Q0) recursion levels, each costing <= 2tm <= 3 log^2 A.

COROLLARY (the volume target). If all handlers lie in [(log A)^C, A^(1/3−ε)] with C > 3/ε, then
|X| <= A^(2/3 − ε/2 + 3/(2C)) < A^(2/3). That is the volume bound, so beating it corresponds to beating n^(7/5) at the
critical parameters of the grid model.

## 5. What is missing
- TINY primes (< (log A)^C). The method pays 2tm per recursion level, and a tiny prime shrinks A only by p^2. Joint
  depth-1 capacities of tiny primes are too weak for the deep term. Pure tiny trees are lossless; the danger is a
  "doubling" at many levels. All doubling constructions found cost at least their gain (doubling via the prime 2 is
  just a tree level), so S' is expected to hold there too. [INSTINCT]
- Transfer to the grid:
  - The grid's joint capacity is C(1 + √A/m + A/m^2). This is harmless because the lemma only uses
    Π_T p ∈ [√A, √(AQ)].
  - Still missing: the non-residue (spatial interleaving) mechanism (D45), the large primes (> A^(1/3)), which need the
    count lemma and the 2-D large sieve (D47–D52), and their interaction with the medium primes.

## 5b. Grid Theorem G (D58)
[PROOF modulo the standard 2-D large sieve, well-rounded nondegenerate anchors, and node instances at scale A/p^2]
STATEMENT. In the grid location model (D45–D49), suppose every pair of members has a handler prime >= (log A)^300.
Then |X| <= K A^(0.66). At κ = 5/4 (A ≍ S^(3/2)) this is S^(0.99), below the volume bound S, i.e. below the n^(7/5)
level of the doubly-spread point–plane problem.

KEY POINT. The 7/5 target needs only α < 2/3, not S'. A recursion step through a class at prime p may therefore lose
a factor up to p^(2α−1) ≈ p^(1/3), which absorbs every polylog loss of the box lemma once p >= polylog(A).

PROOF OUTLINE.
- Split the primes into Low = [(log A)^300, 2A^(3/10)) and High = [2A^(3/10), ∞). Let θ = 1/log^2 A.
- (Low-covered members, s_Low >= θ) Box lemma on the Low classes:
  - either a recursion step through a Low class, losing <= 2 log^4 A <= p^(1/3);
  - or the deep term, <= 3√(A·2A^(3/10))·(4 log^3 A)^t <= A^(0.655 + o(1)).
- (High-dominated members) From a nondegenerate anchor, apply the D49 robust cross-block sieve to (largest High block,
  any other High block).
  - The bad pairs are the Low-agreeing ones: <= θn per member.
  - Coplanar pairs and shallow pairs are handled by D49(b),(c) and D48(b).
  - The blocks sum to <= A^(0.4) + S^ε A^(0.65) + O(n/log A).
- Induction on A closes with α = 0.66.

CONSEQUENCE. Reaching 7/5 in the grid model requires pairs handled ONLY at primes < (log A)^300 (at any depth).
- Grouping the deep digits of a small prime into a "virtual prime" does NOT help. After recursing into such a cell,
  capacities are relative, and the prime acts as small again (D58 correction).

## 5c. Three tiny primes under the relaxed target (D59(j), Theorem T3)
[PROOF] In the pure model where every pair is handled at one of three fixed distinct primes (at any depth),
|X| <= K A^(0.66). The induction uses:
- (i) the classification of intersecting 3-partite class-vector families: star / triangle / K4;
- (ii) the FORCING LEMMA. Two groups that can only be cross-handled at one prime p, and share a p-label, lie in one
  next-level p-class. Their block weight is then multiplied by γ(p) = p^(1−2α);
- (iii) for triangles, the bound min(forced centre-free bound + |centre|, (Σ star bounds − |centre|)/2).
The worst case is {2,3,5}, which gives a factor 0.979 < 1 at α = 0.66. General k is open.

## 6. Auxiliary [PROOF]s used
- Two-class / fat-set lemma. If O_T(y) ≠ ∅ and T ∩ T' = ∅, then |O_(T')(y)| <= r·cap(|T'| + 1). Here
  O_T(y) = {z : the depth-1 agreement set of (y, z) is exactly T}.
- Depth-free single-scale bound F <= C(A/Q^2 + Q^2). It is the label-free optimum and is tight at Q ≍ A^(1/5).
- Linear designs (cosets plus functional labels) and coordinate designs satisfy S'.
